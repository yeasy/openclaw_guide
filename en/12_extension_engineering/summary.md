## 12.6 Chapter Summary

**Plugins run inside the Gateway process without a sandbox, and tool policies constrain only tool calls. Code audits, layered testing, and a rehearsed rollback must control the remaining risk.**

### 12.6.1 Key Takeaways

- **Plugin system**: Declare tools in the manifest, and use `plugins.allow` to decide which plugins can load.
- **Custom tools**: Let the schema validate parameters, give writes an idempotency key, and throw on failure. Deny high-risk tools by default, and allow them only for controlled agents and entry points.
- **Testing and debugging**: Verify the plugin, policy, and entry point layers in that order. An empty log, an old log entry, or a missing snapshot never counts as a pass.
- **Production deployment**: When something goes wrong, disable the plugin first, then roll back the version. Tune alert thresholds to your own baseline.
- **Interoperability**: Do not add a second framework when one is enough. If you need one, define the boundary first, then check what the protocol support covers.

### 12.6.2 Self-Check

- [ ] Is each plugin on the allowlist, and can you disable it with one command?
- [ ] Are high-risk tools denied by default, and have you triggered one to confirm that it is blocked?
- [ ] When a tool call fails, does the audit record show a failure or a success?
- [ ] Can you reproduce and diagnose an extension-related failure with a fixed set of commands?

### 12.6.3 Coming Up Next

[Chapter 13](../13_practical_cases/README.md) applies these methods to case studies, including an enterprise work assistant and a customer support agent.

---

> [!NOTE]
> Found an error or have a suggestion? Open an [issue](https://github.com/yeasy/openclaw_guide/issues) or submit a [PR](https://github.com/yeasy/openclaw_guide/pulls).
