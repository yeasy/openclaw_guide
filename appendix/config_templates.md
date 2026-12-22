## 附录 B：配置模板与样例

本附录提供与官方配置结构对齐的 JSON5 示例，用于快速搭建最小可用系统，并给出可逐步演进到生产的配置组织方式。字段可能随版本变化，变更后应运行 `openclaw config validate`。

### B.1 配置文件位置与格式

OpenClaw Gateway 的主配置文件默认路径为 `~/.openclaw/openclaw.json`。配置文件按 JSON5 解析；本书中的示例使用带注释的 JSON5 风格展示结构，便于阅读与维护。

建议把配置治理拆成两层。

- 结构层：渠道策略、会话与记忆、工具治理、诊断配置等稳定结构。
- 机密层：模型供应商密钥、渠道令牌等敏感字段，通过环境变量或密钥系统注入。

### B.2 最小可用配置（本地模式 + Web 验证）

该示例用于本地起步：启用本地模式，日志与智能体工作区沿用默认位置。启动后用 `health/status` 验证，再用 Dashboard 进入 Control UI Chat 做最小交互。

> [!WARNING]
> OpenClaw 对配置会有严格的 Schema 校验。配置未知键会导致 Gateway 拒绝启动。

```jsonc
{
  gateway: {
    mode: "local",
  },

  logging: {
    level: "info",
    consoleLevel: "info",
    consoleStyle: "pretty",
    // 日志默认写入 ~/.openclaw/logs/，文件保存未脱敏的原始记录，应限制访问
    // 控制台、日志查询、诊断导出与 OTLP 的脱敏固定开启（redactSensitive 已在 v2026.8.1 移除）
    // 自定义 redactPatterns 会替换控制台与 OTLP 的默认字符串规则；工具参数、工具结果与会话 transcript 不脱敏
  },

  agents: {
    defaults: {
      workspace: "~/.openclaw/workspace",
    },
  },
}
```

> 排查缓存问题时才临时启用 `diagnostics.cacheTrace`：它默认把消息、提示词与系统提示词写入 `~/.openclaw/logs/cache-trace.jsonl`。

操作验证命令：

```bash
openclaw health --json
openclaw status --deep
openclaw dashboard
```

### B.3 WhatsApp 安全起步模板（配对 + 允许列表 + 群聊门控）

该示例限制谁能触发智能体、在什么条件下触发。

- 私聊：默认配对，陌生私聊必须审批。
- 允许列表：`allowFrom` 中的号码私聊无须配对；群内只有 `groupAllowFrom` 中的号码能触发。
- 群聊：默认要求提及，并建议配合群组允许列表。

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

渠道登录与配对审批参考：

- WhatsApp 渠道：https://docs.openclaw.ai/channels/whatsapp
- pairing 命令：https://docs.openclaw.ai/cli/pairing

### B.4 Telegram 最小模板（单账号）

Telegram 只需一个机器人令牌，适合快速验证。该示例展示最小结构与建议的访问控制。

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

