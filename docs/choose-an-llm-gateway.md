# How do I choose an LLM gateway?

A gateway sits between your code and model providers. Ask these questions before you pick one.

1. **Do you need to host it?** Open source gateways such as LiteLLM, Portkey Gateway and Bifrost run on your own servers. Hosted ones such as OpenRouter and Cloudflare AI Gateway do not need hosting, but your traffic passes through a third party.
2. **Which providers and features do you need?** Check fallbacks, retries, caching, rate limits, per-key budgets and streaming support.
3. **Where do logs go?** A gateway sees every prompt. Decide where logs are stored and for how long.
4. **How much latency can you add?** Measure with your own traffic. A gateway written in Go or Rust may add less than one written in Python.
5. **Do you want observability in the same tool?** Some gateways include tracing and evaluation, others expect a separate tool.

See the [LLM Gateways and Clients](../README.md#llm-gateways-and-clients) section of the list.
