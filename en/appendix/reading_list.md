## Appendix G: Further Reading and References

This appendix collects advanced reading on OpenClaw, theoretical papers, and related open source projects for further study.

### G.1 Core Official Resources

The OpenClaw Guide draws primarily on the official documentation and release notes:

- [OpenClaw Official Website](https://openclaw.ai/)
- [Official OpenClaw Repository](https://github.com/openclaw/openclaw)
- [Official OpenClaw Documentation](https://docs.openclaw.ai/)
- Documentation for key components:
  - [Getting Started](https://docs.openclaw.ai/start/getting-started)
  - [Onboarding](https://docs.openclaw.ai/start/wizard)
  - [CLI Command: Health](https://docs.openclaw.ai/cli/health)
  - [CLI Command: Status](https://docs.openclaw.ai/cli/status)
  - [Gateway Architecture](https://docs.openclaw.ai/concepts/architecture)
  - [Built-in Tools](https://docs.openclaw.ai/tools)
  - [Model Providers](https://docs.openclaw.ai/providers)
  - [Model Failover](https://docs.openclaw.ai/concepts/model-failover)
  - [Gateway Runbook](https://docs.openclaw.ai/gateway)
  - [Security Configuration](https://docs.openclaw.ai/gateway/security)
  - [Device Pairing](https://docs.openclaw.ai/channels/pairing)
- Past releases and updates (see the Releases page for the authoritative record):
  - [OpenClaw Releases](https://github.com/openclaw/openclaw/releases)
  - [v2026.2.19 Release](https://github.com/openclaw/openclaw/releases/tag/v2026.2.19)
  - [v2026.1.29 Release](https://github.com/openclaw/openclaw/releases/tag/v2026.1.29)

### G.2 Theoretical and Survey Papers

The following foundational studies and surveys explain the core mechanisms of agent systems:

- [ReAct: Synergizing Reasoning and Acting in Language Models (arXiv:2210.03629)](https://arxiv.org/abs/2210.03629)
- [Toolformer: Language Models Can Teach Themselves to Use Tools (arXiv:2302.04761)](https://arxiv.org/abs/2302.04761)
- [A survey on large language model based autonomous agents (Front. Comput. Sci., 2024)](https://doi.org/10.1007/s11704-024-40231-1)
- [Large Language Model Based Multi-agents: A Survey of Progress and Challenges (IJCAI 2024)](https://www.ijcai.org/proceedings/2024/890)
- [Survey on Evaluation of LLM-based Agents (arXiv:2503.16416)](https://arxiv.org/abs/2503.16416)
- [A Survey on the Feedback Mechanism of LLM-based AI Agents (IJCAI 2025)](https://www.ijcai.org/proceedings/2025/1175)

### G.3 Related Books and Introductory Projects

Other open source guides and reference projects cover AI fundamentals, prompt engineering, and the development of agent systems:

- [AI for Beginners](https://baohua.ai/books/ai_beginner_guide/en/): A hands-on introduction to AI fundamentals.
- [Agentic AI Guide](https://baohua.ai/books/agentic_ai_guide/en/): A survey of recent advances in theory and applications.
- [Prompt Engineering Guide](https://baohua.ai/books/prompt_engineering_guide/en/): Systematic techniques for optimizing prompts.
- [Context Engineering Guide](https://baohua.ai/books/context_engineering_guide/en/): Context management and memory optimization.
- [Claude Technical Guide](https://baohua.ai/books/claude_guide/en/): A guide to the Claude ecosystem.
- [AI Security Guide](https://baohua.ai/books/ai_security_guide/en/): Securing language model applications.

**Other well-known open source agent frameworks and platforms**:
- [LangChain](https://github.com/langchain-ai/langchain): A development framework for building context-aware reasoning applications.
- [AutoGPT](https://github.com/Significant-Gravitas/AutoGPT): A prominent early experimental framework for autonomous agents.
- [MetaGPT](https://github.com/FoundationAgents/MetaGPT): A multi-agent collaboration framework that incorporates standard operating procedures (SOPs).
- [Dify](https://github.com/langgenius/dify): A feature-rich open source platform for developing and orchestrating LLM applications.
- [DSPy](https://github.com/stanfordnlp/dspy): An open source framework from Stanford University for calling models through programming rather than prompting.

### G.4 References for [Chapter 3](../03_minimal_loop/README.md)

- Dashboard command: https://docs.openclaw.ai/cli/dashboard
- Health command: https://docs.openclaw.ai/cli/health
- Control UI (Dashboard): https://docs.openclaw.ai/web/dashboard
- Control UI overview: https://docs.openclaw.ai/web/control-ui
- Models command: https://docs.openclaw.ai/cli/models
- Channels command: https://docs.openclaw.ai/cli/channels
- Status command: https://docs.openclaw.ai/cli/status
- Doctor command: https://docs.openclaw.ai/cli/doctor
- Groups overview: https://docs.openclaw.ai/channels/groups
- WhatsApp group messages: https://docs.openclaw.ai/channels/group-messages
- pairing command: https://docs.openclaw.ai/cli/pairing
- Gateway configuration: https://docs.openclaw.ai/gateway/configuration

### G.5 References for [Chapter 5](../05_tools_skills/README.md)

- Built-in tools: https://docs.openclaw.ai/tools
- Tool configuration: https://docs.openclaw.ai/gateway/config-tools

### G.6 References for [Chapter 6](../06_context_memory/README.md)

- How sessions work: https://docs.openclaw.ai/concepts/session
- Agent configuration reference: https://docs.openclaw.ai/gateway/config-agents
- Tool result pruning settings: https://docs.openclaw.ai/gateway/config-agents/heartbeat-compaction-and-streaming
- Session pruning concepts: https://docs.openclaw.ai/concepts/session-pruning
- How memory works: https://docs.openclaw.ai/concepts/memory
- Compaction and memory flushing: https://docs.openclaw.ai/concepts/compaction
- Memory configuration reference: https://docs.openclaw.ai/reference/memory-config

### G.7 References for [Chapter 9](../09_gateway_protocol/README.md)

- Gateway: https://docs.openclaw.ai/gateway
- Health command: https://docs.openclaw.ai/cli/health
- Status command: https://docs.openclaw.ai/cli/status

### G.8 References for [Chapter 11](../11_reliability_security/README.md)

- Configuring models: https://docs.openclaw.ai/gateway/configuration-reference#models
- Multi-agent sandbox tools: https://docs.openclaw.ai/tools/multi-agent-sandbox-tools
- Models command: https://docs.openclaw.ai/cli/models
- Model Failover: https://docs.openclaw.ai/concepts/model-failover
- Security: https://docs.openclaw.ai/gateway/security
- Tools: https://docs.openclaw.ai/tools
