from __future__ import annotations

import json
from pathlib import Path

from common import ROOT, load_health, load_tools
from conftest import TOOL, set_tools, tool
from render import item, outputs, tools_json

HEALTH = {"checked": "2026-12-14", "tools": {TOOL["url"]: {"state": "ok", "license": "MIT"}}}


def test_render_is_deterministic(repo: Path) -> None:
    assert outputs(repo) == outputs(repo)


def test_tools_json_keys_stable(repo: Path) -> None:
    rows = json.loads(tools_json(load_tools(repo), HEALTH))
    assert list(rows[0]) == [
        "name",
        "url",
        "category",
        "license",
        "open_source",
        "self_hostable",
        "pricing",
        "maintainer",
        "health",
        "blurb",
        "pick_when",
    ]
    assert rows[0]["license"] == "MIT" and rows[0]["health"] == "ok"
    assert json.loads(tools_json(load_tools(repo), {"tools": {}}))[0]["health"] == "unchecked"


def test_readme_drift_detected(repo: Path) -> None:
    before = outputs(repo)[repo / "README.md"]
    set_tools(repo, tool(blurb="Runs models locally."))
    assert outputs(repo)[repo / "README.md"] != before


def test_item_line_shows_license_and_flags() -> None:
    line = item(TOOL, HEALTH)
    assert line.startswith(
        "- [Ollama](https://github.com/ollama/ollama) - Runs open models locally"
    )
    assert "Pick it when you want local models with one command." in line
    assert line.endswith("MIT, self-hostable, free.")


def test_unrecognised_license_is_not_shown_raw() -> None:
    health = {"tools": {TOOL["url"]: {"state": "ok", "license": "NOASSERTION"}}}
    assert item(TOOL, health).endswith("custom license, self-hostable, free.")
    assert item(TOOL, {"tools": {}}).endswith("open source, self-hostable, free.")


def test_stale_and_archived_tags_are_shown() -> None:
    for state in ("stale", "archived", "broken"):
        health = {"tools": {TOOL["url"]: {"state": state, "license": "MIT"}}}
        assert item(TOOL, health).endswith(f"{state}.")


def test_maintainer_entries_tagged() -> None:
    assert "maintainer." in item(tool(maintainer=True), HEALTH)
    assert "maintainer" not in item(TOOL, HEALTH)


def test_closed_source_tag(repo: Path) -> None:
    line = item(tool(open_source=False, self_hostable=False, pricing="paid"), {"tools": {}})
    assert line.endswith("closed source, paid.")


def test_filtered_pages(repo: Path) -> None:
    files = outputs(repo)
    assert "Ollama" in files[repo / "docs" / "self-hostable-tools.md"]
    assert "Ollama" in files[repo / "docs" / "free-and-open-source-tools.md"]
    assert "0 tools" in files[repo / "docs" / "open-source-coding-agents.md"]


def test_committed_generated_files_are_up_to_date() -> None:
    for path, text in outputs(ROOT).items():
        assert path.read_text(encoding="utf-8") == text, f"{path.name} out of date: run render.py"


def test_every_tool_has_health_data() -> None:
    health = load_health(ROOT)["tools"]
    missing = [t["name"] for t in load_tools(ROOT) if t["url"] not in health]
    assert missing == []
