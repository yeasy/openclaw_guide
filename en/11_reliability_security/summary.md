## 11.5 Chapter Summary

**Reliability depends on replaceable credentials and traceable fallback. Security depends on permission limits at the execution layer. Confirm both by testing.**

### 11.5.1 Key Takeaways

- To rotate a key, add, verify, switch, then revoke. A saved profile takes precedence over an environment variable.
- Cooldowns depend on the failure type. Rate limits follow the time the provider specifies, billing and permanent authentication failures disable a profile for 10 minutes, and failures such as authentication errors and timeouts cool down for 30 seconds to 5 minutes.
- Model fallback has a limited scope. Models that a user selects manually, and agent primary models without `fallbacks`, do not fall back after a failure.
- Tool policies determine whether a tool can be called, sandboxes determine where it runs, approvals determine whether it needs human confirmation first, and auditing records what was called. No single layer guarantees security.

### 11.5.2 Self-Assessment

- [ ] Can you explain how the system handles an invalid key, a rate limit, and a billing failure, and where to find the evidence?
- [ ] Can you trigger fallback through fault injection and check the failure reason and the resulting model in the logs?
- [ ] Are high-risk tools denied by default, enabled only for controlled senders or agents, and quick to disable again?

### 11.5.3 Coming Up Next

[Chapter 12](../12_extension_engineering/README.md) covers plugin development and production deployment.

---

> [!NOTE]
> Found an error or have a suggestion? Open an [Issue](https://github.com/yeasy/openclaw_guide/issues) or submit a [PR](https://github.com/yeasy/openclaw_guide/pulls).
