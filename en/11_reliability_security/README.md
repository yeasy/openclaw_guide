# Chapter 11 Implementing Reliability and Security Mechanisms

When a provider throttles requests, a key fails, or a tool is misused, OpenClaw should either keep working or stop safely, and leave records you can check. This chapter first explains how multiple keys are stored, selected, and rotated. It then covers cooldowns and model fallback after a failed request. Finally, it shows how tool policies, sandboxes, approvals, and auditing limit high-risk operations together.

Keep your configuration file and structured logs open as you read. After each change, verify the result with a probe or an injected fault instead of trusting the impression that the system feels more stable or secure.

## Chapter Overview

This chapter includes the following sections:

- **[11.1 Managing Multiple Keys: Auth Profiles, Environment Rotation, and Auth Order](11.1_auth_profiles.md)**: Distinguish candidate credentials, the default order, and the actual selection, then set up key rotation with staged rollout and a way back.
- **[11.2 Cooldowns and Disablement: Containing Failures During an Incident](11.2_rotation_cooldown.md)**: Learn how long each type of failure keeps a profile out of rotation, and work out why a profile is temporarily unavailable.
- **[11.3 Model Fallback Chains and Error Routing](11.3_fallback_rules.md)**: Configure a fallback chain, learn which requests never fall back, and check the trigger and path in the logs.
- **[11.4 Guardrails: Coordinating Tool Policies, Sandboxes, Approvals, and Auditing](11.4_guardrails.md)**: Limit high-risk capabilities with tool policies, sandboxing, and approvals, and learn what audit records can and cannot prove.
- **[11.5 Chapter Summary](summary.md)**: Key takeaways and self-check questions.
