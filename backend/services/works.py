from __future__ import annotations

import re
import time
from typing import Any

from backend.providers import ProviderError, SemanticScholar
from backend.schemas import AuthorRole, RepresentativeWork, ResearchRequest
from backend.utils import norm_key, short_hash, similarity

VENUE_TIERS = {
    "ACL": 4,
    "EMNLP": 4,
    "NAACL": 4,
    "COLING": 3,
    "NEURIPS": 4,
    "ICML": 4,
    "ICLR": 4,
    "AAAI": 4,
    "CVPR": 4,
    "TASLP": 4,
    "TPAMI": 4,
    "TACL": 4,
    "SCIS": 3,
    "TAFFC": 3,
    "INTERSPEECH": 3,
    "ICASSP": 3,
    "ASRU": 3,
    "SLT": 3,
    "ACM MM": 3,
}

STOPWORDS = {
    "and", "of", "for", "the", "in", "on", "with", "to", "a", "an",
    "speech", "language", "processing", "systems", "system", "models", "model",
}


def venue_tier(venue: str) -> int:
    v = (venue or "").upper()
    for key, tier in VENUE_TIERS.items():
        if key in v:
            return tier
    return 1


_VENUE_PDF_PAGE = re.compile(
    rf"(?:{'|'.join(map(re.escape, VENUE_TIERS))})\s+(?:19|20)[0-9]{{2}}\s+PDF\s+p\.\s*[1-9][0-9]*",
    re.IGNORECASE | re.ASCII,
)
_ACL_PAPER_URL = re.compile(
    r"https://aclanthology\.org/(?:[0-9]{4}\.[a-z0-9-]+\.[1-9][0-9]*|[A-Z][0-9]{2}-[0-9]{4})"
    r"(?:/|\.pdf(?:#page=[1-9][0-9]*)?)?", re.ASCII,
)


def _explicit_corresponding(paper: dict | None, names: set[str]) -> tuple[bool, str]:
    """只有明确指明目标学者且附带正式版本来源时才认定为通讯作者。"""
    if not paper:
        return False, ""
    values = paper.get("corresponding_authors") or []
    if isinstance(values, str):
        values = [values]
    matched = [v for v in values if v and norm_key(v) in names]
    if not matched:
        if paper.get("is_corresponding_author") is True:
            return False, " 论文数据仅有布尔通讯作者标记，未指明对应作者与正式版本来源，按未核实处理。"
        return False, ""
    source = paper.get("corresponding_author_source") or paper.get("corresponding_author_evidence")
    source = source.strip() if isinstance(source, str) else ""
    if not source:
        return False, " 论文数据列出通讯作者但缺少正式版本来源，按未核实处理。"
    if not (_VENUE_PDF_PAGE.fullmatch(source) or _ACL_PAPER_URL.fullmatch(source)):
        return False, " 论文数据列出通讯作者但无可追溯的正式版本引文，按未核实处理。"
    return True, f" 论文数据标注通讯作者（来源：{source}）。"


def compute_role(authors: list[str], names: set[str], paper: dict | None = None) -> AuthorRole:
    normalized = [norm_key(a) for a in authors]
    idx = None
    for i, a in enumerate(normalized):
        if a in names:
            idx = i
            break
    if idx is None:
        return AuthorRole(
            author_position=None,
            total_authors=len(authors),
            role_tier="unverified",
            author_role_evidence="未在作者列表中匹配到目标学者，角色分档为署名待核，需人工核验。",
        )
    pos = idx + 1
    explicit_corresponding, corresponding_note = _explicit_corresponding(paper, names)
    if idx == 0:
        role_tier = "core_first"
        role_note = "第一作者，角色分档为核心代表作（第一作者）。"
    elif explicit_corresponding:
        role_tier = "corresponding"
        role_note = "论文数据明确标注通讯作者，角色分档为通讯代表作。"
    else:
        role_tier = "participant"
        role_note = "未取得正式版本通讯作者标注，角色分档为参与论文，通讯作者未核实。"
    source = (paper or {}).get("source_url") or "X-LANCE 官方论文数据"
    evidence = (
        f"作者列表第 {pos} 位，共 {len(authors)} 位；来源：{source}。{role_note}{corresponding_note}"
    )
    if idx == len(authors) - 1 and len(authors) > 1:
        evidence += " 该文为末位作者；末位署名本身不能证明通讯作者或课题主导身份，需以正式版本标注为准。"
    return AuthorRole(
        author_position=pos,
        total_authors=len(authors),
        is_first_author=(idx == 0),
        is_corresponding_author=True if explicit_corresponding else None,
        is_co_first_author=None,
        role_tier=role_tier,
        author_role_evidence=evidence,
    )


