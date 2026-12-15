## Appendix E: Command Quick Reference

This appendix lists OpenClaw terminal CLI commands and chat slash commands for everyday use. Command arguments may change across versions. Check the output of `openclaw <command> --help` for the syntax your version supports.

> This reference covers the CLI commands used throughout the book. It deliberately excludes two categories. The first consists of commands explicitly marked as **unstable** in the text, such as `openclaw invoke` (see [12.3](../12_extension_engineering/12.3_testing_debugging.md)). The second includes commands such as `/subagents` and `/codex` that the book mentions only in specific contexts. Check the official documentation and local `--help` output for their subcommand syntax. Also note that `/chat`, `/sessions`, `/automations`, `/settings/agents/<id>`, and similar paths in [3.1](../03_minimal_loop/3.1_control_ui_webchat.md) are Control UI **page routes**, not chat slash commands.

### E.1 Basic Operations and Service Management

| Command | Description | Related Section |
|---|---|---|
| `openclaw --version` | Show the current version number | [2.1](../02_setup/2.1_requirements.md) |
| `openclaw --help` | Show all available commands and their usage | — |
| `openclaw tui` | Open the interactive terminal chat interface | [2.3](../02_setup/2.3_onboarding.md) |
| `openclaw dashboard` | Open the web dashboard | [3.1](../03_minimal_loop/3.1_control_ui_webchat.md) |
| `openclaw gateway restart` | Restart the Gateway service, typically after a configuration change | [4.1](../04_config_models/4.1_config_system.md) |
| `openclaw gateway stop` | Stop the Gateway service. Do not use this as the first step of a restart | — |
| `openclaw update` | Update to the latest version | [2.2](../02_setup/2.2_installation.md) |
| `openclaw update status` | Show the current installation and update status | [2.2](../02_setup/2.2_installation.md) |
| `openclaw update --dry-run` | Preview the update without installing it | [2.2](../02_setup/2.2_installation.md) |
| `openclaw update --channel stable` | Switch to the stable channel and update | [2.2](../02_setup/2.2_installation.md) |
| `openclaw update --channel beta` | Switch to the beta channel and update | [2.2](../02_setup/2.2_installation.md) |
| `openclaw update --channel dev` | Switch to the development channel and update | [2.2](../02_setup/2.2_installation.md) |

### E.2 Installation, Initialization, and Configuration

| Command | Description | Related Section |
|---|---|---|
| `openclaw setup` | Start onboarding on a new system or open an interactive OpenClaw chat on a configured system | [2.3](../02_setup/2.3_onboarding.md) |
| `openclaw setup --baseline` | Create only the configuration file, workspace, and session directory without launching the wizard | [2.3](../02_setup/2.3_onboarding.md) |
| `openclaw onboard` | Start the interactive configuration wizard | [2.3](../02_setup/2.3_onboarding.md) |
| `openclaw setup --wizard` | Launch the interactive wizard through `setup` | [2.3](../02_setup/2.3_onboarding.md) |
| `openclaw onboard --install-daemon` | Run the configuration wizard and install OpenClaw as a background system service | [2.3](../02_setup/2.3_onboarding.md) |
| `openclaw configure` | Reopen the configuration wizard to change settings at any time | [2.3](../02_setup/2.3_onboarding.md) |
| `openclaw config file` | Show the path to the current configuration file | [4.1](../04_config_models/4.1_config_system.md) |
| `openclaw config get <path>` | Read the current value of a setting | [4.1](../04_config_models/4.1_config_system.md) |
| `openclaw config set <path> <value>` | Update a setting noninteractively | [4.1](../04_config_models/4.1_config_system.md) |
| `openclaw config unset <path>` | Remove a setting, typically when migrating legacy fields | [4.1](../04_config_models/4.1_config_system.md) |
| `openclaw config validate` | Validate the configuration file’s structure and fields | [4.1](../04_config_models/4.1_config_system.md) |
| `openclaw config schema` | Show the configuration schema supported by the current version | [4.1](../04_config_models/4.1_config_system.md) |

### E.3 Diagnostics and Troubleshooting

