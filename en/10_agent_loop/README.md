# Chapter 10 Inside the Agent Loop Runtime

After the Gateway accepts a message, the message still has to wait its turn, become part of a prompt, and pass through the model and tools before a reply reaches the channel. This chapter follows that path. It explains what OpenClaw does at each step, which limits apply by default, and what happens when something fails.

By the end of the chapter, you should be able to use logs and audit records to tell where a run failed, and whether OpenClaw will retry, switch models, or stop.

## Chapter Overview

- **[10.1 Request Flow and Troubleshooting by Layer](10.1_request_lifecycle.md)**: Follow a message from end to end, then troubleshoot by entry, control, execution, and capability layer.
- **[10.2 The Built-in Runtime and Embedded Integration](10.2_pi_framework.md)**: See how the built-in runtime relates to the Pi project and how a run starts, executes, and ends.
- **[10.3 Entry Points, Queuing, and Concurrency Control](10.3_entry_queue.md)**: Learn about inbound deduplication, serial execution within a session, concurrency limits, and the four queue modes.
- **[10.4 Prompt Assembly and Structured Defenses Against Injection](10.4_prompt_assembly.md)**: See what the model actually receives, what happens when it exceeds the context window, and how external content is marked.
- **[10.5 Executing Tools and Feeding Results Back into the Loop](10.5_tool_execution.md)**: Learn which checks a tool call passes, how repeated calls are handled, and how long a result can be.
- **[10.6 Streaming Output, Retries, and Early Termination](10.6_streaming_retry.md)**: Learn about chunked delivery, retry defaults for channels and models, failover, and stopping a run.
- **[10.7 Chapter Summary](summary.md)**: Review the key takeaways and check your understanding.
