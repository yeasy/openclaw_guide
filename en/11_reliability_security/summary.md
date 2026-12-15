## 11.5 Chapter Summary

Explicit rules for selecting credentials make failover across multiple keys auditable. Fallback and cooldowns limit the impact of temporary failures. Tool policies and sandboxes set predictable boundaries for high-risk capabilities. Diagnostics and auditing make it possible to reconstruct every decision to allow or deny an action.

### 11.5.1 Key Takeaways

- Manage multiple keys explicitly. Inject keys through the environment, select them by explicit identifiers, and use staged rollouts with rollback points for rotation.
- Make fallback decisions explainable. Route failures by error type and record the trigger, matching rule, and fallback target to prevent silent switches.
- Use cooldowns to contain failures. Cooldown windows prevent retries from amplifying failures. Use probes to guide recovery before restoring full traffic.
- Coordinate all four layers of guardrails. Tool policies determine whether an action is allowed, sandboxes determine where it runs, approvals determine whether high-risk actions can proceed, and audits establish what happened and whether it can be traced.

### 11.5.2 Self-Assessment

- [ ] Can you explain what the system does when a key fails, a rate limit is reached, or a request times out, and identify the evidence for each action?
- [ ] Can you trigger fallback through fault injection and verify the matching rule and cooldown window in the logs?
- [ ] Are high-risk tools restricted by default, explicitly enabled only for controlled entry points or agents, and easy to disable again quickly?

### 11.5.3 Coming Up Next

[Chapter 12](../12_extension_engineering/README.md) covers plugin development and production deployment. It explains how to bring extensions under policy controls, build testable and replayable engineering workflows, and prepare a checklist for deployment and rollback.

---

> [!NOTE]
> Found an error or have a suggestion? Open an [Issue](https://github.com/yeasy/openclaw_guide/issues) or submit a [PR](https://github.com/yeasy/openclaw_guide/pulls).
