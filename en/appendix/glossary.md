## Appendix A: Glossary

This glossary groups terms into three categories for quick reference while reading or troubleshooting: core concepts, channels and operations, and extensions and integrations.

### A.1 Core Terms

- **Agent Loop** is the complete decision cycle from task input to the final result. It includes interpreting intent, planning tool use, executing the plan, verifying results, and incorporating feedback.
- **Agent Runtime** is the core execution engine. It receives normalized tasks, assembles prompts, calls models, and intercepts and dispatches tool calls.
- **auth-profile** is an authentication profile for a model provider. It typically combines `auth.profiles` metadata with credentials in each agent's `openclaw-agent.sqlite`. The `openclaw doctor --fix` command imports legacy `auth-profiles.json` files. Profiles support API key and OAuth authentication, rotation, cooldowns, and failover.
- **CalVer** is a calendar-based versioning scheme. OpenClaw uses the CalVer format `vYYYY.M.PATCH`. For example, `v2026.11.6` is patch number 6 for November 2026. The final component is a sequence number, not a day of the month.
- **Compaction** condenses earlier turns in a session into an information-rich summary to free up space in the context window.
- **Context Window** is the maximum number of input and output tokens a language model can process in a single inference pass. It limits how much conversation history and retrieved context the model can use.
- **Failover** is a safeguard that automatically switches to a backup model or route when the primary model hits a rate limit, times out, or trips a circuit breaker.
- **Gateway** is the control plane that manages external connections such as WebSocket and HTTP, authentication, device pairing, message routing, and system-wide state.
- **HEARTBEAT.md** is the workspace checklist file used by the legacy Heartbeat mechanism. Regular automation jobs now perform periodic checks and store their checklists in job scratch space. The runtime no longer reads this file. The `openclaw doctor --fix` command imports it into scratch space and archives it.
- **Node** is a device or headless companion process paired with the Gateway over WebSocket. It exposes local capabilities such as screen access, cameras, and system tools.
- **Pi** is the AI coding agent runtime engine underlying OpenClaw. The built-in runtime ID is now `openclaw`, with `pi` still accepted as a configuration alias. OpenClaw's own `@openclaw/agent-core` implements the runtime and handles model inference, tool calls, and task execution.
- **Prompt Assembly** dynamically combines the user's task, system instructions, conversation history, retrieved context, and other inputs into a complete prompt for the model.
- **Pruning** discards low-value intermediate execution results according to a prioritization algorithm, such as one based on time decay or importance scores.
- **Session** is an abstraction that maintains task continuity across turns. It holds state and snapshots of short- and long-term memory.
- **Skill** is a text-based specification that captures the steps, constraints, and acceptance criteria for a recurring task as a reusable procedure. Skills work alongside plugins. Plugins extend capabilities, while skills document how to use them.
- **SOUL.md** is a configuration file that defines an agent's personality, role, and behavioral constraints. It lets you control each agent's values and decision-making preferences independently.
- **Token Budget** is the number of tokens the system allocates to each part of the input, such as history, retrieval results, and instructions, to stay within the model's context window.
- **Tool** is an atomic unit of execution that lets a language model interact with external systems. Tools typically fall into two strictly separate categories: read tools, which are considered safe, and write tools, which require idempotency and auditing.

### A.2 Channel and Operations Terms

- **Webhook** lets an external system trigger an OpenClaw task through an HTTP callback. Webhooks support asynchronous, event-driven workflows.
- **Pairing** adds a new device or direct message sender to the trusted set through device identity verification, challenge-response authentication, human approval, and token issuance. A QR code or pairing code is just one common way to start the process.
- **Hook** is an extension point that lets developers inject custom logic at different stages of an agent invocation, such as before prompt assembly or after tool execution.
- **Cron** is the scheduled task system managed by the OpenClaw Gateway. It wakes agents to run self-checks, perform routine inspections, generate summaries, or clean up. The shared SQLite state database stores job definitions, run status, and history.
- **Rate Limit** caps traffic to external APIs, model calls, or resource access to prevent overload and quota overruns.
- **Cooldown** is the minimum time the system requires before retrying or triggering an operation again.
- **Circuit Breaker** is a safeguard that disconnects from a dependent service and fails fast when consecutive failures or the error rate exceed a threshold.
- **Runbook** is a standard document that details procedures for handling system failures, performing emergency rollbacks, and troubleshooting routine problems.
- **Guardrail** combines safeguards such as permission boundaries, sandbox isolation, content risk controls, and auditing systems.

### A.3 Extension and Integration Terms

- **MCP (Model Context Protocol)** is an open standard that lets large language model clients communicate with context servers to exchange structured data and tool definitions securely across applications.
- **Plugin** is a modular component that extends OpenClaw. Plugins can load dynamically to expand the tool library, connect data sources, or add custom processing logic.
- **Extension** is a deeper customization or enhancement of the OpenClaw core or plugin system. It typically involves writing code and changing configuration.
- **Sandbox** is an isolated container that restricts execution privileges and resource access for code or tools to prevent malicious code from escaping and performing unauthorized operations.
- **Exec Approval** is a local approval gate for running `exec` or shell commands on the host. It applies in addition to tool policies and the elevated gate. It does not serve as a general file permission policy.
- **Trust Chain** is the full sequence of checks from the data source to final execution. It ensures that intermediate outputs are trustworthy and have not been tampered with.
- **Vector Index** is an embedding-based data structure that speeds up semantic similarity searches.
- **Embedding** is the process of converting text, code, or other data into high-dimensional vectors for semantic similarity calculations and retrieval.
- **Hybrid Search** combines keyword retrieval with semantic similarity search to improve precision and recall.
