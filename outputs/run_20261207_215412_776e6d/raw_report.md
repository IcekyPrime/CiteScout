# 俞凯 学术影响力调研报告（系统原始输出）

> run_id：run_20261207_215412_776e6d  
> 生成时间：2026-12-07T21:57:10+08:00  
> 说明：本报告由 Scholar Citation Audit 系统自动生成，未经人工润色；人工修正须在附录中单独标明。

## 摘要

本次调研以 俞凯（Kai Yu，Shanghai Jiao Tong University）为对象，时间范围 2015–2026 年，共筛选 3 篇代表作，追踪后续引用文献 18 篇，取得并解析全文 15 篇。

在可回查原文的材料中，识别出 1 条正向实质引用证据（方法采用、方法扩展或明确正面评价），11 条经正文核查后按规则过滤（仅数据复用、背景提及或负向讨论），6 条因全文缺失或引文无法回查而未能确认用途。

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
| W01 | F5-TTS: A Fairytaler that Fakes Fluent and Faithful Speech with Flow Matching | 2025 / ACL | 709 | 第 7 / 8 位 | Semantic Scholar 被引 709 次；发表于 ACL 2025；提供 arXiv 全文，可核查引用语境 |
| W02 | SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research | 2024 / AAAI | 190 | 第 8 / 8 位 | Semantic Scholar 被引 190 次；末位作者（课题主导）；发表于 AAAI 2024；类型：基准/数据集（最多各保留 1 篇）；提供 arXiv 全文，可核查引用语境 |
| W03 | ACT-SQL: In-Context Learning for Text-to-SQL with Automatically-Generated Chain-of-Thought | 2023 / EMNLP | 135 | 第 5 / 5 位 | Semantic Scholar 被引 135 次；末位作者（课题主导）；发表于 EMNLP 2023 |


筛选规则：按 Semantic Scholar 被引次数优先排序，其次参考会议/期刊层级与发表年份；预筛阶段综合考虑目标学者的署名位置与研究方向相关性。未取得被引数据的论文不直接排除，但在排序中处于劣势。

## 四、逐篇引用影响力分析


### W01 F5-TTS: A Fairytaler that Fakes Fluent and Faithful Speech with Flow Matching

- 作者：Yushen Chen, Zhikang Niu, Ziyang Ma, Keqi Deng, Chunhui Wang, Jian Zhao, Kai Yu, Xie Chen
- 发表：ACL 2025
- 被引：709
- 作者角色：作者列表第 7 位，共 8 位；来源：X-LANCE 官方论文数据。通讯作者标记需在论文首页或脚注中单独核验。
- 核查统计：候选 6 篇；取得全文 6 篇；正向证据 1 条；过滤 5 条；未确认 0 条。


**正向实质引用证据**

| 证据 | 引用论文 | 性质 | 原文片段 | 位置 |
|---|---|---|---|---|
| E06 | Do Fillers Reveal Generator Fingerprints? Shared Traces, Condition Shift and Transfer in Speech Deepfake Attribution（2026） | 方法采用 | Three generator families. Arm 1, vocoders: each real segment is re-synthesised by HiFi-GAN [24], the v2 checkpoint of BigVGAN [25], Vocos [26], EnCodec (6 kbps) [27] and DAC... | p.3 |



**经正文核查后过滤**

| 证据 | 引用论文 | 性质 | 判定说明 |
|---|---|---|---|
| E01 | Ruby-OPD: Enhancing Pronunciation Controllability and Accuracy for Flow-Matching Text-to-Speech via On-Policy Distillation（2026） | 背景提及 | 目标论文仅可能作为非自回归零样本TTS范式引用列表[9-12]中的一项被背景性提及，上下文未给出具体描述、采用或评价，无法确认具体指代。 |
| E02 | Learning to Speak Before Learning to Read: Conversational Speech Pretraining for Text-to-Speech（2026） | 背景提及 | 该句仅对F5-TTS的架构作中性描述，用于相关工作背景，未采用、扩展或评价其方法。 |
| E03 | EmoPilot: Label-Free Emotion Cue Prediction for Zero-Shot Text-to-Speech（2026） | 负向/局限 + 背景提及 | 上下文明确指出F5-TTS在情感相关副语言细节上缺乏细粒度控制，属于对其局限性的负面提及，用于引出后续情感可控TTS的动机。 |
| E04 | Reveal Time Distribution Distillation: Accelerating Masked Diffusion Text to Speech（2026） | 背景提及 | F5-TTS 仅与其他系统并列提及以说明跨家族竞争力，无实质采用、扩展或评价。 |
| E05 | Dr.EMO: De-biased Reward Optimization for Emotionally Expressive Text-to-Speech（2026） | 背景提及 | 目标论文仅作为TTS领域里程碑式进展的并列引用之一出现在引言背景句中，无实质描述、采用或评价。 |





