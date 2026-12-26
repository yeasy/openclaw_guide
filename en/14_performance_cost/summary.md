## 14.5 Chapter Summary

**Measure where tokens, latency, and money go before you change the configuration, and rely on the provider or an external gateway to enforce spending caps.**

### 14.5.1 Key Takeaways

- **Token and context costs** (14.1): In long sessions, most of the cost comes from resending history. Prompt caching lowers the price, while compaction and pruning reduce the token count. Choosing models by task often has an even larger effect.
- **Latency and throughput optimization** (14.2): Latency consists of LLM inference, tool I/O, sandbox execution, and orchestrator overhead. Chained agents add up inference time, so run independent work in parallel.
- **Usage monitoring and budget control** (14.3): Use `/usage cost` and `openclaw gateway usage-cost` to check costs. `openclaw status --usage` shows only provider quotas. Set an early warning below the budget. Charges for accepted requests may take spending over budget.
- **Deployment budget templates** (14.4): The illustrative total monthly budgets are $75, $1,500, and $35,000, with separate caps on model spending. Once output tokens are included, models are the largest expense for midsize and enterprise deployments.

### 14.5.2 Self-Check

1. How many tokens do the system prompt, tool definitions, and bootstrap files use in your current session, and which command shows this?
2. Does your cache retention match the interval between requests, and what invalidates the cache?
3. What does compaction process, and what does pruning process?
4. When will the provider or LiteLLM reject a request? Could spending exceed the budget before an alert arrives?
5. Do requests to fallback models count toward the limit too?

Model prices change often. Before estimating costs, check the official pricing pages from [Anthropic](https://platform.claude.com/docs/en/about-claude/pricing) and [OpenAI](https://developers.openai.com/api/docs/pricing).

### 14.5.3 Coming Up Next

[Chapter 15](../15_troubleshooting_trees/README.md) explains how to locate common failures layer by layer and how to diagnose failures under high concurrency.

---

> [!NOTE]
> Found an error or have a suggestion? Open an [issue](https://github.com/yeasy/openclaw_guide/issues) or submit a [PR](https://github.com/yeasy/openclaw_guide/pulls).
