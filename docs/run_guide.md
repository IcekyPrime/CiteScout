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
- `GET /api/research/{run_id}`：查询状态与摘要
- `GET /api/research/{run_id}/trace`：Agent 决策记录
- `GET /api/research/{run_id}/evidence`：证据表
- `GET /api/research/{run_id}/report`：HTML 报告

## 4. 输出目录

每次运行生成 `outputs/run_<时间戳>_<hash>/`：

| 文件 | 内容 |
|---|---|
| `input.json` | 本次输入 |
| `scholar.json` | 消歧后的学者信息 |
| `representative_works.json` | 代表作与筛选理由 |
| `evidence.json` / `evidence.csv` | 结构化证据表 |
| `coverage.json` | 覆盖统计与失败来源 |
| `trace.jsonl` | 完整过程记录（含自主决策） |
| `raw_report.md` / `raw_output.md` | 系统原始报告 |
| `report.html` | 可视化报告 |

## 5. 复现提示词

引用性质判断使用的完整提示词见：

```text
integration/prompts/citation_classification.txt
```

## 6. 已知限制

- Semantic Scholar 未认证接口有频率限制，首次运行会较慢；HTTP 响应与 PDF 会缓存到 `cache/`，后续重跑明显加快。
- OpenAlex 现在要求 API Key；未配置时自动使用 Semantic Scholar + Crossref。
- Acemap 当前没有稳定公开 REST API，适配器只做可用性探测并如实记录失败，不伪造数据。
