## Appendix A: Glossary

This glossary groups terms into three categories for quick reference while reading or troubleshooting: core concepts, channels and operations, and extensions and integrations.

### A.1 Core Terms

- **Agent** is the model-driven component that carries out tasks. It has its own workspace, sessions, and authentication store. It calls the model, decides which tool to use, and turns the results into a reply.
- **Agent Loop** is the cycle an agent runs to handle one task. It calls the model, runs the tool calls the model proposes, and returns the results to the model until there is a final answer.
- **Agent Runtime** is the core execution engine. It receives normalized tasks, assembles prompts, calls models, and intercepts and dispatches tool calls.
- **Auth Profile** is a set of credentials and metadata for a model provider. It typically combines `auth.profiles` metadata with credentials stored either in the shared `state/openclaw.sqlite` or in the agent’s own `openclaw-agent.sqlite`. The `openclaw doctor --fix` command imports legacy `auth-profiles.json` files. Profiles support API key and OAuth authentication, rotation, cooldowns, and failover.
- **CalVer** numbers releases by year and month. OpenClaw uses the format `vYYYY.M.PATCH`. For example, `v2026.11.6` is patch number 6 for November 2026. The final component is a sequence number, not a day of the month.
- **Compaction** condenses earlier turns in a session into an information-rich summary to free up space in the context window.
- **Context Window** is the maximum number of input and output tokens a language model can process in a single inference pass. It limits how much conversation history and retrieved context the model can use.
- **Failover** handles calls that fail because of rate limits, timeouts, authentication errors, or similar problems. OpenClaw first rotates auth profiles for the same provider, then switches to backup models in the fallback chain.
- **Gateway** is the control plane that manages external connections such as WebSocket and HTTP, authentication, device pairing, message routing, and system-wide state.
- **HEARTBEAT.md** is the workspace checklist file used by the legacy Heartbeat mechanism. Regular automation jobs now perform periodic checks, and the runtime no longer reads this file. The `openclaw doctor --fix` command imports its contents into the job’s scratch space (private context) and archives the original.
- **Node** is a device or headless companion process paired with the Gateway over WebSocket. It exposes local capabilities such as screen access, cameras, and system tools.
- **Pi** is the agent runtime that OpenClaw used in its early releases. The built-in runtime ID is now `openclaw`, implemented by OpenClaw’s own `@openclaw/agent-core`. The `pi` value remains in configuration only as a deprecated alias.
- **Prompt Assembly** dynamically combines the user’s task, system instructions, conversation history, retrieved context, and other inputs into a complete prompt for the model.
- **Pruning** trims or clears old tool results from the context before it is sent to the model. It does not rewrite the session history on disk. Configure it with `agents.defaults.contextPruning`. It is off by default, except with Anthropic authentication, where it is enabled automatically.
- **Session** is the unit that maintains task continuity across turns. A `sessionKey` identifies it, and its records and state are stored in the owning agent’s SQLite database.
- **Skill** is a text-based specification that captures the steps, constraints, and acceptance criteria for a recurring task as a reusable procedure. Skills work alongside plugins. Plugins extend capabilities, while skills document how to use them.
- **SOUL.md** is a workspace file that defines an agent’s personality, tone, and behavioral boundaries. It is loaded at the start of every session.
- **Token Budget** is the number of tokens the system allocates to each part of the input, such as history, retrieval results, and instructions, to stay within the model’s context window.
- **Tool** is a unit of execution that lets a language model interact with external systems. Read-only tools do not change external state but can still leak data. Write tools also require attention to idempotency and auditing.

### A.2 Channel and Operations Terms

- **Channel** is the layer that connects a chat platform such as Feishu, WhatsApp, or Telegram to the Gateway. It adapts the platform’s protocol and sends and receives messages. Channel policies determine who can trigger an agent, and bindings determine which agent handles a message.
- **Webhook** lets an external system trigger an OpenClaw task through an HTTP callback. Webhooks support asynchronous, event-driven workflows.
- **Pairing** is the approval process that adds a new device or direct message sender to the trusted set. Device pairing relies on device identity and challenge-response authentication, issues a token after approval, and uses the `devices` command. For channel direct messages, an operator approves a pairing code with the `pairing` command.
- **Hook** is an extension point that lets developers inject custom logic at different stages of an agent invocation, such as before prompt assembly or after tool execution.
- **Cron** is the scheduled task system managed by the OpenClaw Gateway. It wakes agents to run self-checks, perform routine inspections, generate summaries, or clean up. The shared SQLite state database stores job definitions, run status, and history.
- **Rate Limit** caps traffic to external APIs, model calls, or resource access to prevent overload and quota overruns.
- **Cooldown** is the period after a request fails on an auth profile. During it, the profile moves to the end of the rotation, and the system tries other profiles or a fallback model first.
- **Circuit Breaker** is a safeguard that disconnects from a dependent service and fails fast when consecutive failures or the error rate exceed a threshold.
- **Runbook** is a standard document that details procedures for handling system failures, performing emergency rollbacks, and troubleshooting routine problems.
- **Guardrail** is a protection mechanism built from measures such as permission boundaries, sandbox isolation, content checks, and auditing.

### A.3 Extension and Integration Terms

- **MCP (Model Context Protocol)** is an open standard that lets large language model clients communicate with context servers to exchange structured data and tool definitions across applications.
- **Plugin** is a modular component that extends OpenClaw. Plugins can load dynamically to expand the tool library, connect data sources, or add custom processing logic.
- **Extension** refers broadly to enhancing OpenClaw by writing code or changing configuration. The `extensions/` directory in the source code and release artifacts contains plugins.
- **Sandbox** is an isolated environment that limits the files, processes, and network resources tools can access. Backends include Docker, Podman, and SSH. It reduces the impact of mistakes and malicious input but is not a perfect security boundary.
- **Exec Approval** is a local approval gate for running `exec` or shell commands on the host. It applies in addition to tool policies and the elevated gate. It does not serve as a general file permission policy.
- **Trust Chain** is the series of checks from the data source to final execution. It helps determine whether intermediate outputs are trustworthy or have been tampered with.
- **Vector Index** is an embedding-based data structure that speeds up semantic similarity searches.
- **Embedding** is the process of converting text, code, or other data into high-dimensional vectors for semantic similarity calculations and retrieval.
- **Hybrid Search** combines keyword retrieval with semantic similarity search to improve precision and recall.
