## Appendix B: Configuration Templates and Examples

This appendix provides JSON5 examples that follow the official configuration structure. Use them to get a minimal system running quickly and organize the configuration for a gradual transition to production. Fields may change between versions. After making changes, verify the configuration with `doctor` and `status`.

### B.1 Configuration File Location and Format

The default path to the main OpenClaw Gateway configuration file is `~/.openclaw/openclaw.json`. OpenClaw parses the file as JSON5. The examples in this book use JSON5 with comments to make the structure easier to read and maintain.

Manage configuration in two layers.

- Structure: Stable settings such as channel policies, sessions and memory, tool policies, and diagnostics.
- Secrets: Sensitive values such as model provider keys and channel tokens, supplied through environment variables or a secrets manager.

### B.2 Minimal Configuration (Local Mode + Web Verification)

Use this example to get started locally. It enables local mode, writes diagnostics to disk, and keeps the default agent workspace. After startup, verify the system with `health/status`. Then open Control UI Chat from the Dashboard and try a simple exchange.

> [!WARNING]
> OpenClaw strictly validates the configuration against its schema. The Gateway refuses to start if the configuration contains unknown keys.

```json5
{
  gateway: {
    mode: "local",
  },

  logging: {
    file: "/tmp/openclaw/openclaw.log",
    level: "info",
    consoleLevel: "info",
    consoleStyle: "pretty",
    // Note: Redaction is now always on. v2026.8.1 retired redactSensitive, and config validate rejects it.
    // Only redactPatterns remains configurable. It replaces the default list of string rules.
    // Redaction applies on a best-effort basis to console output, logs, diagnostic exports, and OTLP.
    // It does not apply to tool arguments, tool results, or session transcripts.
  },

  diagnostics: {
    enabled: true,
    cacheTrace: {
      enabled: true,
    },
  },

  agents: {
    defaults: {
      workspace: "~/.openclaw/workspace",
    },
  },
}
```

Verification commands:

```bash
openclaw health --json
openclaw status --deep
openclaw dashboard
```

### B.3 Secure WhatsApp Starter Template (Pairing + Allowlist + Group Chat Controls)

This example limits who can trigger the agent and under what conditions.

- Direct messages: Pairing is the default. Direct messages from unknown senders require approval.
- Allowlist: Only explicitly listed numbers can trigger the agent.
- Group chats: Require a mention by default. A group allowlist is also recommended.

```json5
{
  channels: {
    whatsapp: {
      dmPolicy: "pairing",
      allowFrom: ["+15555550123"],

      groupPolicy: "allowlist",
      groupAllowFrom: ["+15555550123"],

      groups: {
        "120363000000000000@g.us": { requireMention: true },
      },
    },
  },

  messages: {
    groupChat: {
      mentionPatterns: ["@openclaw"],
    },
  },
}
```

References for channel login and pairing approval:

- WhatsApp channel: https://docs.openclaw.ai/channels/whatsapp
- `pairing` command: https://docs.openclaw.ai/cli/pairing

### B.4 Minimal Telegram Template (Single Account)

Telegram relies on a bot token, making it convenient for quick verification. This example shows the minimal structure and recommended access controls.

```json5
{
  channels: {
    telegram: {
      enabled: true,
      botToken: "${TELEGRAM_BOT_TOKEN}",

      dmPolicy: "allowlist",
      allowFrom: ["tg:123456789"],

      groupPolicy: "disabled",
    },
  },
}
```

