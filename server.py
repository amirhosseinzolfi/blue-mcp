# server.py (no auth, binds 0.0.0.0:15808, MCP mounted under /mcp)
from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI
from mcp.server.fastmcp import FastMCP
from config import get_settings
from prompts import register_prompts
from resources import register_resources
from tools import register_tools

settings = get_settings()


def _display_mount_path(path: str) -> str:
    """Return a human-friendly version for console logging."""
    return path if path == "/" else path.rstrip("/") + "/"


def build_app() -> FastAPI:
    mcp = FastMCP(settings.app_name)
    register_tools(mcp)
    register_resources(mcp)
    register_prompts(mcp)

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        async with mcp.session_manager.run():
            yield

    app = FastAPI(title=settings.app_name, lifespan=lifespan)
    # mount at "/" so the streamable app's internal "/mcp" routes end up at "/mcp"
    app.mount(settings.mount_path, mcp.streamable_http_app())

    @app.get("/")
    async def root():
        # format without duplicating slashes (e.g. "/" + "mcp" -> "/mcp")
        return {
            "ok": True,
            "name": settings.app_name,
            "mcp_base": f"{settings.mount_path}mcp",
        }

    return app

if __name__ == "__main__":
    app = build_app()
    # print a friendly path without double slashes
    mount_display = _display_mount_path(settings.mount_path)
    print(
        f"[MCP] {settings.app_name} at http://{settings.host}:{settings.port}{mount_display}"
        f"  (MCP endpoints under {settings.mount_path}mcp)"
    )
    uvicorn.run(app, host=settings.host, port=settings.port, log_level="info")
