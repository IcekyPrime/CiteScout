from __future__ import annotations

import argparse
import multiprocessing
import os
import socket
import sys
import threading
import time
import traceback
import webbrowser
from pathlib import Path


def _ensure_streams() -> None:
    if sys.stdout is None:
        sys.stdout = open(os.devnull, "w", encoding="utf-8")
    if sys.stderr is None:
        sys.stderr = open(os.devnull, "w", encoding="utf-8")


def _write_error(detail: str) -> None:
    root = os.getenv("SCA_DATA_DIR", "").strip()
    base = Path(root).expanduser() if root else Path(sys.executable).resolve().parent
    try:
        base.mkdir(parents=True, exist_ok=True)
        (base / "app_error.log").write_text(detail, encoding="utf-8")
    except OSError:
        pass


def _show_error(message: str) -> None:
    try:
        import ctypes

        ctypes.windll.user32.MessageBoxW(0, message, "启动失败", 0x10)
    except Exception:
        pass


def _free_port(host: str) -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind((host, 0))
        return int(sock.getsockname()[1])


def _start_server(host: str, port: int):
    import uvicorn

    from backend.main import app

    config = uvicorn.Config(
        app,
        host=host,
        port=port,
        log_level="warning",
        access_log=False,
    )
    server = uvicorn.Server(config)
    error: list[BaseException] = []

    def serve() -> None:
        try:
            server.run()
        except BaseException as exc:  # pragma: no cover - defensive startup reporting
            error.append(exc)

    thread = threading.Thread(target=serve, name="local-web-server", daemon=True)
    thread.start()
    deadline = time.monotonic() + 30
    while time.monotonic() < deadline:
        if server.started:
            return server, thread, error
        if not thread.is_alive():
            raise RuntimeError(str(error[0]) if error else "本地服务提前退出")
        time.sleep(0.05)
    server.should_exit = True
    raise RuntimeError("本地服务启动超时")


def _stop_server(server, thread: threading.Thread) -> None:
    server.should_exit = True
    thread.join(timeout=10)


def _wait_until_interrupted() -> None:
    try:
        while True:
            time.sleep(0.5)
    except KeyboardInterrupt:
        return


def main() -> int:
    parser = argparse.ArgumentParser(description="著名学者引用智能体桌面程序")
    parser.add_argument("--host", default="127.0.0.1", help="本地监听地址")
    parser.add_argument("--port", type=int, default=0, help="本地端口，0 表示自动选择空闲端口")
    parser.add_argument("--headless", action="store_true", help="仅启动本地服务，不打开桌面窗口")
    parser.add_argument("--data-dir", default="", help="指定 outputs、cache 与 .env 所在目录")
    args = parser.parse_args()
    if args.data_dir:
        os.environ["SCA_DATA_DIR"] = str(Path(args.data_dir).expanduser().resolve())

    _ensure_streams()

    port = args.port or _free_port(args.host)
    server = None
    thread = None
    try:
        from backend.config import settings

        server, thread, startup_error = _start_server(args.host, port)
        url = f"http://{args.host}:{port}/app/" if settings.frontend_dist.exists() else f"http://{args.host}:{port}/demo"
        print(f"Scholar Citation Audit: {url}", flush=True)

        if args.headless:
            _wait_until_interrupted()
            return 0

        try:
            import webview

            webview.create_window(
                "引证智探 · CiteScout",
                url,
                width=1440,
                height=920,
                min_size=(1024, 680),
            )
            webview.start()
        except Exception:
            _write_error(traceback.format_exc())
            webbrowser.open(url)
            _wait_until_interrupted()
        return 0
    except Exception:
        _write_error(traceback.format_exc())
        raise
    finally:
        if server is not None and thread is not None:
            _stop_server(server, thread)


if __name__ == "__main__":
    multiprocessing.freeze_support()
    try:
        raise SystemExit(main())
    except SystemExit:
        raise
    except Exception as exc:
        if "--headless" not in sys.argv:
            _show_error(f"程序启动失败：{exc}\n详细信息已写入 app_error.log。")
        raise SystemExit(1)
