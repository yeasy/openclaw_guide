# Chapter 6 Sessions, Context, and Memory

OpenClaw can already answer a single question. Now consider a user who asks it to analyze a spreadsheet, then says, “Yes, apply that filter,” followed by “Send the results to my manager.” Three mechanisms keep the conversation on track.

- **Sessions** track the participants and keep Zhang’s conversation separate from Li’s.
- **Context** supplies relevant details from earlier turns, such as spreadsheet contents and user preferences.
- **Memory** retains facts across sessions, such as “Zhang prefers to sort by price” or “Our company uses Slack instead of Teams.”

A production deployment raises several questions.

- Should you isolate independent tasks for the same user in separate sessions or combine them in one large session?
- Do you still need to keep conversation history from a month ago? If so, could the cost spiral out of control?
- With a context window of only 200k tokens, how do you prioritize information to keep the model informed without exceeding the budget?

**Sessions determine where state belongs, context fits information into a token budget, and memory preserves facts and preferences across sessions.** Together, they determine how easily operators can observe, reproduce, and maintain system behavior.

## Chapter Overview

- **[6.1 The Session Model and State Persistence](6.1_sessions.md)** covers session identifiers, lifecycles, and the boundaries of persistence.
- **[6.2 Building Context and Budgeting the Context Window](6.2_context_building.md)** explains how to inject context in layers, set priorities, and allocate the budget.
- **[6.3 How Memory Works: Writing, Retrieval, and Invalidation](6.3_memory_mechanism.md)** explains how the primary Markdown store works with the retrieval backend.
- **[6.4 Compaction and Pruning: Strategies for Condensing and Discarding Content](6.4_compaction_pruning.md)** covers long-session management, including the full set of parameters, triggers, and trade-offs for pruning and compaction.
- **[6.5 Chapter Summary](summary.md)** presents key takeaways, an end-to-end example, and a self-assessment.

## Learning Objectives

After reading this chapter, you will be able to:
1. **Design sessions**. Choose appropriate session isolation and identification strategies for different scenarios.
2. **Organize context**. Inject information in layers by priority to maintain a high signal-to-noise ratio within the token budget.
3. **Build memory**. Design a long-term memory mechanism that lets agents retain important information and retrieve it reliably.
4. **Manage growth**. Use pruning and compaction to keep long-running sessions efficient and replayable.