Telegram channel reference: [Telegram](https://docs.openclaw.ai/channels/telegram).

### B.5 Tool Policy Template

The official tool configuration uses `tools.profile` as its baseline and includes `tools.allow` and `tools.deny`. By default, the policy allows all tools in the profile. An explicit deny overrides an allow. Individual channels can apply additional policies by group, room, or peer. See [Tools](https://docs.openclaw.ai/tools) and [Group tool restrictions](https://docs.openclaw.ai/channels/groups#group/channel-tool-restrictions-optional).

```json5
{
  tools: {
    profile: 'coding',
    deny: ['group:runtime'],
  },
  channels: {
    whatsapp: {
      groups: {
        '*': {
          tools: { deny: ['group:runtime', 'write', 'edit', 'apply_patch'] },
        },
      },
    },
    telegram: {
      groups: {
        '*': {
          tools: { deny: ['group:runtime'] },
          toolsBySender: {
            'id:123456789': { alsoAllow: ['write'] },
          },
        },
      },
    },
  },
}
```

### B.6 Persistence and Memory Template

Persistence and memory generally cover two areas: session state and long-term memory. The official documentation describes file layouts, indexing methods, and pruning policies for sessions and memory. Read it before configuring these features: [Sessions](https://docs.openclaw.ai/concepts/session), [Memory](https://docs.openclaw.ai/concepts/memory), [Context Pruning](https://docs.openclaw.ai/concepts/session-pruning), and [Compaction](https://docs.openclaw.ai/concepts/compaction).

The following example outlines a typical session and compaction configuration. It makes session behavior and compaction policies explicit to simplify acceptance testing and troubleshooting. This is an incomplete configuration that you cannot run as written. Before leaving empty objects or placeholder comments in place, use `openclaw config schema` to confirm which fields the target version supports. Then run `openclaw config validate`.

```json5
{
  session: {
    // Session reset, scope, and cleanup policies
  },
  agents: {
    defaults: {
      // Core settings and policies for memory and context compaction
      // Note: Memory search is no longer configured here. OpenClaw retired agents.defaults.memorySearch.
      // Use the top-level memory.search key and agents.entries.*.memory.search for per-agent overrides. See Section 6.3.
      contextPruning: {
        mode: "cache-ttl"
      },
      compaction: {
        enabled: true,
        memoryFlush: {
          // Enabled by default. Set enabled: false only to disable it.
        }
      }
    }
  }
}
```

Base acceptance testing on observable evidence. First use `status --deep` and the logs to confirm that OpenClaw loaded the session and memory settings. Avoid relying solely on impressions from a conversation.

```bash
openclaw status --deep
openclaw logs --limit 500 --json
```

### B.7 Skill File Template

Skills capture procedures for reuse. A common practice is to store workspace skills in `<workspace>/skills/<skill-name>/SKILL.md`. By default, `openclaw skills install` also writes to the `skills/` directory in the current workspace. For details on skill formats and loading, see the official documentation: [Skills](https://docs.openclaw.ai/tools/skills) and [Skills Commands](https://docs.openclaw.ai/cli/skills).

You can reuse the following `SKILL.md` template as written.

```markdown
---
name: channel-troubleshooting
description: Troubleshooting procedure for unresponsive channels, failed pairing, and group messages that fail to trigger the agent
---

# Channel Troubleshooting

## When to Use

A channel does not respond, pairing fails, or group messages fail to trigger the agent.

## Steps

1. Run `openclaw doctor`.
2. Run `openclaw channels capabilities` or `openclaw channels status --probe`.
3. Use the `traceId` in the logs to reconstruct the sequence of events and locate the problem.

## Output Requirements

The output must include the commands, expected output, failure cases, and next steps.
```

> Skills describe methods and procedures. They do not enforce runtime permissions. Use tool policies and sandbox controls to restrict high-risk capabilities.

### B.8 Usage and Acceptance Testing

When testing configurations and extensions, start with self-checks, then run probes, and finish with real interactions.

- Self-checks: Verify dependencies and configuration structure.
- Probes: Confirm that models and channels are available.
- Interactions: Send a few real messages to verify routing, access controls, and tool policies.

### B.9 Field Migration Guide for Earlier Versions

OpenClaw strictly validates configurations against its schema. When you use a configuration file from an earlier version with a newer release, the Gateway will often refuse to start. Run `openclaw doctor --repair` to try an automatic repair, or use the following table of common changes to update the configuration manually.

| Earlier Configuration / Legacy Field | Current Configuration / Best Practice | Notes |
| --- | --- | --- |
| `diagnostics.logPath` | `logging.file` | All logging settings now use the `logging` namespace. |
| `diagnostics.redact` / `maskedEnv` | `logging.redactPatterns` | Redaction settings moved from the diagnostics object to the logging object. v2026.8.1 also retired `logging.redactSensitive`. Redaction is now always on, and only `redactPatterns` remains configurable. |
| Encryption passphrases / API keys written directly in the configuration | Inline environment variable substitution with `${VAR}` or a `SecretRef` object | To simplify auditing and prevent leaks, hardcoding values in JSON is no longer recommended for production. |
| Magic strings beginning with `ENV:` | String interpolation with `${VAR_NAME}` | `ENV:` was a legacy convention or an informal agreement. The current standard executor uses `${}` to resolve environment variables at runtime. |
| `routing.allowFrom` / `routing.groupChat.*` | `channels.whatsapp.allowFrom`, `channels.<channel>.groups."*".requireMention`, `messages.groupChat.*` | Do not move all of `routing.rules` into `messages.groupChat`. Group chat access controls belong in channel policies. Only shared group chat context settings such as `historyLimit` and `mentionPatterns` belong in `messages.groupChat`. |
