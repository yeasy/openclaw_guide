## Appendix D: API and SDK Reference

Use this appendix to find the right starting point quickly. It does not replace the API documentation. Fields and interfaces change between versions. If they differ from this book, rely on the CLI’s `--help` output, `openclaw config schema`, and the official documentation for your version.

### D.1 Control Plane Entry Points (Official Documentation)

- Gateway configuration overview: <https://docs.openclaw.ai/gateway/configuration>
- Gateway security: <https://docs.openclaw.ai/gateway/security>
- Channels: <https://docs.openclaw.ai/cli/channels>
- Models: <https://docs.openclaw.ai/cli/models>
- Plugins: <https://docs.openclaw.ai/cli/plugins>

Confirm that the configuration and status commands work before testing the interfaces together.

### D.2 CLI Command Quick Reference (Recommended First Step for Troubleshooting)

Use the following commands to check the environment and locate problems. You can run them while the Gateway is running:

```bash
openclaw doctor --lint
openclaw health --json
openclaw status --deep
openclaw channels status --probe
openclaw models status
openclaw logs --limit 200 --json
```

In order, they check configuration and dependencies, Gateway health, overall status, channel connectivity, model authentication status, and recent logs. To test provider credentials live, use `openclaw gateway call models.probe` while the Gateway is running (see Path 2 in [15.2](../15_troubleshooting_trees/15.2_high_concurrency_diagnosis.md)), or stop the Gateway and run `openclaw models status --probe`. Both send real requests.

### D.3 WebSocket and Event Stream Reference

For persistent connections and event streams, start with the following resources:

- Gateway protocol: <https://docs.openclaw.ai/gateway/protocol>
- Gap recovery and operations runbook: <https://docs.openclaw.ai/gateway#gap-recovery>
- Device pairing and trust management: <https://docs.openclaw.ai/cli/devices>

Follow three principles when implementing the interfaces:

1. Support connection recovery with heartbeats and reconnection. Events are not replayed. If there is a gap in `seq`, refresh `health` and `system-presence` before continuing.
2. Make it possible to reconcile events using `seq`, `stateVersion`, idempotency keys, and error categories. Retain `traceId` when the logs or payload provide it.
3. Restrict execution privileges through tool policies and sandbox constraints.

### D.4 SDK and Integration Recommendations

External applications connect through the Gateway protocol. For client packages and RPC methods, see the official guide to [Gateway integrations for external apps](https://docs.openclaw.ai/gateway/external-apps). Verify the workflow with the CLI before writing integration code:

1. Run the full workflow with the CLI and record the commands for repeatable acceptance testing.
2. Wrap the calls in the application layer. Retain the request ID and the reconciliation fields listed in Section D.3.
3. Finally, incorporate fallback, retry, timeout, and audit procedures into a single operations runbook.

Verify configuration and sandbox behavior directly, even if you remember what the documentation says. Use `openclaw config schema` / `openclaw config validate` to check the schema and `openclaw sandbox explain --json` to confirm the effective sandbox and tool restrictions for the current agent or session. This helps you avoid mistaking configuration problems for defects in the application code.
