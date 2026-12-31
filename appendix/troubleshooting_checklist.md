## 附录 C：故障排查检查单

本附录是一份可直接执行的排查清单：先用最少的命令判断故障在哪一层，再到对应章节深入排查。按以下顺序排查：进程与配置、网关与渠道、模型与工具、会话与记忆。

### C.1 启动失败检查

检查项：

1. 运行时与依赖是否满足要求（Node、Docker 等）。
2. 配置文件路径与语法是否正确。JSON5 允许注释与尾逗号，常见错误是漏写逗号、引号或值。
   - **典型报错**: `SyntaxError: JSON5: invalid character '}' at 12:4`
3. 端口是否被占用。
   - **典型报错**: `another gateway instance is already listening` 或 `EADDRINUSE`
4. 密钥与令牌是否注入且有效。

常用命令示例：

```bash
# 只读体检
openclaw doctor --lint

# 查看最近日志
openclaw logs --limit 200

# 端口占用（默认端口 18789）
lsof -nP -iTCP:18789 -sTCP:LISTEN
```

关联阅读：

- [2.4 守护进程与可用性验收](../02_setup/2.4_gateway_service.md)
- [4.1 openclaw.json 结构与配置优先级](../04_config_models/4.1_config_system.md)

### C.2 渠道异常检查

检查项：

1. 渠道令牌与权限是否有效。
   - **典型报错**: `401 Unauthorized`
2. 配对关系是否正确，是否存在未审批的配对请求，或 Control UI 设备身份尚未建立。
   - **典型报错**: `pairing required`
3. 路由是否命中目标智能体，会话归属是否稳定。
4. 渠道状态与日志是否一致。

常用命令示例：

```bash
openclaw channels status --probe
openclaw logs --limit 200
```

关联阅读：

- [3.2 常用诊断命令与日志排障](../03_minimal_loop/3.2_diagnostics.md)
- [9.5 渠道配对与本地信任建立](../09_gateway_protocol/9.5_pairing_trust.md)

### C.3 工具异常检查

检查项：

1. 调用是否被工具策略拒绝，或因权限不足被拦截。
   - **典型报错**: `exec denied: host=gateway security=deny`
2. 参数格式是否符合预期，是否缺字段或类型不匹配。
   - **典型报错**: `Validation failed for tool "create_ticket"`
3. 执行环境是否具备权限与网络访问条件（沙箱策略是否收紧）。
4. 工具结果是否完整返回给模型，是否因截断或上下文裁剪丢失关键信息。
   - **典型表现**: 工具结果中出现 `[... 12000 chars truncated; narrow args]` 形式的截断说明

常用命令示例：

```bash
# 按 traceId 提取同一次请求的日志
openclaw logs --limit 500 --json | jq -c 'select(.type=="log") | (.raw | fromjson? // {}) | select(.traceId=="t-...") | {time, traceId, message, agent_id, session_id, channel}'
```

> **注**：`openclaw logs --json` 会输出 `type=="log"` 的包装事件，原始结构化 JSON 在 `.raw` 中。直接读取日志文件时，每行就是日志对象，须去掉 `.type=="log"` 过滤与 `.raw` 解析；日志文件未经脱敏，不要直接外发。

关联阅读：

- [5.2 工具策略：允许、拒绝与分层策略](../05_tools_skills/5.2_tool_policy.md)
- [10.5 工具执行与结果回注](../10_agent_loop/10.5_tool_execution.md)

### C.4 模型异常检查

检查项：

1. 主模型是否限流、超时或认证失败。
   - **典型报错**: 供应商返回 HTTP 429（限流）或 401（认证失败）
2. 是否触发回退链路，日志能否说明回退的原因。
   - **典型表现**: 日志出现 `model_fallback_decision` 事件，查询命令见 [10.6.2](../10_agent_loop/10.6_streaming_retry.md)
3. 冷却或禁用状态是否生效，是否出现重试放大。
4. 认证档案与密钥是否过期或被吊销。

常用命令示例：

```bash
# 统计模型相关日志消息的出现次数
openclaw logs --limit 500 --json | jq -r 'select(.type=="log") | (.raw | fromjson? // {}) | select((.message // "") | test("model|provider|fallback|rate.?limit"; "i")) | .message' | sort | uniq -c | sort -nr | head
```

关联阅读：

- [11.1 多密钥治理：认证档案、环境轮换与 auth order](../11_reliability_security/11.1_auth_profiles.md)
- [11.2 冷却与禁用：故障窗口内的止血机制](../11_reliability_security/11.2_rotation_cooldown.md)
- [11.3 模型回退链路与错误分流](../11_reliability_security/11.3_fallback_rules.md)

### C.5 记忆与上下文异常检查

现象：“模型遗忘刚刚提到的信息”或“连续要求重复输入参数”。

检查项：

1. 会话归属是否漂移（同一用户被分配到不同 session）。
   - **诊断手段**：用结构化日志按 `session_id` 和 `traceId` 还原事件顺序。
2. 上下文预算是否打满，导致近期信息被裁剪。
   - **诊断手段**：观察日志中的裁剪/压缩事件与占位符频率。
3. 会话存储文件是否可读写，是否发生写入失败。
   - **诊断手段**：检查 `~/.openclaw/agents/<agentId>/agent/openclaw-agent.sqlite` 的更新时间与权限；数据库使用 WAL 模式，新写入会先进入同目录的 `openclaw-agent.sqlite-wal`，两个文件的更新时间都要看；若启动时提示旧版会话存储，先停止 Gateway、备份状态目录，再运行 `openclaw doctor --fix` 导入。

常用命令示例：

```bash
openclaw status --deep
openclaw logs --limit 500 --json | jq -c 'select(.type=="log") | (.raw | fromjson? // {}) | select((.session_id // "")!="") | {time, traceId, session_id, message}' | tail
```

> **注**：`--follow` 适合最后持续观察；排查清单中的快照证据优先用 `--limit`，避免阻塞后续命令。

若要提交 Issue 或升级给维护者，优先导出诊断包，不要散贴完整日志：

```bash
openclaw gateway diagnostics export --json
```

所有者也可以在聊天中发送 `/diagnostics [补充说明]`，每次都须批准执行。诊断包已脱敏，但仍含本机日志摘要与运行状态，外发前应先审阅；会话使用 Codex harness 时，批准还会同时向 OpenAI 上传反馈。参见[诊断导出](https://docs.openclaw.ai/gateway/diagnostics)。

### C.6 复验与完整流程

检查项：

1. 修复后是否完成同场景复验，并对比修复前后的关键 trace。
2. 是否更新 Runbook、告警阈值与回退策略。
3. 是否记录原因、处理动作、回滚点与证据链，便于复盘与审计。

关联阅读：

- [12.3 扩展的测试与调试](../12_extension_engineering/12.3_testing_debugging.md)
