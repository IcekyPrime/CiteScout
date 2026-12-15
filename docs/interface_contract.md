# 接口契约（A → B / C）

前端与后端唯一需要对齐的是以下四份结构。字段名即 JSON 键名，枚举值必须原样使用。

## 1. 输入 `input.json`

```json
{
  "target": {
    "name": "俞凯",
    "institution": "Shanghai Jiao Tong University",
    "homepage": "",
    "orcid": "",
    "openalex_id": "",
    "aliases": ["Kai Yu"]
  },
  "scope": {
    "year_from": 2015,
    "year_to": 2026,
    "max_representative_works": 3,
    "max_citing_per_work": 6,
    "max_fulltext_per_work": 6
  },
  "focus": {
    "method_adoption": true,
    "positive_assessment": true,
    "research_extension": true,
    "notable_scholar_citation": true
  }
}
```

## 2. 输出 `RunResult`

```json
{
  "run_id": "run_20261207_214746_776e6d",
  "status": "completed",
  "scholar": {"name": "俞凯", "english_name": "Kai Yu", "institution": "Shanghai Jiao Tong University"},
  "representative_works": [],
  "citation_candidates": [],
  "evidence": [],
  "coverage": {},
  "decision_trace": [],
  "report_url": "outputs/run_xxx/report.html"
}
```

`representative_works[]` 关键字段：

| 字段 | 说明 |
|---|---|
| `paper_id` | Semantic Scholar ID 或 `seed:<hash>` |
| `title` / `authors` / `year` / `venue` | 基本信息 |
| `citation_count` | 被引次数，可能为 `null` |
| `teacher_role.author_position` / `total_authors` | 作者位置 |
| `teacher_role.is_first_author` | 是否第一作者 |
| `teacher_role.is_corresponding_author` | `true` / `false` / `null`（未知） |
| `selection_reasons` | 入选理由数组 |
| `candidate_count` | 本次实际核查的引用数 |

## 3. 证据 `Evidence`

| 字段 | 类型 | 说明 |
|---|---|---|
| `evidence_id` | string | `E01`、`E02`… |
| `target_paper_id` / `target_title` | string | 目标代表作 |
| `citing_paper_id` / `citing_title` | string | 引用论文 |
| `citing_authors` | string[] | 引用论文作者 |
| `citing_year` | int / null | 引用年份 |
| `citation_context` | string | 原文片段（逐字） |
| `context_position` | string | 如 `p.3, §Related Work` |
| `source_url` | string | 全文来源链接 |
| `paper_version` | string | `ACL Anthology 正式版` / `arXiv 预印本` 等 |
| `citation_type` | enum | 主分类 |
| `citation_types` | enum[] | 可多选 |
| `stance` | enum | `POSITIVE` / `NEUTRAL` / `NEGATIVE` / `UNCLEAR` |
| `verification_status` | enum | 见下 |
| `quote_verified` | bool | 引文是否能在原文回查 |
| `confidence` | float | 0–1 |
| `decision_note` | string | 规则修正或降级说明 |
| `author_honor_evidence` | string[] | 引用者头衔证据 |

`citation_type` 枚举：

```text
METHOD_ADOPTION | METHOD_EXTENSION | POSITIVE_ASSESSMENT |
DATASET_REUSE_ONLY | BACKGROUND_MENTION | NEGATIVE_OR_LIMITATION | UNKNOWN
```

`verification_status` 枚举：

```text
VERIFIED_FULLTEXT | PARTIAL_ABSTRACT_ONLY | FULLTEXT_UNAVAILABLE | NOT_CHECKED
```

## 4. 过程记录 `trace.jsonl`

每行一个事件：

```json
{
  "ts": "2026-12-07T21:48:18+08:00",
  "run_id": "run_...",
  "step": "LOCATE_CONTEXT",
  "target_id": "...",
  "action": "EXPAND_CONTEXT",
  "trigger": "引用上下文过短（182 字符）",
  "tool": "locate",
  "result": "扩展至 809 字符",
  "rationale": "上下文不足以判断引用性质，扩大前后文再分类。",
  "state_before": "short_context",
  "state_after": "expanded_context"
}
```

前端“过程与决策”页面建议只展示 `action` 非空的事件。

## 5. 覆盖统计 `Coverage`

| 字段 | 说明 |
|---|---|
| `works_selected` | 代表作数 |
| `candidates_found` / `candidates_deduped` / `candidates_selected` | 原始 / 去重后 / 最终核查 |
| `fulltext_attempted` / `fulltext_obtained` / `fulltext_parsed` | 全文获取漏斗 |
| `context_located` | 成功定位语境数 |
| `classified` | 完成分类数 |
| `positive_evidence` | 正向证据数 |
| `filtered_negative_or_background` | 过滤数 |
| `unknown_due_to_missing_fulltext` | 全文缺失导致未知 |
| `quote_verification_failed` | 引文回查失败 |
| `failed_sources` | 各来源失败次数 |
| `source_status` | 数据源可用性探测记录，例如 `acemap` 的 `available`、`reason`、`checked_at` |

## 6. 运行历史与持久化

- `GET /api/research` 同时返回内存中的运行和 `outputs/run_*` 下的历史运行；
- `GET /api/research/{run_id}` 在内存未命中时，从磁盘读取 `input.json`、`coverage.json`、`evidence.json`、`representative_works.json`、`scholar.json` 和 `trace.jsonl`；
- 因此后端重启后，已有历史 run 仍可通过原 `run_id` 打开；
- 未完成的 run（缺少 `coverage.json`）不会出现在历史列表中。
