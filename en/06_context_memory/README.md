# Chapter 6 Sessions, Context, and Memory

A real conversation is a series of exchanges. A user asks OpenClaw to analyze a spreadsheet, then says, “Filter it by this condition,” and then, “Send the results to my manager.” To handle the second and third requests correctly, the system needs three mechanisms:

- **Sessions** decide where state belongs: which messages share a history and which must be kept apart.
- **Context** decides what the model sees in this turn: rules, history, and tool results arranged within a limited token budget.
- **Memory** decides which facts outlast a session: they are written to disk and retrieved when needed.

Each fails in its own way when misconfigured. Session keys that are too broad leak one conversation into another. Oversized context raises cost and buries key information. Uncontrolled memory writes keep bringing back outdated conclusions.

## Chapter Overview

- **[6.1 The Session Model and State Persistence](6.1_sessions.md)**: How session keys are formed, when sessions reset, and where state is stored.
- **[6.2 Building Context and Budgeting the Context Window](6.2_context_building.md)**: What makes up the context, what limits apply, and how to check actual usage.
- **[6.3 How Memory Works: Writing, Retrieval, and Invalidation](6.3_memory_mechanism.md)**: What each memory file is for, how retrieval ranks results, and how to clean up outdated content.
- **[6.4 Compaction and Pruning: Strategies for Condensing and Discarding Content](6.4_compaction_pruning.md)**: When long sessions prune tool results, when they compact history, and the default values involved.
- **[6.5 Chapter Summary](summary.md)**: Conclusions, an end-to-end example, and a self-assessment.

## Learning Objectives

After reading this chapter, you should be able to:

1. Explain which session a message goes to, and choose a suitable isolation level for multiple users.
2. Decide whether a piece of information belongs in a bootstrap file, a skill, or memory.
3. When an agent “forgets” something, tell whether the cause is a session reset, pruning, compaction, or a memory miss.
