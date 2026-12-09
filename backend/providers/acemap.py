from __future__ import annotations

from typing import Any

from backend.providers.http import HttpClient


class Acemap:
    """Acemap 适配器。

    目前 Acemap 没有可公开依赖的稳定 REST API（官网可能触发人机验证），
    因此这里只做可用性探测，并在失败时如实返回原因，不虚构接口、不伪造数据。
    """

    HOME = "https://www.acemap.info/"
    CANDIDATES = ["https://www.acemap.info/", "https://acemap.info/"]

    def __init__(self, http: HttpClient | None = None):
        self.http = http or HttpClient()
        self.last_error = ""

    def probe(self) -> dict[str, Any]:
        for url in self.CANDIDATES:
            try:
                text = self.http.get_text(url, source="acemap", cache=False)
                if "acemap" in text.lower():
                    return {"available": True, "url": url, "reason": "public site reachable"}
                self.last_error = "page reachable but content unexpected"
            except Exception as exc:
                self.last_error = str(exc)[:200]
        return {
            "available": False,
            "url": "",
            "reason": self.last_error or "no stable official REST API",
        }

    def query_citations(self, *args, **kwargs) -> dict[str, Any]:
        return {
            "ok": False,
            "source": "acemap",
            "reason": "no stable official REST API; citation data not used as primary evidence",
        }
