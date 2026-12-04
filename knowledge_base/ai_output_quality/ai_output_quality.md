# AI Output Quality

What decides whether an AI agent's output is correct and follows its instructions: task shape, context contents, instruction writing, grounding in supplied text, external verification, and model settings, with measured effects and how to pull each lever.

## Papers
- [[ClaudeCodeContextWindow/summary]] — Claude Code holds instructions, files and replies in one limited context window; compaction summarizes history, re-injecting some items, so you can steer it with compact, clear and subagents.
- [[ContextLengthHurtsPerformance/summary]] — Even with perfect retrieval, longer inputs cut LLM accuracy 14–85%; reciting evidence first, then solving in a short fresh prompt recovers much of it.
- [[TauBench/summary]] — Even the best model (gpt-4o) completes under half of simulated customer-service tasks, and succeeds on all eight repeats in only about a quarter of retail cases.
- [[ReduceHallucinations/summary]] — Anthropic's guide to fewer made-up answers: allow "I don't know", ground in exact quotes, and require a citation per claim.

## Articles
- [[media/2026-10-06-ai-output-quality/article]] — "How to make an AI agent do what you asked: the levers that decide output quality and adherence" (2026-10-06): six levers with published numbers and a four-condition measurement protocol.
- [[media/2026-10-22-testing-outcomes/article]] — "AI made building cheap. Checking still costs what it always did" (2026-10-22): why an AI output cannot be judged by reading, searching or asking the model, and what the smallest expert-keyed check looks like.
