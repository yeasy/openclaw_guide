## 15.3 Chapter Summary

**Find the layer where the failure occurs, gather evidence with commands, change one thing at a time, and verify the fix with a real request.**

### 15.3.1 Key Takeaways

- **Layered diagnosis** (15.1): Check startup, message intake, model calls, tool execution, sessions and memory, and performance in that order. Do not move on until the current layer passes. The symptom and its cause may be in different layers.
- **Failures under high concurrency** (15.2): Start from the error code. For a 429, distinguish a rate limit from an exhausted balance. When a queue backs up, reduce the load first and do not extend timeouts. After the fix, check whether a backlog remains.

### 15.3.2 Self-Check

1. When a bot does not reply, which command tells you whether the message reached the Gateway?
2. Why does a normal result from `openclaw models status` not prove that the model works? How can you test the credentials while the Gateway is running?
3. If a tool does not appear in `/tools verbose`, which settings should you check?
4. If two users’ conversations are getting mixed up, which session setting should you check?
5. When a queue keeps growing, why should you not extend timeouts first?

### 15.3.3 Coming Up Next

[Chapter 16](../16_claude_ecosystem/README.md) covers how to connect Claude, OpenAI, and local models, and how multiple agents work together.

---

> [!NOTE]
> Found an error or have a suggestion? Open an [issue](https://github.com/yeasy/openclaw_guide/issues) or submit a [PR](https://github.com/yeasy/openclaw_guide/pulls).
