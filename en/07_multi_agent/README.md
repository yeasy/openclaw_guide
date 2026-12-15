# Chapter 7 Multichannel Delivery and Multi-Agent Collaboration

The earlier chapters covered local installation and a first conversation in the Dashboard. This chapter extends that setup to production, where OpenClaw can serve Telegram, WhatsApp, and Feishu groups and divide work among specialist agents.

As the number of channels, groups, and peers grows, unclear responsibilities can cause problems. Who can trigger the system? Which agent handles a request? What risks do its tools introduce? How can you retrace an incident?

Three controls help answer these questions.

- Channel policies limit who can trigger the system and in which groups.
- Routing bindings determine which agent handles each entry point.
- Tool policies and sandbox restrictions define which operations agents may perform.

**Learning Objectives**

- Connect OpenClaw to Telegram, WhatsApp, or Feishu and explain how the integration works.
- Design a channel isolation policy, for example by using separate accounts for customer support and internal operations.
- Configure specialist agents for different domains or user groups and route requests to them automatically.

## Chapter Overview

- **[7.1 Connecting Channels and Managing Entry Points](7.1_telegram_whatsapp.md)**: Walk through the Telegram and WhatsApp integration process, direct and group chat policies, and isolation across multiple accounts.
- **[7.2 Feishu Integration Guide](7.2_lark_integration.md)**: Follow the end-to-end integration process for the Feishu Open Platform and learn how to avoid common pitfalls.
- **[7.3 Routing Basics: From One Agent to Many](7.3_routing_basics.md)**: Explore routing bindings, precedence in the decision chain, and memory storage isolation.
- **[7.4 Collaboration Patterns: Subagents and Broadcast Groups](7.4_collaboration_patterns.md)**: Learn how to divide work among parallel subagents, deliver messages to broadcast groups, queue messages, and report results back.
- **[7.5 Chapter Summary](summary.md)**: Review the key takeaways and check your understanding.
