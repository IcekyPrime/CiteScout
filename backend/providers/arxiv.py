from __future__ import annotations

import re
import xml.etree.ElementTree as ET

from backend.providers.http import HttpClient

ATOM = "{http://www.w3.org/2005/Atom}"
ARXIV_NS = "{http://arxiv.org/schemas/atom}"


class Arxiv:
    BASE = "https://export.arxiv.org/api/query"

    def __init__(self, http: HttpClient | None = None):
        self.http = http or HttpClient()

    @staticmethod
    def pdf_url(arxiv_id: str) -> str:
        return f"https://arxiv.org/pdf/{arxiv_id}"

    @staticmethod
    def abs_url(arxiv_id: str) -> str:
        return f"https://arxiv.org/abs/{arxiv_id}"

    def query(self, search_query: str, max_results: int = 20) -> list[dict]:
        text = self.http.get_text(
            self.BASE,
            params={"search_query": search_query, "max_results": max_results},
            source="arxiv",
        )
        return self._parse(text)

    def get(self, arxiv_id: str) -> dict | None:
        rows = self.query(f"id:{arxiv_id}", max_results=1)
        return rows[0] if rows else None

    def _parse(self, text: str) -> list[dict]:
        try:
            root = ET.fromstring(text)
        except ET.ParseError:
            return []
        rows = []
        for entry in root.findall(f"{ATOM}entry"):
            raw_id = entry.findtext(f"{ATOM}id", default="")
            match = re.search(r"arxiv\.org/abs/([^v]+)(v\d+)?", raw_id)
            arxiv_id = match.group(1) if match else raw_id.rsplit("/", 1)[-1]
            title = re.sub(r"\s+", " ", entry.findtext(f"{ATOM}title", default="")).strip()
            abstract = re.sub(r"\s+", " ", entry.findtext(f"{ATOM}summary", default="")).strip()
            published = entry.findtext(f"{ATOM}published", default="")
            authors = [
                a.findtext(f"{ATOM}name", default="")
                for a in entry.findall(f"{ATOM}author")
            ]
            rows.append(
                {
                    "arxiv_id": arxiv_id,
                    "title": title,
                    "authors": [a for a in authors if a],
                    "year": int(published[:4]) if published[:4].isdigit() else None,
                    "abstract": abstract,
                    "pdf_url": self.pdf_url(arxiv_id),
                    "abs_url": raw_id,
                }
            )
        return rows
