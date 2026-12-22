## 附录 E：命令速查手册

本附录汇总 OpenClaw 的终端 CLI 命令与聊天斜杠命令，供日常操作时快速查阅。命令参数可能随版本演进，建议以 `openclaw <命令> --help` 的实际输出为准。

> 本表收录常用的 CLI 命令；`memory`、`mcp`、`backup` 等命令的用法见相应章节。`/subagents`、`/codex` 等只在特定场景使用的入口未收录，用法见[官方斜杠命令文档](https://docs.openclaw.ai/tools/slash-commands)。另需区分：[3.1](../03_minimal_loop/3.1_control_ui_webchat.md) 里的 `/chat`、`/sessions`、`/automations`、`/settings/agents/<id>` 等是 Control UI 的**页面路由**，不是聊天斜杠命令。

### E.1 基础操作与服务管理

| 命令 | 说明 | 关联章节 |
|---|---|---|
| `openclaw --version` | 查看当前版本号 | [2.1](../02_setup/2.1_requirements.md) |
| `openclaw --help` | 查看所有可用命令与用法 | — |
| `openclaw tui` | 打开终端交互对话界面 | [2.3](../02_setup/2.3_onboarding.md) |
| `openclaw dashboard` | 打开网页控制台（Dashboard） | [3.1](../03_minimal_loop/3.1_control_ui_webchat.md) |
| `openclaw gateway restart` | 重启网关服务；多数配置改动会热应用或自动重启，通常无须手动执行 | [4.1](../04_config_models/4.1_config_system.md) |
| `openclaw gateway stop` | 停止网关服务，在脚本等非交互环境中须加 `--force`；不要用作“重启”的前半步 | — |
| `openclaw update` | 更新到最新版本 | [2.2](../02_setup/2.2_installation.md) |
| `openclaw update status` | 查看当前安装与更新状态 | [2.2](../02_setup/2.2_installation.md) |
| `openclaw update --dry-run` | 预演更新，不实际安装 | [2.2](../02_setup/2.2_installation.md) |
| `openclaw update --channel stable` | 切换到稳定版通道并更新 | [2.2](../02_setup/2.2_installation.md) |
| `openclaw update --channel beta` | 切换到测试版通道并更新 | [2.2](../02_setup/2.2_installation.md) |
| `openclaw update --channel dev` | 切换到开发通道并更新 | [2.2](../02_setup/2.2_installation.md) |

### E.2 安装、初始化与配置

| 命令 | 说明 | 关联章节 |
|---|---|---|
| `openclaw setup` | 全新系统进入引导流程，已配置系统打开交互式 OpenClaw 对话 | [2.3](../02_setup/2.3_onboarding.md) |
| `openclaw setup --baseline` | 只创建配置文件、工作区与会话目录，不进入向导 | [2.3](../02_setup/2.3_onboarding.md) |
| `openclaw onboard` | 启动引导式流程，会询问是否安装后台服务 | [2.3](../02_setup/2.3_onboarding.md) |
| `openclaw setup --wizard` | 从 `setup` 入口进入交互式向导 | [2.3](../02_setup/2.3_onboarding.md) |
| `openclaw onboard --install-daemon` | 启动完整向导，并安装后台服务 | [2.3](../02_setup/2.3_onboarding.md) |
| `openclaw configure` | 重新进入配置向导（可随时修改设置） | [2.3](../02_setup/2.3_onboarding.md) |
| `openclaw config file` | 查看当前配置文件路径 | [4.1](../04_config_models/4.1_config_system.md) |
| `openclaw config get <路径>` | 读取指定配置项的当前值 | [4.1](../04_config_models/4.1_config_system.md) |
| `openclaw config set <路径> <值>` | 非交互式更新指定配置项 | [4.1](../04_config_models/4.1_config_system.md) |
| `openclaw config unset <路径>` | 删除指定配置项（迁移旧字段时常用） | [4.1](../04_config_models/4.1_config_system.md) |
| `openclaw config validate` | 校验配置文件结构与字段合法性 | [4.1](../04_config_models/4.1_config_system.md) |
| `openclaw config schema` | 查看当前版本支持的配置 schema | [4.1](../04_config_models/4.1_config_system.md) |

### E.3 诊断与排障

| 命令 | 说明 | 关联章节 |
|---|---|---|
| `openclaw doctor` | 交互式体检；不带 `--fix` 也可能迁移旧配置与状态，只读诊断用 `openclaw doctor --lint` | [3.2](../03_minimal_loop/3.2_diagnostics.md) |
| `openclaw doctor --fix` | 应用推荐修复（与 `--repair` 等价）；期间会停止并重启托管 Gateway | [3.2](../03_minimal_loop/3.2_diagnostics.md) |
| `openclaw health --json` | 健康探针（适合自动化） | [3.2](../03_minimal_loop/3.2_diagnostics.md) |
| `openclaw status` | 查看运行状态（Gateway 是否在线、端口等） | [3.2](../03_minimal_loop/3.2_diagnostics.md) |
| `openclaw status --deep` | 渠道健康（支持时做实时探测）与安全审计 | [3.2](../03_minimal_loop/3.2_diagnostics.md) |
| `openclaw status --usage` | 供应商配额/窗口快照；不等同于成本趋势报表 | [14.3](../14_performance_cost/14.3_usage_budget.md) |
| `openclaw status --all` | 只读的完整诊断，适合粘贴求助；含安全审计、插件兼容性与记忆向量检查 | [15.1](../15_troubleshooting_trees/15.1_diagnostic_decision_trees.md) |
| `openclaw logs` | 查看最近日志 | [3.2](../03_minimal_loop/3.2_diagnostics.md) |
| `openclaw logs --follow --json` | 实时跟踪结构化日志 | [3.2](../03_minimal_loop/3.2_diagnostics.md) |
| `openclaw logs --limit <N> --json` | 取日志快照证据；排障清单优先用它而不是 `--follow` | [附录 C](troubleshooting_checklist.md) |
| `openclaw gateway probe` | 主动探测 Gateway 可达性 | [15.1](../15_troubleshooting_trees/15.1_diagnostic_decision_trees.md) |
| `openclaw gateway stability --json` | 查看最近的稳定性诊断事件（如超大负载、内存压力） | [15.2](../15_troubleshooting_trees/15.2_high_concurrency_diagnosis.md) |
| `openclaw gateway stability --bundle latest --export` | 将最近一次致命退出、关停超时或重启失败的事件包导出为可分享的 zip | [15.2](../15_troubleshooting_trees/15.2_high_concurrency_diagnosis.md) |
| `openclaw gateway diagnostics export --json` | 导出用于提 Issue 的脱敏诊断包，外发前仍须审阅；聊天内对应 `/diagnostics` | [附录 C](troubleshooting_checklist.md) |
| `openclaw proxy validate` | 校验托管代理运行时路径（`proxy.enabled` / `proxy.proxyUrl` / `OPENCLAW_PROXY_URL`） | [附录 H](env_check.md) |
| `openclaw security audit` | 安全基线审计（谁能对话、在哪执行、能触及什么） | [8.5](../08_automation_ops/8.5_security_baseline.md) |
| `openclaw security audit --deep` | 深度安全审计，增加对运行中 Gateway 的实时探测和插件提供的检查项 | [8.5](../08_automation_ops/8.5_security_baseline.md) |
| `openclaw security audit --fix` | 审计并收紧部分设置：群聊策略 `open` 改为允许名单、修正文件权限；不轮换令牌，也不改动绑定与认证 | [8.5](../08_automation_ops/8.5_security_baseline.md) |

> 初查顺序：`status` → `gateway status` → `logs --follow` → `doctor` → `channels status --probe`，见 [15.1](../15_troubleshooting_trees/15.1_diagnostic_decision_trees.md)；按故障类型排查见[附录 C](troubleshooting_checklist.md)。

### E.4 模型管理

| 命令 | 说明 | 关联章节 |
|---|---|---|
| `openclaw models list` | 列出可用模型；加 `--all` 显示完整的已发布目录 | [4.2](../04_config_models/4.2_provider_access.md) |
| `openclaw models set <供应商/模型名>` | 切换默认模型 | [4.3](../04_config_models/4.3_model_selection.md) |
| `openclaw models status` | 检查模型配置与认证状态 | [4.2](../04_config_models/4.2_provider_access.md) |
| `openclaw models status --probe` | 实时探测供应商认证；会发出真实请求并可能消耗 Token | [4.2](../04_config_models/4.2_provider_access.md) |
| `openclaw models auth add` | 交互式添加供应商认证档案 | [4.2](../04_config_models/4.2_provider_access.md) |
| `openclaw models auth setup-token --provider <供应商>` | 运行供应商的 setup-token 流程并保存令牌（需要交互终端） | [4.2](../04_config_models/4.2_provider_access.md) |
| `openclaw models auth paste-token --provider <供应商>` | 粘贴供应商令牌；API Key 改用 `models auth paste-api-key --provider <供应商>` | [4.2](../04_config_models/4.2_provider_access.md) |

> `models status --probe` 与 `models auth add`、`setup-token`、`paste-token` 需要独占状态目录，应先停止 Gateway。Gateway 运行期间改用 `gateway call models.probe` 实测凭据，见 [15.2](../15_troubleshooting_trees/15.2_high_concurrency_diagnosis.md) 的路径 2。

### E.5 渠道管理

| 命令 | 说明 | 关联章节 |
|---|---|---|
| `openclaw channels list` | 列出已配置的渠道账户；`--all` 同时列出其余可用渠道 | [7.1](../07_multi_agent/7.1_telegram_whatsapp.md) |
| `openclaw channels status --probe` | 主动探测渠道链路状态 | [3.2](../03_minimal_loop/3.2_diagnostics.md) |
| `openclaw channels capabilities` | 查看渠道的能力提示与静态功能支持；连通性以 `status --probe` 为准 | [3.2](../03_minimal_loop/3.2_diagnostics.md) |
| `openclaw channels add` | 添加新渠道（交互式向导） | [7.1](../07_multi_agent/7.1_telegram_whatsapp.md) |
| `openclaw channels add --channel telegram --use-env` | 从 `TELEGRAM_BOT_TOKEN` 读取令牌，非交互式添加 Telegram 渠道；Gateway 服务也须能读到该变量 | [7.1](../07_multi_agent/7.1_telegram_whatsapp.md) |
| `openclaw channels login --channel feishu` | 运行飞书渠道向导，缺少官方插件时自动安装 | [7.2](../07_multi_agent/7.2_lark_integration.md) |
| `openclaw channels remove --channel <名称>` | 停用渠道账户并保留配置；加 `--delete` 则直接删除配置，不再确认 | [7.1](../07_multi_agent/7.1_telegram_whatsapp.md) |
| `openclaw channels logs` | 查看渠道日志 | [3.2](../03_minimal_loop/3.2_diagnostics.md) |
| `openclaw channels login` | 登录渠道（如 WhatsApp Web） | [7.1](../07_multi_agent/7.1_telegram_whatsapp.md) |
| `openclaw channels logout` | 登出渠道 | [7.1](../07_multi_agent/7.1_telegram_whatsapp.md) |

常见渠道 ID 有 `whatsapp`、`telegram`、`discord`、`slack`、`signal`、`imessage`、`feishu`、`openclaw-weixin`、`qqbot`、`msteams`、`googlechat` 与 `matrix`，完整列表见[官方渠道文档](https://docs.openclaw.ai/channels)。`webchat` 是内置的 UI 渠道，不是常规出站渠道；BlueBubbles 支持已移除，改用 `imessage`。

### E.6 插件与技能

**插件管理**

| 命令 | 说明 | 关联章节 |
|---|---|---|
| `openclaw plugins list` | 列出所有插件 | [12.1](../12_extension_engineering/12.1_plugin_architecture.md) |
| `openclaw plugins install <path-or-spec>` | 按 npm、ClawHub、git、本地路径或 marketplace spec 安装插件 | [12.1](../12_extension_engineering/12.1_plugin_architecture.md) |
| `openclaw plugins enable <插件名>` | 启用插件 | [12.1](../12_extension_engineering/12.1_plugin_architecture.md) |
| `openclaw plugins disable <插件名>` | 禁用插件 | [12.3](../12_extension_engineering/12.3_testing_debugging.md) |
| `openclaw plugins inspect <插件名>` | 查看单个插件详情与来源 | [12.1](../12_extension_engineering/12.1_plugin_architecture.md) |
| `openclaw plugins inspect <id> --runtime --json` | 在 CLI 进程中加载插件并列出其注册内容，不代表运行中的 Gateway 已加载 | [5.1](../05_tools_skills/5.1_tool_inventory.md) |
| `openclaw plugins update <id-or-npm-spec>` | 更新单个已追踪插件；须先停止 Gateway（`--dry-run` 除外） | [12.1](../12_extension_engineering/12.1_plugin_architecture.md) |
| `openclaw plugins update --all` | 更新全部已追踪插件；同样须先停止 Gateway | [12.1](../12_extension_engineering/12.1_plugin_architecture.md) |
| `openclaw plugins marketplace list <市场来源>` | 列出指定市场中的可用插件 | [12.1](../12_extension_engineering/12.1_plugin_architecture.md) |
| `openclaw plugins doctor` | 检查插件加载错误 | [12.1](../12_extension_engineering/12.1_plugin_architecture.md) |

**技能管理**

| 命令 | 说明 | 关联章节 |
|---|---|---|
| `openclaw skills search <关键词>` | 在技能仓库中搜索技能 | [5.3](../05_tools_skills/5.3_skills_plugins.md) |
| `openclaw skills list` | 列出已安装的技能 | [5.3](../05_tools_skills/5.3_skills_plugins.md) |
| `openclaw skills install @<所有者>/<技能名>` | 从 ClawHub 安装技能 | [5.3](../05_tools_skills/5.3_skills_plugins.md) |
| `openclaw skills update @<所有者>/<技能名>` / `openclaw skills update --all` | 更新单个技能或当前工作区内所有可追踪的 ClawHub 技能 | [5.3](../05_tools_skills/5.3_skills_plugins.md) |

### E.7 网关管理

| 命令 | 说明 | 关联章节 |
|---|---|---|
| `openclaw gateway start` | 启动网关 | [2.4](../02_setup/2.4_gateway_service.md) |
| `openclaw gateway run --port <端口>` | 指定端口前台启动 | [2.4](../02_setup/2.4_gateway_service.md) |
| `openclaw gateway run --verbose` | 前台启动并显示详细日志 | [2.4](../02_setup/2.4_gateway_service.md) |
| `openclaw gateway status` | 查看网关的当前状态 | [2.4](../02_setup/2.4_gateway_service.md) |
| `openclaw gateway status --deep --require-rpc` | 确认 Gateway RPC 可用；不能证明插件或渠道已就绪 | [5.1](../05_tools_skills/5.1_tool_inventory.md) |
| `openclaw gateway install` | 安装并启动托管 Gateway 服务 | [2.4](../02_setup/2.4_gateway_service.md) |
| `openclaw gateway uninstall` | 卸载托管 Gateway 服务 | [2.4](../02_setup/2.4_gateway_service.md) |
| `openclaw gateway restart` | 重启网关 | [2.4](../02_setup/2.4_gateway_service.md) |
| `openclaw gateway stop --disable` | macOS 上停止并持久禁用 LaunchAgent 自动启动 | [2.4](../02_setup/2.4_gateway_service.md) |
| `openclaw gateway run --token <token>` | 以指定令牌前台启动；令牌会进入进程列表与 shell 历史，长期运行改用 `OPENCLAW_GATEWAY_TOKEN` 或 `gateway.auth.token` | [9.3](../09_gateway_protocol/9.3_ws_handshake.md) |
| `openclaw daemon status` | 服务状态别名入口 | [2.4](../02_setup/2.4_gateway_service.md) |
| `openclaw daemon install/start/stop/restart/uninstall` | 服务生命周期别名入口 | [2.4](../02_setup/2.4_gateway_service.md) |

> 重启托管 Gateway 时使用 `openclaw gateway restart`，不要用 `gateway stop` 加 `gateway start` 代替。

### E.8 沙箱与浏览器

**沙箱管理**

| 命令 | 说明 | 关联章节 |
|---|---|---|
| `openclaw sandbox explain` | 查看当前沙箱配置状态 | [11.4](../11_reliability_security/11.4_guardrails.md) |
| `openclaw sandbox explain --json` | JSON 格式查看沙箱配置 | [11.4](../11_reliability_security/11.4_guardrails.md) |
| `openclaw sandbox list` | 列出所有沙箱容器 | [11.4](../11_reliability_security/11.4_guardrails.md) |
| `openclaw sandbox list --browser` | 只列出浏览器容器 | [11.4](../11_reliability_security/11.4_guardrails.md) |
| `openclaw sandbox recreate --all` | 删除全部沙箱运行时，下次使用时重建；须先停止 Gateway。SSH 与 OpenShell `remote` 后端的远程工作区会一并删除 | [11.4](../11_reliability_security/11.4_guardrails.md) |
| `openclaw sandbox recreate --all --force` | 同上，但跳过确认 | [11.4](../11_reliability_security/11.4_guardrails.md) |

**浏览器控制**

| 命令 | 说明 | 关联章节 |
|---|---|---|
| `openclaw browser status` | 查看浏览器的运行状态与当前 profile | [5.4](../05_tools_skills/5.4_browser_nodes.md) |
| `openclaw browser start` | 启动浏览器服务 | [5.4](../05_tools_skills/5.4_browser_nodes.md) |
| `openclaw browser doctor` | 浏览器链路健康检查 | [5.4](../05_tools_skills/5.4_browser_nodes.md) |
| `openclaw browser open <URL>` | 打开网页 | [5.4](../05_tools_skills/5.4_browser_nodes.md) |
| `openclaw browser snapshot` | 截取当前页面快照 | [5.4](../05_tools_skills/5.4_browser_nodes.md) |
| `openclaw browser screenshot` | 截图 | [5.4](../05_tools_skills/5.4_browser_nodes.md) |
| `openclaw browser click <ref>` | 点击快照中的页面元素 | [5.4](../05_tools_skills/5.4_browser_nodes.md) |
| `openclaw browser type <ref> "文字"` | 在快照引用对应的输入框中输入文字 | [5.4](../05_tools_skills/5.4_browser_nodes.md) |
| `openclaw browser stop` | 停止浏览器服务 | [5.4](../05_tools_skills/5.4_browser_nodes.md) |
| `openclaw browser close <tab>` | 关闭指定标签页 | [5.4](../05_tools_skills/5.4_browser_nodes.md) |
| `openclaw browser console` | 查看浏览器控制台日志 | [5.4](../05_tools_skills/5.4_browser_nodes.md) |
| `openclaw browser evaluate --fn "<函数>"` | 在页面中执行 JavaScript；**可执行任意 JS，存在提示词注入风险**，不需要时用 `browser.evaluateEnabled=false` 关闭 | [5.4](../05_tools_skills/5.4_browser_nodes.md) |

### E.9 消息与配对

| 命令 | 说明 | 关联章节 |
|---|---|---|
| `openclaw message send --channel <渠道> --target <目标> --message "内容"` | 向指定目标发送消息；目标格式因渠道而异，仅配置一个渠道时可省略 `--channel` | [7.1](../07_multi_agent/7.1_telegram_whatsapp.md) |
| `openclaw agent --agent <agentId> --message "任务内容"` | 直接给指定智能体发任务 | [7.3](../07_multi_agent/7.3_routing_basics.md) |
| `openclaw agent --agent <agentId> --message "任务" --thinking high` | 给指定智能体发任务（高思考深度） | [7.3](../07_multi_agent/7.3_routing_basics.md) |
| `openclaw agents list` | 列出所有智能体及其身份、默认标记、路由绑定数与供应商状态 | [7.4](../07_multi_agent/7.4_collaboration_patterns.md) |
| `openclaw agents list --bindings` | 列出智能体并附带路由绑定 | [7.4](../07_multi_agent/7.4_collaboration_patterns.md) |
| `openclaw agents bindings` | 查看所有智能体的路由绑定 | [7.3](../07_multi_agent/7.3_routing_basics.md) |
| `openclaw agents bindings --agent <agentId>` | 查看指定智能体的路由绑定详情 | [7.3](../07_multi_agent/7.3_routing_basics.md) |

**渠道私聊配对**（配对码走 `pairing`）

| 命令 | 说明 | 关联章节 |
|---|---|---|
| `openclaw pairing list <渠道>` | 列出该渠道的待批准配对请求 | [3.4](../03_minimal_loop/3.4_pairing_groups.md) |
| `openclaw pairing approve <渠道> <配对码>` | 批准私聊配对码 | [9.5](../09_gateway_protocol/9.5_pairing_trust.md) |
| `openclaw pairing approve <渠道> <配对码> --notify` | 批准并通知对方 | [7.1](../07_multi_agent/7.1_telegram_whatsapp.md) |

**Control UI、节点与设备配对**（走 `devices`，与上面的渠道配对是两条不同链路）

| 命令 | 说明 | 关联章节 |
|---|---|---|
| `openclaw devices list` | 查看设备与待批准请求；`requestId` 会随重试或重开页面变化，批准前应重新执行 | [3.1](../03_minimal_loop/3.1_control_ui_webchat.md) |
| `openclaw devices approve <requestId>` | 批准待配对设备 | [3.1](../03_minimal_loop/3.1_control_ui_webchat.md) |
| `openclaw devices remove <deviceId>` | 移除已配对设备 | [3.4](../03_minimal_loop/3.4_pairing_groups.md) |
| `openclaw devices revoke --device <deviceId> --role <role>` | 回收设备的指定角色权限 | [3.4](../03_minimal_loop/3.4_pairing_groups.md) |

### E.10 自动化与运维

**定时任务（Cron）**

命令注册为 `openclaw cron`，`openclaw automations` 是别名（官方文档按后者编排），下表每条命令两种拼法等价。作业创建需要先区分 payload 类型：主会话任务用 `--system-event`（通常配合 `--session main`），隔离任务用 `--message`（通常配合 `--session isolated`）。不带时区的 `--at` 按 UTC 解释，要按本地墙上时间应显式传 `--tz <IANA 时区>`。

| 命令 | 说明 | 关联章节 |
|---|---|---|
| `openclaw cron add --name <名称> --cron "<表达式>" --session main --system-event "<内容>"` | 创建主会话定时作业，到期时在主会话中处理系统事件 | [8.2](../08_automation_ops/8.2_cron_jobs.md) |
| `openclaw cron add --name <名称> --at "<时间>" --session isolated --message "<内容>" --announce` | 创建一次性隔离作业并主动投递结果 | [8.2](../08_automation_ops/8.2_cron_jobs.md) |
| `openclaw cron list` | 查看已启用作业及下次触发时间；`--all` 包含已停用作业 | [8.2](../08_automation_ops/8.2_cron_jobs.md) |
| `openclaw cron status` | 查看 cron 调度器健康度 | [8.2](../08_automation_ops/8.2_cron_jobs.md) |
| `openclaw cron show <jobId>` | 查看单个作业详情 | [8.2](../08_automation_ops/8.2_cron_jobs.md) |
| `openclaw cron run <jobId>` | 默认强制排队执行并立即返回；加 `--due` 才保持“到期才执行” | [8.2](../08_automation_ops/8.2_cron_jobs.md) |
| `openclaw cron enable <jobId>` / `openclaw cron disable <jobId>` | 启用 / 禁用指定作业 | [8.2](../08_automation_ops/8.2_cron_jobs.md) |
| `openclaw cron edit <jobId> --no-deliver` | 改写作业投递行为（隔离作业默认 `announce` 回退投递） | [8.2](../08_automation_ops/8.2_cron_jobs.md) |
| `openclaw cron runs <jobId>` | 查看执行历史；`cron run` 返回只代表已入队，是否真的运行要用它对账 | [8.2](../08_automation_ops/8.2_cron_jobs.md) |
| `openclaw cron remove <jobId>` | 移除指定作业（别名 `rm`、`delete`） | [8.2](../08_automation_ops/8.2_cron_jobs.md) |

**周期巡检与系统事件**

| 命令 | 说明 | 关联章节 |
|---|---|---|
| `openclaw doctor --fix` | 把旧的 Heartbeat 配置与 `HEARTBEAT.md` 迁移为普通巡检作业 | [8.3](../08_automation_ops/8.3_heartbeat.md) |
| `openclaw automations add --name <名称> --every 30m --message "<内容>"` | 创建周期巡检作业；无事时由提示词约定回复 `NO_REPLY` | [8.3](../08_automation_ops/8.3_heartbeat.md) |
| `openclaw automations scratch <jobId> --set "<内容>"` | 设置作业的私有上下文（scratch），会替换原内容；长期要求应写进 `--message` | [8.3](../08_automation_ops/8.3_heartbeat.md) |
| `openclaw system event --text "<内容>" --mode now` | 注入系统事件并要求立即处理 | [8.3](../08_automation_ops/8.3_heartbeat.md) |
| `openclaw system event --text "<内容>" --mode next-heartbeat` | 兼容用法：挂到该会话中符合条件的已调度作业上，找不到时报告问题 | [8.3](../08_automation_ops/8.3_heartbeat.md) |

**Hook 管理**

| 命令 | 说明 | 关联章节 |
|---|---|---|
| `openclaw hooks list` | 列出可发现的 Hook 及启用状态 | [8.1](../08_automation_ops/8.1_hooks.md) |
| `openclaw hooks info <hook>` | 查看单个 Hook 的详情与来源 | [8.1](../08_automation_ops/8.1_hooks.md) |
| `openclaw hooks check` | 汇总 Hook 的就绪情况与未就绪原因；不测试加载，存在未就绪项时仍以 0 退出 | [8.1](../08_automation_ops/8.1_hooks.md) |
| `openclaw hooks enable <hook>` / `openclaw hooks disable <hook>` | 启用 / 禁用指定 Hook | [8.1](../08_automation_ops/8.1_hooks.md) |

**凭据管线（Secrets）**

| 命令 | 说明 | 关联章节 |
|---|---|---|
| `openclaw secrets audit` | 扫描明文凭据、未解析引用、优先级漂移与遗留残留 | [8.5](../08_automation_ops/8.5_security_baseline.md) |
| `openclaw secrets audit --check` | 同上，有发现即以非零码退出，适合迁移前检查与 CI | [附录 F](version_mapping.md) |
| `openclaw secrets configure --plan-out <plan.json>` | 交互式规划 secrets provider 与 `SecretRef`，并保存变更计划 | [附录 F](version_mapping.md) |
| `openclaw secrets apply --from <plan.json> --dry-run` | 预演凭据变更计划 | [附录 F](version_mapping.md) |
| `openclaw secrets apply --from <plan.json>` | 应用凭据变更计划；不生成配置备份 | [附录 F](version_mapping.md) |
| `openclaw secrets reload` | 重新加载凭据，不重启 Gateway | [8.5](../08_automation_ops/8.5_security_baseline.md) |

**会话维护与成本**

| 命令 | 说明 | 关联章节 |
|---|---|---|
| `openclaw sessions cleanup --dry-run` | 预览会话维护结果，不写入 | [14.3](../14_performance_cost/14.3_usage_budget.md) |
| `openclaw sessions cleanup --enforce` | 按 `session.maintenance.pruneAfter` / `maxEntries` 执行维护，`mode` 为 `warn` 时也生效；符合条件的持久会话就地归档 | [14.3](../14_performance_cost/14.3_usage_budget.md) |
| `openclaw gateway usage-cost` | 按会话记录统计的成本摘要 | [14.1](../14_performance_cost/14.1_token_context_cost.md) |

### E.11 聊天斜杠命令

以下命令在 OpenClaw 的聊天窗口中使用（Control UI chat、飞书、Telegram 等通用）。

**会话管理**

| 命令 | 说明 | 关联章节 |
|---|---|---|
| `/new` | 开始新的对话。渠道会话就地重置，此前内容留在 transcript 中；Control UI 通常另建会话 | [6.1](../06_context_memory/6.1_sessions.md) |
| `/new [模型\|default\|首条消息]` | 同时指定模型或首条消息；参数优先按模型解析，`default` 恢复默认模型 | [6.1](../06_context_memory/6.1_sessions.md) |
| `/reset [soft]` | 就地重置当前会话；`soft` 保留 transcript 并重新执行启动流程。磁盘上的记忆文件不受影响 | [6.1](../06_context_memory/6.1_sessions.md) |
| `/compact` | 压缩当前上下文（保留要点，减少 Token） | [6.4](../06_context_memory/6.4_compaction_pruning.md) |
| `/btw <问题>` | 针对当前上下文的旁路提问，不影响后续会话上下文 | — |
| `/status` | 查看当前会话状态（Token 用量、模型等） | [6.1](../06_context_memory/6.1_sessions.md) |
| `/help` 或 `/commands` | 查看所有可用斜杠命令 | — |

**模型切换**

| 命令 | 说明 | 关联章节 |
|---|---|---|
| `/model` | 查看当前使用的模型 | [4.3](../04_config_models/4.3_model_selection.md) |
| `/model <模型名>` | 切换当前会话的模型；`-a` / `-g` 同时更新智能体或全局默认值，须有所有者或管理员权限 | [4.3](../04_config_models/4.3_model_selection.md) |

**上下文与导出**

| 命令 | 说明 | 关联章节 |
|---|---|---|
| `/context [list\|detail\|map\|json]` | 查看当前会话的上下文组成 | [6.2](../06_context_memory/6.2_context_building.md) |
| `/export-session [path]` | 导出当前会话的 HTML 记录（仅所有者） | [6.1](../06_context_memory/6.1_sessions.md) |

**工具与执行控制**

| 命令 | 说明 | 关联章节 |
|---|---|---|
| `/approve <id> <decision>` | 处理待确认的审批请求 | [5.2](../05_tools_skills/5.2_tool_policy.md) |
| `/allowlist` | 查看或增删渠道允许名单；增删须启用 `commands.config` | [5.2](../05_tools_skills/5.2_tool_policy.md) |
| `/tools` / `/tools verbose` | 查看当前 session 实际可达的工具（运行时证据，优先于配置推断） | [5.1](../05_tools_skills/5.1_tool_inventory.md) |
| `/queue collect [debounce:<时长>] [cap:<条数>] [drop:<策略>]` | 按会话临时调整消息合并队列行为 | [7.4](../07_multi_agent/7.4_collaboration_patterns.md) |
| `/queue reset` | 恢复队列的默认行为 | [7.4](../07_multi_agent/7.4_collaboration_patterns.md) |
| `/trace on` | 在当前会话显示插件自身的 trace / debug 行；可能暴露内部信息，群聊中应保持关闭 | [14.2](../14_performance_cost/14.2_latency_throughput.md) |
| `/diagnostics [补充说明]` | 所有者专用；经逐次执行审批后导出诊断包。使用 Codex harness 的会话还会向 OpenAI 上传反馈 | [附录 C](troubleshooting_checklist.md) |
| `/usage [off\|tokens\|full\|reset]` | 控制每条回复是否附带用量摘要 | [14.3](../14_performance_cost/14.3_usage_budget.md) |
| `/usage cost` | 按 OpenClaw 会话记录汇总的本地成本摘要 | [14.3](../14_performance_cost/14.3_usage_budget.md) |

**技能与插件**

| 命令 | 说明 | 关联章节 |
|---|---|---|
| `/skill <名称> [输入]` | 按名称运行指定技能 | [5.3](../05_tools_skills/5.3_skills_plugins.md) |
| `/plugins install\|enable\|disable` | 安装或启停插件（别名 `/plugin`）；须启用 `commands.plugins`，写操作仅限所有者 | [12.1](../12_extension_engineering/12.1_plugin_architecture.md) |

### E.12 关键文件路径速查

下表使用默认工作区路径 `~/.openclaw/workspace/`。如果配置了 `OPENCLAW_PROFILE` 或自定义 `agents.defaults.workspace` / `agents.entries.*.workspace`，请替换为实际的工作区路径。

| 路径 | 说明 | 关联章节 |
|---|---|---|
| `~/.openclaw/openclaw.json` | 主配置文件 | [4.1](../04_config_models/4.1_config_system.md) |
| `~/.openclaw/workspace/` | 默认工作区（含引导文件） | [2.3.3](../02_setup/2.3_onboarding.md) |
| `~/.openclaw/workspace/AGENTS.md` | 智能体的操作说明，每次会话开始时加载；`## Tools` 小节记录本地工具约定 | [2.3.3](../02_setup/2.3_onboarding.md) |
| `~/.openclaw/workspace/SOUL.md` | 智能体人格定义 | [3.3.2](../03_minimal_loop/3.3_agent_persona.md) |
| `~/.openclaw/workspace/USER.md` | 用户偏好与画像 | [2.3.3](../02_setup/2.3_onboarding.md) |
| `~/.openclaw/workspace/IDENTITY.md` | 智能体元数据（名称、形象） | [2.3.3](../02_setup/2.3_onboarding.md) |
| `~/.openclaw/workspace/BOOT.md` | 非默认创建；仅在文件存在且启用 bundled `boot-md` hook 时执行 | [2.3.3](../02_setup/2.3_onboarding.md) |
| `~/.openclaw/workspace/BOOTSTRAP.md` | 首次运行的引导文件，完成后删除 | [2.3.3](../02_setup/2.3_onboarding.md) |
| `~/.openclaw/workspace/MEMORY.md` | 可选的长期记忆文件 | [6.3](../06_context_memory/6.3_memory_mechanism.md) |
| `~/.openclaw/workspace/memory/` | 记忆或 hook 写入目录，不等于每轮自动加载 | [6.3](../06_context_memory/6.3_memory_mechanism.md) |
| `<workspace>/skills/` | 当前工作区技能目录；`openclaw skills install` 默认写到这里 | [5.3](../05_tools_skills/5.3_skills_plugins.md) |
| `<workspace>/.agents/skills/` | 工作区私有 Agent skills 目录 | [5.3](../05_tools_skills/5.3_skills_plugins.md) |
| `~/.openclaw/skills/` | 托管的共享技能目录（`openclaw skills install --global` 的安装位置） | [5.3](../05_tools_skills/5.3_skills_plugins.md) |
| `~/.agents/skills/` | 用户级共享 Agent skills 目录 | [5.3](../05_tools_skills/5.3_skills_plugins.md) |
| `~/.openclaw/agents/` | 智能体数据目录 | — |
| `~/.openclaw/state/openclaw.sqlite` | 共享状态库（共享认证档案、定时任务、执行审批等；旧版 `cron/jobs.json` 已退役） | [8.2](../08_automation_ops/8.2_cron_jobs.md) |
| `~/.openclaw/agents/<ID>/agent/openclaw-agent.sqlite` | 会话记录与认证存储（`sessions/` 目录只存归档 transcript） | [6.1](../06_context_memory/6.1_sessions.md) |

> Windows 用户注意：`~` 等于 `%USERPROFILE%`，即 `C:\Users\<你的用户名>`。
