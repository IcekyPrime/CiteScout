from __future__ import annotations

import json
from contextlib import contextmanager
from contextvars import ContextVar
from pathlib import Path

import requests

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


_active_trace: ContextVar[TraceWriter | None] = ContextVar('active_trace', default=None)
_sources = {'openalex', 'semanticscholar', 'arxiv', 'crossref', 'acl', 'aaai', 'unpaywall',
            'open_access', 'github', 'huggingface', 'hackernews', 'llm'}


@contextmanager
def request_trace(trace: TraceWriter):
    token = _active_trace.set(trace)
    try:
        yield
    finally:
        _active_trace.reset(token)


def _request_event(source, operation, action, result, **fields):
    trace = _active_trace.get()
    if trace is not None:
        trace.add('SOURCE_REQUEST', action=action, tool=source if source in _sources else 'http',
                  tool_args={'operation': operation, **fields}, result=result)


def cache_hit(source, operation):
    _request_event(source, operation, 'CACHE_HIT', 'local_cache', method='GET')


def traced_request(send, source, operation, method, attempt, url, **kwargs):
    """One requests-level invocation, not a claim of successful retrieval or packet delivery."""
    try:
        response = send(url, **kwargs)
    except requests.RequestException:
        _request_event(source, operation, 'HTTP_ATTEMPT', 'request_error', method=method, attempt=attempt)
        raise
    _request_event(source, operation, 'HTTP_ATTEMPT', 'http_response', method=method,
                   attempt=attempt, status=response.status_code)
    return response
