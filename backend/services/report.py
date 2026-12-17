from __future__ import annotations

import re
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlsplit

from jinja2 import Environment, FileSystemLoader, select_autoescape

from backend.config import settings
from backend.schemas import Coverage, Evidence, RepresentativeWork, ResearchRequest
from backend.services.classify import _quote_verified
from backend.services.coverage import is_filtered_evidence, is_positive_evidence
from backend.utils import write_json

TYPE_LABELS = {
    "METHOD_ADOPTION": "方法采用",
    "METHOD_EXTENSION": "方法扩展",
    "POSITIVE_ASSESSMENT": "正面评价",
    "DATASET_REUSE_ONLY": "仅数据复用",
    "BACKGROUND_MENTION": "背景提及",
    "NEGATIVE_OR_LIMITATION": "负向/局限",
    "UNKNOWN": "用途未知",
}

ROLE_TIER_LABELS = {
    "core_first": "核心代表作（第一作者）",
    "corresponding": "通讯代表作",
    "participant": "参与论文",
    "unverified": "署名待核",
}


def _type_label(value: str) -> str:
    return TYPE_LABELS.get(value, value)


def _role_label(value: str) -> str:
    return ROLE_TIER_LABELS.get(value, value or "署名待核")


def _corresponding_label(value: bool | None) -> str:
    if value is True:
        return "是"
    if value is False:
        return "否"
    return "未核实"


FOCUS_TYPES = {
    "method_adoption": "METHOD_ADOPTION",
    "research_extension": "METHOD_EXTENSION",
    "positive_assessment": "POSITIVE_ASSESSMENT",
    "notable_scholar_citation": "署名身份",
}


def _safe_url(value):
    try:
        url = urlsplit(value or "")
        return value if url.scheme in {"http", "https"} and url.hostname else ""
    except ValueError:
        return ""


def _scope_record(request, scholar, works, evidence, coverage, trace):
    limits = request.scope
    return {
        "年份": f"{limits.year_from}–{limits.year_to}",
        "身份解析来源": scholar.get("identity_method") or "未记录",
        "入选论文来源": sorted({w.source for w in works if w.source}),
        "引用检索实录": [f"{e.target_id}：{e.result}" for e in trace if e.action == "QUERY_CITATIONS"],
        "来源状态": coverage.source_status,
        "已取得全文来源": sorted({urlsplit(e.source_url).hostname for e in evidence if _safe_url(e.source_url) and e.verification_status == 'VERIFIED_FULLTEXT'}),
        "代表作排序": ("按被引数降序" if any("Semantic Scholar 作者记录" in reason for w in works for reason in w.selection_reasons) else "种子预筛依据发表处、署名、年份；最终按被引数、发表处层级、年份降序，综述及基准各至多一篇；范围内有可核实的第一作者论文时保留一席，不改变入选论文的排序"),
        "引用候选排序": "去重后按总分降序：有开放全文线索加 4 分，被引次数 / 100（最多 3 分）" + ("，每位已核实头衔作者加 3 分" if request.focus.notable_scholar_citation else "，不使用头衔加分"),
        "全文失败来源及次数": coverage.failed_sources,
        "代表作上限（篇）": limits.max_representative_works,
        "每篇引用候选上限（篇）": limits.max_citing_per_work,
        "每篇尝试全文上限（篇）": limits.max_fulltext_per_work,
        "分类文献独立硬上限（篇）": "无；受候选、全文和模型调用预算约束",
        "模型调用预算（次，含重试）": limits.max_model_calls,
        "实际模型调用（次，含重试）": coverage.model_calls,
        "OpenAlex 引用候选开关（不影响身份解析）": limits.use_openalex_citations,
        "GitHub 调查开关": limits.investigate_github,
        "GitHub 高星阈值": limits.github_min_stars,
        "外部影响调查开关（HF/社区/产业界引用线索）": limits.investigate_external,
    }


def _findings(evs, run_id):
    findings, honors = [], []
    for e in evs:
        ref = f"[{run_id}/{e.evidence_id}]"
        for h in e.honor_checks:
            if str(h.get("status", "")).lower() != "verified" or not h.get("name") or not _safe_url(h.get("source_url")):
                continue
            text = f"《{e.citing_title}》署名作者中有 {h['name']}（{h.get('title') or '头衔未记录'}）；署名不等于个人表态。{ref}"
            honors.append((text, h['source_url']))
            findings.append(("署名身份", text))
        if not (is_positive_evidence(e) or is_filtered_evidence(e)) or not e.quote_verified or not _quote_verified(e.verified_quote, e.citation_context):
            continue
        # Keep the original wording (including negation and experimental conditions).
        sentences = re.split(r"(?<=[。！？])(?=\S)|(?<=[.!?。！？])\s+(?=[A-Z\u4e00-\u9fff])", e.verified_quote.strip())
        quotation = " ".join(f"“{sentence}”{ref}" for sentence in sentences if sentence)
        label = _type_label(e.citation_type)
        # Extract only an explicit affirmative relation; otherwise retain the quote without paraphrasing.
        relation = re.fullmatch(
            r"(?:we|our (?:study|model|method|system))\s+(use[sd]?|adopt(?:s|ed)?|employ(?:s|ed)?|extend(?:s|ed)?)\s+"
            r"([^.!?;]+?)(?:\s+((?:only\s+)?(?:for|when|under|on|in order to)\s+[^.!?;]+))?[.!?]?",
            sentences[0].strip(), re.I,
        )
        summary = ""
        if relation and len(sentences) == 1 and e.citation_type in {"METHOD_ADOPTION", "METHOD_EXTENSION"}:
            verb, obj, condition = relation.groups()
            action = "扩展" if verb.lower().startswith("extend") else "采用"
            if (action == "扩展") == (e.citation_type == "METHOD_EXTENSION") and not re.search(r"\b(?:not|never|but|except|only)\b", obj, re.I):
                boundary = f"；原句限定为“{condition}”" if condition else "；短引未单列适用条件"
                summary = f"《{e.citing_title}》{action}的对象是“{obj}”{boundary}。{ref} "
        findings.append((e.citation_type, f"{summary}《{e.citing_title}》中的{label}依据：{quotation}"))
    return findings, honors


