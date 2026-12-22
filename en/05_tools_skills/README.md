# Chapter 5 The Tool System, Skills, and Plugins

The model only proposes an action. Tools are what query databases, send email, work with Git repositories, or control smart home devices. Once a tool runs, it affects an external system, so this chapter asks not only whether an agent can call a tool but also within what limits, and how to investigate when something goes wrong. If someone on Feishu tells a customer support bot to “delete the entire database,” do not count on the model to refuse. Make sure that entry point has no tool that can do it.

This chapter relies on configuration precedence and validation. If they are new to you, read [Chapter 4](../04_config_models/README.md) first. After this chapter, you should be able to do three things:

- Explain why a tool does or does not appear in a session, and back it up with configuration and logs.
- Write a minimal tool policy for an entry point open to outside users, and test that it denies what it should.
- Decide whether a need calls for a skill or a plugin, and review third-party skills before adopting them.

## Chapter Overview

- **[5.1 Tool Inventory and Invocation Patterns](5.1_tool_inventory.md)**: Where tools come from, how risky they are, and what to specify about their inputs, outputs, failures, and side effects.
- **[5.2 Tool Policies: Allow Rules, Deny Rules, and Policy Layers](5.2_tool_policy.md)**: How `tools.profile`, `tools.allow`, `tools.deny`, and the group, sender, and subagent layers combine.
- **[5.3 How Skills Work: Making Instructions Reusable with the Built-in Library](5.3_skills_plugins.md)**: Plugins add capabilities and skills capture methods. Covers installation and the supply chain risks of sources such as ClawHub.
- **[5.4 Browser Tools and Web Automation](5.4_browser_nodes.md)**: Browser security boundaries, four levels of capability, common commands, and the order in which to troubleshoot.
- **[5.5 Chapter Summary](summary.md)**: Key takeaways and self-check questions.
