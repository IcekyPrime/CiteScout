from __future__ import annotations

from typing import Any

from backend.config import settings
from backend.providers import OpenAlex, ProviderError, SemanticScholar
from backend.schemas import CitationCandidate, RepresentativeWork, Scope
from backend.services.honors import Honors
from backend.utils import norm_key, similarity


def _dedupe_key(p: dict) -> str:
    if p.get("doi"):
        return "doi:" + norm_key(p["doi"])
    if p.get("arxiv_id"):
        return "arxiv:" + p["arxiv_id"]
    return "title:" + norm_key(p.get("title", ""))


def _resolve_s2_id(work: RepresentativeWork, s2: SemanticScholar) -> str | None:
    if work.paper_id and not work.paper_id.startswith("seed:"):
        return work.paper_id
    candidates = []
    if work.arxiv_id:
        candidates.append(f"ARXIV:{work.arxiv_id}")
    if work.doi:
        candidates.append(f"DOI:{work.doi}")
    for cid in candidates:
        try:
            raw = s2.get_paper(cid)
            if raw and raw.get("paperId"):
                return raw["paperId"]
        except ProviderError:
            continue
    try:
        raw = s2.match_paper(work.title)
        if raw and similarity(raw.get("title", ""), work.title) >= 0.6:
            return raw.get("paperId")
    except ProviderError:
        pass
    return None


def find_citations(
    work: RepresentativeWork,
    scope: Scope,
    s2: SemanticScholar,
    honors: Honors,
    openalex: OpenAlex | None = None,
) -> tuple[list[CitationCandidate], dict[str, Any]]:
    meta: dict[str, Any] = {
        "work_id": work.paper_id,
        "status": "",
        "raw_count": 0,
        "deduped": 0,
        "source_counts": {},
    }
    rows: list[dict] = []

    s2_id = _resolve_s2_id(work, s2)
    if s2_id:
        try:
            s2_rows = s2.get_citations(s2_id, limit=min(max(scope.max_citing_per_work * 6, 40), 300))
            meta["source_counts"]["semanticscholar"] = len(s2_rows)
            rows.extend(SemanticScholar.to_paper(r) for r in s2_rows)
        except ProviderError as exc:
            meta["s2_status"] = str(exc)[:200]

    if openalex is not None and settings.openalex_api_key:
        try:
            oa_work = openalex.find_work(work.title, work.doi)
            if oa_work and oa_work.get("paper_id"):
                oa_rows = openalex.citations_of(
                    oa_work["paper_id"],
                    limit=min(max(scope.max_citing_per_work * 6, 40), 200),
                )
                meta["source_counts"]["openalex"] = len(oa_rows)
                rows.extend(oa_rows)
            else:
                meta["openalex_status"] = "work_not_found"
        except ProviderError as exc:
            meta["openalex_status"] = str(exc)[:200]

    meta["raw_count"] = len(rows)
    if not rows:
        meta["status"] = "no_citations"
        return [], meta

    deduped: list[dict] = []
    seen: set[str] = set()
    for p in rows:
        if not p.get("title"):
            continue
        year = p.get("year")
        if year and work.year and year < work.year:
            continue
        if year and year > scope.year_to:
            continue
        key = _dedupe_key(p)
        if key in seen:
            continue
        seen.add(key)
        deduped.append(p)
    meta["deduped"] = len(deduped)

    scored = []
    for p in deduped:
        notable, _ = honors.check(p["authors"])
        availability = 2 if (p.get("open_access_pdf") or p.get("arxiv_id") or p.get("acl_id")) else 0
        score = availability * 2 + len(notable) * 3 + min((p.get("citation_count") or 0) / 100, 3)
        scored.append((score, p, notable))
    scored.sort(key=lambda x: x[0], reverse=True)

    selected = []
    for _, p, notable in scored[: scope.max_citing_per_work]:
        selected.append(
            CitationCandidate(
                **p,
                target_work_id=work.paper_id,
                citing_year=p.get("year"),
                notable_authors=notable,
                is_notable_author=bool(notable),
            )
        )
    meta["status"] = "ok"
    meta["selected"] = len(selected)
    return selected, meta
