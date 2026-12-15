## 5.5 Chapter Summary

Control which actions an agent may take through tools and extensions. Each policy needs a test that verifies its effect and a way to diagnose failures.

### 5.5.1 Key Takeaways

1. Runtime policies must enforce security boundaries for tool calls. Prompt instructions alone are insufficient.
2. Apply least privilege by default. Combine allow and deny rules at each policy layer so that only authorized requests can change external state.
3. Plugins provide extensions you can distribute. Use allowlists and explicit controls to enable or disable them. Skills capture repeatable procedures and methods. They should not enforce runtime security boundaries.
4. Browser tools are high-risk capabilities. Include them in tool policies and use status commands and structured logs to diagnose problems and verify fixes.

### 5.5.2 Self-Assessment

- Can you use `status --deep` and replay logs to explain why a tool call was denied or failed?
- Do you have a minimal set of test cases to verify that permitted actions succeed and prohibited actions are denied?
- Can you quickly disable extensions and roll back to a safe state when something goes wrong?

### 5.5.3 Practical Ideas from the Community

Beyond technical testing, you can try using tools in these everyday scenarios:
- **Daily news summaries**. Use browser automation to visit selected technology news sites or video platforms on a schedule, identify trending topics, and summarize them.
- **Personal health tracking**. Package structured logging instructions into a dedicated skill so the agent can organize your diet and exercise logs.
- **Automated market benchmarking**. Create a sequence of web interactions to search for comparable products, collect public data, and support preliminary market research and analysis.

### 5.5.4 Coming Up Next

[Chapter 6](../06_context_memory/README.md) covers sessions, context, and memory. The goal is to control how tasks carry over across interactions by understanding what the system remembers, why it remembers it, and how it compacts and prunes context.

---

> [!NOTE]
> Found an error or have a suggestion? Open an [issue](https://github.com/yeasy/openclaw_guide/issues) or submit a [PR](https://github.com/yeasy/openclaw_guide/pulls).
