## Appendix F: Version Mapping and Upgrade Guide

This appendix describes a safer way to upgrade without treating fields from an older release as the current configuration. First, identify the schema families your version uses. Then migrate incrementally with `doctor`, `config validate`, and `config get/set/unset`.

> [!WARNING]
> OpenClaw uses Calendar Versioning (CalVer). Field names and nesting may change across releases. This appendix describes migration strategies and configuration structures observed in the versions used in this book. It cannot replace the official documentation or the output of `openclaw --version` and `config schema` on your system.

### F.1 Versioning Scheme

OpenClaw uses **Calendar Versioning (CalVer)**. Stable releases use the tag `vYYYY.M.PATCH`, and beta releases use `vYYYY.M.PATCH-beta.N`:

- `YYYY` is the release year.
- `M` is the release month.
- `PATCH` is the patch sequence number for the month, not the release date. Regular stable releases use 1–32. Numbers 33 and above are reserved for the extended-stable maintenance line.

For example, `v2026.11.6` was released on November 19, 2026. The final 6 is the sequence number.

Example:

```text
2025.11.15  →  2026.1.9  →  2026.2.14  →  2026.3.30  →  2026.5.12
```

The advantage of CalVer is that the version number tells you the release year and month. Before deciding how to migrate, confirm the exact version you’re running. Then consult the corresponding documentation and schema output.

### F.2 Current Schema Families at a Glance

Across the installations examined for this book, the following schema families were the most stable. Identify these first.

| Family | Common Current Structure | Notes |
|------|-------------|------|
| Authentication | `auth.profiles` | Authentication profiles are tied to providers. Keys are no longer all stored directly in a flat set of fields. |
| Agents | `agents.defaults` + `agents.entries.*` | Global defaults with per-agent overrides are now the more common arrangement. |
| Models | `agents.defaults.model` (a string or `{ primary, fallbacks }`) | `agents.defaults.model` is the main entry point in the current schema. The object form lets you specify the primary model and fallback chain explicitly. |
| Channels | `channels.<channel>.dmPolicy` / `groupPolicy` | Separate policies for direct and group messages are central to controlling access through channels. |
| Gateway | `gateway.port` / `gateway.auth.mode` / `gateway.controlUi.allowedOrigins` | The schema now has explicit settings for control plane authentication and origin validation. |
| Hooks | `hooks.internal.entries.*` | In the installations examined for this book, the primary hook interface exposes built-in hooks rather than directory-based hooks by default. |
| Plugins | `plugins.entries.*` | `plugins.entries` remains the main interface for user configuration. Compatible bundles handle only distribution and discovery. They do not define a separate configuration syntax. |

Identifying these families first helps you avoid being misled by an old field name during migration.

### F.3 Migrating from Older Structures to Current Ones

The following table suggests safer migration paths for current releases. The mappings are approximate.

| Older Configuration | Recommended Migration Target | Migration Guidelines |
|---------|---------------|---------|
| Monolithic agent configuration | `agents.defaults` + `agents.entries.*` | Extract shared defaults first, then add overrides for individual agents. |
| Array-based roster `agents.list[]` (each entry contains an `id`) | Map-based roster `agents.entries.<id>` (the agent ID is the key) | OpenClaw now classifies `agents.list` as a legacy roster. `openclaw doctor --fix` migrates it. Fields such as `default`, `workspace`, `model`, `tools`, and `sandbox` stay in place within each entry. Only the outer container changes from an array to an object. The `heartbeat` field is removed from each entry, and doctor converts it to a regular monitoring job (see [Section 8.3](../08_automation_ops/8.3_heartbeat.md)). |
| `agents.defaults.heartbeat`, `agents.entries.*.heartbeat`, and channel-level `heartbeatVisibility` | Regular automation jobs (`openclaw automations`) | `openclaw doctor --fix` converts these settings to monitoring jobs, removes the old configuration, and imports the contents of `HEARTBEAT.md` into the job’s scratch area. Edit the job directly from then on. See [Section 8.3](../08_automation_ops/8.3_heartbeat.md). |
| `tools.exec.security` + `tools.exec.ask` | `tools.exec.mode` (`deny`/`allowlist`/`ask`/`auto`/`full`) | Doctor migrates combinations that have an exact equivalent. For combinations with no equivalent, such as those with `ask: 'always'`, you must keep both legacy fields. They cannot coexist with `mode`. |
| A single string in `agents.*.model` | `agents.defaults.model.primary` + `agents.defaults.model.fallbacks` | Specify the model and fallback chain explicitly. If you need only one model, you can keep the string form. |
| Flat channel access switches | `dmPolicy` / `groupPolicy` / `groups.*` | Separate direct messages from group messages first, then configure mention requirements and allowlists. |
| Scattered top-level security fields | `gateway.auth`, `gateway.controlUi.allowedOrigins`, and `tools` policies | Configure control plane authentication, origin validation, and execution policies separately. |
| Assumption that hooks are directory-based | `hooks.internal.entries.*` | Check whether your version already has a built-in hook system before deciding whether you need custom hooks. |
| Plaintext keys or keys stored in files | `auth.profiles` + `${ENV}` / SecretRef | Give priority to migrating to the current secrets and environment variable mechanisms. |

