from __future__ import annotations

import shutil
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent

TOOL = {
    "name": "Ollama",
    "url": "https://github.com/ollama/ollama",
    "category": "local-inference",
    "blurb": "Runs open models locally behind an OpenAI-compatible API.",
    "pick_when": "You want local models with one command.",
    "pricing": "free",
    "open_source": True,
    "self_hostable": True,
    "maintainer": False,
}


def toml_for(*tools: dict[str, object]) -> str:
    parts = []
    for tool in tools:
        lines = ["[[tool]]"]
        for key, value in tool.items():
            if isinstance(value, bool):
                lines.append(f"{key} = {str(value).lower()}")
            else:
                escaped = str(value).replace("\\", "\\\\").replace('"', '\\"')
                lines.append(f'{key} = "{escaped}"')
        parts.append("\n".join(lines))
    return "\n\n".join(parts) + "\n"


def tool(**overrides: object) -> dict[str, object]:
    return {**TOOL, **overrides}


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    data = tmp_path / "data"
    data.mkdir()
    for name in ("categories.toml", "blocked_domains.txt", "readme_head.md", "readme_tail.md"):
        shutil.copy(ROOT / "data" / name, data / name)
    (data / "tools.toml").write_text(toml_for(TOOL))
    (tmp_path / "docs").mkdir()
    return tmp_path


def set_tools(repo: Path, *tools: dict[str, object]) -> None:
    (repo / "data" / "tools.toml").write_text(toml_for(*tools))
