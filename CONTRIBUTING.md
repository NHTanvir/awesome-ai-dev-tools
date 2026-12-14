# Contributing

Add or change a tool by editing `data/tools.toml`. The README, `tools.json` and three docs pages are generated.

## Selection criteria

A tool is in scope when developers use it to build with AI: coding agents, SDKs and frameworks, MCP, gateways, local inference, retrieval, evals, observability, guardrails, fine-tuning, workflows or browser agents.

It must:

1. Link directly to the project's own repository or website. No shorteners, redirects or directory pages (`data/blocked_domains.txt`).
2. Be maintained: not archived, and for open source tools a push in the last 12 months.
3. State its license (open source tools) and its pricing honestly.
4. Have a blurb in your own words that says what it is, and a "pick when" sentence that says when to choose it.

Not accepted: sponsored entries, affiliate links, courses and tutorials, and pitches without a working product.

## Add a tool

```toml
[[tool]]
name = "Ollama"
url = "https://github.com/ollama/ollama"
category = "local-inference"
blurb = "Runs open models locally behind an OpenAI-compatible API."
pick_when = "You want local models with one command."   # must start with "You"
pricing = "free"            # free | freemium | paid
open_source = true
self_hostable = true
maintainer = false          # true if you maintain it; it will be tagged
```

Then run:

```bash
uv sync
uv run python scripts/validate.py
uv run python scripts/render.py
```

Open the link and read the project before you submit. Pull requests run validation, a drift check and `awesome-lint`.
