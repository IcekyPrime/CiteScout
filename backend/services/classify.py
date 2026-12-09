from __future__ import annotations

import json
import re
from typing import Any

import requests

from backend.config import settings
from backend.utils import norm_key, truncate

SYSTEM_PROMPT = """你是学术引用核查助手。你的唯一任务是：只依据用户给出的“引用上下文”，判断后续论文如何引用目标论文。
不得引入上下文之外的知识，不得推测作者意图。若上下文不足以判断，必须输出 UNKNOWN。
输出必须是合法 JSON，不要输出 Markdown 代码块。"""

TAXONOMY = """引用性质定义：
- METHOD_ADOPTION：正文明确采用目标论文的方法/模型/框架开展实验或系统实现。
- METHOD_EXTENSION：在目标论文方法基础上做扩展、改造、迁移或改进。
- POSITIVE_ASSESSMENT：有显式正面评价（如有效、简洁、优于基线、性能提升），但未必采用。
- DATASET_REUSE_ONLY：只使用目标论文发布的数据集/语料/资源，未见采用其方法。
- BACKGROUND_MENTION：相关工作或引言中的背景性提及，无实质使用或评价。
- NEGATIVE_OR_LIMITATION：作为基线对比并被指出不足、局限或负面结果。
- UNKNOWN：上下文不足、指代不明或无法判断。"""

RULES = """判定规则：
1. 仅“使用数据集”不能判为 METHOD_ADOPTION。
2. 仅出现作者姓名或年份、没有实质描述，判为 BACKGROUND_MENTION。
3. 引用者名单里出现知名学者，不等于该学者个人评价了目标论文；不要据此推断正面评价。
4. evidence_quote 必须逐字摘录自给定上下文，长度 20-300 字；不得改写。
5. citation_types 可多选，但必须与上下文一致；citation_type 选其中最实质的一项。
6. 没有把握时降低 confidence，并优先选择 UNKNOWN。"""


class LLMClient:
    def __init__(self) -> None:
        self.api_key = settings.llm_api_key
        self.base_url = settings.llm_base_url
        self.model = settings.llm_model

    @property
    def available(self) -> bool:
        return bool(self.api_key)

    def chat_json(self, user_prompt: str, max_tokens: int = 900, temperature: float = 0.0) -> dict[str, Any]:
        if not self.api_key:
            raise RuntimeError("LLM_API_KEY 未配置")
        url = f"{self.base_url}/chat/completions"
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
            "temperature": temperature,
            "max_tokens": max_tokens,
            "response_format": {"type": "json_object"},
        }
        resp = requests.post(
            url,
            headers={"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"},
            json=payload,
            timeout=90,
        )
        if resp.status_code != 200:
            raise RuntimeError(f"LLM 调用失败 {resp.status_code}: {resp.text[:200]}")
        content = resp.json()["choices"][0]["message"]["content"]
        return _parse_json(content)


def _parse_json(text: str) -> dict[str, Any]:
    text = text.strip()
    text = re.sub(r"^```(?:json)?\s*", "", text)
    text = re.sub(r"\s*```$", "", text)
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        start, end = text.find("{"), text.rfind("}")
        if start != -1 and end > start:
            return json.loads(text[start:end + 1])
        raise


def _quote_verified(quote: str, source: str) -> bool:
    if not quote or len(norm_key(quote)) < 15:
        return False
    q, s = norm_key(quote), norm_key(source)
    if q in s:
        return True
    q_tokens = set(q.split())
    s_tokens = set(s.split())
    if not q_tokens:
        return False
    return len(q_tokens & s_tokens) / len(q_tokens) >= 0.85


def _heuristic(context: str) -> dict[str, Any]:
    text = context.lower()
    dataset = any(w in text for w in ["dataset", "corpus", "benchmark", "data set"])
    method = any(w in text for w in ["we use", "we adopt", "we employ", "we follow", "based on", "our method", "our model"])
    extend = any(w in text for w in ["extend", "extension", "improve", "build upon", "augment", "further"])
    positive = any(w in text for w in ["effective", "efficient", "simple", "outperform", "improvement", "superior", "promising"])
    negative = any(w in text for w in ["limitation", "however", "fails", "degrade", "worse", "cannot"])
    if extend and method:
        ctype = "METHOD_EXTENSION"
    elif method and not dataset:
        ctype = "METHOD_ADOPTION"
    elif method and dataset:
        ctype = "METHOD_ADOPTION"
    elif dataset:
        ctype = "DATASET_REUSE_ONLY"
    elif positive:
        ctype = "POSITIVE_ASSESSMENT"
    elif negative:
        ctype = "NEGATIVE_OR_LIMITATION"
    else:
        ctype = "BACKGROUND_MENTION"
    return {
        "citation_type": ctype,
        "citation_types": [ctype],
        "stance": "POSITIVE" if positive else ("NEGATIVE" if negative else "NEUTRAL"),
        "evidence_quote": truncate(context, 240),
        "quote_location": "",
        "confidence": 0.35,
        "reasoning": "未配置大模型，使用关键词启发式规则，仅作占位。",
    }


