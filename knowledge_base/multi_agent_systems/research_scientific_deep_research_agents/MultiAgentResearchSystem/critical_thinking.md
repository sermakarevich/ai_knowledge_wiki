> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: How we built our multi-agent research system \ Anthropic

## Claims vs. evidence

- Claim: orchestrator-worker with parallel subagents beats single agents (+90.2% on internal eval). Evidence: one internal benchmark plus an S&P 500 board-member anecdote; no public dataset, baseline prompt budget, or error bars given.
- Claim: token usage (80%), tool calls, and model choice explain 95% of BrowseComp variance. Evidence: correlational decomposition only; it shows spending more wins, not that orchestration itself is efficient.
- Claim: parallelization cuts research time up to 90%. Evidence: plausible for breadth-first fan-out (3–5 subagents, 3+ tools each), but best-case framing — no median, tail-latency, or sync-wait cost reported.
- Claim: prompt engineering is the primary lever. Evidence: strong — concrete before/after cases (50 subagents for simple queries, duplicated semiconductor searches, 30% to 80% success from a tweak, 40% faster after tool-description rewrite).
- Claim: production formula (durable execution, tracing, rainbow deploys) yields reliability at scale. Evidence: operational testimony plus user anecdotes (days of work saved), not SLOs, incident rates, or cost-per-task curves.
- Claim: CitationAgent ensures attribution. Evidence: pipeline placement described (research loop exit → citation pass), but no precision/recall on claim-to-source linkage.
- Claim: model upgrade beats budget doubling (Sonnet 4 vs. 2× Sonnet 3.7 tokens). Evidence: strongest efficiency signal in the piece, though single comparison without ablations.

## Genuinely new vs. repackaged

- Genuinely new: quantified operating rules at scale — effort tiers (1 agent / 3–10 calls; 2–4 subagents / 10–15 calls; 10+ for deep research), single-call LLM judge scoring 0.0–1.0 plus pass-fail, memory-persisted plans past 200K tokens, filesystem artifacts with lightweight references to avoid telephone loss.
- Repackaged: orchestrator-worker fan-out, compression-as-search, start-wide-then-narrow, and outcome-not-steps evaluation are established patterns; the contribution is candid failure detail, not the pattern itself.
- Useful reframing: compression via separate context windows plus separation of concerns (tools, prompts, trajectories) as the mechanism that reduces path dependency on open-ended tasks.
- Honest boundary, rarely stated: poor fit where shared context or tight dependencies dominate — most coding — which cuts against generic multi-agent hype.
- Genuinely operational: think-like-your-agent simulations in Console, interleaved thinking after tool results, extended thinking for lead planning, and agents rewriting their own tool descriptions.
- Repackaged but well-evidenced: guardrails against spiraling (endless hunts for nonexistent sources, excessive inter-agent updates) and fast iteration loops with observability.

## Weaknesses and blind spots

- Evaluation opacity: internal eval and BrowseComp are summarized, not reproducible; LLM-judge alignment, human-adjudication rate, and hallucination/citation-precision rates are missing.
- Cost analysis is thin: ~4× single-agent and ~15× chat token multiples with no dollars, latency distributions, cache-hit effects, or model-mix (Opus lead + Sonnet workers) trade-off curve.
- Coordination remains primitive: synchronous subagent batches block steering; no result on async, subagent-to-subagent messaging, or conflict resolution when findings disagree.
- Source quality and safety gaps: SEO-farm vs. academic-PDF bias is noted but fixed only by heuristics; no treatment of adversarial content, paywalls, stale data, or citation fabrication under paraphrase.
- Statefulness hand-waving: resume-from-checkpoint and rainbow deploys are named, not specified — no checkpoint schema, idempotency, tool-transaction semantics, or version-skew policy.
- Privacy claim is unsubstantiated: decision-pattern monitoring without content inspection is asserted without a mechanism or audit path.
- Non-determinism underplayed: identical prompts diverge across runs, so minor prompt edits cascade unpredictably; rainbow deploys mitigate breakage but do not make behavior versionable or diffable.
- Missing comparisons: no head-to-head against well-tuned single agent with equal token/tool budget, retrieval baselines, or human-expert time-to-answer baselines.
- Long-horizon memory fragility: plan persistence and summarization past truncation are described, yet no data on drift, contradiction, or citation decay over hundreds of turns.

## Applicability

- Use when: high-value, breadth-first, over-context-window tasks with parallelizable branches and many heterogeneous tools; dynamic multi-step search beats static RAG.
- Avoid when: tight coupling, shared mutable state, real-time coordination, or cost-sensitive low-value queries; default to single agent with strict call budgets.
- Transferable tactics: delegate with objective plus output format plus tool/source guidance plus boundaries; small-sample (~20 queries) outcome evals first; heuristics over rigid rules; plan-in-memory plus fresh-subagent handoffs for long horizons.
- **Relevance to my work**
  - AI/ML engineering: adopt effort-tiered fan-out and single-call judge rubrics (accuracy, citation, completeness, source quality, efficiency) to gate prompt changes.
  - Agentic systems: copy durable execution (checkpoints, retries, adapt-on-tool-failure), full tracing, filesystem artifact handoffs, and rainbow deploys for stateful long runs.
  - Elisity data platform: apply only to high-value breadth scans (posture, policy, asset inventory synthesis) with bounded subagents; keep enforcement and remediation single-agent with checkpointed state.
- Routing rule to borrow: triage by value × parallelizability × context overflow; everything else stays single-agent with a call cap.
- Eval harness to borrow: fixed ~20-query regression set per domain, judge rubric weighted toward citation accuracy and source quality, human spot-checks on tail queries.

## What this changes

- Shifts the default for open-ended research from bigger context or static RAG to budgeted parallel compression: plan once, fan out, condense, synthesize, cite.
- Makes token/tool/model budgets first-class design variables rather than afterthoughts — performance is bought, so route by query value.
- Moves eval left: ~20 real queries plus a cheap judge catch large effects early; reserve humans for bias, hallucination, and source-quality edge cases.
- Reframes production work as state management (durability, tracing, progressive delivery), not model swapping — the last mile is most of the journey.
- Defers async orchestration until models sustain longer tasks; until then, accept sync simplicity and design around its steering bottleneck.

## Verdict

- Strong field report with unusually specific failure modes and heuristics, weakened by non-reproducible evals and missing cost/reliability numbers.
- Do not generalize to coding or tightly coupled workflows where the authors themselves warn against it.
- Best read as an operations manual for parallel research agents, not a proof that multi-agent always wins.
- **trial** — pilot budgeted orchestrator-worker fan-out with outcome evals and durability guardrails on high-value breadth tasks; hold **watch** on async coordination.
