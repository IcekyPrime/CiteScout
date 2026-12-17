# 陈谐 学术影响力调研报告（系统原始输出）

> run_id：eval9_04_xiechen_s2  
> 生成时间：2026-12-17T11:26:37+08:00  
> 说明：本报告由 Scholar Citation Audit 系统自动生成，未经人工润色；人工修正须在附录中单独标明。

## 摘要

本次调研以 陈谐（Xie Chen，Shanghai Jiao Tong University）为对象，时间范围 2015–2026 年，共筛选 3 篇代表作，追踪后续引用文献 9 篇，取得并解析全文 5 篇。

在可回查原文的材料中，识别出 2 条正向实质引用证据（方法采用、方法扩展或明确正面评价），2 条经正文核查后按规则过滤（仅数据复用、背景提及或负向讨论），5 条因全文缺失或引文无法回查而未能确认用途。

上述结论严格限定于本次实际核查的材料；未取得全文的文献不纳入正向统计，也不据此推断其不存在正向引用。

### 本次关注重点

优先展示：方法采用、方法扩展、正面评价、署名身份。匹配关注项的结论排在前面，同组保留代表作与证据顺序；摘要最多五条，完整条目与总计不删减。


- **emotion2vec: Self-supervised pre-training for speech emotion representation**：《Voice-Native LLMs Hear Frustration but Do Not Listen to It》中的方法采用依据：“we verify expression with 2 speech-emotion recognizers (SER) (Wagner et al., 2023; Ma et al., 2023) and human listeners, independently of the evaluated models”[eval9_04_xiechen_s2/E04]

- **Front-End Adapter: Adapting Front-End Input of Speech based Self-Supervised Learning for Speech Recognition**：《EFFUSE: Efficient Self-Supervised Feature Fusion for E2E ASR in Low Resource and Multilingual Scenarios》中的正面评价依据：“methods such as feature fusion [12], adapters [13, 14], teacher-student distillation [1519], and continual training [20-23], have been proposed, which have shown performance improvements for different target domains.”[eval9_04_xiechen_s2/E07]

- **F5-TTS: A Fairytaler that Fakes Fluent and Faithful Speech with Flow Matching**：《Reveal Time Distribution Distillation: Accelerating Masked Diffusion Text to Speech》中的背景提及依据：“MaskGCT [2], F5-TTS [14], IndicF5 [15], and Sooktam-2 [16] establish cross-family competitiveness, while equal-call OmniVoice pairs isolate RTD's effect.”[eval9_04_xiechen_s2/E01]

- **F5-TTS: A Fairytaler that Fakes Fluent and Faithful Speech with Flow Matching**：《Alania-2: Turkish text-to-speech with instant and fine-tuned voice cloning》中的背景提及依据：“CosyVoice (Du et al., 2024) combines supervised semantic tokens with flow matching, and F5-TTS (Chen et al., 2025b) removes the need for explicit text-speech alignment.”[eval9_04_xiechen_s2/E03]


## 一、调研对象与范围

