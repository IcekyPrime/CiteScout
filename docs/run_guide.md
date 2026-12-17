# 运行说明

## 1. 环境

- Python 3.11+（开发环境为 3.13）
- 依赖安装：

```bash
python -m pip install -r requirements.txt
```

- 在项目根目录创建 `.env`，填写：

```ini
LLM_API_KEY=你的大模型 Key
LLM_BASE_URL=https://api.deepseek.com
LLM_MODEL=deepseek-chat
OPENALEX_API_KEY=可选
CONTACT_EMAIL=你的邮箱
```

`.env` 已在 `.gitignore` 中排除，不会进入 Git。

## 2. 命令行运行

```bash
python -m backend.cli --scholar 俞凯 --works 3 --citations 6
```

三位课程老师分别运行：

```bash
python -m backend.cli --scholar 俞凯 --institution 上海交通大学 --works 3 --citations 6
python -m backend.cli --scholar 陈露 --institution 上交 --works 3 --citations 6
python -m backend.cli --scholar 王瑞 --institution SJTU --works 3 --citations 3
```

王瑞使用独立的署名论文目录，收录 8 篇经上海交大教师页与 ACL Anthology 核对的论文，并非完整发表清单。默认年份范围内，网页选 3 篇，命令行不传 `--works` 时选 5 篇。

参数：

| 参数 | 含义 | 默认 |
|---|---|---|
| `--scholar` | 目标学者中文名 | 必填 |
| `--institution` | 机构 | Shanghai Jiao Tong University |
| `--from` / `--to` | 论文年份范围 | 2015 / 2026 |
| `--works` | 代表作数量 | 5 |
| `--citations` | 单篇代表作核查的引用文献数量 | 8 |
| `--run-id` | 自定义运行 ID | 自动生成 |

## 3. 启动 API

```bash
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

接口文档：`http://127.0.0.1:8000/docs`

主要接口：

- `POST /api/research/run`：提交调研任务，返回 `run_id`
- `GET /api/research`：列出当前运行与 `outputs/` 中的历史运行
- `GET /api/research/{run_id}`：查询状态与摘要
- `GET /api/research/{run_id}/trace`：Agent 决策记录
- `GET /api/research/{run_id}/evidence`：证据表
- `GET /api/research/{run_id}/report`：HTML 报告
- `GET /api/config`：查询当前模型配置（只返回是否已配置与掩码）
- `POST /api/config`：在本次进程内修改 Base URL、模型与 Key
- `POST /api/config/test`：测试模型连接

后端启动时会扫描 `outputs/run_*`，因此服务重启后历史 run 仍可通过原 `run_id` 打开；缺少 `coverage.json` 的未完成 run 不会进入历史列表。

前端页面：

- 开发模式：`cd frontend && npm install && npm run dev`，打开 `http://localhost:5173/`
- 免 Node 模式：仓库包含 `frontend/dist/` 时，后端会挂载 `/app/`，直接打开 `http://127.0.0.1:8000/app/`；如果 `dist/` 不存在，先执行 `cd frontend && npm install && npm run build`，或使用简版 `/demo`

`/api/config` 保存的 Key 只在后端进程内存中有效，服务重启后需要重新填写；`.env` 中的配置仍然优先作为启动默认值。

## 4. 输出目录

每次运行生成 `outputs/run_<时间戳>_<hash>/`：

| 文件 | 内容 |
|---|---|
| `input.json` | 本次输入 |
| `scholar.json` | 消歧后的学者信息 |
| `representative_works.json` | 代表作与筛选理由 |
| `evidence.json` / `evidence.csv` | 结构化证据表 |
| `coverage.json` | 覆盖统计、数据源状态与失败来源 |
| `trace.jsonl` | 完整过程记录（含自主决策） |
| `raw_report.md` / `raw_output.md` | 系统原始报告 |
| `report.html` | 可视化报告 |

## 5. Agent Skill

`scholar-citation-audit` Skill 的说明与薄封装在：

```text
backend/agent/skills/scholar_citation_audit/SKILL.md
backend/agent/skills/scholar_citation_audit/skill.py
```

它把本项目的完整流程封装成一个可调用 Skill：输入 `ResearchRequest`，内部调用 `backend.agent.workflow.run_research`，输出 `RunResult` 及 `outputs/<run_id>/` 下的报告、证据和 trace。详细步骤与代码对应关系见 `SKILL.md`。

## 6. 复现提示词

引用性质判断使用的完整提示词见：

```text
integration/prompts/citation_classification.txt
```

## 7. 已知限制

- Semantic Scholar 未认证接口有频率限制，首次运行会较慢；HTTP 响应与 PDF 会缓存到 `cache/`，后续重跑明显加快。
- OpenAlex 现在要求 API Key；未配置时自动使用 Semantic Scholar + Crossref。
- 历史运行的界面仅展示当前支持的数据源；手动打开或下载的原始报告、trace 和 JSON 保留运行时的记录。
- 机构名通过 `integration/institution_aliases.json` 做中英文与缩写归一化，例如“上海交通大学 / 上海交大 / 上交 / 上交大 / SJTU”都会落到同一机构；未收录的机构会先做相似度匹配，低于阈值时标记为待人工核验，而不是强行匹配。
- 作者角色已按规范增加 `role_tier` 分档（`core_first` / `corresponding` / `participant` / `unverified`）；缺少正式版本通讯作者标注时 `is_corresponding_author=null` 并显示“未核实”。中间作者仍可能因被引次数和会议层级进入候选，报告与前端会标明“参与论文”角色；通讯作者的真实页码/脚注证据需在人工核验阶段补齐。
