## Appendix I: OpenClaw Naming History

The official [OpenClaw lore](https://docs.openclaw.ai/start/lore) page records each time the project changed its name:

| Name | Date | Notes |
| --- | --- | --- |
| Warelay | Early days | The original name, when the project was a WhatsApp gateway. |
| Clawdbot | Until January 27, 2026 | Its assistant was named Clawd. The project dropped the name after Anthropic requested a change over trademark concerns. |
| Moltbot | January 27, 2026 | Chosen in a community discussion on Discord. The assistant became Molty at the same time. |
| OpenClaw | Since January 30, 2026 | The current name. The GitHub repository, npm packages, and documentation domain moved with it. |

Peter Steinberger created the project.

The old names still appear in early materials and older installations, such as the `~/.clawdbot` directory, `clawdbot.json`, and `clawdbot-gateway.service`. `openclaw doctor --fix` [migrates](https://docs.openclaw.ai/cli/doctor/state-migrations) the first two. If the old and new directories both exist, reconcile them manually. The `CLAWDBOT_*` and `MOLTBOT_*` environment variables no longer work. Use `OPENCLAW_*` instead.
