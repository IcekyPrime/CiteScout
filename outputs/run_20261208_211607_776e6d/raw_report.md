# 俞凯 学术影响力调研报告（系统原始输出）

> run_id：run_20261208_211607_776e6d  
> 生成时间：2026-12-08T21:31:07+08:00  
> 说明：本报告由 Scholar Citation Audit 系统自动生成，未经人工润色；人工修正须在附录中单独标明。

## 摘要

本次调研以 俞凯（Kai Yu，Shanghai Jiao Tong University）为对象，时间范围 2015–2026 年，共筛选 3 篇代表作，追踪后续引用文献 18 篇，取得并解析全文 15 篇。

在可回查原文的材料中，识别出 0 条正向实质引用证据（方法采用、方法扩展或明确正面评价），9 条经正文核查后按规则过滤（仅数据复用、背景提及或负向讨论），9 条因全文缺失或引文无法回查而未能确认用途。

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
| W01 | F5-TTS: A Fairytaler that Fakes Fluent and Faithful Speech with Flow Matching | 2025 / ACL | 711 | 第 7 / 8 位 | Semantic Scholar 被引 711 次；发表于 ACL 2025；提供 arXiv 全文，可核查引用语境 |
| W02 | SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research | 2024 / AAAI | 190 | 第 8 / 8 位 | Semantic Scholar 被引 190 次；末位作者（课题主导）；发表于 AAAI 2024；类型：基准/数据集（最多各保留 1 篇）；提供 arXiv 全文，可核查引用语境 |
| W03 | ACT-SQL: In-Context Learning for Text-to-SQL with Automatically-Generated Chain-of-Thought | 2023 / EMNLP | 135 | 第 5 / 5 位 | Semantic Scholar 被引 135 次；末位作者（课题主导）；发表于 EMNLP 2023 |


筛选规则：按 Semantic Scholar 被引次数优先排序，其次参考会议/期刊层级与发表年份；预筛阶段综合考虑目标学者的署名位置与研究方向相关性。未取得被引数据的论文不直接排除，但在排序中处于劣势。

## 四、逐篇引用影响力分析


### W01 F5-TTS: A Fairytaler that Fakes Fluent and Faithful Speech with Flow Matching

- 作者：Yushen Chen, Zhikang Niu, Ziyang Ma, Keqi Deng, Chunhui Wang, Jian Zhao, Kai Yu, Xie Chen
- 发表：ACL 2025
- 被引：711
- 作者角色：作者列表第 7 位，共 8 位；来源：X-LANCE 官方论文数据。通讯作者标记需在论文首页或脚注中单独核验。
- 核查统计：候选 6 篇；取得全文 6 篇；正向证据 0 条；过滤 2 条；未确认 4 条。


本次未在该代表作的可核查引用中识别出正向实质证据。



**经正文核查后过滤**

| 证据 | 引用论文 | 性质 | 判定说明 |
|---|---|---|---|
| E04 | CosyVoice 3: Towards In-the-wild Speech Generation via Scaling-up and Post-training（2025） | 背景提及 | 上下文仅以引用编号[25,44]提及DiT架构作为骨干，未明确说明[25,44]中哪篇是目标论文，也未对目标论文方法作实质描述或评价，无法确认具体指代。 |
| E05 | Qwen3-TTS Technical Report（2026） | 背景提及 | 目标论文仅作为一组引用之一出现在关于现代神经TTS模型能力的背景性陈述中，没有对其方法进行实质性描述、使用或评价。 |



**未能确认用途**

| 证据 | 引用论文 | 状态 | 原因 |
|---|---|---|---|
| E01 | Qwen2.5-Omni Technical Report（2025） | VERIFIED_FULLTEXT | 模型判定为用途未知：给定上下文仅包含 Qwen2.5-Omni 自身的 ASR 性能表格，未出现对目标论文 F5-TTS 的任何引用、描述或评价，无法判断引用方式。 |
| E02 | Qwen3-Omni Technical Report（2025） | VERIFIED_FULLTEXT | 模型判定为用途未知：给定上下文中未出现目标论文 F5-TTS 的任何引用或描述，无法判断引用方式。 |
| E03 | Qwen3.5-Omni Technical Report（2026） | VERIFIED_FULLTEXT | 模型判定为用途未知：引用上下文仅列举视觉到文本评测基准，未提及目标论文 F5-TTS（语音合成），无法判断其引用方式。 |
| E06 | MaskGCT: Zero-Shot Text-to-Speech with Masked Generative Codec Transformer（2025） | VERIFIED_FULLTEXT | 已取得全文，但未能定位到明确引用语境，标记未知。 |




### W02 SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research

