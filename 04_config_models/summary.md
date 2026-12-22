## 4.5 本章小结

**模型能调用只是起点；能说清每项配置从哪里生效，并亲自演练过故障转移，模型接入才算可靠。**

### 4.5.1 要点回顾

- 配置：先确认写对了作用域，再查优先级。端口以命令行参数为先，Gateway 令牌却以配置文件为先，不能一概而论。
- 接入：使用供应商插件的默认设置时，不需要写 `models.providers`。已保存的认证档案优先于环境变量，轮换密钥要更新档案。
- 选型：用固定用例比较质量、成本、延迟和可靠性，备用模型也要通过同一组用例。
- 故障转移：先重试，再轮换档案，最后回退到其他模型。智能体有自己的主模型却没有写 `fallbacks` 时，不会回退。

### 4.5.2 最小闭环（可复制）

按 [4.4.2](4.4_failover.md) 配置一个主模型和一个其他供应商的备用模型，再用下面的命令验收：

```bash
openclaw config validate
openclaw models status --check
openclaw gateway call models.probe --json --timeout 60000 --params '{"agentId":"main","provider":"openai"}'
openclaw gateway call models.probe --json --timeout 60000 --params '{"agentId":"main","provider":"anthropic"}'
```

两次探测的 `status` 都为 `ok` 后，再按 [4.4.5](4.4_failover.md) 演练一次回退。

### 4.5.3 读者自检

- 能否用路径、内容、日志和行为四类证据，说明某个配置字段的最终生效值？
- 出现 401、429、超时或 5xx 时，OpenClaw 分别会怎样处理？
- 哪些情况下，配置了默认回退链也不会回退？

### 4.5.4 下一章预告

[第五章](../05_tools_skills/README.md)介绍工具系统、技能与插件，说明怎样让智能体执行操作，并把权限限制在必要范围内。

---

> [!NOTE]
> 发现错误或有改进建议？欢迎提交 [Issue](https://github.com/yeasy/openclaw_guide/issues) 或 [PR](https://github.com/yeasy/openclaw_guide/pulls)。
