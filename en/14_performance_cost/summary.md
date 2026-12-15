## 14.5 Chapter Summary

> **Note**: This chapter uses each provider’s official API prices. AI model prices change frequently. For current rates, see the providers’ official pricing pages:
> - [Official Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)
> - [Official OpenAI pricing](https://openai.com/api/pricing/)

This chapter covered four aspects of performance optimization and cost control: token consumption, inference latency, usage monitoring, and deployment budgets. The approaches draw on OpenClaw’s built-in monitoring capabilities, provider limits, and external controls.

### Key Takeaways

- **Token and context costs** (14.1): Reduce context size by trimming system prompts, assigning tool definitions by agent, and configuring `compaction` and `contextPruning`. Set up model tiers with `agents.defaults.model.primary` / `agents.defaults.model.fallbacks` or `agents.entries.*.model.primary` / `fallbacks`.
- **Latency and throughput optimization** (14.2): Latency has four components: LLM inference, tool I/O, sandbox execution, and orchestrator overhead. To identify bottlenecks, examine model fallback chains, run tools in parallel, and review traces and logs with `/trace on` and `openclaw logs --follow --json`.
- **Usage monitoring and budget control** (14.3): Monitor tokens and costs with interactive and CLI commands such as `/status`, `/usage cost`, `openclaw gateway usage-cost`, and `/compact`, along with the Dashboard’s Usage page. Use provider consoles, external monitoring, or plugins to enforce hard budgets and trigger alerts.
- **Deployment budget templates** (14.4): Illustrative monthly budgets are about $75 for individuals and small teams, $1,500 for midsize deployments, and $35,000 for enterprise deployments. The corresponding subtotals are about $31, $836, and $21,594, with output and caching charges calculated separately. The main variables are model selection and average daily request volume.

### Optimization Checklist

1. Have you established a token usage and cost baseline with `/usage cost`, `openclaw gateway usage-cost`, or Dashboard Usage and supplemented it with provider quota window data from `openclaw status --usage`?
2. Have you trimmed the system prompt to the essentials?
3. Have you configured distinct toolsets and models for different agents?
4. Have you enabled and tuned the `compaction` and `contextPruning` policies?
5. Have you configured a model fallback chain to avoid a single point of failure?
6. Do you have a process for regular cost audits?

### Next Steps

Chapter 15 provides diagnostic decision trees for common failures. Chapter 16 covers in-depth integration with the Claude ecosystem.

---

> **Found an error or have a suggestion?** Open an [Issue](https://github.com/yeasy/openclaw_guide/issues) or submit a [PR](https://github.com/yeasy/openclaw_guide/pulls).
