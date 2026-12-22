## 9.6 Chapter Summary

**The Gateway verifies identity and decides routing and permissions. After a disconnect, a retry, or a change of device, authenticate again and reload state instead of relying on earlier assumptions.**

### 9.6.1 Key Takeaways

- The five planes divide responsibilities, not processes. One Gateway forms a single trust boundary.
- The control plane selects an agent and session from the host configuration. Tool policy and approvals affect individual calls and cannot replace authentication at the entry point.
- A client receives `connect.challenge` before sending a signed `connect`. Its actual permissions are listed in `hello-ok.auth.scopes`.
- When an outcome is unknown, retry with the original `idempotencyKey`. When `seq` has a gap, reload state.
- Device pairing and channel pairing approve different things. Revoking a token does not delete the pairing record.

### 9.6.2 Self-Check

- How does OpenClaw decide which agent and session handle a channel message?
- What must a client resubscribe to after reconnecting? How can it resend a request with an unknown outcome without starting a second run?
- If a paired phone is lost, which steps should you take, and in what order?

### 9.6.3 Coming Up Next

[Chapter 10](../10_agent_loop/README.md) covers the Agent Loop: queuing, prompt assembly, tool execution, and streaming output.

---

> [!NOTE]
> Found an error or have a suggestion? Open an [Issue](https://github.com/yeasy/openclaw_guide/issues) or submit a [PR](https://github.com/yeasy/openclaw_guide/pulls).
