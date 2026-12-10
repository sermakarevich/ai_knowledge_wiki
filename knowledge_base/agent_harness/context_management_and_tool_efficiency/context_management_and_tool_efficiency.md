# Context Management and Tool Efficiency

Part of [[../agent_harness|agent_harness]] — The context bottleneck and tool-use foundations: editable memory, attention for tools, and why scaffolding matters.

## Papers

- [[ContextLanguageModels/summary]] — Give the model its working memory as an editable text file and it decides what to keep and drop itself, beating fixed compaction rules on web, coding and optimization tasks.
- [[LettingModelsManageTheirOwnContextWhereWeStand/summary]] — Lets the model itself decide when and what to compact instead of fixed harness rules; survey of where context self-management stands.
- [[NvidiaContextMgmtCodesign/summary]] — Pointer only: NVIDIA on context-management co-design — compaction as part of model training rather than bolted on. Placeholder until the full paper is distilled.
- [[ToolAttentionIsAllYouNeed/summary]] — MCP middleware scoring tools by Intent–Schema Overlap, state-gating, and lazy-loading full schemas only for top-k; cuts per-turn tool tokens 95% (47.3k→2.4k) on a 120-tool simulated benchmark.
- [[ReinforcedAgent/summary]] — Reviewer agent evaluates provisional tool calls before execution, catching errors pre-execution; +5.5% BFCL irrelevance, +7.1% τ²-Bench; reasoning-model reviewers hit 3.1:1 benefit-to-harm ratio.
- [[ProactiveAgentTGLTrigger/summary]] — Replaces LLM-as-trigger with a lightweight temporal graph model; joint trigger + entity-routing head in one forward pass gives +16.7 mean F1 across 14 backbones at 11 ms/event, 4–83x faster than LLM triggers.
- [[BitterLessonOfToolCalling/summary]] — Programmatic tool calling (one Python script vs. per-call JSON) matches or beats native tool calling in 11/14 models on BFCL v4; advantage widens with chain length, fan-out, and context flooding, and tracks model generation, not vendor.
- [[TheHarnessProblem/summary]] — Harness-only edit-tool change lifts 15 LLMs ~15 points; Hashline content-hash line tags avoid verbatim reproduction and reject stale edits.

- [[Toolformer/summary]] — Teaches a 6.7B model to invoke five tools via self-supervised loss-filtered API insertion, beating same-size baselines and often far larger models on factual and math tasks.