Telegram 渠道参考：[Telegram](https://docs.openclaw.ai/channels/telegram)。

### B.5 工具治理模板

`tools.profile` 给出基础允许集合，`tools.allow` 与 `tools.deny` 只能进一步收窄，deny 优先于 allow；要追加 profile 之外的工具，用 `tools.alsoAllow`。渠道还可按群组、房间或发送者叠加限制；匹配到的 `toolsBySender` 条目会取代同一群组的 `tools`，但不能绕过全局 deny。参考：[Tools](https://docs.openclaw.ai/tools) 与 [Group tool restrictions](https://docs.openclaw.ai/channels/groups#group/channel-tool-restrictions-optional)。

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
            // 命中后整体取代上面的群组 tools，须重新列出仍要禁止的工具；此处只放开 write
            'id:123456789': { deny: ['edit', 'apply_patch'] },
          },
        },
      },
    },
  },
}
```

### B.6 持久化与记忆模板

持久化与记忆通常分为两部分：会话状态与长期记忆。存储布局、索引方式与裁剪策略见官方文档：[会话](https://docs.openclaw.ai/concepts/session)、[记忆](https://docs.openclaw.ai/concepts/memory)、[上下文裁剪](https://docs.openclaw.ai/concepts/session-pruning)、[压缩](https://docs.openclaw.ai/concepts/compaction)。

下面示例展示了常见的“会话与压缩”配置骨架。示例明确写出会话行为与压缩策略，便于验收与排障。它不是可直接粘贴运行的完整配置：保留空对象或占位注释前，应先用 `openclaw config schema` 确认目标版本支持的字段，再用 `openclaw config validate` 验证。

```jsonc
{
  session: {
    // 会话的重置、作用域与清理策略
  },
  agents: {
    defaults: {
      // 记忆与上下文压缩的核心开关与策略
      // 注意：记忆搜索不在这里配置——agents.defaults.memorySearch 已退役，
      // 现为顶层 memory.search（按智能体覆盖用 agents.entries.*.memory.search），见 6.3 节
      contextPruning: {
        mode: "cache-ttl"
      },
      compaction: {
        enabled: true,
        memoryFlush: {
          // 默认启用；需要关闭时才设置 enabled: false
        }
      }
    }
  }
}
```

先确认配置通过校验，再从日志核对压缩与裁剪事件，不要只凭对话观感判断。

```bash
openclaw config validate
openclaw logs --limit 500 --json
```

### B.7 技能文件模板

技能体系用于固化流程方法。工作区技能通常放在 `<workspace>/skills/<skill-name>/SKILL.md`；若通过 `openclaw skills install` 安装，默认也会写入当前工作区的 `skills/` 目录。技能的格式与加载方式见官方说明：[技能机制](https://docs.openclaw.ai/tools/skills)、[技能命令](https://docs.openclaw.ai/cli/skills)。

下面给出一个可直接复用的 `SKILL.md` 模板。

```markdown
---
name: channel-troubleshooting
description: 渠道不回消息、配对失败、群聊不触发时的排障流程
---

# 渠道排障

## 适用场景

渠道不回消息、配对失败、群聊不触发。

## 步骤

1. 运行 `openclaw doctor --lint`。
2. 运行 `openclaw channels status --probe`。
3. 用日志中的 `traceId` 关联同一次请求的记录。

## 输出要求

输出必须包含：命令、预期输出、异常分支与下一步。
```

> 技能是方法与步骤，不是运行时权限边界；高风险能力仍应由工具策略与沙箱控制。

### B.8 使用说明与验收建议

配置与扩展的验收建议遵循“先自检、再探针、最后做真实交互”的顺序：

- 自检：先确保依赖与配置结构无误。
- 探针：再确认模型与渠道可用。
- 交互：最后再用少量真实消息验证路由、门控与工具策略。

### B.9 历史版本字段迁移映射表

旧版配置中的已退役字段会使 Gateway 拒绝启动。先运行 `openclaw doctor --fix`，再处理它报告的剩余项。常见字段如下，结构性迁移见[附录 F](version_mapping.md)，完整清单见[官方迁移表](https://docs.openclaw.ai/gateway/doctor/config-migrations)：

| 旧字段 | 当前写法 | 备注 |
| --- | --- | --- |
| `logging.redactSensitive` | 删除该键；自定义规则写入 `logging.redactPatterns` | 由 doctor 删除，v2026.8.1 起外发脱敏固定开启。 |
| 顶层 `audit` | `logging.audit` | 由 doctor 迁移。 |
| `agents.defaults.memorySearch` | `memory.search` | 由 doctor 迁移；按智能体覆盖的写法改为 `agents.entries.*.memory.search`。 |
| `messages.tts` | 顶层 `tts` | 由 doctor 迁移。 |
| `session.idleMinutes` | `session.reset.idleMinutes` | 由 doctor 迁移。 |
| `gateway.nodes.allowCommands` / `denyCommands` | `gateway.nodes.commands.allow` / `deny` | 由 doctor 迁移。 |
| `routing.allowFrom` / `routing.groupChat.*` | `channels.whatsapp.allowFrom`、`channels.<channel>.groups."*".requireMention`、`messages.groupChat.*` | 当前 doctor 不再转换，会保留原配置并停止。须[先升级到 `2026.9.5`](https://docs.openclaw.ai/install/updating#upgrading-very-old-versions) 并运行该版本的 doctor。群聊门控属于渠道策略，只有 `historyLimit`、`mentionPatterns` 等通用项进入 `messages.groupChat`。 |
| 直接写入的 API Key | `${VAR}` 环境变量替换或 `SecretRef` | 明文仍可用，但不宜用于生产环境。 |
