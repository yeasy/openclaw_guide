# Chapter 12 Plugin Development and Production Deployment

When built-in tools and existing skills cannot reach a business system, you need to write a plugin. Plugins run in the same process as the Gateway, so a faulty or overprivileged plugin affects the entire Gateway. This chapter explains how to develop plugins and tools, limit what they can do with allowlists and tool policies, and bring them into production safely through testing, monitoring, and rollback.

[Chapter 5](../05_tools_skills/README.md) covers tool categories, tool policies, and skills from a user’s perspective. This chapter takes the extension developer’s perspective. If you are not yet familiar with tool policies, read Chapter 5 first.

## Chapter Overview

- **[12.1 Plugin Development: How Custom Extensions Work](12.1_plugin_architecture.md)** covers plugin configuration and activation, security boundaries, hooks, marketplaces, and bundle compatibility.
- **[12.2 Designing and Governing Custom Tools](12.2_custom_tools.md)** covers tool parameters and return values, policy integration, versioning, orchestration, and isolated execution.
- **[12.3 Testing and Debugging Extensions](12.3_testing_debugging.md)** covers layered acceptance checks, snapshot comparison, tracing by traceId, CI, and staged rollout and rollback.
- **[12.4 Production Deployment Blueprint](12.4_production_blueprint.md)** covers the release process, security baseline, graceful degradation, alerting rules, and deployment checklist.
- **[12.5 Guide to Interoperability with Major Frameworks](12.5_framework_interoperability.md)** explains when to connect other frameworks and what OpenClaw supports for A2A, MCP, and ACP.
- **[12.6 Chapter Summary](summary.md)** reviews the key points and includes a self-check.
