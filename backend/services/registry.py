from __future__ import annotations

from pathlib import Path

from backend.config import settings
from backend.schemas import ScholarInput
from backend.services.institutions import InstitutionResolver
from backend.utils import norm_key, read_json


class Registry:
    def __init__(self, path: Path | None = None):
        self.path = path or (settings.integration_dir / "faculty_registry.json")
        self.entries: list[dict] = read_json(self.path, []) or []
        self.institutions = InstitutionResolver()

    def match(self, scholar: ScholarInput) -> dict | None:
        wanted = {norm_key(scholar.name)}
        wanted.update(norm_key(a) for a in scholar.aliases if a)
        if scholar.orcid:
            wanted.add(norm_key(scholar.orcid))
        matches: list[dict] = []
        for entry in self.entries:
            names = {
                norm_key(entry.get("name", "")),
                norm_key(entry.get("english_name", "")),
            }
            names.update(norm_key(a) for a in entry.get("aliases", []))
            if entry.get("orcid"):
                names.add(norm_key(entry["orcid"]))
            if wanted & names:
                matches.append(entry)
        if not matches:
            return None
        if not scholar.institution:
            return matches[0]
        target = self.institutions.resolve(scholar.institution)
        if not target["canonical"]:
            return matches[0]
        best = max(
            matches,
            key=lambda entry: self.institutions.match_score(target, entry.get("institution", "")),
        )
        best_score = self.institutions.match_score(target, best.get("institution", ""))
        return best if best_score >= 0.55 else None

    def seed_papers(self, entry: dict) -> list[dict]:
        rel = entry.get("seed_papers", "")
        if not rel:
            return []
        path = settings.root / rel
        data = read_json(path, {}) or {}
        return data.get("papers", []) or []

    def get(self, entry_id: str) -> dict | None:
        for entry in self.entries:
            if entry.get("id") == entry_id:
                return entry
        return None
