# 俞凯 学术影响力调研报告（系统原始输出）

> run_id：run_example_20261217_yukai_oa  
> 生成时间：2026-12-17T18:59:58+08:00  
> 说明：本报告由 Scholar Citation Audit 系统自动生成，未经人工润色；人工修正须在附录中单独标明。

## 摘要

本次调研以 俞凯（Kai Yu，Shanghai Jiao Tong University）为对象，时间范围 2015–2026 年，共筛选 3 篇代表作，追踪后续引用文献 9 篇，取得并解析全文 8 篇。

在可回查原文的材料中，识别出 0 条正向实质引用证据（方法采用、方法扩展或明确正面评价），7 条经正文核查后按规则过滤（仅数据复用、背景提及或负向讨论），2 条因全文缺失或引文无法回查而未能确认用途。

上述结论严格限定于本次实际核查的材料；未取得全文的文献不纳入正向统计，也不据此推断其不存在正向引用。

### 本次关注重点

优先展示：方法采用、方法扩展、正面评价、署名身份。匹配关注项的结论排在前面，同组保留代表作与证据顺序；摘要最多五条，完整条目与总计不删减。


- **SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research**：《ReST-MCTS*: LLM Self-Training via Process Reward Guided Tree Search》署名作者中有 Jie Tang（AAAI Fellow（2023））；署名不等于个人表态。[run_example_20261217_yukai_oa/E04]

- **SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research**：《A Multimodal Foundation Agent for Financial Trading: Tool-Augmented, Diversified, and Generalist》署名作者中有 Bo An（AAAI Fellow（2026））；署名不等于个人表态。[run_example_20261217_yukai_oa/E05]

- **SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research**：《SciInstruct: a Self-Reflective Instruction Annotated Dataset for Training Scientific Language Models》署名作者中有 Jie Tang（AAAI Fellow（2023））；署名不等于个人表态。[run_example_20261217_yukai_oa/E06]

- **F5-TTS: A Fairytaler that Fakes Fluent and Faithful Speech with Flow Matching**：《Qwen2.5-Omni Technical Report》中的背景提及依据：“F5-TTS (Chen et al., 2024c) 1.56 | 1.83 | 8.67”[run_example_20261217_yukai_oa/E01]

- **F5-TTS: A Fairytaler that Fakes Fluent and Faithful Speech with Flow Matching**：《Qwen3-Omni Technical Report》中的背景提及依据：“E2 TTS (Eskimez et al., 2024) 1.97 | 2.19 F5-TTS (Chen et al., 2024c) 1.56 | 1.83 Spark TTS (Wang et al., 2025b) 1.20 | 1.98”[run_example_20261217_yukai_oa/E02]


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

