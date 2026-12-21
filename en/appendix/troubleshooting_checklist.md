## Appendix C: Troubleshooting Checklist

Use this checklist to identify the affected layer with as few commands as possible, then turn to the corresponding chapter for a closer look. Work from the outside in, starting with processes and configuration, followed by the Gateway and channels, models and tools, and finally sessions and memory.

### C.1 Startup Failures

Checklist:

1. Do the runtime and dependencies meet the requirements (Node, Docker, and so on)?
2. Are the configuration file path and syntax correct? Pay particular attention to JSON5 comments and trailing commas.
   - **Typical error**: `SyntaxError: JSON5: invalid character '}' at 12:4`
3. Is the port already in use?
   - **Typical error**: `EADDRINUSE: address already in use :::18789`
4. Have the keys and tokens been supplied, and are they valid?

Common commands:

```bash
# Health checks and diagnostics (check your installed CLI for details)
openclaw doctor

# View recent logs
openclaw logs --limit 200

# Check which ports are in use
lsof -nP -iTCP -sTCP:LISTEN | head
```

Related reading:

- [2.4 The Daemon and Availability Checks](../02_setup/2.4_gateway_service.md)
- [4.1 openclaw.json Structure and Configuration Precedence](../04_config_models/4.1_config_system.md)

### C.2 Channel Issues

Checklist:

1. Is the channel token valid, and are the required permissions in effect?
   - **Typical error**: `[Telegram] Polling error: 401 Unauthorized`
2. Is pairing set up correctly? Are any pairing requests awaiting approval? Has the Control UI established its device identity?
   - **Typical error**: `[Gateway] Connection rejected: device 9f8a not paired`
3. Does routing select the intended agent? Do messages consistently go to the same session?
4. Does the reported channel status match the logs?

Common commands:

```bash
openclaw channels status --probe
openclaw logs --limit 200
```

Related reading:

- [3.2 Common Diagnostic Commands and Log-Based Troubleshooting](../03_minimal_loop/3.2_diagnostics.md)
- [9.5 Channel Pairing and Establishing Local Trust](../09_gateway_protocol/9.5_pairing_trust.md)

### C.3 Tool Issues

Checklist:

1. Did a tool policy deny the operation, or did insufficient permissions block it?
   - **Typical error**: `ToolError: exec denied by default policy`
2. Do the arguments match the expected format? Are any fields missing or types incorrect?
   - **Typical error**: `SchemaValidationError: missing required property 'amount'`
3. Does the execution environment have the required permissions and network access? Has the sandbox policy become more restrictive?
4. Did the system return the tool result to the context as structured data? Did context pruning discard any critical information?
   - **Typical symptom**: The logs show `Max context window exceeded, discarding output of tool 'web_search'`

Common commands:

```bash

# Reconstruct the tool execution trace by traceId

openclaw logs --limit 500 --json | jq -c 'select(.type=="log") | (.raw | fromjson? // {}) | select(.traceId=="t-...") | {ts:(.time // .ts), traceId, message, agent_id, session_id, channel}'
```

> **Note**: `openclaw logs --json` emits wrapper events with `type=="log"`. The original structured JSON is usually in `.raw`. When you read the JSONL file specified by `logging.file` directly, each line is usually a log object. Do not filter on `.type=="log"` or parse `.raw` again.

Related reading:

- [5.2 Tool Policies: Allow, Deny, and Layered Policies](../05_tools_skills/5.2_tool_policy.md)
- [10.5 Tool Execution and Returning Results to Context](../10_agent_loop/10.5_tool_execution.md)

#### Worked example: two configurations show different MCP servers

The terminal shows a video-task lookup server, while the review session cannot find it. Compare the terminal's configuration with the configuration used to start the Gateway before inspecting tool policy.

```bash
openclaw config file
openclaw mcp list --json | jq -r 'keys[]'
```

The first command shows the file read by the current CLI process. The second lists MCP server names configured in that file. Run both in the Gateway's launch context with the same service account, flags and environment. If the paths differ, check `--profile`, `OPENCLAW_STATE_DIR` and `OPENCLAW_CONFIG_PATH`. For an already running Gateway, use the service launch definition to verify those settings. Record only relevant paths and server names.

