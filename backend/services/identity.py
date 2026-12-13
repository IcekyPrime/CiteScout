from __future__ import annotations

from typing import Any

from backend.providers import OpenAlex, ProviderError, SemanticScholar
from backend.schemas import ScholarInput
from backend.services.institutions import InstitutionResolver
from backend.services.registry import Registry


def resolve_scholar(
    scholar: ScholarInput,
    registry: Registry,
    s2: SemanticScholar,
    openalex: OpenAlex,
) -> dict[str, Any]:
    resolver = InstitutionResolver()
    target_inst = resolver.resolve(scholar.institution)
    entry = registry.match(scholar)
    if entry:
        return {
            "status": "resolved",
            "confidence": 1.0,
            "method": "faculty_registry",
            "entry": entry,
            "candidates": [],
            "institution": target_inst,
            "evidence": [
                f"姓名匹配：{entry.get('name')} / {entry.get('english_name')}",
                f"机构输入：{scholar.institution or '未提供'}；归一化：{target_inst['canonical'] or '未识别'}（{target_inst['method']}，{target_inst['score']}）",
                f"机构：{entry.get('institution')}",
                f"主页：{entry.get('homepage')}",
            ],
        }

    candidates: list[dict[str, Any]] = []
    errors: list[str] = []
    try:
        for c in openalex.search_authors(scholar.name, limit=8):
            candidates.append({"source": "openalex", **c})
    except ProviderError as exc:
        errors.append(str(exc))
    try:
        for c in s2.author_search(scholar.name, limit=8):
            candidates.append(
                {
                    "source": "semanticscholar",
                    "author_id": c.get("authorId", ""),
                    "name": c.get("name", ""),
                    "works_count": c.get("paperCount"),
                    "cited_by_count": c.get("citationCount"),
                    "institutions": c.get("affiliations") or [],
                    "orcid": "",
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

    def score(c: dict) -> tuple:
        inst_score = 0.0
        if target_inst["canonical"]:
            for candidate_inst in c.get("institutions", []) or []:
                inst_score = max(inst_score, resolver.match_score(target_inst, candidate_inst))
        return (inst_score, c.get("cited_by_count") or 0)

    ranked = sorted(candidates, key=score, reverse=True)
    best = ranked[0]
    confident = len(ranked) == 1 or score(best)[0] >= 0.72
    return {
        "status": "resolved" if confident else "needs_review",
        "confidence": 0.7 if confident else 0.35,
        "method": best.get("source", ""),
        "entry": None,
        "candidates": ranked,
        "institution": target_inst,
        "evidence": [
            f"机构输入：{scholar.institution or '未提供'}；归一化：{target_inst['canonical'] or '未识别'}（{target_inst['method']}，{target_inst['score']}）",
            f"候选数：{len(ranked)}",
            f"首选：{best.get('name')}（{best.get('source')}），机构 {best.get('institutions')}，机构匹配分 {score(best)[0]:.2f}",
            *errors,
        ],
    }
