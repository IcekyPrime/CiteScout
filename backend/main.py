from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles

from backend.api.config_routes import router as config_router
from backend.api.routes import router
from backend.config import settings

STATIC_DIR = Path(__file__).resolve().parent / "static"
# 固定布局：<项目根>/backend（本仓库）与 <项目根>/frontend 同级，前端构建产物在 frontend/dist
PROJECT_ROOT = settings.root
FRONTEND_DIST = PROJECT_ROOT / "frontend" / "dist"

app = FastAPI(title="Scholar Citation Audit", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(router)
app.include_router(config_router)
app.mount("/outputs", StaticFiles(directory=str(settings.outputs_dir)), name="outputs")
if FRONTEND_DIST.exists():
    app.mount("/app", StaticFiles(directory=str(FRONTEND_DIST), html=True), name="frontend")


@app.get("/", include_in_schema=False)
def index():
    return RedirectResponse("/app/" if FRONTEND_DIST.exists() else "/demo")


@app.get("/demo", include_in_schema=False)
def demo():
    return FileResponse(STATIC_DIR / "demo.html")
