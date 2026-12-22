## Appendix B: Configuration Templates and Examples

This appendix provides JSON5 examples that follow the official configuration structure. Use them to get a minimal system running quickly and organize the configuration for a gradual transition to production. Fields may change between versions. After making changes, run `openclaw config validate`.

### B.1 Configuration File Location and Format

The default path to the main OpenClaw Gateway configuration file is `~/.openclaw/openclaw.json`. OpenClaw parses the file as JSON5. The examples in this book use JSON5 with comments to make the structure easier to read and maintain.

Manage configuration in two layers.

- Structure: Stable settings such as channel policies, sessions and memory, tool policies, and diagnostics.
- Secrets: Sensitive values such as model provider keys and channel tokens, supplied through environment variables or a secrets manager.

### B.2 Minimal Configuration (Local Mode + Web Verification)

Use this example to get started locally. It enables local mode and keeps the default locations for logs and the agent workspace. After startup, verify the system with `health/status`. Then open Control UI Chat from the Dashboard and try a simple exchange.

> [!WARNING]
> OpenClaw strictly validates the configuration against its schema. The Gateway refuses to start if the configuration contains unknown keys.

```jsonc
{
  gateway: {
    mode: "local",
  },

  logging: {
    level: "info",
    consoleLevel: "info",
    consoleStyle: "pretty",
    // Logs go to ~/.openclaw/logs/ by default. The files store raw, unredacted records, so restrict access to them.
    // Redaction is always on for console output, log queries, diagnostic exports, and OTLP (v2026.8.1 removed redactSensitive).
    // Custom redactPatterns replace the default string rules for console output and OTLP. Tool arguments, tool results, and session transcripts are not redacted.
  },

  agents: {
    defaults: {
      workspace: "~/.openclaw/workspace",
    },
  },
}
```

> Enable `diagnostics.cacheTrace` only temporarily, when investigating cache problems. By default, it writes messages, prompts, and system prompts to `~/.openclaw/logs/cache-trace.jsonl`.

Verification commands:

```bash
openclaw health --json
openclaw status --deep
openclaw dashboard
```

### B.3 Secure WhatsApp Starter Template (Pairing + Allowlist + Group Chat Controls)

This example limits who can trigger the agent and under what conditions.

- Direct messages: Pairing is the default. Direct messages from unknown senders require approval.
- Allowlist: Numbers in `allowFrom` can send direct messages without pairing. In groups, only numbers in `groupAllowFrom` can trigger the agent.
- Group chats: Require a mention by default. A group allowlist is also recommended.

```jsonc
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

Telegram needs only a bot token, making it convenient for quick verification. This example shows the minimal structure and recommended access controls.

```jsonc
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

`tools.profile` provides the baseline set of allowed tools. `tools.allow` and `tools.deny` can only narrow it, and a deny overrides an allow. To add tools outside the profile, use `tools.alsoAllow`. Channels can add restrictions by group, room, or sender. A matching `toolsBySender` entry replaces `tools` for the same group but cannot bypass a global deny. See [Tools](https://docs.openclaw.ai/tools) and [Group tool restrictions](https://docs.openclaw.ai/channels/groups#group/channel-tool-restrictions-optional).

```jsonc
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
          tools: { deny: ['write', 'edit', 'apply_patch'] },
          toolsBySender: {
            // A match replaces the group tools policy above, so list every tool that must stay denied. Only write is restored here.
            'id:123456789': { deny: ['edit', 'apply_patch'] },
          },
        },
      },
    },
  },
}
```

### B.6 Persistence and Memory Template

Persistence and memory generally cover two areas: session state and long-term memory. For storage layouts, indexing methods, and pruning policies, see the official documentation: [Sessions](https://docs.openclaw.ai/concepts/session), [Memory](https://docs.openclaw.ai/concepts/memory), [Context Pruning](https://docs.openclaw.ai/concepts/session-pruning), and [Compaction](https://docs.openclaw.ai/concepts/compaction).

The following example outlines a typical session and compaction configuration. It makes session behavior and compaction policies explicit to simplify acceptance testing and troubleshooting. This is an incomplete configuration that you cannot run as written. Before leaving empty objects or placeholder comments in place, use `openclaw config schema` to confirm which fields the target version supports. Then run `openclaw config validate`.

```jsonc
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

First confirm that the configuration passes validation. Then check the logs for compaction and pruning events. Do not rely solely on impressions from a conversation.

```bash
openclaw config validate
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

1. Run `openclaw doctor --lint`.
2. Run `openclaw channels status --probe`.
3. Use the `traceId` in the logs to find all records for the same request.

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

The Gateway refuses to start if an older configuration contains retired fields. Run `openclaw doctor --fix` first, then resolve anything it still reports. The following table lists common fields. For structural migrations, see [Appendix F](version_mapping.md). For the complete list, see the [official migration table](https://docs.openclaw.ai/gateway/doctor/config-migrations).

| Earlier Field | Current Form | Notes |
| --- | --- | --- |
| `logging.redactSensitive` | Remove the key. Put custom rules in `logging.redactPatterns` | Doctor removes the old key. Since v2026.8.1, redaction of outbound logs and diagnostics is always on. |
| Top-level `audit` | `logging.audit` | Migrated by doctor. |
| `agents.defaults.memorySearch` | `memory.search` | Migrated by doctor. Per-agent overrides move to `agents.entries.*.memory.search`. |
| `messages.tts` | Top-level `tts` | Migrated by doctor. |
| `session.idleMinutes` | `session.reset.idleMinutes` | Migrated by doctor. |
| `gateway.nodes.allowCommands` / `denyCommands` | `gateway.nodes.commands.allow` / `deny` | Migrated by doctor. |
| `routing.allowFrom` / `routing.groupChat.*` | `channels.whatsapp.allowFrom`, `channels.<channel>.groups."*".requireMention`, `messages.groupChat.*` | The current doctor no longer converts these fields. It leaves the configuration unchanged and stops. [Upgrade to `2026.9.5` first](https://docs.openclaw.ai/install/updating#upgrading-very-old-versions) and run that version’s doctor. Group chat access controls belong in channel policies. Only shared settings such as `historyLimit` and `mentionPatterns` belong in `messages.groupChat`. |
| API keys written directly in the configuration | `${VAR}` environment variable substitution or a `SecretRef` | Plaintext still works but is unsuitable for production. |
