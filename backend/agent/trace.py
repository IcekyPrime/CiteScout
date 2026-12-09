from __future__ import annotations

import json
from pathlib import Path

from backend.schemas import DecisionTraceEvent
from backend.utils import now_iso


class TraceWriter:
    def __init__(self, run_id: str, path: Path):
        self.run_id = run_id
        self.path = path
        self.events: list[DecisionTraceEvent] = []
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def add(
        self,
        step: str,
        action: str = "",
        target_id: str = "",
        trigger: str = "",
        tool: str = "",
        tool_args: dict | None = None,
        result: str = "",
        rationale: str = "",
        state_before: str = "",
        state_after: str = "",
    ) -> DecisionTraceEvent:
        event = DecisionTraceEvent(
            ts=now_iso(),
            run_id=self.run_id,
            step=step,
            target_id=target_id,
            action=action,
            trigger=trigger,
            tool=tool,
            tool_args=tool_args or {},
            result=result,
            rationale=rationale,
            state_before=state_before,
            state_after=state_after,
        )
        self.events.append(event)
        with self.path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(event.model_dump(mode="json"), ensure_ascii=False) + "\n")
        return event
