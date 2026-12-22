## Appendix F: Version Mapping and Upgrade Guide

This appendix describes a safer way to upgrade without treating fields from an older release as the current configuration. First, identify the schema families your version uses. Then migrate incrementally with `doctor`, `config validate`, and `config get/set/unset`.

> [!WARNING]
> OpenClaw uses Calendar Versioning (CalVer). Field names and nesting may change across releases. This appendix describes migration strategies and configuration structures observed in the versions used in this book. It cannot replace the official documentation or the output of `openclaw --version` and `config schema` on your system.

### F.1 Versioning Scheme

OpenClaw uses **Calendar Versioning (CalVer)**. Stable releases use the tag `vYYYY.M.PATCH`, and beta releases use `vYYYY.M.PATCH-beta.N`:

- `YYYY` is the release year.
- `M` is the release month.
- `PATCH` is the patch sequence number for the month, not the release date. Regular stable releases use 1–32. Numbers 33 and above are reserved for the extended-stable maintenance line.

For example, `v2026.12.17` was released on December 21, 2026. The final 17 is the sequence number.

Example:

```text
2026.1.9  →  2026.2.14  →  2026.5.12  →  2026.9.7  →  2026.12.17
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
| Hooks | `hooks.internal.entries.*` | Controls whether internal hooks are enabled and how they are configured. A custom hook is still a directory containing `HOOK.md`. |
| Plugins | `plugins.entries.*` | `plugins.entries` remains the main interface for user configuration. Compatible bundles handle only distribution and discovery. They do not define a separate configuration syntax. |

Identifying these families first helps you avoid being misled by an old field name during migration.

### F.3 Migrating from Older Structures to Current Ones

The following table suggests safer migration paths for current releases. The mappings are approximate.

| Older Configuration | Recommended Migration Target | Migration Guidelines |
|---------|---------------|---------|
| Monolithic agent configuration | `agents.defaults` + `agents.entries.*` | Extract shared defaults first, then add overrides for individual agents. |
| Array-based roster `agents.list[]` (each entry contains an `id`) | Map-based roster `agents.entries.<id>` (the agent ID is the key) | OpenClaw now classifies `agents.list` as a legacy roster. `openclaw doctor --fix` migrates it. Fields such as `workspace`, `model`, `tools`, and `sandbox` move into the object with their entry. The `default` marker is retired. Doctor replaces it with explicit owner settings, so do not delete the marker by hand before doctor finishes. `heartbeat` becomes a regular monitoring job. |
| `agents.defaults.heartbeat`, `agents.entries.*.heartbeat`, and channel-level `heartbeatVisibility` | Regular automation jobs (`openclaw automations`) | `openclaw doctor --fix` converts these settings to monitoring jobs, removes the old configuration, and imports the contents of `HEARTBEAT.md` into the job’s scratch area, turning structured task blocks into separate jobs. Edit the job directly from then on. See [Section 8.3](../08_automation_ops/8.3_heartbeat.md). |
| `tools.exec.security` + `tools.exec.ask` | `tools.exec.mode` (`deny`/`allowlist`/`ask`/`auto`/`full`) | Doctor migrates combinations that have an exact equivalent. For combinations with no equivalent, namely `ask: 'always'` or `full` with `on-miss`, you must keep both legacy fields. They cannot coexist with `mode`. |
| A single string in `agents.*.model` | `agents.defaults.model.primary` + `agents.defaults.model.fallbacks` | Specify the model and fallback chain explicitly. If you need only one model, you can keep the string form. |
| Flat channel access switches | `dmPolicy` / `groupPolicy` / `groups.*` | Separate direct messages from group messages first, then configure mention requirements and allowlists. |
| Scattered top-level security fields | `gateway.auth`, `gateway.controlUi.allowedOrigins`, and `tools` policies | Configure control plane authentication, origin validation, and execution policies separately. |
| `hooks.internal.handlers` registrations | Hook directories containing `HOOK.md` + `hooks.internal.entries.*` | First rewrite each module as a hook directory by hand, then run `openclaw doctor --fix`. Doctor only removes the old registrations. It does not generate files. |
| Plaintext keys or keys stored in files | `auth.profiles` + `${ENV}` / SecretRef | Give priority to migrating to the current secrets and environment variable mechanisms. |

### F.4 Common Outdated Assumptions

The most common source of upgrade errors is **carrying over an entire outdated approach to configuration**, rather than misspelling a field name. Watch for these mistakes:

- Assuming that the current doctor can repair any old configuration. In principle, it supports only formats written by versions released on or after July 1, 2026. For older installations, follow the [official instructions](https://docs.openclaw.ai/install/updating#upgrading-very-old-versions): upgrade to the intermediate version `2026.9.5`, run its `openclaw doctor --fix`, and then upgrade to the latest version. A few state formats must go through `2026.9.7` instead. Follow the guidance that doctor prints.
- Treating `agents.defaults.models` as the model allowlist. It now holds only aliases and per-model settings. Since v2026.8.1, `agents.defaults.modelPolicy.allow` sets the restrictions.
- Carrying over old access control paths such as `routing.groupChat` and `channels.telegram.requireMention`. The group-level setting `channels.<channel>.groups."*".requireMention` is still current. For field mappings, see [Appendix B.9](config_templates.md).
- Writing keys directly into the configuration instead of using `auth.profiles` and SecretRef.
- Using a configuration labeled “ready to paste and run” in an old example as a template for the current version.

A safer approach is to **identify the families in the schema first, then use examples to map the fields**, in that order.

### F.5 Migration Commands Available Today

The following command groups are the most useful in the current official CLI.

#### `openclaw doctor`

`doctor` checks configuration and runtime health. It also handles officially supported migrations from legacy configurations.

```bash
# Read-only check
openclaw doctor --lint

