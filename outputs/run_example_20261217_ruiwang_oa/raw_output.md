# 王瑞 学术影响力调研报告（系统原始输出）

> run_id：run_example_20261217_ruiwang_oa  
> 生成时间：2026-12-17T19:02:45+08:00  
> 说明：本报告由 Scholar Citation Audit 系统自动生成，未经人工润色；人工修正须在附录中单独标明。

## 摘要

本次调研以 王瑞（Rui Wang，Shanghai Jiao Tong University）为对象，时间范围 2015–2026 年，共筛选 3 篇代表作，追踪后续引用文献 9 篇，取得并解析全文 8 篇。

在可回查原文的材料中，识别出 1 条正向实质引用证据（方法采用、方法扩展或明确正面评价），6 条经正文核查后按规则过滤（仅数据复用、背景提及或负向讨论），2 条因全文缺失或引文无法回查而未能确认用途。

上述结论严格限定于本次实际核查的材料；未取得全文的文献不纳入正向统计，也不据此推断其不存在正向引用。

### 本次关注重点

优先展示：方法采用、方法扩展、正面评价、署名身份。匹配关注项的结论排在前面，同组保留代表作与证据顺序；摘要最多五条，完整条目与总计不删减。


- **Exploring Human-Like Translation Strategy with Large Language Models**：《Encouraging Divergent Thinking in Large Language Models through Multi-Agent Debate》中的方法采用依据：“MAPS (He et al., 2024): This method enables LLMs to mimic the human translation process: analyze before translate, which can be viewed as a chain-of-thought method applied to translation.”[run_example_20261217_ruiwang_oa/E01]

- **Exploring Human-Like Translation Strategy with Large Language Models**：《The Prompt Report: A Systematic Survey of Prompt Engineering Techniques》中的背景提及依据：“Multi-Aspect Prompting and Selection (MAPS) (He et al., 2023b) mimics the human translation process, which involves multiple preparatory steps to ensure high-quality output.”[run_example_20261217_ruiwang_oa/E02]

- **Exploring Human-Like Translation Strategy with Large Language Models**：《A survey of multilingual large language models》中的背景提及依据：“MAPS (He et al., 2023b)”[run_example_20261217_ruiwang_oa/E03]

- **NICT’s Unsupervised Neural and Statistical Machine Translation Systems for the WMT19 News Translation Task**：《Findings of the 2019 Conference on Machine Translation (WMT19)》中的背景提及依据：“NICT (Marie et al., 2019b) submitted also an unsupervised neural machine translation system developed for the news translation task for German→Czech translation direction”[run_example_20261217_ruiwang_oa/E04]

- **NICT’s Unsupervised Neural and Statistical Machine Translation Systems for the WMT19 News Translation Task**：《Pivot-based Transfer Learning for Neural Machine Translation between Non-English Languages》中的负向/局限依据：“Ours yield 17.2% BLEU, which is much better than the best single unsupervised system of the winner of the task (15.5%) (Marie et al., 2019).”[run_example_20261217_ruiwang_oa/E06]


## 一、调研对象与范围

