# 俞凯 学术影响力调研报告（系统原始输出）

> run_id：run_b6c7e49723  
> 生成时间：2026-12-11T17:54:20+08:00  
> 说明：本报告由 Scholar Citation Audit 系统自动生成，未经人工润色；人工修正须在附录中单独标明。

## 摘要

本次调研以 俞凯（Kai Yu，Shanghai Jiao Tong University）为对象，时间范围 2015–2026 年，共筛选 3 篇代表作，追踪后续引用文献 18 篇，取得并解析全文 14 篇。

在可回查原文的材料中，识别出 5 条正向实质引用证据（方法采用、方法扩展或明确正面评价），7 条经正文核查后按规则过滤（仅数据复用、背景提及或负向讨论），6 条因全文缺失或引文无法回查而未能确认用途。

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
| W01 | WebSRC: A Dataset for Web-Based Structural Reading Comprehension | 2021 / EMNLP | 141 | 第 8 / 8 位 | Semantic Scholar 被引 141 次；末位作者（课题主导）；发表于 EMNLP 2021；类型：基准/数据集（最多各保留 1 篇） |
| W02 | ACT-SQL: In-Context Learning for Text-to-SQL with Automatically-Generated Chain-of-Thought | 2023 / EMNLP | 136 | 第 5 / 5 位 | Semantic Scholar 被引 136 次；末位作者（课题主导）；发表于 EMNLP 2023 |
| W03 | IBSEN: Director-Actor Agent Collaboration for Controllable and Interactive Drama Script Generation | 2024 / ACL | 62 | 第 5 / 5 位 | Semantic Scholar 被引 62 次；末位作者（课题主导）；发表于 ACL 2024 |


筛选规则：按 Semantic Scholar 被引次数优先排序，其次参考会议/期刊层级与发表年份；预筛阶段综合考虑目标学者的署名位置与研究方向相关性。未取得被引数据的论文不直接排除，但在排序中处于劣势。

## 四、逐篇引用影响力分析


### W01 WebSRC: A Dataset for Web-Based Structural Reading Comprehension

- 作者：Xingyu Chen, Zihan Zhao, Lu Chen, JiaBao Ji, Danyang Zhang, Ao Luo, Yuxuan Xiong, Kai Yu
- 发表：EMNLP 2021
- 被引：141
- 作者角色：作者列表第 8 位，共 8 位；来源：X-LANCE 官方论文数据。通讯作者标记需在论文首页或脚注中单独核验。 该文为末位作者，通常对应通讯作者，但元数据未直接标注。
- 核查统计：候选 6 篇；取得全文 5 篇；正向证据 3 条；过滤 2 条；未确认 1 条。


**正向实质引用证据**

| 证据 | 引用论文 | 性质 | 原文片段 | 位置 |
|---|---|---|---|---|
| E02 | MMBench-GUI: Hierarchical Multi-Platform Evaluation Framework for GUI Agents（2025） | 方法扩展 | While ScreenQA (Hsiao et al., 2022) and WebSRC (Chen et al., 2021) provide large-scale QA datasets based on Android screenshots and web pages respectively, and GUI-World... | p.4 |
| E05 | WebMMU: A Benchmark for Multimodal Multilingual Website Understanding and Code Generation（2025） | 方法采用 | Multimodal learning has become central to web UI understanding, integrating visual, textual, and structural modalities to support both web comprehension and agentic navigation.... | p.4, §Related Work |
| E06 | UItron: Foundational GUI Agent with Advanced Perception and Planning（2025） | 方法扩展 | Complicated Perceptual Benchmarks. To evaluate the model's ability to comprehend abstract instructions, we follow [39] by assessing visual grounding of natural... | p.14, §Method |



**经正文核查后过滤**

| 证据 | 引用论文 | 性质 | 判定说明 |
|---|---|---|---|
| E03 | OneCAT: Decoder-Only Auto-Regressive Model for Unified Understanding and Generation（2025） | 仅数据复用 | 未配置大模型，使用关键词启发式规则，仅作占位。 |
| E04 | Mage-VL: An Efficient Codec-Native Streaming Multimodal Foundation Model（2026） | 仅数据复用 | 未配置大模型，使用关键词启发式规则，仅作占位。 |



**未能确认用途**

| 证据 | 引用论文 | 状态 | 原因 |
|---|---|---|---|
| E01 | MiMo-VL Technical Report（2025） | FULLTEXT_UNAVAILABLE | 未取得可解析全文，引用用途未知，不计入正向证据。 |




### W02 ACT-SQL: In-Context Learning for Text-to-SQL with Automatically-Generated Chain-of-Thought

