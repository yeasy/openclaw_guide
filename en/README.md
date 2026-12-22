# OpenClaw Guide

How to install OpenClaw, start a conversation, and maintain a running system.

**[Read online](https://baohua.ai/books/openclaw_guide/en/)** · [Chinese edition](https://baohua.ai/books/openclaw_guide/) · [GitBook (Chinese)](https://yeasy.gitbook.io/openclaw_guide/di-yi-bu-fen-ji-chu-ru-men/01_overview)

[Contents on GitHub](https://github.com/yeasy/openclaw_guide/blob/main/en/SUMMARY.md) · [Download PDF](https://github.com/yeasy/openclaw_guide/releases/download/preview-pdf/oc_guide-en.pdf)

<img src="cover.png" width="210" alt="OpenClaw Guide cover">

## About This Book

[OpenClaw](https://github.com/openclaw/openclaw) is an open-source, local-first personal AI assistant created by Peter Steinberger. This book covers installation, everyday use, and the design and implementation of its core components.

- **Getting started**. Set up a working assistant with reusable configuration templates.
- **Internals**. Learn how the Gateway, agent loop, and tools work together, and how OpenClaw manages sessions and memory.
- **Operations**. Monitor the system, improve reliability and security, and diagnose failures.

## Audience and Prerequisites

- **Audience**: Individual users interested in AI agents, AI application developers, engineers who deploy language models, system architects, and others.
- **Prerequisites**: You should know the basics of backend development, such as the fundamentals of Node.js or Python, and have a basic understanding of large language models (LLMs) and AI agents. For an introduction, see [AI for Beginners](https://baohua.ai/books/ai_beginner_guide/en/) and [Agentic AI Guide](https://baohua.ai/books/agentic_ai_guide/en/).

## Where to Start

- **Install OpenClaw and have your first conversation** · Follow [Chapter 2](02_setup/README.md) to install and initialize OpenClaw, then follow [Chapter 3](03_minimal_loop/README.md) to have your first conversation in the console.
- **Understand how OpenClaw works** · Read [Chapter 9, The Gateway Control Plane and Protocols](09_gateway_protocol/README.md), and [Chapter 10, Inside the Agent Loop Runtime](10_agent_loop/README.md), to learn how the Gateway handles requests and how agents call tools.
- **Deploy and operate OpenClaw** · Start with [Chapter 8, Automation and Secure Operations](08_automation_ops/README.md), and [Chapter 11, Implementing Reliability and Security Mechanisms](11_reliability_security/README.md). Then use the [troubleshooting decision trees in Chapter 15](15_troubleshooting_trees/README.md) to isolate problems layer by layer.

<details>

<summary>Quick Start Commands</summary>

1. **Install** · On macOS, Linux, or WSL2, run `curl -fsSL https://openclaw.ai/install.sh | bash -s -- --no-onboard`. In managed environments, you can download and review the script first or use the [official manual installation method](https://docs.openclaw.ai/install).
2. **Initialize** · Run `openclaw onboard --install-daemon` and follow the wizard to complete the initial setup and install the background service.
3. **Chat** · Run `openclaw dashboard`. Send a message in the console that opens in your browser and verify that you receive a reply.

</details>

## Learning Roadmap

```mermaid
graph LR
    START["Start"] --> Q{"What's your role?"}
    Q -->|"Individual user<br/>I want to get started quickly"| P1["Chapter 1 Overview<br/>→ Chapters 2–3 Installation and First Conversation<br/>→ Chapter 5 Tools and Skills<br/>→ Chapter 7 Connecting Channels"]
    Q -->|"Application developer<br/>I want extensive customization"| P2["Chapters 1–4 Fundamentals<br/>→ Chapters 5–7 Tools, Memory, and Multiple Agents<br/>→ Chapter 12 Plugin Extensions"]
    Q -->|"Enterprise operations engineer<br/>I want to deploy to production"| P3["Chapters 2–3 Quick Start<br/>→ Chapter 8 Operations Automation<br/>→ Chapter 11 Reliability and Security<br/>→ Chapters 14–15 Optimization and Troubleshooting"]
    Q -->|"Architect<br/>I want to understand how it works"| P4["Chapter 1 Overview<br/>→ Chapters 9–10 Gateway and Agent Loop<br/>→ Chapter 12 Building Extensions<br/>→ Chapter 16 AI Ecosystem Integration"]
    P1 --> ADV["Advanced topics: Read the remaining chapters as needed"]
    P2 --> ADV
    P3 --> ADV
    P4 --> ADV
```

<details>

<summary>Reading Paths by Role</summary>

| Role | Core Chapters | Estimated Time | What You’ll Be Able to Do |
|------|---------|---------|------------|
| Individual user | 1→2→3→5→7 | 3–4 hours | Build a personal AI assistant for WhatsApp or Telegram |
| Application developer | 1–7→12 | 8–10 hours | Develop custom tools, skills, and multi-agent systems |
| Enterprise operations engineer | 2→3→8→11→14→15 | 6–8 hours | Deploy OpenClaw to production, harden security, and troubleshoot problems |
| Architect | 1→9→10→12→16 | 6–8 hours | Understand the internals and design enterprise agent architectures |

</details>

## Book Structure

| Part | Chapters | Overview |
|------|------|----------|
| Part 1: Getting Started | Chapters 1–4 | Overview, environment setup, first conversation, configuration, and model integration |
| Part 2: Advanced Usage | Chapters 5–8 | Tools and skills, context and memory, multi-agent collaboration, and operations automation |
| Part 3: Internals and Engineering | Chapters 9–12 | Gateway protocol, Agent Loop internals, reliability mechanisms, and plugin extensions |
| Part 4: In-Depth Guide to Practical Applications and Optimization | Chapters 13–16 | Case studies, performance and cost optimization, troubleshooting decision trees, and integration with major AI ecosystems |
| Appendices | — | Glossary, configuration templates and examples, troubleshooting checklist, API and SDK reference, command quick reference, version mapping and upgrade guide, further reading and references, environment self-check tool, naming history, and a checklist for verifying facts that change frequently |

## Recommended Reading

This book is part of a series on AI technology. The following books complement it.

| Book | How It Complements This Guide |
|------|------------|
| [AI for Beginners](https://baohua.ai/books/ai_beginner_guide/en/) | An introduction for readers with no prior AI experience |
| [Prompt Engineering Guide](https://baohua.ai/books/prompt_engineering_guide/en/) | The theoretical foundations of prompt design for agents |
| [Context Engineering Guide](https://baohua.ai/books/context_engineering_guide/en/) | Context management and memory architecture design for agents |
| [Claude Technical Guide](https://baohua.ai/books/claude_guide/en/) | MCP, tool use, and agentic coding with Claude |
| [Agentic AI Guide](https://baohua.ai/books/agentic_ai_guide/en/) | General agent architectures and patterns for multi-agent collaboration |
| [AI Security Guide](https://baohua.ai/books/ai_security_guide/en/) | Security design and offensive and defensive practices for agent systems |
| [LLM Internals](https://baohua.ai/books/llm_internals/en/) | The principles and architecture of large language models |

## Contributions and Feedback

We welcome [issues](https://github.com/yeasy/openclaw_guide/issues) and [pull requests](https://github.com/yeasy/openclaw_guide/pulls), especially typo corrections, fixes for broken links, additional case studies, and reusable templates.

<details>

<summary>Local Preview</summary>

Install mdPress, then start the preview from the repository root.

```bash
brew install --cask yeasy/tap/mdpress-cli
mdpress-cli serve
```

</details>

## License

This book is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
