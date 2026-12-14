"""Check every tool link and write data/health.json.

Usage: python scripts/health.py [--no-write] [--report PATH] [--now YYYY-MM-DD]
Exit codes: 0 all fine, 1 archived or broken entries, 3 rate limited (nothing written).
Set GITHUB_TOKEN to raise the API limit.
"""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from collections.abc import Callable
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from typing import Any

from common import ROOT, github_repo, load_tools

STALE_AFTER = timedelta(days=365)
BOT_BLOCKED = (401, 403, 429, 999)
Fetch = Callable[[str, str], tuple[int, dict[str, Any]]]


class RateLimitedError(Exception):
    """The API or the network refused; no verdict can be given."""


def http_fetch(url: str, method: str) -> tuple[int, dict[str, Any]]:
    headers = {"User-Agent": "awesome-ai-dev-tools-health", "Accept": "application/json"}
    token = os.environ.get("GITHUB_TOKEN")
    if token and url.startswith("https://api.github.com/"):
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers, method=method)
    try:
        with urllib.request.urlopen(request, timeout=25) as response:
            is_api = url.startswith("https://api.github.com/")
            body = response.read() if method == "GET" and is_api else b""
            return response.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as exc:
        remaining = exc.headers.get("X-RateLimit-Remaining")
        if url.startswith("https://api.github.com/") and (
            exc.code == 429 or (exc.code == 403 and remaining == "0")
        ):
            raise RateLimitedError(url) from exc
        return exc.code, {}
    except (urllib.error.URLError, TimeoutError) as exc:
        raise RateLimitedError(f"network error for {url}: {exc}") from exc


def check_github(repo: str, open_source: bool, fetch: Fetch, today: date) -> dict[str, Any]:
    status, data = fetch(f"https://api.github.com/repos/{repo}", "GET")
    if status == 404:
        return {"state": "broken", "note": "repository not found"}
    if status != 200:
        return {"state": "broken", "note": f"unexpected HTTP {status}"}
    canonical = str(data.get("full_name", repo))
    license_info = data.get("license") or {}
    result: dict[str, Any] = {
        "license": license_info.get("spdx_id"),
        "pushed_at": data["pushed_at"],
    }
    if canonical.lower() != repo.lower():
        return {**result, "state": "broken", "note": f"moved to {canonical}; update the link"}
    if data.get("archived"):
        return {**result, "state": "archived", "note": "repository is archived"}
    pushed = datetime.fromisoformat(str(data["pushed_at"]).replace("Z", "+00:00")).date()
    if open_source and today - pushed > STALE_AFTER:
        return {**result, "state": "stale", "note": f"last push {pushed}"}
    return {**result, "state": "ok"}


def check_site(url: str, fetch: Fetch) -> dict[str, Any]:
    status, _ = fetch(url, "HEAD")
    if status in (403, 404, 405, 501) or status >= 500:
        status, _ = fetch(url, "GET")
    if status in BOT_BLOCKED:
        return {"state": "ok", "note": f"HTTP {status}: reachable, refuses automated checks"}
    if 200 <= status < 400:
        return {"state": "ok"}
    return {"state": "broken", "note": f"HTTP {status}"}


def check_all(tools: list[dict[str, Any]], fetch: Fetch, today: date) -> dict[str, Any]:
    results: dict[str, Any] = {}
    for tool in tools:
        url = str(tool["url"])
        repo = github_repo(url)
        if repo:
            results[url] = check_github(repo, bool(tool["open_source"]), fetch, today)
        else:
            results[url] = check_site(url, fetch)
    return {"checked": today.isoformat(), "tools": dict(sorted(results.items()))}


def report(health: dict[str, Any]) -> str:
    bad = {u: r for u, r in health["tools"].items() if r["state"] in ("archived", "broken")}
    stale = {u: r for u, r in health["tools"].items() if r["state"] == "stale"}
    if not bad and not stale:
        return f"All links are healthy (checked {health['checked']}).\n"
    lines = [f"Link health, checked {health['checked']}:", ""]
    lines += [f"- {r['state']}: {u} ({r.get('note', '')})" for u, r in bad.items()]
    lines += [f"- stale: {u} ({r.get('note', '')})" for u, r in stale.items()]
    return "\n".join(lines) + "\n"


def main(argv: list[str], root: Path = ROOT, fetch: Fetch = http_fetch) -> int:
    today = (
        date.fromisoformat(argv[argv.index("--now") + 1])
        if "--now" in argv
        else datetime.now(UTC).date()
    )
    try:
        health = check_all(load_tools(root), fetch, today)
    except RateLimitedError as exc:
        print(f"rate limited or offline ({exc}); no entry was marked broken", file=sys.stderr)
        return 3
    text = report(health)
    print(text, end="")
    if "--report" in argv:
        Path(argv[argv.index("--report") + 1]).write_text(text, encoding="utf-8")
    if "--no-write" not in argv:
        path = root / "data" / "health.json"
        path.write_text(json.dumps(health, indent=2) + "\n", encoding="utf-8")
    bad = any(r["state"] in ("archived", "broken") for r in health["tools"].values())
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
