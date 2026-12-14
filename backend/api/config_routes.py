"""模型与 API 配置接口（前端 B 模块「模型与 API 配置」页面使用）。

安全约定：
- GET 只返回「是否已配置」与掩码提示，永不回传明文密钥；
- 密钥仅保存在后端进程内存中，服务重启后需重新填写；
- 不写入日志，不进入 URL，不写入浏览器存储。
"""
from __future__ import annotations

import time
from typing import Optional

import requests
from fastapi import APIRouter
from pydantic import BaseModel

from backend.config import settings

router = APIRouter(prefix="/api/config", tags=["config"])

_PROVIDER = "DeepSeek"


class ConfigPayload(BaseModel):
    provider: Optional[str] = None
    base_url: Optional[str] = None
    model: Optional[str] = None
    api_key: Optional[str] = None
    openalex_api_key: Optional[str] = None


class TestPayload(BaseModel):
    provider: Optional[str] = None
    base_url: Optional[str] = None
    model: Optional[str] = None
    api_key: Optional[str] = None


def _mask(key: str) -> str:
    if not key:
        return ""
    if len(key) <= 6:
        return "***"
    return f"{key[:3]}***{key[-2:]}"


@router.get("")
def get_config():
    return {
        "provider": _PROVIDER,
        "base_url": settings.llm_base_url,
        "model": settings.llm_model,
        "api_key_set": bool(settings.llm_api_key),
        "api_key_hint": _mask(settings.llm_api_key),
        "openalex_api_key_set": bool(settings.openalex_api_key),
    }


@router.post("")
def save_config(payload: ConfigPayload):
    global _PROVIDER
    if payload.provider:
        _PROVIDER = payload.provider
    if payload.base_url:
        settings.llm_base_url = payload.base_url.strip().rstrip("/")
    if payload.model:
        settings.llm_model = payload.model.strip()
    # 留空表示「不修改」，避免前端未回显密钥时被清空
    if payload.api_key:
        settings.llm_api_key = payload.api_key.strip()
    if payload.openalex_api_key:
        settings.openalex_api_key = payload.openalex_api_key.strip()
    return {"ok": True}


@router.post("/test")
def test_config(payload: TestPayload):
    base_url = (payload.base_url or settings.llm_base_url).strip().rstrip("/")
    model = (payload.model or settings.llm_model).strip()
    api_key = (payload.api_key or "").strip() or settings.llm_api_key

    if not api_key:
        return {"ok": False, "message": "未提供 API Key，无法测试连接"}

    started = time.time()
    try:
        resp = requests.post(
            f"{base_url}/chat/completions",
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json={
                "model": model,
                "messages": [{"role": "user", "content": "ping"}],
                "max_tokens": 8,
                "temperature": 0,
            },
            timeout=25,
        )
    except requests.RequestException as exc:
        return {"ok": False, "message": f"连接失败：{exc.__class__.__name__}"}

    latency = int((time.time() - started) * 1000)
    if resp.status_code == 200:
        return {"ok": True, "message": f"连接成功，模型 {model} 可用", "latency_ms": latency}
    return {
        "ok": False,
        "message": f"HTTP {resp.status_code}：{resp.text[:160]}",
        "latency_ms": latency,
    }
