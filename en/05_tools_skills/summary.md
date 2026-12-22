## 5.5 Chapter Summary

**Tool policy, not the prompt, decides what an agent can do. Choose a base tool set with a profile, narrow it with deny rules and the group and subagent layers, then confirm with real calls and logs that the policy works.**

### 5.5.1 Key Takeaways

- **Tool inventory (5.1)**: Record where each tool comes from and how risky it is. For tools with side effects, build failure semantics and rollback into the tool itself.
- **Tool policy (5.2)**: `deny` always wins, and later layers can only narrow access. Tools outside the profile can be added only at the profile stage with `alsoAllow`. A global `deny` removes a tool before the model call. Group and sender rules refuse it when it is called.
- **Plugins and skills (5.3)**: Plugins add capabilities, and `plugins.allow` limits which ones load. Skills capture methods and are not a permission boundary. Review third-party skills as untrusted code.
- **Browser (5.4)**: Do not start a browser if search and fetching are enough. Use the isolated profile, and leave sign-ins and CAPTCHAs to a person.

### 5.5.2 Self-Assessment

- When a tool is unavailable in a session, can you use `/tools` and the `agents/tool-policy` debug logs to show which rule removed it?
- Do you have a minimal set of test cases that verify both what should be allowed and what should be denied, including group and sender rules?
- If a plugin or skill misbehaves, can you disable it at once and confirm that it is off?

### 5.5.3 Coming Up Next

[Chapter 6](../06_context_memory/README.md) covers sessions, context, and memory: what the system remembers, when a session resets, and how OpenClaw prunes and compacts long sessions.

---

> [!NOTE]
> Found an error or have a suggestion? Open an [issue](https://github.com/yeasy/openclaw_guide/issues) or submit a [PR](https://github.com/yeasy/openclaw_guide/pulls).
