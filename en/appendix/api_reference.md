## Appendix D: API and SDK Reference

Use this appendix to find the right starting point quickly. It does not replace the API documentation. Fields and interfaces change between versions. If a field or command differs from what you expect, first check the CLI’s `--help` output and verify actual behavior with `status --deep` or structured logs. Then cross-check the results with the minimal troubleshooting commands in Section D.2.

### D.1 Control Plane Entry Points (Official Documentation)

- Gateway configuration overview: <https://docs.openclaw.ai/gateway/configuration>
- Gateway security: <https://docs.openclaw.ai/gateway/security>
- Channels: <https://docs.openclaw.ai/cli/channels>
- Models: <https://docs.openclaw.ai/cli/models>
- Plugins: <https://docs.openclaw.ai/cli/plugins>

Confirm that the configuration and status commands work before testing the interfaces together.

### D.2 CLI Command Quick Reference (Recommended First Step for Troubleshooting)

Use this minimal set of troubleshooting commands to check the environment and reconstruct traces.
```bash
openclaw doctor
openclaw health --json
openclaw status --deep
openclaw channels capabilities
openclaw models status
openclaw models status --probe
openclaw logs --follow --json
```

These commands form a minimal, repeatable set of checks covering dependencies, runtime status, channel probes, model authentication status, live provider probes, and trace reconstruction.

### D.3 WebSocket and Event Stream Reference

For persistent connections and event streams, start with the following resources:

- Gateway protocol: <https://docs.openclaw.ai/gateway/protocol>
- Gap recovery and operations runbook: <https://docs.openclaw.ai/gateway#gap-recovery>
- Device pairing and trust management: <https://docs.openclaw.ai/cli/devices>

Follow three principles when implementing the interfaces:

1. Support connection recovery with heartbeats, reconnection, and recovery points.
2. Make it possible to reconcile events using event IDs, `seq`, `stateVersion`, idempotency keys, and error categories. Retain `traceId` only when the logs or payload explicitly provide it.
3. Restrict execution privileges through tool policies and sandbox constraints.

### D.4 SDK and Integration Recommendations

To embed OpenClaw capabilities in an application, verify the workflow with the CLI before integrating through the SDK or HTTP.

1. Run the full workflow with the CLI and record the commands for repeatable acceptance testing.
2. Wrap the calls in the application layer. Retain the request ID / idempotency key, event ID / seq / stateVersion, and error category. If the logs or payload expose `traceId`, save it as an additional field to help reconstruct traces.
3. Finally, incorporate fallback, retry, timeout, and audit procedures into a single operations runbook.

Verify configuration and sandbox behavior directly, even if you remember what the documentation says. Use `openclaw config schema` / `openclaw config validate` to check the schema and `openclaw sandbox explain --json` to confirm the effective sandbox and tool restrictions for the current agent / session.

This helps prevent misdiagnosing configuration problems as defects in the SDK or application code.
