from __future__ import annotations

from backend.config import settings
from backend.utils import norm_key, read_json


class Honors:
    def __init__(self) -> None:
        data = read_json(settings.data_dir / "notable_scholars.json", {}) or {}
        self.registry = {norm_key(x["name"]): x for x in data.get("scholars", [])}

    def check(self, authors: list[str]) -> tuple[list[str], list[str]]:
        matched: list[str] = []
        evidence: list[str] = []
        for author in authors:
            key = norm_key(author)
            item = self.registry.get(key)
            if not item:
                continue
            matched.append(item["name"])
            if item.get("evidence_url"):
                evidence.append(f"{item['name']}：{item.get('honor', '')}，来源 {item['evidence_url']}")
            else:
                evidence.append(f"{item['name']}：候选知名学者，但缺少可核验的头衔来源，标记为未核实")
        return matched, evidence
