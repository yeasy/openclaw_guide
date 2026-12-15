## 3.5 Chapter Summary

Testing locally first isolates the request path from external channel behavior. Repeat the same tests after changing the configuration so that you can trace any new failures.

### 3.5.1 Key Design Principles

Use the same sequence when extending the system.

- Establish a baseline first. Verify a fixed set of test cases in the Dashboard’s Control UI Chat before adding channels and capabilities. Introducing too many variables at once makes problems hard to reproduce.
- Treat instructions as a contract. Write initial instructions as verifiable requirements covering goals, boundaries, and output structure. Review the logs to verify that the instructions take effect.
- Device approval is the first line of defense. It controls local access. Understanding how it works lays the groundwork for channel-level security policies.
- Diagnose problems in order. Start with `doctor` (processes and gateway), then run `channels status --probe` (channels), followed by `models status` / `--probe` (models), and finally `logs` (logs). Changing prompts first can mask the root cause.

### 3.5.2 Self-Check

Before moving on to the next chapter, check the following:

- Can you verify the three minimal test cases from Section 3.1 (end-to-end health, minimal interaction, and streaming output) and locate the corresponding requests and responses in `logs --json`?
- Can you complete the approval process when a new device accesses the Dashboard? Can you explain how approval affects the scope of access?
- When the agent fails to respond or a message fails to trigger it, can you quickly locate the problem by checking the four layers in order (processes → channels → models → logs)?

### 3.5.3 What Comes Next

[Chapter 4](../04_config_models/README.md) covers configuration, model selection, and failover testing. [Chapter 5](../05_tools_skills/README.md) introduces tool permissions, [Chapter 6](../06_context_memory/README.md) covers memory and session isolation, and [Chapter 7](../07_multi_agent/README.md) explains access across channels and coordination among agents.