# Interactive check. Can migrate old configuration and state even without --fix
openclaw doctor

# Apply fixes. Stops and restarts the managed Gateway
openclaw doctor --fix
```

`--repair` and `--fix` are equivalent.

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
# Requires an interactive terminal. Answer no when asked whether to apply the plan now
openclaw secrets configure --plan-out /tmp/openclaw-secrets-plan.json
openclaw secrets apply --from /tmp/openclaw-secrets-plan.json --dry-run
openclaw secrets apply --from /tmp/openclaw-secrets-plan.json
openclaw secrets audit --check
openclaw secrets reload
```

`audit --check` exits with a nonzero status if it finds anything. `apply` removes the migrated plaintext and does not create a configuration backup. Older `.bak` files may still contain the keys, so [rotate the affected keys](https://docs.openclaw.ai/cli/secrets).

### F.6 Recommended Upgrade Procedure

For configuration upgrades, follow this sequence: **back up → upgrade → validate → make remaining changes manually → run deep diagnostics → run regression tests**.

#### Quick Steps

```bash
# 1. Record the version and verify the backup before continuing. The backup contains credentials, so store it securely
openclaw --version
openclaw backup create --verify
```

```bash
# 2. Preview and upgrade. The normal process runs the new version’s doctor automatically
openclaw update --dry-run
openclaw update

# 3. Validate the configuration structure
openclaw config validate

# 4. Read key settings
openclaw config get gateway.auth.mode
openclaw config get agents.defaults.model

# 5. Make any remaining changes manually based on the current schema (example)
openclaw config set gateway.auth.mode token

# 6. Run deep diagnostics
openclaw status --deep
```

If you replace the package manually, run `openclaw doctor --fix` before restarting the Gateway.

#### Rollback Steps

A package downgrade does not reverse migrations. If the earlier version supports the current state, follow [Section 2.2](../02_setup/2.2_installation.md) to preview the downgrade.

Otherwise, follow the [restore instructions](https://docs.openclaw.ai/cli/backup) to restore the verified pre-upgrade backup into a separate state directory. Retain the current state. Stop the Gateway before switching to the restored directory and the matching release. Run `openclaw doctor` and repeat the checks below. Do not lower schema version markers.

### F.7 Priority Checks After an Upgrade

Passing configuration validation alone is insufficient. After an upgrade, recheck at least the following:

1. Can the Control UI still connect normally?
2. Do `gateway.auth.mode` and `gateway.controlUi.allowedOrigins` match your current deployment?
3. Do the primary model and fallback chain in `agents.defaults.model` still point to available models?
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

Back up and upgrade first, and let `doctor` handle the officially supported migrations. Then use `config validate` and `config get/set/unset` to make any remaining changes.