### W02 SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research

- 作者：Liangtai Sun, Yang Han, Zihan Zhao, Da Ma, Zhennan Shen, Baocai Chen, Lu Chen, Kai Yu
- 发表：AAAI 2024
- 被引：190
- 作者角色：作者列表第 8 位，共 8 位；来源：X-LANCE 官方论文数据。通讯作者标记需在论文首页或脚注中单独核验。 该文为末位作者，通常对应通讯作者，但元数据未直接标注。
- 核查统计：候选 6 篇；取得全文 5 篇；正向证据 0 条；过滤 5 条；未确认 1 条。


本次未在该代表作的可核查引用中识别出正向实质证据。



**经正文核查后过滤**

| 证据 | 引用论文 | 性质 | 判定说明 |
|---|---|---|---|
| E08 | PolyReal: A Benchmark for Real-World Polymer Science Workflows（2026） | 背景提及 | SciEval 仅作为早期基于文本的科学知识基准之一被列举，无实质使用或评价。 |
| E09 | K-Bench: measuring model performance on real scientific agent requests（2026） | 背景提及 | 该引用仅将 SciEval 作为科学评测基准系列中的一项进行描述性列举，未采用其方法、未使用其数据，也未作正面或负面评价。 |
| E10 | SCICONVBENCH: Benchmarking LLMs on Multi-Turn Clarification for Task Formulation in Computational Science（2026） | 背景提及 | 目标论文仅作为“多数科学基准假设完整问题表述”这一背景性论断的引用之一出现在多篇并列引用中，上下文未指明其具体方法、数据集或评价，无法确认实质使用或评价。 |
| E11 | Are We Measuring Scientific Intelligence? Rethinking the Evaluation of AI Scientists（2026） | 背景提及 | 目标论文很可能属于被列举的“科学知识”或“问答”基准之一，但上下文未明确指代，仅作背景性列举，无实质使用或评价。 |
| E12 | SciLENS: RL-Driven Autonomous Agents for Scientific Localized Evidence Navigation and Synthesis（2026） | 背景提及 | 目标论文仅作为引言中关于科学文献增长与认知挑战的背景性引用之一（Sun et al., 2024），无实质使用或评价。 |



**未能确认用途**

| 证据 | 引用论文 | 状态 | 原因 |
|---|---|---|---|
| E07 | The Hitchhiker’s Guide to Autonomous Research: A Survey of Scientific Agents（2026） | FULLTEXT_UNAVAILABLE | 未取得可解析全文，引用用途未知，不计入正向证据。 |




### W03 ACT-SQL: In-Context Learning for Text-to-SQL with Automatically-Generated Chain-of-Thought

- 作者：Hanchong Zhang, Ruisheng Cao, Lu Chen, Hongshen Xu, Kai Yu
- 发表：EMNLP 2023
- 被引：135
- 作者角色：作者列表第 5 位，共 5 位；来源：X-LANCE 官方论文数据。通讯作者标记需在论文首页或脚注中单独核验。 该文为末位作者，通常对应通讯作者，但元数据未直接标注。
- 核查统计：候选 6 篇；取得全文 4 篇；正向证据 0 条；过滤 1 条；未确认 5 条。


本次未在该代表作的可核查引用中识别出正向实质证据。



**经正文核查后过滤**

| 证据 | 引用论文 | 性质 | 判定说明 |
|---|---|---|---|
| E14 | A systematic review of natural language interfaces for databases（2026） | 背景提及 | 上下文仅将 ACT-SQL 作为采用 few-shot 学习引导 schema linking 并强调示例构造的示例性工作提及，未采用其方法、未做扩展，也无显式正面或负面评价。 |



**未能确认用途**

| 证据 | 引用论文 | 状态 | 原因 |
|---|---|---|---|
| E13 | SchemaRAG: A Schema-aware Retrieval-Augmented Generation Framework for Text-to-SQL（2026） | FULLTEXT_UNAVAILABLE | 未取得可解析全文，引用用途未知，不计入正向证据。 |
| E15 | ErrorLLM: Modeling SQL Errors for Text-to-SQL Refinement（2026） | VERIFIED_FULLTEXT | 模型判定为用途未知：给定上下文仅列出其他参考文献（Structure-Grounded Pretraining 与 C3），完全未提及目标论文 ACT-SQL，无法判断引用方式。 |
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
| 成功获取全文 | 15 |
| 成功解析全文 | 15 |
| 定位到引用语境 | 13 |
| 完成分类 | 13 |
| 正向证据 | 1 |
| 过滤（数据复用/背景/负向） | 11 |
| 全文缺失导致未知 | 3 |
| 引文回查失败 | 2 |

