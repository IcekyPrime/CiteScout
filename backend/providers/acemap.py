from __future__ import annotations

from typing import Any

from backend.providers.http import HttpClient
from backend.utils import now_iso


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
        self.last_detail = ""

    def probe(self) -> dict[str, Any]:
        """做一次短超时可用性探测，并返回可写入证据/报告的结构化记录。

        不使用 HttpClient 的重试逻辑，避免 Acemap 不可达时拖慢整次调研；
        探测结果只用于说明数据源局限，不作为引用证据。
        """
        for url in self.CANDIDATES:
            try:
                resp = self.http.session.get(url, timeout=5, allow_redirects=True)
                if resp.status_code == 200 and "acemap" in resp.text.lower():
                    return {
                        "available": True,
                        "url": url,
                        "reason": "public site reachable",
                        "detail": "",
                        "checked_at": now_iso(),
                        "method": "http_probe",
                    }
                self.last_error = "page reachable but unexpected"
                self.last_detail = f"status {resp.status_code}"
            except Exception as exc:
                self.last_error = "connection failed"
                self.last_detail = str(exc)[:300]
        return {
            "available": False,
            "url": "",
            "reason": self.last_error or "no stable official REST API",
            "detail": self.last_detail,
            "checked_at": now_iso(),
            "method": "http_probe",
        }

    def query_citations(self, *args, **kwargs) -> dict[str, Any]:
        return {
            "ok": False,
            "source": "acemap",
            "reason": "no stable official REST API; citation data not used as primary evidence",
        }