def render_reports(
    out_dir: Path,
    run_id: str,
    generated_at: str,
    request: ResearchRequest,
    scholar: dict,
    works: list[RepresentativeWork],
    evidence: list[Evidence],
    coverage: Coverage,
    trace: list,
    notes: list[str],
    work_stats: dict[str, dict],
) -> tuple[Path, Path]:
    env = Environment(
        loader=FileSystemLoader(str(settings.templates_dir)),
        autoescape=select_autoescape(["html.j2", "html", "xml"]),
        trim_blocks=False,
        lstrip_blocks=False,
    )
    env.filters["type_label"] = _type_label
    env.filters["role_label"] = _role_label
    env.filters["corresponding_label"] = _corresponding_label

    by_target: dict[str, list[Evidence]] = defaultdict(list)
    for e in evidence:
        by_target[e.target_paper_id].append(e)

    env.filters["safe_url"] = _safe_url
    env.policies['json.dumps_kwargs'] = {'ensure_ascii': False, 'sort_keys': False}
    scope_record = _scope_record(request, scholar, works, evidence, coverage, trace)
    enabled = [label for key, label in FOCUS_TYPES.items() if getattr(request.focus, key)]
    all_findings = []
    work_rows = []
    for w in works:
        evs = by_target.get(w.paper_id, [])
        positive = [e for e in evs if is_positive_evidence(e)]
        filtered = [e for e in evs if is_filtered_evidence(e)]
        unknown = [e for e in evs if e not in positive and e not in filtered]
        abstract_sentences = re.split(r"(?<=[.!?。！？])\s+|(?<=[。！？])(?=\S)", w.abstract.strip())
        contribution = next((s for s in abstract_sentences if re.search(
            r"\b(?:we|this (?:paper|work|study))\s+(?:propos(?:e|es)|introduc(?:e|es)|present[s]?|develop[s]?|releas(?:e|es)|demonstrat(?:e|es))\b|(?:本文|我们)(?:提出|发布|开发|构建)", s, re.I)), '')
        findings, honors = _findings(evs, run_id)
        findings.sort(key=lambda item: item[0] not in enabled)
        all_findings.extend((label, w.title, text) for label, text in findings)
        work_rows.append(
            {
                "work": w,
                "contribution": contribution,
                "abstract_ref": f"{run_id}/representative_works.json#{w.paper_id}/abstract",
                "findings": findings,
                "honors": honors,
                "evidence_refs": ", ".join(f"{run_id}/{e.evidence_id}" for e in evs) or f"{run_id}：无证据条目",
                "has_contribution": any(t in TYPE_LABELS and t in FOCUS_TYPES.values() for t, _ in findings),
                "positive": positive,
                "filtered": filtered,
                "unknown": unknown,
                "fulltext_obtained": work_stats.get(w.paper_id, {}).get("fulltext_obtained", 0),
            }
        )

    positive_all = [e for e in evidence if is_positive_evidence(e)]
    filtered_all = [e for e in evidence if is_filtered_evidence(e)]
    stats = {
        "positive": len(positive_all),
        "filtered": len(filtered_all),
        "unknown": len(evidence) - len(positive_all) - len(filtered_all),
    }

    context = {
        "scope_record": scope_record,
        "focus_labels": [_type_label(label) for label in enabled],
        "highlights": sorted(all_findings, key=lambda item: item[0] not in enabled)[:5],
        "focus_matches": any(label in enabled for label, _, _ in all_findings),
        "run_id": run_id,
        "generated_at": generated_at,
        "request": request,
        "focus": request.focus.model_dump(),
        "scholar": scholar,
        "works": works,
        "work_rows": work_rows,
        "evidence": evidence,
        "coverage": coverage,
        "trace": trace,
        "notes": notes,
        "stats": stats,
    }

    md = env.get_template("report.md.j2").render(**context)
    html = env.get_template("report.html.j2").render(**context)
    md_path = out_dir / "raw_report.md"
    html_path = out_dir / "report.html"
    md_path.write_text(md, encoding="utf-8")
    html_path.write_text(html, encoding="utf-8")
    write_json(out_dir / "input.json", {**request.model_dump(mode="json"), "investigation_scope": scope_record})
    return md_path, html_path