失败来源统计：{"open_access": 3, "unpaywall": 1}

## 六、Agent 自主决策记录

| 时间 | 步骤 | 动作 | 触发 | 结果 |
|---|---|---|---|---|
| 2026-12-07T21:54:12+08:00 | RESOLVE_SCHOLAR | USE_REGISTRY | 输入学者：俞凯 | resolved |
| 2026-12-07T21:54:55+08:00 | SELECT_WORKS | SELECT_TOP_N | 时间范围 2015-2026 | 选中 3 篇代表作 |
| 2026-12-07T21:54:55+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：F5-TTS: A Fairytaler that Fakes Fluent and Faithful Speech with Flow Matching | 原始 40 条，去重后 40 条，选中 6 条 |
| 2026-12-07T21:54:55+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（182 字符） | 扩展至 809 字符 |
| 2026-12-07T21:54:57+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（166 字符） | 扩展至 845 字符 |
| 2026-12-07T21:55:06+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（153 字符） | 扩展至 554 字符 |
| 2026-12-07T21:55:10+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（200 字符） | 扩展至 714 字符 |
| 2026-12-07T21:55:12+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research | 原始 40 条，去重后 40 条，选中 6 条 |
| 2026-12-07T21:55:15+08:00 | ACQUIRE_FULLTEXT | SEARCH_ALTERNATIVE_VERSION | 全文获取失败：The Hitchhiker’s Guide to Autonomous Research: A Survey of Scientific Agents | FAILED |
| 2026-12-07T21:55:25+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（185 字符） | 扩展至 749 字符 |
| 2026-12-07T21:55:27+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（217 字符） | 扩展至 1075 字符 |
| 2026-12-07T21:55:33+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：ACT-SQL: In-Context Learning for Text-to-SQL with Automatically-Generated Chain-of-Thought | 原始 40 条，去重后 40 条，选中 6 条 |
| 2026-12-07T21:55:37+08:00 | ACQUIRE_FULLTEXT | SEARCH_ALTERNATIVE_VERSION | 全文获取失败：SchemaRAG: A Schema-aware Retrieval-Augmented Generation Framework for Text-to-SQL | FAILED |
| 2026-12-07T21:56:03+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（128 字符） | 扩展至 929 字符 |
| 2026-12-07T21:56:10+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（101 字符） | 扩展至 346 字符 |
| 2026-12-07T21:57:05+08:00 | LOCATE_CONTEXT | STOP_FOR_THIS_PAPER | 正文中未定位到目标论文的引用语境 | context_not_found |
| 2026-12-07T21:57:07+08:00 | ACQUIRE_FULLTEXT | SEARCH_ALTERNATIVE_VERSION | 全文获取失败：A systematic survey of LLM-based text-to-SQL: methodologies, security vulnerabilities, and future challenges | FAILED |
| 2026-12-07T21:57:10+08:00 | LOCATE_CONTEXT | STOP_FOR_THIS_PAPER | 正文中未定位到目标论文的引用语境 | context_not_found |
| 2026-12-07T21:57:10+08:00 | STOP | STOP | 预算内的代表作与候选引用已处理完毕 | 共生成 18 条证据 |


## 七、局限与未知

- 时间范围内署名论文 265 篇；其中 51 篇有 arXiv 版本，全部纳入被引补全；另取 20 篇非 arXiv 论文按预筛分补全。
- 类型平衡规则：综述与基准/数据集类论文各最多保留 1 篇，其余名额优先给方法类论文，避免代表作全部由综述或榜单占据。
- 代表作排序规则：被引次数优先，其次会议/期刊层级与年份。
- 本次共有 3 篇候选引用因全文不可得标记为未知，未计入正向证据。
- 正向证据 1 条，均限定在已取得并解析全文的材料内。
- Semantic Scholar 的引用列表与开放获取链接存在覆盖偏差，可能遗漏部分引用。
- Acemap 当前无稳定公开 REST API，本次未将其作为引用证据来源，仅保留适配器与失败记录。

- 未被本次实际取得并解析的材料，不纳入结论范围。
- 全文缺失与“读过正文确认无正向引用”严格区分；前者标记为未知。
- 引用者名单中的知名学者只作为候选提示，未取得个人显性评价证据时不表述为“该学者评价了目标论文”。
- 预印本与正式版按 DOI / arXiv ID / 标题去重，同一论文的多处引用不重复计为多份独立支持。

## 附录：证据表

完整字段见同目录 `evidence.csv` 与 `evidence.json`。每条证据均可通过 `source_url` 与 `citation_context` 回查原文。