from __future__ import annotations

from typing import Any

from backend.providers import OpenAlex, ProviderError, SemanticScholar
from backend.schemas import ScholarInput
from backend.services.institutions import InstitutionResolver
from backend.services.registry import Registry
from backend.utils import norm_key


def _id_key(value: str | None, kind: str) -> str:
    key = (value or "").strip().lower().rstrip("/")
    host = "orcid.org" if kind == "orcid" else "openalex.org"
    for prefix in (f"https://{host}/", f"http://{host}/", f"https://www.{host}/", f"http://www.{host}/"):
        if key.startswith(prefix):
            return key[len(prefix):]
    return key.removeprefix("orcid:").strip() if kind == "orcid" else key


def _entry_candidate(entry: dict) -> dict[str, Any]:
    return {
        "source": "faculty_registry",
        "author_id": entry.get("id", ""),
        "name": entry.get("name", ""),
        "english_name": entry.get("english_name", ""),
        "institutions": [entry.get("institution")] if entry.get("institution") else [],
        "orcid": entry.get("orcid", ""),
        "openalex_id": entry.get("openalex_id", ""),
        "homepage": entry.get("homepage", ""),
    }


def resolve_scholar(
    scholar: ScholarInput,
    registry: Registry,
    s2: SemanticScholar,
    openalex: OpenAlex,
) -> dict[str, Any]:
    resolver = InstitutionResolver()
    target_inst = resolver.resolve(scholar.institution)
    registry_result = registry.inspect(scholar)
    if registry_result["status"] == "resolved" and registry_result.get("entry"):
        entry = registry_result["entry"]
        return {
            "status": "resolved",
            "confidence": 1.0,
            "method": "faculty_registry",
            "entry": entry,
            "candidates": [],
            "institution": target_inst,
            "evidence": [
                *registry_result.get("evidence", []),
                f"机构输入：{scholar.institution or '未提供'}；归一化：{target_inst['canonical'] or '未识别'}（{target_inst['method']}，{target_inst['score']}）",
                f"机构：{entry.get('institution')}",
                f"主页：{entry.get('homepage')}",
            ],
        }
    if registry_result["status"] == "needs_review":
        candidates = [_entry_candidate(e) for e in registry_result.get("candidates", [])]
        return {
            "status": "needs_review",
            "confidence": 0.0,
            "method": "faculty_registry_conflict",
            "entry": None,
            "candidates": candidates,
            "institution": target_inst,
            "evidence": [
                f"机构输入：{scholar.institution or '未提供'}；归一化：{target_inst['canonical'] or '未识别'}（{target_inst['method']}，{target_inst['score']}）",
                *registry_result.get("evidence", []),
                *[f"冲突：{c}" for c in registry_result.get("conflicts", [])],
                "已保留候选并标记 needs_review，未自动确认。",
            ],
        }

    candidates: list[dict[str, Any]] = []
    errors: list[str] = []
    seen: set[tuple[str, str]] = set()
    search_names: list[str] = []
    for value in [scholar.name, *scholar.aliases]:
        q = (value or "").strip()
        if q and q not in search_names:
            search_names.append(q)

    def add_candidate(candidate: dict[str, Any]) -> None:
        key = (str(candidate.get("source", "")), str(candidate.get("author_id", "")))
        if key in seen:
            return
        seen.add(key)
        candidates.append(candidate)

    for query in search_names:
        try:
            for c in openalex.search_authors(query, limit=8):
                add_candidate({"source": "openalex", **c})
        except ProviderError as exc:
            errors.append(str(exc))
        try:
            for c in s2.author_search(query, limit=8):
                add_candidate(
                    {
                        "source": "semanticscholar",
                        "author_id": c.get("authorId", ""),
                        "name": c.get("name", ""),
                        "works_count": c.get("paperCount"),
                        "cited_by_count": c.get("citationCount"),
                        "institutions": c.get("affiliations") or [],
                        "orcid": (c.get("externalIds") or {}).get("ORCID") or "",
                    }
                )
        except ProviderError as exc:
            errors.append(str(exc))

    if not candidates:
        return {
            "status": "unresolved",
            "confidence": 0.0,
            "method": "none",
            "entry": None,
            "candidates": [],
            "institution": target_inst,
            "evidence": [
                f"机构输入：{scholar.institution or '未提供'}；归一化：{target_inst['canonical'] or '未识别'}（{target_inst['method']}，{target_inst['score']}）",
                *errors,
            ],
        }

    target_names = {norm_key(n) for n in [scholar.name, *scholar.aliases]} - {""}
    required_ids = {kind: _id_key(value, kind) for kind, value in (
        ("orcid", scholar.orcid), ("openalex_id", scholar.openalex_id)
    ) if value.strip()}

    def score(c: dict) -> tuple:
        ids = {"orcid": c.get("orcid"), "openalex_id": c.get("author_id") if c["source"] == "openalex" else None}
        ids_ok = all(key and key == _id_key(ids[kind], kind) for kind, key in required_ids.items())
        name_ok = norm_key(c.get("name")) in target_names
        inst_score = 0.0
        if target_inst["canonical"]:
            inst_score = max((resolver.match_score(target_inst, inst) for inst in c.get("institutions") or []), default=0.0)
        return (ids_ok and name_ok, inst_score, c.get("cited_by_count") or 0)

    scored = sorted(((score(c), c) for c in candidates), key=lambda row: row[0], reverse=True)
    ranked = [c for _, c in scored]
    (matches, inst_score, _), best = scored[0]
    if not matches:
        decision = "无单一候选可同时核实姓名/别名与所提供的标识：" + ("、".join(required_ids) or "未提供标识")
    elif scholar.institution.strip() and inst_score < 0.72:
        decision = "候选机构不符或缺少足够的机构证据。"
    elif len(scored) > 1 and scored[0][0][:2] == scored[1][0][:2]:
        decision = "多名候选的身份依据并列，引用量不参与确认。"
    else:
        decision = ""
    confident = not decision
    return {
        "status": "resolved" if confident else "needs_review",
        "confidence": 0.7 if confident else 0.35,
        "method": best.get("source", ""),
        "entry": None,
        "candidates": ranked,
        "confirmed_candidate": best if confident else None,
        "institution": target_inst,
        "evidence": [
            f"机构输入：{scholar.institution or '未提供'}；归一化：{target_inst['canonical'] or '未识别'}（{target_inst['method']}，{target_inst['score']}）",
            f"候选数：{len(ranked)}",
            f"首选：{best.get('name')}（{best.get('source')}），机构 {best.get('institutions')}，机构匹配分 {inst_score:.2f}",
            decision or "已确认唯一符合输入线索的候选。",
            *errors,
        ],
    }
