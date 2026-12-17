# -*- mode: python ; coding: utf-8 -*-
from pathlib import Path

from PyInstaller.utils.hooks import collect_all

ROOT = Path(SPECPATH).resolve()

datas = [
    (str(ROOT / "frontend" / "dist"), "frontend/dist"),
    (str(ROOT / "backend" / "agent" / "skills"), "backend/agent/skills"),
    (str(ROOT / "backend" / "templates"), "backend/templates"),
    (str(ROOT / "backend" / "static"), "backend/static"),
    (str(ROOT / "backend" / "data"), "backend/data"),
    (str(ROOT / "integration"), "integration"),
    (str(ROOT / "outputs"), "outputs"),
]
binaries = []
hiddenimports = []

for package in ("uvicorn", "webview"):
    package_datas, package_binaries, package_hidden = collect_all(package)
    datas += package_datas
    binaries += package_binaries
    hiddenimports += package_hidden

hiddenimports += [
    "backend.api.config_routes",
    "backend.api.routes",
    "backend.agent.workflow",
]

excluded_packages = [
    "accelerate", "av", "datasets", "faiss", "fontTools", "gradio", "gradio_client",
    "huggingface_hub", "librosa", "matplotlib", "networkx", "numpy", "onnx", "onnxruntime",
    "openai", "pandas", "peft", "pyarrow", "pytorch_lightning", "scipy", "spacy", "sympy",
    "tiktoken", "torch", "torchaudio", "torchmetrics", "torchvision", "transformers",
]

a = Analysis(
    ["desktop.py"],
    pathex=[str(ROOT)],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=excluded_packages,
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="引证智探 · CiteScout",
    icon=str(ROOT / "CiteScout.ico"),
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