| Command | Description | Related Section |
|---|---|---|
| `openclaw doctor` | Run a comprehensive health check covering configuration, ports, and dependencies | [3.2](../03_minimal_loop/3.2_diagnostics.md) |
| `openclaw doctor --repair` | Run a health check and apply recommended fixes (`--fix` is an alias) | [3.2](../03_minimal_loop/3.2_diagnostics.md) |
| `openclaw health --json` | Run a health probe suitable for automation | [3.2](../03_minimal_loop/3.2_diagnostics.md) |
| `openclaw status` | Show runtime status, including Gateway availability and ports | [3.2](../03_minimal_loop/3.2_diagnostics.md) |
| `openclaw status --deep` | Show detailed status and run live channel probes | [3.2](../03_minimal_loop/3.2_diagnostics.md) |
| `openclaw status --usage` | Show a snapshot of provider quotas and usage windows. This does not report cost trends | [14.3](../14_performance_cost/14.3_usage_budget.md) |
| `openclaw status --all` | Show a summary of all status categories at once | [15.1](../15_troubleshooting_trees/15.1_diagnostic_decision_trees.md) |
| `openclaw logs` | Show recent logs | [3.2](../03_minimal_loop/3.2_diagnostics.md) |
| `openclaw logs --follow --json` | Stream structured logs in real time | [3.2](../03_minimal_loop/3.2_diagnostics.md) |
| `openclaw logs --limit <N> --json` | Capture a log snapshot for diagnosis. Prefer this to `--follow` when working through the troubleshooting checklist | [Appendix C](troubleshooting_checklist.md) |
| `openclaw gateway probe` | Actively test Gateway reachability | [15.1](../15_troubleshooting_trees/15.1_diagnostic_decision_trees.md) |
| `openclaw gateway stability --json` | Show a snapshot of Gateway stability, including crashes, restarts, and resource saturation | [15.2](../15_troubleshooting_trees/15.2_high_concurrency_diagnosis.md) |
| `openclaw gateway stability --bundle latest --export` | Export the bundle for the most recent stability incident | [15.2](../15_troubleshooting_trees/15.2_high_concurrency_diagnosis.md) |
| `openclaw gateway diagnostics export --json` | Export a diagnostic bundle with controlled contents for filing an issue. The chat equivalent is `/diagnostics` | [Appendix C](troubleshooting_checklist.md) |
| `openclaw proxy validate` | Validate the managed proxy’s runtime path (`proxy.enabled` / `proxy.proxyUrl` / `OPENCLAW_PROXY_URL`) | [Appendix H](env_check.md) |
| `openclaw security audit` | Audit the security baseline: who can chat, where execution occurs, and what resources are accessible | [8.5](../08_automation_ops/8.5_security_baseline.md) |
| `openclaw security audit --deep` | Run an in-depth security audit with live Gateway probes and plugin security collectors | [8.5](../08_automation_ops/8.5_security_baseline.md) |
| `openclaw security audit --fix` | Run a security audit and apply automatic fixes | [8.5](../08_automation_ops/8.5_security_baseline.md) |

> The recommended troubleshooting sequence is `doctor` → `logs` → `status` → `gateway restart` → `doctor --repair`. The `doctor --fix` syntax common in older materials still appears in some migration and compatibility documentation. Check your local `openclaw doctor --help` output for the supported syntax. See [Appendix C](troubleshooting_checklist.md) for details.

### E.4 Model Management

| Command | Description | Related Section |
|---|---|---|
| `openclaw models list` | List all configured models | [4.3](../04_config_models/4.3_model_selection.md) |
| `openclaw models set <provider/model-name>` | Change the default model | [4.3](../04_config_models/4.3_model_selection.md) |
| `openclaw models status` | Check model configuration and authentication status | [4.2](../04_config_models/4.2_provider_access.md) |
| `openclaw models status --probe` | Run a live authentication probe against the provider | [4.2](../04_config_models/4.2_provider_access.md) |
| `openclaw models auth add` | Add a provider authentication profile interactively | [4.2](../04_config_models/4.2_provider_access.md) |
| `openclaw models auth setup-token --provider <provider>` | Start the token setup process for the specified provider | [4.2](../04_config_models/4.2_provider_access.md) |
| `openclaw models auth paste-token --provider <provider>` | Paste an API token to authenticate | [4.2](../04_config_models/4.2_provider_access.md) |

