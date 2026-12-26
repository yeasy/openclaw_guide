# OpenClaw Guide

How to install OpenClaw, start a conversation, and maintain a running system. The full book is available in English and Chinese.

**[Read online](https://baohua.ai/books/openclaw_guide/en/)** · [GitBook (Chinese)](https://yeasy.gitbook.io/openclaw_guide/di-yi-bu-fen-ji-chu-ru-men/01_overview)

[中文首页](README.md) · [English contents](https://github.com/yeasy/openclaw_guide/blob/main/en/SUMMARY.md) · [Chinese PDF (releases)](https://github.com/yeasy/openclaw_guide/releases/latest)

<img src="en/cover.png" width="210" alt="OpenClaw guide cover">

## Highlights

**[OpenClaw](https://github.com/openclaw/openclaw) is an open-source, local-first personal AI assistant**, created by Peter Steinberger. This book covers installation, everyday use, and production operations, and explains how OpenClaw works internally.

- **Hands-on**: Build a minimal working loop from scratch, with ready-to-use configuration templates
- **Internals**: How the Gateway, Agent Loop, tools, sessions, and memory work
- **Operations**: Reliability, security hardening, monitoring, and troubleshooting

## Target Audience & Prerequisites

- **Target Audience**: Individual users interested in AI agents, AI application developers, LLM engineers, and system architects.
- **Prerequisites**: Basic backend development familiarity is expected, such as Node.js or Python fundamentals. If you are new to LLMs and AI agents, see [AI for Beginners](https://baohua.ai/books/ai_beginner_guide/en/) and [Agentic AI Guide](https://baohua.ai/books/agentic_ai_guide/en/).

## Book Structure

| Part | Chapters | Overview |
|------|----------|----------|
| Part 1: Getting Started | Ch 1–4 | Overview, setup, first conversation, configuration & model access |
| Part 2: Advanced Usage | Ch 5–8 | Tools & skills, context memory, multi-agent collaboration, automation & ops |
| Part 3: Internals & Engineering | Ch 9–12 | Gateway protocol, Agent Loop internals, reliability, plugin extensions |
| Part 4: Practice & Optimization | Ch 13–16 | Case studies, performance & cost optimization, troubleshooting, AI ecosystem integration |
| Appendix | — | Glossary, config templates, troubleshooting checklist, API reference, command cheatsheet, version mapping, further reading, environment self-check tool, naming history, volatile facts table |

## Local Preview

Install mdPress, then start the preview from the repository root:

```bash
brew install --cask yeasy/tap/mdpress-cli
mdpress-cli serve
```

## 5-Minute Quick Start

New to OpenClaw? Follow these three steps:

1. **Install** (1 min): `curl -fsSL https://openclaw.ai/install.sh | bash -s -- --no-onboard` (in locked-down environments, download and review the script first or use the [official manual installation method](https://docs.openclaw.ai/install))
2. **Initialize** (2 min): `openclaw onboard --install-daemon` → follow the wizard to configure your model API key and install the background service
3. **Chat** (2 min): Run `openclaw dashboard`, send a message in the console, and confirm that you receive a reply

See [Chapter 2: Setup](https://baohua.ai/books/openclaw_guide/en/02_setup/index.html) and [Chapter 3: First Conversation](https://baohua.ai/books/openclaw_guide/en/03_minimal_loop/index.html).

## Learning Paths

Choose a path that matches your role:

| Role | Core Chapters | Est. Time | What You’ll Achieve |
|------|--------------|-----------|-------------------|
| Individual User | 1→2→3→5→7 | 3–4 hours | Build a personal WhatsApp/Telegram AI assistant |
| App Developer | 1–7→12 | 8–10 hours | Develop custom tools, skills, and multi-agent systems |
| Ops Engineer | 2→3→8→11→14→15 | 6–8 hours | Deploy to production, harden security, and troubleshoot |
| Architect | 1→9→10→12→16 | 6–8 hours | Understand the internals and design enterprise agent architectures |

## Related Books

This book is part of an AI technology series:

| Book | Relationship |
|------|-------------|
| [AI for Beginners](https://baohua.ai/books/ai_beginner_guide/en/) | Zero-to-one AI introduction |
| [Prompt Engineering Guide](https://baohua.ai/books/prompt_engineering_guide/en/) | Agent prompt design fundamentals |
| [Context Engineering Guide](https://baohua.ai/books/context_engineering_guide/en/) | Context management & memory architecture |
| [Claude Technical Guide](https://baohua.ai/books/claude_guide/en/) | Claude MCP protocol, tools & Agentic Coding |
| [Agentic AI Guide](https://baohua.ai/books/agentic_ai_guide/en/) | General agent architecture & multi-agent patterns |
| [AI Security Guide](https://baohua.ai/books/ai_security_guide/en/) | Agent security design & attack/defense practices |
| [LLM Internals](https://baohua.ai/books/llm_internals/en/) | Deep dive into LLM architecture |

## Contributing

We welcome [issues](https://github.com/yeasy/openclaw_guide/issues) and [pull requests](https://github.com/yeasy/openclaw_guide/pulls), especially typo fixes, broken link repairs, additional case studies, and reusable templates.

## License

This book is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
