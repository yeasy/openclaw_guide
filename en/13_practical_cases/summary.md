## 13.4 Chapter Summary

The Feishu group assistant and customer support agent illustrate how to deploy OpenClaw in stages. The industry comparison highlights the additional constraints that apply as a basic workflow moves into production.

### Key Takeaways

Both case studies follow the same approach. First, define a minimal end-to-end workflow and establish what you can verify. Then add capabilities one layer at a time. The `openclaw.json` snippets are design outlines. Before deploying them, validate them against your actual plugins, channel accounts, and schema. Specifically:

- **Incremental configuration**: Start with one agent and one channel. Address one concern at a time (permissions, tools, auditing, or fallback behavior) so you can verify and roll back each change independently.
- **Tool policy safeguards**: Use `tools.deny`/`tools.allow` and `toolsBySender` for fine-grained access control. Deny write operations by default and enable them as needed (see [11.4 Guardrails](../11_reliability_security/11.4_guardrails.md)).
- **Model tiers**: Balance cost and quality by using lightweight models for simple tasks (FAQs and data extraction) and high-capability models for complex tasks (complaint handling and diagnostic reasoning). See [Chapter 14](../14_performance_cost/README.md).
- **Industry adaptation**: Four areas account for the main differences between general and industry-specific designs (compliance review, human review checkpoints, data isolation granularity, and domain knowledge bases). See [Section 13.3](13.3_vertical_industry_cases.md).

### Next Steps

[Chapter 14](../14_performance_cost/README.md) covers performance and cost optimization strategies in depth. [Chapter 15](../15_troubleshooting_trees/README.md) provides troubleshooting decision trees. [Chapter 16](../16_claude_ecosystem/README.md) explores deeper integration with the Claude ecosystem.

---

> **Found an error or have a suggestion?** Open an [issue](https://github.com/yeasy/openclaw_guide/issues) or submit a [PR](https://github.com/yeasy/openclaw_guide/pulls).
