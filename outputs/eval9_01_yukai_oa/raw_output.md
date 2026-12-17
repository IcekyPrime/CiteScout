# 俞凯 学术影响力调研报告（系统原始输出）

> run_id：eval9_01_yukai_oa  
> 生成时间：2026-12-17T10:50:31+08:00  
> 说明：本报告由 Scholar Citation Audit 系统自动生成，未经人工润色；人工修正须在附录中单独标明。

## 摘要

本次调研以 俞凯（Kai Yu，Shanghai Jiao Tong University）为对象，时间范围 2015–2026 年，共筛选 3 篇代表作，追踪后续引用文献 9 篇，取得并解析全文 8 篇。

在可回查原文的材料中，识别出 0 条正向实质引用证据（方法采用、方法扩展或明确正面评价），6 条经正文核查后按规则过滤（仅数据复用、背景提及或负向讨论），3 条因全文缺失或引文无法回查而未能确认用途。

上述结论严格限定于本次实际核查的材料；未取得全文的文献不纳入正向统计，也不据此推断其不存在正向引用。

### 本次关注重点

优先展示：方法采用、方法扩展、正面评价、署名身份。匹配关注项的结论排在前面，同组保留代表作与证据顺序；摘要最多五条，完整条目与总计不删减。


- **SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research**：《ReST-MCTS*: LLM Self-Training via Process Reward Guided Tree Search》署名作者中有 Jie Tang（AAAI Fellow（2023））；署名不等于个人表态。[eval9_01_yukai_oa/E04]

- **SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research**：《A Multimodal Foundation Agent for Financial Trading: Tool-Augmented, Diversified, and Generalist》署名作者中有 Bo An（AAAI Fellow（2026））；署名不等于个人表态。[eval9_01_yukai_oa/E05]

- **SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research**：《SciInstruct: a Self-Reflective Instruction Annotated Dataset for Training Scientific Language Models》署名作者中有 Jie Tang（AAAI Fellow（2023））；署名不等于个人表态。[eval9_01_yukai_oa/E06]

- **F5-TTS: A Fairytaler that Fakes Fluent and Faithful Speech with Flow Matching**：《Qwen2.5-Omni Technical Report》中的背景提及依据：“F5-TTS (Chen et al., 2024c) 1.56 | 1.83 | 8.67”[eval9_01_yukai_oa/E01]

- **F5-TTS: A Fairytaler that Fakes Fluent and Faithful Speech with Flow Matching**：《Qwen3-Omni Technical Report》中的负向/局限依据：“E2 TTS (Eskimez et al., 2024) 1.97 | 2.19 F5-TTS (Chen et al., 2024c) 1.56 | 1.83 Spark TTS (Wang et al., 2025b) 1.20 | 1.98”[eval9_01_yukai_oa/E02]


## 一、调研对象与范围

- 学者：俞凯 / Kai Yu
- 机构：Shanghai Jiao Tong University（X-LANCE）
- 主页：https://x-lance.sjtu.edu.cn/~kaiyu/index_zh.html
- 时间范围：2015–2026
- 年份：2015–2026
- 身份解析来源：faculty_registry
- 入选论文来源：https://doi.org/10.1109/TASLP.2020.3015659；xlance_seed+semanticscholar
- 引用检索实录：1434e344cb826e53a45bfed96a9d62f80fb4fcb2：来源 {'semanticscholar': 40, 'openalex': 40}；原始 80 条，去重后 76 条，选中 3 条；f53a955ea1812fb0481504fdfd8febcb2a553a45：来源 {'semanticscholar': 40, 'openalex': 40}；原始 80 条，去重后 78 条，选中 3 条；d569a6632e7087bee89a35ddf119221a3ba5bada：来源 {'semanticscholar': 11, 'openalex': 18}；原始 29 条，去重后 17 条，选中 3 条
- 来源状态：无记录
- 已取得全文来源：arxiv.org
- 代表作排序：种子预筛依据发表处、署名、年份；最终按被引数、发表处层级、年份降序，综述及基准各至多一篇；范围内有可核实的第一作者论文时保留一席，不改变入选论文的排序
- 引用候选排序：去重后按总分降序：有开放全文线索加 4 分，被引次数 / 100（最多 3 分），每位已核实头衔作者加 3 分
- 全文失败来源及次数：{"open_access": 1}
- 代表作上限（篇）：3
- 每篇引用候选上限（篇）：3
- 每篇尝试全文上限（篇）：3
- 分类文献独立硬上限（篇）：无；受候选、全文和模型调用预算约束
- 模型调用预算（次，含重试）：40
- 实际模型调用（次，含重试）：8
- OpenAlex 引用候选开关（不影响身份解析）：True
- GitHub 调查开关：False
- GitHub 高星阈值：100


