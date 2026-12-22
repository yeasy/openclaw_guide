## 13.4 Chapter Summary

**Get one agent, one entry point, and one tool working and verified first. Then add permissions, application tools, and automation one at a time. Change one thing per step so that you can locate and undo problems.**

### 13.4.1 Key Takeaways

- **Feishu group assistant (13.1)**: Use `tools.allow` to limit the available tools, `toolsBySender` to separate engineers from guests, and a cron job to deliver summaries on schedule.
- **Customer support agent (13.2)**: Mask PII before the agent runs. Do not rely on the model alone for escalation. Application tools such as Zendesk require your own plugins.
- **Industry applications (13.3)**: The main differences lie in compliance requirements, human review points, data isolation, and domain knowledge bases. Put mandatory checks where a failure blocks the action.

### 13.4.2 Coming Up Next

[Chapter 14](../14_performance_cost/README.md) covers performance and cost optimization.

---

> [!NOTE]
> Found an error or have a suggestion? Open an [issue](https://github.com/yeasy/openclaw_guide/issues) or submit a [PR](https://github.com/yeasy/openclaw_guide/pulls).
