# 陈露 学术影响力调研报告（系统原始输出）

> run_id：run_20261213_162448_f935f5  
> 生成时间：2026-12-13T16:29:13+08:00  
> 说明：本报告由 Scholar Citation Audit 系统自动生成，未经人工润色；人工修正须在附录中单独标明。

## 摘要

本次调研以 陈露（Lu Chen，Shanghai Jiao Tong University）为对象，时间范围 2015–2026 年，共筛选 3 篇代表作，追踪后续引用文献 18 篇，取得并解析全文 18 篇。

在可回查原文的材料中，识别出 0 条正向实质引用证据（方法采用、方法扩展或明确正面评价），12 条经正文核查后按规则过滤（仅数据复用、背景提及或负向讨论），6 条因全文缺失或引文无法回查而未能确认用途。

上述结论严格限定于本次实际核查的材料；未取得全文的文献不纳入正向统计，也不据此推断其不存在正向引用。

## 一、调研对象与范围

- 学者：陈露 / Lu Chen
- 机构：Shanghai Jiao Tong University（COAI / X-LANCE）
- 主页：https://coai-sjtu.github.io/
- 时间范围：2015–2026
- 代表作上限：3 篇
- 单篇代表作核查引用上限：6 篇
- 关注方向：{"method_adoption": true, "notable_scholar_citation": true, "positive_assessment": true, "research_extension": true}

## 二、数据源与方法

1. 学者身份与论文清单：优先使用课程学者库与 X-LANCE 官方论文数据；消歧依据为姓名、英文名、机构与作者列表位置。
2. 被引关系：Semantic Scholar Academic Graph API；OpenAlex 作为可选补充（未配置 Key 时自动降级）。
3. 全文获取顺序：ACL Anthology 正式版 → arXiv 预印本 → 出版社/机构开放获取版 → Unpaywall。
4. 引用语境定位：先在参考文献中匹配目标论文条目，再用编号或作者-年份在正文中定位，抽取上下文；上下文过短时自动扩展。
5. 引用性质判断：大模型仅依据给定上下文输出结构化判断，且要求逐字引文；引文无法在原文中回查时降级为 UNKNOWN。

## 三、代表作筛选

| 编号 | 代表作 | 年份 / 发表处 | 被引 | 作者角色 | 入选理由 |
|---|---|---|---|---|---|
| W01 | SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research | 2024 / AAAI | 190 | 第 7 / 8 位 | Semantic Scholar 被引 190 次；发表于 AAAI 2024；类型：基准/数据集（最多各保留 1 篇）；提供 arXiv 全文，可核查引用语境 |
| W02 | Schema-Guided Multi-Domain Dialogue State Tracking with Graph Attention Neural Networks | 2020 / AAAI | 148 | 第 1 / 6 位 | Semantic Scholar 被引 148 次；第一作者；发表于 AAAI 2020 |
| W03 | ACT-SQL: In-Context Learning for Text-to-SQL with Automatically-Generated Chain-of-Thought | 2023 / EMNLP | 135 | 第 3 / 5 位 | Semantic Scholar 被引 135 次；发表于 EMNLP 2023 |


筛选规则：按 Semantic Scholar 被引次数优先排序，其次参考会议/期刊层级与发表年份；预筛阶段综合考虑目标学者的署名位置与研究方向相关性。未取得被引数据的论文不直接排除，但在排序中处于劣势。

## 四、逐篇引用影响力分析


### W01 SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research

- 作者：Liangtai Sun, Yang Han, Zihan Zhao, Da Ma, Zhennan Shen, Baocai Chen, Lu Chen, Kai Yu
- 发表：AAAI 2024
- 被引：190
- 作者角色：作者列表第 7 位，共 8 位；来源：X-LANCE 官方论文数据。通讯作者标记需在论文首页或脚注中单独核验。
- 核查统计：候选 6 篇；取得全文 6 篇；正向证据 0 条；过滤 4 条；未确认 2 条。