- 作者：Liangtai Sun, Yang Han, Zihan Zhao, Da Ma, Zhennan Shen, Baocai Chen, Lu Chen, Kai Yu
- 发表：AAAI 2024
- 被引：190
- 作者角色：作者列表第 8 位，共 8 位；来源：X-LANCE 官方论文数据。通讯作者标记需在论文首页或脚注中单独核验。 该文为末位作者，通常对应通讯作者，但元数据未直接标注。
- 核查统计：候选 6 篇；取得全文 4 篇；正向证据 0 条；过滤 4 条；未确认 2 条。


本次未在该代表作的可核查引用中识别出正向实质证据。



**经正文核查后过滤**

| 证据 | 引用论文 | 性质 | 判定说明 |
|---|---|---|---|
| E08 | s1: Simple test-time scaling（2025） | 仅数据复用 | SciEval 仅作为数据集列表中的一项出现，被纳入其 59K 问题集合，未见采用其方法或评价。 |
| E09 | OlympiadBench: A Challenging Benchmark for Promoting AGI with Olympiad-Level Bilingual Multimodal Scientific Problems（2024） | 背景提及 | 上下文仅客观描述SciEval的规模与领域，作为相关工作背景列举，未采用其方法、未使用其数据、也无显式评价。 |
| E10 | ReST-MCTS*: LLM Self-Training via Process Reward Guided Tree Search（2024） | 仅数据复用 | 上下文仅说明在 SciEval 基准上开展实验评估 ReST-MCTS*，属于使用目标论文发布的评测基准，未提及采用其方法或对其作出评价。 |
| E12 | SciBench: Evaluating College-Level Scientific Problem-Solving Abilities of Large Language Models（2024） | 背景提及 | 目标论文仅作为对比表格中的一行基准被列出，无实质描述、使用或评价，属于背景性提及。 |



**未能确认用途**

| 证据 | 引用论文 | 状态 | 原因 |
|---|---|---|---|
| E07 | MathVista: Evaluating Mathematical Reasoning of Foundation Models in Visual Contexts（2024） | FULLTEXT_UNAVAILABLE | 未取得可解析全文，引用用途未知，不计入正向证据。 |
| E11 | The Virtual Lab of AI agents designs new SARS-CoV-2 nanobodies（2025） | FULLTEXT_UNAVAILABLE | 未取得可解析全文，引用用途未知，不计入正向证据。 |




### W03 ACT-SQL: In-Context Learning for Text-to-SQL with Automatically-Generated Chain-of-Thought

- 作者：Hanchong Zhang, Ruisheng Cao, Lu Chen, Hongshen Xu, Kai Yu
- 发表：EMNLP 2023
- 被引：135
- 作者角色：作者列表第 5 位，共 5 位；来源：X-LANCE 官方论文数据。通讯作者标记需在论文首页或脚注中单独核验。 该文为末位作者，通常对应通讯作者，但元数据未直接标注。
- 核查统计：候选 6 篇；取得全文 5 篇；正向证据 0 条；过滤 3 条；未确认 3 条。


本次未在该代表作的可核查引用中识别出正向实质证据。



**经正文核查后过滤**

| 证据 | 引用论文 | 性质 | 判定说明 |
|---|---|---|---|
| E13 | Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows（2025） | 背景提及 | 目标论文仅作为LLM-prompting方法之一被列入引用列表，无实质描述、采用或评价，属背景性提及。 |
| E14 | A Survey of Text-to-SQL in the Era of LLMs: Where Are We, and Where Are We Going?（2025） | 背景提及 | 目标论文仅作为综述表格中的一行被列出，标注了模型类型、编码方式、提示策略等属性，无实质描述、采用或评价。 |
| E16 | Synthesizing Text-to-SQL Data from Weak and Strong LLMs（2024） | 背景提及 | 上下文仅客观介绍 ACT-SQL 提出了自动生成 CoT 示例的方法，属于相关工作/基线方法列举，未表明采用、扩展或评价其方法。 |



**未能确认用途**

| 证据 | 引用论文 | 状态 | 原因 |
|---|---|---|---|
| E15 | A Survey on Employing Large Language Models for Text-to-SQL Tasks（2025） | VERIFIED_FULLTEXT | 模型判定为用途未知：目标论文仅可能属于编号引用组[3, 16, 17, 99, 120, 135]之一，但上下文未指明具体编号对应关系，无法确认是否引用目标论文及其引用性质。 |
| E17 | Data-Copilot: Bridging Billions of Data and Humans with Autonomous Workflow（2023） | FULLTEXT_UNAVAILABLE | 未取得可解析全文，引用用途未知，不计入正向证据。 |
| E18 | Large Language Model Enhanced Text-to-SQL Generation: A Survey（2024） | VERIFIED_FULLTEXT | 模型判定为用途未知：上下文仅以编号引用形式出现，未提及目标论文标题、作者或ACT-SQL方法，无法判断具体引用方式。 |





## 五、覆盖统计

