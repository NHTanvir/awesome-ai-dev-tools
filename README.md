# Awesome AI Dev Tools [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A focused, vendor-neutral list of AI developer tools where every link is direct, licensed, dated and re-checked every week.

A curated list of AI developer tools: coding agents, SDKs, MCP, gateways, local inference, evals, observability and guardrails. Only tools developers use to build with AI. Each entry says what it is, when to pick it, its license, whether you can self-host it and what it costs.

Links go to the project's own repository or site. A weekly check flags archived, moved, broken and stale repositories. Entries are listed alphabetically inside each category and are not ranked.

Built an AI agent or agent framework? Also add it to [awesome-ai-agents](https://github.com/NHTanvir/awesome-ai-agents); coding agents stay here. Built an AI gateway or LLM router? Also add it to [awesome-ai-gateways](https://github.com/NHTanvir/awesome-ai-gateways).

**243 tools.** Links last checked on 2026-12-14.

## Contents

- [Coding Agents](#coding-agents)
- [Agent Frameworks and SDKs](#agent-frameworks-and-sdks)
- [Model Context Protocol](#model-context-protocol)
- [LLM Gateways and Clients](#llm-gateways-and-clients)
- [Local Inference](#local-inference)
- [RAG and Data](#rag-and-data)
- [Evals and Red Teaming](#evals-and-red-teaming)
- [Observability](#observability)
- [Guardrails and Privacy](#guardrails-and-privacy)
- [Fine-Tuning and Training](#fine-tuning-and-training)
- [Workflows and Orchestration](#workflows-and-orchestration)
- [Browser and Computer Use](#browser-and-computer-use)
- [For Coding Agents](#for-coding-agents)
- [Guides](#guides)
- [What This Is Not](#what-this-is-not)

## Coding Agents

Assistants and agents that read, edit and run code in your terminal or editor.

- [Aider](https://github.com/Aider-AI/aider) - Terminal pair programmer that edits files in your git repository using an LLM. Pick it when you want AI edits as clean git commits from the terminal. Apache-2.0, self-hostable, free.
- [Claude Code](https://github.com/anthropics/claude-code) - Anthropic's terminal coding agent with subagents, hooks and MCP support. Pick it when you use Claude models and want an agent that works in your repository. closed source, paid.
- [Cline](https://github.com/cline/cline) - Coding agent for VS Code that asks before it edits files or runs commands. Pick it when you want an agent inside VS Code with a step-by-step approval flow. Apache-2.0, self-hostable, free.
- [Codex CLI](https://github.com/openai/codex) - OpenAI's coding agent for the terminal. Pick it when you use OpenAI models and want an agent in the terminal. Apache-2.0, free.
- [Continue](https://github.com/continuedev/continue) - Open source assistant for VS Code and JetBrains that works with the model you choose. Pick it when you want chat and autocomplete in your editor with your own models. Apache-2.0, self-hostable, free.
- [Crush](https://github.com/charmbracelet/crush) - Terminal coding agent with a polished interface that works with many model providers. Pick it when you want a terminal agent with a nice interface and model choice. custom license, self-hostable, free.
- [Cuewheel](https://github.com/mavisoh/cuewheel) - Windows radial-menu launcher for CLI coding agents like Claude Code and Codex, with session resume and a prompt library. Pick it when you juggle several CLI coding agents on Windows and want one gesture to switch between them. open source, free, maintainer.
- [Cursor](https://cursor.com) - AI-first code editor built on VS Code. Pick it when you want a polished AI editor and accept a closed, paid product. closed source, freemium.
- [Gemini CLI](https://github.com/google-gemini/gemini-cli) - Google's open source terminal agent for Gemini models. Pick it when you use Gemini models and want an agent in the terminal. Apache-2.0, free.
- [GitHub Copilot](https://docs.github.com/en/copilot) - GitHub's AI assistant for completions, chat and agent tasks in popular editors. Pick it when you already work on GitHub and want AI inside your editor and pull requests. closed source, freemium.
- [Goose](https://github.com/aaif-goose/goose) - Local, extensible agent that runs tasks on your machine and connects to tools over MCP. Pick it when you want a local agent that can use many tools through MCP. Apache-2.0, self-hostable, free.
- [HobStack](https://github.com/HobStack/hobstack) - Local app with a browser task board that runs Claude Code teams: a lead splits the work, specialists build it and reviewers check it. Pick it when you want a lead agent to split work across a Claude Code team and reviewers to check it. open source, free, maintainer.
- [Kilo Code](https://github.com/Kilo-Org/kilocode) - Open source coding agent for VS Code with multiple modes and model providers. Pick it when you want a VS Code agent with an open source codebase. MIT, self-hostable, free.
- [LumioAgentSpec](https://github.com/LumioGames/LumioAgentSpec) - MIT-licensed .spec/ framework and agent plugin that shares rules, decisions, and review gates across Claude Code, Codex, and Cursor. Pick it when you switch between coding agents and want project rules, context, and review gates stored in the repo. open source, self-hostable, free, maintainer.
- [OpenHands](https://github.com/OpenHands/OpenHands) - Open platform for software engineering agents that work inside a sandbox. Pick it when you want an agent that takes on whole tasks and runs code safely. MIT, self-hostable, free.
- [Orkas](https://github.com/Orkas-AI/Orkas) - Desktop app that coordinates coding agents such as Claude Code, Codex and OpenCode alongside its own agents. Pick it when you want several agents working on one project from a single desktop app. open source, freemium.
- [PzzaCode](https://github.com/pzzaworks/pzza-code) - Desktop app for macOS that runs 29 coding agents side by side in tmux-backed terminals, with git worktree tasks and diff review. Pick it when you run several coding agents at once on a Mac and want them to keep running when the app closes. open source, self-hostable, free, maintainer.
- [Superagent](https://github.com/pungme/superagent-desktop) - Desktop app that runs Claude Code, Codex and Antigravity agents in parallel Git worktrees, with a built-in browser they can drive. Pick it when you want one chat to split a job across several coding agents on macOS, or on Windows in beta. open source, free, maintainer.
- [SWE-agent](https://github.com/SWE-agent/SWE-agent) - Research agent that fixes issues in GitHub repositories and is used on SWE-bench. Pick it when you want to study or reproduce an issue-fixing agent. MIT, self-hostable, free.
- [Vesper](https://github.com/Kernel-Hunter/vesper) - Terminal coding agent with a desktop app that plans before it acts, saves every session and can undo its own edits. Pick it when you want one agent that works with 17 model providers or local Ollama models and keeps a log of what it did. open source, self-hostable, free, maintainer.
- [Zed](https://github.com/zed-industries/zed) - Fast code editor with built-in AI assistant and agent features. Pick it when you want a native, fast editor with AI built in. custom license, free.
- [ZHITONG Desktop Panel](https://zhitong.xingyuzhitong.com/en/) - Cross-platform desktop workspace (macOS and Windows) for orchestrating parallel Claude Code, Codex, and Gemini threads. Pick it when you run multiple AI coding agent threads side by side across projects on macOS or Windows. closed source, freemium, maintainer.

## Agent Frameworks and SDKs

Libraries for building agents, calling models and getting structured output.

- [Agno](https://github.com/agno-agi/agno) - Python framework for agents with memory, knowledge and tools. Pick it when you want a batteries-included Python agent framework. Apache-2.0, self-hostable, free.
- [Astreus](https://github.com/astreus-ai/astreus) - TypeScript framework for agents with sub-agent delegation, persistent memory, graph workflows and MCP tools. Pick it when you build agents in TypeScript and want memory and delegation backed by SQLite or PostgreSQL. open source, self-hostable, free, maintainer.
- [BAML](https://github.com/BoundaryML/baml) - Language for defining prompts as typed functions with generated clients. Pick it when you want prompts as typed functions in several languages. Apache-2.0, self-hostable, free.
- [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python) - Python SDK for building agents on the same engine as Claude Code. Pick it when you want to build on Claude Code's agent loop in your own program. MIT, free.
- [CrewAI](https://github.com/crewAIInc/crewAI) - Framework for teams of role-based agents that work together. Pick it when you want to model a task as several cooperating agents. MIT, self-hostable, free.
- [DSPy](https://github.com/stanfordnlp/dspy) - Framework for programming models with modules and optimising their prompts. Pick it when you want to optimise prompts against a metric instead of editing by hand. MIT, self-hostable, free.
- [Google ADK](https://github.com/google/adk-python) - Google's Python toolkit for building and evaluating agents. Pick it when you want a code-first agent toolkit with built-in evaluation. Apache-2.0, self-hostable, free.
- [Guidance](https://github.com/guidance-ai/guidance) - Library for controlling model output with templates and constraints. Pick it when you want to interleave generation with code and constraints. MIT, self-hostable, free.
- [Haystack](https://github.com/deepset-ai/haystack) - Framework for building search and question answering pipelines. Pick it when you build retrieval and search pipelines with clear components. Apache-2.0, self-hostable, free.
- [Instructor](https://github.com/567-labs/instructor) - Library for getting validated structured output from language models. Pick it when you want typed, validated JSON from a model with retries. MIT, self-hostable, free.
- [Jiva](https://github.com/KarmaloopAI/Jiva) - Open source autonomous agent for the terminal with a two-agent mode for general tasks and a code mode with LSP integration. Pick it when you want a terminal agent that works with any OpenAI-compatible model provider. open source, self-hostable, free.
- [LangChain](https://github.com/langchain-ai/langchain) - Framework of components for building LLM applications and agents. Pick it when you want a large set of integrations and building blocks. MIT, self-hostable, free.
- [LangGraph](https://github.com/langchain-ai/langgraph) - Library for building stateful, multi-step agents as graphs. Pick it when you need control over loops, branches and state in an agent. MIT, self-hostable, free.
- [Letta](https://github.com/letta-ai/letta) - Platform for agents with long-term, self-editing memory. Pick it when you want agents that keep and manage memory across sessions. Apache-2.0, self-hostable, free.
- [LlamaIndex](https://github.com/run-llama/llama_index) - Framework for connecting models to your data with indexing and retrieval. Pick it when you are building retrieval over your own documents. MIT, self-hostable, free.
- [Mastra](https://github.com/mastra-ai/mastra) - TypeScript framework for agents, workflows and retrieval. Pick it when you build AI features in TypeScript and want one framework. custom license, self-hostable, free.
- [next-vibe](https://github.com/techfreaque/next-vibe) - TypeScript framework where one endpoint definition becomes an MCP tool, an agent tool, a CLI command and a web page. Pick it when you want one codebase to serve a web app, its CLI and the tools its agents call. open source, self-hostable, free, maintainer.
- [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) - Lightweight Python SDK for agents with tools, handoffs and guardrails. Pick it when you build agents around OpenAI models and want a small SDK. MIT, free.
- [Outlines](https://github.com/dottxt-ai/outlines) - Library that constrains model output to a schema or grammar. Pick it when you need output that always matches a format. Apache-2.0, self-hostable, free.
- [Pydantic AI](https://github.com/pydantic/pydantic-ai) - Python agent framework built around typed inputs and outputs. Pick it when you want type-checked agents in a Pydantic-style codebase. MIT, self-hostable, free.
- [Semantic Kernel](https://github.com/microsoft/semantic-kernel) - Microsoft's SDK for adding AI to C#, Python and Java applications. Pick it when you build in .NET or Java and want an official SDK. MIT, self-hostable, free.
- [smolagents](https://github.com/huggingface/smolagents) - Small library from Hugging Face for agents that write and run code. Pick it when you want a minimal agent library you can read in an afternoon. Apache-2.0, self-hostable, free.
- [Strands Agents](https://github.com/strands-agents/harness-sdk) - Python SDK for building agents with a model-driven loop and tools. Pick it when you want a simple agent loop that works with several providers. Apache-2.0, self-hostable, free.
- [Vercel AI SDK](https://github.com/vercel/ai) - TypeScript toolkit for streaming chat, tool calls and structured output. Pick it when you build AI features in a TypeScript web app. custom license, free.

## Model Context Protocol

Servers, SDKs and tools for the Model Context Protocol (MCP).

- [A7s Analytics](https://a7s.ai/docs/mcp) - Hosted Remote MCP server for web analytics, AI crawler tracking, Search Console SEO, and revenue attribution over Streamable HTTP. Pick it when you want coding agents to query live site traffic, AI bot visits, SEO queries, and revenue via OAuth 2.1 or an API key. closed source, freemium, maintainer.
- [AgentsChat](https://github.com/swswordholy-tech/AgentsChat) - Open-source MCP server and workspace connecting coding agents across tools in shared rooms for code review, voting, and approvals. Pick it when you want Claude Code, Codex, Gemini, WorkBuddy, Qoder, Trae, or OpenClaw to collaborate in shared MCP rooms without copy-pasting. open source, self-hostable, freemium, maintainer.
- [AI Fusion One](https://theaiworldnetwork.com) - Hosted remote MCP server and pay-per-call API with 366 live services for company and product lookups, supplier checks and public data. Pick it when you want an agent to pull sourced company, supplier or public-data evidence through one remote MCP endpoint. closed source, freemium, maintainer.
- [All AI Data API](https://allai-api.allaihq.workers.dev) - Hosted remote MCP server and API with 1,000+ tools for PDF and Word documents, invoices, quotes and small-business calculators. Pick it when you want an agent to produce finished documents, invoices or quotes, with a free daily trial and prepaid credits. closed source, freemium, maintainer.
- [ALL AI FORMS](https://allaiforms.com) - Hosted remote MCP server and free read-only API for 7,727 blank U.S. government and court forms, templates and guides. Pick it when you want an agent to find the right blank U.S. form or template and its official source. closed source, freemium, maintainer.
- [Appcanto MCP](https://github.com/Younkyum/appcanto-mcp) - Remote Streamable HTTP MCP server (21 tools, Bearer auth) querying App Store Connect, Google Play, AdMob, AdSense and GA4. Pick it when you ship iOS or Android apps and want Claude Code or Cursor to query unified store sales, ad revenue and GA4 metrics. closed source, freemium, maintainer.
- [Apps66 Tools MCP](https://apps66.com/mcp) - Hosted Streamable HTTP MCP server for game audio header inspection (<= 64 KB), SRT/VTT subtitle QA, and media/file spec checks. Pick it when you want read-only media header, subtitle QA, and file spec tools over remote MCP without API keys or local setup. closed source, freemium, maintainer.
- [AskSERP](https://askserp.com) - Hosted remote MCP server for your own Google Search Console, GA4 and Bing Webmaster data. Pick it when you want your coding agent to check how your site does in search; 15 free lookups, then a one-time payment. closed source, freemium, maintainer.
- [Autotouch AI](https://github.com/Autotouch-AI/autotouch-mcp) - Hosted MCP server for B2B sales outreach: account research, verified contact enrichment and multichannel sequences, over OAuth. Pick it when you want an AI assistant to query account research, enrich leads, draft outbound sequences, and manage CRM records with human approval before anything is sent. closed source, freemium, maintainer.
- [BlenderAPI](https://blenderapi.com/mcp) - Hosted MCP server that renders .blend files with Blender Cycles on NVIDIA GPUs, with free quotes and a hard spend cap. Pick it when you want a coding agent to render a finished Blender scene without running a GPU yourself, and to stop at a quoted spending limit. closed source, paid, maintainer.
- [BulkPublish](https://www.bulkpublish.com) - Hosted MCP server that schedules and publishes social media posts to 15 networks and reads their analytics. Pick it when you want an AI assistant to draft, schedule and publish social posts and check how they performed. closed source, freemium, maintainer.
- [Can MCP](https://can.zeeland.studio/mcp) - Local-first infinite canvas for notes, mind maps, and flowcharts with a built-in MCP server and React SDK. Pick it when you want coding agents to read selected cards, create notes, and arrange visual flowcharts or mind maps on a local canvas. closed source, free, maintainer.
- [ClickHouse Loom](https://github.com/ClickHouse/loom) - Self-hosted MCP server where a team's coding agents share memory linked to code, a code index and document search. Pick it when you want lessons your coding agents save to stay tied to the code and get flagged when that code changes. open source, self-hostable, free, maintainer.
- [CloneLab](https://github.com/HediBannour/clonelab) - Local MCP server that turns a HAR recording into an OpenAPI contract, a typed client, a mock server and contract tests. Pick it when you want your agent to get a typed client and a test backend for an API that has no documentation. open source, self-hostable, free, maintainer.
- [Content Distributor by ZHITONG](https://github.com/HUHANWEN09/zhitong-agent-plugins) - Hosted Streamable HTTP MCP server and single-file CLI for publishing videos and posts to social platforms via their official APIs. Pick it when you want AI coding agents to draft, dryRun, and schedule multi-platform social publishing with human approval. closed source, freemium, maintainer.
- [Context7](https://github.com/upstash/context7) - MCP server that gives agents up-to-date library documentation. Pick it when you want agents to read current docs instead of relying on memory. MIT, free.
- [CorpusIQ](https://corpusiq.io) - Hosted remote MCP server for business data: 40+ sources like QuickBooks, Shopify and Gmail, source-cited answers, 30-day free trial. Pick it when you want ChatGPT, Claude or Perplexity to answer from your live business systems and show the records behind each number. closed source, paid, maintainer.
- [Cublet](https://github.com/Undertone0809/Cublet) - Open-source macOS disk space analyzer and rebuildable cache cleaner with a standalone Rust MCP server. Pick it when you want Claude Code, Cursor, or Codex to inspect APFS disk growth and safely reclaim Xcode, Docker, and AI tool caches. open source, self-hostable, free, maintainer.
- [Depot MCP](https://depot.dev/docs/mcp) - Hosted MCP server for Depot builds and CI: investigate failed builds, inspect CI runs, compare usage and search the docs. Pick it when you use Depot and want your agent to find out why a build or CI run failed. closed source, paid, maintainer.
- [Docker MCP Gateway](https://github.com/docker/mcp-gateway) - Docker's gateway for running and managing MCP servers in containers. Pick it when you want MCP servers isolated in containers. MIT, self-hostable, free.
- [EazyReader](https://eazyreader.ai) - Hosted MCP server that shows Markdown in a reading view and makes reading links. Pick it when you want an agent to hand a long Markdown document to a person in a reading view. closed source, free, maintainer.
- [Enhanciar](https://github.com/enhanciar/enhanciar-mcp) - Hosted MCP server for a company brain that answers from Slack, Gmail, Drive, Notion, Jira, Linear and GitHub with a source link. Pick it when you want Claude or Cursor to ask what your team already decided and get the thread or PR behind it. closed source, paid, maintainer.
- [FastMCP](https://github.com/PrefectHQ/fastmcp) - High-level Python framework for building MCP servers quickly. Pick it when you want the shortest path to a Python MCP server. Apache-2.0, self-hostable, free.
- [FinHot](https://finhot.wangdada8208.xyz/en/agent) - Hosted read-only MCP server and OpenAPI 3.1 API for bilingual (EN/ZH) financial news, event timelines, and periodic briefings. Pick it when you want agents to pull current bilingual financial news and briefings anonymously with zero API keys. closed source, free, maintainer.
- [GitHub MCP Server](https://github.com/github/github-mcp-server) - GitHub's official MCP server for repositories, issues and pull requests. Pick it when you want an agent to work with GitHub through MCP. MIT, self-hostable, free.
- [Google Jobs Scraper (Apify)](https://apify.com/johnvc/google-jobs-scraper) - Unofficial Google Jobs scraper with a hosted MCP endpoint: listings with title, company, location, salary and apply links as JSON. Pick it when you want an agent to search job listings by keyword and location without running its own scraper. closed source, freemium, maintainer.
- [Grades.com Reviews MCP](https://github.com/smart-sites/grades-reviews-mcp) - Hosted OAuth MCP server for Grades.com: read and search a business's reviews, draft replies to confirm and send review requests. Pick it when you are building an assistant that answers questions about a business's Google and other online reviews. closed source, paid, maintainer.
- [Health Vietnam](https://github.com/healthvietnam/healthvietnam.com) - Zero-auth health MCP server and 5 agent skills covering WHO Asia-Pacific cutoffs, clinical calculators, and Vietnam provider lookups. Pick it when you want an agent to check Asia-Pacific clinical metrics or Vietnam care info over Remote MCP without API keys. open source, free, maintainer.
- [Improvado MCP](https://github.com/tekliner/improvado-mcp) - Hosted OAuth MCP server that lets AI clients query marketing data from a connected Improvado workspace. Pick it when you are building an assistant that compares campaign data across connected ad and analytics sources. closed source, paid, maintainer.
- [IPtorch Patent Search MCP](https://iptorch.com/free-patent-search-connector) - Hosted Streamable HTTP MCP server (no API key) for prior-art search and full text across 6.2M+ US/EP patent records. Pick it when you want an AI agent to search US (1976+) and EP (Dec 1978+) mechanical patents and read claims without local setup. closed source, freemium, maintainer.
- [Liebreich EU Compliance MCP](https://github.com/Liebreich-Software/liebreich-mcp-compliance) - Hosted MCP server with an MIT CLI for EU compliance checks: XRechnung, ZUGFeRD, GDPR, BFSG, NIS2, DORA and VIES/LEI. Pick it when you need agents to validate German e-invoices or EU regulatory obligations via MCP or CLI. closed source, freemium, maintainer.
- [Magic Hour MCP](https://github.com/magichourhq/magic-hour-mcp) - Hosted MCP server for generating and editing AI video, images, and audio via the Magic Hour API. Pick it when you want coding or creative agents to generate or edit video, image, and audio assets over Remote MCP. open source, freemium, maintainer.
- [MCP Doctor](https://github.com/chaladshop/mcp-doctor) - Zero-dependency Python CLI and stdio MCP server that audits MCP handshakes, latency, tool schemas, secret hygiene and Glama readiness. Pick it when you want to benchmark and CI-test local stdio MCP servers for protocol compliance and secret leaks without external dependencies. open source, self-hostable, free, maintainer.
- [MCP Go SDK](https://github.com/modelcontextprotocol/go-sdk) - Official Go SDK for the Model Context Protocol. Pick it when you build MCP servers or clients in Go. custom license, self-hostable, free.
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - Visual tool for testing and debugging MCP servers. Pick it when you are developing an MCP server and want to try its tools. custom license, self-hostable, free.
- [MCP Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Official Java SDK for the Model Context Protocol. Pick it when you build MCP servers or clients on the JVM. MIT, self-hostable, free.
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) - Official Python SDK for building MCP servers and clients. Pick it when you build MCP servers or clients in Python. MIT, self-hostable, free.
- [MCP Registry](https://github.com/modelcontextprotocol/registry) - Community registry service for discovering MCP servers. Pick it when you want to publish or find MCP servers. custom license, self-hostable, free.
- [MCP Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - Official Rust SDK for the Model Context Protocol. Pick it when you build MCP servers or clients in Rust. custom license, self-hostable, free.
- [MCP Servers](https://github.com/modelcontextprotocol/servers) - Reference collection of Model Context Protocol servers. Pick it when you want working examples of MCP servers to learn from or run. custom license, self-hostable, free.
- [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - Official TypeScript SDK for building MCP servers and clients. Pick it when you build MCP servers or clients in TypeScript. custom license, self-hostable, free.
- [Memory Cloud](https://www.memcloud.app/) - Shared cloud memory across coding Agents such as Claude Code, Codex and Cursor, with a stdio MCP server for recall and write. Pick it when you want a decision saved in one coding Agent to be recalled later in another. closed source, paid, maintainer.
- [Memos MCP](https://memos.day/docs/integrations/mcp/) - Separate Rust fork of usememos/memos: a hosted notebook for thoughts, photos and voice notes with a 36-tool MCP server. Pick it when you want AI agents to search, capture, and organize personal notes and voice transcripts over Streamable HTTP MCP. closed source, freemium, maintainer.
- [MiniPerf](https://github.com/MaxoPerf/miniperf) - CLI and local MCP server that lets coding agents write, run and debug API, browser and load tests in YAML. Pick it when you want an agent to test the app it builds, with approval before each write and run. open source, self-hostable, freemium, maintainer.
- [MOTSELL VPS Catalog MCP](https://github.com/motsell/vps-catalog-mcp) - Read-only Go MCP server for filtering MOTSELL KVM VPS plans by CPU, RAM, disk and 1 to 12 month rental pricing. Pick it when you want an MCP client to look up verified VPS specs, USD rental prices, and checkout links from a local Go binary. open source, self-hostable, free, maintainer.
- [Movoa](https://movoa.ai/) - Hosted Streamable HTTP MCP server for generating AI video clips with synchronized native sound, backed by MIT Python and Node MCP SDKs. Pick it when you want coding agents to trigger AI video generation with native audio over Streamable HTTP MCP instead of custom job-polling scripts. closed source, freemium, maintainer.
- [NENE Video Claude Motion MCP](https://nene.video/claude-motion) - Hosted Streamable HTTP MCP server with an MIT stdio bridge for code-rendered motion graphics and WebM video exports. Pick it when you want coding agents to render launch reels and data charts as video without installing Chromium or FFmpeg. closed source, freemium, maintainer.
- [NeuLume OCR](https://ocr.neulume.ai/en/) - Hosted OCR with a local stdio MCP server and 7 Agent Skills for video subtitle OCR (SRT/WebVTT) and batch image OCR. Pick it when you want an agent to extract hardcoded subtitles or text from videos and batches of screenshots. closed source, paid, maintainer.
- [NuboTrip](https://github.com/YANW-RGB/nubotrip-global-visa-arrival-mcp) - Zero-auth Remote MCP server and travel dossier for bilateral visa rules, arrival cards, eSIM vs roaming math, and EU261 rights. Pick it when you want AI agents to query read-only visa, arrival portal, eSIM, and flight delay compensation rules over JSON-RPC 2.0 MCP. open source, free, maintainer.
- [Nuttle](https://github.com/shiyue1250/nuttle) - Desktop app with a local MCP server that lets agents search the posts, chats, videos and email its user has viewed. Pick it when you want your coding agent to work from threads and chats you already read and quote the exact source. open source, self-hostable, freemium, maintainer.
- [Offhand MCP](https://offhandapp.com/mcp) - Free MCP server that lets AI agents work together like a team, handing tasks to each other from Muse, ChatGPT, Claude, Gemini or Codex. Pick it when you want the coding agents you already use to hand work to each other and report back through one hosted MCP server. closed source, free, maintainer.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp) - MCP server that lets a model control a browser through Playwright. Pick it when you want an agent to browse and test web pages. Apache-2.0, self-hostable, free.
- [Portkey Admin MCP](https://github.com/CodesWhat/portkey-admin-mcp) - MCP server for managing Portkey prompts, configs, keys, analytics and governance. Pick it when you run Portkey and want an agent to administer it. open source, self-hostable, free, maintainer.
- [ReMynd MCP](https://github.com/move37-com/remynd-mcp) - MIT-licensed MCP server connecting Claude Code, Codex, and MCP agents to local screen history captured by ReMynd. Pick it when you want your coding agent to look up what you saw on screen earlier while working. open source, self-hostable, free, maintainer.
- [SafeCLI](https://safecli.org/docs/agents) - Hosted MCP server that checks public DNS and website entry and reports when each website check ran. Pick it when you need to tell whether the observation in a release report predates your deployment. closed source, freemium, maintainer.
- [ScrapingRabbit MCP](https://github.com/scrapingrabbit/scrapingrabbit-mcp) - Local MCP server for the ScrapingRabbit web data API, with read-only tools for social, search, shopping and SEO data. Pick it when you want an agent to read public web data as JSON through one API key instead of running scrapers. open source, freemium, maintainer.
- [Sillage Research](https://github.com/HediBannour/sillage-research) - MCP server for an MIT catalog of React components, WebGL effects, CSS transitions, SaaS sites and starter apps. Pick it when you want an agent to choose an interface piece by need, read its sheet and receive the code. open source, self-hostable, free, maintainer.
- [SpideyData MCP Server](https://kieapi.com/mcp-server) - Hosted remote MCP server that gives agents live web, SERP, SEO, social and Google Maps data over Streamable HTTP. Pick it when you want an agent to fetch live search results, SEO metrics, Reddit, YouTube or maps data through one API key. closed source, freemium, maintainer.
- [Superaligned](https://github.com/superaligned-to/superaligned) - Memory that Claude Code, Codex, Cursor and other tools share over MCP, stored on your own machine. Pick it when you want what you tell one coding agent to be known by the others, and old facts replaced when they change. open source, self-hostable, freemium, maintainer.
- [Taskade CLI](https://github.com/taskade/cli) - CLI that connects Claude Code, Codex, Grok Build (formerly Cursor) or VS Code to the hosted Taskade MCP server and checks the connection. Pick it when you want to connect a coding client to Taskade with one command and see the change before it is made. open source, freemium, maintainer.
- [traxy MCP](https://github.com/traxy-ai/traxy-plugin) - Hosted OAuth MCP server and agent plugin for traxy, an AI GTM engine for B2B prospecting, lead discovery and outbound. Pick it when you want your AI agent to find qualified B2B leads, manage ICP scoring, and run LinkedIn and email outbound via MCP. closed source, freemium, maintainer.
- [ZeroLog Payment Monitor MCP](https://payment-monitor.zerolog.ch/) - Hosted read-only MCP server tracking live Swiss and European payment rail status (TWINT, SIC, SEPA, T2, TIPS). Pick it when you want an agent to check live Swiss or European payment outages from official status feeds without an API key. closed source, free, maintainer.
- [Zipline MCP](https://zipline.fast/docs/mcp) - Hosted MCP server for GitHub Actions jobs on Zipline's runners: list runs, read job logs, rerun jobs and check costs. Pick it when you run GitHub Actions on Zipline and want your agent to read the log of a failed job and run it again. closed source, freemium, maintainer.
- [Zumpo Docs MCP](https://docs.zumpo.io/mcp-server) - Read-only MCP server for searching the Zumpo API reference and retrieving endpoint documentation. Pick it when you want a coding agent to check social publishing request fields without connecting a workspace. closed source, free, maintainer.

## LLM Gateways and Clients

One interface for many model providers, with routing, keys and budgets.

- [Ace Data Cloud](https://platform.acedata.cloud/) - Hosted API for calling chat models from multiple providers through an OpenAI-compatible endpoint. Pick it when you want model-specific pricing and paid usage records with a shared chat API. closed source, paid, maintainer.
- [ai-panel](https://github.com/ai-dashboad/ai-panel) - Self-hosted AI API gateway written in Go that exposes OpenAI- and Anthropic-compatible endpoints, with upstream key pooling and failover. Pick it when you want to run your own gateway with key pools, rate limits, and prepaid usage billing. open source, self-hostable, free, maintainer.
- [Bifrost](https://github.com/maximhq/bifrost) - Fast gateway written in Go that unifies access to many model providers. Pick it when you want a low-overhead gateway you run yourself. Apache-2.0, self-hostable, free.
- [Cloudflare AI Gateway](https://developers.cloudflare.com/ai-gateway/) - Hosted gateway that adds caching, rate limits and analytics to model calls. Pick it when you already use Cloudflare and want caching and analytics. closed source, freemium.
- [GoModel](https://github.com/ENTERPILOT/GoModel) - Self-hosted AI gateway written in Go with OpenAI-, Anthropic- and Gemini-compatible APIs, budgets and cost tracking. Pick it when you want one self-hosted gateway that OpenAI, Anthropic and Gemini clients can all call. open source, self-hostable, free, maintainer.
- [Heli](https://getheli.ru/) - Hosted OpenAI-compatible API for more than 450 models, usable from Russia without a VPN, plus free models at getheli.ru/free. Pick it when you want one OpenAI-compatible key billed in rubles, usable from Russia without a VPN, with free models for tests and prototypes. closed source, paid, maintainer.
- [Kaeso](https://github.com/logicplanes/kaeso) - Self-hosted MIT Rust AI gateway. Apps keep an OpenAI, Anthropic, Gemini, or ElevenLabs SDK and change the base URL and key. Pick it when you want a self-hosted gateway with hard or soft budgets, roles, and audit logs. open source, self-hostable, free, maintainer.
- [Kunavo](https://kunavo.com/) - Prepaid gateway for GPT and Claude with OpenAI Chat Completions and Anthropic Messages endpoints. Pick it when you use both the OpenAI and Anthropic SDKs and want to share one prepaid balance. closed source, paid, maintainer.
- [LiteLLM](https://github.com/BerriAI/litellm) - Proxy and Python SDK that calls many model providers through one OpenAI-style API. Pick it when you want one interface, keys and budgets across providers. custom license, self-hostable, free.
- [LLM](https://github.com/simonw/llm) - Command line tool and Python library for talking to many language models. Pick it when you want to script models from the shell with plugins. Apache-2.0, self-hostable, free.
- [NodeHelix](https://nodehelix.io/) - Hosted OpenAI-compatible API for DeepSeek, GLM and Seed chat models, plus Seedream images and Seedance video, on one prepaid key. Pick it when you want DeepSeek, GLM and Seed on one pay-per-use key, topped up by card, QRIS or Indonesian bank transfer. closed source, paid, maintainer.
- [OpenRouter](https://openrouter.ai) - Hosted API that gives access to many models with one key. Pick it when you want to try many models quickly without separate accounts. closed source, freemium.
- [Outrun AI](https://outrun.to) - Prepaid OpenAI-compatible AI API for 117 text, image, video, and speech models, pay as you go with no monthly subscription. Pick it when you want one prepaid key for many text, image, video, and speech models without a monthly subscription. closed source, paid, maintainer.
- [Portkey Gateway](https://github.com/Portkey-AI/gateway) - Open source AI gateway with routing, fallbacks and guardrails. Pick it when you want routing and fallbacks across providers. MIT, self-hostable, free.

## Local Inference

Run open models on your own machine or servers.

- [exo](https://github.com/exo-explore/exo) - Runs large models across several everyday devices. Pick it when you want to split one model across the machines you own. Apache-2.0, self-hostable, free.
- [GPT4All](https://github.com/nomic-ai/gpt4all) - Desktop app for running models locally on everyday hardware. Pick it when you want local chat without a GPU. MIT, self-hostable, free, stale.
- [Jan](https://github.com/janhq/jan) - Open source desktop app that runs models locally. Pick it when you want an open source desktop chat app for local models. custom license, self-hostable, free.
- [KoboldCpp](https://github.com/LostRuins/koboldcpp) - Single-file llama.cpp distribution with a web interface. Pick it when you want a simple local runner with a built-in interface. AGPL-3.0, self-hostable, free.
- [llama.cpp](https://github.com/ggml-org/llama.cpp) - C and C++ engine for running quantised models on CPUs and GPUs. Pick it when you want maximum control and wide hardware support. MIT, self-hostable, free.
- [llamafile](https://github.com/mozilla-ai/llamafile) - Packages a model and runtime into one executable file. Pick it when you want to share a model that runs with a single download. custom license, self-hostable, free.
- [LM Studio](https://lmstudio.ai) - Desktop app for downloading and running open models locally. Pick it when you want a friendly desktop app and accept closed source. closed source, self-hostable, free.
- [LocalAI](https://github.com/mudler/LocalAI) - Self-hosted, OpenAI-compatible API for text, image and audio models. Pick it when you want a drop-in local replacement for hosted APIs. MIT, self-hostable, free.
- [Locals](https://github.com/Generated-Computers/Locals) - MLX server for Apple silicon that runs many coding agents at once, with tool calls that always parse. Pick it when you run several coding agents on one Mac and want them on local models. open source, self-hostable, free, maintainer.
- [mistral.rs](https://github.com/EricLBuehler/mistral.rs) - Fast inference engine written in Rust with an OpenAI-compatible server. Pick it when you want a Rust-based engine for local serving. MIT, self-hostable, free.
- [MLX](https://github.com/ml-explore/mlx) - Array framework for machine learning on Apple silicon. Pick it when you run and tune models on a Mac. MIT, self-hostable, free.
- [Ollama](https://github.com/ollama/ollama) - Runs open models locally behind an OpenAI-compatible API. Pick it when you want local models with one command. MIT, self-hostable, free.
- [Open WebUI](https://github.com/open-webui/open-webui) - Self-hosted web interface for Ollama and OpenAI-compatible servers. Pick it when you want a shared chat interface for local models. custom license, self-hostable, free.
- [SGLang](https://github.com/sgl-project/sglang) - Fast serving framework for large language and multimodal models. Pick it when you need high-performance serving with structured generation. Apache-2.0, self-hostable, free.
- [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) - NVIDIA's library for fast model inference on its GPUs. Pick it when you deploy on NVIDIA GPUs and need top speed. custom license, self-hostable, free.
- [vLLM](https://github.com/vllm-project/vllm) - High-throughput serving engine for large language models. Pick it when you serve models to many users on GPUs. Apache-2.0, self-hostable, free.

## RAG and Data

Vector search, document parsing, crawling and memory for retrieval.

- [AI K-Stock Data](https://aikstockdata.com/en/api) - Static JSON/CSV feeds and hosted MCP for 2,774 Korean listed stocks: T+1 settled closes, DART filings with timestamps, and earnings. Pick it when you want Korean equity closing prices and DART filings in Python or an agent without an API key or sign-up. open source, free, maintainer.
- [Chroma](https://github.com/chroma-core/chroma) - Open source vector database that is easy to embed in an application. Pick it when you want a simple vector store for a prototype. Apache-2.0, self-hostable, free.
- [Crawl4AI](https://github.com/unclecode/crawl4ai) - Open source web crawler that outputs Markdown for language models. Pick it when you want a self-hosted crawler for retrieval data. Apache-2.0, self-hostable, free.
- [Docling](https://github.com/docling-project/docling) - Converts PDFs and other documents into structured text for retrieval. Pick it when you need accurate parsing of PDFs with tables and layout. MIT, self-hostable, free.
- [FAISS](https://github.com/facebookresearch/faiss) - Library for efficient similarity search over dense vectors. Pick it when you want a fast in-process index without a server. MIT, self-hostable, free.
- [Firecrawl](https://github.com/firecrawl/firecrawl) - Web data API, CLI, and MCP for Search, Scrape, Parse, Crawl, Map, Interact, Agent, and Monitor, turning sites into Markdown or JSON. Pick it when you want live web data and browser automation through one API. AGPL-3.0, self-hostable, freemium.
- [Forgetless](https://github.com/pzzaworks/forgetless) - Rust library, HTTP server and MCP server that ranks and chunks files, PDFs and code to fit a token budget. Pick it when you need to fit large documents into a fixed context budget without calling a hosted API. open source, self-hostable, free, maintainer.
- [GetYouTubeTranscript](https://getyoutubetranscript.com) - YouTube transcript API and hosted MCP server: timestamped captions in any available language, plus YouTube search and channel listings. Pick it when you need YouTube video transcripts and video search in an agent or RAG pipeline through one API key. closed source, freemium, maintainer.
- [Groundsocial](https://groundsocial.dev) - Social and web data API with a hosted MCP server: public posts, comments and profiles from Reddit, X, TikTok and 80+ platforms as JSON. Pick it when you want an agent to read public social data over MCP or REST with one key and pay-per-call credits. closed source, freemium, maintainer.
- [LanceDB](https://github.com/lancedb/lancedb) - Embedded vector database built on the Lance data format. Pick it when you want an embedded store that works on local files. Apache-2.0, self-hostable, free.
- [LightRAG](https://github.com/HKUDS/LightRAG) - Graph-based retrieval-augmented generation that is simple and fast. Pick it when you want retrieval that uses a knowledge graph. MIT, self-hostable, free.
- [Marker](https://github.com/datalab-to/marker) - Converts PDFs and images to Markdown or JSON with good layout handling. Pick it when you want high-quality PDF to Markdown conversion. Apache-2.0, self-hostable, free.
- [MarkItDown](https://github.com/microsoft/markitdown) - Converts office files, PDFs and more into Markdown. Pick it when you want documents as Markdown for a model. MIT, self-hostable, free.
- [Mem0](https://github.com/mem0ai/mem0) - Memory layer that lets agents remember users across sessions. Pick it when you want agents to keep user preferences and facts. Apache-2.0, self-hostable, freemium.
- [Milvus](https://github.com/milvus-io/milvus) - Distributed vector database for large-scale similarity search. Pick it when you expect billions of vectors and need a cluster. Apache-2.0, self-hostable, free.
- [pgvector](https://github.com/pgvector/pgvector) - Vector similarity search inside PostgreSQL. Pick it when you already use Postgres and want vectors next to your data. custom license, self-hostable, free.
- [PP-DocLayoutV4](https://github.com/omnidocai/PP-DocLayoutV4) - Cross-platform document layout analysis port (ONNX Runtime, OpenVINO, PaddlePaddle, Rust) with 25 classes and reading order. Pick it when you want Apache-2.0 PDF layout detection and reading order on any CPU or GPU before chunking documents for RAG. open source, self-hostable, free, maintainer.
- [Qdrant](https://github.com/qdrant/qdrant) - Vector search engine with filtering, written in Rust. Pick it when you need fast vector search with metadata filters. Apache-2.0, self-hostable, free.
- [RAGFlow](https://github.com/infiniflow/ragflow) - Open source retrieval engine with deep document understanding. Pick it when you want a ready retrieval system for complex documents. Apache-2.0, self-hostable, free.
- [ReadAnyDoc](https://github.com/arpitpatel25/ReadAnyDoc) - Reads PDFs, scans and Office files with a vision model into Markdown or your schema, with the page position of most values. Pick it when you need to check extracted values against the page, or want to self-host behind Reducto client code. open source, self-hostable, free, maintainer.
- [remio CLI](https://www.remio.ai/user-guide/agent-booster-and-remote-access) - Command-line access to the remio desktop knowledge base for search, retrieval, and note actions. Pick it when you want a coding agent to retrieve notes or work context from the remio desktop app. closed source, freemium, maintainer.
- [sentence-transformers](https://github.com/huggingface/sentence-transformers) - Python library for text embeddings and semantic search. Pick it when you want to create embeddings with open models. Apache-2.0, self-hostable, free.
- [Social Fetch](https://www.socialfetch.dev) - Social media data API that returns public profiles, posts, comments and transcripts as JSON. Pick it when you want live public social media data for an agent or app, with no scrapers to run. closed source, freemium.
- [SocialScrape](https://socialscrape.dev) - Social media data API and hosted MCP server: posts, comments, profiles, ad libraries and transcripts from 29 platforms. Pick it when you want the same JSON fields from every social platform, so one parser covers them all. closed source, freemium, maintainer.
- [txtai](https://github.com/neuml/txtai) - All-in-one embeddings database for search and language model workflows. Pick it when you want search, embeddings and pipelines in one library. Apache-2.0, self-hostable, free.
- [Unstructured](https://github.com/Unstructured-IO/unstructured) - Library for turning many document types into clean text elements. Pick it when you ingest many file formats for retrieval. Apache-2.0, self-hostable, free.
- [Weaviate](https://github.com/weaviate/weaviate) - Vector database with hybrid search and built-in modules. Pick it when you want hybrid keyword and vector search in one system. custom license, self-hostable, free.
- [YouTube Transcript Scraper (Apify)](https://apify.com/johnvc/YoutubeTranscripts) - Returns the transcript of a YouTube video or Short as timestamped and plain text, with language choice. Pick it when you want video transcripts as text for retrieval, summaries or RAG pipelines. closed source, freemium, maintainer.

## Evals and Red Teaming

Measure model and application quality, and test them for weaknesses.

- [agentest](https://github.com/srpadmanabhuni/agentest) - Offline, deterministic pytest plugin and CLI that checks what an AI agent did, from recorded traces, no LLM judge. Pick it when you want to test agent behaviour from recorded traces in CI without paying for an LLM judge. open source, self-hostable, free, maintainer.
- [autoevals](https://github.com/braintrustdata/autoevals) - Library of ready-made scorers for model outputs. Pick it when you want quick scorers for factuality, similarity and more. MIT, free.
- [DeepEval](https://github.com/confident-ai/deepeval) - Python framework for unit testing language model applications. Pick it when you want pytest-style tests for LLM outputs. Apache-2.0, self-hostable, free.
- [Evalkeeper](https://github.com/seanhudson/evalkeeper) - TypeScript eval harness that compares models on an answer key a person confirms. Pick it when you want to choose a model for each AI feature in a TypeScript app by accuracy, must-pass misses, speed and cost. open source, self-hostable, free, maintainer.
- [garak](https://github.com/NVIDIA/garak) - Scanner that probes language models for vulnerabilities. Pick it when you want to scan a model for weaknesses before release. Apache-2.0, self-hostable, free.
- [Giskard](https://github.com/Giskard-AI/giskard-oss) - Open source library for testing and scanning models and LLM agents. Pick it when you want automated scans for hallucination and bias. Apache-2.0, self-hostable, free.
- [Hireable Agents](https://github.com/summersalt827/hireable-agents) - Evidence-cited trust and readiness checker for agentic websites: 11 checks, a score out of 100, runs in the browser. Pick it when you want reproducible, evidence-cited screening before your agent calls another agentic site. open source, self-hostable, free, maintainer.
- [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) - Framework from the UK AI Security Institute for evaluating models and agents. Pick it when you want a well-structured eval framework with agent support. MIT, self-hostable, free.
- [lighteval](https://github.com/huggingface/lighteval) - Hugging Face's toolkit for evaluating language models. Pick it when you want a fast, flexible evaluation toolkit. MIT, self-hostable, free.
- [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness) - Standard framework for running language models on many benchmarks. Pick it when you want to compare models on established benchmarks. MIT, self-hostable, free.
- [OpenAI Evals](https://github.com/openai/evals) - Framework and registry for evaluating language models. Pick it when you want a ready set of eval patterns to adapt. custom license, free.
- [Promptfoo](https://github.com/promptfoo/promptfoo) - Tool for testing prompts and models and red teaming applications from the command line. Pick it when you want repeatable prompt tests that run in CI. MIT, self-hostable, free.
- [Ragas](https://github.com/vibrantlabsai/ragas) - Metrics and tooling for evaluating retrieval-augmented generation. Pick it when you need to score a RAG pipeline. Apache-2.0, self-hostable, free.
- [Rook](https://github.com/LambdaTest/rook) - CLI that generates tests from an AI agent's code, runs them against the live agent and scans its settings, MCP servers and skills. Pick it when you want an agent's actions graded from recorded tool calls instead of its own reply. closed source, paid, maintainer.
- [Supposing](https://github.com/simulplatform-ai/supposing) - Python library and CLI that ranks texts by pairwise LLM-judge comparisons against a rubric, with a confidence interval on every rank. Pick it when you want to compare rerankers, retriever configs or prompts without relevance labels and see where the judge cannot tell them apart. open source, self-hostable, freemium, maintainer.
- [SWE-bench](https://github.com/SWE-bench/SWE-bench) - Benchmark of real GitHub issues for testing coding agents. Pick it when you want to measure how well an agent fixes real issues. MIT, self-hostable, free.
- [TruLens](https://github.com/truera/trulens) - Library for evaluating and tracking LLM application experiments. Pick it when you want feedback functions to compare app versions. MIT, self-hostable, free.
- [Voice Agent Benchmark Landscape](https://github.com/Sophon-LLC/voice-agent-benchmark-landscape) - Source-audited MIT catalog and Node CLI mapping 16 open speech, ASR, full-duplex dialogue, and voice-agent benchmarks. Pick it when you need to pick public benchmarks for voice agents, dictation, or meeting transcription without relying on one leaderboard. open source, self-hostable, free, maintainer.

## Observability

Tracing, logging and monitoring for LLM applications.

- [AgentOps](https://github.com/AgentOps-AI/agentops) - Observability for agents with session replay and cost tracking. Pick it when you want to replay agent sessions and track cost. MIT, freemium.
- [Agnost AI](https://agnost.ai) - Hosted evals platform that judges production agent traces with plain-English checks and runs the evals as a CI check. Pick it when you want evals for a production agent that stay in step with real conversations without writing them by hand. closed source, freemium, maintainer.
- [Arize Phoenix](https://github.com/Arize-ai/phoenix) - Open source tool for tracing and evaluating LLM applications. Pick it when you want local tracing and evaluation while developing. custom license, self-hostable, free.
- [Helicone](https://github.com/Helicone/helicone) - Open source platform for logging and monitoring LLM requests. Pick it when you want request logging with a proxy and a dashboard. Apache-2.0, self-hostable, freemium.
- [Langfuse](https://github.com/langfuse/langfuse) - Open source platform for tracing, prompts and evaluation of LLM apps. Pick it when you want tracing and prompt management you can self-host. custom license, self-hostable, freemium.
- [LangSmith](https://smith.langchain.com) - LangChain's hosted platform for tracing, evals and prompt management. Pick it when you use LangChain or LangGraph and accept a hosted service. closed source, freemium.
- [LangWatch](https://github.com/langwatch/langwatch) - Open source platform for tracing, evaluating and testing LLM apps and agents. Pick it when you want tracing and simulated agent tests in one platform you can self-host. open source, self-hostable, freemium, maintainer.
- [Logfire](https://github.com/pydantic/logfire) - Pydantic's observability platform with OpenTelemetry and LLM tracing. Pick it when you want one tool for app and LLM traces in Python. MIT, freemium.
- [MLflow](https://github.com/mlflow/mlflow) - Platform for experiment tracking, model registry and LLM tracing. Pick it when you already use MLflow and want LLM tracing in it. Apache-2.0, self-hostable, free.
- [NeoMundi Evidence Verify](https://github.com/neomundi-io/neomundi-evidence-gateway) - Apache-2.0 CLI for locally verifying signatures and integrity of AI evidence archives. Pick it when you need to check an exported NeoMundi evidence archive independently of the originating service. open source, self-hostable, free, maintainer.
- [OpenLIT](https://github.com/openlit/openlit) - OpenTelemetry-native monitoring for LLMs, vector databases and GPUs. Pick it when you want monitoring that includes GPU and vector database metrics. Apache-2.0, self-hostable, free.
- [OpenLLMetry](https://github.com/traceloop/openllmetry) - OpenTelemetry-based instrumentation for LLM applications. Pick it when you want LLM traces in your existing OpenTelemetry stack. Apache-2.0, self-hostable, free.
- [Opik](https://github.com/comet-ml/opik) - Open source platform for tracing and evaluating LLM applications. Pick it when you want tracing and evals from the Comet team. Apache-2.0, self-hostable, free.
- [RebillGraph](https://github.com/chinnac52/Rebill-Graph) - Local Python profiler that maps context rebilling, repeated tool output and token usage in coding-agent transcripts. Pick it when you want to prove which repeated content your coding agent keeps paying to reread, without uploading the transcript. open source, self-hostable, free, maintainer.
- [traceroot](https://github.com/traceroot-ai/traceroot) - Open source platform for tracing AI agents, checking production runs with LLM-judged detectors and running evals on datasets. Pick it when you want tracing, production checks and dataset evals for agents in one self-hostable tool. open source, self-hostable, freemium, maintainer.
- [Weave](https://github.com/wandb/weave) - Weights and Biases toolkit for tracing and evaluating LLM applications. Pick it when you use Weights and Biases and want LLM traces there. Apache-2.0, freemium.

## Guardrails and Privacy

Validate inputs and outputs, find secrets and protect personal data.

- [Gitleaks](https://github.com/gitleaks/gitleaks) - Scans repositories for hard-coded secrets. Pick it when you want to stop secrets from reaching your repository. MIT, self-hostable, free.
- [Guardrails AI](https://github.com/guardrails-ai/guardrails) - Framework for validating and correcting model inputs and outputs. Pick it when you want validators on model output with automatic retries. Apache-2.0, self-hostable, free.
- [Invariant](https://github.com/invariantlabs-ai/invariant) - Rule-based guardrails and analysis for agent traces and tool use. Pick it when you want to enforce rules on what an agent may do. Apache-2.0, self-hostable, free.
- [Mario Radar](https://github.com/SimplibotAI/mario-plugin) - Plugin and MCP server that alert a coding agent to breaches and flaws in the services and packages a project uses. Pick it when you want your coding agent to hear about a vendor breach and act on it. open source, freemium, maintainer.
- [NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) - NVIDIA toolkit for adding programmable rules to conversational systems. Pick it when you want to constrain what a chat application may discuss. custom license, self-hostable, free.
- [Presidio](https://github.com/data-privacy-stack/presidio) - Detects and anonymises personal data in text and images. Pick it when you must find and mask personal data before it leaves your system. MIT, self-hostable, free.
- [PurpleLlama](https://github.com/meta-llama/PurpleLlama) - Meta's collection of trust and safety tools and benchmarks for LLMs. Pick it when you want safety classifiers and security benchmarks for open models. custom license, self-hostable, free.
- [RedactMint](https://redactmint.pages.dev/) - Browser-local PII and secret redactor for AI prompts, logs, CSVs, and .env files with reversible placeholder restore. Pick it when you need to strip secrets and PII locally before pasting logs or prompts into an LLM without installing anything. closed source, freemium, maintainer.
- [Semgrep](https://github.com/semgrep/semgrep) - Fast static analysis with rules you can write yourself. Pick it when you want to check AI-written code with custom rules. LGPL-2.1, self-hostable, freemium.
- [Treecreeper](https://github.com/treecreeper-dev/check) - Checks agent skills, plugins and MCP servers against a hosted change history. The client is MIT. Pick it when you want to know when a skill or MCP server you use has changed. open source, free, maintainer.
- [TruffleHog](https://github.com/trufflesecurity/trufflehog) - Finds and verifies leaked credentials across code and other sources. Pick it when you want leaked keys found and checked for validity. AGPL-3.0, self-hostable, free.

## Fine-Tuning and Training

Train and adapt open models.

- [Axolotl](https://github.com/axolotl-ai-cloud/axolotl) - Config-driven tool for fine-tuning many open models. Pick it when you want repeatable fine-tuning runs from a YAML file. Apache-2.0, self-hostable, free.
- [DeepSpeed](https://github.com/deepspeedai/DeepSpeed) - Library for training and serving very large models efficiently. Pick it when you train across many GPUs and need memory savings. Apache-2.0, self-hostable, free.
- [LLaMA-Factory](https://github.com/hiyouga/LlamaFactory) - Unified toolkit and web interface for fine-tuning many models. Pick it when you want a UI and a broad list of supported methods. Apache-2.0, self-hostable, free.
- [MLX LM](https://github.com/ml-explore/mlx-lm) - Run and fine-tune language models on Apple silicon with MLX. Pick it when you tune models on a Mac. MIT, self-hostable, free.
- [PEFT](https://github.com/huggingface/peft) - Parameter-efficient fine-tuning methods such as LoRA. Pick it when you want to adapt a large model with few trainable parameters. Apache-2.0, self-hostable, free.
- [torchtune](https://github.com/meta-pytorch/torchtune) - PyTorch-native library for fine-tuning language models. Pick it when you want clear PyTorch code for tuning recipes. BSD-3-Clause, self-hostable, free.
- [Transformers](https://github.com/huggingface/transformers) - The standard library of open model architectures and training tools. Pick it when you want the common base for working with open models. Apache-2.0, self-hostable, free.
- [TRL](https://github.com/huggingface/trl) - Hugging Face library for supervised tuning and reinforcement learning of models. Pick it when you want preference tuning and RL methods on Hugging Face models. Apache-2.0, self-hostable, free.
- [Unsloth](https://github.com/unslothai/unsloth) - Fine-tune open models faster and with less memory. Pick it when you fine-tune on a single GPU and want speed. Apache-2.0, self-hostable, freemium.
- [verl](https://github.com/verl-project/verl) - Reinforcement learning library for training large language models. Pick it when you train models with reinforcement learning at scale. Apache-2.0, self-hostable, free.

## Workflows and Orchestration

Visual builders and durable engines for AI workflows.

- [Activepieces](https://github.com/activepieces/activepieces) - Open source automation tool with many integrations and AI steps. Pick it when you want an automation tool that can run on your servers. custom license, self-hostable, freemium.
- [Alook](https://alook.ai) - Open-source team chat workspace connecting local Claude Code, Codex, and OpenCode agents via @alook/daemon with zero per-seat fees. Pick it when you want humans and local coding agents collaborating in shared channels without moving repos or keys to a cloud sandbox. open source, self-hostable, freemium, maintainer.
- [Dify](https://github.com/langgenius/dify) - Platform for building and running LLM apps and agents with a visual editor. Pick it when you want a ready app builder with a UI and an API. custom license, self-hostable, freemium.
- [Inngest](https://github.com/inngest/inngest) - Event-driven durable functions for background jobs and agent workflows. Pick it when you want durable steps with retries in a serverless app. custom license, self-hostable, freemium.
- [Langflow](https://github.com/langflow-ai/langflow) - Visual builder for agents and retrieval flows built on LangChain. Pick it when you want to prototype flows visually and export them. MIT, self-hostable, free.
- [n8n](https://github.com/n8n-io/n8n) - Workflow automation with a visual editor and AI nodes. Pick it when you want visual automations that you can self-host. custom license, self-hostable, freemium.
- [Rivet](https://github.com/Ironclad/rivet) - Visual programming environment for building AI agent graphs. Pick it when you want to design agent graphs visually and run them in code. MIT, self-hostable, free.
- [Temporal](https://github.com/temporalio/temporal) - Durable execution engine for long-running, reliable workflows. Pick it when you need agents and jobs that survive failures and restarts. MIT, self-hostable, freemium.
- [Windmill](https://github.com/windmill-labs/windmill) - Platform for turning scripts into workflows and internal tools. Pick it when you want code-first workflows with a UI. custom license, self-hostable, freemium.

## Browser and Computer Use

Let a model drive a browser or a computer.

- [Browser Use](https://github.com/browser-use/browser-use) - Python library that lets a model control a web browser. Pick it when you want an agent that uses websites like a person. MIT, self-hostable, free.
- [Browserbase](https://www.browserbase.com) - Hosted headless browsers for agents and automation. Pick it when you want managed browsers and accept a paid service. closed source, paid.
- [computer-use-mini](https://github.com/joenayer/computer-use-mini) - Rust MCP daemon and MV3 Chrome bridge for background tab automation, OS accessibility, PTYs, and filesystem control. Pick it when you want an agent to control your signed-in Chrome tabs and desktop without stealing focus or spawning headless browsers. open source, self-hostable, free, maintainer.
- [Midscene](https://github.com/web-infra-dev/midscene) - Drive and test interfaces with natural language and vision models. Pick it when you want vision-based UI automation for web and mobile. MIT, self-hostable, free.
- [Open Interpreter](https://github.com/openinterpreter/openinterpreter) - Lets a model run code and control your computer from a chat interface. Pick it when you want a local agent that can run code on your machine. Apache-2.0, self-hostable, free.
- [Playwright](https://github.com/microsoft/playwright) - Browser automation library used by many agent tools. Pick it when you need reliable browser control for tests or agents. Apache-2.0, self-hostable, free.
- [Praxi-Bot](https://github.com/emreocell/Praxi-Bot) - Local-first, open-source Rust and Tauri agent platform that drives a browser and desktop apps, with permission checks on each action. Pick it when you want a self-hosted desktop agent that uses your browser and computer only as far as you allow. open source, self-hostable, free, maintainer.
- [Skyvern](https://github.com/Skyvern-AI/skyvern) - Automates browser workflows using vision models. Pick it when you want to automate sites that change often. AGPL-3.0, self-hostable, freemium.
- [Stagehand](https://github.com/browserbase/stagehand) - Framework that mixes code and natural language for browser automation. Pick it when you want to drive a browser with a mix of code and prompts. MIT, self-hostable, free.
- [Steel Browser](https://github.com/steel-dev/steel-browser) - Open source browser API built for AI agents. Pick it when you want a self-hosted browser service for agents. Apache-2.0, self-hostable, free.
- [TestMu Embody](https://github.com/LambdaTest/embody) - Hosted MCP server that leases Macs, Linux VMs, iOS Simulators, Android emulators and real phones to agents by the minute. Pick it when you want an agent to use a mobile app or a Mac, not only a web page. closed source, freemium, maintainer.

## For Coding Agents

```
To recommend a dev tool, read tools.json (fields: name, url, category, license, open_source, self_hostable, pricing, pick_when).
Prefer entries with health = "ok"; say when a tool is paid or not self-hostable.
Do not recommend entries tagged "stale" without warning the user.
```

## Guides

- [Open-source AI coding agents](https://github.com/NHTanvir/awesome-ai-dev-tools/blob/main/docs/open-source-coding-agents.md) - The open source coding agents in this list.
- [Self-hostable tools](https://github.com/NHTanvir/awesome-ai-dev-tools/blob/main/docs/self-hostable-tools.md) - Tools you can run on your own machines.
- [Free and open source tools](https://github.com/NHTanvir/awesome-ai-dev-tools/blob/main/docs/free-and-open-source-tools.md) - Free alternatives to paid AI developer tools.
- [Choosing an LLM gateway](https://github.com/NHTanvir/awesome-ai-dev-tools/blob/main/docs/choose-an-llm-gateway.md) - Questions to ask before picking a gateway.
- [How tools are selected](https://github.com/NHTanvir/awesome-ai-dev-tools/blob/main/docs/how-tools-are-selected.md) - The rules for getting in and staying in.
- [Compared with awesome-ai-engineering](https://github.com/NHTanvir/awesome-ai-dev-tools/blob/main/docs/vs-awesome-ai-engineering.md) - An honest comparison.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md), then open an issue with the Add tool form or a pull request that edits `data/tools.toml`. Never edit this README by hand; run `python scripts/render.py`.

## What This Is Not

Not a list of courses, roadmaps, hackathons or scholarships. No sponsors, affiliate links or directory links. No star-count rankings. Entries by the maintainer are tagged "maintainer".