### E.5 Channel Management

| Command | Description | Related Section |
|---|---|---|
| `openclaw channels list` | List configured channels | [7.1](../07_multi_agent/7.1_telegram_whatsapp.md) |
| `openclaw channels status --probe` | Actively probe channel connectivity | [3.2](../03_minimal_loop/3.2_diagnostics.md) |
| `openclaw channels capabilities` | Check channel capabilities and configuration and access integration testing options | [3.2](../03_minimal_loop/3.2_diagnostics.md) |
| `openclaw channels add` | Add a channel using the interactive wizard | [7.1](../07_multi_agent/7.1_telegram_whatsapp.md) |
| `openclaw channels add --channel telegram --token <TOKEN>` | Add a Telegram channel noninteractively | [7.1](../07_multi_agent/7.1_telegram_whatsapp.md) |
| `openclaw channels add` | Add or link a Feishu channel by selecting Feishu in the wizard | [7.2](../07_multi_agent/7.2_lark_integration.md) |
| `openclaw channels remove --channel <name>` | Remove a channel | [7.1](../07_multi_agent/7.1_telegram_whatsapp.md) |
| `openclaw channels logs` | Show channel logs | [3.2](../03_minimal_loop/3.2_diagnostics.md) |
| `openclaw channels login` | Sign in to a channel such as WhatsApp Web | [7.1](../07_multi_agent/7.1_telegram_whatsapp.md) |
| `openclaw channels logout` | Sign out of a channel | [7.1](../07_multi_agent/7.1_telegram_whatsapp.md) |

Common channel types include `whatsapp`, `telegram`, `discord`, `slack`, `googlechat`, `signal`, `imessage`, `irc`, `matrix`, `nextcloud-talk`, `nostr`, `qqbot`, `synology-chat`, `twitch`, `openclaw-weixin`, `zalo`, `zalouser`, `feishu`, `mattermost`, and `msteams`. Treat `webchat` as an internal UI channel rather than a standard outbound channel type. BlueBubbles has moved to the iMessage integration path. For the complete list, see the CLI for your current version and the official channel documentation.

### E.6 Plugins and Skills

**Plugin Management**

| Command | Description | Related Section |
|---|---|---|
| `openclaw plugins list` | List all plugins | [12.1](../12_extension_engineering/12.1_plugin_architecture.md) |
| `openclaw plugins install <path-or-spec>` | Install a plugin from npm, ClawHub, Git, a local path, or a marketplace specification | [12.1](../12_extension_engineering/12.1_plugin_architecture.md) |
| `openclaw plugins enable <plugin-name>` | Enable a plugin | [12.1](../12_extension_engineering/12.1_plugin_architecture.md) |
| `openclaw plugins disable <plugin-name>` | Disable a plugin | [12.1](../12_extension_engineering/12.1_plugin_architecture.md) |
| `openclaw plugins inspect <plugin-name>` | Show a plugin’s details and source | [12.1](../12_extension_engineering/12.1_plugin_architecture.md) |
| `openclaw plugins inspect <id> --runtime --json` | Check whether a plugin is loaded, enabled, and healthy at runtime | [5.1](../05_tools_skills/5.1_tool_inventory.md) |
| `openclaw plugins update <id-or-npm-spec>` | Update one tracked plugin | [12.1](../12_extension_engineering/12.1_plugin_architecture.md) |
| `openclaw plugins update --all` | Update all tracked plugins | [12.1](../12_extension_engineering/12.1_plugin_architecture.md) |
| `openclaw plugins marketplace list <marketplace-name>` | List available plugins in the specified marketplace | [12.1](../12_extension_engineering/12.1_plugin_architecture.md) |
| `openclaw plugins doctor` | Check for plugin loading errors | [12.1](../12_extension_engineering/12.1_plugin_architecture.md) |

**Skill Management**

| Command | Description | Related Section |
|---|---|---|
| `openclaw skills search <keyword>` | Search the skill repository | [5.3](../05_tools_skills/5.3_skills_plugins.md) |
| `openclaw skills list` | List installed skills | [5.3](../05_tools_skills/5.3_skills_plugins.md) |
| `openclaw skills install <skill-name>` | Install a skill | [5.3](../05_tools_skills/5.3_skills_plugins.md) |
| `openclaw skills update <skill-name>` / `openclaw skills update --all` | Update one skill or all trackable ClawHub skills in the current workspace | [5.3](../05_tools_skills/5.3_skills_plugins.md) |

