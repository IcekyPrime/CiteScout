# Skill：scholar-citation-audit

## 1. 用途

给定一位学者，系统完成以下闭环：

1. 学者身份消歧；
2. 梳理代表作；
3. 追踪代表作的后续引用论文；
4. 获取引用论文全文；
5. 在正文中定位引用语境；
6. 判断引用性质；
7. 回查逐字引文；
8. 输出中文调研报告、结构化证据表和决策轨迹。

这个 Skill 的目标不是给学者打一个“影响力分数”，而是回答：**哪些后续论文引用了这些代表作，以什么方式引用，结论能否回到原文。**

## 2. 输入

输入结构为 `ResearchRequest`：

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

字段说明：

| 字段 | 必需 | 说明 |
|---|---|---|
| `target.name` | 是 | 学者姓名 |
| `target.institution` | 推荐 | 机构，用于消歧；支持中英文、缩写和别名 |
| `target.aliases` / `orcid` | 可选 | 英文名、别名、ORCID，提升消歧准确率 |
| `scope.*` | 是 | 年份范围、代表作数、单篇核查引用数 |
| `focus.*` | 是 | 关注哪几类引用性质 |

## 3. 输出

返回 `RunResult`，并写入 `outputs/<run_id>/`：

| 文件 | 内容 |
|---|---|
| `input.json` | 本次输入，保证可复现 |
| `scholar.json` | 消歧后的学者信息 |
| `representative_works.json` | 代表作及筛选理由、作者角色 |
| `evidence.json` / `evidence.csv` | 结构化证据表 |
| `coverage.json` | 覆盖漏斗、数据源状态、局限说明 |
| `trace.jsonl` | 每一步决策及触发原因 |
| `raw_report.md` / `report.html` | 中文调研报告 |

## 4. 流程与现有代码的对应关系

| 步骤 | 做什么 | 对应实现 |
|---|---|---|
| 1. 消歧 | 学者库优先，未命中回退 OpenAlex / Semantic Scholar；机构别名归一化 | `backend.services.identity.resolve_scholar`、`backend.services.registry.Registry`、`backend.services.institutions` |
| 2. 选代表作 | 按被引、会议层级、年份、署名位置和方向相关性筛选 | `backend.services.works.select_representative_works` |
| 3. 追踪引用 | 查 Semantic Scholar，OpenAlex 可选补充；按 DOI / arXiv / 标题去重 | `backend.services.citations.find_citations` |
| 4. 取全文 | ACL Anthology → arXiv → 开放获取 → Unpaywall | `backend.services.fulltext.acquire_fulltext` |
| 5. 定位语境 | 先匹配参考文献，再按编号或作者-年份定位正文上下文 | `backend.services.locate.locate_context` |
| 6. 分类 | 大模型在给定上下文内输出七类引用性质，要求逐字引文 | `backend.services.classify.classify_citation` |
| 7. 回查 | 引文无法在原文中逐字找到时降级为 `UNKNOWN` | `backend.services.classify` 与 `Evidence.quote_verified` |
| 8. 汇总 | 生成覆盖统计、报告和证据表 | `backend.services.coverage.build_coverage`、`backend.services.report.render_reports` |
| 编排 | 串联以上步骤、写 trace、执行自主决策 | `backend.agent.workflow.run_research` |

## 5. 自主决策动作

Skill 运行时会根据中间证据触发以下动作，并写入 `trace.jsonl`：

| 动作 | 触发条件 | 作用 |
|---|---|---|
| `STOP_FOR_IDENTITY_REVIEW` | 学者身份匹配状态为 `needs_review` 或 `unresolved` | 保留候选并停止论文采集，等待人工核验 |
| `EXPAND_CONTEXT` | 引用上下文少于 220 字符 | 扩大前后文，避免断章取义 |
| `SEARCH_ALTERNATIVE_VERSION` | 全文获取失败 | 依次尝试 ACL、arXiv、开放获取、Unpaywall |
| `SKIP_DUE_TO_BUDGET` | 达到 `max_fulltext_per_work` | 剩余候选标记 `NOT_CHECKED`，不视为全文缺失，不计正向 |
| `RECLASSIFY` | 模型初判与原文证据冲突 | 按规则修正引用性质 |
| `STOP_FOR_THIS_PAPER` | 正文中定位不到引用语境 | 不强行分类，标记未知 |
| `STOP` | 预算内代表作和候选引用处理完毕 | 停止扩展，并在报告中声明“未发现不等于不存在” |

## 6. 运行方式

命令行：

```powershell
python -m backend.cli --scholar 俞凯 --works 3 --citations 6
```

Python 入口：

```python
from backend.agent.skills.scholar_citation_audit import run

result = run({
    "target": {"name": "俞凯", "institution": "Shanghai Jiao Tong University"},
    "scope": {"max_representative_works": 1, "max_citing_per_work": 2},
})
```

HTTP API：

```text
POST /api/research/run
```

## 7. 边界与局限

- **覆盖**：按预算抽样核查引用，不覆盖全部被引文献；`coverage.json` 会明确写出“未发现不等于不存在”。
- **全文**：未取得或无法解析的全文标记为 `FULLTEXT_UNAVAILABLE`；超出单篇全文核查预算的候选标记 `NOT_CHECKED`；两者都不纳入正向证据。
- **计数口径**：统计按主分类 `citation_type` 唯一归类；计入正向还要求正文已核查、定位到语境且 `quote_verified=true`，多标签 `citation_types` 不重复计数。
- **作者角色**：记录署名位次、是否第一作者与 `role_tier` 分档（`core_first` / `corresponding` / `participant` / `unverified`）；通讯作者仅在论文数据或正式版本明确标注时为 `true`，缺少依据时为 `null` 并显示“未核实”，不凭末位或倒数第二位署名推断。
- **引用性质**：大模型判断可能出错；系统通过逐字引文回查和规则修正降低误判，但仍需人工复核。
