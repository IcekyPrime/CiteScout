from __future__ import annotations

from pathlib import Path

from backend.config import settings
from backend.schemas import ScholarInput
from backend.utils import norm_key, read_json


class Registry:
    def __init__(self, path: Path | None = None):
        self.path = path or (settings.integration_dir / "faculty_registry.json")
        self.entries: list[dict] = read_json(self.path, []) or []

    def match(self, scholar: ScholarInput) -> dict | None:
        wanted = {norm_key(scholar.name)}
        wanted.update(norm_key(a) for a in scholar.aliases if a)
        if scholar.orcid:
            wanted.add(norm_key(scholar.orcid))
        for entry in self.entries:
            names = {
                norm_key(entry.get("name", "")),
                norm_key(entry.get("english_name", "")),
            }
            names.update(norm_key(a) for a in entry.get("aliases", []))
            if entry.get("orcid"):
                names.add(norm_key(entry["orcid"]))
            if wanted & names:
                return entry
        return None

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
