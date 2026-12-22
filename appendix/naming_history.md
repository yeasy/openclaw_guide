## 附录 I：OpenClaw 命名演进史

官方文档的 [OpenClaw lore](https://docs.openclaw.ai/start/lore) 记录了项目的历次更名：

| 名称 | 时间 | 说明 |
| --- | --- | --- |
| Warelay | 早期 | 最初的名称，当时定位为 WhatsApp 网关。 |
| Clawdbot | 至 2026 年 1 月 27 日 | 其中的助手名为 Clawd。因 Anthropic 提出商标方面的更名请求而停用。 |
| Moltbot | 2026 年 1 月 27 日 | 由社区在 Discord 上讨论选出，助手同时更名为 Molty。 |
| OpenClaw | 2026 年 1 月 30 日起 | 现用名称，GitHub 仓库、npm 包与文档域名随之迁移。 |

项目由 Peter Steinberger 创建。

旧名称仍会出现在早期资料与旧版安装中，例如 `~/.clawdbot` 目录、`clawdbot.json` 与 `clawdbot-gateway.service`。前两者由 `openclaw doctor --fix` [迁移](https://docs.openclaw.ai/cli/doctor/state-migrations)，新旧目录并存时须手工处理；`CLAWDBOT_*`、`MOLTBOT_*` 环境变量已不再生效，应改用 `OPENCLAW_*`。
