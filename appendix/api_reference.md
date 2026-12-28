## 附录 D：API 与 SDK 参考

本附录汇总接口文档的入口，便于快速查找，不替代 API 文档。字段与接口会随版本变化；若与本书不同，以 CLI 的 `--help`、`openclaw config schema` 与对应版本的官方文档为准。

### D.1 控制面入口（官方文档）

- Gateway 配置总览：<https://docs.openclaw.ai/gateway/configuration>
- Gateway 安全：<https://docs.openclaw.ai/gateway/security>
- Channels：<https://docs.openclaw.ai/cli/channels>
- Models：<https://docs.openclaw.ai/cli/models>
- Plugins：<https://docs.openclaw.ai/cli/plugins>

建议先确认配置与状态命令可用，再进入接口联调。

### D.2 CLI 命令速查（建议作为一线排障入口）

下面一组命令用于环境体检与链路定位，可在 Gateway 运行时执行：

```bash
openclaw doctor --lint
openclaw health --json
openclaw status --deep
openclaw channels status --probe
openclaw models status
openclaw logs --limit 200 --json
```

它们依次检查配置与依赖、Gateway 健康、整体状态、渠道连通性、模型认证状态与近期日志。需要实测供应商凭据时，在 Gateway 运行期间使用 `openclaw gateway call models.probe`（见 [15.2](../15_troubleshooting_trees/15.2_high_concurrency_diagnosis.md) 的路径 2），或先停止 Gateway 再运行 `openclaw models status --probe`；两者都会发出真实请求。

### D.3 WebSocket 与事件流参考

如需对接长连接与事件流，请优先阅读：

- Gateway 协议：<https://docs.openclaw.ai/gateway/protocol>
- Gap recovery 与运维 Runbook：<https://docs.openclaw.ai/gateway#gap-recovery>
- 设备配对与信任管理：<https://docs.openclaw.ai/cli/devices>

实现接口时，建议遵循三条原则：

1. 连接层可恢复（心跳、重连）。事件不会重放，`seq` 出现缺口时须先重新拉取 `health` 与 `system-presence`。
2. 事件层可对账（`seq`、`stateVersion`、幂等键与错误分类；日志或 payload 提供 `traceId` 时一并保留）。
3. 执行层可限权（工具策略与沙箱约束）。

### D.4 SDK 与集成建议

外部应用通过 Gateway 协议接入，客户端包与 RPC 方法见官方[外部应用集成](https://docs.openclaw.ai/gateway/external-apps)。建议先用 CLI 验证，再编写集成代码：

1. 先用 CLI 跑通完整链路，并记下命令，作为以后的验收步骤。
2. 再在应用层封装调用，并按 D.3 保留请求 id 与对账字段。
3. 最后把回退、重试、超时和审计接入统一运行手册。

不要凭记忆判断配置与沙箱是否生效：用 `openclaw config schema` 和 `openclaw config validate` 核对配置，用 `openclaw sandbox explain --json` 查看当前智能体或会话实际生效的沙箱与工具限制，以免把配置问题误判为业务代码问题。
