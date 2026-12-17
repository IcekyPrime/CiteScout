from __future__ import annotations

import re
from pathlib import Path

from backend.config import settings
from backend.schemas import ScholarInput
from backend.services.institutions import InstitutionResolver
from backend.utils import norm_key, read_json


def _norm_identifier(value: str | None) -> str:
    text = (value or "").strip().lower()
    text = re.sub(r"^https?://(?:www\.)?orcid\.org/", "", text)
    text = re.sub(r"^https?://(?:www\.)?openalex\.org/", "", text)
    text = re.sub(r"^orcid:", "", text)
    return norm_key(text)


def _homepage_key(value: str) -> tuple[str, str, str]:
    address = re.sub(r"^https?://", "", value.strip(), flags=re.I).split("#", 1)[0]
    location, _, query = address.partition("?")
    host, _, path = location.partition("/")
    return host.lower(), path.rstrip("/"), query


def _entry_name_keys(entry: dict) -> set[str]:
    keys = {
        norm_key(entry.get("name", "")),
        norm_key(entry.get("english_name", "")),
    }
    keys.update(norm_key(a) for a in entry.get("aliases", []) if a)
    keys.discard("")
    return keys


class Registry:
    def __init__(self, path: Path | None = None):
        self.path = path or (settings.integration_dir / "faculty_registry.json")
        self.entries: list[dict] = read_json(self.path, []) or []
        self.institutions = InstitutionResolver()

    def inspect(self, scholar: ScholarInput) -> dict:
        """对学者库做交叉核验，返回 resolved / needs_review / no_match 及候选与依据。"""
        name_keys = {norm_key(scholar.name)}
        name_keys.update(norm_key(a) for a in scholar.aliases if a)
        name_keys.discard("")
        orcid_key = _norm_identifier(scholar.orcid)
        openalex_key = _norm_identifier(scholar.openalex_id)

        name_matches = [e for e in self.entries if _entry_name_keys(e) & name_keys]
        id_matches_by_kind: dict[str, list[dict]] = {}
        if orcid_key:
            id_matches_by_kind["orcid"] = [
                e for e in self.entries if _norm_identifier(e.get("orcid")) == orcid_key
            ]
        if openalex_key:
            id_matches_by_kind["openalex_id"] = [
                e for e in self.entries if _norm_identifier(e.get("openalex_id")) == openalex_key
            ]

        target_inst = self.institutions.resolve(scholar.institution)
        evidence: list[str] = []
        conflicts: list[str] = []

        def entry_label(entry: dict) -> str:
            return f"{entry.get('name') or entry.get('english_name')} / {entry.get('english_name')}（{entry.get('id')}）"

        def institution_score(entry: dict) -> float:
            if not target_inst["canonical"]:
                return 0.0
            return self.institutions.match_score(target_inst, entry.get("institution", ""))

        def finish(status: str, entry: dict | None, candidates: list[dict], details: list[str] | None = None) -> dict:
            if status == "resolved" and entry and scholar.homepage.strip() and entry.get("homepage"):
                known = entry["homepage"]
                if _homepage_key(scholar.homepage) != _homepage_key(known):
                    conflicts.append("输入主页与库内主页不一致")
                    evidence.append(f"{entry_label(entry)}：输入主页 {scholar.homepage}；库内主页 {known}")
                    candidates = list(name_matches)
                    if entry not in candidates:
                        candidates.append(entry)
                    status, entry = "needs_review", None
            return {
                "status": status,
                "entry": entry,
                "candidates": candidates,
                "conflicts": conflicts,
                "evidence": evidence + (details or []),
            }

        # 1) 用户提供了 ORCID / OpenAlex ID：必须与姓名候选交叉验证
        provided_ids = bool(orcid_key or openalex_key)
        if provided_ids:
            id_entries: list[dict] = []
            unmatched_kinds: list[str] = []
            for kind, matched in id_matches_by_kind.items():
                if not matched:
                    unmatched_kinds.append(kind)
                    conflicts.append(f"提供的 {kind} 未在学者库中匹配到任何记录")
                    evidence.append(f"提供的 {kind}：未在学者库中匹配到记录")
                else:
                    id_entries.extend(matched)
                    for entry in matched:
                        evidence.append(
                            f"{kind} 命中：{entry_label(entry)}；{kind} 值 {orcid_key if kind == 'orcid' else openalex_key}"
                        )
            deduped_entries = list({id(e): e for e in id_entries}.values())
            id_entries = deduped_entries
            if len(id_entries) > 1:
                conflicts.append("提供的标识命中多条学者库记录，无法唯一确认")
                return finish("needs_review", None, name_matches + [e for e in id_entries if e not in name_matches])

            if unmatched_kinds:
                candidates = list(name_matches)
                for entry in id_entries:
                    if entry not in candidates:
                        candidates.append(entry)
                if candidates:
                    conflicts.append(
                        "提供的标识中存在未匹配项（" + "、".join(unmatched_kinds) + "），不能忽略未核实标识"
                    )
                    return finish("needs_review", None, candidates)
                return finish("no_match", None, [])

            if len(id_entries) == 1:
                id_entry = id_entries[0]
                primary_matches = [e for e in name_matches if norm_key(scholar.name) in _entry_name_keys(e)]
                required_matches = primary_matches or name_matches
                if required_matches and id_entry not in required_matches:
                    for entry in name_matches:
                        clue = "主姓名" if entry in primary_matches else "别名"
                        evidence.append(f"{clue}命中：{entry_label(entry)}")
                    conflicts.append(
                        f"姓名/别名线索指向 {entry_label(required_matches[0])}，但标识指向 {entry_label(id_entry)}，存在身份冲突"
                    )
                    candidates = list(name_matches)
                    if id_entry not in candidates:
                        candidates.append(id_entry)
                    return finish("needs_review", None, candidates)
                if name_matches:
                    evidence.append(f"姓名/别名一致：{entry_label(id_entry)}")
                else:
                    evidence.append(f"姓名未在学者库匹配，按可靠标识命中：{entry_label(id_entry)}")
                if target_inst["canonical"] and institution_score(id_entry) < 0.55:
                    conflicts.append(
                        f"机构输入 {scholar.institution} 与库内机构 {id_entry.get('institution')} 不一致"
                    )
                    return finish("needs_review", None, [id_entry])
                return finish("resolved", id_entry, [])
            # 所有提供的标识均未命中：若同时有姓名候选则视为冲突，不能直接按姓名确认
            if name_matches:
                for entry in name_matches:
                    evidence.append(f"姓名/别名命中：{entry_label(entry)}")
                conflicts.append("提供的可靠标识未匹配到记录，与姓名候选不能交叉验证")
                return finish("needs_review", None, list(name_matches))
            return finish("no_match", None, [])

        # 2) 仅使用姓名/别名匹配
        if not name_matches:
            return finish("no_match", None, [])

        if len(name_matches) > 1:
            if target_inst["canonical"]:
                scored = [(institution_score(e), e) for e in name_matches]
                scored.sort(key=lambda x: x[0], reverse=True)
                top_score, top_entry = scored[0]
                if top_score >= 0.72 and (len(scored) == 1 or scored[0][0] > scored[1][0]):
                    evidence.append(f"姓名/别名候选 {len(name_matches)} 个，机构匹配 {scholar.institution} 唯一指向 {entry_label(top_entry)}")
                    return finish("resolved", top_entry, [])
            for entry in name_matches:
                evidence.append(f"同名/别名候选：{entry_label(entry)}；机构：{entry.get('institution')}")
            conflicts.append(f"姓名/别名存在多个候选（{len(name_matches)} 条），无法唯一确认")
            return finish("needs_review", None, list(name_matches))

        entry = name_matches[0]
        if target_inst["canonical"] and institution_score(entry) < 0.55:
            evidence.append(f"姓名/别名命中：{entry_label(entry)}")
            conflicts.append(f"机构输入 {scholar.institution} 与库内机构 {entry.get('institution')} 不一致")
            return finish("needs_review", None, [entry])
        evidence.append(f"姓名/别名命中：{entry_label(entry)}")
        if target_inst["canonical"]:
            evidence.append(f"机构匹配：{scholar.institution} -> {target_inst['canonical']}（{target_inst['method']}，{target_inst['score']}）")
        return finish("resolved", entry, [])

    def match(self, scholar: ScholarInput) -> dict | None:
        result = self.inspect(scholar)
        if result["status"] != "resolved":
            return None
        return result["entry"]

    def seed_papers(self, entry: dict) -> list[dict]:
        rel = entry.get("seed_papers", "")
        if not rel:
            return []
        path = settings.resource_path(rel)
        data = read_json(path, {}) or {}
        return data.get("papers", []) or []

    def get(self, entry_id: str) -> dict | None:
        for entry in self.entries:
            if entry.get("id") == entry_id:
                return entry
        return None
