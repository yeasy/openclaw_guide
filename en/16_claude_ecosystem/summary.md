## 16.4 Chapter Summary

OpenClaw can connect to Claude, OpenAI, and local models running on Ollama. MCP extends the tools available to agents, and multi-agent orchestration lets them share complex tasks.

### Key Takeaways

- **Model integration is configuration-driven**. OpenClaw identifies Claude models by `provider/model`. In most cases, after you authenticate with `openclaw onboard`, you only need to set `agents.defaults.model`. You can skip configuring `models.providers` manually.
- **MCP is the standard way to extend the tool set**. Connect to external MCP servers over stdio or Streamable HTTP. SSE is primarily for compatibility with legacy remote MCP servers. MCP tools coexist with OpenClaw's built-in tools, and the model selects from both sets during inference.
- **Multi-agent collaboration supports two architectures**. Deterministic routing based on `agentId`, `accountId`, and `bindings` works well for dividing responsibilities by business domain. Task delegation through `sessions_spawn` works well for collaboration among specialists. You can combine the two approaches.
- **The Agent SDK and OpenClaw complement each other**. The Agent SDK focuses on developing orchestration logic. OpenClaw manages the runtime platform, including channel integration, security approvals, and session management. In production, you can integrate Agent SDK applications through MCP, an installed and enabled ACP/acpx backend, or a trusted plugin. The default Codex path remains the native Codex app-server `/codex`. Both OpenAI and Codex authentication paths use `openai/*` model identifiers.
- **Combining ecosystems is common in production**. OpenClaw connects to OpenAI through native OpenAI, Codex, or Azure routes. Reserve OpenAI-compatible routes for general-purpose proxies or compatible local endpoints. Local Ollama models work well for privacy-first deployments or offline fallback. You can combine models across ecosystems based on task complexity and cost requirements.

### Next Steps

The appendices provide a glossary, configuration templates, a troubleshooting checklist, and a command reference for day-to-day development and operations.

---

> **Found an error or have a suggestion?** Open an [issue](https://github.com/yeasy/openclaw_guide/issues) or submit a [PR](https://github.com/yeasy/openclaw_guide/pulls).
