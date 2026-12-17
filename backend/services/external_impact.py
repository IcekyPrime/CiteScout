"""Bounded, read-only external impact checks beyond paper citations.

Covers public model/dataset assets (Hugging Face), technical community
mentions (Hacker News) and industry-affiliated citing papers (OpenAlex).
All figures are reported as bounded observations, never as adoption proof.
"""
from __future__ import annotations

import html
import os
import re
import time
import unicodedata
from datetime import datetime, timezone

import requests

from backend.agent.trace import traced_request

HF_DEFAULT = "https://huggingface.co"
HF_FALLBACK = "https://hf-mirror.com"
HN_API = "https://hn.algolia.com/api/v1/search"
HF_NOTE = (
    "下载量与点赞数是平台 API 返回的平台内统计，不代表独立采用或部署；"
    "匹配依据为 arXiv 标签、base_model 标签或模型卡/README 中的标识与链接，"
    "标签不完整或未命中的资产不在本次核实范围内。"
)
HN_NOTE = (
    "社区帖子与评论只表示公开提及或讨论，不代表正面评价、方法采用或产业落地；"
    "本次仅保留每类检索结果前若干页中的匹配条目，未命中不代表不存在。"
)
INDUSTRY_NOTE = (
    "统计 OpenAlex 中引用该代表作的论文作者机构含 company 类型的比例，"
    "仅作产业界机构署名引用线索，不等同于产品采用、技术落地或商业收入；"
    "机构元数据缺失、未标注类型或仅取被引数靠前的有界样本都可能造成低估。"
)
INDUSTRY_TYPES = {"company"}


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _norm(text: str) -> str:
    return " ".join(unicodedata.normalize("NFKC", str(text or "")).casefold().split())


def _words(text: str) -> list[str]:
    return re.findall(r"[^\W_]+", unicodedata.normalize("NFKC", str(text or "")), re.UNICODE)


def _title_pattern(title: str) -> re.Pattern | None:
    words = _words(title)
    if len(words) < 3:
        return None
    return re.compile(r"(?<!\w)" + r"[\W_]+".join(map(re.escape, words)) + r"(?!\w)", re.I)


def _short_name(title: str) -> str:
    title = str(title or "").strip()
    if ":" not in title and "：" not in title:
        return ""
    head = re.split(r"[:：]", title, maxsplit=1)[0].strip()
    if 3 <= len(head) <= 40 and len(head.split()) <= 2:
        return head
    return ""


def _identifiers(work) -> dict[str, str]:
    arxiv = str(getattr(work, "arxiv_id", "") or "").strip()
    arxiv = re.sub(r"v\d+$", "", arxiv, flags=re.I)
    doi = str(getattr(work, "doi", "") or "").strip().lower()
    doi = doi.removeprefix("https://doi.org/").removeprefix("http://doi.org/").removeprefix("doi:")
    return {"arxiv": arxiv, "doi": doi}


def _identity_match(text: str, work) -> str:
    text = str(text or "")
    ids = _identifiers(work)
    if ids["arxiv"] and re.search(rf"(?<!\d){re.escape(ids['arxiv'])}(?:v\d+)?(?!\d)", text, re.I):
        return "arxiv_id"
    if ids["doi"] and ids["doi"] in text.lower():
        return "doi"
    pattern = _title_pattern(str(getattr(work, "title", "") or ""))
    if pattern and pattern.search(text):
        return "title"
    short = _short_name(str(getattr(work, "title", "") or ""))
    if short:
        token = re.compile(r"(?<![A-Za-z0-9])" + re.escape(short) + r"(?![A-Za-z0-9])", re.I)
        if token.search(text):
            return "short_name"
    return ""


