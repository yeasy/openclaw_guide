## 14.5 本章小结

**先用命令测出 Token、延迟和费用花在哪里，再调整配置；金额上限只能由供应商或外部网关执行。**

### 14.5.1 要点回顾

- **Token 与上下文成本**（14.1）：长会话的费用主要来自反复发送的历史。提示词缓存降低单价，压缩与裁剪减少数量，按任务选择模型的影响往往更大。
- **延迟与吞吐优化**（14.2）：延迟由 LLM 推理、工具 I/O、沙箱执行和编排器开销组成。串联的智能体会累加推理时间，互不依赖的工作应并行处理。
- **用量观测与预算控制**（14.3）：`/usage cost` 和 `openclaw gateway usage-cost` 查看成本，`openclaw status --usage` 只查看供应商配额。提前告警值应低于预算，已受理请求的费用可能使实际支出超预算。
- **部署预算模板**（14.4）：三档的月总预算示意为 $75、$1,500、$35,000，其中模型费用单独设上限。计入输出 Token 后，中等和企业规模的最大支出是模型。

### 14.5.2 读者自检

1. 当前会话的系统提示词、工具定义和引导文件各占多少 Token？用哪条命令查看？
2. 请求间隔与缓存保留时间是否匹配？哪些操作会使缓存失效？
3. 压缩和裁剪分别处理哪些内容？
4. 供应商或 LiteLLM 何时拒绝请求？收到告警前，实际支出有没有可能已超预算？
5. 备用模型的请求是否也受限额约束？

模型价格变化频繁，估算前请核对 [Anthropic](https://platform.claude.com/docs/en/about-claude/pricing) 与 [OpenAI](https://developers.openai.com/api/docs/pricing) 的官方定价页。

### 14.5.3 下一章预告

[第十五章](../15_troubleshooting_trees/README.md)介绍如何按层定位常见故障和高并发故障。

---

> [!NOTE]
> 发现错误或有改进建议？欢迎提交 [Issue](https://github.com/yeasy/openclaw_guide/issues) 或 [PR](https://github.com/yeasy/openclaw_guide/pulls)。
