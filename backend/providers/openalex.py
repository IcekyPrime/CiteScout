from __future__ import annotations

from typing import Any

from backend.config import settings
from backend.providers.http import HttpClient, ProviderError
from backend.utils import similarity

BASE = "https://api.openalex.org"


def _abstract_from_inverted(index: dict[str, list[int]] | None) -> str:
    if not index:
        return ""
    positions: list[tuple[int, str]] = []
    for word, idxs in index.items():
        for i in idxs:
            positions.append((i, word))
    positions.sort()
    return " ".join(w for _, w in positions)


class OpenAlex:
    def __init__(self, http: HttpClient | None = None):
        self.http = http or HttpClient()

    def _params(self, extra: dict[str, Any] | None = None) -> dict[str, Any]:
        params: dict[str, Any] = {"mailto": settings.contact_email}
        if settings.openalex_api_key:
            params["api_key"] = settings.openalex_api_key
        if extra:
            params.update(extra)
        return params

    def _get(self, url: str, params: dict[str, Any]) -> Any:
        try:
            return self.http.get_json(url, params=params, source="openalex")
        except ProviderError as exc:
            if exc.status == 429 and not settings.openalex_api_key:
                raise ProviderError(
                    "openalex",
                    "请求被限流：当前 IP 的免费额度已用尽，请配置 OPENALEX_API_KEY（免费注册）",
                    429,
                ) from exc
            raise

    def search_authors(self, name: str, limit: int = 10) -> list[dict[str, Any]]:
        data = self._get(
            f"{BASE}/authors",
            self._params({"search": name, "per_page": limit}),
        )
        rows = []
        for a in data.get("results") or []:
            insts = [i.get("display_name", "") for i in (a.get("last_known_institutions") or [])]
            rows.append(
                {
                    "author_id": (a.get("id") or "").rsplit("/", 1)[-1],
                    "name": a.get("display_name", ""),
                    "works_count": a.get("works_count"),
                    "cited_by_count": a.get("cited_by_count"),
                    "institutions": insts,
                    "orcid": (a.get("orcid") or "").rsplit("/", 1)[-1],
                }
            )
        return rows

    def find_work(self, title: str, doi: str = "") -> dict[str, Any] | None:
        if doi:
            try:
                raw = self._get(f"{BASE}/works/https://doi.org/{doi}", self._params())
                paper = self.to_paper(raw)
                if paper.get("paper_id"):
                    return paper
            except ProviderError:
                pass
        data = self._get(
            f"{BASE}/works",
            self._params({"search": title, "per_page": 5}),
        )
        best = None
        best_score = 0.0
        for raw in data.get("results") or []:
            paper = self.to_paper(raw)
            score = similarity(paper.get("title", ""), title)
            if score > best_score:
                best, best_score = paper, score
        return best if best_score >= 0.6 else None

    def works_by_author(        self,
        author_id: str,
        year_from: int = 2000,
        year_to: int = 2030,
        limit: int = 200,
    ) -> list[dict[str, Any]]:
        filters = (
            f"author.id:{author_id},"
            f"from_publication_date:{year_from}-01-01,"
            f"to_publication_date:{year_to}-12-31"
        )
        data = self._get(
            f"{BASE}/works",
            self._params(
                {
                    "filter": filters,
                    "per_page": min(limit, 200),
                    "sort": "cited_by_count:desc",
                }
            ),
        )
        return [self.to_paper(w) for w in data.get("results") or []]

    def citations_of(self, work_id: str, limit: int = 200) -> list[dict[str, Any]]:
        data = self._get(
            f"{BASE}/works",
            self._params(
                {
                    "filter": f"cites:{work_id}",
                    "per_page": min(limit, 200),
                    "sort": "cited_by_count:desc",
                }
            ),
        )
        return [self.to_paper(w) for w in data.get("results") or []]

    def citing_works_with_institutions(self, work_id: str, limit: int = 200) -> tuple[list[dict[str, Any]], int]:
        """Return raw citing works (including authorships) and the reported total count."""
        data = self._get(
            f"{BASE}/works",
            self._params(
                {
                    "filter": f"cites:{work_id}",
                    "per_page": min(limit, 200),
                    "sort": "cited_by_count:desc",
                }
            ),
        )
        return data.get("results") or [], int((data.get("meta") or {}).get("count") or 0)

    @staticmethod
    def to_paper(raw: dict[str, Any]) -> dict[str, Any]:
        ids = raw.get("ids") or {}
        authors = [
            (a.get("author") or {}).get("display_name", "")
            for a in (raw.get("authorships") or [])
        ]
        source = ((raw.get("primary_location") or {}).get("source") or {})
        oa = raw.get("best_oa_location") or {}
        arxiv_id = ""
        acl_id = ""
        for loc in raw.get("locations") or []:
            landing = loc.get("landing_page_url") or ""
            if "arxiv.org/abs/" in landing:
                arxiv_id = landing.rsplit("/abs/", 1)[-1]
            if "aclanthology.org/" in landing:
                acl_id = landing.rsplit("aclanthology.org/", 1)[-1].strip("/")
        return {
            "paper_id": (raw.get("id") or "").rsplit("/", 1)[-1],
            "title": (raw.get("display_name") or raw.get("title") or "").strip(),
            "authors": [a for a in authors if a],
            "author_identities": [
                {"name": a["author"]["display_name"], "openalex_id": a["author"]["id"].rsplit("/", 1)[-1],
                 "institutions": [i["display_name"] for i in a.get("institutions") or [] if i.get("display_name")]}
                for a in raw.get("authorships") or []
                if (a.get("author") or {}).get("display_name") and a["author"].get("id")
            ],
            "year": raw.get("publication_year"),
            "venue": source.get("display_name", "") or "",
            "doi": (ids.get("doi") or "").replace("https://doi.org/", ""),
            "arxiv_id": arxiv_id,
            "acl_id": acl_id,
            "citation_count": raw.get("cited_by_count"),
            "abstract": _abstract_from_inverted(raw.get("abstract_inverted_index")),
            "open_access_pdf": oa.get("pdf_url", "") or "",
            "source": "openalex",
        }