- 学者：王瑞 / Rui Wang
- 机构：Shanghai Jiao Tong University（Language Intelligence Lab）
- 主页：https://wangruinlp.github.io/
- 时间范围：2015–2026
- 年份：2015–2026
- 身份解析来源：faculty_registry
- 入选论文来源：https://aclanthology.org/2021.eacl-tutorials.5/；https://aclanthology.org/2024.tacl-1.13/；https://aclanthology.org/W19-5330/
- 引用检索实录：9702aa281204e7a692fb3ecc83981198426ff70d：来源 {'semanticscholar': 40, 'openalex': 40}；原始 80 条，去重后 71 条，选中 3 条；d802623e75b44b227acf33aec26a1607da2898b6：来源 {'semanticscholar': 22, 'openalex': 25}；原始 47 条，去重后 25 条，选中 3 条；a42381c915aa4230b727d2402907ad922ea4dd37：来源 {'semanticscholar': 5, 'openalex': 4}；原始 9 条，去重后 5 条，选中 3 条
- 来源状态：无记录
- 已取得全文来源：aclanthology.org；arxiv.org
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
| W01 | Exploring Human-Like Translation Strategy with Large Language Models | 2024 / TACL | 128 | 第 6 / 9 位；参与论文；通讯作者：未核实 | Semantic Scholar 被引 128 次；发表于 TACL 2024；提供 arXiv 全文，可核查引用语境 |
| W02 | NICT’s Unsupervised Neural and Statistical Machine Translation Systems for the WMT19 News Translation Task | 2019 / WMT | 22 | 第 3 / 7 位；参与论文；通讯作者：未核实 | Semantic Scholar 被引 22 次；发表于 WMT 2019 |
| W03 | Advances and Challenges in Unsupervised Neural Machine Translation | 2021 / EACL (Tutorial Abstracts) | 5 | 第 1 / 2 位；核心代表作（第一作者）；通讯作者：未核实 | Semantic Scholar 被引 5 次；发表于 EACL (Tutorial Abstracts) 2021；官方种子作者列表首位；保留一席第一作者代表作 |


代表作排序依据：种子预筛依据发表处、署名、年份；最终按被引数、发表处层级、年份降序，综述及基准各至多一篇；范围内有可核实的第一作者论文时保留一席，不改变入选论文的排序。

## 四、逐篇引用影响力分析


### W01 Exploring Human-Like Translation Strategy with Large Language Models

- 作者：Zhiwei He, Tian Liang, Wenxiang Jiao, Zhuosheng Zhang, Yujiu Yang, Rui Wang, Zhaopeng Tu, Shuming Shi, Xing Wang
- 发表：TACL 2024
- 被引：128
- 作者角色：第 6 / 9 位；参与论文；通讯作者：未核实；作者列表第 6 位，共 9 位；来源：https://aclanthology.org/2024.tacl-1.13/。未取得正式版本通讯作者标注，角色分档为参与论文，通讯作者未核实。
- 核查统计：候选 3 篇；取得全文 3 篇；正向证据 1 条；过滤 2 条；未确认 0 条。

**贡献、后续用途与适用条件**

