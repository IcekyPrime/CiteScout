from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import pymupdf

from backend.config import settings
from backend.providers import ACLAnthology, Arxiv, Crossref, HttpClient, ProviderError
from backend.schemas import CitationCandidate
from backend.utils import clean_pdf_text, safe_slug, short_hash


@dataclass
class FullTextResult:
    ok: bool
    pages: list[str] = field(default_factory=list)
    source_url: str = ""
    version: str = ""
    path: str = ""
    attempts: list[dict] = field(default_factory=list)
    error: str = ""


def _version_label(url: str) -> str:
    u = url.lower()
    if "aclanthology.org" in u:
        return "ACL Anthology 正式版"
    if "arxiv.org" in u:
        return "arXiv 预印本"
    if "openreview.net" in u:
        return "OpenReview 版本"
    return "出版社/机构开放获取版"


def _url_candidates(candidate: CitationCandidate, http: HttpClient, crossref: Crossref) -> list[tuple[str, str]]:
    urls: list[tuple[str, str]] = []

    def add(url: str, label: str) -> None:
        if url and url not in [u for u, _ in urls]:
            urls.append((url, label))

    acl = ACLAnthology(http)
    arx = Arxiv(http)
    if candidate.acl_id:
        add(acl.pdf_url(candidate.acl_id), "acl")
    if candidate.arxiv_id:
        add(arx.pdf_url(candidate.arxiv_id), "arxiv")
    if candidate.open_access_pdf:
        add(candidate.open_access_pdf, "open_access")
    if candidate.doi:
        try:
            data = http.get_json(
                f"https://api.unpaywall.org/v2/{candidate.doi}",
                params={"email": settings.contact_email},
                source="unpaywall",
            )
            best = (data or {}).get("best_oa_location") or {}
            add(best.get("url_for_pdf") or "", "unpaywall")
        except ProviderError:
            pass
    if not urls:
        try:
            work = crossref.search_work(candidate.title)
            if work and work.get("open_access_pdf"):
                add(work["open_access_pdf"], "crossref")
        except ProviderError:
            pass
    return urls


def acquire_fulltext(candidate: CitationCandidate, http: HttpClient | None = None) -> FullTextResult:
    http = http or HttpClient()
    crossref = Crossref(http)
    urls = _url_candidates(candidate, http, crossref)
    result = FullTextResult(ok=False)
    if not urls:
        result.error = "no open-access pdf url"
        return result

    for url, label in urls:
        name = f"{safe_slug(candidate.paper_id)}_{short_hash(url)}.pdf"
        dest = settings.pdf_cache_dir / name
        attempt = {"url": url, "source": label, "ok": False, "error": ""}
        try:
            http.download_pdf(url, dest, source=label)
            doc = pymupdf.open(dest)
            pages = [clean_pdf_text(page.get_text("text")) for page in doc]
            doc.close()
            if not pages or sum(len(p) for p in pages) < 500:
                raise ValueError("parsed text too short")
            attempt["ok"] = True
            result.ok = True
            result.pages = pages
            result.source_url = url
            result.version = _version_label(url)
            result.path = str(dest)
            result.attempts.append(attempt)
            return result
        except (ProviderError, ValueError, RuntimeError) as exc:
            attempt["error"] = str(exc)[:200]
            result.attempts.append(attempt)
            continue
    result.error = "all sources failed"
    return result