## 二、数据源与方法

1. 学者身份与论文清单：优先使用课程学者库与 X-LANCE 官方论文数据；消歧依据为姓名、英文名、机构与作者列表位置。
2. 被引关系：Semantic Scholar Academic Graph API；OpenAlex 作为可选补充（未配置 Key 时自动降级）。
3. 全文获取顺序：ACL Anthology 正式版 → arXiv 预印本 → 出版社/机构开放获取版 → Unpaywall。
4. 引用语境定位：先在参考文献中匹配目标论文条目，再用编号或作者-年份在正文中定位，抽取上下文；上下文过短时自动扩展。
5. 引用性质判断：大模型仅依据给定上下文输出结构化判断，且要求逐字引文；引文无法在原文中回查时降级为 UNKNOWN。


## 三、代表作筛选

| 编号 | 代表作 | 年份 / 发表处 | 被引 | 作者角色 | 入选理由 |
|---|---|---|---|---|---|
| W01 | F5-TTS: A Fairytaler that Fakes Fluent and Faithful Speech with Flow Matching | 2025 / ACL | 745 | 第 7 / 8 位；参与论文；通讯作者：未核实 | Semantic Scholar 被引 745 次；发表于 ACL 2025；提供 arXiv 全文，可核查引用语境 |
| W02 | SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research | 2024 / AAAI | 190 | 第 8 / 8 位；参与论文；通讯作者：未核实 | Semantic Scholar 被引 190 次；发表于 AAAI 2024；类型：基准/数据集（最多各保留 1 篇）；提供 arXiv 全文，可核查引用语境 |
| W03 | Neural Network Language Model Compression With Product Quantization and Soft Binarization | 2020 / TASLP | 11 | 第 1 / 4 位；核心代表作（第一作者）；通讯作者：未核实 | Semantic Scholar 被引 11 次；发表于 TASLP 2020；官方种子作者列表首位；保留一席第一作者代表作 |


代表作排序依据：种子预筛依据发表处、署名、年份；最终按被引数、发表处层级、年份降序，综述及基准各至多一篇；范围内有可核实的第一作者论文时保留一席，不改变入选论文的排序。

## 四、逐篇引用影响力分析


### W01 F5-TTS: A Fairytaler that Fakes Fluent and Faithful Speech with Flow Matching

- 作者：Yushen Chen, Zhikang Niu, Ziyang Ma, Keqi Deng, Chunhui Wang, Jian Zhao, Kai Yu, Xie Chen
- 发表：ACL 2025
- 被引：745
- 作者角色：第 7 / 8 位；参与论文；通讯作者：未核实；作者列表第 7 位，共 8 位；来源：X-LANCE 官方论文数据。未取得正式版本通讯作者标注，角色分档为参与论文，通讯作者未核实。
- 核查统计：候选 3 篇；取得全文 3 篇；正向证据 0 条；过滤 3 条；未确认 0 条。

**贡献、后续用途与适用条件**

