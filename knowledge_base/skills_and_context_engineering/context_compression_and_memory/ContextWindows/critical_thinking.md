> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: Context windows - Claude Platform Docs

This is a vendor reference page, not a research paper. It describes how Claude's context window works and which knobs exist. Judged as documentation it is clear and precise. Judged as a source of evidence it is thin, because most claims are stated without numbers or tests.

## Claims vs. evidence

| Claim | Evidence given | Assessment |
|---|---|---|
| "As token count grows, accuracy and recall degrade (context rot)" | None on the page: no benchmark, no curve, no model-by-model figure | Widely supported elsewhere, but here it is asserted only. The page gives no way to know how much it degrades at 200k vs 1M |
| 1M tokens is the default for many models at standard pricing, no beta header | A model table | Checkable fact. Strong as documentation, but it says nothing about quality at 1M |
| Server-side compaction is "the primary strategy" for long conversations | None. It is also marked beta | A product recommendation, not a measured result. No numbers on what compaction loses |
| Thinking blocks must be returned unmodified with signature | Described as an API rule, with an error if broken | Reliable: it is enforced by the API, so it can be tested |
| Context awareness injects budget tags for some models | Concrete tag examples | Verifiable, and it makes the mechanism easy to understand |
| Overflow: 400 error, or a clean stop reason on 4.5+ | Stated behavior and a stop reason name | Reliable and testable |

Pattern: the mechanical claims (what counts, what errors) are solid because the API enforces them. The advisory claims (context rot, compaction as primary strategy) have no evidence on the page.

## Genuinely new vs. repackaged

**Repackaged**
- "Working memory", rolling first-in-first-out, and context rot are well-known ideas. Context rot is the same story as "lost in the middle" and the "dumb zone" in agent practice.
- Prompt caching changing price but not window use is a clarification, not news.

**Genuinely useful or new**
- A single place that lists everything that counts: tool definitions, cache reads and writes, thinking, images.
- The thinking-block rules per model family (keep vs strip) and the tool-use turn table. This is hard to infer elsewhere.
- Context awareness differences: Sonnet 5 and 4.6 get injected budgets, while Opus 4.7+, Sonnet 5.5, Fable and Mythos do not and use task budgets. This is a surprising split that can break assumptions when you switch models.
- The `model_context_window_exceeded` stop reason, which turns overflow from a crash into a handled case.

## Weaknesses and blind spots

- **No quality-vs-length data.** The page admits context rot but gives no measure. A 1M window is advertised next to a warning with no size attached, so readers cannot choose a working limit.
- **Vendor framing.** Compaction and context editing are Anthropic features, one is in beta. Alternatives (retrieval, subagents with fresh context, external notes, plain truncation) are not compared.
- **Compaction risks are not discussed.** Summaries lose detail and can drop constraints. There is no guidance on testing what survived.
- **Cost is mostly missing.** "Standard pricing" for 1M hides the fact that a long prompt costs more per turn because the whole history is re-sent. Caching is mentioned but no worked cost example is given.
- **Fast-moving model list.** The long list of model names will go stale. The page is a snapshot.
- **Security and privacy are absent.** Tool results fill the window and can carry injected instructions, and clearing or compaction changes what the model sees. Neither is mentioned.
- **No guidance on measuring.** It says use token counting, but gives no suggested budget (for example, stay under some percent of the window).

## Applicability

Useful as a checklist when building anything that calls the Claude API in a loop. It does not tell you what to do, only what exists.

**Relevance to my work**
- **AI/ML engineering**
  - Use token counting and the `usage` fields (including cache fields) as standard logging in every pipeline. Treat context size as a metric next to latency and cost.
  - Check model choice against the context-awareness split before swapping models in a prompt that relies on seeing a budget.
  - Test long-context quality on our own tasks rather than trust the 1M number.
- **Agentic systems**
  - Handle `model_context_window_exceeded` as a normal stop, not an error, in agent loops.
  - Extended thinking with tools: always pass the full thinking block back during a tool cycle, or the call fails.
  - Tool definitions and tool results are the biggest hidden consumers; lazy tool loading and tool-result clearing apply directly.
  - Prefer fresh-context loops and subagents for long jobs, with compaction as a fallback.
- **Elisity data platform**
  - Athena query results and data lake schemas can be very large. Return summaries or limited rows to the model, not raw result sets.
  - Long investigations (many queries, many tables) are exactly where context rot and tool-result clearing matter. Log token use per investigation.
  - Network and device data may be sensitive; compaction summaries are stored text in the conversation, so keep that in mind for data handling.

## What this changes

- Stop treating the window size as the budget. Set a lower practical working limit and verify it with our own evals.
- Add a context-usage line (input, cached, output, thinking) to agent run logs.
- Review any agent that relies on model-injected token tags: it will behave differently on Sonnet 5.5 or Opus 4.7+.
- Try tool-result clearing before compaction, since it is simpler and loses less.
- Add overflow handling for the new stop reason.

## Verdict

A solid, accurate reference for the mechanics of the Claude context window, with real value in the details on thinking blocks, token counting and model differences. It is weak on evidence for its advice and silent on trade-offs, cost and security. Read it once, keep it as a checklist, and run our own tests before relying on compaction or very long contexts.

**trial**
