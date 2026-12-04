> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]
# Expert Analysis: Letting Models Manage Their Own Context: Where We Stand
## Claims vs. evidence
- Headline win is real but narrow.
  GPT-6.1 Sol rises 21% to 56% at 32K on OfficeQA Pro v2,
  yet DeepSeek V4 Pro improves less and Opus trails the harness
  baseline until budgets grow large enough that strategies converge.
- Tight-budget concentration is well supported.
  Gains are strongest where history must be managed repeatedly
  and shrink as budgets sweep 8K to 512K,
  corroborating Shao et al., Fan et al., and Kontonis et al.
- Token savings are model-specific, not general.
  Kimi K3 at 32K uses 36M vs. 62M cumulative input tokens,
  41% fewer, at 43% vs. 41% score;
  at 64K it uses about 11% fewer at 57% vs. 52%.
  GPT shows no comparable saving.
- Shorter context is not automatically cheaper.
  Standard prefix caching reuses only up to the first prompt change,
  so the summary plus everything after the edit needs fresh computation.
  Token counts alone therefore mislead.
- Suffix KV reuse saves prefill only within its sandbox.
  Qwen3.6-27B at 32K in SGLang saves 15.1% and 12.6% on OfficeQA Pro,
  5.6% and 5.3% on MLE-bench Lite, 4.3% and 1.0% on DeepSWE,
  with reward deltas near zero — but the metric is prefill compute,
  not end-to-end latency or cost.
- Large-suffix mechanism is directly evidenced.
  OfficeQA Pro saves most because the surviving suffix averages
  about 10K tokens, roughly 60% of the prompt,
  since retrieved long documents remain in context.
- Model differences in API comfort are stark and quantified.
  Adoption is 42–53% of tasks for GPT, Kimi, DeepSeek vs. 4% for Opus.
  Median shrink is 3.7x GPT vs. 2.1x Kimi, 1.8x DeepSeek, 1.5x Opus.
  Re-retrieval after compaction is 19% GPT vs. 7% Kimi,
  3% DeepSeek, 14% noisy Opus.
- Timing scaffolding drives behavior.
  With the 85% instruction most models wait near 85%.
  Without it, Kimi median first compaction falls 84% to 29% at 128K,
  DeepSeek 83% to 40% at 256K,
  Opus flips from almost never to regular early compaction at 16% median.
  Uninstructed Kimi and DeepSeek score about 8 points below harness baseline at 128K+.
## Genuinely new vs. repackaged
- New: budget-as-lens experimental design.
  Each budget is a hard request-size limit with oldest-event fallback
  and three failures counted as wrong answer,
  so shrinking the budget raises context pressure
  and simulates much longer tasks.
- New: behavioral instrumentation of identical API use.
  Adoption rate, compression factor
  (deciding-request tokens divided by next-request tokens),
  re-retrieval lower bound via `self.events[...]`,
  first-warning resolution paths, and timing with/without instruction
  together quantify what "comfortable with the API" means.
- New in scope, not mechanism: suffix-reuse prototype tied to compaction edits.
  It separates prefix-reused from recomputed regions
  and reports per-benchmark prefill plus reward delta.
  The report cites SideQuest, Context Language Models suffix reuse,
  Cache Engineering for Agents, Mainplane, and Codex history/new-context mode
  rather than claiming isolation.
- Repackaged: context-rot diagnosis and lossy-harness critique.
  NOOA `events.collapse` with archive-by-tag restates keep/summarize/retrieve
  with cleaner plumbing: 80% harness trigger keeping instructions plus 10 recent
  events vs. 85% model guidance plus live indicator and warning.
- Repackaged: "context anxiety" framing.
  Early compaction follows Igbinedion et al. on misjudged token budgets.
  Kimi RL-penalty-for-long-rollouts and GPT-training conjectures are plausible
  but admitted as unknown in origin and transfer to NOOA.
