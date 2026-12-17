from __future__ import annotations

import json
import re
import threading
import uuid
from pathlib import Path

from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse

from backend.agent.workflow import run_research
from backend.config import settings
from backend.schemas import (
    Coverage,
    DecisionTraceEvent,
    Evidence,
    RepresentativeWork,
    ResearchRequest,
    RunResult,
)

router = APIRouter(prefix="/api/research", tags=["research"])

_RUNS: dict[str, dict] = {}
_LOCK = threading.Lock()
_RUN_ID_RE = re.compile(r"^run_[A-Za-z0-9_-]+$")


def _save(run_id: str, payload: dict) -> None:
    with _LOCK:
        _RUNS[run_id] = payload


def _get(run_id: str) -> dict:
    with _LOCK:
        return _RUNS.get(run_id) or {}


def _run_dir(run_id: str) -> Path:
    if not _RUN_ID_RE.match(run_id):
        raise HTTPException(status_code=400, detail="invalid run_id")
    path = settings.outputs_dir / run_id
    if not path.is_dir():
        raise HTTPException(status_code=404, detail="run not found")
    return path


def _read_json(path: Path, default):
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return default


def _read_trace(path: Path) -> list[DecisionTraceEvent]:
    events: list[DecisionTraceEvent] = []
    if not path.exists():
        return events
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            events.append(DecisionTraceEvent.model_validate(json.loads(line)))
        except (json.JSONDecodeError, ValueError):
            continue
    return events


def _load_disk_run(run_id: str) -> RunResult | None:
    path = _run_dir(run_id)
    input_data = _read_json(path / "input.json", None)
    coverage_data = _read_json(path / "coverage.json", None)
    if not input_data or not coverage_data:
        return None
    request = ResearchRequest.model_validate(input_data)
    coverage = Coverage.model_validate(coverage_data)
    evidence = [Evidence.model_validate(x) for x in _read_json(path / "evidence.json", [])]
    works = [
        RepresentativeWork.model_validate(x)
        for x in _read_json(path / "representative_works.json", [])
    ]
    scholar = _read_json(path / "scholar.json", {})
    trace = _read_trace(path / "trace.jsonl")
    return RunResult(
        run_id=run_id,
        status="completed",
        request=request,
        scholar=scholar,
        representative_works=works,
        evidence=evidence,
        coverage=coverage,
        decision_trace=trace,
        report_url=f"/api/research/{run_id}/report",
    )


def _get_or_load(run_id: str) -> dict:
    item = _get(run_id)
    if item:
        return item
    try:
        result = _load_disk_run(run_id)
    except HTTPException:
        return {}
    except Exception:
        return {}
    if not result:
        return {}
    item = {"status": "completed", "result": result, "error": "", "archived": True}
    _save(run_id, item)
    return item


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
        items = [{"run_id": k, "status": v["status"]} for k, v in _RUNS.items()]
    known = {item["run_id"] for item in items}
    if settings.outputs_dir.exists():
        for path in settings.outputs_dir.iterdir():
            if not path.is_dir() or path.name in known or not _RUN_ID_RE.match(path.name):
                continue
            if (path / "coverage.json").exists() and (path / "input.json").exists():
                items.append({"run_id": path.name, "status": "completed"})
    items.sort(key=lambda item: item["run_id"], reverse=True)
    return items


@router.get("/{run_id}")
def get_run(run_id: str):
    item = _get_or_load(run_id)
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
            "coverage": result.coverage.model_dump(mode="json", exclude_unset=item.get("archived", False)) if result else {},
        },
        "report_url": f"/api/research/{run_id}/report" if item["status"] == "completed" else "",
    }


@router.get("/{run_id}/trace")
def get_trace(run_id: str):
    item = _get_or_load(run_id)
    if not item:
        raise HTTPException(status_code=404, detail="run not found")
    result = item.get("result")
    if result:
        return [event.model_dump(mode="json") for event in result.decision_trace]
    path = _run_dir(run_id) / "trace.jsonl"
    return [event.model_dump(mode="json") for event in _read_trace(path)]


@router.get("/{run_id}/evidence")
def get_evidence(run_id: str):
    item = _get_or_load(run_id)
    if not item:
        raise HTTPException(status_code=404, detail="run not found")
    result = item.get("result")
    return [event.model_dump(mode="json", exclude_unset=item.get("archived", False)) for event in (result.evidence if result else [])]


@router.get("/{run_id}/report")
def get_report(run_id: str):
    path = _run_dir(run_id) / "report.html"
    if not path.exists():
        raise HTTPException(status_code=404, detail="report not ready")
    return FileResponse(path, media_type="text/html")
