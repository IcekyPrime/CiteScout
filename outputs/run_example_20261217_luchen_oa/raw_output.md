# 陈露 学术影响力调研报告（系统原始输出）

> run_id：run_example_20261217_luchen_oa  
> 生成时间：2026-12-17T19:05:57+08:00  
> 说明：本报告由 Scholar Citation Audit 系统自动生成，未经人工润色；人工修正须在附录中单独标明。

## 摘要

本次调研以 陈露（Lu Chen，Shanghai Jiao Tong University）为对象，时间范围 2015–2026 年，共筛选 3 篇代表作，追踪后续引用文献 9 篇，取得并解析全文 9 篇。

在可回查原文的材料中，识别出 0 条正向实质引用证据（方法采用、方法扩展或明确正面评价），7 条经正文核查后按规则过滤（仅数据复用、背景提及或负向讨论），2 条因全文缺失或引文无法回查而未能确认用途。

上述结论严格限定于本次实际核查的材料；未取得全文的文献不纳入正向统计，也不据此推断其不存在正向引用。

### 本次关注重点

优先展示：方法采用、方法扩展、正面评价、署名身份。匹配关注项的结论排在前面，同组保留代表作与证据顺序；摘要最多五条，完整条目与总计不删减。


- **SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research**：《ReST-MCTS*: LLM Self-Training via Process Reward Guided Tree Search》署名作者中有 Jie Tang（AAAI Fellow（2023））；署名不等于个人表态。[run_example_20261217_luchen_oa/E01]

- **SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research**：《A Multimodal Foundation Agent for Financial Trading: Tool-Augmented, Diversified, and Generalist》署名作者中有 Bo An（AAAI Fellow（2026））；署名不等于个人表态。[run_example_20261217_luchen_oa/E02]

- **SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research**：《SciInstruct: a Self-Reflective Instruction Annotated Dataset for Training Scientific Language Models》署名作者中有 Jie Tang（AAAI Fellow（2023））；署名不等于个人表态。[run_example_20261217_luchen_oa/E03]

- **Schema-Guided Multi-Domain Dialogue State Tracking with Graph Attention Neural Networks**：《Adding Chit-Chat to Enhance Task-Oriented Dialogues》署名作者中有 Claire Cardie（AAAI Fellow（2024））；署名不等于个人表态。[run_example_20261217_luchen_oa/E04]

- **SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research**：《ReST-MCTS*: LLM Self-Training via Process Reward Guided Tree Search》中的仅数据复用依据：“To evaluate the effectiveness of ReST-MCTS∗, we perform benchmark experiments on SciBench [34] in Tabel 4 and SciEval [35] in Table 8.”[run_example_20261217_luchen_oa/E01]


## 一、调研对象与范围

- 学者：陈露 / Lu Chen
- 机构：Shanghai Jiao Tong University（COAI / X-LANCE）
- 主页：https://coai-sjtu.github.io/
- 时间范围：2015–2026
- 年份：2015–2026
- 身份解析来源：faculty_registry
- 入选论文来源：xlance_seed+semanticscholar
- 引用检索实录：f53a955ea1812fb0481504fdfd8febcb2a553a45：来源 {'semanticscholar': 40, 'openalex': 40}；原始 80 条，去重后 78 条，选中 3 条；713a4babdac190abb2fba619e449105b7f6f0fed：来源 {'semanticscholar': 40, 'openalex': 40}；原始 80 条，去重后 74 条，选中 3 条；ff3dbed244fc5f1787a9f92a6b91be27855d4adc：来源 {'semanticscholar': 40, 'openalex': 40}；原始 80 条，去重后 80 条，选中 3 条
- 来源状态：无记录
- 已取得全文来源：arxiv.org
- 代表作排序：种子预筛依据发表处、署名、年份；最终按被引数、发表处层级、年份降序，综述及基准各至多一篇；范围内有可核实的第一作者论文时保留一席，不改变入选论文的排序
- 引用候选排序：去重后按总分降序：有开放全文线索加 4 分，被引次数 / 100（最多 3 分），每位已核实头衔作者加 3 分
- 全文失败来源及次数：无记录
- 代表作上限（篇）：3
- 每篇引用候选上限（篇）：3
- 每篇尝试全文上限（篇）：3
- 分类文献独立硬上限（篇）：无；受候选、全文和模型调用预算约束
- 模型调用预算（次，含重试）：40
- 实际模型调用（次，含重试）：9
- OpenAlex 引用候选开关（不影响身份解析）：True
- GitHub 调查开关：True
- GitHub 高星阈值：100
- 外部影响调查开关（HF/社区/产业界引用线索）：True