### E.7 Gateway Management

| Command | Description | Related Section |
|---|---|---|
| `openclaw gateway start` | Start the Gateway | [2.4](../02_setup/2.4_gateway_service.md) |
| `openclaw gateway run --port <port>` | Run the Gateway in the foreground on the specified port | [2.4](../02_setup/2.4_gateway_service.md) |
| `openclaw gateway run --verbose` | Run the Gateway in the foreground with verbose logging | [2.4](../02_setup/2.4_gateway_service.md) |
| `openclaw gateway status` | Show the current Gateway status | [2.4](../02_setup/2.4_gateway_service.md) |
| `openclaw gateway status --deep --require-rpc` | Verify that the Gateway runtime is available and capture runtime evidence for the tool inventory | [5.1](../05_tools_skills/5.1_tool_inventory.md) |
| `openclaw gateway install` | Install the managed Gateway service | [2.4](../02_setup/2.4_gateway_service.md) |
| `openclaw gateway uninstall` | Uninstall the managed Gateway service | [2.4](../02_setup/2.4_gateway_service.md) |
| `openclaw gateway restart` | Restart the Gateway | [2.4](../02_setup/2.4_gateway_service.md) |
| `openclaw gateway stop --disable` | On macOS, stop the Gateway and persistently disable LaunchAgent autostart | [2.4](../02_setup/2.4_gateway_service.md) |
| `openclaw gateway run --token <token>` | Run the Gateway in the foreground with a token | [9.3](../09_gateway_protocol/9.3_ws_handshake.md) |
| `openclaw daemon status` | Alias for the service status command | [2.4](../02_setup/2.4_gateway_service.md) |
| `openclaw daemon install/start/stop/restart/uninstall` | Aliases for service lifecycle commands | [2.4](../02_setup/2.4_gateway_service.md) |

> On macOS, use `openclaw gateway restart` to restart the managed Gateway whenever possible. Running `gateway stop` followed by `gateway start` is not equivalent to a restart.

### E.8 Sandboxes and Browsers

**Sandbox Management**

| Command | Description | Related Section |
|---|---|---|
| `openclaw sandbox explain` | Show the current sandbox configuration status | [11.4](../11_reliability_security/11.4_guardrails.md) |
| `openclaw sandbox explain --json` | Show the sandbox configuration in JSON format | [11.4](../11_reliability_security/11.4_guardrails.md) |
| `openclaw sandbox list` | List all sandbox containers | [11.4](../11_reliability_security/11.4_guardrails.md) |
| `openclaw sandbox list --browser` | List only browser containers | [11.4](../11_reliability_security/11.4_guardrails.md) |
| `openclaw sandbox recreate --all` | Recreate all containers | [11.4](../11_reliability_security/11.4_guardrails.md) |
| `openclaw sandbox recreate --all --force` | Force recreation without confirmation. This deletes sandbox runtimes, and remote backends may delete the remote workspace for that scope | [11.4](../11_reliability_security/11.4_guardrails.md) |

**Browser Control**

| Command | Description | Related Section |
|---|---|---|
| `openclaw browser status` | Show browser service and node status | [5.4](../05_tools_skills/5.4_browser_nodes.md) |
| `openclaw browser start` | Start the browser service | [5.4](../05_tools_skills/5.4_browser_nodes.md) |
| `openclaw browser doctor` | Check the health of the browser connection | [5.4](../05_tools_skills/5.4_browser_nodes.md) |
| `openclaw browser open <URL>` | Open a web page | [5.4](../05_tools_skills/5.4_browser_nodes.md) |
| `openclaw browser snapshot` | Capture a snapshot of the current page | [5.4](../05_tools_skills/5.4_browser_nodes.md) |
| `openclaw browser screenshot` | Take a screenshot | [5.4](../05_tools_skills/5.4_browser_nodes.md) |
| `openclaw browser click <ref>` | Click a page element identified in the snapshot | [5.4](../05_tools_skills/5.4_browser_nodes.md) |
| `openclaw browser type <ref> "text"` | Type text into the input field identified by the snapshot reference | [5.4](../05_tools_skills/5.4_browser_nodes.md) |
| `openclaw browser stop` | Stop the browser service | [5.4](../05_tools_skills/5.4_browser_nodes.md) |
| `openclaw browser close <tab>` | Close the specified tab | [5.4](../05_tools_skills/5.4_browser_nodes.md) |
| `openclaw browser console` | Show browser console logs | [5.4](../05_tools_skills/5.4_browser_nodes.md) |
| `openclaw browser evaluate` | Run JavaScript on the page. **This command can execute arbitrary JavaScript and poses a prompt injection risk.** Disable it with `browser.evaluateEnabled=false` unless needed | [5.4](../05_tools_skills/5.4_browser_nodes.md) |

