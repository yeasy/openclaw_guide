# Chapter 5 The Tool System, Skills, and Plugins

Once OpenClaw can answer questions in the console, you can connect it to tools that query databases, send email, work with Git repositories, or control smart home devices.

**The model proposes an action. A tool or extension carries it out.** Since these actions can affect external systems, identify the available tools, define access policies, plan for failures, and keep an audit trail.

Each action needs clear limits and a way to investigate or reverse it. For example, a customer support agent on Feishu must refuse a request to delete the entire database.

Review configuration precedence and profile selection in [Chapter 4](../04_config_models/README.md) before continuing.

Learning objectives:

- Identify the key points where the system can intercept a tool call and determine which boundaries runtime policies must enforce.
- Use allow, deny, and layered tool policies to establish least privilege by default.
- Learn how to enable, disable, and allowlist plugins. Understand how skills and plugins work together and which controls apply to each.
- Learn common browser tool commands and how to diagnose and verify fixes for problems.

## Overview

The chapter covers four aspects of tool management.

```mermaid
flowchart LR
  A["5.1 Tool Inventory and Invocation Patterns<br/>Understanding tools: contracts, categories, and result feedback"] --> B["5.2 Tool Policies<br/>Controlling tools: allow/deny/layered policies"]
  B --> C["5.3 Skills and Plugins<br/>Extending tools: capabilities + methods"]
  C --> D["5.4 Browser Tools<br/>Using tools: hands-on web automation"]
  style A fill:#d4edda
  style B fill:#fff3cd
  style C fill:#d6eaf8
  style D fill:#ffd6cc
```

Section 5.1 defines tools, Section 5.2 explains who can use them, and Section 5.3 covers extensions and reuse. Section 5.4 applies these controls to a higher-risk tool.

## Chapter Guide

- **[5.1 Tool Inventory and Invocation Patterns](5.1_tool_inventory.md)**: Classifies tools from an engineering perspective and explains tool contracts, failure semantics, and invocation patterns.
- **[5.2 Tool Policies: Allow Rules, Deny Rules, and Policy Layers](5.2_tool_policy.md)**: Explains how `tools.allow` and `tools.deny` match tools and how to layer policies by channel and group.
- **[5.3 How Skills Work: Making Instructions Reusable with the Built-in Library](5.3_skills_plugins.md)**: Distinguishes plugins, which extend capabilities, from skills, which standardize methods, and highlights ClawHub supply chain risks.
- **[5.4 Browser Tools and Web Automation](5.4_browser_nodes.md)**: Introduces four progressive levels of browser capabilities, common commands, and a workflow for troubleshooting and verifying fixes.
- **[5.5 Chapter Summary](summary.md)**: Key takeaways and self-check questions.

> Some examples omit a common CLI prefix that your deployment may require. If the shell reports “command not found,” check the local CLI’s `--help` output and compare the syntax with examples in other chapters.
