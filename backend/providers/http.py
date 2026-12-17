from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

import requests

from backend.agent.trace import cache_hit, traced_request
from backend.config import settings
from backend.utils import read_json, write_json


class ProviderError(RuntimeError):
    def __init__(self, source: str, message: str, status: int | None = None):
        super().__init__(f"[{source}] {message}")
        self.source = source
        self.message = message
        self.status = status


class HttpClient:
    """带缓存、限速、重试的 HTTP 客户端。

    所有 GET 响应默认缓存到 cache/http，便于离线重放和过程留痕。
    """

    def __init__(self) -> None:
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": settings.user_agent})
        self._last_request: dict[str, float] = {}
        self._min_interval = {
            "api.semanticscholar.org": 1.2,
            "api.openalex.org": 0.3,
            "export.arxiv.org": 1.0,
            "api.crossref.org": 0.5,
            "aclanthology.org": 0.5,
        }

    def _throttle(self, url: str) -> None:
        host = urlparse(url).netloc
        interval = self._min_interval.get(host, 0.2)
        last = self._last_request.get(host, 0.0)
        wait = interval - (time.time() - last)
        if wait > 0:
            time.sleep(wait)
        self._last_request[host] = time.time()

    def _cache_path(self, key: str, suffix: str) -> Path:
        return settings.http_cache_dir / f"{hashlib.sha1(key.encode('utf-8')).hexdigest()}{suffix}"

    def get_json(
        self,
        url: str,
        params: dict[str, Any] | None = None,
        source: str = "http",
        cache: bool = True,
        headers: dict[str, str] | None = None,
    ) -> Any:
        key = url + "?" + json.dumps(params or {}, sort_keys=True)
        cache_path = self._cache_path(key, ".json")
        if cache and cache_path.exists():
            cached = read_json(cache_path)
            if cached is not None:
                cache_hit(source, 'get_json')
                return cached

        last_error: Exception | None = None
        for attempt in range(settings.http_max_retries):
            self._throttle(url)
            try:
                resp = traced_request(self.session.get, source, 'get_json', 'GET', attempt + 1,
                    url,
                    params=params,
                    timeout=settings.request_timeout,
                    headers=headers,
                )
                if resp.status_code == 200:
                    data = resp.json()
                    if cache:
                        write_json(cache_path, data)
                    return data
                if resp.status_code == 404:
                    raise ProviderError(source, "not found", 404)
                if resp.status_code == 429:
                    time.sleep(3 * (attempt + 1))
                    last_error = ProviderError(source, "rate limited", 429)
                    continue
                if 500 <= resp.status_code < 600:
                    time.sleep(2 * (attempt + 1))
                    last_error = ProviderError(source, f"status {resp.status_code}", resp.status_code)
                    continue
                raise ProviderError(source, f"status {resp.status_code}", resp.status_code)
            except requests.RequestException as exc:
                last_error = ProviderError(source, type(exc).__name__)
                time.sleep(2 * (attempt + 1))
        raise last_error or ProviderError(source, "request failed")

    def get_text(
        self,
        url: str,
        params: dict[str, Any] | None = None,
        source: str = "http",
        cache: bool = True,
        headers: dict[str, str] | None = None,
    ) -> str:
        key = url + "?" + json.dumps(params or {}, sort_keys=True)
        cache_path = self._cache_path(key, ".txt")
        if cache and cache_path.exists():
            text = cache_path.read_text(encoding="utf-8", errors="ignore")
            cache_hit(source, 'get_text')
            return text

        last_error: Exception | None = None
        for attempt in range(settings.http_max_retries):
            self._throttle(url)
            try:
                resp = traced_request(self.session.get, source, 'get_text', 'GET', attempt + 1,
                    url,
                    params=params,
                    timeout=settings.request_timeout,
                    headers=headers,
                )
                if resp.status_code == 200:
                    text = resp.text
                    if cache:
                        cache_path.write_text(text, encoding="utf-8")
                    return text
                if resp.status_code == 404:
                    raise ProviderError(source, "not found", 404)
                if resp.status_code == 429 or 500 <= resp.status_code < 600:
                    time.sleep(2 * (attempt + 1))
                    last_error = ProviderError(source, f"status {resp.status_code}", resp.status_code)
                    continue
                raise ProviderError(source, f"status {resp.status_code}", resp.status_code)
            except requests.RequestException as exc:
                last_error = ProviderError(source, type(exc).__name__)
                time.sleep(2 * (attempt + 1))
        raise last_error or ProviderError(source, "request failed")

    def post_json(
        self,
        url: str,
        payload: dict[str, Any],
        params: dict[str, Any] | None = None,
        source: str = "http",
    ) -> Any:
        last_error: Exception | None = None
        for attempt in range(settings.http_max_retries):
            self._throttle(url)
            try:
                resp = traced_request(self.session.post, source, 'post_json', 'POST', attempt + 1,
                    url,
                    params=params,
                    json=payload,
                    timeout=max(settings.request_timeout, 60),
                )
                if resp.status_code == 200:
                    return resp.json()
                if resp.status_code == 429 or 500 <= resp.status_code < 600:
                    time.sleep(3 * (attempt + 1))
                    last_error = ProviderError(source, f"status {resp.status_code}", resp.status_code)
                    continue
                raise ProviderError(source, f"status {resp.status_code}", resp.status_code)
            except requests.RequestException as exc:
                last_error = ProviderError(source, type(exc).__name__)
                time.sleep(2 * (attempt + 1))
        raise last_error or ProviderError(source, "request failed")

    def download_pdf(self, url: str, dest: Path, source: str = "http") -> bool:
        if dest.exists() and dest.stat().st_size > 2000:
            cache_hit(source, 'download_pdf')
            return True
        dest.parent.mkdir(parents=True, exist_ok=True)
        last_error: Exception | None = None
        attempts = 3 if source in ("arxiv", "acl") else 2
        for attempt in range(attempts):
            self._throttle(url)
            try:
                resp = traced_request(self.session.get, source, 'download_pdf', 'GET', attempt + 1,
                    url,
                    timeout=(8, 40),
                    stream=True,
                    allow_redirects=True,
                )
                if resp.status_code != 200:
                    if resp.status_code in (403, 404):
                        raise ProviderError(source, f"status {resp.status_code}", resp.status_code)
                    time.sleep(2 * (attempt + 1))
                    last_error = ProviderError(source, f"status {resp.status_code}", resp.status_code)
                    continue
                tmp = dest.with_suffix(".part")
                deadline = time.time() + (90 if source in ("arxiv", "acl") else 60)
                try:
                    with tmp.open("wb") as fh:
                        for chunk in resp.iter_content(chunk_size=65536):
                            if time.time() > deadline:
                                raise ProviderError(source, "download deadline exceeded")
                            if chunk:
                                fh.write(chunk)
                finally:
                    resp.close()
                if tmp.stat().st_size < 2000:
                    tmp.unlink(missing_ok=True)
                    raise ProviderError(source, "file too small")
                with tmp.open("rb") as fh:
                    if fh.read(5) != b"%PDF-":
                        tmp.unlink(missing_ok=True)
                        raise ProviderError(source, "not a pdf")
                for attempt in range(3):
                    try:
                        tmp.replace(dest)
                        break
                    except PermissionError:
                        if attempt == 2:
                            raise
                        time.sleep(0.5)
                return True
            except ProviderError as exc:
                last_error = exc
                dest.with_suffix(".part").unlink(missing_ok=True)
                if exc.status in (403, 404):
                    break
            except requests.RequestException as exc:
                last_error = ProviderError(source, type(exc).__name__)
                dest.with_suffix(".part").unlink(missing_ok=True)
                time.sleep(2)
            except PermissionError as exc:
                last_error = ProviderError(source, "file busy")
                try:
                    dest.with_suffix(".part").unlink(missing_ok=True)
                except OSError:
                    pass
                time.sleep(1)
        if last_error:
            raise last_error
        return False