## 二、数据源与方法

1. 学者身份与论文清单：优先使用课程学者库与 X-LANCE 官方论文数据；消歧依据为姓名、英文名、机构与作者列表位置。
2. 被引关系：Semantic Scholar Academic Graph API；OpenAlex 作为可选补充（未配置 Key 时自动降级）。
3. 全文获取顺序：ACL Anthology 正式版 → arXiv 预印本 → 出版社/机构开放获取版 → Unpaywall。
4. 引用语境定位：先在参考文献中匹配目标论文条目，再用编号或作者-年份在正文中定位，抽取上下文；上下文过短时自动扩展。
5. 引用性质判断：大模型仅依据给定上下文输出结构化判断，且要求逐字引文；引文无法在原文中回查时降级为 UNKNOWN。


## 三、代表作筛选

| 编号 | 代表作 | 年份 / 发表处 | 被引 | 作者角色 | 入选理由 |
|---|---|---|---|---|---|
| W01 | SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research | 2024 / AAAI | 190 | 第 7 / 8 位；参与论文；通讯作者：未核实 | Semantic Scholar 被引 190 次；发表于 AAAI 2024；类型：基准/数据集（最多各保留 1 篇）；提供 arXiv 全文，可核查引用语境 |
| W02 | Schema-Guided Multi-Domain Dialogue State Tracking with Graph Attention Neural Networks | 2020 / AAAI | 148 | 第 1 / 6 位；核心代表作（第一作者）；通讯作者：未核实 | Semantic Scholar 被引 148 次；发表于 AAAI 2020；官方种子作者列表首位；保留一席第一作者代表作 |
| W03 | ACT-SQL: In-Context Learning for Text-to-SQL with Automatically-Generated Chain-of-Thought | 2023 / EMNLP | 137 | 第 3 / 5 位；参与论文；通讯作者：未核实 | Semantic Scholar 被引 137 次；发表于 EMNLP 2023 |


代表作排序依据：种子预筛依据发表处、署名、年份；最终按被引数、发表处层级、年份降序，综述及基准各至多一篇；范围内有可核实的第一作者论文时保留一席，不改变入选论文的排序。

## 四、逐篇引用影响力分析


### W01 SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research

- 作者：Liangtai Sun, Yang Han, Zihan Zhao, Da Ma, Zhennan Shen, Baocai Chen, Lu Chen, Kai Yu
- 发表：AAAI 2024
- 被引：190
- 作者角色：第 7 / 8 位；参与论文；通讯作者：未核实；作者列表第 7 位，共 8 位；来源：X-LANCE 官方论文数据。未取得正式版本通讯作者标注，角色分档为参与论文，通讯作者未核实。
- 核查统计：候选 3 篇；取得全文 3 篇；正向证据 0 条；过滤 2 条；未确认 1 条。

**贡献、后续用途与适用条件**