def classify_citation(
    target: dict[str, Any],
    citing: dict[str, Any],
    context: str,
    expanded_context: str = "",
    llm: LLMClient | None = None,
) -> dict[str, Any]:
    llm = llm or LLMClient()
    if not llm.available:
        result = _heuristic(expanded_context or context)
        result["quote_verified"] = False
        return result

    prompt = f"""请判断下面这篇后续论文如何引用目标论文。

【目标论文】
标题：{target.get('title', '')}
作者：{', '.join(target.get('authors', [])[:8])}
年份：{target.get('year', '')}
摘要：{truncate(target.get('abstract', ''), 800)}

【引用论文】
标题：{citing.get('title', '')}
作者：{', '.join(citing.get('authors', [])[:8])}
年份：{citing.get('year', '')}

【引用上下文】
{truncate(context, 3000)}

【扩展上下文（仅供核对指代，不得超出其范围）】
{truncate(expanded_context, 3000)}

{TAXONOMY}

{RULES}

请输出 JSON，字段：
{{
  "citation_type": "七类之一",
  "citation_types": ["可多选"],
  "stance": "POSITIVE|NEUTRAL|NEGATIVE|UNCLEAR",
  "evidence_quote": "逐字摘录的原文片段",
  "quote_location": "在上下文中的大致位置，如第2句",
  "confidence": 0.0,
  "reasoning": "一句话说明判断依据"
}}"""
    data = llm.chat_json(prompt)
    quote = str(data.get("evidence_quote", ""))
    verified = _quote_verified(quote, context) or _quote_verified(quote, expanded_context)

    if not verified:
        retry_prompt = prompt + "\n\n注意：你上一次给出的 evidence_quote 无法在上下文中逐字回查。请重新摘录一段逐字存在的原文；若做不到，citation_type 必须为 UNKNOWN。"
        try:
            data = llm.chat_json(retry_prompt)
            quote = str(data.get("evidence_quote", ""))
            verified = _quote_verified(quote, context) or _quote_verified(quote, expanded_context)
        except Exception:
            verified = False

    ctype = str(data.get("citation_type", "UNKNOWN"))
    types = [str(x) for x in (data.get("citation_types") or [ctype])]
    types = [x for x in types if x in {
        "METHOD_ADOPTION", "METHOD_EXTENSION", "POSITIVE_ASSESSMENT",
        "DATASET_REUSE_ONLY", "BACKGROUND_MENTION", "NEGATIVE_OR_LIMITATION", "UNKNOWN",
    }] or ["UNKNOWN"]

    note = ""
    source_text = (context + " " + expanded_context).lower()
    dataset_only = any(w in source_text for w in ["dataset", "corpus", "benchmark", "data set"])
    method_words = any(w in source_text for w in ["method", "model", "framework", "approach", "algorithm", "system"])
    if "METHOD_ADOPTION" in types and dataset_only and not method_words:
        types = [t for t in types if t != "METHOD_ADOPTION"] + ["DATASET_REUSE_ONLY"]
        ctype = "DATASET_REUSE_ONLY"
        note = "规则修正：上下文只提到数据集，未见方法采用，已从 METHOD_ADOPTION 改为 DATASET_REUSE_ONLY。"

    if not verified:
        ctype = "UNKNOWN"
        types = ["UNKNOWN"]
        note = (note + " " if note else "") + "模型引文无法在原文中逐字回查，结论降级为 UNKNOWN，不计入正向证据。"
    elif ctype == "UNKNOWN" and not note:
        note = "模型判定为用途未知：" + str(data.get("reasoning", ""))[:220]

    return {
        "citation_type": ctype,
        "citation_types": list(dict.fromkeys(types)),
        "stance": str(data.get("stance", "UNCLEAR")),
        "evidence_quote": quote,
        "quote_location": str(data.get("quote_location", "")),
        "confidence": float(data.get("confidence", 0.0) or 0.0),
        "reasoning": str(data.get("reasoning", ""))[:500],
        "quote_verified": verified,
        "decision_note": note,
    }