def direction_relevance(title: str, abstract: str, interests: list[str]) -> float:
    words = set()
    for item in interests:
        for w in re.split(r"[^A-Za-z]+", item.lower()):
            if len(w) > 2 and w not in STOPWORDS:
                words.add(w)
    if not words:
        return 0.0
    text = (title + " " + abstract).lower()
    hits = sum(1 for w in words if w in text)
    return round(hits / len(words), 3)


def paper_kind(title: str) -> str:
    t = (title or "").lower()
    if "survey" in t or "review" in t:
        return "survey"
    if "benchmark" in t or "dataset" in t or "evaluation" in t:
        return "benchmark"
    return "method"


def _pre_score(paper: dict, role: AuthorRole) -> float:
    tier = venue_tier(paper.get("venue", ""))
    role_score = 1.0 if role.is_first_author else (1.0 if role.author_position == role.total_authors else 0.6)
    year = paper.get("year") or 2010
    recency = max(0, min(year - 2010, 16)) * 0.08
    return tier * 2 + role_score * 3 + recency


def select_representative_works(
    entry: dict,
    request: ResearchRequest,
    s2: SemanticScholar,
) -> tuple[list[RepresentativeWork], list[str]]:
    english_name = entry.get("english_name", "")
    names = {norm_key(english_name)}
    names.update(norm_key(a) for a in entry.get("aliases", []))
    names.discard("")
    interests = entry.get("research_interests", [])

    seed = entry.get("_seed_papers", [])
    pool = []
    for p in seed:
        year = p.get("year")
        if not year or year < request.scope.year_from or year > request.scope.year_to:
            continue
        authors = p.get("authors", [])
        if not any(norm_key(a) in names for a in authors):
            continue
        role = compute_role(authors, names, p)
        score = _pre_score(p, role)
        pool.append((score, p, role))

    if not pool:
        return [], ["官方种子数据中没有匹配到该学者在时间范围内的论文，无法保留第一作者席位。"]

    pool.sort(key=lambda x: x[0], reverse=True)
    arxiv_pool = [item for item in pool if item[1].get("arxiv_id")]
    non_arxiv_pool = [item for item in pool if not item[1].get("arxiv_id")][:20]
    shortlist = arxiv_pool + non_arxiv_pool
    notes = [
        f"时间范围内署名论文 {len(pool)} 篇；其中 {len(arxiv_pool)} 篇有 arXiv 版本，全部纳入被引补全；"
        f"另取 {len(non_arxiv_pool)} 篇非 arXiv 论文按预筛分补全。"
    ]

    if not any(role.is_first_author for _, _, role in shortlist):
        first = next((item for item in pool if item[2].is_first_author), None)
        if first:
            shortlist.append(first)
            notes.append("按预筛分补入一篇原未进短名单的第一作者论文。")
        else:
            notes.append(f"{request.scope.year_from}–{request.scope.year_to} 年官方种子中，目标学者的署名均非首位，不保留第一作者席位。")

    # 优先用稳定标识批量补全；服务不可用时仍保留原始署名与论文标识。
    identified = []
    remaining = []
    for _, p, _ in shortlist:
        if p.get("arxiv_id"):
            lookup = f"ARXIV:{p['arxiv_id']}"
        elif p.get("source_url") and (p.get("doi") or p.get("acl_id")):
            lookup = f"DOI:{p['doi']}" if p.get("doi") else f"ACL:{p['acl_id']}"
        else:
            remaining.append(p)
            continue
        identified.append((p, lookup))
    matches = {}
    if identified:
        for attempt in range(3):
            try:
                rows = s2.batch([lookup for _, lookup in identified])
                for (p, _), raw in zip(identified, rows):
                    if raw and similarity(raw.get("title", ""), p["title"]) >= 0.6:
                        matches[id(p)] = raw
                break
            except ProviderError as exc:
                if attempt == 2:
                    notes.append(f"Semantic Scholar 批量补全失败：{exc}")
                else:
                    time.sleep(5 * (attempt + 1))

    for p in remaining:
        try:
            raw = s2.match_paper(p["title"])
            if raw and similarity(raw.get("title", ""), p["title"]) >= 0.6:
                matches[id(p)] = raw
        except ProviderError:
            continue

    works: list[RepresentativeWork] = []
    for pre_score, p, role in shortlist:
        raw = matches.get(id(p))
        citation_count = raw.get("citationCount") if raw else None
        paper_id = raw.get("paperId") if raw else f"seed:{short_hash(p['title'])}"
        abstract = (raw.get("abstract") if raw else "") or ""
        ext = (raw.get("externalIds") if raw else {}) or {}
        oa = (raw.get("openAccessPdf") if raw else {}) or {}
        rel = direction_relevance(p["title"], abstract, interests)

        reasons = []
        if citation_count is not None:
            reasons.append(f"Semantic Scholar 被引 {citation_count} 次")
        else:
            reasons.append("未取得被引数据，按会议层级与署名位置预筛")
        reasons.append(f"发表于 {p.get('venue') or '未知 venue'} {p.get('year')}")
        kind = paper_kind(p["title"])
        if kind in ("survey", "benchmark"):
            reasons.append(f"类型：{'综述' if kind == 'survey' else '基准/数据集'}（最多各保留 1 篇）")
        if p.get("arxiv_id"):
            reasons.append("提供 arXiv 全文，可核查引用语境")

        works.append(
            RepresentativeWork(
                paper_id=paper_id or f"seed:{short_hash(p['title'])}",
                title=p["title"],
                authors=p.get("authors", []),
                year=p.get("year"),
                venue=p.get("venue", ""),
                doi=ext.get("DOI", "") or p.get("doi", ""),
                arxiv_id=p.get("arxiv_id", "") or ext.get("ArXiv", ""),
                acl_id=p.get("acl_id", "") or ext.get("ACL", ""),
                citation_count=citation_count,
                abstract=abstract,
                open_access_pdf=oa.get("url", "") or "",
                source=p.get("source_url") or ("xlance_seed+semanticscholar" if raw else "xlance_seed"),
                teacher_role=role,
                selection_reasons=reasons,
                direction_relevance=rel,
                candidate_count=0,
            )
        )

    works.sort(
        key=lambda w: (
            w.citation_count if w.citation_count is not None else -1,
            venue_tier(w.venue),
            w.year or 0,
        ),
        reverse=True,
    )
    first_work = next((w for w in works if w.teacher_role.is_first_author), None)
    selected: list[RepresentativeWork] = [first_work] if first_work else []
    kind_count = {"survey": 0, "benchmark": 0}
    if first_work:
        first_work.selection_reasons.append("官方种子作者列表首位；保留一席第一作者代表作")
        first_kind = paper_kind(first_work.title)
        if first_kind in kind_count:
            kind_count[first_kind] += 1
    for w in works:
        if len(selected) >= request.scope.max_representative_works:
            break
        if w is first_work:
            continue
        kind = paper_kind(w.title)
        if kind in kind_count and kind_count[kind] >= 1:
            continue
        selected.append(w)
        if kind in kind_count:
            kind_count[kind] += 1
    selected_ids = {id(w) for w in selected}
    selected = [w for w in works if id(w) in selected_ids]
    notes.append(
        "类型平衡规则：综述与基准/数据集类论文各最多保留 1 篇，其余名额优先给方法类论文，避免代表作全部由综述或榜单占据。"
    )
    notes.append(
        "代表作排序规则：被引次数优先，其次会议/期刊层级与年份。"
    )
    return selected, notes