代表作作者在摘要中声明的贡献：“In this paper, we propose SciEval, a comprehensive and multi-disciplinary evaluation benchmark to address these issues.” [run_example_20261217_luchen_oa/representative_works.json#f53a955ea1812fb0481504fdfd8febcb2a553a45/abstract]

- 《ReST-MCTS*: LLM Self-Training via Process Reward Guided Tree Search》中的仅数据复用依据：“To evaluate the effectiveness of ReST-MCTS∗, we perform benchmark experiments on SciBench [34] in Tabel 4 and SciEval [35] in Table 8.”[run_example_20261217_luchen_oa/E01]

- 《SciInstruct: a Self-Reflective Instruction Annotated Dataset for Training Scientific Language Models》中的背景提及依据：“Despite these promising proof-of-concept trials, recent studies [6; 7; 8; 9] show that even advanced LLMs like GPT-3.5 and GPT-4 struggle with basic scientific problems, achieving only 28.52% accuracy on some college-level textbook questions.”[run_example_20261217_luchen_oa/E03]

后续论文原文依据不足，不推断其采用、扩展或评价。[run_example_20261217_luchen_oa/E01, run_example_20261217_luchen_oa/E02, run_example_20261217_luchen_oa/E03]

上述结论仅限原句描述的任务与条件；未明示的适用范围、性能提升或推广效果不予推断。

**引用者头衔核验**

- 《ReST-MCTS*: LLM Self-Training via Process Reward Guided Tree Search》署名作者中有 Jie Tang（AAAI Fellow（2023））；署名不等于个人表态。[run_example_20261217_luchen_oa/E01] 头衔来源：https://aaai.org/about-aaai/aaai-awards/the-aaai-fellows-program/elected-aaai-fellows/

- 《A Multimodal Foundation Agent for Financial Trading: Tool-Augmented, Diversified, and Generalist》署名作者中有 Bo An（AAAI Fellow（2026））；署名不等于个人表态。[run_example_20261217_luchen_oa/E02] 头衔来源：https://aaai.org/about-aaai/aaai-awards/the-aaai-fellows-program/elected-aaai-fellows/

- 《SciInstruct: a Self-Reflective Instruction Annotated Dataset for Training Scientific Language Models》署名作者中有 Jie Tang（AAAI Fellow（2023））；署名不等于个人表态。[run_example_20261217_luchen_oa/E03] 头衔来源：https://aaai.org/about-aaai/aaai-awards/the-aaai-fellows-program/elected-aaai-fellows/


**GitHub 调查**

状态：matched · 调查时间：2026-12-17T11:05:04.473882+00:00 · 星数阈值：100 · 检查 README：2。bounded_search stars 仅表示仓库关注度，不是采用量；README 自述不等于独立验证，未命中不等于不存在。

检索式："2308.13149" in:readme stars:>=100 fork:true；"SciEval A Multi Level Large Language Model Evaluation Benchmark for Scientific Research" in:readme stars:>=100 fork:true

- HICAI-ZJU/Scientific-LLM-Survey · 364 stars · fork：False · 关系：mention · 匹配：arxiv；仓库：https://github.com/HICAI-ZJU/Scientific-LLM-Survey；README：https://github.com/HICAI-ZJU/Scientific-LLM-Survey#readme；摘录：“- [SciEval](https://github.com/OpenDFM/SciEval), `2023.08`. SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research, [arXiv](https://arxiv.org/abs/2308.13149)”



**开源模型、技术社区与产业界引用线索**

- Hugging Face：状态 matched；端点 https://hf-mirror.com；匹配模型 0、数据集 1、演示空间 0；下载统计合计 1840，点赞 8，派生资产 0。下载量与点赞数是平台 API 返回的平台内统计，不代表独立采用或部署；匹配依据为 arXiv 标签、base_model 标签或模型卡/README 中的标识与链接，标签不完整或未命中的资产不在本次核实范围内。
- datasets OpenDFM/SciEval · 下载 1840 · 点赞 8 · 关系 asset · 匹配 arxiv_tag；https://huggingface.co/datasets/OpenDFM/SciEval；摘录：arxiv:2308.13149

- 技术社区（Hacker News）：状态 no_match；匹配帖子 0 条、评论 0 条；帖子点数合计 0。社区帖子与评论只表示公开提及或讨论，不代表正面评价、方法采用或产业落地；本次仅保留每类检索结果前若干页中的匹配条目，未命中不代表不存在。


- 产业界机构署名引用线索：状态 matched；OpenAlex 报告被引 198 篇，本次检查 198 篇，其中含 company 机构署名的引用论文 44 篇（22.2%）。统计 OpenAlex 中引用该代表作的论文作者机构含 company 类型的比例，仅作产业界机构署名引用线索，不等同于产品采用、技术落地或商业收入；机构元数据缺失、未标注类型或仅取被引数靠前的有界样本都可能造成低估。
- 企业机构 Alibaba Group (China)：5 篇
- 企业机构 Microsoft (United States)：5 篇
- 企业机构 Ant Group (China)：4 篇
- 企业机构 Huawei Technologies (China)：4 篇
- 企业机构 IFlyTek (China)：3 篇
- 企业机构 Tencent (China)：3 篇
- 企业机构 Amazon (United States)：2 篇
- 企业机构 Intel (United States)：2 篇
- 企业机构 Salesforce (United States)：2 篇
- 企业机构 Autodesk (United States)：1 篇
- 企业机构 Baidu (China)：1 篇
- 企业机构 ByteDance (China)：1 篇

- 例：MathVista: Evaluating Mathematical Reasoning of Foundation Models in Visual Contexts（2024，Microsoft (United States)）
- 例：Chameleon: Plug-and-Play Compositional Reasoning with Large Language Models（2023，Microsoft (United States)）
- 例：A Comprehensive Survey of Small Language Models in the Era of Large Language Models: Techniques, Enhancements, Applications, Collaboration with LLMs, and Trustworthiness（2025，Amazon (United States)）
- 例：A framework for evaluating the chemical knowledge and reasoning abilities of large language models against the expertise of chemists（2025，Intel (United States)）
- 例：A Survey on Test-Time Scaling in Large Language Models: What, How, Where, and How Well?（2025，Salesforce (United States)）




本次未在该代表作的可核查引用中识别出正向实质证据。



**经正文核查后过滤**

| 证据 | 引用论文 | 性质 | 判定说明 |
|---|---|---|---|
| E01 | ReST-MCTS*: LLM Self-Training via Process Reward Guided Tree Search（2024） | 仅数据复用 | 引用者仅将 SciEval 作为评测基准用于实验，未见采用其方法或作出评价。 |
| E03 | SciInstruct: a Self-Reflective Instruction Annotated Dataset for Training Scientific Language Models（2024） | 背景提及 | 目标论文仅作为[6;7;8;9]之一被引用来支持“当前LLM在科学问题上表现不佳”的背景陈述，未见采用其方法或数据集，也未对目标论文本身作评价。 |



**未能确认用途**

| 证据 | 引用论文 | 状态 | 原因 |
|---|---|---|---|
| E02 | A Multimodal Foundation Agent for Financial Trading: Tool-Augmented, Diversified, and Generalist（2024） | VERIFIED_FULLTEXT | 模型判定为用途未知：上下文只用引用编号列举多个基准，未出现SciEval的标题、作者或年份，无法确认目标论文是否被引用以及具体引用方式。 |




### W02 Schema-Guided Multi-Domain Dialogue State Tracking with Graph Attention Neural Networks

- 作者：Lu Chen, Boer Lv, Chi Wang, Su Zhu, Bowen Tan, Kai Yu
- 发表：AAAI 2020
- 被引：148
- 作者角色：第 1 / 6 位；核心代表作（第一作者）；通讯作者：未核实；作者列表第 1 位，共 6 位；来源：X-LANCE 官方论文数据。第一作者，角色分档为核心代表作（第一作者）。
- 核查统计：候选 3 篇；取得全文 3 篇；正向证据 0 条；过滤 3 条；未确认 0 条。

**贡献、后续用途与适用条件**

代表作作者在摘要中声明的贡献：“In this paper, we propose a Schema-guided multi-domain dialogue State Tracker with graph attention networks (SST) that predicts dialogue states from dialogue utterances and schema graphs which contain slot relations in edges.” [run_example_20261217_luchen_oa/representative_works.json#713a4babdac190abb2fba619e449105b7f6f0fed/abstract]

- 《Adding Chit-Chat to Enhance Task-Oriented Dialogues》中的背景提及依据：“neural models have achieved remarkable success in the development of the main components of task-oriented dialogue systems, including understanding user intent, tracking dialogue states, determining system actions, and generating system responses (Henderson et al., 2013; Sun et al., 2014; Wen et al., 2015; Liu and Lane, 2016; Mrkši ́c et al., 2017; Wen et al., 2017; Nouri and Hosseini-Asl, 2018; Heck et al., 2020; Chen et al., 2020).”[run_example_20261217_luchen_oa/E04]

- 《A General Survey on Attention Mechanisms in Deep Learning》中的背景提及依据：“In [69], multidimensional attention is used to extend graph attention networks for dialogue state tracking.”[run_example_20261217_luchen_oa/E05]

- 《A Simple Language Model for Task-Oriented Dialogue》中的负向/局限依据：“We compare to TRADE [53], DSTQA [64], DST-Picklist [59], SST [8], and TripPy [19].”[run_example_20261217_luchen_oa/E06] “All previous models propose a bidirectional encoder to learn a better representation of the dialogue context”[run_example_20261217_luchen_oa/E06]

后续论文原文依据不足，不推断其采用、扩展或评价。[run_example_20261217_luchen_oa/E04, run_example_20261217_luchen_oa/E05, run_example_20261217_luchen_oa/E06]

上述结论仅限原句描述的任务与条件；未明示的适用范围、性能提升或推广效果不予推断。

**引用者头衔核验**

- 《Adding Chit-Chat to Enhance Task-Oriented Dialogues》署名作者中有 Claire Cardie（AAAI Fellow（2024））；署名不等于个人表态。[run_example_20261217_luchen_oa/E04] 头衔来源：https://aaai.org/about-aaai/aaai-awards/the-aaai-fellows-program/elected-aaai-fellows/


**GitHub 调查**

状态：no_match · 调查时间：2026-12-17T11:05:24.280210+00:00 · 星数阈值：100 · 检查 README：2。bounded_search stars 仅表示仓库关注度，不是采用量；README 自述不等于独立验证，未命中不等于不存在。

检索式："10.1609/AAAI.V34I05.6250" in:readme stars:>=100 fork:true；"Schema Guided Multi Domain Dialogue State Tracking with Graph Attention Neural Networks" in:readme stars:>=100 fork:true



**开源模型、技术社区与产业界引用线索**

- Hugging Face：状态 no_match；端点 https://hf-mirror.com；匹配模型 0、数据集 0、演示空间 0；下载统计合计 0，点赞 0，派生资产 0。下载量与点赞数是平台 API 返回的平台内统计，不代表独立采用或部署；匹配依据为 arXiv 标签、base_model 标签或模型卡/README 中的标识与链接，标签不完整或未命中的资产不在本次核实范围内。

- 技术社区（Hacker News）：状态 no_match；匹配帖子 0 条、评论 0 条；帖子点数合计 0。社区帖子与评论只表示公开提及或讨论，不代表正面评价、方法采用或产业落地；本次仅保留每类检索结果前若干页中的匹配条目，未命中不代表不存在。


- 产业界机构署名引用线索：状态 matched；OpenAlex 报告被引 167 篇，本次检查 167 篇，其中含 company 机构署名的引用论文 45 篇（27.0%）。统计 OpenAlex 中引用该代表作的论文作者机构含 company 类型的比例，仅作产业界机构署名引用线索，不等同于产品采用、技术落地或商业收入；机构元数据缺失、未标注类型或仅取被引数靠前的有界样本都可能造成低估。
- 企业机构 Jingdong (China)：8 篇
- 企业机构 Amazon (United States)：5 篇
- 企业机构 China Telecom (China)：5 篇
- 企业机构 Amazon (United Kingdom)：3 篇
- 企业机构 Baidu (China)：3 篇
- 企业机构 Meta (United States)：3 篇
- 企业机构 Microsoft (United States)：3 篇
- 企业机构 Salesforce (United States)：3 篇
- 企业机构 Alibaba Group (China)：2 篇
- 企业机构 ByteDance (China)：2 篇
- 企业机构 Google (United States)：2 篇
- 企业机构 Meituan (China)：2 篇

- 例：A Simple Language Model for Task-Oriented Dialogue（2020，Salesforce (United States)）
- 例：Graph Neural Networks for Natural Language Processing: A Survey（2023，Jingdong (China)）
- 例：S oloist : BuildingTask Bots at Scale with Transfer Learning and Machine Teaching（2021，Microsoft (United States)）
- 例：Find or Classify? Dual Strategy for Slot-Value Predictions on Multi-Domain Dialog State Tracking（2019，Salesforce (United States)）
- 例：Dialogue State Tracking with a Language Model using Schema-Driven Prompting（2021，Microsoft (United States)）




本次未在该代表作的可核查引用中识别出正向实质证据。



**经正文核查后过滤**

| 证据 | 引用论文 | 性质 | 判定说明 |
|---|---|---|---|
| E04 | Adding Chit-Chat to Enhance Task-Oriented Dialogues（2021） | 背景提及 | 目标论文仅作为‘追踪对话状态’等任务组件相关工作的并列文献出现在括号引用列表中，无任何实质描述、采用或评价。 |
| E05 | A General Survey on Attention Mechanisms in Deep Learning（2021） | 背景提及 | 该引用出自注意力机制综述，正文仅以并列举例方式概述[69]将多维注意力用于图注意力网络做对话状态跟踪，没有复现其方法、也没有明确评价或扩展该方法，属于背景性提及。 |
| E06 | A Simple Language Model for Task-Oriented Dialogue（2020） | 负向/局限 | SST[8]被列为联合目标准确率对比基线，随后上下文以“所有先前模型都需要双向编码器”作对照，属于作为基线并指出其架构局限的引用。 |





### W03 ACT-SQL: In-Context Learning for Text-to-SQL with Automatically-Generated Chain-of-Thought

- 作者：Hanchong Zhang, Ruisheng Cao, Lu Chen, Hongshen Xu, Kai Yu
- 发表：EMNLP 2023
- 被引：137
- 作者角色：第 3 / 5 位；参与论文；通讯作者：未核实；作者列表第 3 位，共 5 位；来源：X-LANCE 官方论文数据。未取得正式版本通讯作者标注，角色分档为参与论文，通讯作者未核实。
- 核查统计：候选 3 篇；取得全文 3 篇；正向证据 0 条；过滤 2 条；未确认 1 条。

**贡献、后续用途与适用条件**

本次归档摘要没有可直接摘录的贡献声明，不从标题推断。 [run_example_20261217_luchen_oa/representative_works.json#ff3dbed244fc5f1787a9f92a6b91be27855d4adc/abstract]

- 《Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows》中的背景提及依据：“and LLM-prompting methods (Dong et al., 2023; Wang et al., 2023a; Zhang et al., 2023; Talaei et al., 2024; Pourreza & Rafiei, 2024; Gao et al., 2024) have achieved strong performance on previous benchmarks.”[run_example_20261217_luchen_oa/E07]

- 《A Survey of Text-to-SQL in the Era of LLMs: Where Are We, and Where Are We Going?》中的背景提及依据：“ACT-SQL [69] 2023 - ✓ - ✓ Decoder-Only Sequential Encoding - CoT Greedy Search - - - -”[run_example_20261217_luchen_oa/E08]

后续论文原文依据不足，不推断其采用、扩展或评价。[run_example_20261217_luchen_oa/E07, run_example_20261217_luchen_oa/E08, run_example_20261217_luchen_oa/E09]

上述结论仅限原句描述的任务与条件；未明示的适用范围、性能提升或推广效果不予推断。

**引用者头衔核验**
没有可验证的署名者头衔，不据此推定个人评价。

**GitHub 调查**

状态：matched · 调查时间：2026-12-17T11:05:43.000911+00:00 · 星数阈值：100 · 检查 README：2。bounded_search stars 仅表示仓库关注度，不是采用量；README 自述不等于独立验证，未命中不等于不存在。

检索式："2310.17342" in:readme stars:>=100 fork:true；"ACT SQL In Context Learning for Text to SQL with Automatically Generated Chain of Thought" in:readme stars:>=100 fork:true

- HKUSTDial/NL2SQL_Handbook · 1646 stars · fork：False · 关系：mention · 匹配：arxiv；仓库：https://github.com/HKUSTDial/NL2SQL_Handbook；README：https://github.com/HKUSTDial/NL2SQL_Handbook#readme；摘录：“<img src="https://img.shields.io/badge/EMNLP'2023-orange"> [<img src="https://img.shields.io/badge/Paper-grey">](https://arxiv.org/abs/2310.17342) [<img src="https://img.shields.io/badge/Code-grey">](https://github.com/X-LANCE/text2sql-GPT)”



**开源模型、技术社区与产业界引用线索**

- Hugging Face：状态 no_match；端点 https://hf-mirror.com；匹配模型 0、数据集 0、演示空间 0；下载统计合计 0，点赞 0，派生资产 0。下载量与点赞数是平台 API 返回的平台内统计，不代表独立采用或部署；匹配依据为 arXiv 标签、base_model 标签或模型卡/README 中的标识与链接，标签不完整或未命中的资产不在本次核实范围内。

- 技术社区（Hacker News）：状态 no_match；匹配帖子 0 条、评论 0 条；帖子点数合计 0。社区帖子与评论只表示公开提及或讨论，不代表正面评价、方法采用或产业落地；本次仅保留每类检索结果前若干页中的匹配条目，未命中不代表不存在。


- 产业界机构署名引用线索：状态 matched；OpenAlex 报告被引 145 篇，本次检查 145 篇，其中含 company 机构署名的引用论文 37 篇（25.5%）。统计 OpenAlex 中引用该代表作的论文作者机构含 company 类型的比例，仅作产业界机构署名引用线索，不等同于产品采用、技术落地或商业收入；机构元数据缺失、未标注类型或仅取被引数靠前的有界样本都可能造成低估。
- 企业机构 Tencent (China)：4 篇
- 企业机构 Amazon (United States)：3 篇
- 企业机构 Ant Group (China)：3 篇
- 企业机构 Alibaba Group (China)：2 篇
- 企业机构 ByteDance (China)：2 篇
- 企业机构 Google DeepMind (United Kingdom)：2 篇
- 企业机构 Guangdong Power Grid Company (China)：2 篇
- 企业机构 IBM (United States)：2 篇
- 企业机构 Salesforce (United States)：2 篇
- 企业机构 Sensetime (China)：2 篇
- 企业机构 Snowflake Inc. (United States)：2 篇
- 企业机构 Adobe Systems (United States)：1 篇

- 例：Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows（2025，Google (United States)、Google DeepMind (United Kingdom)、Salesforce (United States)）
- 例：A Survey on Employing Large Language Models for Text-to-SQL Tasks（2025，ByteDance (China)）
- 例：Synthesizing Text-to-SQL Data from Weak and Strong LLMs（2024，Alibaba Group (China)）
- 例：Reasoning-SQL: Reinforcement Learning with SQL Tailored Partial Rewards for Reasoning-Enhanced Text-to-SQL（2025，Google DeepMind (United Kingdom)）
- 例：ReFoRCE: A Text-to-SQL Agent with Self-Refinement, Consensus Enforcement, and Column Exploration（2025，Snowflake Inc. (United States)）




本次未在该代表作的可核查引用中识别出正向实质证据。



**经正文核查后过滤**

| 证据 | 引用论文 | 性质 | 判定说明 |
|---|---|---|---|
| E07 | Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows（2025） | 背景提及 | 目标论文仅以“Zhang et al., 2023”的形式与其他方法并列出现在 LLM-prompting 方法的罗列中，没有针对该论文的实质描述、采用或单独评价，因此属于背景性提及；其中对整组方法合称“achieved strong performance”，属于群体概述，不是对目标论文的显式评价。 |
| E08 | A Survey of Text-to-SQL in the Era of LLMs: Where Are We, and Where Are We Going?（2025） | 背景提及 | 目标论文仅作为综述分类表格中的一个条目被列出（标注其采用 Decoder-Only、Sequential Encoding、CoT、Greedy Search 等属性），无任何评价性或采用性描述，属背景性提及。 |



**未能确认用途**

| 证据 | 引用论文 | 状态 | 原因 |
|---|---|---|---|
| E09 | A Survey on Employing Large Language Models for Text-to-SQL Tasks（2025） | VERIFIED_FULLTEXT | 模型判定为用途未知：上下文仅以编号列举将样本数据放入提示词的工作，未给出编号与目标论文的对应关系，无法判定目标论文被如何引用。 |





## 五、覆盖统计

| 指标 | 数值 |
|---|---|
| 代表作数 | 3 |
| 有引用记录的代表作 | 3 |
| 检索到的候选引用（原始 / 去重后 / 最终核查） | 240 / 232 / 9 |
| 尝试获取全文 | 9 |
| 成功获取全文 | 9 |
| 成功解析全文 | 9 |
| 定位到引用语境 | 9 |
| 完成分类 | 9 |
| 正向证据 | 0 |
| 过滤（数据复用/背景/负向） | 7 |
| 全文缺失导致未知 | 0 |
| 超出全文预算未核查 | 0 |
| 引文回查失败 | 0 |

失败来源统计：{}

## 六、Agent 自主决策记录

| 时间 | 步骤 | 动作 | 触发 | 结果 |
|---|---|---|---|---|
| 2026-12-17T19:03:32+08:00 | RESOLVE_SCHOLAR | USE_REGISTRY | 输入学者：陈露；机构：上海交通大学 | resolved；机构归一化为 Shanghai Jiao Tong University（alias，1.0） |
| 2026-12-17T19:03:32+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:03:35+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:03:42+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:03:51+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:04:08+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:04:12+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:04:18+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:04:27+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:04:27+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:04:27+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:04:27+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:04:27+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:04:27+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:04:27+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:04:28+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:04:31+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:04:38+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:04:47+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:04:59+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:04:59+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:04:59+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:04:59+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:04:59+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:04:59+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:04:59+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:04:59+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:04:59+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:04:59+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:04:59+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:03+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:04+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:04+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:04+08:00 | SELECT_WORKS | SELECT_TOP_N | 时间范围 2015-2026 | 选中 3 篇代表作 |
| 2026-12-17T19:05:05+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:05+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:06+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:06+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:06+08:00 | EXTERNAL_IMPACT | CHECK_GITHUB |  | matched |
| 2026-12-17T19:05:06+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | request_error |
| 2026-12-17T19:05:07+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:07+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:07+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:08+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:08+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:09+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:09+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:09+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:10+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:10+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:11+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:12+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:12+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:13+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:13+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:13+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:13+08:00 | EXTERNAL_IMPACT | CHECK_HF |  | matched |
| 2026-12-17T19:05:13+08:00 | EXTERNAL_IMPACT | CHECK_COMMUNITY |  | no_match |
| 2026-12-17T19:05:13+08:00 | EXTERNAL_IMPACT | CHECK_INDUSTRY |  | matched |
| 2026-12-17T19:05:13+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:13+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:13+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:13+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:13+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research | 来源 {'semanticscholar': 40, 'openalex': 40}；原始 80 条，去重后 78 条，选中 3 条 |
| 2026-12-17T19:05:13+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 1 / 核查 6 |
| 2026-12-17T19:05:13+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:13+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:13+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（134 字符） | 扩展至 595 字符 |
| 2026-12-17T19:05:15+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:15+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 1 / 核查 12 |
| 2026-12-17T19:05:15+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:15+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:20+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:20+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 1 / 核查 9 |
| 2026-12-17T19:05:20+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:20+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:24+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:24+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:25+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:25+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:26+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:26+08:00 | EXTERNAL_IMPACT | CHECK_GITHUB |  | no_match |
| 2026-12-17T19:05:26+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | request_error |
| 2026-12-17T19:05:26+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:27+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:27+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:28+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:29+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:29+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:29+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:29+08:00 | EXTERNAL_IMPACT | CHECK_HF |  | no_match |
| 2026-12-17T19:05:29+08:00 | EXTERNAL_IMPACT | CHECK_COMMUNITY |  | no_match |
| 2026-12-17T19:05:29+08:00 | EXTERNAL_IMPACT | CHECK_INDUSTRY |  | matched |
| 2026-12-17T19:05:29+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:29+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:29+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:29+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：Schema-Guided Multi-Domain Dialogue State Tracking with Graph Attention Neural Networks | 来源 {'semanticscholar': 40, 'openalex': 40}；原始 80 条，去重后 74 条，选中 3 条 |
| 2026-12-17T19:05:29+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 1 / 核查 9 |
| 2026-12-17T19:05:29+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:29+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:31+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:31+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 2 |
| 2026-12-17T19:05:31+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:31+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:31+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（107 字符） | 扩展至 667 字符 |
| 2026-12-17T19:05:34+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:34+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 4 |
| 2026-12-17T19:05:35+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:35+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:35+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（82 字符） | 扩展至 738 字符 |
| 2026-12-17T19:05:42+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:43+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:44+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:44+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:44+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:45+08:00 | EXTERNAL_IMPACT | CHECK_GITHUB |  | matched |
| 2026-12-17T19:05:45+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | request_error |
| 2026-12-17T19:05:46+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:46+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:46+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:46+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:46+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:48+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:48+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:49+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:49+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:49+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:49+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:49+08:00 | EXTERNAL_IMPACT | CHECK_HF |  | no_match |
| 2026-12-17T19:05:49+08:00 | EXTERNAL_IMPACT | CHECK_COMMUNITY |  | no_match |
| 2026-12-17T19:05:49+08:00 | EXTERNAL_IMPACT | CHECK_INDUSTRY |  | matched |
| 2026-12-17T19:05:49+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:49+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:49+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:49+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：ACT-SQL: In-Context Learning for Text-to-SQL with Automatically-Generated Chain-of-Thought | 来源 {'semanticscholar': 40, 'openalex': 40}；原始 80 条，去重后 80 条，选中 3 条 |
| 2026-12-17T19:05:49+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 15 |
| 2026-12-17T19:05:49+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:49+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:52+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:52+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 6 |
| 2026-12-17T19:05:52+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:52+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:54+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:54+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 2 |
| 2026-12-17T19:05:54+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:54+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:05:55+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（84 字符） | 扩展至 659 字符 |
| 2026-12-17T19:05:57+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:05:57+08:00 | STOP | STOP | 预算内的代表作与候选引用已处理完毕 | 共生成 9 条证据 |


## 七、局限与未知

- 时间范围内署名论文 82 篇；其中 22 篇有 arXiv 版本，全部纳入被引补全；另取 20 篇非 arXiv 论文按预筛分补全。
- 类型平衡规则：综述与基准/数据集类论文各最多保留 1 篇，其余名额优先给方法类论文，避免代表作全部由综述或榜单占据。
- 代表作排序规则：被引次数优先，其次会议/期刊层级与年份。
- 本次共有 0 篇候选引用因全文不可得标记为未知，未计入正向证据。
- 正向证据 0 条，按主分类统计，且限定在已核查全文、定位到语境并引文回查通过的材料内。
- Semantic Scholar 的引用列表与开放获取链接存在覆盖偏差，可能遗漏部分引用。

- 未被本次实际取得并解析的材料，不纳入结论范围。
- 全文缺失与“读过正文确认无正向引用”严格区分；前者标记为未知。
- 引用者名单中的知名学者只作为候选提示，未取得个人显性评价证据时不表述为“该学者评价了目标论文”。
- 预印本与正式版按 DOI / arXiv ID / 标题去重，同一论文的多处引用不重复计为多份独立支持。

## 附录：证据表

完整字段见同目录 `evidence.csv` 与 `evidence.json`。每条证据均可通过 `source_url` 与 `citation_context` 回查原文。