### E.9 Messaging and Pairing

| Command | Description | Related Section |
|---|---|---|
| `openclaw message send --target <number> --message "message"` | Send a message to the specified recipient | [7.1](../07_multi_agent/7.1_telegram_whatsapp.md) |
| `openclaw agent --agent <agentId> --message "task description"` | Send a task directly to the specified agent | [7.3](../07_multi_agent/7.3_routing_basics.md) |
| `openclaw agent --agent <agentId> --message "task" --thinking high` | Send a task to the specified agent with the thinking level set to high | [7.3](../07_multi_agent/7.3_routing_basics.md) |
| `openclaw agents list` | List all agents and show whether each is enabled | [15.1](../15_troubleshooting_trees/15.1_diagnostic_decision_trees.md) |
| `openclaw agents list --bindings` | List agents and their routing bindings | [7.4](../07_multi_agent/7.4_collaboration_patterns.md) |
| `openclaw agents bindings` | Show routing bindings for all agents | [7.3](../07_multi_agent/7.3_routing_basics.md) |
| `openclaw agents bindings --agent <agentId>` | Show routing binding details for the specified agent | [7.3](../07_multi_agent/7.3_routing_basics.md) |

**Channel Pairing for Direct Messages** (use `pairing` for pairing codes)

| Command | Description | Related Section |
|---|---|---|
| `openclaw pairing list <channel>` | List pending pairing requests for the channel | [3.4](../03_minimal_loop/3.4_pairing_groups.md) |
| `openclaw pairing approve <channel> <pairing-code>` | Approve a direct message pairing code | [9.5](../09_gateway_protocol/9.5_pairing_trust.md) |
| `openclaw pairing approve <channel> <pairing-code> --notify` | Approve the request and notify the requester | [7.1](../07_multi_agent/7.1_telegram_whatsapp.md) |

**Control UI, Node, and Device Pairing** (use `devices`, a separate process from channel pairing above)

| Command | Description | Related Section |
|---|---|---|
| `openclaw devices list` | Show devices and pending requests. Run this command again before approval because `requestId` changes when you retry or reopen the page | [3.1](../03_minimal_loop/3.1_control_ui_webchat.md) |
| `openclaw devices approve <requestId>` | Approve a pending device pairing request | [3.1](../03_minimal_loop/3.1_control_ui_webchat.md) |
| `openclaw devices remove <deviceId>` | Remove a paired device | [3.4](../03_minimal_loop/3.4_pairing_groups.md) |
| `openclaw devices revoke --device <deviceId> --role <role>` | Revoke the specified role’s permissions on a device | [3.4](../03_minimal_loop/3.4_pairing_groups.md) |

### E.10 Automation and Operations

**Scheduled Jobs (Cron)**

The registered command is `openclaw cron`. Its alias, `openclaw automations`, is the name used in the official documentation. Both forms work identically for every command in the table below. When creating a job, first choose the payload type. Use `--system-event` for main-session jobs, typically with `--session main`. Use `--message` for isolated jobs, typically with `--session isolated`. OpenClaw interprets `--at` values without a time zone as UTC. To use local wall-clock time, explicitly pass `--tz <IANA-time-zone>`.

