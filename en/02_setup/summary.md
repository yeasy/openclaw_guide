## 2.5 Chapter Summary

**Installation is complete only when the model replies normally in the Dashboard. A working command, a running service, and clean diagnostics are no substitute.**

### 2.5.1 Key Takeaways

- **System requirements**: Node 24.16+ or 26.1+, preferably a security-patched Node 26. OpenClaw needs little memory to run, but building the Docker image locally takes at least 6 GB.
- **Installation**: Use the official script the first time, and pin a specific version in testing and production. Create and verify a backup before upgrading, because downgrading the package does not undo data migrations.
- **Wizard**: `openclaw onboard` without options is the guided flow. `--install-daemon` or `--classic` opens the full wizard. Skip channels, search, and skills the first time.
- **Verification**: Check `coreReady`, not `ok`. Then confirm the model with a real conversation.

### 2.5.2 Self-Check

- [ ] Can you say which Node and which global npm directory you are using, and whether the Gateway service uses the same Node?
- [ ] Are provider credentials in `~/.openclaw/.env` or a password manager rather than in scripts or a `.env` file in the current directory?
- [ ] Does the Gateway keep running after you close the terminal? If not, which two commands fix that?
- [ ] Have you recorded the version number, and do you have a verified backup outside the state directory?

### 2.5.3 Coming Up Next

[Chapter 3](../03_minimal_loop/README.md) runs a first conversation in the Dashboard and configures initial agent instructions and group chat policies.

---

> **Found an error or have a suggestion?** Open an [issue](https://github.com/yeasy/openclaw_guide/issues) or submit a [pull request](https://github.com/yeasy/openclaw_guide/pulls).
