## 15.3 Chapter Summary

The decision trees cover six common sources of trouble in OpenClaw deployments, from startup and message delivery to model calls, tool execution, session memory, and degraded performance.

### Key Points

- **Branching diagnosis**: Each decision tree branches by symptom to narrow down the cause step by step. Key branches include commands for gathering evidence and lead to specific remedies.
- **Start with `openclaw doctor`**: Use `doctor` to validate, migrate, and repair configurations. The `--deep` option primarily adds scans for additional Gateway installations and system services. It does not provide a one-click, in-depth diagnosis of every problem.
- **High concurrency**: Concurrency limits, connection pool exhaustion, queue backlogs, and cascading failures require dedicated diagnostic paths. Pay particular attention to rate-limiting settings and circuit breakers.
- **Prioritize prevention**: Run `openclaw doctor` and `openclaw status --all` weekly, monitor latency and error rates daily, and audit logs and permissions monthly. Use `doctor --deep` / `gateway status --deep` when you suspect duplicate services or leftover system-level components.

### Next Steps

[Chapter 16: Integrating with Major AI Ecosystems](../16_claude_ecosystem/README.md) covers how to connect Claude, OpenAI, and local models, as well as how to coordinate multiple agents. The appendices provide a command reference and a troubleshooting checklist.

---

> **Found an error or have a suggestion?** Submit an [issue](https://github.com/yeasy/openclaw_guide/issues) or a [pull request](https://github.com/yeasy/openclaw_guide/pulls).