代表作作者在摘要中声明的贡献：“This paper introduces F5-TTS, a fully non-autoregressive text-to-speech system based on flow matching with Diffusion Transformer (DiT).” [run_example_20261217_yukai_oa/representative_works.json#1434e344cb826e53a45bfed96a9d62f80fb4fcb2/abstract]

- 《Qwen2.5-Omni Technical Report》中的背景提及依据：“F5-TTS (Chen et al., 2024c) 1.56 | 1.83 | 8.67”[run_example_20261217_yukai_oa/E01]

- 《Qwen3-Omni Technical Report》中的背景提及依据：“E2 TTS (Eskimez et al., 2024) 1.97 | 2.19 F5-TTS (Chen et al., 2024c) 1.56 | 1.83 Spark TTS (Wang et al., 2025b) 1.20 | 1.98”[run_example_20261217_yukai_oa/E02]

- 《Qwen3.5-Omni Technical Report》中的负向/局限依据：“E2 TTS (Eskimez et al., 2024) 1.97 | 2.19 F5-TTS (Chen et al., 2024c) 1.56 | 1.83 Spark TTS (Wang et al., 2025b) 1.20 | 1.98”[run_example_20261217_yukai_oa/E03]

后续论文原文依据不足，不推断其采用、扩展或评价。[run_example_20261217_yukai_oa/E01, run_example_20261217_yukai_oa/E02, run_example_20261217_yukai_oa/E03]

上述结论仅限原句描述的任务与条件；未明示的适用范围、性能提升或推广效果不予推断。

**引用者头衔核验**
没有可验证的署名者头衔，不据此推定个人评价。

**GitHub 调查**

状态：matched · 调查时间：2026-12-17T10:59:09.144061+00:00 · 星数阈值：100 · 检查 README：3。bounded_search stars 仅表示仓库关注度，不是采用量；README 自述不等于独立验证，未命中不等于不存在。

检索式："2410.06885" in:readme stars:>=100 fork:true；"F5 TTS A Fairytaler that Fakes Fluent and Faithful Speech with Flow Matching" in:readme stars:>=100 fork:true

- SWivid/F5-TTS · 15771 stars · fork：False · 关系：mention · 匹配：arxiv；仓库：https://github.com/SWivid/F5-TTS；README：https://github.com/SWivid/F5-TTS#readme；摘录：“[![arXiv](https://img.shields.io/badge/arXiv-2410.06885-b31b1b.svg?logo=arXiv)](https://arxiv.org/abs/2410.06885)”

- lucasnewman/f5-tts-mlx · 649 stars · fork：False · 关系：mention · 匹配：arxiv；仓库：https://github.com/lucasnewman/f5-tts-mlx；README：https://github.com/lucasnewman/f5-tts-mlx#readme；摘录：“Implementation of [F5-TTS](https://arxiv.org/abs/2410.06885), with the [MLX](https://github.com/ml-explore/mlx) framework.”

- VYNCX/F5-TTS-THAI · 169 stars · fork：False · 关系：mention · 匹配：arxiv；仓库：https://github.com/VYNCX/F5-TTS-THAI；README：https://github.com/VYNCX/F5-TTS-THAI#readme；摘录：“[![arXiv](https://img.shields.io/badge/arXiv-2410.06885-b31b1b.svg?logo=arXiv)](https://arxiv.org/abs/2410.06885)”



**开源模型、技术社区与产业界引用线索**

- Hugging Face：状态 matched；端点 https://hf-mirror.com；匹配模型 36、数据集 8、演示空间 1；下载统计合计 1404077，点赞 5100，派生资产 23。下载量与点赞数是平台 API 返回的平台内统计，不代表独立采用或部署；匹配依据为 arXiv 标签、base_model 标签或模型卡/README 中的标识与链接，标签不完整或未命中的资产不在本次核实范围内。
- models SWivid/F5-TTS · 下载 1037348 · 点赞 1232 · 关系 asset · 匹配 arxiv_tag；https://huggingface.co/SWivid/F5-TTS；摘录：arxiv:2410.06885
- models Misha24-10/F5-TTS_RUSSIAN · 下载 124018 · 点赞 284 · 关系 derivative · 匹配 base_model；https://huggingface.co/Misha24-10/F5-TTS_RUSSIAN；摘录：base_model:SWivid/F5-TTS
- models SWivid/Habibi-TTS · 下载 98976 · 点赞 44 · 关系 derivative · 匹配 base_model；https://huggingface.co/SWivid/Habibi-TTS；摘录：base_model:SWivid/F5-TTS
- models jpgallegoar/F5-Spanish · 下载 70929 · 点赞 258 · 关系 derivative · 匹配 base_model；https://huggingface.co/jpgallegoar/F5-Spanish；摘录：base_model:SWivid/F5-TTS
- models firstpixel/F5-TTS-pt-br · 下载 11671 · 点赞 78 · 关系 derivative · 匹配 base_model；https://huggingface.co/firstpixel/F5-TTS-pt-br；摘录：base_model:SWivid/F5-TTS
- models biodatlab/ThonburianTTS · 下载 9930 · 点赞 12 · 关系 derivative · 匹配 base_model；https://huggingface.co/biodatlab/ThonburianTTS；摘录：base_model:SWivid/F5-TTS
- models SPRINGLab/F5-Hindi-24KHz · 下载 5275 · 点赞 38 · 关系 asset · 匹配 arxiv_tag；https://huggingface.co/SPRINGLab/F5-Hindi-24KHz；摘录：arxiv:2410.06885
- models multilingual-tts/F5-TTS-OpenBible-Vietnamese · 下载 4503 · 点赞 0 · 关系 derivative · 匹配 base_model；https://huggingface.co/multilingual-tts/F5-TTS-OpenBible-Vietnamese；摘录：base_model:SWivid/F5-TTS
- models alien79/f5-ita-test · 下载 3833 · 点赞 3 · 关系 derivative · 匹配 base_model；https://huggingface.co/alien79/f5-ita-test；摘录：base_model:SWivid/F5-TTS
- models alien79/F5-TTS-italian · 下载 3795 · 点赞 17 · 关系 derivative · 匹配 base_model；https://huggingface.co/alien79/F5-TTS-italian；摘录：base_model:SWivid/F5-TTS
- models KiaBush/Persian-IPA-to-Speech-F5 · 下载 3424 · 点赞 5 · 关系 derivative · 匹配 base_model；https://huggingface.co/KiaBush/Persian-IPA-to-Speech-F5；摘录：base_model:SWivid/F5-TTS
- models btsee/oron-tts · 下载 3420 · 点赞 2 · 关系 derivative · 匹配 base_model；https://huggingface.co/btsee/oron-tts；摘录：base_model:SWivid/F5-TTS
- models NAMAA-Space/NAMAA-Saudi-TTS-V2 · 下载 3197 · 点赞 14 · 关系 derivative · 匹配 arxiv_tag；https://huggingface.co/NAMAA-Space/NAMAA-Saudi-TTS-V2；摘录：arxiv:2410.06885
- models travis-moore/sema-tts-afro · 下载 3005 · 点赞 2 · 关系 derivative · 匹配 arxiv_tag；https://huggingface.co/travis-moore/sema-tts-afro；摘录：arxiv:2410.06885
- models IbrahimSalah/Arabic-F5-TTS-v2 · 下载 2932 · 点赞 41 · 关系 derivative · 匹配 base_model；https://huggingface.co/IbrahimSalah/Arabic-F5-TTS-v2；摘录：base_model:SWivid/F5-TTS
- models Maks32rus/F5-TTS_RUSSIAN · 下载 2766 · 点赞 0 · 关系 derivative · 匹配 base_model；https://huggingface.co/Maks32rus/F5-TTS_RUSSIAN；摘录：base_model:SWivid/F5-TTS
- models benjamin-paine/taproot-common · 下载 1768 · 点赞 5 · 关系 asset · 匹配 arxiv_tag；https://huggingface.co/benjamin-paine/taproot-common；摘录：arxiv:2410.06885
- models Turtlemint-India/Hindi_Text_To_Speech · 下载 903 · 点赞 1 · 关系 derivative · 匹配 base_model；https://huggingface.co/Turtlemint-India/Hindi_Text_To_Speech；摘录：base_model:SPRINGLab/F5-Hindi-24KHz
- models marduk-ra/F5-TTS-German · 下载 646 · 点赞 28 · 关系 asset · 匹配 arxiv_tag；https://huggingface.co/marduk-ra/F5-TTS-German；摘录：arxiv:2410.06885
- models SPRINGLab/EZ-VC · 下载 394 · 点赞 12 · 关系 asset · 匹配 arxiv_tag；https://huggingface.co/SPRINGLab/EZ-VC；摘录：arxiv:2410.06885
- models Veeru74/F5-TTS · 下载 281 · 点赞 0 · 关系 asset · 匹配 arxiv_tag；https://huggingface.co/Veeru74/F5-TTS；摘录：arxiv:2410.06885
- models iSolver-AI/FEnet · 下载 223 · 点赞 0 · 关系 asset · 匹配 arxiv_tag；https://huggingface.co/iSolver-AI/FEnet；摘录：arxiv:2410.06885
- models travis-moore/sema-tts-boost · 下载 189 · 点赞 0 · 关系 derivative · 匹配 arxiv_tag；https://huggingface.co/travis-moore/sema-tts-boost；摘录：arxiv:2410.06885
- models sajilck/f5-tts-malayalam-v2 · 下载 187 · 点赞 1 · 关系 derivative · 匹配 arxiv_tag；https://huggingface.co/sajilck/f5-tts-malayalam-v2；摘录：arxiv:2410.06885
- models aufklarer/F5TTS-v1-Base-MLX-fp16 · 下载 164 · 点赞 0 · 关系 derivative · 匹配 arxiv_tag；https://huggingface.co/aufklarer/F5TTS-v1-Base-MLX-fp16；摘录：arxiv:2410.06885
- models ersanbil/Breeze-TTS-2-Turkish-Base · 下载 155 · 点赞 3 · 关系 asset · 匹配 arxiv_tag；https://huggingface.co/ersanbil/Breeze-TTS-2-Turkish-Base；摘录：arxiv:2410.06885
- models eamag/f5-tts-mlx-german · 下载 128 · 点赞 0 · 关系 asset · 匹配 arxiv_tag；https://huggingface.co/eamag/f5-tts-mlx-german；摘录：arxiv:2410.06885
- models SwarajSolanke-turtle/f5-tts-hindhi · 下载 79 · 点赞 0 · 关系 derivative · 匹配 base_model；https://huggingface.co/SwarajSolanke-turtle/f5-tts-hindhi；摘录：base_model:SPRINGLab/F5-Hindi-24KHz
- models VIZINTZOR/F5-TH-ONNX · 下载 77 · 点赞 3 · 关系 derivative · 匹配 arxiv_tag；https://huggingface.co/VIZINTZOR/F5-TH-ONNX；摘录：arxiv:2410.06885
- models ghostdark12/F5-TTS · 下载 74 · 点赞 0 · 关系 asset · 匹配 arxiv_tag；https://huggingface.co/ghostdark12/F5-TTS；摘录：arxiv:2410.06885
- models SwarajSolanke-turtle/Marathi_Text_To_Speech · 下载 62 · 点赞 0 · 关系 derivative · 匹配 arxiv_tag；https://huggingface.co/SwarajSolanke-turtle/Marathi_Text_To_Speech；摘录：arxiv:2410.06885
- models SwarajSolanke-turtle/F5-TTS-Hinglish · 下载 61 · 点赞 0 · 关系 derivative · 匹配 base_model；https://huggingface.co/SwarajSolanke-turtle/F5-TTS-Hinglish；摘录：base_model:SPRINGLab/F5-Hindi-24KHz
- models KavirAI/kavirtts · 下载 39 · 点赞 0 · 关系 asset · 匹配 arxiv_tag；https://huggingface.co/KavirAI/kavirtts；摘录：arxiv:2410.06885
- models vdaular/f5-tts-en · 下载 28 · 点赞 0 · 关系 asset · 匹配 arxiv_tag；https://huggingface.co/vdaular/f5-tts-en；摘录：arxiv:2410.06885
- models xparmer/F5-TTS · 下载 26 · 点赞 0 · 关系 asset · 匹配 arxiv_tag；https://huggingface.co/xparmer/F5-TTS；摘录：arxiv:2410.06885
- models SwarajSolanke-turtle/F5TTS_female_trained · 下载 11 · 点赞 0 · 关系 derivative · 匹配 base_model；https://huggingface.co/SwarajSolanke-turtle/F5TTS_female_trained；摘录：base_model:SPRINGLab/F5-Hindi-24KHz
- datasets SpeechAntiSpoofingBenchmarks/EmoSpoofTTS · 下载 5600 · 点赞 0 · 关系 asset · 匹配 arxiv_tag；https://huggingface.co/datasets/SpeechAntiSpoofingBenchmarks/EmoSpoofTTS；摘录：arxiv:2410.06885
- datasets Amphion/INTP · 下载 1291 · 点赞 12 · 关系 asset · 匹配 arxiv_tag；https://huggingface.co/datasets/Amphion/INTP；摘录：arxiv:2410.06885
- datasets tsinghua-ee/QualiSpeech · 下载 1029 · 点赞 25 · 关系 asset · 匹配 arxiv_tag；https://huggingface.co/datasets/tsinghua-ee/QualiSpeech；摘录：arxiv:2410.06885
- datasets sulabhkatiyar/ne-tts-f5-grt · 下载 526 · 点赞 0 · 关系 mention · 匹配 linked_asset；https://huggingface.co/datasets/sulabhkatiyar/ne-tts-f5-grt；摘录：--- language: - grt license: cc-by-4.0 task_categories: - text-to-speech tags: - tts - f5-tts - north-east-india size_categories: - 10K = 20dB) from the cleaned NE-TTS dataset, formatted for [F5-TTS](https://github.com/SWivid/F5-TTS) training. ## Stats | Metric | Value | |--------|-------| | Clips | 24,772…
- datasets k2-fsa/TTS_eval_datasets · 下载 505 · 点赞 5 · 关系 asset · 匹配 arxiv_tag；https://huggingface.co/datasets/k2-fsa/TTS_eval_datasets；摘录：arxiv:2410.06885
- datasets Pendrokar/open_tts_tracker · 下载 322 · 点赞 30 · 关系 asset · 匹配 arxiv_tag；https://huggingface.co/datasets/Pendrokar/open_tts_tracker；摘录：arxiv:2410.06885
- datasets taqbaylit/f5tts-kabyle-dataset · 下载 221 · 点赞 0 · 关系 mention · 匹配 linked_asset；https://huggingface.co/datasets/taqbaylit/f5tts-kabyle-dataset；摘录：--- language: - kab tags: - text-to-speech - tts - kabyle - taqbaylit - f5-tts - berber - amazigh license: - cc-by-4.0 - other size_categories: - 10K<n<100K pretty_name: F5-TTS Kabyle Dataset dataset_info: features: - name: audio_file dtype: string - name: text dtype: string splits: train: n…
- datasets Muglec/QualiSpeech · 下载 66 · 点赞 0 · 关系 asset · 匹配 arxiv_tag；https://huggingface.co/datasets/Muglec/QualiSpeech；摘录：arxiv:2410.06885
- spaces mrfakename/E2-F5-TTS · 下载 未提供 · 点赞 2945 · 关系 demo · 匹配 linked_asset；https://huggingface.co/spaces/mrfakename/E2-F5-TTS；摘录：--- title: F5-TTS emoji: 🗣️ colorFrom: green colorTo: green sdk: gradio app_file: app.py pinned: true short_description: 'F5-TTS & E2-TTS: Zero-Shot Voice Cloning (Unofficial Demo)' sdk_version: 6.29.1 preload_from_hub: - SWivid/F5…

- 技术社区（Hacker News）：状态 matched；匹配帖子 5 条、评论 9 条；帖子点数合计 279。社区帖子与评论只表示公开提及或讨论，不代表正面评价、方法采用或产业落地；本次仅保留每类检索结果前若干页中的匹配条目，未命中不代表不存在。
- 帖子《Show HN: Voice-Pro – AI Voice Cloning》· 271 points · 189 comments · 2024-11-28T02:37:01Z · https://news.ycombinator.com/item?id=42261909；摘录：…50+ Celebrity Voices - YouTube Audio Downloading - Vocal Isolation - Multi-Language Text-to-Speech (Edge-TTS, F5-TTS) - Multi-Language Translation - Powered by Whisper Engines (Whisper, Faster-Whisper, Whisper-Timestamped) Video Demos: 1. Voice-Pro Usage Tutorial: https://youtu.be/z8g8LMhoh_o 2. Voice Cloning Celebrity Podcast D…
- 帖子《Show HN: Voice-Pro – Now More Powerful and Easier to Use》· 3 points · 1 comments · 2025-01-24T04:44:43Z · https://news.ycombinator.com/item?id=42810611；摘录：…(TTS) via Google Translator and Edge-TTS. 2. Zero-Shot Voice Cloning: - Generate realistic voices using E2 & F5-TTS engines. - With just 15 seconds of sample audio, you can unlock incredible voice replication capabilities. - Includes 50+ celebrity voice models for rapid cloning. 3. Hassle-Free Installation: - One-click setup vi…
- 帖子《TTS: Comparison Between XTTS-v2, F5-TTS and GPT-SoVITS-v2》· 2 points · 0 comments · 2025-01-02T23:52:05Z · https://news.ycombinator.com/item?id=42580408；摘录：TTS: Comparison Between XTTS-v2, F5-TTS and GPT-SoVITS-v2 https://tts.x86.st/
- 帖子《PSA: You can clone any HuggingFace "Spaces" setup locally easily》· 2 points · 0 comments · 2024-10-16T15:18:18Z · https://news.ycombinator.com/item?id=41860107；摘录：…e git to clone the Space and then install it like this: git clone https://huggingface.co/spaces/mrfakename/E2-F5-TTS cd E2-F5-TTS python3 -m venv env source env/bin/activate pip install -r requirements.txt python app.py
- 帖子《Generate Speech of Your Favourite Narrator Locally with F5-TTS-MLX》· 1 points · 0 comments · 2025-01-16T19:21:20Z · https://news.ycombinator.com/item?id=42729665；摘录：Generate Speech of Your Favourite Narrator Locally with F5-TTS-MLX https://eamag.me/2025/Voice-Cloning

- 评论（Show HN: Use your OpenAI subscription to create audiobooks）· 2026-10-13T11:52:30Z · https://news.ycombinator.com/item?id=50070205；摘录：> Currently using F5-TTS Thanks for listing the model you're using, I've not really done any TTS stuff and this sounds like a fun thing to spin up.
- 评论（Show HN: Use your OpenAI subscription to create audiobooks）· 2026-10-13T11:15:19Z · https://news.ycombinator.com/item?id=50069868；摘录：…scan my FreshRSS sources, compile my news and generate a 'podcast' that's about 10 minutes for a morning listen. Currently using F5-TTS, but there are lot's of other models out there as well.
- 评论（My local model setup on an M4 Pro Mac Mini）· 2026-09-02T08:10:47Z · https://news.ycombinator.com/item?id=49533300；摘录：…se the IP owners would rather shoot each other in the face. All of this doesn't even max the available resources, so I can shovel F5-TTS into the VRAM as well and have all my DJs have good, locally created voices (or voice clones of Captain Picard and Han Solo, if I wanted to) based on zero-shot voice cloning. --> Far from "unusable". It just depends on the task. And I neither have to ha…
- 评论（Local, CPU-Friendly, High-Quality TTS (Text-to-Speech) with Kokoro）· 2026-07-07T21:28:36Z · https://news.ycombinator.com/item?id=48824096；摘录：F5-TTS
- 评论（Show HN: eBook to audiobook narration with realistic AI voices）· 2026-06-24T18:06:04Z · https://news.ycombinator.com/item?id=48663553；摘录：There are other open source models that produce very good quality: F5-TTS FishTTS (they changed their license to make money) I also did some experiments with CoquiTTS, but FishTTS was the most promising in german language samples. Along with X-Whisper it is possible to use epubs along with narrated audio files to train your f…
- 评论（Ask HN: Who wants to be hired? (April 2026)）· 2026-04-02T11:53:34Z · https://news.ycombinator.com/item?id=47613187；摘录：…ComfyUI/A1111 work (LoRA and checkpoint training, custom nodes, production workflows); building German TTS pipelines (Chatterbox, F5-TTS, Qwen3-TTS); WebGL with Three.js (animated 3D face mesh, 468 MediaPipe vertices). I’m most useful when there’s a real system to build - not slides, not specs, but working software that touches hardware, APIs, and AI models. I work fast, async, and I own…
- 评论（VibeVoice: A Frontier Open-Source Text-to-Speech Model）· 2025-09-03T16:48:45Z · https://news.ycombinator.com/item?id=45117949；摘录：What is your opinion about F5-TTS or Fish-TTS?
- 评论（FFmpeg 8.0 adds Whisper support）· 2025-08-13T14:39:49Z · https://news.ycombinator.com/item?id=44889068；摘录：…scripts which just wait for voice commands and do things. I can pipe the results to an LLM, run commands, synthesize a voice with F5-TTS back and it's like having a local Jarvis. The main limitation is being english only.

- 产业界机构署名引用线索：状态 matched；OpenAlex 报告被引 729 篇，本次检查 200 篇，其中含 company 机构署名的引用论文 76 篇（38.0%）。统计 OpenAlex 中引用该代表作的论文作者机构含 company 类型的比例，仅作产业界机构署名引用线索，不等同于产品采用、技术落地或商业收入；机构元数据缺失、未标注类型或仅取被引数靠前的有界样本都可能造成低估。
- 企业机构 Tencent (China)：16 篇
- 企业机构 Alibaba Group (China)：10 篇
- 企业机构 ByteDance (China)：10 篇
- 企业机构 Microsoft (United States)：10 篇
- 企业机构 Kuaishou (China)：6 篇
- 企业机构 Geely (China)：4 篇
- 企业机构 Huawei Technologies (China)：4 篇
- 企业机构 Xiaomi (China)：4 篇
- 企业机构 Microsoft (Finland)：3 篇
- 企业机构 Adobe Systems (United States)：2 篇
- 企业机构 Meta (United States)：2 篇
- 企业机构 NetEase (China)：2 篇

- 例：CosyVoice 2: Scalable Streaming Speech Synthesis with Large Language Models（2024，Alibaba Group (China)）
- 例：CosyVoice 3: Towards In-the-wild Speech Generation via Scaling-up and Post-training（2025，Alibaba Group (China)）
- 例：Spark-TTS: An Efficient LLM-Based Text-to-Speech Model with Single-Stream Decoupled Speech Tokens（2025，NetEase (China)）
- 例：WavChat: A Survey of Spoken Dialogue Models（2024，Alibaba Group (China)、Microsoft (United States)）
- 例：DiTAR: Diffusion Transformer Autoregressive Modeling for Speech Generation（2025，ByteDance (China)）




本次未在该代表作的可核查引用中识别出正向实质证据。



**经正文核查后过滤**

| 证据 | 引用论文 | 性质 | 判定说明 |
|---|---|---|---|
| E01 | Qwen2.5-Omni Technical Report（2025） | 背景提及 | 该引用仅出现在零样本语音生成的性能对比表中，作为对比一项列出其 WER/相似度数值，上下文未给出任何采用、改进或显式评价，故判为背景性/基线提及。 |
| E02 | Qwen3-Omni Technical Report（2025） | 背景提及 | 上下文仅在零样本语音生成对比表中将 F5-TTS 作为基线给出数值，无任何实质描述、采用或显式评价，故判为背景性提及；分数虽低于本文模型，但未显式指出其不足。 |
| E03 | Qwen3.5-Omni Technical Report（2026） | 负向/局限 + 背景提及 | 目标论文只作为 SEED 评测表格中的一个对比基线出现，没有描述其方法内容；它的 WER（1.56 | 1.83）低于本文系统 Qwen3.5-Omni-Plus（0.99 | 1.26），因此上下文只支持把它视为基线对比，并未明示负面评价。 |





### W02 SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research

- 作者：Liangtai Sun, Yang Han, Zihan Zhao, Da Ma, Zhennan Shen, Baocai Chen, Lu Chen, Kai Yu
- 发表：AAAI 2024
- 被引：190
- 作者角色：第 8 / 8 位；参与论文；通讯作者：未核实；作者列表第 8 位，共 8 位；来源：X-LANCE 官方论文数据。未取得正式版本通讯作者标注，角色分档为参与论文，通讯作者未核实。 该文为末位作者；末位署名本身不能证明通讯作者或课题主导身份，需以正式版本标注为准。
- 核查统计：候选 3 篇；取得全文 3 篇；正向证据 0 条；过滤 2 条；未确认 1 条。

**贡献、后续用途与适用条件**

代表作作者在摘要中声明的贡献：“In this paper, we propose SciEval, a comprehensive and multi-disciplinary evaluation benchmark to address these issues.” [run_example_20261217_yukai_oa/representative_works.json#f53a955ea1812fb0481504fdfd8febcb2a553a45/abstract]

- 《ReST-MCTS*: LLM Self-Training via Process Reward Guided Tree Search》中的仅数据复用依据：“To evaluate the effectiveness of ReST-MCTS∗, we perform benchmark experiments on SciBench [34] in Tabel 4 and SciEval [35] in Table 8.”[run_example_20261217_yukai_oa/E04]

- 《A Multimodal Foundation Agent for Financial Trading: Tool-Augmented, Diversified, and Generalist》中的背景提及依据：“Tool-augmented Language Models (TALM) [21, 26, 32, 40] have been evaluated through recent benchmarks, such as ScienceQA and TabMWP [3, 16, 17, 19, 35, 45], designed to assess their ability to tackle intricate reasoning challenges”[run_example_20261217_yukai_oa/E05]

后续论文原文依据不足，不推断其采用、扩展或评价。[run_example_20261217_yukai_oa/E04, run_example_20261217_yukai_oa/E05, run_example_20261217_yukai_oa/E06]

上述结论仅限原句描述的任务与条件；未明示的适用范围、性能提升或推广效果不予推断。

**引用者头衔核验**

- 《ReST-MCTS*: LLM Self-Training via Process Reward Guided Tree Search》署名作者中有 Jie Tang（AAAI Fellow（2023））；署名不等于个人表态。[run_example_20261217_yukai_oa/E04] 头衔来源：https://aaai.org/about-aaai/aaai-awards/the-aaai-fellows-program/elected-aaai-fellows/

- 《A Multimodal Foundation Agent for Financial Trading: Tool-Augmented, Diversified, and Generalist》署名作者中有 Bo An（AAAI Fellow（2026））；署名不等于个人表态。[run_example_20261217_yukai_oa/E05] 头衔来源：https://aaai.org/about-aaai/aaai-awards/the-aaai-fellows-program/elected-aaai-fellows/

- 《SciInstruct: a Self-Reflective Instruction Annotated Dataset for Training Scientific Language Models》署名作者中有 Jie Tang（AAAI Fellow（2023））；署名不等于个人表态。[run_example_20261217_yukai_oa/E06] 头衔来源：https://aaai.org/about-aaai/aaai-awards/the-aaai-fellows-program/elected-aaai-fellows/


**GitHub 调查**

状态：matched · 调查时间：2026-12-17T10:59:31.520499+00:00 · 星数阈值：100 · 检查 README：2。bounded_search stars 仅表示仓库关注度，不是采用量；README 自述不等于独立验证，未命中不等于不存在。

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
| E04 | ReST-MCTS*: LLM Self-Training via Process Reward Guided Tree Search（2024） | 仅数据复用 | 上下文仅说明将 SciEval 作为评测基准用于实验，未涉及采用其方法或对其作出评价，属于仅使用目标论文发布的数据集。 |
| E05 | A Multimodal Foundation Agent for Financial Trading: Tool-Augmented, Diversified, and Generalist（2024） | 背景提及 | 目标论文未在上下文中被具名提及，仅可能作为并列引用编号之一出现在“recent benchmarks”这类背景性基准罗列中，无对其方法、数据的实质使用或评价，且具体指代编号不明。 |



**未能确认用途**

| 证据 | 引用论文 | 状态 | 原因 |
|---|---|---|---|
| E06 | SciInstruct: a Self-Reflective Instruction Annotated Dataset for Training Scientific Language Models（2024） | VERIFIED_FULLTEXT | 模型判定为用途未知：上下文仅以编号[6;7;8;9]笼统提及近期研究，未给出参考文献与目标论文的对应关系，无法确认目标论文是否被引用及其引用性质。 |




### W03 Neural Network Language Model Compression With Product Quantization and Soft Binarization

- 作者：Kai Yu, Rao Ma, Kaiyu Shi, Qi Liu
- 发表：TASLP 2020
- 被引：11
- 作者角色：第 1 / 4 位；核心代表作（第一作者）；通讯作者：未核实；作者列表第 1 位，共 4 位；来源：https://doi.org/10.1109/TASLP.2020.3015659。第一作者，角色分档为核心代表作（第一作者）。
- 核查统计：候选 3 篇；取得全文 2 篇；正向证据 0 条；过滤 2 条；未确认 1 条。

**贡献、后续用途与适用条件**

本次归档摘要没有可直接摘录的贡献声明，不从标题推断。 [run_example_20261217_yukai_oa/representative_works.json#d569a6632e7087bee89a35ddf119221a3ba5bada/abstract]

- 《Mixed Precision Low-Bit Quantization of Neural Network Language Models for Speech Recognition》中的背景提及依据：“only limited previous research in this direction has been conducted in the context of language modelling [57], [58] and ASR systems [56], [59].”[run_example_20261217_yukai_oa/E08]

- 《Mixed Precision Quantization of Transformer Language Models for Speech Recognition》中的背景提及依据：“previous researches on low-bit quantization focused on convolutional neural networks (CNNs) [22] and LSTM-RNN LMs [23], where expert designed special partially quantized linear layers containing binary weight matrices”[run_example_20261217_yukai_oa/E09]

后续论文原文依据不足，不推断其采用、扩展或评价。[run_example_20261217_yukai_oa/E07, run_example_20261217_yukai_oa/E08, run_example_20261217_yukai_oa/E09]

上述结论仅限原句描述的任务与条件；未明示的适用范围、性能提升或推广效果不予推断。

**引用者头衔核验**
没有可验证的署名者头衔，不据此推定个人评价。

**GitHub 调查**

状态：no_match · 调查时间：2026-12-17T10:59:46.872701+00:00 · 星数阈值：100 · 检查 README：0。bounded_search stars 仅表示仓库关注度，不是采用量；README 自述不等于独立验证，未命中不等于不存在。

检索式："10.1109/TASLP.2020.3015659" in:readme stars:>=100 fork:true；"Neural Network Language Model Compression With Product Quantization and Soft Binarization" in:readme stars:>=100 fork:true



**开源模型、技术社区与产业界引用线索**

- Hugging Face：状态 no_match；端点 https://hf-mirror.com；匹配模型 0、数据集 0、演示空间 0；下载统计合计 0，点赞 0，派生资产 0。下载量与点赞数是平台 API 返回的平台内统计，不代表独立采用或部署；匹配依据为 arXiv 标签、base_model 标签或模型卡/README 中的标识与链接，标签不完整或未命中的资产不在本次核实范围内。

- 技术社区（Hacker News）：状态 no_match；匹配帖子 0 条、评论 0 条；帖子点数合计 0。社区帖子与评论只表示公开提及或讨论，不代表正面评价、方法采用或产业落地；本次仅保留每类检索结果前若干页中的匹配条目，未命中不代表不存在。


- 产业界机构署名引用线索：状态 matched；OpenAlex 报告被引 18 篇，本次检查 18 篇，其中含 company 机构署名的引用论文 3 篇（16.7%）。统计 OpenAlex 中引用该代表作的论文作者机构含 company 类型的比例，仅作产业界机构署名引用线索，不等同于产品采用、技术落地或商业收入；机构元数据缺失、未标注类型或仅取被引数靠前的有界样本都可能造成低估。
- 企业机构 IBM (United States)：1 篇
- 企业机构 Jingdong (China)：1 篇
- 企业机构 Tencent (China)：1 篇

- 例：Mixed Precision DNN Quantization for Overlapped Speech Separation and Recognition（2022，Tencent (China)）
- 例：Accelerating Inference and Language Model Fusion of Recurrent Neural Network Transducers via End-to-End 4-bit Quantization（2022，IBM (United States)）
- 例：The practice of speech and language processing in China（2021，Jingdong (China)）




本次未在该代表作的可核查引用中识别出正向实质证据。



**经正文核查后过滤**

| 证据 | 引用论文 | 性质 | 判定说明 |
|---|---|---|---|
| E08 | Mixed Precision Low-Bit Quantization of Neural Network Language Models for Speech Recognition（2021） | 背景提及 | 该句仅将目标论文所在文献群作为语言建模领域低比特量化方面的有限先前研究进行背景性列举，未描述采用、扩展或评价其方法。 |
| E09 | Mixed Precision Quantization of Transformer Language Models for Speech Recognition（2021） | 背景提及 | 引文仅将目标论文（[23]）归入既往低比特量化/LSTM-RNN LM 相关工作并作背景对比，未采用、扩展或明确评价其方法。 |



**未能确认用途**

| 证据 | 引用论文 | 状态 | 原因 |
|---|---|---|---|
| E07 | Efficient Training and Inference: Techniques for Large Language Models Using Llama（2024） | FULLTEXT_UNAVAILABLE | 未取得可解析全文，引用用途未知，不计入正向证据。 |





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
| 过滤（数据复用/背景/负向） | 7 |
| 全文缺失导致未知 | 1 |
| 超出全文预算未核查 | 0 |
| 引文回查失败 | 0 |

失败来源统计：{"open_access": 1}

## 六、Agent 自主决策记录

| 时间 | 步骤 | 动作 | 触发 | 结果 |
|---|---|---|---|---|
| 2026-12-17T18:58:45+08:00 | RESOLVE_SCHOLAR | USE_REGISTRY | 输入学者：俞凯；机构：上海交通大学 | resolved；机构归一化为 Shanghai Jiao Tong University（alias，1.0） |
| 2026-12-17T18:58:45+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:58:49+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:58:49+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:58:49+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:58:49+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:58:49+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:58:49+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:58:49+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:58:49+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:58:49+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:58:49+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:58:49+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:58:49+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:58:49+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:58:49+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:58:49+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:58:49+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:58:50+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:58:53+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:58:59+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:09+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:09+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:09+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:09+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:09+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:09+08:00 | SELECT_WORKS | SELECT_TOP_N | 时间范围 2015-2026 | 选中 3 篇代表作 |
| 2026-12-17T18:59:09+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:10+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:10+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:11+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:11+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:11+08:00 | EXTERNAL_IMPACT | CHECK_GITHUB |  | matched |
| 2026-12-17T18:59:11+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | request_error |
| 2026-12-17T18:59:12+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:12+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:12+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:13+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:13+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:13+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:13+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:14+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:14+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:14+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:14+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:14+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:15+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:15+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:15+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:16+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:16+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:16+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:16+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:17+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:17+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:18+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:18+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:19+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:19+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:19+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:19+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:19+08:00 | EXTERNAL_IMPACT | CHECK_HF |  | matched |
| 2026-12-17T18:59:19+08:00 | EXTERNAL_IMPACT | CHECK_COMMUNITY |  | matched |
| 2026-12-17T18:59:19+08:00 | EXTERNAL_IMPACT | CHECK_INDUSTRY |  | matched |
| 2026-12-17T18:59:19+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:19+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:19+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:19+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:19+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:19+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：F5-TTS: A Fairytaler that Fakes Fluent and Faithful Speech with Flow Matching | 来源 {'semanticscholar': 40, 'openalex': 40}；原始 80 条，去重后 76 条，选中 3 条 |
| 2026-12-17T18:59:19+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 14 |
| 2026-12-17T18:59:21+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:21+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:25+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:25+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 38 |
| 2026-12-17T18:59:25+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:25+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:27+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:27+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 1 |
| 2026-12-17T18:59:28+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:28+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:31+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:32+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:32+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:33+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:33+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:33+08:00 | EXTERNAL_IMPACT | CHECK_GITHUB |  | matched |
| 2026-12-17T18:59:33+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | request_error |
| 2026-12-17T18:59:34+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:34+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:35+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:35+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:35+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:36+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:36+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:36+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:36+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:37+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:37+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:38+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:38+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:39+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:39+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:39+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:39+08:00 | EXTERNAL_IMPACT | CHECK_HF |  | matched |
| 2026-12-17T18:59:39+08:00 | EXTERNAL_IMPACT | CHECK_COMMUNITY |  | no_match |
| 2026-12-17T18:59:39+08:00 | EXTERNAL_IMPACT | CHECK_INDUSTRY |  | matched |
| 2026-12-17T18:59:39+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:39+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:39+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:39+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：SciEval: A Multi-Level Large Language Model Evaluation Benchmark for Scientific Research | 来源 {'semanticscholar': 40, 'openalex': 40}；原始 80 条，去重后 78 条，选中 3 条 |
| 2026-12-17T18:59:39+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 1 / 核查 6 |
| 2026-12-17T18:59:39+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:39+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:39+08:00 | LOCATE_CONTEXT | EXPAND_CONTEXT | 引用上下文过短（134 字符） | 扩展至 595 字符 |
| 2026-12-17T18:59:40+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:40+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 1 / 核查 12 |
| 2026-12-17T18:59:40+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:40+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:44+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:44+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 1 / 核查 9 |
| 2026-12-17T18:59:44+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:44+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:46+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:47+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:47+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:47+08:00 | EXTERNAL_IMPACT | CHECK_GITHUB |  | no_match |
| 2026-12-17T18:59:47+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | request_error |
| 2026-12-17T18:59:48+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:48+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:49+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:49+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:50+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:50+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:50+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:50+08:00 | EXTERNAL_IMPACT | CHECK_HF |  | no_match |
| 2026-12-17T18:59:50+08:00 | EXTERNAL_IMPACT | CHECK_COMMUNITY |  | no_match |
| 2026-12-17T18:59:50+08:00 | EXTERNAL_IMPACT | CHECK_INDUSTRY |  | matched |
| 2026-12-17T18:59:50+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:50+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:50+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:50+08:00 | TRACK_CITATIONS | QUERY_CITATIONS | 目标论文：Neural Network Language Model Compression With Product Quantization and Soft Binarization | 来源 {'semanticscholar': 11, 'openalex': 18}；原始 29 条，去重后 17 条，选中 3 条 |
| 2026-12-17T18:59:50+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 3 |
| 2026-12-17T18:59:50+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:51+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:51+08:00 | ACQUIRE_FULLTEXT | SEARCH_ALTERNATIVE_VERSION | 全文获取失败：Efficient Training and Inference: Techniques for Large Language Models Using Llama | FAILED |
| 2026-12-17T18:59:51+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 5 |
| 2026-12-17T18:59:51+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:51+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:54+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:54+08:00 | VERIFY_AUTHOR | VERIFY_AUTHOR |  | 已核实 0 / 核查 5 |
| 2026-12-17T18:59:54+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:54+08:00 | SOURCE_REQUEST | CACHE_HIT |  | local_cache |
| 2026-12-17T18:59:58+08:00 | SOURCE_REQUEST | HTTP_ATTEMPT |  | http_response |
| 2026-12-17T18:59:58+08:00 | STOP | STOP | 预算内的代表作与候选引用已处理完毕 | 共生成 9 条证据 |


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