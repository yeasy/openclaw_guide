## 1.5 Chapter Summary

### 1.5.1 Key Takeaways

- OpenClaw is a local-first personal assistant you can host yourself. It accepts requests from channels such as Telegram, WhatsApp, and Feishu and performs tasks using local tools.
- OpenClaw connects models to tools, manages identities across channels, and supports recovery and auditing.
- OpenClaw suits asynchronous tasks with several steps and tools. Simpler options may suit teams that only need chat or lack the resources to operate a server. Systems requiring millisecond responses need a different approach.
- The **Gateway** routes requests. The **Agent** decides what to do, a **Tool** performs an action, a **Session** preserves context, and a **Node** connects a device or remote execution endpoint.
- Token costs are easy to underestimate. Use agents only for steps that require natural language understanding, judgment under uncertainty, or multistep reasoning. Implement the rest in deterministic code.

### 1.5.2 Self-Check

After reading this chapter, try answering these questions:

- Can you describe the role of each component in one sentence?
- If you were recommending OpenClaw to a colleague, what problems would you say it solves well? When would you advise against using it?
- What does OpenClaw offer beyond using ChatGPT directly?

### 1.5.3 Coming Up Next

[Chapter 2](../02_setup/README.md) walks you through installation, from checking system prerequisites and choosing an installation method to running the setup wizard and verifying the first run.

---

> Found an error or have a suggestion? Submit an [Issue](https://github.com/yeasy/openclaw_guide/issues) or a [PR](https://github.com/yeasy/openclaw_guide/pulls).
