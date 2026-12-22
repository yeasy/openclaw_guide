# Chapter 7 Multichannel Delivery and Multi-Agent Collaboration

The earlier chapters covered installation, configuration, and conversations in the Dashboard. This chapter connects OpenClaw to Telegram, WhatsApp, and Feishu and divides message handling among several agents.

As channels, groups, and agents multiply, most failures come from unclear boundaries. This chapter covers three of them:

- Channel policies determine who can trigger an agent.
- Routing bindings determine which agent handles a message.
- Tool policies and sandboxing determine what an agent can do.

By the end of the chapter, you should be able to explain why any given message was accepted, which agent handled it, and where to look when something goes wrong.

## Chapter Overview

- **[7.1 Connecting Channels and Managing Entry Points](7.1_telegram_whatsapp.md)**: Setup steps for Telegram and WhatsApp, direct and group chat policies, and isolation across multiple accounts.
- **[7.2 Feishu Integration Guide](7.2_lark_integration.md)**: The order of configuration across the Feishu Open Platform and OpenClaw, and common failure points.
- **[7.3 Routing Basics: From One Agent to Many](7.3_routing_basics.md)**: How to write bindings, the order in which they match, and how agent state is separated.
- **[7.4 Collaboration Patterns: Subagents and Broadcast Groups](7.4_collaboration_patterns.md)**: Delegation, concurrency and depth limits, broadcast groups, message queuing, and result delivery.
- **[7.5 Chapter Summary](summary.md)**: Key takeaways and a self-assessment.