本次归档摘要没有可直接摘录的贡献声明，不从标题推断。 [run_example_20261217_ruiwang_oa/representative_works.json#9702aa281204e7a692fb3ecc83981198426ff70d/abstract]

- 《Encouraging Divergent Thinking in Large Language Models through Multi-Agent Debate》中的方法采用依据：“MAPS (He et al., 2024): This method enables LLMs to mimic the human translation process: analyze before translate, which can be viewed as a chain-of-thought method applied to translation.”[run_example_20261217_ruiwang_oa/E01]

- 《The Prompt Report: A Systematic Survey of Prompt Engineering Techniques》中的背景提及依据：“Multi-Aspect Prompting and Selection (MAPS) (He et al., 2023b) mimics the human translation process, which involves multiple preparatory steps to ensure high-quality output.”[run_example_20261217_ruiwang_oa/E02]

- 《A survey of multilingual large language models》中的背景提及依据：“MAPS (He et al., 2023b)”[run_example_20261217_ruiwang_oa/E03]



上述结论仅限原句描述的任务与条件；未明示的适用范围、性能提升或推广效果不予推断。

**引用者头衔核验**
没有可验证的署名者头衔，不据此推定个人评价。

**GitHub 调查**

状态：matched · 调查时间：2026-12-17T11:01:50.969200+00:00 · 星数阈值：100 · 检查 README：2。bounded_search stars 仅表示仓库关注度，不是采用量；README 自述不等于独立验证，未命中不等于不存在。

检索式："2305.04118" in:readme stars:>=100 fork:true；"Exploring Human Like Translation Strategy with Large Language Models" in:readme stars:>=100 fork:true

- Timothyxxx/Chain-of-ThoughtsPapers · 2103 stars · fork：False · 关系：mention · 匹配：arxiv；仓库：https://github.com/Timothyxxx/Chain-of-ThoughtsPapers；README：https://github.com/Timothyxxx/Chain-of-ThoughtsPapers#readme；摘录：“*Zhiwei He, Tian Liang, Wenxiang Jiao, Zhuosheng Zhang, Yujiu Yang, Rui Wang, Zhaopeng Tu, Shuming Shi, Xing Wang* [[pdf](https://arxiv.org/abs/2305.04118)], [[code](https://github.com/zwhe99/MAPS-mt)] 2023.05”

- zwhe99/MAPS-mt · 148 stars · fork：False · 关系：mention · 匹配：arxiv；仓库：https://github.com/zwhe99/MAPS-mt；README：https://github.com/zwhe99/MAPS-mt#readme；摘录：“**Implementaion of our [paper](https://arxiv.org/abs/2305.04118):**”



**开源模型、技术社区与产业界引用线索**

- Hugging Face：状态 matched；端点 https://hf-mirror.com；匹配模型 0、数据集 8、演示空间 0；下载统计合计 319，点赞 0，派生资产 0。下载量与点赞数是平台 API 返回的平台内统计，不代表独立采用或部署；匹配依据为 arXiv 标签、base_model 标签或模型卡/README 中的标识与链接，标签不完整或未命中的资产不在本次核实范围内。
- datasets almanach/topxgen-llama-4-scout-CoT · 下载 69 · 点赞 0 · 关系 asset · 匹配 arxiv_tag；https://huggingface.co/datasets/almanach/topxgen-llama-4-scout-CoT；摘录：arxiv:2305.04118
- datasets almanach/topxgen-llama-4-scout-Decomp · 下载 62 · 点赞 0 · 关系 asset · 匹配 arxiv_tag；https://huggingface.co/datasets/almanach/topxgen-llama-4-scout-Decomp；摘录：arxiv:2305.04118
- datasets almanach/topxgen-llama-4-scout-MAPS · 下载 52 · 点赞 0 · 关系 asset · 匹配 arxiv_tag；https://huggingface.co/datasets/almanach/topxgen-llama-4-scout-MAPS；摘录：arxiv:2305.04118
- datasets almanach/topxgen-llama-4-scout-TEaR · 下载 39 · 点赞 0 · 关系 asset · 匹配 arxiv_tag；https://huggingface.co/datasets/almanach/topxgen-llama-4-scout-TEaR；摘录：arxiv:2305.04118
- datasets almanach/topxgen-llama-4-scout-BoA · 下载 29 · 点赞 0 · 关系 asset · 匹配 arxiv_tag；https://huggingface.co/datasets/almanach/topxgen-llama-4-scout-BoA；摘录：arxiv:2305.04118
- datasets almanach/topxgen-llama-4-scout-CompTra · 下载 27 · 点赞 0 · 关系 asset · 匹配 arxiv_tag；https://huggingface.co/datasets/almanach/topxgen-llama-4-scout-CompTra；摘录：arxiv:2305.04118
- datasets almanach/topxgen-llama-4-scout-SBYS · 下载 23 · 点赞 0 · 关系 asset · 匹配 arxiv_tag；https://huggingface.co/datasets/almanach/topxgen-llama-4-scout-SBYS；摘录：arxiv:2305.04118
- datasets almanach/topxgen-llama-4-scout-REFINE · 下载 18 · 点赞 0 · 关系 asset · 匹配 arxiv_tag；https://huggingface.co/datasets/almanach/topxgen-llama-4-scout-REFINE；摘录：arxiv:2305.04118

- 技术社区（Hacker News）：状态 no_match；匹配帖子 0 条、评论 0 条；帖子点数合计 0。社区帖子与评论只表示公开提及或讨论，不代表正面评价、方法采用或产业落地；本次仅保留每类检索结果前若干页中的匹配条目，未命中不代表不存在。


- 产业界机构署名引用线索：状态 matched；OpenAlex 报告被引 284 篇，本次检查 200 篇，其中含 company 机构署名的引用论文 38 篇（19.0%）。统计 OpenAlex 中引用该代表作的论文作者机构含 company 类型的比例，仅作产业界机构署名引用线索，不等同于产品采用、技术落地或商业收入；机构元数据缺失、未标注类型或仅取被引数靠前的有界样本都可能造成低估。
- 企业机构 Tencent (China)：13 篇
- 企业机构 Alibaba Group (China)：5 篇
- 企业机构 Huawei Technologies (China)：5 篇
- 企业机构 Amazon (United States)：3 篇
- 企业机构 Ant Group (China)：2 篇
- 企业机构 Baidu (China)：2 篇
- 企业机构 ByteDance (China)：2 篇
- 企业机构 Charles River Analytics (United States)：1 篇
- 企业机构 Cisco Systems (United States)：1 篇
- 企业机构 GE HealthCare (Japan)：1 篇
- 企业机构 Google DeepMind (United Kingdom)：1 篇
- 企业机构 Meituan (China)：1 篇

- 例：Encouraging Divergent Thinking in Large Language Models through Multi-Agent Debate（2024，Tencent (China)）
- 例：The Prompt Report: A Systematic Survey of Prompt Engineering Techniques（2024，Microsoft (United States)、OpenAI (United States)）
- 例：A survey of multilingual large language models（2025，ByteDance (China)）
- 例：Navigate through Enigmatic Labyrinth A Survey of Chain of Thought Reasoning: Advances, Frontiers and Future（2024，Huawei Technologies (China)）
- 例：Large Language Models as Analogical Reasoners（2024，Google DeepMind (United Kingdom)）




**正向实质引用证据**

| 证据 | 引用论文 | 性质 | 原文片段 | 位置 |
|---|---|---|---|---|
| E01 | Encouraging Divergent Thinking in Large Language Models through Multi-Agent Debate（2024） | 方法采用 | We also include other baseline methods individually, namely, Rerank and MAPS for Common MT, CoT and SelfConsistency for Counter-Intuitive AR. Below elaborates the details of... | p.4, §Experiment |



**经正文核查后过滤**

| 证据 | 引用论文 | 性质 | 判定说明 |
|---|---|---|---|
| E02 | The Prompt Report: A Systematic Survey of Prompt Engineering Techniques（2024） | 背景提及 | 上下文仅将MAPS作为机器翻译提示技术的相关工作示例进行客观介绍，未采用、扩展或给出明确正面评价。 |
| E03 | A survey of multilingual large language models（2025） | 背景提及 | 上下文仅将 MAPS 作为引用列表中的一项列出，未提供方法采用、扩展或评价等实质描述。 |





### W02 NICT’s Unsupervised Neural and Statistical Machine Translation Systems for the WMT19 News Translation Task

- 作者：Benjamin Marie, Haipeng Sun, Rui Wang, Kehai Chen, Atsushi Fujita, Masao Utiyama, Eiichiro Sumita
- 发表：WMT 2019
- 被引：22
- 作者角色：第 3 / 7 位；参与论文；通讯作者：未核实；作者列表第 3 位，共 7 位；来源：https://aclanthology.org/W19-5330/。未取得正式版本通讯作者标注，角色分档为参与论文，通讯作者未核实。
- 核查统计：候选 3 篇；取得全文 3 篇；正向证据 0 条；过滤 2 条；未确认 1 条。

**贡献、后续用途与适用条件**

代表作作者在摘要中声明的贡献：“This paper presents the NICT’s participation in the WMT19 unsupervised news translation task.” [run_example_20261217_ruiwang_oa/representative_works.json#d802623e75b44b227acf33aec26a1607da2898b6/abstract]

- 《Findings of the 2019 Conference on Machine Translation (WMT19)》中的背景提及依据：“NICT (Marie et al., 2019b) submitted also an unsupervised neural machine translation system developed for the news translation task for German→Czech translation direction”[run_example_20261217_ruiwang_oa/E04]

- 《Pivot-based Transfer Learning for Neural Machine Translation between Non-English Languages》中的负向/局限依据：“Ours yield 17.2% BLEU, which is much better than the best single unsupervised system of the winner of the task (15.5%) (Marie et al., 2019).”[run_example_20261217_ruiwang_oa/E06]

后续论文原文依据不足，不推断其采用、扩展或评价。[run_example_20261217_ruiwang_oa/E04, run_example_20261217_ruiwang_oa/E05, run_example_20261217_ruiwang_oa/E06]

上述结论仅限原句描述的任务与条件；未明示的适用范围、性能提升或推广效果不予推断。

**引用者头衔核验**
没有可验证的署名者头衔，不据此推定个人评价。

**GitHub 调查**

状态：no_match · 调查时间：2026-12-17T11:02:15.301291+00:00 · 星数阈值：100 · 检查 README：0。bounded_search stars 仅表示仓库关注度，不是采用量；README 自述不等于独立验证，未命中不等于不存在。

检索式："10.18653/v1/W19-5330" in:readme stars:>=100 fork:true；"NICT s Unsupervised Neural and Statistical Machine Translation Systems for the WMT19 News Translation Task" in:readme stars:>=100 fork:true



**开源模型、技术社区与产业界引用线索**

- Hugging Face：状态 no_match；端点 https://hf-mirror.com；匹配模型 0、数据集 0、演示空间 0；下载统计合计 0，点赞 0，派生资产 0。下载量与点赞数是平台 API 返回的平台内统计，不代表独立采用或部署；匹配依据为 arXiv 标签、base_model 标签或模型卡/README 中的标识与链接，标签不完整或未命中的资产不在本次核实范围内。

- 技术社区（Hacker News）：状态 no_match；匹配帖子 0 条、评论 0 条；帖子点数合计 0。社区帖子与评论只表示公开提及或讨论，不代表正面评价、方法采用或产业落地；本次仅保留每类检索结果前若干页中的匹配条目，未命中不代表不存在。


- 产业界机构署名引用线索：状态 matched；OpenAlex 报告被引 25 篇，本次检查 25 篇，其中含 company 机构署名的引用论文 4 篇（16.0%）。统计 OpenAlex 中引用该代表作的论文作者机构含 company 类型的比例，仅作产业界机构署名引用线索，不等同于产品采用、技术落地或商业收入；机构元数据缺失、未标注类型或仅取被引数靠前的有界样本都可能造成低估。
- 企业机构 Microsoft (United States)：2 篇
- 企业机构 Google (United States)：1 篇
- 企业机构 Google DeepMind (United Kingdom)：1 篇
- 企业机构 Microsoft Research Asia (China)：1 篇
- 企业机构 NTT (Japan)：1 篇

- 例：Findings of the 2019 Conference on Machine Translation (WMT19)（2019，Microsoft (United States)）
- 例：Findings of the 2020 Conference on Machine Translation (WMT20)（2020，Microsoft (United States)、NTT (Japan)）
- 例：A Call for More Rigor in Unsupervised Cross-lingual Learning（2020，Google (United States)、Google DeepMind (United Kingdom)）
- 例：A Survey on Low-Resource Neural Machine Translation（2021，Microsoft Research Asia (China)）




本次未在该代表作的可核查引用中识别出正向实质证据。



**经正文核查后过滤**

| 证据 | 引用论文 | 性质 | 判定说明 |
|---|---|---|---|
| E04 | Findings of the 2019 Conference on Machine Translation (WMT19)（2019） | 背景提及 | 该段仅概述NICT向WMT19提交的无监督NMT系统及其关注技术，属于对参赛系统的描述性提及，未见采用其方法或作出实质评价。 |
| E06 | Pivot-based Transfer Learning for Neural Machine Translation between Non-English Languages（2019） | 负向/局限 + 背景提及 | 引用目标论文作为WMT19无监督任务获胜者的最佳单系统基线，并指出其方法（无监督MT）计算成本高且不如pivot-based迁移学习。 |



**未能确认用途**

| 证据 | 引用论文 | 状态 | 原因 |
|---|---|---|---|
| E05 | Findings of the 2020 Conference on Machine Translation (WMT20)（2020） | VERIFIED_FULLTEXT | 模型判定为用途未知：上下文仅为 WMT20 参赛系统名单中的一条条目，且所引为 (Marie et al., 2020)，与目标论文年份（2019）不符，无法确定其是否指向该目标论文，更无任何使用或评价信息，故判为 UNKNOWN。 |




### W03 Advances and Challenges in Unsupervised Neural Machine Translation

- 作者：Rui Wang, Hai Zhao
- 发表：EACL (Tutorial Abstracts) 2021
- 被引：5
- 作者角色：第 1 / 2 位；核心代表作（第一作者）；通讯作者：未核实；作者列表第 1 位，共 2 位；来源：https://aclanthology.org/2021.eacl-tutorials.5/。第一作者，角色分档为核心代表作（第一作者）。
- 核查统计：候选 3 篇；取得全文 2 篇；正向证据 0 条；过滤 2 条；未确认 1 条。

**贡献、后续用途与适用条件**

本次归档摘要没有可直接摘录的贡献声明，不从标题推断。 [run_example_20261217_ruiwang_oa/representative_works.json#a42381c915aa4230b727d2402907ad922ea4dd37/abstract]

- 《Relevance-guided Neural Machine Translation》中的背景提及依据：“Unsupervised Neural Machine Translation (UNMT) has seen remarkable progress in recent years, with a very large number of methods proposed aiming to NMT when parallel data are few or non-existent for certain language pairs (Artetxe et al., 2017; Lample et al., 2018; Conneau et al., 2017; Wang and Zhao, 2021”[run_example_20261217_ruiwang_oa/E08]

- 《Limitations and Challenges of Unsupervised Cross-lingual Pre-training》中的背景提及依据：“This effect is in line with prior work (Sun et al., 2019; Wang and Zhao, 2021), which shows that the integrated model needs to modify the pre-trained components during fine tuning to maximize its performance”[run_example_20261217_ruiwang_oa/E09]

后续论文原文依据不足，不推断其采用、扩展或评价。[run_example_20261217_ruiwang_oa/E07, run_example_20261217_ruiwang_oa/E08, run_example_20261217_ruiwang_oa/E09]

上述结论仅限原句描述的任务与条件；未明示的适用范围、性能提升或推广效果不予推断。

**引用者头衔核验**
没有可验证的署名者头衔，不据此推定个人评价。

**GitHub 调查**

状态：no_match · 调查时间：2026-12-17T11:02:35.680967+00:00 · 星数阈值：100 · 检查 README：0。bounded_search stars 仅表示仓库关注度，不是采用量；README 自述不等于独立验证，未命中不等于不存在。

检索式："10.18653/v1/2021.eacl-tutorials.5" in:readme stars:>=100 fork:true；"Advances and Challenges in Unsupervised Neural Machine Translation" in:readme stars:>=100 fork:true



**开源模型、技术社区与产业界引用线索**

- Hugging Face：状态 no_match；端点 https://hf-mirror.com；匹配模型 0、数据集 0、演示空间 0；下载统计合计 0，点赞 0，派生资产 0。下载量与点赞数是平台 API 返回的平台内统计，不代表独立采用或部署；匹配依据为 arXiv 标签、base_model 标签或模型卡/README 中的标识与链接，标签不完整或未命中的资产不在本次核实范围内。

- 技术社区（Hacker News）：状态 no_match；匹配帖子 0 条、评论 0 条；帖子点数合计 0。社区帖子与评论只表示公开提及或讨论，不代表正面评价、方法采用或产业落地；本次仅保留每类检索结果前若干页中的匹配条目，未命中不代表不存在。


- 产业界机构署名引用线索：状态 no_match；OpenAlex 报告被引 4 篇，本次检查 4 篇，其中含 company 机构署名的引用论文 0 篇（0.0%）。统计 OpenAlex 中引用该代表作的论文作者机构含 company 类型的比例，仅作产业界机构署名引用线索，不等同于产品采用、技术落地或商业收入；机构元数据缺失、未标注类型或仅取被引数靠前的有界样本都可能造成低估。





本次未在该代表作的可核查引用中识别出正向实质证据。



**经正文核查后过滤**

| 证据 | 引用论文 | 性质 | 判定说明 |
|---|---|---|---|
| E08 | Relevance-guided Neural Machine Translation（2023） | 背景提及 | 目标论文仅作为 UNMT 进展综述性陈述的并列引用之一出现在引言括号列表中，未被单独描述、采用或评价，属于背景性提及。 |
| E09 | Limitations and Challenges of Unsupervised Cross-lingual Pre-training（2022） | 背景提及 | 上下文仅将目标论文与Sun et al.并列为支持该观察的先前工作，未描述采用其方法、扩展或其具体评价，属背景性引用。 |



**未能确认用途**

| 证据 | 引用论文 | 状态 | 原因 |
|---|---|---|---|
| E07 | Exploring the frontiers of deep learning and natural language processing: A comprehensive overview of key challenges and emerging trends（2023） | FULLTEXT_UNAVAILABLE | 未取得可解析全文，引用用途未知，不计入正向证据。 |





## 五、覆盖统计

| 指标 | 数值 |
|---|---|
| 代表作数 | 3 |
| 有引用记录的代表作 | 3 |
| 检索到的候选引用（原始 / 去重后 / 最终核查） | 136 / 101 / 9 |
| 尝试获取全文 | 9 |
| 成功获取全文 | 8 |
| 成功解析全文 | 8 |
| 定位到引用语境 | 8 |
| 完成分类 | 8 |
| 正向证据 | 1 |
| 过滤（数据复用/背景/负向） | 6 |
| 全文缺失导致未知 | 1 |
| 超出全文预算未核查 | 0 |
| 引文回查失败 | 0 |

失败来源统计：{"open_access": 1}

## 六、Agent 自主决策记录

| 时间 | 步骤 | 动作 | 触发 | 结果 |
|---|---|---|---|---|
| 2026-12-17T19:01:50+08:00 | RESOLVE_SCHOLAR | USE_REGISTRY | 输入学者：王瑞；机构：上海交通大学 | resolved；机构归一化为 Shanghai Jiao Tong University（alias，1.0） |
| 2026-12-17T19:01:50+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:01:50+08:00 | SELECT_WORKS | SELECT_TOP_N | 时间范围 2015-2026 | 选中 3 篇代表作 |
| 2026-12-17T19:01:51+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:01:52+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:01:52+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:01:52+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:01:52+08:00 | EXTERNAL_IMPACT | CHECK_GITHUB |  | matched |
| 2026-12-17T19:01:52+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | request_error |
| 2026-12-17T19:01:53+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:01:54+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:01:55+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:01:55+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:01:56+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:01+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:01+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:01+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:02:05+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:05+08:00 | EXTERNAL_IMPACT | CHECK_HF |  | matched |
| 2026-12-17T19:02:05+08:00 | EXTERNAL_IMPACT | CHECK_COMMUNITY |  | no_match |
| 2026-12-17T19:02:05+08:00 | EXTERNAL_IMPACT | CHECK_INDUSTRY |  | matched |
| 2026-12-17T19:02:05+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:02:05+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:02:05+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:02:05+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:02:05+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:02:05+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：Exploring Human-Like Translation Strategy with Large Language Models | 来源 {'semanticscholar': 40, 'openalex': 40}；原始 80 条，去重后 71 条，选中 3 条 |
| 2026-12-17T19:02:05+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 7 |
| 2026-12-17T19:02:05+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:02:05+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:02:06+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（167 字符） | 扩展至 823 字符 |
| 2026-12-17T19:02:08+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:08+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 31 |
| 2026-12-17T19:02:09+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:09+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:02:10+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（173 字符） | 扩展至 688 字符 |
| 2026-12-17T19:02:13+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:13+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 9 |
| 2026-12-17T19:02:13+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:02:13+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:02:13+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（72 字符） | 扩展至 283 字符 |
| 2026-12-17T19:02:15+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:15+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:16+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:16+08:00 | EXTERNAL_IMPACT | CHECK_GITHUB |  | no_match |
| 2026-12-17T19:02:16+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | request_error |
| 2026-12-17T19:02:17+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:18+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:19+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:20+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:23+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:23+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:02:24+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:24+08:00 | EXTERNAL_IMPACT | CHECK_HF |  | no_match |
| 2026-12-17T19:02:24+08:00 | EXTERNAL_IMPACT | CHECK_COMMUNITY |  | no_match |
| 2026-12-17T19:02:24+08:00 | EXTERNAL_IMPACT | CHECK_INDUSTRY |  | matched |
| 2026-12-17T19:02:24+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:02:24+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:02:24+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:02:24+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：NICT’s Unsupervised Neural and Statistical Machine Translation Systems for the WMT19 News Translation Task | 来源 {'semanticscholar': 22, 'openalex': 25}；原始 47 条，去重后 25 条，选中 3 条 |
| 2026-12-17T19:02:24+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 15 |
| 2026-12-17T19:02:24+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:02:24+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:02:28+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:28+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 21 |
| 2026-12-17T19:02:28+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:02:28+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:02:31+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:31+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 5 |
| 2026-12-17T19:02:31+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:02:31+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:02:31+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（140 字符） | 扩展至 942 字符 |
| 2026-12-17T19:02:35+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:36+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:36+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:36+08:00 | EXTERNAL_IMPACT | CHECK_GITHUB |  | no_match |
| 2026-12-17T19:02:36+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | request_error |
| 2026-12-17T19:02:37+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:38+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:38+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:39+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:40+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:40+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:02:40+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:40+08:00 | EXTERNAL_IMPACT | CHECK_HF |  | no_match |
| 2026-12-17T19:02:40+08:00 | EXTERNAL_IMPACT | CHECK_COMMUNITY |  | no_match |
| 2026-12-17T19:02:40+08:00 | EXTERNAL_IMPACT | CHECK_INDUSTRY |  | no_match |
| 2026-12-17T19:02:40+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:02:40+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:02:40+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:02:40+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：Advances and Challenges in Unsupervised Neural Machine Translation | 来源 {'semanticscholar': 5, 'openalex': 4}；原始 9 条，去重后 5 条，选中 3 条 |
| 2026-12-17T19:02:40+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 5 |
| 2026-12-17T19:02:40+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:02:41+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:41+08:00 | ACQUIRE_FULLTEXT | SEARCH_ALTERNATIVE_VERSION | 全文获取失败：Exploring the frontiers of deep learning and natural language processing: A comprehensive overview of key challenges and emerging trends | FAILED |
| 2026-12-17T19:02:41+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 2 |
| 2026-12-17T19:02:41+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:41+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:02:43+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:43+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 2 |
| 2026-12-17T19:02:43+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T19:02:45+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T19:02:45+08:00 | STOP | STOP | 预算内的代表作与候选引用已处理完毕 | 共生成 9 条证据 |


## 七、局限与未知

- 时间范围内署名论文 8 篇；其中 1 篇有 arXiv 版本，全部纳入被引补全；另取 7 篇非 arXiv 论文按预筛分补全。
- 类型平衡规则：综述与基准/数据集类论文各最多保留 1 篇，其余名额优先给方法类论文，避免代表作全部由综述或榜单占据。
- 代表作排序规则：被引次数优先，其次会议/期刊层级与年份。
- 本次共有 1 篇候选引用因全文不可得标记为未知，未计入正向证据。
- 正向证据 1 条，按主分类统计，且限定在已核查全文、定位到语境并引文回查通过的材料内。
- Semantic Scholar 的引用列表与开放获取链接存在覆盖偏差，可能遗漏部分引用。

- 未被本次实际取得并解析的材料，不纳入结论范围。
- 全文缺失与“读过正文确认无正向引用”严格区分；前者标记为未知。
- 引用者名单中的知名学者只作为候选提示，未取得个人显性评价证据时不表述为“该学者评价了目标论文”。
- 预印本与正式版按 DOI / arXiv ID / 标题去重，同一论文的多处引用不重复计为多份独立支持。

## 附录：证据表

完整字段见同目录 `evidence.csv` 与 `evidence.json`。每条证据均可通过 `source_url` 与 `citation_context` 回查原文。