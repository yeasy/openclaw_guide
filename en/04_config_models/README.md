# Chapter 4 Configuration and Model Governance

In [Chapter 2](../02_setup/README.md), the `openclaw onboard` wizard completed the minimum setup: it saved a provider credential in the auth store and set a default model. To run the system reliably over time, you also need to answer three questions. Where does each active setting come from? Why was this model selected? What happens when it fails?

This chapter covers configuration scopes and precedence, provider authentication and key rotation, model selection, and failover when the primary model fails. Each topic includes a way to verify the result.

## Chapter Overview

- **[4.1 openclaw.json Structure and Configuration Precedence](4.1_config_system.md)**: Divide openclaw.json by scope and prove which value of a setting is in effect.
- **[4.2 Connecting to Model Providers and Authenticating](4.2_provider_access.md)**: Decide when you need `models.providers`, and how to supply and rotate keys.
- **[4.3 Model Selection and Default Policies](4.3_model_selection.md)**: Choose models on quality, cost, latency, and reliability, and override the default for individual agents.
- **[4.4 Failover Basics: Fallback Chains and Recovery Strategies](4.4_failover.md)**: Configure a fallback chain, learn which errors trigger it, and verify it with a drill.
- **[4.5 Chapter Summary](summary.md)**: Key takeaways and self-check questions.
