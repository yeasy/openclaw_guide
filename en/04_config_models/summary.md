## 4.5 Chapter Summary

Model reliability depends on predictable configuration, authentication, selection, and failover. Choosing a more capable model alone does little to address these operational concerns.

### 4.5.1 Key Takeaways

- Configuration determines behavior. Identify the scope of each setting before assessing precedence and verifying which value took effect.
- Make providers interchangeable. At a minimum, support key injection, environment isolation, and key rotation.
- Evaluate model selection systematically across four dimensions: quality, cost, latency, and reliability. Run regression tests against a fixed set of cases.
- Make failover verifiable. You must be able to trigger and explain retries, rotation, fallback, and cooldowns during a drill.

### 4.5.2 A Minimal, Repeatable Setup

This minimal configuration sets a primary model and one fallback chain. The commands below verify both.

1) Configuration snippet (merge it into your `~/.openclaw/openclaw.json`):

```javascript
{
  // If you have already authenticated with built-in providers through openclaw onboard,
  // this example omits models.providers because the auth profiles already contain the credentials.
  // Declare it explicitly only to override baseURL or headers or to add a custom provider.

  agents: {
    defaults: {
      model: {
        primary: "openai/gpt-6.1-sol",
        fallbacks: ["anthropic/claude-sonnet-5-5"],
      },
    },
  },
}
```

If you use ChatGPT/Codex subscription OAuth, model references still use `openai/*`. The Codex/OpenAI auth profile and runtime handle subscription authentication. Migrate legacy `openai-codex/*` model references with `openclaw doctor --fix`. Direct OpenAI API key access also uses `openai/*` but selects a different auth profile. In both cases, follow the current model catalog and runtime policies.

2) Verification commands (judge the setup by the results):

```bash
openclaw doctor
openclaw models status
openclaw models status --probe
openclaw status --deep
```

You should be able to explain the authentication status and default model selection, verify live provider authentication, and confirm that a fallback chain exists and can be tested in a drill.

### 4.5.3 Self-Check

- Can you confirm a setting’s effective value using its configuration path, diagnostics, and logs?
- Do you have at least one primary and one backup model path, and have you completed the minimum verification steps?
- How should the system respond to a 401, a 429, a timeout, or a 5xx error?

### 4.5.4 Coming Up Next

[Chapter 5](../05_tools_skills/README.md) introduces the tool system, skills, and plugins. It explains how agents can take action as well as answer questions, and how to keep those actions within auditable boundaries under the principle of least privilege.

---

> **Found an error or have a suggestion?** Open an [Issue](https://github.com/yeasy/openclaw_guide/issues) or submit a [PR](https://github.com/yeasy/openclaw_guide/pulls).