def _excerpt(text: str, work, width: int = 220) -> str:
    raw = html.unescape(re.sub(r"<[^>]+>", " ", str(text or "")))
    clean = " ".join(unicodedata.normalize("NFKC", raw).split())
    if not clean:
        return ""
    positions = []
    ids = _identifiers(work)
    if ids["arxiv"]:
        m = re.search(re.escape(ids["arxiv"]), clean, re.I)
        if m:
            positions.append(m.start())
    if ids["doi"]:
        idx = clean.lower().find(ids["doi"])
        if idx >= 0:
            positions.append(idx)
    pattern = _title_pattern(str(getattr(work, "title", "") or ""))
    if pattern:
        m = pattern.search(clean)
        if m:
            positions.append(m.start())
    short = _short_name(str(getattr(work, "title", "") or ""))
    if short:
        m = re.search(re.escape(short), clean, re.I)
        if m:
            positions.append(m.start())
    start = min(positions) if positions else 0
    left = max(0, start - width // 2)
    right = min(len(clean), start + width)
    prefix = "…" if left > 0 else ""
    suffix = "…" if right < len(clean) else ""
    return prefix + clean[left:right].strip() + suffix


class _Stop(Exception):
    def __init__(self, status: str, reason: str):
        self.status, self.reason = status, reason


class _HFClient:
    """Try the configured/official endpoint first, then the public mirror."""

    def __init__(self, session: requests.Session, deadline: float, endpoint: str | None = None):
        primary = (endpoint or os.getenv("HF_ENDPOINT") or HF_DEFAULT).strip().rstrip("/")
        self.deadline = deadline
        self.session = session
        self.endpoints = [primary]
        if primary != HF_FALLBACK and not os.getenv("HF_ENDPOINT"):
            self.endpoints.append(HF_FALLBACK)
        self.active = ""
        self.tried: list[str] = []
        self.error = ""

    def _remaining(self) -> float:
        remaining = self.deadline - time.monotonic()
        if remaining <= 0:
            raise _Stop("partial", "time_budget")
        return remaining

    def get_json(self, path: str, params: dict | None = None):
        resp = self._get(path, params)
        if resp is None:
            return None
        try:
            return resp.json()
        except ValueError:
            raise _Stop("unavailable", "invalid_json")

    def get_text(self, path: str):
        resp = self._get(path)
        return None if resp is None else resp.text

    def _get(self, path: str, params: dict | None = None):
        order = [self.active] if self.active else [e for e in self.endpoints if e not in self.tried]
        if not order:
            order = self.endpoints
        for endpoint in order:
            remaining = self._remaining()
            url = endpoint + path
            operation = "hf_readme" if path.endswith("README.md") else "hf_search"
            try:
                resp = traced_request(
                    self.session.get, "huggingface", operation, "GET", 1, url,
                    params=params, headers={"Accept": "application/json, text/plain, */*",
                                            "User-Agent": "CS3602-CiteScout/0.3"},
                    timeout=min(8.0, max(1.0, remaining)), allow_redirects=True,
                )
            except requests.RequestException as exc:
                self.tried.append(endpoint)
                self.error = type(exc).__name__
                continue
            if resp.status_code == 200:
                self.active = endpoint
                return resp
            if resp.status_code in (401, 403, 404):
                self.active = endpoint
                return None
            if resp.status_code == 429:
                raise _Stop("rate_limited", "hf_quota")
            self.tried.append(endpoint)
            self.error = f"http_{resp.status_code}"
            if resp.status_code < 500:
                break
        raise _Stop("unavailable", self.error or "network_error")


def _hf_url(kind: str, ident: str) -> str:
    prefix = "" if kind == "models" else f"{kind}/"
    return f"https://huggingface.co/{prefix}{ident}"


def _readme_path(kind: str, ident: str) -> str:
    prefix = "" if kind == "models" else f"{kind}/"
    return f"/{prefix}{ident}/raw/main/README.md"


def _valid_hf_id(ident: str) -> bool:
    return bool(re.fullmatch(r"[\w.-]+(?:/[\w.-]+)?", ident or ""))


def _hf_tags(row: dict) -> list[str]:
    return [str(t) for t in (row.get("tags") or []) if isinstance(t, str)]


def _base_models(tags: list[str]) -> list[str]:
    bases = []
    for tag in tags:
        if tag.startswith("base_model:"):
            base = tag.split(":", 2)[-1].strip()
            base = base.removeprefix("finetune:").removeprefix("adapter:").removeprefix("quantized:")
            if base and base not in bases:
                bases.append(base)
    return bases


def _readme_identity(text: str, work, known_ids: set[str]) -> tuple[str, str]:
    """Return (matched_by, excerpt) when a model card clearly references the work."""
    ids = _identifiers(work)
    matched = _identity_match(text, work)
    # Avoid loose short-name false positives (e.g. SciEval-NLOS); require an
    # identifier, title, DOI, or an explicit link to an already matched asset.
    if matched == "short_name":
        matched = ""
    if not matched:
        lowered = text.lower()
        for ident in known_ids:
            if ident.lower() in lowered:
                matched = "linked_asset"
                break
    if not matched:
        return "", ""
    return matched, _excerpt(text, work)


def _hf_asset(kind: str, row: dict, *, relation: str, matched_by: str, quote: str,
              base_models: list[str] | None = None) -> dict | None:
    ident = str(row.get("id") or "")
    if not _valid_hf_id(ident):
        return None
    downloads = row.get("downloads")
    likes = row.get("likes")
    return {
        "kind": kind,
        "id": ident,
        "url": _hf_url(kind, ident),
        "author": str(row.get("author") or ident.split("/", 1)[0]),
        "downloads": downloads if isinstance(downloads, int) else None,
        "likes": likes if isinstance(likes, int) else None,
        "relation": relation,
        "matched_by": matched_by,
        "base_models": base_models or [],
        "quote": quote[:320],
    }


def _hf_rank(kind: str, item: dict) -> tuple:
    if kind == "spaces":
        return (item.get("likes") or 0, item.get("downloads") or 0, item["id"])
    return (item.get("downloads") or 0, item.get("likes") or 0, item["id"])


def investigate_hf_impact(work, *, enabled: bool = True, endpoint: str | None = None,
                          time_budget: float = 28.0) -> dict:
    result = dict(status="not_checked", reason="", checked_at=None, endpoint="", note=HF_NOTE,
                  queries=[], readmes_checked=0, readme_errors=0, assets_total=0, assets=[],
                  summary=dict(models=0, datasets=0, spaces=0, downloads=0, likes=0, derivatives=0))
    if not enabled:
        result["reason"] = "disabled"
        return result
    ids = _identifiers(work)
    title = str(getattr(work, "title", "") or "").strip()
    short = _short_name(title)
    if not ids["arxiv"] and not ids["doi"] and not title:
        result["reason"] = "insufficient_identity"
        return result
    result["checked_at"] = _now()
    deadline = time.monotonic() + time_budget
    store: dict[tuple[str, str], dict] = {}
    queries: list[str] = []
    known_models: set[str] = set()
    seen_readme: set[tuple[str, str]] = set()
    incomplete = False

    def record(kind: str, row: dict, **fields) -> None:
        asset = _hf_asset(kind, row, **fields)
        if asset and (kind, asset["id"]) not in store:
            store[(kind, asset["id"])] = asset

    try:
        with requests.Session() as session:
            client = _HFClient(session, deadline, endpoint)
            # 1) Exact arXiv tag search (models and datasets).
            if ids["arxiv"]:
                for kind in ("models", "datasets"):
                    data = client.get_json(f"/api/{kind}", {
                        "filter": f"arxiv:{ids['arxiv']}", "limit": 20,
                        "sort": "downloads", "direction": -1,
                    })
                    queries.append(f"{kind}:filter=arxiv:{ids['arxiv']}")
                    rows = data if isinstance(data, list) else []
                    for row in rows:
                        tags = _hf_tags(row)
                        if f"arxiv:{ids['arxiv']}" not in tags:
                            continue
                        bases = _base_models(tags)
                        relation = "derivative" if bases else ("demo" if kind == "spaces" else "asset")
                        record(kind, row, relation=relation, matched_by="arxiv_tag",
                               quote=f"arxiv:{ids['arxiv']}", base_models=bases)
                        if kind == "models" and not bases:
                            known_models.add(str(row.get("id") or ""))
            # 2) Models explicitly derived from a matched base model.
            bases = sorted(
                (a for (k, _), a in store.items() if k == "models" and a["relation"] == "asset"),
                key=lambda a: a.get("downloads") or 0, reverse=True,
            )[:2]
            for base in bases:
                data = client.get_json("/api/models", {
                    "filter": f"base_model:{base['id']}", "limit": 12,
                    "sort": "downloads", "direction": -1,
                })
                queries.append(f"models:filter=base_model:{base['id']}")
                for row in data if isinstance(data, list) else []:
                    tags = _hf_tags(row)
                    if f"base_model:{base['id']}" not in tags and f"base_model:finetune:{base['id']}" not in tags:
                        continue
                    record("models", row, relation="derivative", matched_by="base_model",
                           quote=f"base_model:{base['id']}", base_models=_base_models(tags))
            # 3) Name search with README verification catches assets lacking tags.
            search_term = short or " ".join(_words(title)[:8])
            if len(search_term) >= 3:
                checks = [("models", 6, "downloads"), ("datasets", 5, "downloads"), ("spaces", 6, "likes")]
                for kind, limit, sort in checks:
                    data = client.get_json(f"/api/{kind}", {
                        "search": search_term, "limit": limit, "sort": sort, "direction": -1,
                    })
                    queries.append(f"{kind}:search={search_term}")
                    for row in data if isinstance(data, list) else []:
                        ident = str(row.get("id") or "")
                        if not _valid_hf_id(ident) or (kind, ident) in store:
                            continue
                        tags = _hf_tags(row)
                        linked = [m for m in _base_models(tags) if m in known_models]
                        linked += [m for m in known_models if m.lower() in ident.lower()]
                        if kind == "models" and linked:
                            record("models", row, relation="derivative", matched_by="base_model",
                                   quote=f"base_model:{linked[0]}", base_models=_base_models(tags))
                            continue
                        if (kind, ident) in seen_readme:
                            continue
                        seen_readme.add((kind, ident))
                        result["readmes_checked"] += 1
                        try:
                            text = client.get_text(_readme_path(kind, ident))
                        except _Stop:
                            raise
                        except Exception:
                            text = None
                        if text is None:
                            result["readme_errors"] += 1
                            continue
                        matched_by, quote = _readme_identity(text, work, known_models)
                        if not matched_by:
                            continue
                        lowered = _norm(text)
                        derivative = kind == "models" and bool(re.search(
                            r"fine[- ]?tun|finetun|deriv|based on|lora|adapter|extend|port|convert", lowered))
                        relation = "derivative" if derivative else ("demo" if kind == "spaces" else "mention")
                        record(kind, row, relation=relation, matched_by=matched_by,
                               quote=quote or "README 包含目标论文标识或链接", base_models=linked)
            result["endpoint"] = client.active or ""
    except _Stop as exc:
        result.update(status=exc.status, reason=exc.reason)
        incomplete = True
    except (requests.RequestException, ValueError, KeyError, TypeError, AttributeError) as exc:
        result.update(status="unavailable", reason=type(exc).__name__)

    all_assets = list(store.values())
    for kind in ("models", "datasets", "spaces"):
        kind_items = sorted((a for a in all_assets if a["kind"] == kind), key=lambda a: _hf_rank(kind, a), reverse=True)
        result["assets"].extend(kind_items)
        summary = result["summary"]
        summary[kind] = len(kind_items)
        summary["downloads"] += sum(a.get("downloads") or 0 for a in kind_items)
        summary["likes"] += sum(a.get("likes") or 0 for a in kind_items)
        summary["derivatives"] += sum(1 for a in kind_items if a["relation"] == "derivative")
    result["assets_total"] = len(all_assets)
    result["queries"] = queries
    if not incomplete:
        result["status"] = "matched" if all_assets else "no_match"
        result["reason"] = "bounded_search"
    elif result["status"] == "partial" and all_assets:
        result["reason"] = "time_budget_partial"
    return result


def _hn_get(session: requests.Session, query: str, tags: str, deadline: float) -> dict:
    last_error = "network_error"
    for attempt in range(3):
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise _Stop("partial", "time_budget")
        try:
            resp = traced_request(
                session.get, "hackernews", "community_search", "GET", attempt + 1, HN_API,
                params={"query": query, "tags": tags, "hitsPerPage": 10},
                headers={"User-Agent": "CS3602-CiteScout/0.3"},
                timeout=min(6.0, max(1.0, remaining)),
            )
        except requests.RequestException as exc:
            last_error = type(exc).__name__
            if attempt < 2:
                time.sleep(min(1.0 + attempt, max(0.1, deadline - time.monotonic() - 0.2)))
                continue
            raise _Stop("unavailable", last_error)
        if resp.status_code == 429:
            raise _Stop("rate_limited", "hn_quota")
        if resp.status_code != 200:
            last_error = f"http_{resp.status_code}"
            if resp.status_code >= 500 and attempt < 2:
                time.sleep(min(1.0 + attempt, max(0.1, deadline - time.monotonic() - 0.2)))
                continue
            raise _Stop("unavailable", last_error)
        try:
            return resp.json()
        except ValueError:
            raise _Stop("unavailable", "invalid_json")
    raise _Stop("unavailable", last_error)


def investigate_hn_impact(work, *, enabled: bool = True, time_budget: float = 20.0) -> dict:
    result = dict(status="not_checked", reason="", checked_at=None, note=HN_NOTE,
                  queries=[], checked=0, stories=[], comments=[],
                  summary=dict(stories=0, comments=0, points=0, story_comments=0))
    if not enabled:
        result["reason"] = "disabled"
        return result
    title = str(getattr(work, "title", "") or "").strip()
    ids = _identifiers(work)
    short = _short_name(title)
    if not ids["arxiv"] and not ids["doi"] and not title:
        result["reason"] = "insufficient_identity"
        return result
    queries: list[str] = []
    if ids["arxiv"]:
        queries.append(f'"{ids["arxiv"]}"')
    if short:
        queries.append(f'"{short}"')
    if not queries and title:
        queries.append('"' + " ".join(_words(title)[:8]) + '"')
    result["checked_at"] = _now()
    deadline = time.monotonic() + time_budget
    stories: dict[str, dict] = {}
    comments: dict[str, dict] = {}
    incomplete = False
    try:
        with requests.Session() as session:
            for query in list(dict.fromkeys(queries))[:2]:
                for tags in ("story", "comment"):
                    data = _hn_get(session, query, tags, deadline)
                    result["queries"].append(f"hn:{tags}:{query}")
                    for hit in data.get("hits") or []:
                        oid = str(hit.get("objectID") or "")
                        if not oid.isdigit():
                            continue
                        result["checked"] += 1
                        if tags == "story":
                            searchable = " ".join(str(hit.get(k) or "") for k in ("title", "url", "story_text"))
                            matched_by = _identity_match(searchable, work)
                            if not matched_by:
                                continue
                            stories[oid] = {
                                "id": oid,
                                "title": str(hit.get("title") or ""),
                                "url": str(hit.get("url") or f"https://news.ycombinator.com/item?id={oid}"),
                                "hn_url": f"https://news.ycombinator.com/item?id={oid}",
                                "points": int(hit.get("points") or 0),
                                "num_comments": int(hit.get("num_comments") or 0),
                                "created_at": str(hit.get("created_at") or ""),
                                "matched_by": matched_by,
                                "quote": _excerpt(searchable, work),
                            }
                        else:
                            text = str(hit.get("comment_text") or "")
                            matched_by = _identity_match(text, work)
                            if not matched_by:
                                continue
                            story_id = str(hit.get("story_id") or "")
                            comments[oid] = {
                                "id": oid,
                                "story_title": str(hit.get("story_title") or ""),
                                "story_id": story_id,
                                "hn_url": f"https://news.ycombinator.com/item?id={oid}",
                                "created_at": str(hit.get("created_at") or ""),
                                "matched_by": matched_by,
                                "quote": _excerpt(text, work, 260),
                            }
    except _Stop as exc:
        result.update(status=exc.status, reason=exc.reason)
        incomplete = True
    except (requests.RequestException, ValueError, KeyError, TypeError, AttributeError) as exc:
        result.update(status="unavailable", reason=type(exc).__name__)

    ordered_stories = sorted(stories.values(), key=lambda x: (x["points"], x["num_comments"]), reverse=True)
    ordered_comments = sorted(comments.values(), key=lambda x: x["created_at"], reverse=True)
    result["summary"] = dict(
        stories=len(ordered_stories),
        comments=len(ordered_comments),
        points=sum(x["points"] for x in ordered_stories),
        story_comments=sum(x["num_comments"] for x in ordered_stories),
    )
    result["stories"] = ordered_stories[:8]
    result["comments"] = ordered_comments[:8]
    if not incomplete:
        result["status"] = "matched" if (stories or comments) else "no_match"
        result["reason"] = "bounded_search"
    return result


def investigate_industry_impact(work, openalex, *, enabled: bool = True, limit: int = 200) -> dict:
    result = dict(status="not_checked", reason="", checked_at=None, note=INDUSTRY_NOTE,
                  work_id="", citing_total=0, citing_checked=0, company_papers=0,
                  company_share=0.0, companies=[], examples=[])
    if not enabled:
        result["reason"] = "disabled"
        return result
    if openalex is None:
        result["reason"] = "openalex_unavailable"
        return result
    result["checked_at"] = _now()
    try:
        oa_work = openalex.find_work(str(getattr(work, "title", "") or ""), str(getattr(work, "doi", "") or ""))
        if not oa_work or not oa_work.get("paper_id"):
            result.update(status="no_match", reason="work_not_found")
            return result
        result["work_id"] = oa_work["paper_id"]
        rows, total = openalex.citing_works_with_institutions(oa_work["paper_id"], limit=limit)
    except Exception as exc:
        status = getattr(exc, "status", None)
        if status == 429:
            result.update(status="rate_limited", reason="openalex_quota")
        else:
            result.update(status="unavailable", reason=type(exc).__name__)
        return result
    if not isinstance(rows, list):
        result.update(status="unavailable", reason="invalid_response")
        return result
    counts: dict[str, int] = {}
    examples = []
    company_papers = 0
    for raw in rows:
        companies = set()
        for authorship in raw.get("authorships") or []:
            for inst in authorship.get("institutions") or []:
                name = str(inst.get("display_name") or "").strip()
                if name and str(inst.get("type") or "").lower() in INDUSTRY_TYPES:
                    companies.add(name)
        if not companies:
            continue
        company_papers += 1
        for name in companies:
            counts[name] = counts.get(name, 0) + 1
        if len(examples) < 5:
            raw_id = str(raw.get("id") or "").rsplit("/", 1)[-1]
            examples.append({
                "paper_id": raw_id,
                "title": str(raw.get("display_name") or raw.get("title") or ""),
                "year": raw.get("publication_year"),
                "companies": sorted(companies),
                "url": f"https://openalex.org/{raw_id}" if raw_id else "",
            })
    checked = len(rows)
    result.update(
        status="matched" if company_papers else "no_match",
        reason="bounded_top_by_citations" if total > checked else "all_available",
        citing_total=total,
        citing_checked=checked,
        company_papers=company_papers,
        company_share=round(company_papers / checked, 4) if checked else 0.0,
        companies=[{"name": name, "papers": n} for name, n in sorted(counts.items(), key=lambda x: (-x[1], x[0]))[:12]],
        examples=examples,
    )
    return result


def investigate_external_impact(work, openalex, *, enabled: bool = True, hf_endpoint: str | None = None) -> dict:
    """Collect the three non-citation impact dimensions for one representative work."""
    return {
        "enabled": bool(enabled),
        "checked_at": _now(),
        "huggingface": investigate_hf_impact(work, enabled=enabled, endpoint=hf_endpoint),
        "community": investigate_hn_impact(work, enabled=enabled),
        "industry": investigate_industry_impact(work, openalex, enabled=enabled),
    }