代表作作者在摘要中声明的贡献：“This paper introduces F5-TTS, a fully non-autoregressive text-to-speech system based on flow matching with Diffusion Transformer (DiT).” [eval9_01_yukai_oa/representative_works.json#1434e344cb826e53a45bfed96a9d62f80fb4fcb2/abstract]

- 《Qwen2.5-Omni Technical Report》中的背景提及依据：“F5-TTS (Chen et al., 2024c) 1.56 | 1.83 | 8.67”[eval9_01_yukai_oa/E01]

- 《Qwen3-Omni Technical Report》中的负向/局限依据：“E2 TTS (Eskimez et al., 2024) 1.97 | 2.19 F5-TTS (Chen et al., 2024c) 1.56 | 1.83 Spark TTS (Wang et al., 2025b) 1.20 | 1.98”[eval9_01_yukai_oa/E02]

- 《Qwen3.5-Omni Technical Report》中的负向/局限依据：“E2 TTS (Eskimez et al., 2024) 1.97 | 2.19 F5-TTS (Chen et al., 2024c) 1.56 | 1.83”[eval9_01_yukai_oa/E03]

后续论文原文依据不足，不推断其采用、扩展或评价。[eval9_01_yukai_oa/E01, eval9_01_yukai_oa/E02, eval9_01_yukai_oa/E03]

上述结论仅限原句描述的任务与条件；未明示的适用范围、性能提升或推广效果不予推断。

**引用者头衔核验**
没有可验证的署名者头衔，不据此推定个人评价。

**GitHub 调查**

状态：not_checked · 调查时间：未记录 · 星数阈值：100 · 检查 README：0。disabled stars 仅表示仓库关注度，不是采用量；README 自述不等于独立验证，未命中不等于不存在。

检索式：




本次未在该代表作的可核查引用中识别出正向实质证据。



**经正文核查后过滤**

| 证据 | 引用论文 | 性质 | 判定说明 |
|---|---|---|---|
| E01 | Qwen2.5-Omni Technical Report（2025） | 背景提及 | F5-TTS 仅以基线身份出现在零样本语音生成的对比表格中（内容一致性与说话人相似度数值），上下文没有任何文字描述其方法被采用、改造或评价，也无明确指出其不足，因此属于中性的背景/基线罗列式提及。 |
| E02 | Qwen3-Omni Technical Report（2025） | 负向/局限 + 背景提及 | 目标论文仅作为零样本语音生成的基线模型出现在对比表格中，其得分（1.56|1.83）低于 Qwen3-Omni 的（1.07|1.39），但正文并未对其作出显式评价或指出局限，故判为基线对比型引用，且证据有限。 |
| E03 | Qwen3.5-Omni Technical Report（2026） | 负向/局限 + 背景提及 | 目标论文仅作为 WER 对比表格中的一条基线被列出，其数值（1.56 | 1.83）低于/高于同表内 Qwen3.5-Omni-Plus（0.99 | 1.26），属于被数值比较超过的基线，但文中未出现任何文字性评价或方法使用描述，因此更接近基线比较而非方法采用。 |





### W02 SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research

- 作者：Liangtai Sun, Yang Han, Zihan Zhao, Da Ma, Zhennan Shen, Baocai Chen, Lu Chen, Kai Yu
- 发表：AAAI 2024
- 被引：190
- 作者角色：第 8 / 8 位；参与论文；通讯作者：未核实；作者列表第 8 位，共 8 位；来源：X-LANCE 官方论文数据。未取得正式版本通讯作者标注，角色分档为参与论文，通讯作者未核实。 该文为末位作者；末位署名本身不能证明通讯作者或课题主导身份，需以正式版本标注为准。
- 核查统计：候选 3 篇；取得全文 3 篇；正向证据 0 条；过滤 2 条；未确认 1 条。

**贡献、后续用途与适用条件**

代表作作者在摘要中声明的贡献：“In this paper, we propose SciEval, a comprehensive and multi-disciplinary evaluation benchmark to address these issues.” [eval9_01_yukai_oa/representative_works.json#f53a955ea1812fb0481504fdfd8febcb2a553a45/abstract]

- 《ReST-MCTS*: LLM Self-Training via Process Reward Guided Tree Search》中的仅数据复用依据：“we perform benchmark experiments on SciBench [34] in Tabel 4 and SciEval [35] in Table 8”[eval9_01_yukai_oa/E04]

- 《SciInstruct: a Self-Reflective Instruction Annotated Dataset for Training Scientific Language Models》中的背景提及依据：“Despite these promising proof-of-concept trials, recent studies [6; 7; 8; 9] show that even advanced LLMs like GPT-3.5 and GPT-4 struggle with basic scientific problems, achieving only 28.52% accuracy on some college-level textbook questions.”[eval9_01_yukai_oa/E06]

后续论文原文依据不足，不推断其采用、扩展或评价。[eval9_01_yukai_oa/E04, eval9_01_yukai_oa/E05, eval9_01_yukai_oa/E06]

上述结论仅限原句描述的任务与条件；未明示的适用范围、性能提升或推广效果不予推断。

**引用者头衔核验**

- 《ReST-MCTS*: LLM Self-Training via Process Reward Guided Tree Search》署名作者中有 Jie Tang（AAAI Fellow（2023））；署名不等于个人表态。[eval9_01_yukai_oa/E04] 头衔来源：https://aaai.org/about-aaai/aaai-awards/the-aaai-fellows-program/elected-aaai-fellows/

- 《A Multimodal Foundation Agent for Financial Trading: Tool-Augmented, Diversified, and Generalist》署名作者中有 Bo An（AAAI Fellow（2026））；署名不等于个人表态。[eval9_01_yukai_oa/E05] 头衔来源：https://aaai.org/about-aaai/aaai-awards/the-aaai-fellows-program/elected-aaai-fellows/

- 《SciInstruct: a Self-Reflective Instruction Annotated Dataset for Training Scientific Language Models》署名作者中有 Jie Tang（AAAI Fellow（2023））；署名不等于个人表态。[eval9_01_yukai_oa/E06] 头衔来源：https://aaai.org/about-aaai/aaai-awards/the-aaai-fellows-program/elected-aaai-fellows/


**GitHub 调查**

状态：not_checked · 调查时间：未记录 · 星数阈值：100 · 检查 README：0。disabled stars 仅表示仓库关注度，不是采用量；README 自述不等于独立验证，未命中不等于不存在。

检索式：




本次未在该代表作的可核查引用中识别出正向实质证据。



**经正文核查后过滤**

| 证据 | 引用论文 | 性质 | 判定说明 |
|---|---|---|---|
| E04 | ReST-MCTS*: LLM Self-Training via Process Reward Guided Tree Search（2024） | 仅数据复用 | 后续论文只是把 SciEval 当作评测基准来开展实验，没有提到采用目标论文的方法。 |
| E06 | SciInstruct: a Self-Reflective Instruction Annotated Dataset for Training Scientific Language Models（2024） | 背景提及 | 目标论文被列为近期研究之一，用于背景性说明当前LLM在科学问题上表现不佳，未见采用其方法、数据或对其作出实质评价。 |



**未能确认用途**

| 证据 | 引用论文 | 状态 | 原因 |
|---|---|---|---|
| E05 | A Multimodal Foundation Agent for Financial Trading: Tool-Augmented, Diversified, and Generalist（2024） | VERIFIED_FULLTEXT | 模型判定为用途未知：上下文仅列举基准名称和编号引用，未出现目标论文标题、作者或SciEval，无法确认目标论文是否被引用及引用方式。 |




### W03 Neural Network Language Model Compression With Product Quantization and Soft Binarization

- 作者：Kai Yu, Rao Ma, Kaiyu Shi, Qi Liu
- 发表：TASLP 2020
- 被引：11
- 作者角色：第 1 / 4 位；核心代表作（第一作者）；通讯作者：未核实；作者列表第 1 位，共 4 位；来源：https://doi.org/10.1109/TASLP.2020.3015659。第一作者，角色分档为核心代表作（第一作者）。
- 核查统计：候选 3 篇；取得全文 2 篇；正向证据 0 条；过滤 1 条；未确认 2 条。

**贡献、后续用途与适用条件**

本次归档摘要没有可直接摘录的贡献声明，不从标题推断。 [eval9_01_yukai_oa/representative_works.json#d569a6632e7087bee89a35ddf119221a3ba5bada/abstract]

- 《Mixed Precision Low-Bit Quantization of Neural Network Language Models for Speech Recognition》中的背景提及依据：“In contrast to the extensive prior research works on low-bit quantization methods primarily targeting computer vision tasks [31]-[37], [52], only limited previous research in this direction has been conducted in the context of language modelling [57], [58] and ASR systems [56], [59].”[eval9_01_yukai_oa/E08]

后续论文原文依据不足，不推断其采用、扩展或评价。[eval9_01_yukai_oa/E07, eval9_01_yukai_oa/E08, eval9_01_yukai_oa/E09]

上述结论仅限原句描述的任务与条件；未明示的适用范围、性能提升或推广效果不予推断。

**引用者头衔核验**
没有可验证的署名者头衔，不据此推定个人评价。

**GitHub 调查**

状态：not_checked · 调查时间：未记录 · 星数阈值：100 · 检查 README：0。disabled stars 仅表示仓库关注度，不是采用量；README 自述不等于独立验证，未命中不等于不存在。

检索式：




本次未在该代表作的可核查引用中识别出正向实质证据。



**经正文核查后过滤**

| 证据 | 引用论文 | 性质 | 判定说明 |
|---|---|---|---|
| E08 | Mixed Precision Low-Bit Quantization of Neural Network Language Models for Speech Recognition（2021） | 背景提及 | 该句仅将目标论文所在文献群作为语言建模低比特量化方面的有限先前研究进行背景性列举，未说明采用、扩展、评价或对比其具体方法。 |



**未能确认用途**

| 证据 | 引用论文 | 状态 | 原因 |
|---|---|---|---|
| E07 | Efficient Training and Inference: Techniques for Large Language Models Using Llama（2024） | FULLTEXT_UNAVAILABLE | 未取得可解析全文，引用用途未知，不计入正向证据。 |
| E09 | Mixed Precision Quantization of Transformer Language Models for Speech Recognition（2021） | VERIFIED_FULLTEXT | 模型判定为用途未知：上下文仅以编号[23]笼统提及“LSTM-RNN LMs”的低比特量化工作，未给出参考文献条目或作者姓名，无法确认[23]即为目标论文，也无法确定其引用性质。 |





## 五、覆盖统计

| 指标 | 数值 |
|---|---|
| 代表作数 | 3 |
| 有引用记录的代表作 | 3 |
| 检索到的候选引用（原始 / 去重后 / 最终核查） | 189 / 171 / 9 |
| 尝试获取全文 | 9 |
| 成功获取全文 | 8 |
| 成功解析全文 | 8 |
| 定位到引用语境 | 8 |
| 完成分类 | 8 |
| 正向证据 | 0 |
| 过滤（数据复用/背景/负向） | 6 |
| 全文缺失导致未知 | 1 |
| 超出全文预算未核查 | 0 |
| 引文回查失败 | 0 |

失败来源统计：{"open_access": 1}

## 六、Agent 自主决策记录

| 时间 | 步骤 | 动作 | 触发 | 结果 |
|---|---|---|---|---|
| 2026-12-17T10:49:59+08:00 | RESOLVE_SCHOLAR | USE_REGISTRY | 输入学者：俞凯；机构：上海交通大学 | resolved；机构归一化为 Shanghai Jiao Tong University（alias，1.0） |
| 2026-12-17T10:50:00+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T10:50:00+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:00+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:00+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:00+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:00+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:00+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:00+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:00+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:00+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:00+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:00+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:00+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:00+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:00+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:00+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:01+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T10:50:01+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:01+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:01+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:01+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:01+08:00 | SELECT_WORKS | SELECT_TOP_N | 时间范围 2015-2026 | 选中 3 篇代表作 |
| 2026-12-17T10:50:01+08:00 | EXTERNAL_IMPACT | CHECK_GITHUB |  | not_checked |
| 2026-12-17T10:50:01+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:01+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:01+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:01+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:01+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:01+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：F5-TTS: A Fairytaler that Fakes Fluent and Faithful Speech with Flow Matching | 来源 {'semanticscholar': 40, 'openalex': 40}；原始 80 条，去重后 76 条，选中 3 条 |
| 2026-12-17T10:50:01+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 14 |
| 2026-12-17T10:50:02+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T10:50:02+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:05+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T10:50:05+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 38 |
| 2026-12-17T10:50:05+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T10:50:05+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:09+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T10:50:09+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 1 |
| 2026-12-17T10:50:09+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T10:50:09+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:12+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T10:50:12+08:00 | EXTERNAL_IMPACT | CHECK_GITHUB |  | not_checked |
| 2026-12-17T10:50:12+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:12+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:12+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:12+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research | 来源 {'semanticscholar': 40, 'openalex': 40}；原始 80 条，去重后 78 条，选中 3 条 |
| 2026-12-17T10:50:12+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 1 / 核查 6 |
| 2026-12-17T10:50:12+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:12+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:12+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（134 字符） | 扩展至 595 字符 |
| 2026-12-17T10:50:14+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T10:50:14+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 1 / 核查 12 |
| 2026-12-17T10:50:14+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:14+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:18+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T10:50:18+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 1 / 核查 9 |
| 2026-12-17T10:50:18+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:18+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:23+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T10:50:23+08:00 | EXTERNAL_IMPACT | CHECK_GITHUB |  | not_checked |
| 2026-12-17T10:50:23+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:23+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:23+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:23+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：Neural Network Language Model Compression With Product Quantization and Soft Binarization | 来源 {'semanticscholar': 11, 'openalex': 18}；原始 29 条，去重后 17 条，选中 3 条 |
| 2026-12-17T10:50:23+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 3 |
| 2026-12-17T10:50:24+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T10:50:24+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T10:50:24+08:00 | ACQUIRE_FULLTEXT | SEARCH_ALTERNATIVE_VERSION | 全文获取失败：Efficient Training and Inference: Techniques for Large Language Models Using Llama | FAILED |
| 2026-12-17T10:50:24+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 5 |
| 2026-12-17T10:50:24+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:24+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:28+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T10:50:28+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 5 |
| 2026-12-17T10:50:28+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:28+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T10:50:31+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T10:50:31+08:00 | STOP | STOP | 预算内的代表作与候选引用已处理完毕 | 共生成 9 条证据 |


## 七、局限与未知

- 时间范围内署名论文 265 篇；其中 51 篇有 arXiv 版本，全部纳入被引补全；另取 20 篇非 arXiv 论文按预筛分补全。
- 按预筛分补入一篇原未进短名单的第一作者论文。
- 类型平衡规则：综述与基准/数据集类论文各最多保留 1 篇，其余名额优先给方法类论文，避免代表作全部由综述或榜单占据。
- 代表作排序规则：被引次数优先，其次会议/期刊层级与年份。
- 本次共有 1 篇候选引用因全文不可得标记为未知，未计入正向证据。
- 正向证据 0 条，按主分类统计，且限定在已核查全文、定位到语境并引文回查通过的材料内。
- Semantic Scholar 的引用列表与开放获取链接存在覆盖偏差，可能遗漏部分引用。

- 未被本次实际取得并解析的材料，不纳入结论范围。
- 全文缺失与“读过正文确认无正向引用”严格区分；前者标记为未知。
- 引用者名单中的知名学者只作为候选提示，未取得个人显性评价证据时不表述为“该学者评价了目标论文”。
- 预印本与正式版按 DOI / arXiv ID / 标题去重，同一论文的多处引用不重复计为多份独立支持。

## 附录：证据表

完整字段见同目录 `evidence.csv` 与 `evidence.json`。每条证据均可通过 `source_url` 与 `citation_context` 回查原文。