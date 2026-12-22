## 2.5 本章小结

**只有在 Dashboard 中收到模型的正常回复，安装才算完成；命令可用、服务在运行、体检通过都不能替代这一步。**

### 2.5.1 要点回顾

- **系统要求**：Node 24.16+ 或 26.1+，推荐已打安全补丁的 Node 26；运行所需内存不高，但本地构建 Docker 镜像至少需要 6 GB。
- **安装**：首次安装用一键脚本；测试与生产环境固定到明确版本。升级前创建并校验备份，因为降级软件包不会撤销数据迁移。
- **向导**：不带参数的 `openclaw onboard` 是引导式流程，`--install-daemon` 或 `--classic` 进入完整向导。首次配置先跳过渠道、搜索和技能。
- **验收**：看 `coreReady` 而不是 `ok`，再用一次真实对话确认模型可用。

### 2.5.2 读者自检

- 能否说明当前使用的是哪个 Node、哪个 npm 全局目录，Gateway 服务用的是否是同一个 Node？
- 供应商凭据是否放在 `~/.openclaw/.env` 或密码管理器中，而不是脚本或当前目录的 `.env`？
- 关闭终端后，Gateway 是否仍在运行？如果没有，应执行哪两条命令？
- 是否记录了版本号，并有一份校验过、保存在状态目录之外的备份？

### 2.5.3 下一章预告

[第三章](../03_minimal_loop/README.md)在 Dashboard 中完成首轮对话，并配置智能体的初始指令与群聊策略。

---

> [!NOTE]
> 发现错误或有改进建议？欢迎提交 [Issue](https://github.com/yeasy/openclaw_guide/issues) 或 [PR](https://github.com/yeasy/openclaw_guide/pulls)。
