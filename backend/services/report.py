from __future__ import annotations

from collections import defaultdict
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

from backend.config import settings
from backend.schemas import Coverage, Evidence, RepresentativeWork, ResearchRequest

TYPE_LABELS = {
    "METHOD_ADOPTION": "方法采用",
    "METHOD_EXTENSION": "方法扩展",
    "POSITIVE_ASSESSMENT": "正面评价",
    "DATASET_REUSE_ONLY": "仅数据复用",
    "BACKGROUND_MENTION": "背景提及",
    "NEGATIVE_OR_LIMITATION": "负向/局限",
    "UNKNOWN": "用途未知",
}

POSITIVE = {"METHOD_ADOPTION", "METHOD_EXTENSION", "POSITIVE_ASSESSMENT"}
FILTERED = {"DATASET_REUSE_ONLY", "BACKGROUND_MENTION", "NEGATIVE_OR_LIMITATION"}


def _type_label(value: str) -> str:
    return TYPE_LABELS.get(value, value)


def render_reports(
    out_dir: Path,
    run_id: str,
    generated_at: str,
    request: ResearchRequest,
    scholar: dict,
    works: list[RepresentativeWork],
    evidence: list[Evidence],
    coverage: Coverage,
    trace: list,
    notes: list[str],
    work_stats: dict[str, dict],
) -> tuple[Path, Path]:
    env = Environment(
        loader=FileSystemLoader(str(settings.templates_dir)),
        autoescape=select_autoescape(["html", "xml"]),
        trim_blocks=False,
        lstrip_blocks=False,
    )
    env.filters["type_label"] = _type_label

    by_target: dict[str, list[Evidence]] = defaultdict(list)
    for e in evidence:
        by_target[e.target_paper_id].append(e)

    work_rows = []
    for w in works:
        evs = by_target.get(w.paper_id, [])
        positive = [e for e in evs if set(e.citation_types) & POSITIVE]
        filtered = [
            e
            for e in evs
            if set(e.citation_types) & FILTERED and e.verification_status == "VERIFIED_FULLTEXT"
        ]
        unknown = [e for e in evs if e not in positive and e not in filtered]
        work_rows.append(
            {
                "work": w,
                "positive": positive,
                "filtered": filtered,
                "unknown": unknown,
                "fulltext_obtained": work_stats.get(w.paper_id, {}).get("fulltext_obtained", 0),
            }
        )

    stats = {
        "positive": len([e for e in evidence if set(e.citation_types) & POSITIVE]),
        "filtered": len(
            [
                e
                for e in evidence
                if set(e.citation_types) & FILTERED and e.verification_status == "VERIFIED_FULLTEXT"
            ]
        ),
        "unknown": len(evidence)
        - len([e for e in evidence if set(e.citation_types) & POSITIVE])
        - len(
            [
                e
                for e in evidence
                if set(e.citation_types) & FILTERED and e.verification_status == "VERIFIED_FULLTEXT"
            ]
        ),
    }

    context = {
        "run_id": run_id,
        "generated_at": generated_at,
        "request": request,
        "focus": request.focus.model_dump(),
        "scholar": scholar,
        "works": works,
        "work_rows": work_rows,
        "evidence": evidence,
        "coverage": coverage,
        "trace": trace,
        "notes": notes,
        "stats": stats,
    }

    md = env.get_template("report.md.j2").render(**context)
    html = env.get_template("report.html.j2").render(**context)
    md_path = out_dir / "raw_report.md"
    html_path = out_dir / "report.html"
    md_path.write_text(md, encoding="utf-8")
    html_path.write_text(html, encoding="utf-8")
    return md_path, html_path