| Command | Description | Related Section |
|---|---|---|
| `openclaw cron add --name <name> --cron "<expression>" --session main --system-event "<content>"` | Create a scheduled job that processes a system event in the main session when the job is due | [8.2](../08_automation_ops/8.2_cron_jobs.md) |
| `openclaw cron add --name <name> --at "<time>" --session isolated --message "<content>" --announce` | Create a one-time isolated job that automatically delivers its result | [8.2](../08_automation_ops/8.2_cron_jobs.md) |
| `openclaw cron list` | List all registered jobs and their next scheduled run times | [8.2](../08_automation_ops/8.2_cron_jobs.md) |
| `openclaw cron status` | Check the health of the cron scheduler | [8.2](../08_automation_ops/8.2_cron_jobs.md) |
| `openclaw cron show <jobId>` | Show details for one job | [8.2](../08_automation_ops/8.2_cron_jobs.md) |
| `openclaw cron run <jobId>` | By default, force the job into the queue and return immediately. Add `--due` to run it only when due | [8.2](../08_automation_ops/8.2_cron_jobs.md) |
| `openclaw cron enable <jobId>` / `openclaw cron disable <jobId>` | Enable or disable the specified job | [8.2](../08_automation_ops/8.2_cron_jobs.md) |
| `openclaw cron edit <jobId> --no-deliver` | Change the job’s delivery behavior. Isolated jobs use `announce` as the default delivery fallback | [8.2](../08_automation_ops/8.2_cron_jobs.md) |
| `openclaw cron runs --id <jobId>` | Show run history. A return from `cron run` confirms only that the job was queued. Check the history to verify that it ran | [8.2](../08_automation_ops/8.2_cron_jobs.md) |
| `openclaw cron remove <jobId>` | Remove the specified job. Check the current CLI for aliases such as `rm` and `delete` | [8.2](../08_automation_ops/8.2_cron_jobs.md) |

**Periodic Checks and System Events**

| Command | Description | Related Section |
|---|---|---|
| `openclaw doctor --fix` | Migrate legacy Heartbeat settings and `HEARTBEAT.md` to regular periodic check jobs | [8.3](../08_automation_ops/8.3_heartbeat.md) |
| `openclaw automations add --name <name> --every 30m --message "<content>"` | Create a periodic check job. Specify in the prompt that the agent should reply `NO_REPLY` when there is nothing to report | [8.3](../08_automation_ops/8.3_heartbeat.md) |
| `openclaw automations scratch <jobId> --set "<checklist>"` | Set the periodic check job’s checklist (`scratch`) | [8.3](../08_automation_ops/8.3_heartbeat.md) |
| `openclaw system event --text "<content>" --mode now` | Inject a system event and request immediate processing | [8.3](../08_automation_ops/8.3_heartbeat.md) |
| `openclaw system event --text "<content>" --mode next-heartbeat` | Compatibility mode. Attach the event to an eligible scheduled job in the session and report a problem if none is found | [8.3](../08_automation_ops/8.3_heartbeat.md) |

**Hook Management**

| Command | Description | Related Section |
|---|---|---|
| `openclaw hooks list` | List discoverable hooks and show whether each is enabled | [8.1](../08_automation_ops/8.1_hooks.md) |
| `openclaw hooks info <hook>` | Show a hook’s details and source | [8.1](../08_automation_ops/8.1_hooks.md) |
| `openclaw hooks check` | Check for problems with hook definitions and loading | [8.1](../08_automation_ops/8.1_hooks.md) |
| `openclaw hooks enable <hook>` / `openclaw hooks disable <hook>` | Enable or disable the specified hook | [8.1](../08_automation_ops/8.1_hooks.md) |

**Secrets Pipeline**

| Command | Description | Related Section |
|---|---|---|
| `openclaw secrets audit` | Audit credential references and dependencies | [8.5](../08_automation_ops/8.5_security_baseline.md) |
| `openclaw secrets audit --check` | Check the health of the credential store before migration | [Appendix F](version_mapping.md) |
| `openclaw secrets configure` | Configure the secrets provider and `SecretRef` interactively | [Appendix F](version_mapping.md) |
| `openclaw secrets apply --from <plan.json> --dry-run` | Preview the credential change plan | [Appendix F](version_mapping.md) |
| `openclaw secrets apply --from <plan.json>` | Apply the credential change plan | [Appendix F](version_mapping.md) |
| `openclaw secrets reload` | Reload credentials without restarting the Gateway | [8.5](../08_automation_ops/8.5_security_baseline.md) |

