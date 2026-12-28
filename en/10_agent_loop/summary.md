## 10.7 Chapter Summary

**The model only proposes the next step. The runtime decides, based on your configuration, whether to queue it, whether it can run, and whether to retry or stop after a failure. When troubleshooting, find the step where the request stopped, then check the matching records.**

### 10.7.1 Key Takeaways

- The built-in runtime came from Pi. OpenClaw now maintains it and runs it inside the Gateway process. Permission controls, queuing, and failover are OpenClaw’s additions.
- Turns within a session run one at a time. Different sessions are limited by the concurrency of their lanes. By default, a message that arrives during a run is sent into that run (`steer`).
- The system prompt is normally fixed when a session starts, and later changes arrive as appended messages. Neither instructions in the prompt nor markers around external content can replace tool policy, approvals, and sandboxing.
- When a tool result is too long, the model sees only its beginning and end, and the full content is saved to a file. Twenty identical calls in a row end the turn.
- A model request is first retried a limited number of times on the same model. OpenClaw then rotates auth profiles and finally falls back to another model. In v2026.12.18 and later, an API model chosen in the session can still use the configured fallback chain. Choosing a CLI client directly disables fallback.

### 10.7.2 Self-Check

- A user sends another message while the agent is running. What does each of the four queue modes do with it?
- A web page the model fetched tells it to run a command. Which mechanisms only reduce the risk, and which can stop the command?
- The logs contain `model_fallback_decision`. How can you find out why the model failed and whether OpenClaw retried first?

### 10.7.3 Coming Up Next

[Chapter 11](../11_reliability_security/README.md) covers secret management, model fallback configuration, and how tool policy and sandboxing work together.

---

> [!NOTE]
> Found an error or have a suggestion? Open an [issue](https://github.com/yeasy/openclaw_guide/issues) or submit a [PR](https://github.com/yeasy/openclaw_guide/pulls).
