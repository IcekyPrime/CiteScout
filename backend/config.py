from __future__ import annotations

import os
import shutil
import sys
from pathlib import Path

from dotenv import load_dotenv

FROZEN = bool(getattr(sys, "frozen", False))
SOURCE_ROOT = Path(__file__).resolve().parent.parent
RESOURCE_ROOT = (
    Path(getattr(sys, "_MEIPASS", Path(sys.executable).resolve().parent))
    if FROZEN
    else SOURCE_ROOT
)
_data_override = os.getenv("SCA_DATA_DIR", "").strip()
if _data_override:
    ROOT_DIR = Path(_data_override).expanduser().resolve()
elif FROZEN:
    ROOT_DIR = Path(sys.executable).resolve().parent
else:
    ROOT_DIR = SOURCE_ROOT

load_dotenv(ROOT_DIR / ".env")


class Settings:
    def __init__(self) -> None:
        self.root = ROOT_DIR
        self.resource_root = RESOURCE_ROOT
        self.backend_dir = RESOURCE_ROOT / "backend"
        self.integration_dir = RESOURCE_ROOT / "integration"
        self.outputs_dir = ROOT_DIR / "outputs"
        self.cache_dir = ROOT_DIR / "cache"
        self.pdf_cache_dir = self.cache_dir / "pdfs"
        self.http_cache_dir = self.cache_dir / "http"
        self.data_dir = self.backend_dir / "data"
        self.templates_dir = self.backend_dir / "templates"
        self.static_dir = self.backend_dir / "static"
        self.frontend_dist = self.resource_root / "frontend" / "dist"

        self.llm_api_key = os.getenv("LLM_API_KEY", "").strip()
        self.llm_base_url = os.getenv("LLM_BASE_URL", "https://api.deepseek.com").strip().rstrip("/")
        self.llm_model = os.getenv("LLM_MODEL", "deepseek-chat").strip()
        self.openalex_api_key = os.getenv("OPENALEX_API_KEY", "").strip()
        self.contact_email = os.getenv("CONTACT_EMAIL", "student@sjtu.edu.cn").strip()
        self.request_timeout = int(os.getenv("REQUEST_TIMEOUT", "30"))
        self.http_max_retries = int(os.getenv("HTTP_MAX_RETRIES", "4"))

        self.user_agent = "ScholarCitationAudit/0.1 (course project; {})".format(self.contact_email)

        if FROZEN:
            seed_outputs = RESOURCE_ROOT / "outputs"
            if seed_outputs.is_dir() and not self.outputs_dir.exists():
                shutil.copytree(seed_outputs, self.outputs_dir)
            elif self.outputs_dir.is_dir():
                for sample in seed_outputs.glob("run_example_*"):
                    destination = self.outputs_dir / sample.name
                    if sample.is_dir() and not destination.exists():
                        shutil.copytree(sample, destination)
        for d in (
            self.outputs_dir,
            self.pdf_cache_dir,
            self.http_cache_dir,
        ):
            d.mkdir(parents=True, exist_ok=True)

    def resource_path(self, relative: str) -> Path:
        path = Path(relative)
        if path.is_absolute():
            return path
        bundled = self.resource_root / path
        return bundled if bundled.exists() else self.root / path


settings = Settings()