本次未在该代表作的可核查引用中识别出正向实质证据。



**经正文核查后过滤**

| 证据 | 引用论文 | 性质 | 判定说明 |
|---|---|---|---|
| E02 | s1: Simple test-time scaling（2025） | 仅数据复用 | SciEval 仅作为数据集列表中的一项出现，被纳入其 59K 问题集合，未提及采用其方法或作出评价。 |
| E03 | OlympiadBench: A Challenging Benchmark for Promoting AGI with Olympiad-Level Bilingual Multimodal Scientific Problems（2024） | 背景提及 | 上下文仅客观描述SciEval的规模与领域，作为相关工作背景列举，未采用其方法、未使用其数据、也无实质评价。 |
| E04 | ReST-MCTS*: LLM Self-Training via Process Reward Guided Tree Search（2024） | 仅数据复用 | 上下文仅说明在 SciEval 基准上开展实验以评估 ReST-MCTS*，属于使用目标论文发布的评测基准，未提及采用其方法或对其评价。 |
| E06 | SciBench: Evaluating College-Level Scientific Problem-Solving Abilities of Large Language Models（2024） | 背景提及 | SciEval 仅作为对比表格中的一行被列出，无任何实质描述、使用或评价，属于背景性提及。 |



**未能确认用途**

| 证据 | 引用论文 | 状态 | 原因 |
|---|---|---|---|
| E01 | MathVista: Evaluating Mathematical Reasoning of Foundation Models in Visual Contexts（2024） | VERIFIED_FULLTEXT | 模型判定为用途未知：给定上下文仅为MathVista论文的标题与摘要开头，未出现对目标论文SciEval的任何提及、引用或描述，无法判断引用方式。 |
| E05 | The Virtual Lab of AI agents designs new SARS-CoV-2 nanobodies（2025） | VERIFIED_FULLTEXT | 模型判定为用途未知：上下文仅泛泛提及LLM回答科学问题的能力，未出现目标论文标题、作者或任何具体指代，无法判断后续论文如何引用目标论文。 |




### W02 Schema-Guided Multi-Domain Dialogue State Tracking with Graph Attention Neural Networks

- 作者：Lu Chen, Boer Lv, Chi Wang, Su Zhu, Bowen Tan, Kai Yu
- 发表：AAAI 2020
- 被引：148
- 作者角色：作者列表第 1 位，共 6 位；来源：X-LANCE 官方论文数据。通讯作者标记需在论文首页或脚注中单独核验。
- 核查统计：候选 6 篇；取得全文 6 篇；正向证据 0 条；过滤 4 条；未确认 2 条。


本次未在该代表作的可核查引用中识别出正向实质证据。



**经正文核查后过滤**

| 证据 | 引用论文 | 性质 | 判定说明 |
|---|---|---|---|
| E07 | A General Survey on Attention Mechanisms in Deep Learning（2021） | 背景提及 | 上下文仅以一句话将[69]作为多维注意力扩展图注意力网络用于对话状态跟踪的示例提及，未说明采用、扩展或评价目标论文的具体方法，属于背景性提及。 |
| E08 | A Simple Language Model for Task-Oriented Dialogue（2020） | 负向/局限 + 背景提及 | SST [8] 被列为对比基线，随后“All previous models”的表述将其归入使用双向编码器的方法，与 SimpleTOD 的单向解码器形成对照，属于基线对比并指出差异/局限。 |
| E11 | Recent advances and challenges in task-oriented dialog systems（2020） | 背景提及 | 上下文仅为参考文献条目，列出作者、标题、会议与页码，无任何实质描述、采用或评价，故判为背景性提及。 |
| E12 | LGESQL: Line Graph Enhanced Text-to-SQL Model with Mixed Local and Non-Local Relations（2021） | 背景提及 | 上下文仅以“(Chen et al., 2020a)”标注过平滑问题的出处，未描述目标论文的方法或给出实质评价，属于背景性引用；但该引用是否确指目标论文无法从上下文确认。 |



**未能确认用途**

