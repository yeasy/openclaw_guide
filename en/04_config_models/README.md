# Chapter 4 Configuration and Model Governance

In [Chapter 2](../02_setup/README.md), the `openclaw onboard` wizard saved a built-in provider’s key to auth-profiles and set a default model. Long-term operation requires a few additional controls.

Model governance covers four areas.

- **Explainable configuration**: Three months from now, you can still explain why the system is using this particular model.
- **Credential rotation**: If an API key leaks or your organization requires periodic rotation, you can switch to a backup key within 10 minutes without interrupting service.
- **Informed model selection**: When choosing among Claude, OpenAI’s current flagship model, and local models, you can evaluate them on four dimensions: cost, quality, latency, and reliability.
- **Fallback on failure**: If the primary model or provider fails, the system can follow an explicit fallback chain to an available alternative and avoid a service-wide outage.

By the end of the chapter, you should be able to trace an active setting to its source, explain why OpenClaw selected a model, and predict how it will respond if that model fails.

## Chapter Overview

- **[4.1 openclaw.json Structure and Configuration Precedence](4.1_config_system.md)**: Understand the core structure of openclaw.json and how configuration sources take precedence.
- **[4.2 Connecting to Model Providers and Authenticating](4.2_provider_access.md)**: Distinguish the default setup for built-in providers from the explicit configuration required for custom providers. Learn how to inject and rotate keys.
- **[4.3 Model Selection and Default Policies](4.3_model_selection.md)**: Build a framework for choosing models based on quality, cost, latency, and reliability.
- **[4.4 Failover Basics: Fallback Chains and Recovery Strategies](4.4_failover.md)**: Configure and verify a basic failover chain.
- **[4.5 Chapter Summary](summary.md)**: Key takeaways and self-assessment questions.

## Learning Objectives

By the end of this chapter, you’ll be able to:
1. **Understand configuration**: Quickly determine which settings take precedence and when they take effect.
2. **Manage authentication**: Distinguish the default setup for built-in providers from the explicit configuration required for custom providers. Inject and rotate keys securely.
3. **Make informed decisions**: Choose models based on quality, cost, latency, and reliability.
4. **Plan for failures**: Design a basic failover chain to improve system stability.
