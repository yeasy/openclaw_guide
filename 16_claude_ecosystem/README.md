# 第十六章 与主流 AI 生态集成

第四章介绍了模型供应商接入和故障转移的通用配置。本章说明 Claude、OpenAI 与 Ollama 各自的接入方式和限制，以及如何接入 MCP 工具、组织多个智能体协作，并在一个 Gateway 中组合不同供应商的模型。

## 本章内容导读

- **[16.1 Claude 模型接入与 MCP 生态集成](16.1_claude_integration.md)**：Claude 型号对照、API Key 与 Claude CLI 两条接入路径、思考强度默认值、MCP 服务器配置。
- **[16.2 多智能体协作与编排模式](16.2_agent_team_integration.md)**：用 `bindings` 分工、用 `sessions_spawn` 委托，串联、并联与路由分发三种模式，以及与 Agent SDK 的分工。
- **[16.3 OpenAI 与本地模型集成](16.3_other_ecosystems.md)**：OpenAI 与 Azure OpenAI 接入、Ollama 部署与上下文设置、多生态混合策略。
- **[16.4 本章小结](summary.md)**：关键结论。
