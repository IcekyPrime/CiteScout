# 俞凯 学术影响力调研报告（系统原始输出）

> run_id：run_c195f06e2e  
> 生成时间：2026-12-11T18:35:09+08:00  
> 说明：本报告由 Scholar Citation Audit 系统自动生成，未经人工润色；人工修正须在附录中单独标明。

## 摘要

本次调研以 俞凯（Kai Yu，Shanghai Jiao Tong University）为对象，时间范围 2015–2026 年，共筛选 3 篇代表作，追踪后续引用文献 18 篇，取得并解析全文 14 篇。

在可回查原文的材料中，识别出 1 条正向实质引用证据（方法采用、方法扩展或明确正面评价），7 条经正文核查后按规则过滤（仅数据复用、背景提及或负向讨论），10 条因全文缺失或引文无法回查而未能确认用途。

上述结论严格限定于本次实际核查的材料；未取得全文的文献不纳入正向统计，也不据此推断其不存在正向引用。

## 一、调研对象与范围

- 学者：俞凯 / Kai Yu
- 机构：Shanghai Jiao Tong University（X-LANCE）
- 主页：https://x-lance.sjtu.edu.cn/~kaiyu/index_zh.html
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
| W01 | F5-TTS: A Fairytaler that Fakes Fluent and Faithful Speech with Flow Matching | 2025 / ACL | 721 | 第 7 / 8 位 | Semantic Scholar 被引 721 次；发表于 ACL 2025；提供 arXiv 全文，可核查引用语境 |
| W02 | SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research | 2024 / AAAI | 190 | 第 8 / 8 位 | Semantic Scholar 被引 190 次；末位作者（课题主导）；发表于 AAAI 2024；类型：基准/数据集（最多各保留 1 篇）；提供 arXiv 全文，可核查引用语境 |
| W03 | ACT-SQL: In-Context Learning for Text-to-SQL with Automatically-Generated Chain-of-Thought | 2023 / EMNLP | 136 | 第 5 / 5 位 | Semantic Scholar 被引 136 次；末位作者（课题主导）；发表于 EMNLP 2023 |


筛选规则：按 Semantic Scholar 被引次数优先排序，其次参考会议/期刊层级与发表年份；预筛阶段综合考虑目标学者的署名位置与研究方向相关性。未取得被引数据的论文不直接排除，但在排序中处于劣势。

## 四、逐篇引用影响力分析


### W01 F5-TTS: A Fairytaler that Fakes Fluent and Faithful Speech with Flow Matching

- 作者：Yushen Chen, Zhikang Niu, Ziyang Ma, Keqi Deng, Chunhui Wang, Jian Zhao, Kai Yu, Xie Chen
- 发表：ACL 2025
- 被引：721
- 作者角色：作者列表第 7 位，共 8 位；来源：X-LANCE 官方论文数据。通讯作者标记需在论文首页或脚注中单独核验。
- 核查统计：候选 6 篇；取得全文 5 篇；正向证据 1 条；过滤 3 条；未确认 2 条。


**正向实质引用证据**

| 证据 | 引用论文 | 性质 | 原文片段 | 位置 |
|---|---|---|---|---|
| E05 | Beyond Intelligibility: Minute-Long Lip-to-Speech（2026） | 方法扩展 + 方法采用 | G). Lip and text-to-speech (LTTS). LTTS is a flowmatching TTS model initialized from F5-TTS [14]. It is conditioned on the corrected text, the lip motion m, and a reference... | p.6 |



**经正文核查后过滤**

| 证据 | 引用论文 | 性质 | 判定说明 |
|---|---|---|---|
| E01 | Reveal Time Distribution Distillation: Accelerating Masked Diffusion Text to Speech（2026） | 背景提及 | 上下文只将 F5-TTS 列为跨模型家族对照的外部系统之一；此处既未说明采用它的方法，也未明确评价其优劣。后文“RTD-8 improves every English quality metric over both external systems”只能间接暗示它是比较基线，但未指明 F5-TTS 的具体不足，因此判为背景性提及。 |
| E03 | Alania-2: Turkish text-to-speech with instant and fine-tuned voice cloning（2026） | 背景提及 | 在相关工作综述中仅以一句话客观描述 F5-TTS 无需显式文本-语音对齐的特性，未见采用、改造、数据集复用或负面评价，属于背景性提及。 |
| E06 | To Vowelize or Not? Inference-Time Diacritization for Zero-Shot Saudi Arabic Text-to-Speech（2026） | 背景提及 | 上下文仅在相关工作列举中把F5-TTS归入使用flow matching的非自回归TTS模型，没有采用、改造或对其评价，属于背景性提及。 |



