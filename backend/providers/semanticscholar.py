from __future__ import annotations

from typing import Any

from backend.providers.http import HttpClient, ProviderError

BASE = "https://api.semanticscholar.org/graph/v1"

PAPER_FIELDS = (
    "paperId,title,authors,year,venue,externalIds,openAccessPdf,abstract,"
    "citationCount,publicationVenue"
)


class SemanticScholar:
    def __init__(self, http: HttpClient | None = None):
        self.http = http or HttpClient()

    def match_paper(self, title: str) -> dict[str, Any] | None:
        try:
            data = self.http.get_json(
                f"{BASE}/paper/search/match",
                params={"query": title, "fields": PAPER_FIELDS},
                source="semanticscholar",
            )
        except ProviderError as exc:
            if exc.status == 404:
                return None
            raise
        rows = data.get("data") or []
        return rows[0] if rows else None

    def get_paper(self, paper_id: str) -> dict[str, Any] | None:
        try:
            return self.http.get_json(
                f"{BASE}/paper/{paper_id}",
                params={"fields": PAPER_FIELDS},
                source="semanticscholar",
            )
        except ProviderError as exc:
            if exc.status == 404:
                return None
            raise

    def get_citations(self, paper_id: str, limit: int = 100, offset: int = 0) -> list[dict[str, Any]]:
        data = self.http.get_json(
            f"{BASE}/paper/{paper_id}/citations",
            params={"fields": PAPER_FIELDS, "limit": min(limit, 1000), "offset": offset},
            source="semanticscholar",
        )
        rows = []
        for item in data.get("data") or []:
            paper = item.get("citingPaper") or {}
            if paper.get("paperId"):
                rows.append(paper)
        return rows

    def batch(self, ids: list[str]) -> list[dict[str, Any] | None]:
        if not ids:
            return []
        return self.http.post_json(
            f"{BASE}/paper/batch",
            payload={"ids": ids},
            params={"fields": PAPER_FIELDS},
            source="semanticscholar",
        )

    def author_search(self, name: str, limit: int = 10) -> list[dict[str, Any]]:
        data = self.http.get_json(
            f"{BASE}/author/search",
            params={
                "query": name,
                "fields": "authorId,name,affiliations,paperCount,citationCount,hIndex,externalIds",
                "limit": limit,
            },
            source="semanticscholar",
        )
        return data.get("data") or []

    def author_papers(self, author_id: str, limit: int = 500) -> list[dict[str, Any]]:
        data = self.http.get_json(
            f"{BASE}/author/{author_id}/papers",
            params={"fields": PAPER_FIELDS, "limit": limit},
            source="semanticscholar",
        )
        return data.get("data") or []

    @staticmethod
    def to_paper(raw: dict[str, Any], source: str = "semanticscholar") -> dict[str, Any]:
        ext = raw.get("externalIds") or {}
        oa = raw.get("openAccessPdf") or {}
        authors = [a.get("name", "") for a in (raw.get("authors") or []) if a.get("name")]
        venue = raw.get("venue") or ""
        if not venue:
            pv = raw.get("publicationVenue") or {}
            venue = pv.get("name") or ""
        return {
            "paper_id": raw.get("paperId", ""),
            "title": (raw.get("title") or "").strip(),
            "authors": authors,
            "author_identities": [
                {"name": a["name"], "s2_id": str(a["authorId"])}
                for a in raw.get("authors") or [] if a.get("name") and a.get("authorId")
            ],
            "year": raw.get("year"),
            "venue": venue,
            "doi": ext.get("DOI", "") or "",
            "arxiv_id": ext.get("ArXiv", "") or "",
            "acl_id": ext.get("ACL", "") or "",
            "citation_count": raw.get("citationCount"),
            "abstract": (raw.get("abstract") or "").strip(),
            "open_access_pdf": oa.get("url", "") or "",
            "source": source,
        }