| 指标 | 数值 |
|---|---|
| 代表作数 | 3 |
| 有引用记录的代表作 | 3 |
| 检索到的候选引用（原始 / 去重后 / 最终核查） | 240 / 233 / 18 |
| 尝试获取全文 | 18 |
| 成功获取全文 | 15 |
| 成功解析全文 | 15 |
| 定位到引用语境 | 14 |
| 完成分类 | 14 |
| 正向证据 | 0 |
| 过滤（数据复用/背景/负向） | 9 |
| 全文缺失导致未知 | 3 |
| 引文回查失败 | 1 |

失败来源统计：{"arxiv": 2, "open_access": 2}

## 六、Agent 自主决策记录

| 时间 | 步骤 | 动作 | 触发 | 结果 |
|---|---|---|---|---|
| 2026-12-08T21:16:07+08:00 | RESOLVE_SCHOLAR | USE_REGISTRY | 输入学者：俞凯 | resolved |
| 2026-12-08T21:16:09+08:00 | SELECT_WORKS | SELECT_TOP_N | 时间范围 2015-2026 | 选中 3 篇代表作 |
| 2026-12-08T21:16:09+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：F5-TTS: A Fairytaler that Fakes Fluent and Faithful Speech with Flow Matching | 来源 {'semanticscholar': 40, 'openalex': 40}；原始 80 条，去重后 76 条，选中 6 条 |
| 2026-12-08T21:16:13+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（208 字符） | 扩展至 1003 字符 |
| 2026-12-08T21:16:15+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（203 字符） | 扩展至 1074 字符 |
| 2026-12-08T21:16:17+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（140 字符） | 扩展至 690 字符 |
| 2026-12-08T21:17:45+08:00 | LOCATE_CONTEXT | STOP_FOR_THIS_PAPER | 正文中未定位到目标论文的引用语境 | context_not_found |
| 2026-12-08T21:17:45+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research | 来源 {'semanticscholar': 40, 'openalex': 40}；原始 80 条，去重后 78 条，选中 6 条 |
| 2026-12-08T21:21:50+08:00 | ACQUIRE_FULLTEXT | SEARCH_ALTERNATIVE_VERSION | 全文获取失败：MathVista: Evaluating Mathematical Reasoning of Foundation Models in Visual Contexts | FAILED |
| 2026-12-08T21:22:08+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（175 字符） | 扩展至 802 字符 |
| 2026-12-08T21:22:26+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（134 字符） | 扩展至 595 字符 |
| 2026-12-08T21:22:29+08:00 | ACQUIRE_FULLTEXT | SEARCH_ALTERNATIVE_VERSION | 全文获取失败：The Virtual Lab of AI agents designs new SARS-CoV-2 nanobodies | FAILED |
| 2026-12-08T21:23:11+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：ACT-SQL: In-Context Learning for Text-to-SQL with Automatically-Generated Chain-of-Thought | 来源 {'semanticscholar': 40, 'openalex': 40}；原始 80 条，去重后 79 条，选中 6 条 |
| 2026-12-08T21:26:54+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（84 字符） | 扩展至 659 字符 |
| 2026-12-08T21:27:50+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（147 字符） | 扩展至 975 字符 |
| 2026-12-08T21:31:01+08:00 | ACQUIRE_FULLTEXT | SEARCH_ALTERNATIVE_VERSION | 全文获取失败：Data-Copilot: Bridging Billions of Data and Humans with Autonomous Workflow | FAILED |
| 2026-12-08T21:31:05+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（196 字符） | 扩展至 816 字符 |
| 2026-12-08T21:31:07+08:00 | STOP | STOP | 预算内的代表作与候选引用已处理完毕 | 共生成 18 条证据 |


## 七、局限与未知

- 时间范围内署名论文 265 篇；其中 51 篇有 arXiv 版本，全部纳入被引补全；另取 20 篇非 arXiv 论文按预筛分补全。
- 类型平衡规则：综述与基准/数据集类论文各最多保留 1 篇，其余名额优先给方法类论文，避免代表作全部由综述或榜单占据。
- 代表作排序规则：被引次数优先，其次会议/期刊层级与年份。
- 本次共有 3 篇候选引用因全文不可得标记为未知，未计入正向证据。
- 正向证据 0 条，均限定在已取得并解析全文的材料内。
- Semantic Scholar 的引用列表与开放获取链接存在覆盖偏差，可能遗漏部分引用。
- Acemap 当前无稳定公开 REST API，本次未将其作为引用证据来源，仅保留适配器与失败记录。

- 未被本次实际取得并解析的材料，不纳入结论范围。
- 全文缺失与“读过正文确认无正向引用”严格区分；前者标记为未知。
- 引用者名单中的知名学者只作为候选提示，未取得个人显性评价证据时不表述为“该学者评价了目标论文”。
- 预印本与正式版按 DOI / arXiv ID / 标题去重，同一论文的多处引用不重复计为多份独立支持。

## 附录：证据表

完整字段见同目录 `evidence.csv` 与 `evidence.json`。每条证据均可通过 `source_url` 与 `citation_context` 回查原文。