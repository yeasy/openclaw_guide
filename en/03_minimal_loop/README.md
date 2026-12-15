# Chapter 3 Quick Start and Your First Conversation

Before using OpenClaw in production, test a local conversation and answer three questions.

- How does a request reach the agent and produce a reply?
- If a request fails, how can you locate the cause before restarting anything?
- How do you specify the agent’s role and limits in a way you can test?

Start by testing the Dashboard’s Chat page locally. Then use diagnostic commands to trace the request, define the agent’s initial instructions, and check which devices can connect. Repeat the same test after each change.

## Chapter Overview

- **[3.1 Getting Started with the Console and Chat](3.1_control_ui_webchat.md)**: Verify the local conversation baseline on the Dashboard's Chat page and learn to use logs to explain what happened at each step.
- **[3.2 Common Diagnostic Commands and Troubleshooting with Logs](3.2_diagnostics.md)**: Follow a consistent four-layer diagnostic sequence and build a chain of evidence so you can avoid changing configurations or prompts based on guesswork.
- **[3.3 Initial Instructions and Agent Persona Configuration](3.3_agent_persona.md)**: Write actionable initial instructions with focused goals, explicit boundaries, and a defined output structure.
- **[3.4 Local Access Boundaries and Device Approval](3.4_pairing_groups.md)**: Understand device approval and default security policies in preparation for connecting channels.
- **[3.5 Chapter Summary](summary.md)**: Key takeaways and self-check questions.

## Learning Objectives

This chapter covers four practical skills.
1. **Test local conversations** in the Dashboard’s Chat view.
2. **Diagnose problems independently**: Apply the four-layer diagnostic sequence and use common troubleshooting commands.
3. **Write instructions**: Design clear, actionable initial instructions and role definitions.
4. **Understand access boundaries**: Explain device approval and default access control policies.

## Prerequisites

- Complete the installation and first-run checks in [Chapter 2](../02_setup/README.md).
- You can open the Dashboard's Chat page in a local browser. Remote environments require port forwarding.