| 证据 | 引用论文 | 状态 | 原因 |
|---|---|---|---|
| E09 | Graph Neural Networks for Natural Language Processing: A Survey（2023） | VERIFIED_FULLTEXT | 模型判定为用途未知：给定上下文仅讨论Zhu et al. (2019a)、Cai and Lam (2020b)及Shaw et al.的自注意力与边嵌入工作，未出现目标论文（Chen et al. 2020, SST）的标题、作者或方法描述，无法判断其引用方式。 |
| E10 | S oloist : BuildingTask Bots at Scale with Transfer Learning and Machine Teaching（2021） | VERIFIED_FULLTEXT | 模型判定为用途未知：上下文仅提及 Chen et al., 2019 的 HDSA，未出现目标论文（2020，SST）的标题、作者组合或方法描述，无法判断后续论文如何引用目标论文。 |




### W03 ACT-SQL: In-Context Learning for Text-to-SQL with Automatically-Generated Chain-of-Thought

- 作者：Hanchong Zhang, Ruisheng Cao, Lu Chen, Hongshen Xu, Kai Yu
- 发表：EMNLP 2023
- 被引：135
- 作者角色：作者列表第 3 位，共 5 位；来源：X-LANCE 官方论文数据。通讯作者标记需在论文首页或脚注中单独核验。
- 核查统计：候选 6 篇；取得全文 6 篇；正向证据 0 条；过滤 4 条；未确认 2 条。


本次未在该代表作的可核查引用中识别出正向实质证据。



**经正文核查后过滤**

| 证据 | 引用论文 | 性质 | 判定说明 |
|---|---|---|---|
| E13 | Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows（2025） | 背景提及 | 目标论文仅以“Zhang et al., 2023”形式出现在LLM-prompting方法列表中，无实质描述、采用或评价，属背景性提及。 |
| E14 | A Survey of Text-to-SQL in the Era of LLMs: Where Are We, and Where Are We Going?（2025） | 背景提及 | 目标论文仅作为表格中的一行被列出，标注了模型类型、编码方式、提示策略等属性，无实质描述、采用或评价，属于背景性提及。 |
| E16 | Synthesizing Text-to-SQL Data from Weak and Strong LLMs（2024） | 背景提及 | 上下文仅将 ACT-SQL 列为 prompting 基线方法并概述其自动生成 CoT 示例的做法，未表明采用、扩展或评价其方法，也无负面结果，属背景性提及。 |
| E17 | Data-Copilot: Bridging Billions of Data and Humans with Autonomous Workflow（2023） | 背景提及 | 目标论文仅作为应用LLM于Text2SQL和表格推理的研究之一被列举，无实质使用或评价。 |



**未能确认用途**

| 证据 | 引用论文 | 状态 | 原因 |
|---|---|---|---|
| E15 | A Survey on Employing Large Language Models for Text-to-SQL Tasks（2025） | VERIFIED_FULLTEXT | 模型判定为用途未知：上下文仅以编号列表形式提及若干工作将样本数据放入提示词，未指明目标论文是否属于该列表，也未给出任何实质描述或评价，无法判断引用方式。 |
| E18 | Large Language Model Enhanced Text-to-SQL Generation: A Survey（2024） | VERIFIED_FULLTEXT | 模型判定为用途未知：上下文仅以编号[113]等列举形式出现，未提及目标论文标题、作者或ACT-SQL方法，无法确认该编号是否对应目标论文，也无法判断引用性质。 |





## 五、覆盖统计

| 指标 | 数值 |
|---|---|
| 代表作数 | 3 |
| 有引用记录的代表作 | 3 |
| 检索到的候选引用（原始 / 去重后 / 最终核查） | 240 / 233 / 18 |
| 尝试获取全文 | 18 |
| 成功获取全文 | 18 |
| 成功解析全文 | 18 |
| 定位到引用语境 | 18 |
| 完成分类 | 18 |
| 正向证据 | 0 |
| 过滤（数据复用/背景/负向） | 12 |
| 全文缺失导致未知 | 0 |
| 引文回查失败 | 0 |

