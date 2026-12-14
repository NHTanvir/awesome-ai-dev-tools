from __future__ import annotations

import json
from datetime import date
from pathlib import Path
from typing import Any

import pytest
from common import github_repo
from conftest import TOOL, set_tools, tool
from health import RateLimitedError, check_all, check_github, check_site, main

TODAY = date(2026, 12, 14)


def api(status: int = 200, **data: Any) -> Any:
    body = {
        "full_name": "ollama/ollama",
        "archived": False,
        "pushed_at": "2026-11-01T00:00:00Z",
        "license": {"spdx_id": "MIT"},
    }
    body.update(data)

    def fetch(url: str, method: str) -> tuple[int, dict[str, Any]]:
        return status, body

    return fetch


def test_healthy_repo_is_ok_with_license() -> None:
    result = check_github("ollama/ollama", True, api(), TODAY)
    assert result["state"] == "ok" and result["license"] == "MIT"


def test_archived_repo_marked() -> None:
    assert check_github("ollama/ollama", True, api(archived=True), TODAY)["state"] == "archived"


def test_missing_and_odd_status() -> None:
    assert check_github("a/b", True, api(404), TODAY)["state"] == "broken"
    assert "HTTP 500" in check_github("a/b", True, api(500), TODAY)["note"]


def test_moved_repo_is_reported_with_new_name() -> None:
    result = check_github("old/name", True, api(full_name="new/name"), TODAY)
    assert result["state"] == "broken" and "moved to new/name" in result["note"]
    assert check_github("OLLAMA/Ollama", True, api(), TODAY)["state"] == "ok"


def test_stale_after_12_months() -> None:
    old = api(pushed_at="2025-12-13T00:00:00Z")
    assert check_github("ollama/ollama", True, old, TODAY)["state"] == "stale"
    recent = api(pushed_at="2025-12-15T00:00:00Z")
    assert check_github("ollama/ollama", True, recent, TODAY)["state"] == "ok"
    assert check_github("ollama/ollama", False, old, TODAY)["state"] == "ok"


def test_site_checks() -> None:
    assert check_site("https://x.test", lambda u, m: (200, {}))["state"] == "ok"
    assert check_site("https://x.test", lambda u, m: (404, {}))["state"] == "broken"
    blocked = check_site("https://x.test", lambda u, m: (403, {}))
    assert blocked["state"] == "ok" and "refuses automated checks" in blocked["note"]


def test_site_falls_back_to_get_when_head_fails() -> None:
    calls: list[str] = []

    def fetch(url: str, method: str) -> tuple[int, dict[str, Any]]:
        calls.append(method)
        return (405, {}) if method == "HEAD" else (200, {})

    assert check_site("https://x.test", fetch)["state"] == "ok"
    assert calls == ["HEAD", "GET"]


def test_github_repo_parser() -> None:
    assert github_repo("https://github.com/ollama/ollama") == "ollama/ollama"
    assert github_repo("https://github.com/ollama/ollama/issues") is None
    assert github_repo("https://example.com/a/b") is None


def test_check_all_routes_by_url_kind() -> None:
    tools = [TOOL, tool(name="Cursor", url="https://cursor.com", open_source=False)]

    def fetch(url: str, method: str) -> tuple[int, dict[str, Any]]:
        if url.startswith("https://api.github.com/"):
            result: tuple[int, dict[str, Any]] = api()(url, method)
            return result
        return 200, {}

    health = check_all(tools, fetch, TODAY)
    assert health["checked"] == "2026-12-14"
    assert [r["state"] for r in health["tools"].values()] == ["ok", "ok"]


def test_rate_limit_exits_3_without_writing(repo: Path, capsys: pytest.CaptureFixture[str]) -> None:
    def limited(url: str, method: str) -> tuple[int, dict[str, Any]]:
        raise RateLimitedError(url)

    assert main([], repo, limited) == 3
    assert "no entry was marked broken" in capsys.readouterr().err
    assert not (repo / "data" / "health.json").exists()


def test_main_writes_health_json_and_report(repo: Path) -> None:
    set_tools(repo, TOOL)
    report = repo / "report.md"
    assert main(["--now", "2026-12-14", "--report", str(report)], repo, api()) == 0
    data = json.loads((repo / "data" / "health.json").read_text())
    assert data["tools"][str(TOOL["url"])]["state"] == "ok"
    assert "All links are healthy" in report.read_text()


def test_main_exit_1_for_archived_and_no_write_flag(repo: Path) -> None:
    assert main(["--no-write"], repo, api(archived=True)) == 1
    assert not (repo / "data" / "health.json").exists()