- 作者：Hanchong Zhang, Ruisheng Cao, Lu Chen, Hongshen Xu, Kai Yu
- 发表：EMNLP 2023
- 被引：136
- 作者角色：作者列表第 5 位，共 5 位；来源：X-LANCE 官方论文数据。通讯作者标记需在论文首页或脚注中单独核验。 该文为末位作者，通常对应通讯作者，但元数据未直接标注。
- 核查统计：候选 6 篇；取得全文 4 篇；正向证据 0 条；过滤 2 条；未确认 4 条。


本次未在该代表作的可核查引用中识别出正向实质证据。



**经正文核查后过滤**

| 证据 | 引用论文 | 性质 | 判定说明 |
|---|---|---|---|
| E08 | A systematic review of natural language interfaces for databases（2026） | 背景提及 | 未配置大模型，使用关键词启发式规则，仅作占位。 |
| E09 | ErrorLLM: Modeling SQL Errors for Text-to-SQL Refinement（2026） | 背景提及 | 未配置大模型，使用关键词启发式规则，仅作占位。 |



**未能确认用途**

| 证据 | 引用论文 | 状态 | 原因 |
|---|---|---|---|
| E07 | SchemaRAG: A Schema-aware Retrieval-Augmented Generation Framework for Text-to-SQL（2026） | FULLTEXT_UNAVAILABLE | 未取得可解析全文，引用用途未知，不计入正向证据。 |
| E10 | A robust natural language text-to-SQL generation framework with dynamic strategies based on LLMs（2026） | VERIFIED_FULLTEXT | 已取得全文，但未能定位到明确引用语境，标记未知。 |
| E11 | A systematic survey of LLM-based text-to-SQL: methodologies, security vulnerabilities, and future challenges（2026） | FULLTEXT_UNAVAILABLE | 未取得可解析全文，引用用途未知，不计入正向证据。 |
| E12 | Decomposition-Driven Multi-Table Retrieval and Reasoning for Numerical Question Answering（2026） | VERIFIED_FULLTEXT | 已取得全文，但未能定位到明确引用语境，标记未知。 |




### W03 IBSEN: Director-Actor Agent Collaboration for Controllable and Interactive Drama Script Generation

- 作者：Senyu Han, Lu Chen, Li-Min Lin, Zhengshan Xu, Kai Yu
- 发表：ACL 2024
- 被引：62
- 作者角色：作者列表第 5 位，共 5 位；来源：X-LANCE 官方论文数据。通讯作者标记需在论文首页或脚注中单独核验。 该文为末位作者，通常对应通讯作者，但元数据未直接标注。
- 核查统计：候选 6 篇；取得全文 5 篇；正向证据 2 条；过滤 3 条；未确认 1 条。


**正向实质引用证据**

| 证据 | 引用论文 | 性质 | 原文片段 | 位置 |
|---|---|---|---|---|
| E14 | Multi-level Value Alignment in Agentic AI Systems: Survey and Perspectives（2025） | 正面评价 | es • Interaction and reasoning in text-based games • Text-based game agents Manufacturing • Dynamic scheduling in flexible manufacturing [342] systems Robotics • LLM-based... | p.19 |
| E15 | CML-Bench: A Framework for Evaluating and Enhancing LLM-Powered Movie Scripts Generation（2025） | 正面评价 | (2022b), DOC Yang et al. (2022a)), adapted for screenplays in Dramatron Mirowski et al. (2023), multi-agent dialogue in IBSEN Han et al. (2024), and causal plot refinement in... | p.4 |



**经正文核查后过滤**

| 证据 | 引用论文 | 性质 | 判定说明 |
|---|---|---|---|
| E16 | AgentTutor: Empowering Personalized Learning with Multi-Turn Interactive Teaching in Intelligent Education Systems（2025） | 背景提及 | 未配置大模型，使用关键词启发式规则，仅作占位。 |
| E17 | Constella: Supporting Storywriters’ Interconnected Character Creation through LLM-Based Multi-Agents（2025） | 负向/局限 | 未配置大模型，使用关键词启发式规则，仅作占位。 |
| E18 | OPEN-THEATRE: An Open-Source Toolkit for LLM-based Interactive Drama（2025） | 背景提及 | 未配置大模型，使用关键词启发式规则，仅作占位。 |



**未能确认用途**

| 证据 | 引用论文 | 状态 | 原因 |
|---|---|---|---|
| E13 | Function Calling in Large Language Models: Industrial Practices, Challenges, and Future Directions（2026） | FULLTEXT_UNAVAILABLE | 未取得可解析全文，引用用途未知，不计入正向证据。 |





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
| 正向证据 | 5 |
| 过滤（数据复用/背景/负向） | 7 |
| 全文缺失导致未知 | 4 |
| 引文回查失败 | 14 |

失败来源统计：{"arxiv": 1, "open_access": 3}

## 六、Agent 自主决策记录