- 学者：陈谐 / Xie Chen
- 机构：Shanghai Jiao Tong University（X-LANCE）
- 主页：https://chenxie95.github.io/
- 时间范围：2015–2026
- 年份：2015–2026
- 身份解析来源：faculty_registry
- 入选论文来源：xlance_seed+semanticscholar
- 引用检索实录：1434e344cb826e53a45bfed96a9d62f80fb4fcb2：来源 {'semanticscholar': 40}；原始 40 条，去重后 40 条，选中 3 条；59e2330f60fc8e64351d10ddb724e67e81d67da6：来源 {'semanticscholar': 40}；原始 40 条，去重后 40 条，选中 3 条；a9e80d352ec6e7e7f1da8802dc65d3ccc39018a7：来源 {'semanticscholar': 6}；原始 6 条，去重后 4 条，选中 3 条
- 来源状态：无记录
- 已取得全文来源：arxiv.org
- 代表作排序：种子预筛依据发表处、署名、年份；最终按被引数、发表处层级、年份降序，综述及基准各至多一篇；范围内有可核实的第一作者论文时保留一席，不改变入选论文的排序
- 引用候选排序：去重后按总分降序：有开放全文线索加 4 分，被引次数 / 100（最多 3 分），每位已核实头衔作者加 3 分
- 全文失败来源及次数：{"open_access": 3}
- 代表作上限（篇）：3
- 每篇引用候选上限（篇）：3
- 每篇尝试全文上限（篇）：3
- 分类文献独立硬上限（篇）：无；受候选、全文和模型调用预算约束
- 模型调用预算（次，含重试）：40
- 实际模型调用（次，含重试）：4
- OpenAlex 引用候选开关（不影响身份解析）：False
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
| W01 | F5-TTS: A Fairytaler that Fakes Fluent and Faithful Speech with Flow Matching | 2025 / ACL | 745 | 第 8 / 8 位；参与论文；通讯作者：未核实 | Semantic Scholar 被引 745 次；发表于 ACL 2025；提供 arXiv 全文，可核查引用语境 |
| W02 | emotion2vec: Self-supervised pre-training for speech emotion representation | 2024 / ACL | 525 | 第 7 / 7 位；参与论文；通讯作者：未核实 | Semantic Scholar 被引 525 次；发表于 ACL 2024；提供 arXiv 全文，可核查引用语境 |
| W03 | Front-End Adapter: Adapting Front-End Input of Speech based Self-Supervised Learning for Speech Recognition | 2023 / ICASSP | 6 | 第 1 / 5 位；核心代表作（第一作者）；通讯作者：未核实 | Semantic Scholar 被引 6 次；发表于 ICASSP 2023；官方种子作者列表首位；保留一席第一作者代表作 |


代表作排序依据：种子预筛依据发表处、署名、年份；最终按被引数、发表处层级、年份降序，综述及基准各至多一篇；范围内有可核实的第一作者论文时保留一席，不改变入选论文的排序。

## 四、逐篇引用影响力分析


### W01 F5-TTS: A Fairytaler that Fakes Fluent and Faithful Speech with Flow Matching

- 作者：Yushen Chen, Zhikang Niu, Ziyang Ma, Keqi Deng, Chunhui Wang, Jian Zhao, Kai Yu, Xie Chen
- 发表：ACL 2025
- 被引：745
- 作者角色：第 8 / 8 位；参与论文；通讯作者：未核实；作者列表第 8 位，共 8 位；来源：X-LANCE 官方论文数据。未取得正式版本通讯作者标注，角色分档为参与论文，通讯作者未核实。 该文为末位作者；末位署名本身不能证明通讯作者或课题主导身份，需以正式版本标注为准。
- 核查统计：候选 3 篇；取得全文 2 篇；正向证据 0 条；过滤 2 条；未确认 1 条。

**贡献、后续用途与适用条件**

