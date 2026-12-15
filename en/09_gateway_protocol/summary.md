## 9.6 Chapter Summary

The control plane manages access through connection handling and authentication. Idempotency protects against duplicate effects, while pairing establishes which local devices to trust.

### 9.6.1 Key Takeaways

- The Gateway's primary role is to make decisions. Three invariants determine what the system can guarantee: ownership, permissions, and auditing.
- Long-lived WebSocket connections require lifecycle management, including heartbeats, reconnection, recovery, backpressure, and close reasons.
- The system must handle duplicates, losses, and unknown states. `idempotencyKey` makes it safe to retry operations with side effects. A gap in `seq` tells the client to refresh its snapshot.
- Pairing bootstraps trust. It requires a defined authorization scope and lifecycle, along with support for revocation and rotation.

### 9.6.2 Self-Check

- Can you trace the evidence that shows how a message enters through a channel, gets assigned to a session, and is routed?
- Can you explain how to prevent duplicate subscriptions and duplicate execution after reconnection?
- Do you have procedures for practicing revocation and rotation, and can you complete them within the allotted time?

### 9.6.3 Coming Up Next

[Chapter 10](../10_agent_loop/README.md) examines the Agent Loop runtime core and explains how it implements queuing, prompt assembly, tool execution, and streaming output.

---

> [!NOTE]
> Found an error or have a suggestion? Open an [Issue](https://github.com/yeasy/openclaw_guide/issues) or submit a [PR](https://github.com/yeasy/openclaw_guide/pulls).
