## 4.5 Chapter Summary

**Being able to call a model is only the start. Model access is reliable once you can explain where each setting comes from and have run a failover drill yourself.**

### 4.5.1 Key Takeaways

- Configuration: Check that a setting is in the right scope before you look at precedence. Command-line arguments win for the port, but the configuration file wins for the Gateway token, so no single order fits every setting.
- Provider access: You don’t need `models.providers` when you use a provider plugin’s defaults. A saved auth profile takes precedence over an environment variable, so update the profile when you rotate a key.
- Model selection: Compare quality, cost, latency, and reliability with a fixed set of cases. Fallback models must pass the same cases.
- Failover: OpenClaw retries first, then rotates auth profiles, and finally falls back to another model. An agent with its own primary model but no `fallbacks` does not fall back.

### 4.5.2 A Minimal, Repeatable Setup

Configure a primary model and a fallback model from another provider as shown in [Section 4.4.2](4.4_failover.md), then verify the setup with these commands:

```bash
openclaw config validate
openclaw models status --check
openclaw gateway call models.probe --json --timeout 60000 --params '{"agentId":"main","provider":"openai"}'
openclaw gateway call models.probe --json --timeout 60000 --params '{"agentId":"main","provider":"anthropic"}'
```

When both probes return a `status` of `ok`, run the fallback drill in [Section 4.4.5](4.4_failover.md).

### 4.5.3 Self-Check

- Can you show a setting’s effective value with the four kinds of evidence: path, content, logs, and behavior?
- How does OpenClaw respond to a 401, a 429, a timeout, or a 5xx error?
- In which cases does OpenClaw not fall back even though a default fallback chain is configured?

### 4.5.4 Coming Up Next

[Chapter 5](../05_tools_skills/README.md) covers the tool system, skills, and plugins. It explains how to let an agent take action while keeping its permissions to what it needs.

---

> [!NOTE]
> Found an error or have a suggestion? Open an [issue](https://github.com/yeasy/openclaw_guide/issues) or submit a [PR](https://github.com/yeasy/openclaw_guide/pulls).