## Weaknesses and blind spots
- Small-n significance warning comes from the authors themselves.
  OfficeQA Pro v2 has 90 questions, MLE-bench Lite 22 competitions,
  so small strategy or model gaps may not be significant.
  Replicate min–max bars and equal-weight means do not fix this.
- Benchmark asymmetry limits generalization.
  MLE-bench Lite effects are much smaller and limited to tightest budgets,
  attributed to needing far less context —
  which undercuts porting document-research wins to code/ML-experiment agents.
- Systems evidence is single-model and partial.
  One open model in one engine, described as an approximation
  to full recomputation, with no proof that aggressive
  or anxious compactors preserve a large reusable suffix.
- Prompt fragility is load-bearing.
  Opus at 64K mostly acknowledges the first warning and returns an answer
  instead of continuing, while GPT reads docs 69%, DeepSeek inspects history 46%,
  and Kimi compacts straight away 49%.
  Wins depend on scaffolding, not autonomous judgment alone.
- Missing failure accounting.
  No accounting for summary-quality failures, archive-retrieval overhead,
  or the risk gap between aggressive 3.7x GPT shrinks
  and conservative 1.5x Opus shrinks.
- No training intervention is tested.
  "Auto-compacting harness experience does not teach when/what to keep"
  motivates future training work, but the report tests prompting plus API,
  not training.
## Applicability
- Build model-driven compaction where retrieved evidence must survive long loops:
  document QA, support triage, multi-hop retrieval.
  Avoid it where working state is small or budgets are generous
  and strategies converge.
- Ship the full signal bundle, not just the API:
  live usage indicator plus 85%-style trigger plus approaching-limit warning.
  Dropping timing guidance invites Kimi/DeepSeek/Opus early-compaction waste.
- Measure before claiming victory.
  Track adoption, compression factor, re-retrieval rate,
  and first-compaction timing; GPT-style high-shrink plus high-re-retrieval
  is healthy, low-adoption plus early wrap-up means fix prompts
  or fall back to harness-driven.
- Discount suffix-reuse savings until replicated locally.
  Document-heavy 15% prefill with 60% surviving suffix
  does not predict code-edit traces with small suffixes
  at DeepSWE 1.0–4.3%.
- **Relevance to my work**
  - AI/ML engineering: adopt cumulative-input-per-run accounting
    with 95% trace-coverage filtering and score-vs-tokens plots
    to test whether a compactor pushes the accuracy-efficiency frontier
    or merely shortens prompts while invalidating cache.
  - Agentic systems: trial `collapse` with archived-by-tag retrieval
    in long-horizon agents, but retain harness-driven fallback
    (80% trigger, keep instructions plus 10 recent events)
    for models that rarely self-compact or exit under pressure.
  - Elisity data platform: watch harness-to-engine co-design
    (preserve reusable computation, release unneeded KV entries)
    for retrieval-heavy pipelines where long documents dominate prompts;
    OfficeQA 10K-token suffix is the closest analogue,
    while MLE-bench and DeepSWE warn against uniform infra savings.
## What this changes
- Default shifts from "harness owns compaction" to "model proposes, harness enforces".
  Expose inspectable history, collapse primitive, retrievable archives,
  and pressure signal, then enforce a hard limit with deterministic fallback.
- Prompt scaffolding becomes a versioned performance variable.
  The same API swings from win to 8-point loss on timing instruction alone,
  so compaction prompts need A/B measurement like retrieval components.
- Cost work moves from token minimization to cache preservation.
  Design edits to maximize the unchanged reusable suffix
  and report prefill per request plus task reward delta,
  not just cumulative tokens.
- Training agenda is set but unexecuted.
  Reliable when/what-to-keep and pointer-keeping summaries
  that support later re-retrieval need explicit training and evals.
## Verdict
- Document-research agents under tight budgets should trial model-driven compaction
  with 85%-style guidance and full behavioral logging.
- Infra teams should replicate prefill measurement in their own engine
  before committing to suffix-reuse work.
- MLE and coding agents with small context needs should stay harness-driven for now.
- Overall: **trial**.
