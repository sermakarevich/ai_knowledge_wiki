> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: Your AI Product Needs Evals – Hamel’s Blog

## Claims vs. evidence

- **"Unsuccessful products almost always lack robust evals."** The only support is the author's own experience (including CodeSearchNet) and one case study. There is no count of failed products, no comparison group. It is a plausible practitioner claim, not a measured one. Survivorship bias is likely: teams that never wrote evals and still succeeded are not mentioned.
- **"Success depends on iteration speed."** Reasonable and consistent with normal software practice. The article gives no numbers (time per iteration, bugs fixed per week) to show evals actually sped Lucy up.
- **Lucy case study.** The story is told as "prompting plateaued, then evals fixed it". The article shows a Metabase screenshot of one error becoming less common, but no before/after quality figures for Lucy overall. Test counts are only "hundreds".
- **"A good sign is the model struggling to pass your tests."** Sensible heuristic, but also unfalsifiable: a badly written test is also hard to pass. No guidance to tell the two apart.
- **LLM judge aligned with a human.** The evidence is one spreadsheet loop with one colleague (Phillip), 25-50 examples at a time, on one use case. No agreement figures are reported. The article itself warns raw agreement misleads on imbalanced data, yet the example relies on about 50% failures.
- **"99% of fine-tuning labor is data."** Stated as fact, with no source. Directionally widely believed.
- **"Prefer prompt engineering to fine-tune the judge."** An opinion, with no experiment behind it.

## Genuinely new vs. repackaged

**Repackaged (most of it):**
- Assertions as unit tests, CI runs, and dashboards are ordinary software testing applied to LLMs.
- A/B testing is explicitly delegated to another blog (Eppo).
- LLM-as-judge with human calibration was already common practice.
- RAG evaluation is skipped and pointed to Jason Liu.

**Useful framing that is closer to new:**
- The three-level ladder (unit tests, model/human eval, A/B) with cost-based cadence is a clear, memorable structure.
- Reusing assertions for data cleaning and retries at inference time (the assertion error steers the model).
- The "eval infrastructure equals debugging infrastructure equals fine-tuning data engine" flywheel.
- Strong, concrete advice on friction: a custom trace viewer built in under a day. This is the most actionable and least commonly followed point.
- Generating test inputs and training data with the same synthetic prompt.

## Weaknesses and blind spots

- **Single case study, single domain.** Rechat's CRM-style tool calls have crisp answers (count of listings). Open-ended generation, long agent runs, or safety-style outputs are not covered.
- **Dated tooling.** LangSmith, Shiny, Metabase and the 2024-era "nascent" CI tooling have all moved on. The principles survive, the tool names do not.
- **No statistical rigor.** No sample-size guidance, no confidence intervals, no advice on judge bias (position, verbosity, self-preference). Precision/recall is mentioned only in one warning.
- **Pass-rate "is a product decision"** gives no method for choosing it or detecting regressions versus noise from non-deterministic outputs.
- **Human labeling does not scale.** "Look at as much data as possible" and "never stop" ignore cost and reviewer fatigue. Sampling strategy is one footnote heuristic ("until you stop learning").
- **Multi-step agents are barely touched.** Trace-level evaluation of tool chains, trajectories and intermediate steps is absent. A trace is described as a conversation.
- **Commercial interest.** The author sells an evals course. That does not make the advice wrong, but "don't buy fancy tools; build your own" and "generic frameworks don't work" are self-serving-adjacent and untested.
- **Judge risk.** A stronger-model judge can share blind spots with the production model. The "mini-eval for the judge" is advised, but not described.

## Applicability

Works best where outputs can be checked by code or by a small number of labelers, and where a team owns a stable product with recurring failure modes. It fits less well to one-off research prompts or very early prototypes where the failure modes are not yet known.

**Relevance to my work**

- **AI/ML engineering**
  - Directly usable: write assertion-style tests per feature and scenario, add generic guards (for example no leaked IDs), and track pass rate over time.
  - Binary good/bad labels plus judge-human correlation fit well with a cheap classifier approach; my `jev` tool could serve as a calibrated judge, but it should still be checked against human labels.
  - Add precision and recall for the judge, not raw agreement.
- **Agentic systems**
  - The Level 1 idea (cheap assertions on every change) maps onto agent runs, but needs extending to trajectory checks: right tool called, right arguments, no loops.
  - Reusing assertion errors for automatic retries matches how agent harnesses already self-correct.
  - Trace logging and a small viewer help with reviewing `af` workflow runs; reading many traces by hand is the highest-value habit here.
- **Elisity data platform**
  - Natural language to query (for example to Athena) is almost the same as Lucy's Listing Finder: assert the query runs, returns expected row counts (1, many, 0), and respects tenant and ID-exposure rules.
  - Synthetic question sets (50 phrasings per intent) plus a regression dashboard are cheap to start.
  - Device and network-security answers need domain-expert labels; one expert reviewing 25-50 examples per cycle is a realistic start.
  - Customers' data must not leak into logs or test sets; the article does not discuss privacy of stored traces.

## What this changes

- Start any LLM feature with a scoped assertion suite and a labeled example set before more prompt tuning.
- Build a tiny trace-and-label viewer early, rather than reading raw logs.
- Treat the judge as a model to be tested: keep a labeled set, report precision and recall.
- Reuse the same traces for debugging and for fine-tuning or few-shot data.
- Do not expect the article to supply statistics, agent-trajectory evaluation, or current tool choices; fill those gaps from other sources.

## Verdict

A clear, practical, experience-based primer. Its evidence is anecdotal and one domain, and most techniques are standard practice, but the framing and the friction-removal advice are valuable and low-cost to apply. Pair it with material on judge bias, statistics and agent trajectories.

**trial**
