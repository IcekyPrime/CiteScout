from __future__ import annotations

import json
import threading
import uuid
from pathlib import Path

from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse

from backend.agent.workflow import run_research
from backend.config import settings
from backend.schemas import ResearchRequest

router = APIRouter(prefix="/api/research", tags=["research"])

_RUNS: dict[str, dict] = {}
_LOCK = threading.Lock()


def _save(run_id: str, payload: dict) -> None:
    with _LOCK:
        _RUNS[run_id] = payload


def _get(run_id: str) -> dict:
    with _LOCK:
        return _RUNS.get(run_id) or {}


@router.post("/run")
def start_research(request: ResearchRequest, sync: bool = False):
    run_id = f"run_{uuid.uuid4().hex[:10]}"
    _save(run_id, {"status": "running", "result": None, "error": ""})

    if sync:
        try:
            result = run_research(request, run_id)
            _save(run_id, {"status": "completed", "result": result, "error": ""})
            return {"run_id": run_id, "status": "completed"}
        except Exception as exc:
            _save(run_id, {"status": "failed", "result": None, "error": str(exc)})
            raise HTTPException(status_code=500, detail=str(exc)) from exc

    def job() -> None:
        try:
            result = run_research(request, run_id)
            _save(run_id, {"status": "completed", "result": result, "error": ""})
        except Exception as exc:
            _save(run_id, {"status": "failed", "result": None, "error": str(exc)})

    threading.Thread(target=job, daemon=True).start()
    return {"run_id": run_id, "status": "running"}


@router.get("")
def list_runs():
    with _LOCK:
        return [{"run_id": k, "status": v["status"]} for k, v in _RUNS.items()]


@router.get("/{run_id}")
def get_run(run_id: str):
    item = _get(run_id)
    if not item:
        raise HTTPException(status_code=404, detail="run not found")
    result = item.get("result")
    return {
        "run_id": run_id,
        "status": item["status"],
        "error": item.get("error", ""),
        "summary": {
            "works": len(result.representative_works) if result else 0,
            "evidence": len(result.evidence) if result else 0,
            "coverage": result.coverage.model_dump(mode="json") if result else {},
        },
        "report_url": f"/api/research/{run_id}/report" if item["status"] == "completed" else "",
    }


@router.get("/{run_id}/trace")
def get_trace(run_id: str):
    item = _get(run_id)
    if not item:
        raise HTTPException(status_code=404, detail="run not found")
    result = item.get("result")
    if result:
        return [e.model_dump(mode="json") for e in result.decision_trace]
    path = settings.outputs_dir / run_id / "trace.jsonl"
    if not path.exists():
        return []
    events = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return events


@router.get("/{run_id}/evidence")
def get_evidence(run_id: str):
    item = _get(run_id)
    if not item:
        raise HTTPException(status_code=404, detail="run not found")
    result = item.get("result")
    return [e.model_dump(mode="json") for e in (result.evidence if result else [])]


@router.get("/{run_id}/report")
def get_report(run_id: str):
    path = settings.outputs_dir / run_id / "report.html"
    if not path.exists():
        raise HTTPException(status_code=404, detail="report not ready")
    return FileResponse(path, media_type="text/html")
