# CiteScout · 著名学者引用智能体

CS3602 自然语言处理课程设计（Group 28）。输入一位学者，系统从发表记录中筛选代表作，追踪后续引用论文，再回到论文正文核查其真实用途，输出可回查的证据表、覆盖统计、决策轨迹和中文调研报告。

> 引用次数能帮助筛选值得追查的论文，但仅凭次数无法判断后续作者是否使用了目标方法。CiteScout 的每条结论都对应证据编号、原文短引和所读版本。

## 主要能力

- **学者身份核对**：优先匹配课程学者库（姓名、别名、机构、主页与标识符）；库外学者回退到 OpenAlex / Semantic Scholar 候选，依据冲突或并列时停止采集并提示人工核验。
- **代表作筛选**：按年份与署名预筛，结合被引数、发表处层级和年份排序；为范围内可核实的第一作者论文保留一席，限制综述与基准/数据集论文数量。
- **后续引用检索**：Semantic Scholar 为主，可选 OpenAlex 补充；优先按 DOI / arXiv 编号合并版本，再按题名、年份与作者匹配。
- **全文获取与语境定位**：ACL Anthology、arXiv、开放获取链接与 Unpaywall；PyMuPDF 按页解析，先匹配参考文献条目，再定位正文引标与语境窗口。
- **证据分类与回查**：模型只对给定语境判断七类用途并给出原文短引；程序负责统一编码、逐字回查短引、降级与预算计数。计入正向须同时满足「已解析全文 ∧ 定位到语境 ∧ 短引回查通过 ∧ 主分类为方法采用 / 方法扩展 / 明确正面评价」。
- **引用之外的影响线索**：可选调查 GitHub 仓库、Hugging Face 模型与数据集、Hacker News 帖子与评论、OpenAlex 产业界机构署名。它们仅作有界补充线索，不计入论文引用的正向证据。
- **可追溯归档**：每次运行保存输入、学者信息、代表作、JSON / CSV 证据表、覆盖统计、JSONL 决策轨迹、Markdown 与 HTML 报告。

## 快速开始

环境要求：Python 3.11+（开发环境为 3.13）。使用已构建的 `frontend/dist` 时不需要 Node.js。

```powershell
python -m pip install -r requirements.txt
Copy-Item .env.example .env
# 编辑 .env，至少填写 LLM_API_KEY；OPENALEX_API_KEY 可选
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

启动后打开：

- 前端界面：<http://127.0.0.1:8000/app/>
- 后端演示页：<http://127.0.0.1:8000/demo>
- 接口文档：<http://127.0.0.1:8000/docs>

也可以不创建 `.env`，在前端右上角「设置」中填写模型 Provider、Base URL、模型与 API Key（仅保存在后端进程内存）。未配置任何模型 Key 时系统仍可运行，但分类退化为关键词占位标签，`quote_verified=false`，不计入正向证据。

### 桌面程序

仓库的 [Releases](https://github.com/IcekyPrime/Agent-Project-for-CS3602/releases/latest) 页面提供打包好的单文件 Windows 程序 `CiteScout.exe`。首次启动后在界面「设置」中填写模型 Key 即可；运行数据（`outputs/`、`cache/`、`.env`）保存在程序所在目录。

源码方式启动桌面壳：

```powershell
python desktop.py
```

### 前端开发（可选）

```powershell
cd frontend
npm install
npm run dev
```

修改源码后执行 `npm run build` 重新生成 `frontend/dist`。

## 目录结构

```text
├─ backend/           FastAPI 服务、Agent 流水线、服务模块与报告模板
├─ frontend/          React + TypeScript + Vite 前端源码（含已构建的 dist）
├─ integration/       学者库、机构别名、种子论文清单、分类提示词与样例输入
├─ outputs/           运行归档：3 个固定示例 + eval9_* 冻结实验
├─ docs/              项目说明、运行指南与接口契约
├─ slides/            课程设计报告（LaTeX / PDF）与课堂汇报 HTML
├─ tests/             离线测试
├─ desktop.py         桌面程序入口（pywebview 本地窗口）
├─ ScholarCitationAudit.spec  PyInstaller 打包配置
├─ requirements.txt   后端依赖
└─ .env.example       环境变量模板
```

## 运行归档

`outputs/` 中保留两类归档，均不含正文 PDF 与 HTTP 缓存：

| 归档 | 内容 |
|---|---|
| `run_example_20261217_yukai_oa`、`run_example_20261217_luchen_oa`、`run_example_20261217_ruiwang_oa` | 前端固定示例（俞凯、陈露、王瑞，双来源配置，含外部影响线索），可在界面直接打开 |
| `eval9_01_*` … `eval9_09_*` | 9 位学者 × 2 种引用检索配置（单源 / 双源）的冻结实验，共 18 次运行；课程设计报告的统计口径来源 |

每次运行的目录通常包含：`input.json`、`scholar.json`、`representative_works.json`、`evidence.json`、`evidence.csv`、`coverage.json`、`trace.jsonl`、`raw_report.md`、`raw_output.md`、`report.html`。

## 文档

- [docs/项目说明.md](docs/项目说明.md)：安装、启动、配置与产物说明
- [docs/run_guide.md](docs/run_guide.md)：运行指南与 Agent Skill 用法
- [docs/interface_contract.md](docs/interface_contract.md)：前后端接口契约
- [frontend/README.md](frontend/README.md)：前端页面导览与开发说明

## 说明与限制

- 本项目面向课程演示：没有登录与权限控制，运行状态保存在后端进程内存中（服务重启后会从 `outputs/` 回载历史运行）。
- 学术数据来自第三方公开接口（Semantic Scholar、OpenAlex、arXiv、Crossref、Unpaywall、ACL Anthology 等），存在覆盖偏差与限流，相关失败会如实记入覆盖统计。
- `.env` 含真实密钥，已被 `.gitignore` 排除，请勿提交；仓库中只保留 `.env.example` 模板。
- 外部平台计数（星标、下载、社区提及、企业机构署名）仅作有界观测线索，不等同于独立采用、正面评价或产业落地。
