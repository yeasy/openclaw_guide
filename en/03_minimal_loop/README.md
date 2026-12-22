# Chapter 3 Quick Start and Your First Conversation

A successful installation only shows that the program starts. Before you rely on OpenClaw for real work, answer three questions.

- How does a request reach the agent and produce a reply?
- If a request fails, how can you locate the cause before restarting anything?
- How do you specify the agent’s role and limits in a way you can test?

Start by testing the Dashboard’s Chat page locally. Then learn the diagnostic commands and a fixed troubleshooting order, write the agent’s initial instructions, and check which devices can reach the Gateway. Repeat the same tests after each change.

## Chapter Overview

- **[3.1 Getting Started with the Console and Chat](3.1_control_ui_webchat.md)**: Test a local conversation on the Dashboard's Chat page and find the matching log records.
- **[3.2 Common Diagnostic Commands and Troubleshooting with Logs](3.2_diagnostics.md)**: Locate failures in a fixed order: process and Gateway, channels, models, then logs.
- **[3.3 Initial Instructions and Agent Persona Configuration](3.3_agent_persona.md)**: Write goals, boundaries, and output structure as requirements you can check.
- **[3.4 Local Access Boundaries and Device Approval](3.4_pairing_groups.md)**: Distinguish device approval from channel-side sender controls, and learn the defaults for each.
- **[3.5 Chapter Summary](summary.md)**: Key takeaways and self-check questions.

## Prerequisites

- Complete the installation and first-run checks in [Chapter 2](../02_setup/README.md).
- You can open the Dashboard's Chat page in a local browser. Remote environments require port forwarding.
