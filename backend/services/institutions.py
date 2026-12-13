from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path

from backend.config import settings


def normalize_name(value: str) -> str:
    text = unicodedata.normalize("NFKC", value or "").lower()
    return re.sub(r"[\s\-_,，。.;；:：/\\()（）\[\]【】]+", "", text)


def _bigrams(text: str) -> set[str]:
    if not text:
        return set()
    if len(text) <= 2:
        return {text}
    return {text[i:i + 2] for i in range(len(text) - 1)}


def jaccard(a: str, b: str) -> float:
    left, right = _bigrams(a), _bigrams(b)
    if not left or not right:
        return 0.0
    return len(left & right) / len(left | right)


class InstitutionResolver:
    def __init__(self, path: Path | None = None):
        self.path = path or (settings.integration_dir / "institution_aliases.json")
        self.entries: dict[str, dict] = {}
        self.alias_map: dict[str, str] = {}
        self._load()

    def _load(self) -> None:
        try:
            raw = json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            raw = {}
        for canonical, meta in raw.items():
            aliases = [canonical, *(meta.get("aliases") or [])]
            self.entries[canonical] = {"aliases": aliases}
            for alias in aliases:
                key = normalize_name(alias)
                if key:
                    self.alias_map.setdefault(key, canonical)

    def resolve(self, value: str) -> dict:
        raw = (value or "").strip()
        key = normalize_name(raw)
        if not key:
            return {
                "input": raw,
                "canonical": "",
                "score": 0.0,
                "method": "empty",
                "needs_review": False,
            }
        if key in self.alias_map:
            return {
                "input": raw,
                "canonical": self.alias_map[key],
                "score": 1.0,
                "method": "alias",
                "needs_review": False,
            }
        best_canonical = ""
        best_score = 0.0
        for canonical, meta in self.entries.items():
            for alias in meta["aliases"]:
                score = jaccard(key, normalize_name(alias))
                if score > best_score:
                    best_score = score
                    best_canonical = canonical
        if best_score >= 0.72:
            return {
                "input": raw,
                "canonical": best_canonical,
                "score": round(best_score, 3),
                "method": "fuzzy",
                "needs_review": False,
            }
        if best_score >= 0.55:
            return {
                "input": raw,
                "canonical": best_canonical,
                "score": round(best_score, 3),
                "method": "fuzzy_low",
                "needs_review": True,
            }
        return {
            "input": raw,
            "canonical": raw,
            "score": round(best_score, 3),
            "method": "unmatched",
            "needs_review": True,
        }

    def match_score(self, target: dict | str, candidate: str) -> float:
        resolved_target = target if isinstance(target, dict) else self.resolve(target)
        resolved_candidate = self.resolve(candidate)
        target_canonical = resolved_target.get("canonical", "")
        candidate_canonical = resolved_candidate.get("canonical", "")
        if target_canonical and target_canonical == candidate_canonical:
            return 1.0
        return max(
            jaccard(normalize_name(resolved_target.get("input", "")), normalize_name(candidate)),
            jaccard(normalize_name(target_canonical), normalize_name(candidate_canonical)),
        )
