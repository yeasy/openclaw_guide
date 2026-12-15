## 6.5 Chapter Summary

Session keys determine where state belongs. Context assembly sets priorities and allocates the token budget. Memory files preserve stable facts. Pruning and compaction keep long sessions usable, replayable, and auditable even when the model has limited capacity.

### 6.5.1 Key Takeaways

- Partition sessions before tuning them. Scope, identity linking, and reset policies determine whether conversations overlap, lose continuity, or can be recovered.
- Organize context in layers. Identity comes before knowledge, knowledge before history, and history before tool responses. Structure tool results before feeding them back into context to avoid accumulating raw output.
- Keep memory maintainable. Record only stable facts, along with their sources and last update dates. Put incidental details in daily logs or evidence files.
- Make pruning and compaction verifiable. Pruning primarily limits model input size. Compaction condenses earlier exchanges into an auditable summary. Both should preserve a chain of evidence for replay.

### 6.5.2 End-to-End Example

The following example traces a single message through its lifecycle, bringing together the main concepts from the chapter’s four sections:

1. **Session assignment (6.1)**: Alice sends a message on Telegram: “Check the Pod restart counts for prod-cluster-us.” The system derives the appropriate `sessionKey` from the current channel, peer identity, agent assignment, and session scope rules. The key matches an existing session.
2. **Context assembly (6.2)**: The Gateway assembles the input in priority order. It first applies the relevant inclusion rules to inject project context from files such as AGENTS.md / SOUL.md / IDENTITY.md / USER.md / BOOTSTRAP.md. It then appends the current session’s history retained after compaction and pruning, reserving space for this turn’s tool calls.
3. **Memory retrieval (6.3)**: memory-core injects instructions for using memory tools. The model can call `memory_search` / `memory_get` as needed. When the required conditions are met, active-memory may also add a preprompt, bringing facts such as “Operations and maintenance on prod-cluster-us require a designated service account” into context. `memory_recall` appears only when you select an alternative memory plugin such as LanceDB.
4. **Tool call and result injection**: The model decides to call the `kubectl get pods` tool. The tool returns 50K characters of raw output. The system feeds a concise summary (Pod names + restart counts) back into the session and saves the full result to disk as an evidence file.
5. **Pruning trigger (6.4)**: After several turns, context usage reaches the built-in soft-trim threshold. `contextPruning` trims the raw kubectl output from 3 turns ago to the first and last 1,500 characters. `hardClear` replaces older tool results with placeholders to limit the size of the input sent to the model.
6. **Compaction trigger (6.4)**: As the session approaches the actual threshold of `contextWindowTokens` minus the built-in reserve and `softThresholdTokens`, the pre-compaction memory flush first prompts the agent to write key progress to `memory/2026-03-22.md`. Compaction then condenses earlier exchanges into a summary and saves it to the trace history, preserving references for replay. `softThresholdTokens` specifies how far in advance to start the flush, not a standalone token threshold.

Use `sessionKey` to trace a message through session assignment, context assembly, memory retrieval, tool calls, and pruning or compaction. Each stage has a corresponding `traceId` for replay.

### 6.5.3 Self-Check

- [ ] Can you explain which session key a message maps to and when the session resets?
- [ ] Do you understand the injection order and priority of the four information layers during context assembly?
- [ ] Does input size remain manageable in long sessions? Can you verify pruning and compaction events against the logs?
- [ ] Do memory files follow the maintenance rules for sources, update dates, and retraction? Can you retrieve the entries?
- [ ] Can the task continue after compaction? Can you reproduce the sequence of events through replay?

### 6.5.4 Next Chapter

[Chapter 7](../07_multi_agent/README.md) explains how entry points, bindings, routing rules, and collaboration patterns determine which agent handles a request, what it can do, and how to replay its actions.
