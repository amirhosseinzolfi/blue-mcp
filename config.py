"""Centralized configuration helpers for the MCP server/client."""
from __future__ import annotations

import os
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv


def _load_dotenv() -> None:
    """Load environment variables from a local .env file when present."""
    env_path = Path(__file__).with_name(".env")
    if env_path.exists():
        load_dotenv(env_path)
    else:
        # Fallback to default behavior (load from environment only)
        load_dotenv()


def _normalize_mount_path(path: Optional[str]) -> str:
    """Ensure mount paths start and end with a single slash."""
    if not path:
        return "/"
    normalized = path.strip()
    if not normalized.startswith("/"):
        normalized = f"/{normalized}"
    if not normalized.endswith("/"):
        normalized = f"{normalized}/"
    return normalized


@dataclass(frozen=True)
class Settings:
    app_name: str
    host: str
    port: int
    mount_path: str
    client_url: str

    @property
    def mcp_base_path(self) -> str:
        return f"{self.mount_path}mcp"

    @property
    def public_app_url(self) -> str:
        return f"http://{self.host}:{self.port}{self.mount_path}"


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return cached settings so the app/test client share configuration."""
    _load_dotenv()
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", "15808"))
    mount_path = _normalize_mount_path(os.getenv("MOUNT_PATH", "/"))
    app_name = os.getenv("APP_NAME", "RemoteDemoMCP")

    # Prefer explicit public URLs for clients; fall back to a loopback address.
    default_client_host = "127.0.0.1" if host in {"0.0.0.0", "::"} else host
    default_client_url = f"http://{default_client_host}:{port}{mount_path}mcp"
    client_url = (
        os.getenv("MCP_REMOTE_URL")
        or os.getenv("PUBLIC_MCP_URL")
        or default_client_url
    )

    return Settings(
        app_name=app_name,
        host=host,
        port=port,
        mount_path=mount_path,
        client_url=client_url,
    )
