from __future__ import annotations

from pathlib import Path

from common import ROOT, normalize_url
from conftest import TOOL, set_tools, tool
from validate import validate


def test_good_tool_passes(repo: Path) -> None:
    assert validate(repo) == []


def test_missing_required_field_fails(repo: Path) -> None:
    broken = {k: v for k, v in TOOL.items() if k != "pricing"}
    set_tools(repo, broken)
    assert any("missing required field 'pricing'" in p for p in validate(repo))


def test_unknown_category_fails(repo: Path) -> None:
    set_tools(repo, tool(category="vibes"))
    assert any("unknown category 'vibes'" in p for p in validate(repo))


def test_pricing_enum(repo: Path) -> None:
    set_tools(repo, tool(pricing="cheap"))
    assert any("pricing must be one of" in p for p in validate(repo))
    set_tools(repo, tool(open_source=True, pricing="paid"))
    assert any("cannot have pricing 'paid'" in p for p in validate(repo))


def test_duplicate_url_after_normalization_fails(repo: Path) -> None:
    variants = ["https://github.com/ollama/ollama/", "https://www.github.com/ollama/ollama.git"]
    assert len({normalize_url(u) for u in [str(TOOL["url"]), *variants]}) == 1
    for variant in variants:
        set_tools(repo, TOOL, tool(name="Other", url=variant))
        assert any("duplicate URL" in p for p in validate(repo))


def test_duplicate_name_fails(repo: Path) -> None:
    set_tools(repo, TOOL, tool(name="ollama", url="https://github.com/ggml-org/llama.cpp"))
    assert any("duplicate name" in p for p in validate(repo))


def test_blocked_domain_rejected(repo: Path) -> None:
    for url in (
        "https://bit.ly/abc",
        "https://www.tooljunction.io/tools/x",
        "https://sub.tinyurl.com/x",
    ):
        set_tools(repo, tool(url=url))
        assert any("shortener or directory" in p for p in validate(repo)), url


def test_github_links_must_be_repo_roots(repo: Path) -> None:
    set_tools(repo, tool(url="https://github.com/ollama/ollama/tree/main/docs"))
    assert any("repository root" in p for p in validate(repo))
    set_tools(repo, tool(url="https://docs.github.com/en/copilot"))
    assert validate(repo) == []


def test_https_and_blurb_and_pick_when_rules(repo: Path) -> None:
    set_tools(repo, tool(url="http://example.com/x"))
    assert any("must start with https" in p for p in validate(repo))
    set_tools(repo, tool(blurb="lowercase and no period"))
    assert any("blurb must start with a capital" in p for p in validate(repo))
    set_tools(repo, tool(blurb="A" + "b" * 150 + "."))
    assert any("the limit is 140" in p for p in validate(repo))
    set_tools(repo, tool(pick_when="Pick this one."))
    assert any("pick_when must start with 'You'" in p for p in validate(repo))


def test_unknown_field_and_wrong_types(repo: Path) -> None:
    set_tools(repo, tool(stars="9000"))
    assert any("unknown field(s) stars" in p for p in validate(repo))
    set_tools(repo, tool(open_source="yes"))
    assert any("'open_source' must be true or false" in p for p in validate(repo))


def test_real_list_validates() -> None:
    assert validate(ROOT) == []
