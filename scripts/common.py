"""Shared loading and URL helpers for validate.py, render.py and health.py."""

from __future__ import annotations

import json
import re
import tomllib
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
PRICING = ("free", "freemium", "paid")
REQUIRED = (
    "name",
    "url",
    "category",
    "blurb",
    "pick_when",
    "pricing",
    "open_source",
    "self_hostable",
    "maintainer",
)
GITHUB_REPO = re.compile(r"^https://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)$")


def normalize_url(url: str) -> str:
    """Key used to spot duplicates: no scheme, www, query, fragment, trailing slash or .git."""
    parsed = urlparse(url.strip())
    host = parsed.netloc.lower().removeprefix("www.")
    path = parsed.path.rstrip("/").removesuffix(".git").rstrip("/")
    return f"{host}{path}".lower()


def host_of(url: str) -> str:
    return urlparse(url).netloc.lower().removeprefix("www.")


def github_repo(url: str) -> str | None:
    match = GITHUB_REPO.match(url)
    return f"{match.group(1)}/{match.group(2)}" if match else None


def load_tools(root: Path = ROOT) -> list[dict[str, Any]]:
    data = tomllib.loads((root / "data" / "tools.toml").read_text(encoding="utf-8"))
    return list(data.get("tool", []))


def load_categories(root: Path = ROOT) -> list[dict[str, Any]]:
    data = tomllib.loads((root / "data" / "categories.toml").read_text(encoding="utf-8"))
    return list(data["category"])


def load_blocked(root: Path = ROOT) -> set[str]:
    lines = (root / "data" / "blocked_domains.txt").read_text(encoding="utf-8").splitlines()
    return {line.strip().lower() for line in lines if line.strip() and not line.startswith("#")}


def load_health(root: Path = ROOT) -> dict[str, Any]:
    path = root / "data" / "health.json"
    if not path.exists():
        return {"checked": None, "tools": {}}
    data: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    return data
