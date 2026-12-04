> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: Prompt caching - Claude Platform Docs

*Basis: the digest and wiki pages only. This is vendor documentation, so it describes the mechanism well and says little about how much you will really save.*

## Claims vs. evidence

- **"Significantly reduces processing time and costs."** The cost side is backed by the price table: reads cost 0.1x base input on most models, 0.05x on Opus 5.5 and 0.025x on Fable 5.1 and Mythos 5.1. The latency side is asserted but never measured. There are no benchmarks, no hit-rate figures and no time-to-first-token numbers.
- **"Writes cost only a small premium."** True for the 5-minute TTL (1.25x). By simple arithmetic, one read already pays it back: 1.25 + 0.1 = 1.35x, against 2.0x for two uncached calls. The 1-hour write (2x) needs about two reads to break even (2.1x against 3x for three uncached calls). The docs give the prices but never state this break-even, so the reader has to work it out.
- **"One breakpoint is usually enough."** Plausible given the lookback rule (20 blocks per breakpoint). The rule is explained mechanistically, but the docs offer no data on how often real agents exceed 20 blocks. Tool-heavy agents do so quickly, although consecutive `tool_use` or `tool_result` blocks count as one position, which softens it.
- **"Caching does not change output."** Stated flatly, with no supporting test. It is credible, since the cache holds computed prefix state, but it is a vendor assertion.
- **"Hits need 100% identical segments."** Consistent across pages, and the troubleshooting list backs it with concrete causes: timestamps, key-order randomization in Swift and Go, and toggled thinking or effort settings.
- **"Privacy holds."** Isolation is described clearly: a cryptographic hash key, per workspace or per organization depending on the platform. Nothing is said about retention beyond the TTL, or about how the hash is protected. It is a design description, not an audit.

## Genuinely new vs. repackaged

**Genuinely new or notable**
- **Automatic caching.** One top-level `cache_control` field moves the breakpoint forward as a conversation grows. This removes the main manual chore, though it uses one of the 4 slots.
- **Pre-warming with `max_tokens: 0`.** It writes the cache with no output and no billed output tokens. It replaces the old `max_tokens: 1` hack, but is rejected with streaming, extended thinking, structured outputs, forced tool choice and Batches.
- **Per-model read discounts.** The deeper discounts on the newest models (0.05x, 0.025x) change the economics noticeably.
- **1-hour hits are not deducted from rate limits.** This is easy to miss and useful at scale.
- **Cache diagnostics** that report which part of consecutive requests diverged.
- **The precise billing model** for mixed TTLs (positions A, B and C).

**Repackaged or well-known**
- "Put static content first, volatile content last" is standard prefix-cache advice.
- The use-case table (coding assistants, talk to documents, agentic tool use) is marketing-style framing.
- The beta-prefix removal is a migration note, not a feature.

## Weaknesses and blind spots

- **No quantified outcomes.** There is not one measured saving, hit rate or latency figure. Readers cannot judge whether a typical agent sees 30% or 80% savings.
- **Sharp edges are scattered.** Thinking-block behavior depends on the model family: Opus 4.5+ and Sonnet 4.6+ keep thinking blocks, while older Opus/Sonnet and all Haiku strip them and invalidate the cache. Toggles such as tool definitions, images, thinking and effort each invalidate different parts. A single table would help.
- **Silent failure.** Prompts under the minimum (512 to 4,096 tokens by model) are just not cached, and no error is returned. An ineligible last block is silently skipped. You find out only by reading `usage`.
- **TTL timing trap.** The lifetime is counted from the *start* of the request, so long streamed responses eat the window. This is easy to miss in practice.
- **Batches are best-effort.** Concurrent, out-of-order processing means hits are not guaranteed. The suggested workaround (one warm-up request, then the rest) adds orchestration and waiting.
- **No guidance on tradeoffs.** The docs do not say when caching is not worth it: low-reuse prompts, 1-hour TTLs for rarely re-read content, or write premiums on churning prefixes.
- **Pricing table has gaps in logic.** Opus 5.5 hits ($0.20) cost the same as Sonnet 5.5 hits, and Fable 5 hits ($1) are 4x Fable 5.1 hits ($0.25). Readers can easily pick the wrong model assumption when estimating.
- **Vendor source.** Nothing here compares against other providers' caching or against alternatives such as context trimming.

## Applicability

The mechanism applies directly to any workload that resends a large, stable prefix: tools, system prompt, documents and a growing conversation. It does not help one-shot calls with unique prompts.

**Relevance to my work**
- **AI/ML engineering**
  - Log the three `usage` fields on every call and track a hit rate (`cache_read` divided by total input). Treat a falling rate as a bug signal.
  - Keep model, thinking and effort settings fixed within a session, and check that eval harnesses do not reorder tool JSON keys.
  - Use the pre-warm and 1-hour TTL for batch evals that share one long rubric prefix.
- **Agentic systems**
  - Multi-call tool loops are the best case: the tools, system prompt and earlier turns are re-read at 0.1x or less each step.
  - Do not put timestamps, IDs or per-request context before the breakpoint, and do not change the tool list mid-session, because that invalidates everything.
  - Sub-agents that wake up after more than 5 minutes should use the 1-hour TTL. Pre-warm when a user is about to act.
  - Watch for the thinking-block rules when picking a model for long runs.
- **Elisity data platform**
  - Analyst-style assistants over the data lake (for example Athena schema descriptions plus few-shot SQL examples) can cache the schema and examples as one stable prefix, and put the user question after the breakpoint.
  - Large offline jobs (classification, enrichment) fit the Batches pattern: one warm-up request with the 1-hour cache, then the batch.
  - Check workspace-level isolation if several teams share one organization: caches are per workspace on the Claude API but per organization on Bedrock and Google Cloud.

## What this changes

- Cost estimates for agents should use the read price (not the input price) for the stable prefix, and model the 1.25x write premium separately.
- Default to automatic caching for chats and agents, with explicit breakpoints only where sections change at different rates.
- Add a hit-rate metric and a minimum-prefix-length check to monitoring, since failure is silent.
- Prefer the 1-hour TTL for rarely-triggered agents, and `max_tokens: 0` pre-warming over the old `max_tokens: 1` trick.
- Treat prompt layout (static first, volatile last) as a design rule for new prompts, not a later optimization.

## Verdict

A clear, accurate and practical reference for the mechanism, pricing and pitfalls, but it is documentation, not evidence: savings, latency gains and hit rates are left for you to measure. For agentic and batch workloads with large stable prefixes the payoff is large and the cost of trying is small, because it is a field or two per request plus metrics you can read from `usage`. The first step is to measure the hit rate on a real workload and compare it with the price table.

**adopt**
