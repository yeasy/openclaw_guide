## 8.6 Chapter Summary

**Unattended operation is safe only when repeated runs cause no duplicate side effects, failures are noticed, and entry points and tool permissions have been locked down and verified before launch.**

### 8.6.1 Key Takeaways

- **Hooks**: Internal hooks only observe and run side actions. Use plugin hooks to block, rewrite, or require approval. Internal hooks must limit their own running time and tolerate repeated triggers.
- **Scheduled jobs**: Built-in Cron prevents concurrent runs of the same job but does not guarantee exactly-once execution, so tasks must still be idempotent. The type of failure determines whether to retry, stop, or hand off to a person.
- **Periodic checks**: Use one job to check several sources, and return `NO_REPLY` when there is nothing to report. Put standing check criteria in the prompt and only temporary content in scratch. Migrate legacy Heartbeat settings with `openclaw doctor --fix`.
- **Remote access**: Prefer SSH tunnels or Tailscale Serve. Treat anyone who can log in to the host over SSH as having local-machine authority.
- **Security baseline**: Start from a locked-down configuration and relax it one setting at a time. Judge `security audit` by its JSON result, not its exit code.

### 8.6.2 Self-Check

- Are all operations that must be blocked handled by plugin hooks, and have you verified what happens when those hooks fail or time out?
- Do scheduled jobs have idempotency keys and safeguards against overlapping runs? Are there clear procedures for routing and escalating failures?
- Are the check criteria for periodic checks in `--message`? Have you configured active hours to prevent late-night notifications?
- Do remote management entry points use strong authentication with credentials that can be revoked quickly? Can you audit the access path?
- Can an agent rewrite its own `openclaw.json`? If it breaks the file, what happens when the Gateway restarts?

### 8.6.3 Coming Up Next

[Chapter 9](../09_gateway_protocol/README.md) covers the Gateway control plane and its protocols, and explains how the control plane supports sessions, events, and idempotency semantics.

---

> [!NOTE]
> Found an error or have a suggestion? Open an [issue](https://github.com/yeasy/openclaw_guide/issues) or submit a [PR](https://github.com/yeasy/openclaw_guide/pulls).