**Session Maintenance and Costs**

| Command | Description | Related Section |
|---|---|---|
| `openclaw sessions cleanup --dry-run` | Preview the expired sessions marked for cleanup without deleting them | [14.3](../14_performance_cost/14.3_usage_budget.md) |
| `openclaw sessions cleanup --enforce` | Perform cleanup according to `session.maintenance.pruneAfter` / `maxEntries` | [14.3](../14_performance_cost/14.3_usage_budget.md) |
| `openclaw gateway usage-cost` | Show a CLI cost summary based on session transcripts | [14.1](../14_performance_cost/14.1_token_context_cost.md) |

> Credential and migration command names and arguments may vary across versions, as noted in Section 8.5 and Appendix F. If a command fails, first check the current syntax with `openclaw --help` or `openclaw <command> --help`. Avoid copying commands verbatim from older documentation.

### E.11 Chat Slash Commands

Use the following commands in OpenClaw chat windows, including Control UI chat, Feishu, and Telegram.

**Session Management**

| Command | Description | Related Section |
|---|---|---|
| `/new` | Start a new session and clear the context | [6.1](../06_context_memory/6.1_sessions.md) |
| `/new [model/task description]` | Start a new session. OpenClaw first tries to interpret the argument as a model. If no model matches, it uses the argument as the first message | [6.1](../06_context_memory/6.1_sessions.md) |
| `/reset` | Like `/new`, reset the session by creating a new `sessionId` for the same `sessionKey`. Memory files on disk remain unchanged | [6.1](../06_context_memory/6.1_sessions.md) |
| `/compact` | Compact the current context to retain key points while reducing token use | [6.4](../06_context_memory/6.4_compaction_pruning.md) |
| `/btw <question>` | Ask a side question about the current context without affecting the context of subsequent turns | — |
| `/status` | Show the current session status, including token usage and model | [6.1](../06_context_memory/6.1_sessions.md) |
| `/help` or `/commands` | Show all available slash commands | — |

**Switching Models**

| Command | Description | Related Section |
|---|---|---|
| `/model` | Show the model currently in use | [4.3](../04_config_models/4.3_model_selection.md) |
| `/model <model-name>` | Switch to the specified model | [4.3](../04_config_models/4.3_model_selection.md) |

**Tasks, Context, and Export**

| Command | Description | Related Section |
|---|---|---|
| `/tasks` | Show background tasks associated with the current session | [7.4](../07_multi_agent/7.4_collaboration_patterns.md) |
| `/context [list\|detail\|json]` | Show what makes up the current session’s context | [6.2](../06_context_memory/6.2_context_building.md) |
| `/export-session [path]` | Export the current session transcript as HTML | [6.1](../06_context_memory/6.1_sessions.md) |

**Tools and Execution Controls**

| Command | Description | Related Section |
|---|---|---|
| `/approve <id> <decision>` | Respond to a pending approval request | [5.2](../05_tools_skills/5.2_tool_policy.md) |
| `/allowlist` | View or manage the session allowlist | [5.2](../05_tools_skills/5.2_tool_policy.md) |
| `/tools` / `/tools verbose` | Show the tools actually available in the current session. Give this runtime evidence precedence over inferences from configuration | [5.1](../05_tools_skills/5.1_tool_inventory.md) |
| `/queue collect [debounce:<duration>] [cap:<count>] [drop:<policy>]` | Temporarily adjust how the queue batches messages for this session | [7.4](../07_multi_agent/7.4_collaboration_patterns.md) |
| `/queue reset` | Restore the default queue behavior | [7.4](../07_multi_agent/7.4_collaboration_patterns.md) |
| `/trace on` | Enable tool and plugin tracing. Diagnostic information appears in the session and structured logs | [14.2](../14_performance_cost/14.2_latency_throughput.md) |
| `/diagnostics [additional notes]` | Export a diagnostic bundle with controlled contents from the chat window. Equivalent to `openclaw gateway diagnostics export` | [Appendix C](troubleshooting_checklist.md) |
| `/usage [off\|tokens\|full]` | Control whether each reply includes a usage summary | [14.3](../14_performance_cost/14.3_usage_budget.md) |

**Skills, Plugins, and Memory**