代表作作者在摘要中声明的贡献：“This paper introduces F5-TTS, a fully non-autoregressive text-to-speech system based on flow matching with Diffusion Transformer (DiT).” [eval9_04_xiechen_s2/representative_works.json#1434e344cb826e53a45bfed96a9d62f80fb4fcb2/abstract]

- 《Reveal Time Distribution Distillation: Accelerating Masked Diffusion Text to Speech》中的背景提及依据：“MaskGCT [2], F5-TTS [14], IndicF5 [15], and Sooktam-2 [16] establish cross-family competitiveness, while equal-call OmniVoice pairs isolate RTD's effect.”[eval9_04_xiechen_s2/E01]

- 《Alania-2: Turkish text-to-speech with instant and fine-tuned voice cloning》中的背景提及依据：“CosyVoice (Du et al., 2024) combines supervised semantic tokens with flow matching, and F5-TTS (Chen et al., 2025b) removes the need for explicit text-speech alignment.”[eval9_04_xiechen_s2/E03]

后续论文原文依据不足，不推断其采用、扩展或评价。[eval9_04_xiechen_s2/E01, eval9_04_xiechen_s2/E02, eval9_04_xiechen_s2/E03]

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
| E01 | Reveal Time Distribution Distillation: Accelerating Masked Diffusion Text to Speech（2026） | 背景提及 | 上下文仅在并列列举跨家族外部系统时提及 F5-TTS，用于说明跨家族竞争力与对比设置，未描述采用其方法，也无对其不足或优劣的明确评价；后续“both external systems”指代不明确，故判为背景性提及。 |
| E03 | Alania-2: Turkish text-to-speech with instant and fine-tuned voice cloning（2026） | 背景提及 | 该句在相关工作中概述 F5-TTS 的特点，仅说明其无需显式文本-语音对齐，未见采用、扩展、评价或负面比较。 |



**未能确认用途**

| 证据 | 引用论文 | 状态 | 原因 |
|---|---|---|---|
| E02 | Beyond Known Speakers: Enhancing Spoofing Detection Generalization with VIVED（2026） | FULLTEXT_UNAVAILABLE | 未取得可解析全文，引用用途未知，不计入正向证据。 |




### W02 emotion2vec: Self-supervised pre-training for speech emotion representation

- 作者：Ziyang Ma, Zhisheng Zheng, Jiaxin Ye, Jinchao Li, Zhifu Gao, Shiliang Zhang, Xie Chen
- 发表：ACL 2024
- 被引：525
- 作者角色：第 7 / 7 位；参与论文；通讯作者：未核实；作者列表第 7 位，共 7 位；来源：X-LANCE 官方论文数据。未取得正式版本通讯作者标注，角色分档为参与论文，通讯作者未核实。 该文为末位作者；末位署名本身不能证明通讯作者或课题主导身份，需以正式版本标注为准。
- 核查统计：候选 3 篇；取得全文 2 篇；正向证据 1 条；过滤 0 条；未确认 2 条。

**贡献、后续用途与适用条件**

代表作作者在摘要中声明的贡献：“We propose emotion2vec, a universal speech emotion representation model.” [eval9_04_xiechen_s2/representative_works.json#59e2330f60fc8e64351d10ddb724e67e81d67da6/abstract]

- 《Voice-Native LLMs Hear Frustration but Do Not Listen to It》中的方法采用依据：“we verify expression with 2 speech-emotion recognizers (SER) (Wagner et al., 2023; Ma et al., 2023) and human listeners, independently of the evaluated models”[eval9_04_xiechen_s2/E04]



上述结论仅限原句描述的任务与条件；未明示的适用范围、性能提升或推广效果不予推断。

**引用者头衔核验**
没有可验证的署名者头衔，不据此推定个人评价。

**GitHub 调查**

状态：not_checked · 调查时间：未记录 · 星数阈值：100 · 检查 README：0。disabled stars 仅表示仓库关注度，不是采用量；README 自述不等于独立验证，未命中不等于不存在。

检索式：




**正向实质引用证据**

| 证据 | 引用论文 | 性质 | 原文片段 | 位置 |
|---|---|---|---|---|
| E04 | Voice-Native LLMs Hear Frustration but Do Not Listen to It（2026） | 方法采用 | As manipulation checks (Hauser et al., 2018), we verify expression with 2 speech-emotion recognizers (SER) (Wagner et al., 2023; Ma et al., 2023) and human listeners,... | p.2, §Introduction |




**未能确认用途**

| 证据 | 引用论文 | 状态 | 原因 |
|---|---|---|---|
| E05 | LoRA-Efficient Multi-Task Learning with Joint Semantic and Paralinguistic Distillation for Speech Emotion Recognition（2026） | FULLTEXT_UNAVAILABLE | 未取得可解析全文，引用用途未知，不计入正向证据。 |
| E06 | What Matters in Preference Post-Training of Continuous Autoregressive Speech Language Models（2026） | VERIFIED_FULLTEXT | 已取得全文，但未能定位到明确引用语境，标记未知。 |




### W03 Front-End Adapter: Adapting Front-End Input of Speech based Self-Supervised Learning for Speech Recognition

- 作者：Xie Chen, Ziyang Ma, Changli Tang, Yujin Wang, Zhisheng Zheng
- 发表：ICASSP 2023
- 被引：6
- 作者角色：第 1 / 5 位；核心代表作（第一作者）；通讯作者：未核实；作者列表第 1 位，共 5 位；来源：X-LANCE 官方论文数据。第一作者，角色分档为核心代表作（第一作者）。
- 核查统计：候选 3 篇；取得全文 1 篇；正向证据 1 条；过滤 0 条；未确认 2 条。

**贡献、后续用途与适用条件**

代表作作者在摘要中声明的贡献：“In this paper, we propose a simple but effective front-end adapter to address this front-end discrepancy.” [eval9_04_xiechen_s2/representative_works.json#a9e80d352ec6e7e7f1da8802dc65d3ccc39018a7/abstract]

- 《EFFUSE: Efficient Self-Supervised Feature Fusion for E2E ASR in Low Resource and Multilingual Scenarios》中的正面评价依据：“methods such as feature fusion [12], adapters [13, 14], teacher-student distillation [1519], and continual training [20-23], have been proposed, which have shown performance improvements for different target domains.”[eval9_04_xiechen_s2/E07]



上述结论仅限原句描述的任务与条件；未明示的适用范围、性能提升或推广效果不予推断。

**引用者头衔核验**
没有可验证的署名者头衔，不据此推定个人评价。

**GitHub 调查**

状态：not_checked · 调查时间：未记录 · 星数阈值：100 · 检查 README：0。disabled stars 仅表示仓库关注度，不是采用量；README 自述不等于独立验证，未命中不等于不存在。

检索式：




**正向实质引用证据**

| 证据 | 引用论文 | 性质 | 原文片段 | 位置 |
|---|---|---|---|---|
| E07 | EFFUSE: Efficient Self-Supervised Feature Fusion for E2E ASR in Low Resource and Multilingual Scenarios（2023） | 正面评价 + 背景提及 | As a result, methods such as feature fusion [12], adapters [13, 14], teacher-student distillation [1519], and continual training [20-23], have been proposed, which have shown... | p.1, §Introduction |




**未能确认用途**

| 证据 | 引用论文 | 状态 | 原因 |
|---|---|---|---|
| E08 | Data-driven insights into speech impairment: an indepth survey of learning techniques, challenges, and opportunities（2026） | FULLTEXT_UNAVAILABLE | 未取得可解析全文，引用用途未知，不计入正向证据。 |
| E09 | EFFUSE: Efficient Self-Supervised Feature Fusion for E2E ASR in Multilingual and Low Resource Scenarios（2023） | FULLTEXT_UNAVAILABLE | 未取得可解析全文，引用用途未知，不计入正向证据。 |





## 五、覆盖统计

| 指标 | 数值 |
|---|---|
| 代表作数 | 3 |
| 有引用记录的代表作 | 3 |
| 检索到的候选引用（原始 / 去重后 / 最终核查） | 86 / 84 / 9 |
| 尝试获取全文 | 9 |
| 成功获取全文 | 5 |
| 成功解析全文 | 5 |
| 定位到引用语境 | 4 |
| 完成分类 | 4 |
| 正向证据 | 2 |
| 过滤（数据复用/背景/负向） | 2 |
| 全文缺失导致未知 | 4 |
| 超出全文预算未核查 | 0 |
| 引文回查失败 | 1 |

失败来源统计：{"open_access": 3}

## 六、Agent 自主决策记录

| 时间 | 步骤 | 动作 | 触发 | 结果 |
|---|---|---|---|---|
| 2026-12-17T11:25:52+08:00 | RESOLVE_SCHOLAR | USE_REGISTRY | 输入学者：陈谐；机构：上海交通大学 | resolved；机构归一化为 Shanghai Jiao Tong University（alias，1.0） |
| 2026-12-17T11:25:53+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T11:25:56+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T11:25:56+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:25:56+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:25:56+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:25:56+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:25:56+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:25:56+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:25:56+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:25:56+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:25:56+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:25:56+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:25:56+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:25:56+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:25:56+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:25:56+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:25:56+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:25:56+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:25:56+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:25:56+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:25:56+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:25:56+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:25:56+08:00 | SELECT_WORKS | SELECT_TOP_N | 时间范围 2015-2026 | 选中 3 篇代表作 |
| 2026-12-17T11:25:56+08:00 | EXTERNAL_IMPACT | CHECK_GITHUB |  | not_checked |
| 2026-12-17T11:25:56+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:25:56+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:25:56+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:25:56+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：F5-TTS: A Fairytaler that Fakes Fluent and Faithful Speech with Flow Matching | 来源 {'semanticscholar': 40}；原始 40 条，去重后 40 条，选中 3 条 |
| 2026-12-17T11:25:56+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 2 |
| 2026-12-17T11:25:56+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:25:56+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（153 字符） | 扩展至 554 字符 |
| 2026-12-17T11:25:59+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T11:26:00+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 5 |
| 2026-12-17T11:26:00+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:26:02+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T11:26:02+08:00 | ACQUIRE_FULLTEXT | SEARCH_ALTERNATIVE_VERSION | 全文获取失败：Beyond Known Speakers: Enhancing Spoofing Detection Generalization with VIVED | FAILED |
| 2026-12-17T11:26:02+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 4 |
| 2026-12-17T11:26:02+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:26:02+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（168 字符） | 扩展至 633 字符 |
| 2026-12-17T11:26:04+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T11:26:04+08:00 | EXTERNAL_IMPACT | CHECK_GITHUB |  | not_checked |
| 2026-12-17T11:26:04+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:26:05+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：emotion2vec: Self-supervised pre-training for speech emotion representation | 来源 {'semanticscholar': 40}；原始 40 条，去重后 40 条，选中 3 条 |
| 2026-12-17T11:26:05+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 3 |
| 2026-12-17T11:26:05+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T11:26:13+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T11:26:13+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 9 |
| 2026-12-17T11:26:14+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T11:26:16+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T11:26:19+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T11:26:20+08:00 | ACQUIRE_FULLTEXT | SEARCH_ALTERNATIVE_VERSION | 全文获取失败：LoRA-Efficient Multi-Task Learning with Joint Semantic and Paralinguistic Distillation for Speech Emotion Recognition | FAILED |
| 2026-12-17T11:26:20+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 9 |
| 2026-12-17T11:26:20+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T11:26:21+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T11:26:21+08:00 | LOCATE_CONTEXT | STOP_FOR_THIS_PAPER | 正文中未定位到目标论文的引用语境 | context_not_found |
| 2026-12-17T11:26:21+08:00 | EXTERNAL_IMPACT | CHECK_GITHUB |  | not_checked |
| 2026-12-17T11:26:21+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:26:21+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：Front-End Adapter: Adapting Front-End Input of Speech based Self-Supervised Learning for Speech Recognition | 来源 {'semanticscholar': 6}；原始 6 条，去重后 4 条，选中 3 条 |
| 2026-12-17T11:26:21+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 4 |
| 2026-12-17T11:26:21+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:26:21+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:26:27+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T11:26:27+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 6 |
| 2026-12-17T11:26:27+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:26:31+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T11:26:35+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T11:26:36+08:00 | ACQUIRE_FULLTEXT | SEARCH_ALTERNATIVE_VERSION | 全文获取失败：Data-driven insights into speech impairment: an indepth survey of learning techniques, challenges, and opportunities | FAILED |
| 2026-12-17T11:26:36+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 4 |
| 2026-12-17T11:26:37+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T11:26:37+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T11:26:37+08:00 | ACQUIRE_FULLTEXT | SEARCH_ALTERNATIVE_VERSION | 全文获取失败：EFFUSE: Efficient Self-Supervised Feature Fusion for E2E ASR in Multilingual and Low Resource Scenarios | FAILED |
| 2026-12-17T11:26:37+08:00 | STOP | STOP | 预算内的代表作与候选引用已处理完毕 | 共生成 9 条证据 |


## 七、局限与未知

- 时间范围内署名论文 63 篇；其中 35 篇有 arXiv 版本，全部纳入被引补全；另取 20 篇非 arXiv 论文按预筛分补全。
- 类型平衡规则：综述与基准/数据集类论文各最多保留 1 篇，其余名额优先给方法类论文，避免代表作全部由综述或榜单占据。
- 代表作排序规则：被引次数优先，其次会议/期刊层级与年份。
- 本次共有 4 篇候选引用因全文不可得标记为未知，未计入正向证据。
- 正向证据 2 条，按主分类统计，且限定在已核查全文、定位到语境并引文回查通过的材料内。
- Semantic Scholar 的引用列表与开放获取链接存在覆盖偏差，可能遗漏部分引用。

- 未被本次实际取得并解析的材料，不纳入结论范围。
- 全文缺失与“读过正文确认无正向引用”严格区分；前者标记为未知。
- 引用者名单中的知名学者只作为候选提示，未取得个人显性评价证据时不表述为“该学者评价了目标论文”。
- 预印本与正式版按 DOI / arXiv ID / 标题去重，同一论文的多处引用不重复计为多份独立支持。

## 附录：证据表

完整字段见同目录 `evidence.csv` 与 `evidence.json`。每条证据均可通过 `source_url` 与 `citation_context` 回查原文。