from __future__ import annotations

import re
from typing import Any

from backend.config import settings
from backend.providers import OpenAlex, ProviderError, SemanticScholar
from backend.schemas import CitationCandidate, RepresentativeWork, Scope
from backend.services.honors import Honors
from backend.utils import norm_key, similarity


def _author_surnames(p: dict) -> set[str]:
    return {norm_key(a.split()[-1]) for a in (p.get("authors") or []) if isinstance(a, str) and a.strip()}


def _same_work(a: dict, b: dict) -> bool:
    doi_a, doi_b = (str(p.get("doi") or "").strip().lower().removeprefix("https://doi.org/") for p in (a, b))
    if doi_a and doi_b and doi_a == doi_b:
        return True
    arx_a = str(a.get("arxiv_id", "") or "").strip().lower()
    arx_b = str(b.get("arxiv_id", "") or "").strip().lower()
    if arx_a and arx_b and arx_a == arx_b:
        return True
    title_a, title_b = a.get("title", "") or "", b.get("title", "") or ""
    nk_a, nk_b = norm_key(title_a), norm_key(title_b)
    if not nk_a or not nk_b:
        return False
    if (doi_a and doi_b and doi_a != doi_b) or (arx_a and arx_b and arx_a != arx_b):
        return False
    if nk_a != nk_b and similarity(title_a, title_b) < 0.9:
        return False
    year_a, year_b = a.get("year"), b.get("year")
    if year_a and year_b:
        try:
            if abs(int(year_a) - int(year_b)) > 1:
                return False
        except (TypeError, ValueError):
            pass
    surnames_a, surnames_b = _author_surnames(a), _author_surnames(b)
    if surnames_a and surnames_b and not (surnames_a & surnames_b):
        return False
    return True


def _merge_metadata(base: dict, other: dict) -> None:
    # Do not transfer a person's identifier across a fuzzy paper match.
    if any(base.get(k) and base[k] == other.get(k) for k in ("doi", "arxiv_id", "acl_id", "paper_id")):
        identities = base.setdefault("author_identities", [])
        for identity in other.get("author_identities", []):
            if identity not in identities:
                identities.append(identity)
    for field in ("doi", "arxiv_id", "acl_id", "open_access_pdf", "abstract", "venue", "paper_id"):
        if not base.get(field) and other.get(field):
            base[field] = other[field]
    if not base.get("title") and other.get("title"):
        base["title"] = other["title"]
    if not base.get("year") and other.get("year"):
        base["year"] = other["year"]
    if len(other.get("authors") or []) > len(base.get("authors") or []):
        base["authors"] = other["authors"]
    if other.get("citation_count") is not None and (
        base.get("citation_count") is None or other["citation_count"] > base["citation_count"]
    ):
        base["citation_count"] = other["citation_count"]


def _resolve_s2_id(work: RepresentativeWork, s2: SemanticScholar) -> str | None:
    if work.paper_id and not work.paper_id.startswith("seed:") and not re.fullmatch(r"W\d{6,}", work.paper_id):
        return work.paper_id
    candidates = []
    if work.arxiv_id:
        candidates.append(f"ARXIV:{work.arxiv_id}")
    if work.doi:
        candidates.append(f"DOI:{work.doi}")
    if work.acl_id:
        candidates.append(f"ACL:{work.acl_id}")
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
    prioritize_honors: bool = True,
) -> tuple[list[CitationCandidate], dict[str, Any]]:
    meta: dict[str, Any] = {
        "work_id": work.paper_id,
        "status": "",
        "raw_count": 0,
        "deduped": 0,
        "source_counts": {},
        "evidence_metadata": {},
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

    if scope.use_openalex_citations and openalex is not None and settings.openalex_api_key:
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
    for p in rows:
        if not p.get("title"):
            continue
        year = p.get("year")
        if year and work.year and year < work.year:
            continue
        if year and not scope.year_from <= year <= scope.year_to:
            continue
        existing = next((item for item in deduped if _same_work(item, p)), None)
        if existing is not None:
            _merge_metadata(existing, p)
            continue
        deduped.append(p)
    meta["deduped"] = len(deduped)

    scored = []
    for p in deduped:
        metadata = (honors.evidence_metadata(p["authors"], p.get("author_identities", []))
                    if hasattr(honors, "evidence_metadata") else {"honor_records": []})
        notable = [r["name"] for r in metadata["honor_records"] if r["status"] == "verified"]
        availability = 2 if (p.get("open_access_pdf") or p.get("arxiv_id") or p.get("acl_id")) else 0
        score = availability * 2 + (len(notable) * 3 if prioritize_honors else 0) + min((p.get("citation_count") or 0) / 100, 3)
        scored.append((score, p, notable, metadata))
    scored.sort(key=lambda x: x[0], reverse=True)

    selected = []
    for _, p, notable, metadata in scored[: scope.max_citing_per_work]:
        meta["evidence_metadata"][p["paper_id"]] = metadata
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