**未能确认用途**

| 证据 | 引用论文 | 状态 | 原因 |
|---|---|---|---|
| E02 | Beyond Known Speakers: Enhancing Spoofing Detection Generalization with VIVED（2026） | FULLTEXT_UNAVAILABLE | 未取得可解析全文，引用用途未知，不计入正向证据。 |
| E04 | Beyond Hard Transcripts: A Continuous Interface to Pre-trained TTS for Dysarthric Speech Reconstruction（2026） | VERIFIED_FULLTEXT | 模型判定为用途未知：上下文只提到 F5R-TTS [27,28] 将 GRPO 用于 flow-matching TTS，未明确提及 F5-TTS，无法确认 [27,28] 是否指目标论文，也无法判断其引用方式。 |




### W02 SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research

- 作者：Liangtai Sun, Yang Han, Zihan Zhao, Da Ma, Zhennan Shen, Baocai Chen, Lu Chen, Kai Yu
- 发表：AAAI 2024
- 被引：190
- 作者角色：作者列表第 8 位，共 8 位；来源：X-LANCE 官方论文数据。通讯作者标记需在论文首页或脚注中单独核验。 该文为末位作者，通常对应通讯作者，但元数据未直接标注。
- 核查统计：候选 6 篇；取得全文 5 篇；正向证据 0 条；过滤 3 条；未确认 3 条。


本次未在该代表作的可核查引用中识别出正向实质证据。



**经正文核查后过滤**

| 证据 | 引用论文 | 性质 | 判定说明 |
|---|---|---|---|
| E08 | PolyReal: A Benchmark for Real-World Polymer Science Workflows（2026） | 背景提及 | SciEval 仅作为早期科学基准之一被列举，用以说明其聚焦文本科学知识，无采用、扩展或正面/负面评价。 |
| E10 | K-Bench: measuring model performance on real scientific agent requests（2026） | 背景提及 | 该句仅在知识/考试类基准的相关工作综述中以一句话客观描述 SciEval 的定位，未采用其方法、未使用其数据集，也无显式正负评价。 |
| E12 | SciLENS: RL-Driven Autonomous Agents for Scientific Localized Evidence Navigation and Synthesis（2026） | 背景提及 | 目标论文仅以 (Sun et al., 2024) 形式与 Zhang et al., 2024 并列出现在关于科学文献增长与研究挑战的背景陈述中，没有对其方法、数据集或结果作任何实质描述或评价。 |



**未能确认用途**

| 证据 | 引用论文 | 状态 | 原因 |
|---|---|---|---|
| E07 | The Hitchhiker’s Guide to Autonomous Research: A Survey of Scientific Agents（2026） | FULLTEXT_UNAVAILABLE | 未取得可解析全文，引用用途未知，不计入正向证据。 |
| E09 | Are We Measuring Scientific Intelligence? Rethinking the Evaluation of AI Scientists（2026） | VERIFIED_FULLTEXT | 模型判定为用途未知：上下文仅以引用编号罗列基准类别，未给出编号与目标论文的对应关系，也无任何关于 SciEval 的实质描述或评价，无法判断引用性质。 |
| E11 | SCICONVBENCH: Benchmarking LLMs on Multi-Turn Clarification for Task Formulation in Computational Science（2026） | VERIFIED_FULLTEXT | 模型判定为用途未知：该句以编号组 [64, 60, 61, 42, 14] 概述“多数科学基准假设完整问题表述”，上下文未给出编号与目标论文 SciEval 的对应关系，无法确定目标论文是否被引及如何被引，故判为 UNKNOWN。 |




