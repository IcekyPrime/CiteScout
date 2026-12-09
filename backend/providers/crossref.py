from __future__ import annotations

import re
from typing import Any

from backend.config import settings
from backend.providers.http import HttpClient, ProviderError

BASE = "https://api.crossref.org/works"


class Crossref:
    def __init__(self, http: HttpClient | None = None):
        self.http = http or HttpClient()

    def work_by_doi(self, doi: str) -> dict[str, Any] | None:
        try:
            data = self.http.get_json(
                f"{BASE}/{doi}",
                params={"mailto": settings.contact_email},
                source="crossref",
            )
        except ProviderError as exc:
            if exc.status == 404:
                return None
            raise
        return self.to_paper(data.get("message") or {})

    def search_work(self, title: str, author: str = "") -> dict[str, Any] | None:
        params = {
            "query.bibliographic": title,
            "rows": 5,
            "select": "DOI,title,author,issued,container-title,is-referenced-by-count,link,abstract,type",
            "mailto": settings.contact_email,
        }
        if author:
            params["query.author"] = author
        data = self.http.get_json(BASE, params=params, source="crossref")
        items = (data.get("message") or {}).get("items") or []
        if not items:
            return None
        best = max(items, key=lambda x: x.get("is-referenced-by-count", 0))
        return self.to_paper(best)

    @staticmethod
    def to_paper(raw: dict[str, Any]) -> dict[str, Any]:
        titles = raw.get("title") or []
        title = titles[0] if titles else ""
        containers = raw.get("container-title") or []
        authors = []
        for a in raw.get("author") or []:
            name = " ".join(x for x in [a.get("given", ""), a.get("family", "")] if x).strip()
            if name:
                authors.append(name)
        parts = ((raw.get("issued") or {}).get("date-parts") or [[None]])[0]
        year = parts[0] if parts else None
        pdf_url = ""
        for link in raw.get("link") or []:
            if link.get("content-type") == "application/pdf":
                pdf_url = link.get("URL", "")
                break
        abstract = re.sub(r"<[^>]+>", " ", raw.get("abstract") or "")
        return {
            "paper_id": "DOI:" + (raw.get("DOI") or ""),
            "title": re.sub(r"\s+", " ", title).strip(),
            "authors": authors,
            "year": year,
            "venue": containers[0] if containers else "",
            "doi": raw.get("DOI", ""),
            "arxiv_id": "",
            "acl_id": "",
            "citation_count": raw.get("is-referenced-by-count"),
            "abstract": re.sub(r"\s+", " ", abstract).strip(),
            "open_access_pdf": pdf_url,
            "source": "crossref",
        }
