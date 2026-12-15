from __future__ import annotations

from backend.agent.workflow import run_research
from backend.schemas import ResearchRequest, RunResult

SKILL_NAME = "scholar-citation-audit"
SKILL_DESCRIPTION = (
    "给定一位学者，梳理其代表作，追踪后续引用论文，进入正文核查引用语境，"
    "输出可回查的中文调研报告、结构化证据表与决策轨迹。"
)


def run(request: ResearchRequest | dict, run_id: str | None = None) -> RunResult:
    """Skill 的统一入口：接受 ResearchRequest 或等价 dict，返回 RunResult。"""
    parsed = request if isinstance(request, ResearchRequest) else ResearchRequest.model_validate(request)
    return run_research(parsed, run_id=run_id)