### W03 ACT-SQL: In-Context Learning for Text-to-SQL with Automatically-Generated Chain-of-Thought

- 作者：Hanchong Zhang, Ruisheng Cao, Lu Chen, Hongshen Xu, Kai Yu
- 发表：EMNLP 2023
- 被引：136
- 作者角色：作者列表第 5 位，共 5 位；来源：X-LANCE 官方论文数据。通讯作者标记需在论文首页或脚注中单独核验。 该文为末位作者，通常对应通讯作者，但元数据未直接标注。
- 核查统计：候选 6 篇；取得全文 4 篇；正向证据 0 条；过滤 1 条；未确认 5 条。


本次未在该代表作的可核查引用中识别出正向实质证据。



**经正文核查后过滤**

| 证据 | 引用论文 | 性质 | 判定说明 |
|---|---|---|---|
| E14 | A systematic review of natural language interfaces for databases（2026） | 背景提及 | 上下文仅把 ACT-SQL 与 QDecomp 并列为采用 few-shot 学习引导 schema linking、强调示例构造的代表性工作，属描述性背景提及，未采用其方法、未做扩展，也无显式正负面评价。 |



**未能确认用途**

| 证据 | 引用论文 | 状态 | 原因 |
|---|---|---|---|
| E13 | SchemaRAG: A Schema-aware Retrieval-Augmented Generation Framework for Text-to-SQL（2026） | FULLTEXT_UNAVAILABLE | 未取得可解析全文，引用用途未知，不计入正向证据。 |
| E15 | ErrorLLM: Modeling SQL Errors for Text-to-SQL Refinement（2026） | VERIFIED_FULLTEXT | 模型判定为用途未知：给定上下文仅为参考文献列表片段，提及的是 Structure-Grounded Pretraining 与 C3 等其他工作，完全没有出现目标论文 ACT-SQL 的标题、作者或任何实质描述，无法判断引用方式。 |
| E16 | A robust natural language text-to-SQL generation framework with dynamic strategies based on LLMs（2026） | VERIFIED_FULLTEXT | 已取得全文，但未能定位到明确引用语境，标记未知。 |
| E17 | A systematic survey of LLM-based text-to-SQL: methodologies, security vulnerabilities, and future challenges（2026） | FULLTEXT_UNAVAILABLE | 未取得可解析全文，引用用途未知，不计入正向证据。 |
| E18 | Decomposition-Driven Multi-Table Retrieval and Reasoning for Numerical Question Answering（2026） | VERIFIED_FULLTEXT | 已取得全文，但未能定位到明确引用语境，标记未知。 |





## 五、覆盖统计

| 指标 | 数值 |
|---|---|
| 代表作数 | 3 |
| 有引用记录的代表作 | 3 |
| 检索到的候选引用（原始 / 去重后 / 最终核查） | 120 / 120 / 18 |
| 尝试获取全文 | 18 |
| 成功获取全文 | 14 |
| 成功解析全文 | 14 |
| 定位到引用语境 | 12 |
| 完成分类 | 12 |
| 正向证据 | 1 |
| 过滤（数据复用/背景/负向） | 7 |
| 全文缺失导致未知 | 4 |
| 引文回查失败 | 2 |

失败来源统计：{"open_access": 4}

## 六、Agent 自主决策记录

