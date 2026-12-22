## 16.4 本章小结

**接入不同生态时，模型引用的写法是统一的，凭据、计费、思考默认值、上下文设置和审批范围则因供应商与接入路径而异，应分别核对。**

### 16.4.1 要点回顾

- **Claude 接入**：API Key 按量计费，适合共享的生产自动化和面向客户的产品；Claude CLI 复用本机登录并计入订阅额度，Claude Code 自带的工具不经过 OpenClaw 的执行审批。
- **思考强度**：OpenClaw 的默认值因型号而异，且与 API 默认值不完全相同；Opus 5.5 与 Fable 不能关闭思考。
- **MCP 工具**：通过 stdio 或 Streamable HTTP 接入，与内置工具受同一套工具策略约束；沙箱会话须另行放行。
- **多智能体协作**：`bindings` 负责消息分工，`sessions_spawn` 负责任务委托。跨智能体委托须配置 `allowAgents`，嵌套深度与超时应由配置限定。
- **Agent SDK**：用于在应用中编排 Claude 智能体，可经 MCP、ACP 或受信插件接入 OpenClaw。
- **OpenAI 与 Ollama**：OpenAI 模型统一使用 `openai/*`，Azure 聊天使用专门的供应商；Ollama 使用原生地址，并显式设置 `num_ctx`。
- **混合部署**：敏感数据只能在本地处理时，不要配置云端回退。

### 16.4.2 附录指引

附录提供术语表、配置模板、故障排查检查单和命令速查手册。

---

> [!NOTE]
> 发现错误或有改进建议？欢迎提交 [Issue](https://github.com/yeasy/openclaw_guide/issues) 或 [PR](https://github.com/yeasy/openclaw_guide/pulls)。
