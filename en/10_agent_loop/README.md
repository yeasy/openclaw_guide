# Chapter 10 Inside the Agent Loop Runtime

To diagnose failures and improve performance, trace a request through the agent loop. This chapter follows it from entry through context assembly and tool scheduling to the streamed response.

**OpenClaw embeds the execution core of the π (pi) runtime in its own process.** It adds channel adapters, tool policies, and separate queue lanes to support enterprise workflows.

## Learning Objectives

This chapter covers the core mechanisms behind queue management, prompt engineering, tool scheduling, and streaming output.

- **[10.1 Request Flow and Troubleshooting by Layer](10.1_request_lifecycle.md)**: Trace the full lifecycle of a message and learn to troubleshoot from the outside in.
- **[10.2 The π Runtime and Embedded Integration](10.2_pi_framework.md)**: Learn how OpenClaw implements an event-driven inference loop by embedding a runtime based on pi's design.
- **[10.3 Entry Points, Queuing, and Concurrency Control](10.3_entry_queue.md)**: Understand how the Command Queue, written entirely in TypeScript, separates work into queue lanes.
- **[10.4 Prompt Assembly and Structured Defenses Against Injection](10.4_prompt_assembly.md)**: Learn how OpenClaw assembles structured prompts and trims them to fit a token budget.
- **[10.5 Executing Tools and Feeding Results Back into the Loop](10.5_tool_execution.md)**: Examine policy filtering, hook interception, and result trimming for tool calls.
- **[10.6 Streaming Output, Retries, and Early Termination](10.6_streaming_retry.md)**: Get an overview of how the Block Chunker splits output, how bounded retries work, and how the runtime handles model failover.
- **[10.7 Chapter Summary](summary.md)**: Review the core runtime mechanisms and see how they relate to the upcoming chapters on reliability and security.

## Reading Suggestions

Compare this design with familiar middleware architectures. To see why agent state needs careful management, run a minimal example locally with structured logging enabled and follow one request.