### F.4 Common Outdated Assumptions

The most common source of upgrade errors is **carrying over an entire outdated approach to configuration**, rather than misspelling a field name. Watch for these mistakes:

- Presenting `agents.default`, the old per-agent `agents.*.models`, or `gateway.listeners` as the current default syntax. Note that `agents.defaults.models` is still part of the allowlist for the model selector and session overrides. It is not a legacy field.
- Presenting old access control paths such as `channels.<channel>.requireMention` (at the channel’s top level) or `channels.<channel>.routing[].conditions.requireMention` as the only correct options. The group-level setting `channels.<channel>.groups."*".requireMention` is still current. It is not a legacy field (see the migration notes in config_templates.md).
- Treating flat authentication fields such as `auth.type` and `auth.useKeyFile` as the primary configuration mechanism and overlooking `auth.profiles`.
- Using a configuration labeled “ready to paste and run” in an old example as a template for the current version.

A safer approach is to **identify the families in the schema first, then use examples to map the fields**, in that order.

### F.5 Migration Commands Available Today

The following command groups are the most useful in the current official CLI.

#### `openclaw doctor`

`doctor` checks configuration and runtime health. It also handles officially supported migrations from legacy configurations.

```bash
openclaw doctor
openclaw doctor --deep
openclaw doctor --repair
```

> The current official CLI documentation lists `--fix` as an alias for `--repair`. Runtime prompts and many diagnostic messages still show `openclaw doctor --fix` directly. The two options are equivalent. Check `openclaw doctor --help` on your system for details.

#### `openclaw config`

Use `config` to read and validate the configuration and make targeted changes to individual settings.

```bash
openclaw config file
openclaw config validate
openclaw config get gateway.auth.mode
openclaw config set gateway.auth.mode token
openclaw config unset legacy.oldField
```

#### `openclaw secrets`

If the migration involves credential storage rather than a simple change to field nesting, the safer option is the official `secrets audit / configure / apply / reload` workflow. Do not assume there is a standalone `migrate` subcommand.

```bash
openclaw secrets audit --check
openclaw secrets configure
openclaw secrets apply --from /tmp/openclaw-secrets-plan.json --dry-run
openclaw secrets apply --from /tmp/openclaw-secrets-plan.json
openclaw secrets reload
```

### F.6 Recommended Upgrade Procedure

For configuration upgrades, follow this sequence: **back up → run doctor → validate → make remaining changes manually → run deep diagnostics → run regression tests**.

#### Quick Steps

```bash
# 1. Record the version and verify the backup before continuing
openclaw --version
openclaw backup create --verify
```

```bash
# 2. Run doctor first to handle migrations OpenClaw currently recognizes
openclaw doctor

# 3. Validate the configuration structure
openclaw config validate

# 4. Read specific key settings
openclaw config get gateway.auth.mode
openclaw config get agents.defaults.model.primary

# 5. Make any remaining changes manually based on the current schema
openclaw config set gateway.auth.mode token

# 6. Run deep diagnostics
openclaw doctor --deep
```

#### Rollback Steps

A package downgrade does not reverse migrations. If the earlier version supports the current state, follow [Section 2.2](../02_setup/2.2_installation.md) to preview the downgrade.

Otherwise, follow the [restore instructions](https://docs.openclaw.ai/cli/backup) to restore the verified pre-upgrade backup into a separate state directory. Retain the current state. Stop the Gateway before switching to the restored directory and the matching release. Run `openclaw doctor` and repeat the checks below. Do not lower schema version markers.

### F.7 Priority Checks After an Upgrade

Passing configuration validation alone is insufficient. After an upgrade, recheck at least the following:

1. Can the Control UI still connect normally?
2. Do `gateway.auth.mode` and `gateway.controlUi.allowedOrigins` match your current deployment?
3. Do `agents.defaults.model.primary` and `agents.defaults.model.fallbacks` for the default agent still point to available models?
4. Do `dmPolicy` and `groupPolicy` match your current channel access policies?
5. Do hooks, plugins, and tool policies still work as expected?

### F.8 Summary

The key to migrating between versions is to identify the current schema families first:

- Authentication: `auth.profiles`
- Agents: `agents.defaults` and `agents.entries.*`
- Models: `agents.defaults.model`
- Channels: `dmPolicy / groupPolicy`
- Gateway: `auth + gateway.controlUi.allowedOrigins`
- Hooks: `hooks.internal`
- Plugins: `plugins.entries`

The more reliable upgrade path today is to run `doctor` first, then use `config validate` and `config get/set/unset` to identify and make any remaining changes.
