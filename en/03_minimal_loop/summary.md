## 3.5 Chapter Summary

**Pass a fixed set of tests locally before adding channels and capabilities. When something fails later, you can then tell which layer caused it.**

### 3.5.1 Key Takeaways

- Baseline: Run fixed test cases in Control UI Chat, where external channels cannot interfere. Repeat the same cases after each change.
- Diagnosis: Check the process and Gateway, channels, models, and logs in that order. Run `doctor --repair` only after you find the cause. A top-level `ok: true` does not show that the Gateway is ready, let alone that a channel is connected.
- Instructions: Write goals, boundaries, and output structure as requirements you can check. Enforce real security limits with tool policies and the sandbox.
- Access boundaries: Device approval controls which clients can connect to the Gateway. Channel policies control which senders can trigger the agent.

### 3.5.2 Self-Check

- Can you repeat the three test cases from Section 3.1 (health check, minimal interaction, and streaming output) and extract the matching `session_id` from `raw` in `logs --json`?
- When a new device opens the Dashboard, which cases are approved automatically and which need explicit approval? Which access paths does device approval not cover?
- When a message gets no reply or fails to trigger the agent, can you name the command to run and the fields to check at each of the four layers?

### 3.5.3 Coming Up Next

[Chapter 4](../04_config_models/README.md) covers configuration and model access, then builds a model selection and failover setup that you can verify.

---

> [!NOTE]
> Found an error or have a suggestion? Open an [issue](https://github.com/yeasy/openclaw_guide/issues) or submit a [PR](https://github.com/yeasy/openclaw_guide/pulls).