| Command | Description | Related Section |
|---|---|---|
| `/skill <name> [input]` | Run a skill by name | [5.3](../05_tools_skills/5.3_skills_plugins.md) |
| `/plugins install\|enable\|disable` | Install, enable, or disable plugins, subject to current permissions and configuration | [12.1](../12_extension_engineering/12.1_plugin_architecture.md) |
| `/plugin ...` | Alias for `/plugins` | [12.1](../12_extension_engineering/12.1_plugin_architecture.md) |

**Information Queries**

| Command | Description | Related Section |
|---|---|---|
| `/usage cost` | Show a local cost summary for the current session | [14.3](../14_performance_cost/14.3_usage_budget.md) |
| `openclaw --version` | Show CLI version information | — |
| `openclaw gateway status` | Check Gateway connectivity and runtime status | [2.4](../02_setup/2.4_gateway_service.md) |

### E.12 Key File Paths

The following table uses the default workspace path, `~/.openclaw/workspace/`. If you set `OPENCLAW_PROFILE` or customize `agents.defaults.workspace` / `agent.workspace`, substitute the current agent’s actual workspace path where applicable.

| Path | Description | Related Section |
|---|---|---|
| `~/.openclaw/openclaw.json` | Main configuration file | [4.1](../04_config_models/4.1_config_system.md) |
| `~/.openclaw/workspace/` | Default workspace, including bootstrap files | [2.3.3](../02_setup/2.3_onboarding.md) |
| `~/.openclaw/workspace/AGENTS.md` | Workspace home page and startup checklist. The `## Tools` section records local tool conventions | [2.3.3](../02_setup/2.3_onboarding.md) |
| `~/.openclaw/workspace/SOUL.md` | Agent persona definition | [3.3.2](../03_minimal_loop/3.3_agent_persona.md) |
| `~/.openclaw/workspace/USER.md` | User preferences and profile | [2.3.3](../02_setup/2.3_onboarding.md) |
| `~/.openclaw/workspace/IDENTITY.md` | Agent metadata, including name and appearance | [2.3.3](../02_setup/2.3_onboarding.md) |
| `~/.openclaw/workspace/BOOT.md` | OpenClaw does not create this file by default. It runs only when the file exists and the bundled `boot-md` hook is enabled | [2.3.3](../02_setup/2.3_onboarding.md) |
| `~/.openclaw/workspace/BOOTSTRAP.md` | First-run onboarding script | [2.3.3](../02_setup/2.3_onboarding.md) |
| `~/.openclaw/workspace/MEMORY.md` | Optional long-term memory index | [6.3](../06_context_memory/6.3_memory_mechanism.md) |
| `~/.openclaw/workspace/memory/` | Directory for memory or hook writes. Its contents do not necessarily load automatically on every turn | [6.3](../06_context_memory/6.3_memory_mechanism.md) |
| `<workspace>/skills/` | Skill directory for the current workspace. `openclaw skills install` writes here by default | [5.3](../05_tools_skills/5.3_skills_plugins.md) |
| `<workspace>/.agents/skills/` | Workspace-private agent skills directory | [5.3](../05_tools_skills/5.3_skills_plugins.md) |
| `~/.openclaw/workspace/canvas/` | Node UI or visualization assets | [2.3.3](../02_setup/2.3_onboarding.md) |
| `~/.openclaw/skills/` | Directory for local overrides and shared skills. The current CLI does not install here by default | [5.3](../05_tools_skills/5.3_skills_plugins.md) |
| `~/.agents/skills/` | User-level directory for shared agent skills | [5.3](../05_tools_skills/5.3_skills_plugins.md) |
| `~/.openclaw/agents/` | Agent data directory | — |
| `~/.openclaw/state/openclaw.sqlite` | Shared state database for scheduled jobs, execution approvals, and other data. The legacy `cron/jobs.json` file has been retired | [8.2](../08_automation_ops/8.2_cron_jobs.md) |
| `~/.openclaw/agents/<ID>/agent/openclaw-agent.sqlite` | Session records and authentication storage. The `sessions/` directory holds only archived transcripts | [6.1](../06_context_memory/6.1_sessions.md) |

> On Windows, `~` corresponds to `%USERPROFILE%`, or `C:\Users\<your-username>`.
