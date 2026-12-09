from __future__ import annotations

import re

from backend.providers.http import HttpClient


class ACLAnthology:
    BASE = "https://aclanthology.org"

    def __init__(self, http: HttpClient | None = None):
        self.http = http or HttpClient()

    @staticmethod
    def normalize_id(acl_id: str) -> str:
        acl_id = (acl_id or "").strip().strip("/")
        acl_id = re.sub(r"\.(pdf|bib)$", "", acl_id)
        return acl_id

    def landing_url(self, acl_id: str) -> str:
        return f"{self.BASE}/{self.normalize_id(acl_id)}/"

    def pdf_url(self, acl_id: str) -> str:
        return f"{self.BASE}/{self.normalize_id(acl_id)}.pdf"

    def exists(self, acl_id: str) -> bool:
        try:
            self.http.get_text(self.landing_url(acl_id), source="acl")
            return True
        except Exception:
            return False