| 时间 | 步骤 | 动作 | 触发 | 结果 |
|---|---|---|---|---|
| 2026-12-11T18:34:22+08:00 | RESOLVE_SCHOLAR | USE_REGISTRY | 输入学者：俞凯 | resolved |
| 2026-12-11T18:34:34+08:00 | SELECT_WORKS | SELECT_TOP_N | 时间范围 2015-2026 | 选中 3 篇代表作 |
| 2026-12-11T18:34:34+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：F5-TTS: A Fairytaler that Fakes Fluent and Faithful Speech with Flow Matching | 来源 {'semanticscholar': 40}；原始 40 条，去重后 40 条，选中 6 条 |
| 2026-12-11T18:34:34+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（153 字符） | 扩展至 554 字符 |
| 2026-12-11T18:34:39+08:00 | ACQUIRE_FULLTEXT | SEARCH_ALTERNATIVE_VERSION | 全文获取失败：Beyond Known Speakers: Enhancing Spoofing Detection Generalization with VIVED | FAILED |
| 2026-12-11T18:34:39+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（92 字符） | 扩展至 535 字符 |
| 2026-12-11T18:34:41+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（186 字符） | 扩展至 692 字符 |
| 2026-12-11T18:34:44+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（62 字符） | 扩展至 299 字符 |
| 2026-12-11T18:34:48+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research | 来源 {'semanticscholar': 40}；原始 40 条，去重后 40 条，选中 6 条 |
| 2026-12-11T18:34:50+08:00 | ACQUIRE_FULLTEXT | SEARCH_ALTERNATIVE_VERSION | 全文获取失败：The Hitchhiker’s Guide to Autonomous Research: A Survey of Scientific Agents | FAILED |
| 2026-12-11T18:34:53+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（185 字符） | 扩展至 749 字符 |
| 2026-12-11T18:35:01+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（217 字符） | 扩展至 1075 字符 |
| 2026-12-11T18:35:03+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：ACT-SQL: In-Context Learning for Text-to-SQL with Automatically-Generated Chain-of-Thought | 来源 {'semanticscholar': 40}；原始 40 条，去重后 40 条，选中 6 条 |
| 2026-12-11T18:35:04+08:00 | ACQUIRE_FULLTEXT | SEARCH_ALTERNATIVE_VERSION | 全文获取失败：SchemaRAG: A Schema-aware Retrieval-Augmented Generation Framework for Text-to-SQL | FAILED |
| 2026-12-11T18:35:04+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（128 字符） | 扩展至 929 字符 |
| 2026-12-11T18:35:06+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（101 字符） | 扩展至 346 字符 |
| 2026-12-11T18:35:08+08:00 | LOCATE_CONTEXT | STOP_FOR_THIS_PAPER | 正文中未定位到目标论文的引用语境 | context_not_found |
| 2026-12-11T18:35:09+08:00 | ACQUIRE_FULLTEXT | SEARCH_ALTERNATIVE_VERSION | 全文获取失败：A systematic survey of LLM-based text-to-SQL: methodologies, security vulnerabilities, and future challenges | FAILED |
| 2026-12-11T18:35:09+08:00 | LOCATE_CONTEXT | STOP_FOR_THIS_PAPER | 正文中未定位到目标论文的引用语境 | context_not_found |
| 2026-12-11T18:35:09+08:00 | STOP | STOP | 预算内的代表作与候选引用已处理完毕 | 共生成 18 条证据 |


## 七、局限与未知

- 时间范围内署名论文 265 篇；其中 51 篇有 arXiv 版本，全部纳入被引补全；另取 20 篇非 arXiv 论文按预筛分补全。
- 类型平衡规则：综述与基准/数据集类论文各最多保留 1 篇，其余名额优先给方法类论文，避免代表作全部由综述或榜单占据。
- 代表作排序规则：被引次数优先，其次会议/期刊层级与年份。
- 本次共有 4 篇候选引用因全文不可得标记为未知，未计入正向证据。
- 正向证据 1 条，均限定在已取得并解析全文的材料内。
- Semantic Scholar 的引用列表与开放获取链接存在覆盖偏差，可能遗漏部分引用。
- Acemap 当前无稳定公开 REST API，本次未将其作为引用证据来源，仅保留适配器与失败记录。

- 未被本次实际取得并解析的材料，不纳入结论范围。
- 全文缺失与“读过正文确认无正向引用”严格区分；前者标记为未知。
- 引用者名单中的知名学者只作为候选提示，未取得个人显性评价证据时不表述为“该学者评价了目标论文”。
- 预印本与正式版按 DOI / arXiv ID / 标题去重，同一论文的多处引用不重复计为多份独立支持。

## 附录：证据表

完整字段见同目录 `evidence.csv` 与 `evidence.json`。每条证据均可通过 `source_url` 与 `citation_context` 回查原文。