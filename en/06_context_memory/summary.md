## 6.5 Chapter Summary

**When an agent “forgets,” the cause is usually not the model but information kept in the wrong place. The session decides which history is shared, the context decides what the model sees in this turn, and memory decides which facts are kept long term. When the history grows too long, pruning and compaction keep only part of it.**

### 6.5.1 Key Takeaways

- **Sessions (6.1)**: DMs share the main session by default, so set `session.dmScope` when several people use the agent. Sessions do not reset automatically by default.
- **Context (6.2)**: Put rules that must always hold in workspace files instead of stating them once in chat. Measure usage with `/context` before you adjust anything.
- **Memory (6.3)**: Write only facts that are stable, traceable, and correctable, and put work in progress in daily logs. Name an embedding provider explicitly so that a configuration error shows up at once.
- **Pruning and compaction (6.4)**: Pruning only shortens old tool results, while compaction replaces earlier conversation with a checkpoint. The memory flush before compaction can fail or be skipped, so save important information right away.

### 6.5.2 End-to-End Example

The following example traces one message through the mechanisms in this chapter. All figures are defaults:

1. **Session assignment (6.1)**: Alice sends a DM on Telegram: “Check the Pod restart counts for prod-cluster-us.” This deployment sets `dmScope: "per-channel-peer"`, so the message goes to `agent:main:telegram:direct:<Alice's ID>` instead of the main session.
2. **Context assembly (6.2)**: The Gateway injects workspace files such as `AGENTS.md`, `USER.md`, and `MEMORY.md`, then adds the session’s history.
3. **Memory (6.3)**: `MEMORY.md` says that operations work on `prod-cluster-us` must use the designated service account, so the model picks that account. It finds older details in the daily logs with `memory_search`.
4. **Tool call**: The model runs `kubectl get pods` through `exec`. The output exceeds the limit for a single result, so the session keeps only the truncated content and the path to a file with the full output.
5. **Pruning (6.4)**: Assume that OpenClaw prunes locally in this deployment. A few turns later, the result is no longer within the last three assistant turns, the cache has expired, and usage is above about 30% of the window. The result is cut to its first and last 1,500 characters. If the model needs the details, it can read the file again.
6. **Memory flush and compaction (6.4)**: As usage nears the threshold, a background turn appends the findings to the day’s log. Once the threshold is reached, a checkpoint replaces the earlier conversation, and the cluster and Pod names are kept character for character in its “Exact identifiers” section.

### 6.5.3 Self-Check

- For any message, can you say which session key it goes to and when that session resets?
- Can you use `/context list` to find what takes up the most space and tell whether any file was truncated?
- Can you explain what belongs in `MEMORY.md`, `USER.md`, and the daily logs, and verify that newly written content can be found by search?
- When an agent has lost a piece of information, can you use `/status` and the logs to tell pruning, compaction, and a session reset apart?

### 6.5.4 Coming Up Next

[Chapter 7](../07_multi_agent/README.md) covers channel setup, routing among agents, and collaboration: which agent handles a request and what it can do.

---

> [!NOTE]
> Found an error or have a suggestion? Open an [issue](https://github.com/yeasy/openclaw_guide/issues) or submit a [PR](https://github.com/yeasy/openclaw_guide/pulls).