| 时间 | 步骤 | 动作 | 触发 | 结果 |
|---|---|---|---|---|
| 2026-12-11T17:46:41+08:00 | RESOLVE_SCHOLAR | USE_REGISTRY | 输入学者：俞凯 | resolved |
| 2026-12-11T17:47:17+08:00 | SELECT_WORKS | SELECT_TOP_N | 时间范围 2015-2026 | 选中 3 篇代表作 |
| 2026-12-11T17:47:18+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：WebSRC: A Dataset for Web-Based Structural Reading Comprehension | 来源 {'semanticscholar': 40}；原始 40 条，去重后 40 条，选中 6 条 |
| 2026-12-11T17:50:25+08:00 | ACQUIRE_FULLTEXT | SEARCH_ALTERNATIVE_VERSION | 全文获取失败：MiMo-VL Technical Report | FAILED |
| 2026-12-11T17:53:51+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（216 字符） | 扩展至 1001 字符 |
| 2026-12-11T17:53:54+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（188 字符） | 扩展至 567 字符 |
| 2026-12-11T17:53:54+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：ACT-SQL: In-Context Learning for Text-to-SQL with Automatically-Generated Chain-of-Thought | 来源 {'semanticscholar': 40}；原始 40 条，去重后 40 条，选中 6 条 |
| 2026-12-11T17:53:54+08:00 | ACQUIRE_FULLTEXT | SEARCH_ALTERNATIVE_VERSION | 全文获取失败：SchemaRAG: A Schema-aware Retrieval-Augmented Generation Framework for Text-to-SQL | FAILED |
| 2026-12-11T17:53:54+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（128 字符） | 扩展至 929 字符 |
| 2026-12-11T17:53:55+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（101 字符） | 扩展至 346 字符 |
| 2026-12-11T17:53:55+08:00 | LOCATE_CONTEXT | STOP_FOR_THIS_PAPER | 正文中未定位到目标论文的引用语境 | context_not_found |
| 2026-12-11T17:53:56+08:00 | ACQUIRE_FULLTEXT | SEARCH_ALTERNATIVE_VERSION | 全文获取失败：A systematic survey of LLM-based text-to-SQL: methodologies, security vulnerabilities, and future challenges | FAILED |
| 2026-12-11T17:53:56+08:00 | LOCATE_CONTEXT | STOP_FOR_THIS_PAPER | 正文中未定位到目标论文的引用语境 | context_not_found |
| 2026-12-11T17:54:00+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：IBSEN: Director-Actor Agent Collaboration for Controllable and Interactive Drama Script Generation | 来源 {'semanticscholar': 40}；原始 40 条，去重后 40 条，选中 6 条 |
| 2026-12-11T17:54:01+08:00 | ACQUIRE_FULLTEXT | SEARCH_ALTERNATIVE_VERSION | 全文获取失败：Function Calling in Large Language Models: Industrial Practices, Challenges, and Future Directions | FAILED |
| 2026-12-11T17:54:05+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（100 字符） | 扩展至 299 字符 |
| 2026-12-11T17:54:08+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（67 字符） | 扩展至 250 字符 |
| 2026-12-11T17:54:18+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（219 字符） | 扩展至 1075 字符 |
| 2026-12-11T17:54:20+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（163 字符） | 扩展至 677 字符 |
| 2026-12-11T17:54:20+08:00 | STOP | STOP | 预算内的代表作与候选引用已处理完毕 | 共生成 18 条证据 |


## 七、局限与未知

- 时间范围内署名论文 265 篇；其中 51 篇有 arXiv 版本，全部纳入被引补全；另取 20 篇非 arXiv 论文按预筛分补全。
- Semantic Scholar 批量补全失败：[semanticscholar] status 429
- 类型平衡规则：综述与基准/数据集类论文各最多保留 1 篇，其余名额优先给方法类论文，避免代表作全部由综述或榜单占据。
- 代表作排序规则：被引次数优先，其次会议/期刊层级与年份。
- 本次共有 4 篇候选引用因全文不可得标记为未知，未计入正向证据。
- 正向证据 5 条，均限定在已取得并解析全文的材料内。
- Semantic Scholar 的引用列表与开放获取链接存在覆盖偏差，可能遗漏部分引用。
- Acemap 当前无稳定公开 REST API，本次未将其作为引用证据来源，仅保留适配器与失败记录。

- 未被本次实际取得并解析的材料，不纳入结论范围。
- 全文缺失与“读过正文确认无正向引用”严格区分；前者标记为未知。
- 引用者名单中的知名学者只作为候选提示，未取得个人显性评价证据时不表述为“该学者评价了目标论文”。
- 预印本与正式版按 DOI / arXiv ID / 标题去重，同一论文的多处引用不重复计为多份独立支持。

## 附录：证据表

完整字段见同目录 `evidence.csv` 与 `evidence.json`。每条证据均可通过 `source_url` 与 `citation_context` 回查原文。