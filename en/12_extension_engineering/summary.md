## 12.6 Chapter Summary

Plugins are the main way to extend OpenClaw. Explicit policies limit what they can do. Self-checks, probes, and structured logs let operators reconstruct events before and after each change.

### 12.6.1 Key Takeaways

1. Pair plugins with allowlists and explicit enablement switches to support rapid staged rollouts and rollbacks in production.
2. Control the risks of custom tools through tool policies and isolated execution environments. Do not rely on prompt constraints.
3. Test extensions in layers. Progressively integrate the plugin, policy, and entry point layers so that you can pinpoint the cause of end-to-end failures.
4. Standardize self-check and probe commands for production deployments. Use structured logs to replay the execution path by traceId.

### 12.6.2 Self-Check

- Can you explicitly enable and disable plugins, restrict them with an allowlist, and roll back their configuration?
- Are high-risk tools denied by default and allowed only for controlled agents at controlled entry points?
- Can you reproduce and diagnose an extension-related failure with a standard set of commands?

### 12.6.3 Coming Up Next

The [next chapter](../13_practical_cases/README.md) presents practical case studies, including an enterprise work assistant and a customer support agent. These end-to-end examples bring together the methods from the first 12 chapters into a reproducible deployment process.

---

> [!NOTE]
> Found an error or have a suggestion? Open an [issue](https://github.com/yeasy/openclaw_guide/issues) or submit a [PR](https://github.com/yeasy/openclaw_guide/pulls).