For example, `cli.json` lists a Maestro MCP server named `maestro-review`, while a separate `service.json` with no MCP entries lists none. Point the service at the intended configuration and check the path and server name again. When operating an existing Gateway, reload through the deployment's change process and open a new review session.

This behavior was reproduced with two isolated OpenClaw `2026.6.8` configurations. The server reappeared after aligning the config path. That verifies config discovery. To check tool availability, probe the selected server with `openclaw mcp probe maestro-review --json`. [Maestro MCP setup guide](https://docs.acedata.cloud/en/mcp/maestro)

### C.4 Model Issues

Checklist:

1. Is the primary model hitting rate limits, timing out, or failing authentication?
   - **Typical error**: `ProviderError: 429 Too Many Requests (OpenAI)` or `401 Invalid API Key`
2. Did the fallback chain activate? Can you trace each fallback in the logs?
   - **Typical symptom**: `[WARN] Model openai/gpt-6.1-sol timed out. Falling back to anthropic/claude-sonnet-5-5`
3. Are cooldowns or temporary disablements taking effect? Are retries amplifying the load?
4. Have any authentication profiles or keys expired or been revoked?

Common commands:

```bash

# Count errors by category to see their relative frequency

openclaw logs --limit 500 --json | jq -r 'select(.type=="log") | (.raw | fromjson? // {}) | select((.message // "") | test("model|provider|fallback|rate"; "i")) | (.error // .message)' | sort | uniq -c | sort -nr | head
```

> **Note**: When reading the JSONL file specified by `logging.file` directly, replace the first part of the jq expression with `select((.message // "") | test(...))`. Omit the CLI’s JSON wrapper fields.

Related reading:

- [11.1 Managing Multiple Keys: Authentication Profiles, Environment Rotation, and Auth Order](../11_reliability_security/11.1_auth_profiles.md)
- [11.2 Cooldowns and Disablement: Limiting the Impact of Failures](../11_reliability_security/11.2_rotation_cooldown.md)
- [11.3 Model Fallback Chains and Error Routing](../11_reliability_security/11.3_fallback_rules.md)

### C.5 Memory and Context Issues

Symptoms: “The model forgot something I just mentioned” or “It keeps asking me to enter the same arguments.”

Checklist:

1. Has session assignment changed? Is the same user being assigned to different sessions?
   - **Diagnostic method**: Use `session_id` and `traceId` in structured logs to reconstruct the sequence of events.
2. Has the context budget been exhausted, causing recent information to be pruned?
   - **Diagnostic method**: Check how often pruning and compaction events and placeholders appear in the logs.
3. Is the session store readable and writable? Have any writes failed?
   - **Diagnostic method**: Check the modification time and permissions of `~/.openclaw/agents/<agentId>/agent/openclaw-agent.sqlite`. If startup reports a legacy session store, first run `openclaw doctor --fix` as prompted to import it.

Common commands:

```bash
openclaw status --deep
openclaw logs --limit 500 --json
openclaw logs --limit 500 --json | jq -c 'select(.type=="log") | (.raw | fromjson? // {}) | select((.session_id // "")!="") | {ts:(.time // .ts), traceId, session_id, message, error}' | tail
```

> **Note**: Use `--follow` for continuous monitoring at the end of the investigation. Use `--limit` to capture snapshots for this checklist so that subsequent commands can run without waiting.

When filing an issue or escalating a problem to the maintainers, export a diagnostic bundle with controlled contents instead of pasting full logs in multiple places.

```bash
openclaw gateway diagnostics export --json
# Or use the following in the chat window:
/diagnostics [additional notes]
```

### C.6 Retesting and Process Review

Checklist:

1. After applying the fix, did you retest the same scenario and replay key traces to check for regressions?
2. Did you update the runbook, alert thresholds, and fallback policies?
3. Did you record the cause, actions taken, rollback points, and supporting evidence for incident reviews and audits?

Related reading:

- [12.3 Testing and Debugging Extensions](../12_extension_engineering/12.3_testing_debugging.md)
