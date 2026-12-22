## 1.5 Chapter Summary

**OpenClaw suits individuals and small teams that need multistep reasoning, several tools, and several channels, and that are willing to run it themselves. Auditing is on by default, but tool restrictions and command approvals work only once you configure them.**

### 1.5.1 Key Takeaways

- **1.1**: OpenClaw is a local-first personal AI assistant that connects models to tools and channels. Exec approvals are off by default, and sessions must be isolated explicitly when several people use it.
- **1.2**: For question answering, coding, or fixed workflows alone, a dedicated tool is a better fit. Multistep tasks cost noticeably more tokens than ordinary chat, so don’t give the agent work that deterministic code can do.
- **1.3**: The **Gateway** receives and routes messages, the **Agent** reasons and decides, a **Tool** performs operations, a **Session** stores context, and a **Node** connects a device or remote execution environment.
- **1.4**: OpenClaw does not suit multitenant platforms or millisecond real-time systems. Running tools locally doesn’t mean data stays local. That also depends on whether the model, retrieval service, and chat channel are third-party services.

### 1.5.2 Self-Check

- Can you describe the role of the Gateway, Agent, Tool, Session, and Node in one sentence each?
- What does OpenClaw offer beyond using ChatGPT directly, and what does it require of you in return?
- Can two people who don’t trust each other share one Gateway? Why or why not?
- Which steps could send the content of your email to a third party?

### 1.5.3 Coming Up Next

[Chapter 2](../02_setup/README.md) installs OpenClaw and confirms that a model replies normally.

---

> [!NOTE]
> Found an error or have a suggestion? Open an [issue](https://github.com/yeasy/openclaw_guide/issues) or submit a [PR](https://github.com/yeasy/openclaw_guide/pulls).
