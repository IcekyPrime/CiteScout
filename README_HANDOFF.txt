著名学者引用智能体 · 后端交接包（给成员 B）
================================================

一、这是什么
这是后端可运行版本，包含完整的调研流水线、FastAPI 接口、演示页、接口契约、
样例输入输出，以及三份真实运行结果。前端可以直接对接，不需要改后端代码。

二、启动
1. 安装依赖：
   pip install -r requirements.txt
2. 复制环境变量模板：
   Copy-Item .env.example .env
   然后在 .env 里填 DeepSeek Key（LLM_API_KEY）。
   OpenAlex Key 可选，不填也能跑；填了引用覆盖更全。
3. 启动：
   python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
4. 打开：
   http://127.0.0.1:8000/demo    后端演示页（填表 → 运行 → 看结果）
   http://127.0.0.1:8000/docs    Swagger 接口文档
   http://127.0.0.1:8000/        自动跳转到 /demo

三、接口
POST /api/research/run
  body: ResearchRequest JSON（见 integration/test_cases/sample_input.json）
  返回: {"run_id": "...", "status": "running"}
  运行在后台线程，前端需要轮询。

GET /api/research/{run_id}
  返回: status（running/completed/failed）、error、summary（works/evidence/coverage）、report_url
  注意：运行中 summary 里的 works/evidence 还是 0，完成后才有值。

GET /api/research/{run_id}/trace
  返回 Agent 决策事件数组。运行中也能读，适合做进度条和过程展示。

GET /api/research/{run_id}/evidence
  返回证据表数组，字段包括：
  evidence_id, citing_title, citing_authors, citing_year, citation_context,
  context_position, source_url, citation_type, citation_types, stance,
  verification_status, quote_verified, confidence, decision_note, llm_reasoning

GET /api/research/{run_id}/report
  返回 report.html，可直接用 iframe 嵌入。

四、前端建议流程
1. 表单收集：学者姓名、机构、年份、代表作数量、每篇核查引用数。
2. POST /api/research/run，拿到 run_id。
3. 每 2–3 秒轮询：
   - GET /{run_id} 看状态；
   - GET /{run_id}/trace 看过程日志；
   - completed 后 GET /{run_id}/evidence 渲染证据表；
   - iframe 或新窗口打开 /{run_id}/report。

五、必须知道的后端限制
1. 运行状态存在内存里（_RUNS），服务重启后旧 run_id 会 404。
   如果要做“历史运行列表”，需要后端加 SQLite；告诉成员 A 即可。
2. 必须用单 worker 启动（默认就是单 worker）。多 worker 会导致轮询打到不同进程，状态读不到。
3. 一次运行通常 1–15 分钟，取决于代表作数量和全文下载速度；前端一定要显示进度，不要一直转圈。
4. 首次运行会下载 PDF 到 cache/，网络慢时更久；cache/ 不要提交到 Git。
5. 没有登录、没有权限控制、没有数据库；课程演示够用，不要按生产系统要求它。
6. .env 里有密钥，绝对不能提交；.gitignore 已经排除。

六、真实运行结果（可直接用于页面联调）
outputs/run_20261207_215412_776e6d    主结果：3 篇代表作，18 条证据，1 条正向
outputs/run_20261208_211607_776e6d    对照实验：S2+OpenAlex，240 条候选，0 条正向
outputs/run_20261209_225529_776e6d    最小案例：1 篇代表作 × 2 条引用，用于快速联调

主结果里 E06 是唯一一条正向证据：
《Do Fillers Reveal Generator Fingerprints? Shared Traces, Condition Shift and Transfer in Speech Deepfake Attribution》在实验的 Arm 2 中把 F5-TTS 作为零样本 TTS 生成器使用，分类为“方法采纳”，原文短引已通过回查，置信度 0.90。

七、目录说明
backend/            后端代码（含 static/demo.html 演示页）
docs/               接口契约与运行说明
integration/        学者库、分类提示词、样例输入输出
outputs/            三份真实运行结果
requirements.txt    依赖
.env.example        环境变量模板
.gitignore          Git 忽略规则

八、主报告口径
课程主报告请使用 run_20261207_215412_776e6d（S2 单源，有 1 条正向证据）。
run_20261208_211607_776e6d 只作为“数据源对照实验”，说明覆盖更全不等于结论更强。
不要把对照实验当成主结果。
