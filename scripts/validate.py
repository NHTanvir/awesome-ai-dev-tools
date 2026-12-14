"""Validate data/tools.toml. Exit 1 and print each problem if any fail.

Usage: python scripts/validate.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Any

from common import (
    PRICING,
    REQUIRED,
    ROOT,
    github_repo,
    host_of,
    load_blocked,
    load_categories,
    load_tools,
    normalize_url,
)

MAX_BLURB = 140
BOOLEANS = ("open_source", "self_hostable", "maintainer")
STRINGS = ("name", "url", "category", "blurb", "pick_when", "pricing")


def check_tool(tool: dict[str, Any], categories: set[str], blocked: set[str]) -> list[str]:
    label = str(tool.get("name", "?"))
    problems = [f"{label}: missing required field '{key}'" for key in REQUIRED if key not in tool]
    if problems:
        return problems
    for key in STRINGS:
        if not isinstance(tool[key], str) or not tool[key].strip():
            problems.append(f"{label}: '{key}' must be a non-empty string")
    for key in BOOLEANS:
        if not isinstance(tool[key], bool):
            problems.append(f"{label}: '{key}' must be true or false")
    if problems:
        return problems
    if tool["category"] not in categories:
        problems.append(f"{label}: unknown category '{tool['category']}'")
    if tool["pricing"] not in PRICING:
        problems.append(f"{label}: pricing must be one of {', '.join(PRICING)}")
    url = tool["url"]
    if not url.startswith("https://"):
        problems.append(f"{label}: url must start with https://")
    elif host_of(url) in blocked or any(host_of(url).endswith(f".{d}") for d in blocked):
        problems.append(
            f"{label}: '{host_of(url)}' is a shortener or directory; link the project itself"
        )
    if host_of(url) == "github.com" and github_repo(url) is None:
        problems.append(
            f"{label}: GitHub links must be a repository root (https://github.com/owner/name)"
        )
    blurb = tool["blurb"]
    if not re.match(r"^[A-Z0-9]", blurb) or not blurb.endswith("."):
        problems.append(f"{label}: blurb must start with a capital letter and end with a period")
    if len(blurb) > MAX_BLURB:
        problems.append(f"{label}: blurb is {len(blurb)} characters; the limit is {MAX_BLURB}")
    if not re.match(r"^You(r)?\b", tool["pick_when"]) or not tool["pick_when"].endswith("."):
        problems.append(f"{label}: pick_when must start with 'You' and end with a period")
    if tool["open_source"] and tool["pricing"] == "paid":
        problems.append(f"{label}: an open source tool cannot have pricing 'paid'; use 'freemium'")
    unknown = set(tool) - set(REQUIRED)
    if unknown:
        problems.append(f"{label}: unknown field(s) {', '.join(sorted(unknown))}")
    return problems


def validate(root: Path = ROOT) -> list[str]:
    categories = {str(c["id"]) for c in load_categories(root)}
    blocked = load_blocked(root)
    problems: list[str] = []
    seen_urls: dict[str, str] = {}
    seen_names: dict[str, str] = {}
    for tool in load_tools(root):
        problems += check_tool(tool, categories, blocked)
        if "url" in tool and "name" in tool:
            key = normalize_url(str(tool["url"]))
            if key in seen_urls:
                problems.append(f"{tool['name']}: duplicate URL (same as {seen_urls[key]})")
            seen_urls[key] = str(tool["name"])
            name_key = str(tool["name"]).lower()
            if name_key in seen_names:
                problems.append(f"{tool['name']}: duplicate name")
            seen_names[name_key] = str(tool["url"])
    return problems


def main() -> int:
    problems = validate()
    for problem in problems:
        print(problem)
    print(f"{len(load_tools())} tools checked, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
