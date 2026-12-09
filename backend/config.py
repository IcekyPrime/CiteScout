from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

BACKEND_DIR = Path(__file__).resolve().parent
ROOT_DIR = BACKEND_DIR.parent

load_dotenv(ROOT_DIR / ".env")


class Settings:
    def __init__(self) -> None:
        self.root = ROOT_DIR
        self.backend_dir = BACKEND_DIR
        self.integration_dir = ROOT_DIR / "integration"
        self.outputs_dir = ROOT_DIR / "outputs"
        self.cache_dir = ROOT_DIR / "cache"
        self.pdf_cache_dir = self.cache_dir / "pdfs"
        self.http_cache_dir = self.cache_dir / "http"
        self.data_dir = BACKEND_DIR / "data"
        self.templates_dir = BACKEND_DIR / "templates"

        self.llm_api_key = os.getenv("LLM_API_KEY", "").strip()
        self.llm_base_url = os.getenv("LLM_BASE_URL", "https://api.deepseek.com").strip().rstrip("/")
        self.llm_model = os.getenv("LLM_MODEL", "deepseek-chat").strip()
        self.openalex_api_key = os.getenv("OPENALEX_API_KEY", "").strip()
        self.contact_email = os.getenv("CONTACT_EMAIL", "student@sjtu.edu.cn").strip()
        self.request_timeout = int(os.getenv("REQUEST_TIMEOUT", "30"))
        self.http_max_retries = int(os.getenv("HTTP_MAX_RETRIES", "4"))

        self.user_agent = "ScholarCitationAudit/0.1 (course project; {})".format(self.contact_email)

        for d in (
            self.outputs_dir,
            self.pdf_cache_dir,
            self.http_cache_dir,
        ):
            d.mkdir(parents=True, exist_ok=True)


settings = Settings()
