## Appendix C: Troubleshooting Checklist

Use this checklist to identify the affected layer with as few commands as possible, then turn to the corresponding chapter for a closer look. Work through the layers in this order: processes and configuration, the Gateway and channels, models and tools, and finally sessions and memory.

### C.1 Startup Failures

Checklist:

1. Do the runtime and dependencies meet the requirements (Node, Docker, and so on)?
2. Are the configuration file path and syntax correct? JSON5 allows comments and trailing commas. Missing commas, quotation marks, or values are common mistakes.
   - **Typical error**: `SyntaxError: JSON5: invalid character '}' at 12:4`
3. Is the port already in use?
   - **Typical error**: `another gateway instance is already listening` or `EADDRINUSE`
4. Have the keys and tokens been supplied, and are they valid?

Common commands:

```bash
# Read-only health check
openclaw doctor --lint

# View recent logs
openclaw logs --limit 200

# Check whether the port is in use (default: 18789)
lsof -nP -iTCP:18789 -sTCP:LISTEN
```

Related reading:

- [2.4 Setting Up the Daemon and Verifying Availability](../02_setup/2.4_gateway_service.md)
- [4.1 openclaw.json Structure and Configuration Precedence](../04_config_models/4.1_config_system.md)

### C.2 Channel Issues

Checklist:

1. Is the channel token valid, and are the required permissions in effect?
   - **Typical error**: `401 Unauthorized`
2. Is pairing set up correctly? Are any pairing requests awaiting approval? Has the Control UI established its device identity?
   - **Typical error**: `pairing required`
3. Does routing select the intended agent? Do messages consistently go to the same session?
4. Does the reported channel status match the logs?

Common commands:

```bash
openclaw channels status --probe
openclaw logs --limit 200
```

Related reading:

- [3.2 Common Diagnostic Commands and Troubleshooting with Logs](../03_minimal_loop/3.2_diagnostics.md)
- [9.5 Channel Pairing and Establishing Local Trust](../09_gateway_protocol/9.5_pairing_trust.md)

### C.3 Tool Issues

Checklist:

1. Did a tool policy deny the operation, or did insufficient permissions block it?
   - **Typical error**: `exec denied: host=gateway security=deny`
2. Do the arguments match the expected format? Are any fields missing or types incorrect?
   - **Typical error**: `Validation failed for tool "create_ticket"`
3. Does the execution environment have the required permissions and network access? Has the sandbox policy become more restrictive?
4. Did the system return the tool result to the context as structured data? Did truncation or context pruning discard any critical information?
   - **Typical symptom**: The tool result contains a truncation notice such as `[... 12000 chars truncated; narrow args]`

Common commands:

```bash
# Extract the logs for one request by traceId
openclaw logs --limit 500 --json | jq -c 'select(.type=="log") | (.raw | fromjson? // {}) | select(.traceId=="t-...") | {time, traceId, message, agent_id, session_id, channel}'
```

> **Note**: `openclaw logs --json` emits wrapper events with `type=="log"`. The original structured JSON is in `.raw`. When you read a log file directly, each line is a log object, so omit the `.type=="log"` filter and the `.raw` parsing. Log files are not redacted. Do not share them as they are.

Related reading:

- [5.2 Tool Policies: Allow Rules, Deny Rules, and Policy Layers](../05_tools_skills/5.2_tool_policy.md)
- [10.5 Executing Tools and Feeding Results Back into the Loop](../10_agent_loop/10.5_tool_execution.md)

### C.4 Model Issues

Checklist:

1. Is the primary model hitting rate limits, timing out, or failing authentication?
   - **Typical error**: The provider returns HTTP 429 (rate limit) or 401 (authentication failure)
2. Did the fallback chain activate? Can you trace each fallback in the logs?
   - **Typical symptom**: The logs contain a `model_fallback_decision` event. See [Section 10.6.2](../10_agent_loop/10.6_streaming_retry.md) for the query
3. Are cooldowns or temporary disablements taking effect? Are retries amplifying the load?
4. Have any auth profiles or keys expired or been revoked?

Common commands:

```bash
# Count how often each model-related log message appears
openclaw logs --limit 500 --json | jq -r 'select(.type=="log") | (.raw | fromjson? // {}) | select((.message // "") | test("model|provider|fallback|rate.?limit"; "i")) | .message' | sort | uniq -c | sort -nr | head
```

Related reading:

- [11.1 Managing Multiple Keys: Auth Profiles, Environment Rotation, and Auth Order](../11_reliability_security/11.1_auth_profiles.md)
- [11.2 Cooldowns and Disablement: Containing Failures During an Incident](../11_reliability_security/11.2_rotation_cooldown.md)
- [11.3 Model Fallback Chains and Error Routing](../11_reliability_security/11.3_fallback_rules.md)

### C.5 Memory and Context Issues

Symptoms: “The model forgot something I just mentioned” or “It keeps asking me to enter the same arguments.”

Checklist:

1. Has session assignment changed? Is the same user being assigned to different sessions?
   - **Diagnostic method**: Use `session_id` and `traceId` in structured logs to reconstruct the sequence of events.
2. Has the context budget been exhausted, causing recent information to be pruned?
   - **Diagnostic method**: Check how often pruning and compaction events and placeholders appear in the logs.
3. Is the session store readable and writable? Have any writes failed?
   - **Diagnostic method**: Check the modification time and permissions of `~/.openclaw/agents/<agentId>/agent/openclaw-agent.sqlite`. The database uses WAL mode, so new writes go first to `openclaw-agent.sqlite-wal` in the same directory. Check the modification times of both files. If startup reports a legacy session store, stop the Gateway, back up the state directory, then run `openclaw doctor --fix` to import it.

Common commands:

```bash
openclaw status --deep
openclaw logs --limit 500 --json | jq -c 'select(.type=="log") | (.raw | fromjson? // {}) | select((.session_id // "")!="") | {time, traceId, session_id, message}' | tail
```

> **Note**: Use `--follow` for continuous monitoring at the end of the investigation. Use `--limit` to capture snapshots for this checklist so that subsequent commands can run without waiting.

When filing an issue or escalating a problem to the maintainers, export a diagnostic bundle instead of pasting full logs in multiple places.

```bash
openclaw gateway diagnostics export --json
```

Owners can also send `/diagnostics [additional notes]` in a chat. Each request requires an exec approval. The bundle is redacted but still contains local log summaries and runtime state, so review it before sharing. If the session uses the Codex harness, approval also uploads feedback to OpenAI. See [Diagnostics export](https://docs.openclaw.ai/gateway/diagnostics).

### C.6 Retesting and Process Review

Checklist:

1. After applying the fix, did you retest the same scenario and compare key traces from before and after the fix?
2. Did you update the runbook, alert thresholds, and fallback policies?
3. Did you record the cause, actions taken, rollback points, and supporting evidence for incident reviews and audits?

Related reading:

- [12.3 Testing and Debugging Extensions](../12_extension_engineering/12.3_testing_debugging.md)
