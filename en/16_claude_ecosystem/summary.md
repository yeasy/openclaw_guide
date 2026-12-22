## 16.4 Chapter Summary

**Model references follow one format across ecosystems, but credentials, billing, default thinking levels, context settings, and approval coverage depend on the provider and the access route. Check them separately for each.**

### 16.4.1 Key Takeaways

- **Claude access**: API keys are billed by usage and suit shared production automation and customer-facing products. Claude CLI reuses a local login and counts toward subscription limits. Claude Code’s native tools do not go through OpenClaw’s exec approvals.
- **Thinking levels**: OpenClaw’s defaults vary by model and do not always match the API’s. You cannot turn off thinking for Opus 5.5 or Fable.
- **MCP tools**: Connect servers over stdio or Streamable HTTP. The same tool policy governs MCP tools and built-in tools, and sandboxed sessions must allow MCP tools separately.
- **Multi-agent collaboration**: `bindings` divides incoming messages, and `sessions_spawn` delegates tasks. Delegating to another agent requires `allowAgents`. Use configuration to limit nesting depth and run time.
- **Agent SDK**: Use it to orchestrate Claude agents inside an application, and connect that application to OpenClaw through MCP, ACP, or a trusted plugin.
- **OpenAI and Ollama**: All OpenAI models use `openai/*`, while Azure chat uses a dedicated provider. For Ollama, use the native address and set `num_ctx` explicitly.
- **Hybrid deployments**: If sensitive data must be processed locally, do not configure a cloud fallback.

### 16.4.2 Using the Appendices

The appendices provide a glossary, configuration templates, a troubleshooting checklist, and a command reference.

---

> [!NOTE]
> Found an error or have a suggestion? Open an [issue](https://github.com/yeasy/openclaw_guide/issues) or submit a [PR](https://github.com/yeasy/openclaw_guide/pulls).
