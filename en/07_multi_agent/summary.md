## 7.5 Chapter Summary

**Control over a multichannel, multi-agent system rests on three boundaries: channel policies determine who can trigger it, bindings determine which agent handles a message, and tool policies and sandboxing determine what that agent can do.**

### 7.5.1 Key Takeaways

- **Connecting channels**: Set separate policies for DMs and group chats, starting with pairing, allowlists, and mention requirements. Use different accounts to isolate external and internal entry points.
- **Connecting Feishu**: Have OpenClaw establish the persistent connection first. Then save the event subscription in the Feishu console and publish the app.
- **Routing**: Bindings match from the most specific condition down, and unmatched messages go to the fallback owner. Bindings do not grant access, and workspaces do not enforce isolation.
- **Collaboration**: Subagents suit delegated tasks, and broadcast groups suit responses from several perspectives. Both increase model calls, so limit which agents can be spawned, as well as concurrency, depth, and run time.

### 7.5.2 Self-Check

- For any message, can you identify which agent handled it, explain why, and say where to look if it failed?
- Have you configured allowlists and mention requirements for group chats and verified that they work?
- Can you use `channels status --probe` and `agents list --bindings` to explain why a message was blocked or sent to a particular agent?

### 7.5.3 Coming Up Next

[Chapter 8](../08_automation_ops/README.md) covers automation and operations, including hooks, scheduled jobs, periodic checks, remote access, and a security baseline.

---

> [!NOTE]
> Found an error or have a suggestion? Open an [issue](https://github.com/yeasy/openclaw_guide/issues) or submit a [PR](https://github.com/yeasy/openclaw_guide/pulls).