失败来源统计：{}

## 六、Agent 自主决策记录

| 时间 | 步骤 | 动作 | 触发 | 结果 |
|---|---|---|---|---|
| 2026-12-13T16:24:48+08:00 | RESOLVE_SCHOLAR | USE_REGISTRY | 输入学者：陈露 | resolved |
| 2026-12-13T16:25:34+08:00 | SELECT_WORKS | SELECT_TOP_N | 时间范围 2015-2026 | 选中 3 篇代表作 |
| 2026-12-13T16:25:34+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research | 来源 {'semanticscholar': 40, 'openalex': 40}；原始 80 条，去重后 78 条，选中 6 条 |
| 2026-12-13T16:25:39+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（175 字符） | 扩展至 802 字符 |
| 2026-12-13T16:25:41+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（134 字符） | 扩展至 595 字符 |
| 2026-12-13T16:25:44+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（160 字符） | 扩展至 997 字符 |
| 2026-12-13T16:25:51+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：Schema-Guided Multi-Domain Dialogue State Tracking with Graph Attention Neural Networks | 来源 {'semanticscholar': 40, 'openalex': 40}；原始 80 条，去重后 76 条，选中 6 条 |
| 2026-12-13T16:26:07+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（107 字符） | 扩展至 667 字符 |
| 2026-12-13T16:26:31+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（82 字符） | 扩展至 738 字符 |
| 2026-12-13T16:27:11+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（217 字符） | 扩展至 680 字符 |
| 2026-12-13T16:27:28+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（162 字符） | 扩展至 486 字符 |
| 2026-12-13T16:27:36+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（88 字符） | 扩展至 288 字符 |
| 2026-12-13T16:27:49+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（201 字符） | 扩展至 884 字符 |
| 2026-12-13T16:27:50+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：ACT-SQL: In-Context Learning for Text-to-SQL with Automatically-Generated Chain-of-Thought | 来源 {'semanticscholar': 40, 'openalex': 40}；原始 80 条，去重后 79 条，选中 6 条 |
| 2026-12-13T16:27:57+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（84 字符） | 扩展至 659 字符 |
| 2026-12-13T16:27:59+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（147 字符） | 扩展至 975 字符 |
| 2026-12-13T16:29:12+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（196 字符） | 扩展至 816 字符 |
| 2026-12-13T16:29:13+08:00 | STOP | STOP | 预算内的代表作与候选引用已处理完毕 | 共生成 18 条证据 |


## 七、局限与未知

- 时间范围内署名论文 82 篇；其中 22 篇有 arXiv 版本，全部纳入被引补全；另取 20 篇非 arXiv 论文按预筛分补全。
- 类型平衡规则：综述与基准/数据集类论文各最多保留 1 篇，其余名额优先给方法类论文，避免代表作全部由综述或榜单占据。
- 代表作排序规则：被引次数优先，其次会议/期刊层级与年份。
- 本次共有 0 篇候选引用因全文不可得标记为未知，未计入正向证据。
- 正向证据 0 条，均限定在已取得并解析全文的材料内。
- Semantic Scholar 的引用列表与开放获取链接存在覆盖偏差，可能遗漏部分引用。
- Acemap 当前无稳定公开 REST API，本次未将其作为引用证据来源，仅保留适配器与失败记录。

- 未被本次实际取得并解析的材料，不纳入结论范围。
- 全文缺失与“读过正文确认无正向引用”严格区分；前者标记为未知。
- 引用者名单中的知名学者只作为候选提示，未取得个人显性评价证据时不表述为“该学者评价了目标论文”。
- 预印本与正式版按 DOI / arXiv ID / 标题去重，同一论文的多处引用不重复计为多份独立支持。

## 附录：证据表

完整字段见同目录 `evidence.csv` 与 `evidence.json`。每条证据均可通过 `source_url` 与 `citation_context` 回查原文。