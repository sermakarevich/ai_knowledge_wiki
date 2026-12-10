> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: Eval Driven Development: What it is, how to do it right, and real examples to learn from | DeepEval - The LLM Evaluation Framework

## Claims vs. evidence
- Claim: EDD is a top-down 3-step loop (curate ~100 goldens, define 3–5 metrics, iterate until all pass). Evidence: strong — the loop is stated plainly and repeated identically in the agents and RAG examples.
- Claim: EDD must not be run like TDD because evals are expensive, slow, and subjective. Evidence: moderate — the cost/speed/subjectivity contrast is argued well, but no cost numbers or latency figures are given.
- Claim: start with 100 goldens, scale to 500 at most; mass auto-generation produces "AI slop". Evidence: weak — presented as enterprise experience with no named cases, failure rates, or before/after numbers.
- Claim: small curated sets beat volume, citing LIMA (1,000 curated examples aligning a 65B model to GPT-4 parity). Evidence: moderate — LIMA is a real paper, but it is about alignment training data, not eval datasets, so the transfer is analogy, not proof.
- Claim: TaskCompletionMetric works almost everywhere; product-specific "good" is the moat. Evidence: weak — plausible but asserted, with no cross-product alignment data shown.
- Claim: security checks (prompt injection, toxicity, PII, jailbreaks) are non-negotiable alongside functionality. Evidence: reasonable as practice guidance, but no incident data or coverage argument is offered.
- Claim: human annotation of ~100 outputs finds the metric combination with highest alignment to human judgment. Evidence: moderate in method, weak in proof — the procedure is sound, but no alignment-rate example is reported.
- Claim: component-level evaluation extends the same loop to sub-agents. Evidence: weak — named once, never shown in either walkthrough.
- Claim: small curated sets beat volume: the LIMA paper shows just 1,000 carefully curated examples can align a 65B parameter model to perform on par with GPT-4, and the same less-is-more principle applies to evals.

## Genuinely new vs. repackaged
- Genuinely useful framing: EDD vs. TDD table (quality over quantity, expensive, slow, subjective). Simple language: tests are cheap rulers; evals are paid judges who disagree.
- Genuinely useful scoping: two harness dimensions — concern type (security vs. functionality) crossed with harness type (component unit tests vs. end-to-end regression on goldens).
- Repackaged: the 3-step loop itself (goldens → metrics → iterate) is standard eval practice renamed after TDD.
- Repackaged: LIMA "less is more" is borrowed from alignment research, not discovered for evals here.
- Vendor packaging: the agents and RAG walkthroughs converge on one pattern (`EvaluationDataset`, `@observe`, `update_current_trace`, `assert_test`, `deepeval test run`), which teaches the method and sells the tool in the same move.
- The JevEval mention (bounded questions answered with calibrated probabilities, fixed-math scoring) is a genuinely distinct metric path, but it is only sketched, not demonstrated.

## Weaknesses and blind spots
- Toy examples: the agent golden ("pi rounded to 2 decimals" → "3.14") and the RAG golden ("How do I reset my password?") prove plumbing, not that EDD catches real regressions.
- No threshold guidance: "iterate until all metrics pass" never says how a pass threshold is set, how often it is recalibrated, or what to do when metrics disagree.
- No flakiness story: LLM-as-a-judge is admitted subjective, but there is no advice on retries, seed control, judge-model choice, or tracking score variance across runs.
- Missing dataset maintenance: no guidance on refreshing goldens as the product drifts, deduplicating near-copies, or stratifying by difficulty and user segment.
- Metric-correlation gap: "define 3–5 correlated metrics" assumes you can verify correlation with ~100 human labels, but sampling, annotator agreement, and overfitting to a tiny set are not discussed.
- Cost math absent: "expensive and slow" is never quantified, so a team cannot budget a run or decide when to use unit vs. end-to-end harnesses.
- One-sided security treatment: security is declared non-negotiable yet gets no example test, while functionality gets two full walkthroughs.
- Vendor lock-in risk: every framework path funnels to DeepEval calls, so exit cost and metric portability are never addressed.
- No multi-turn or long-horizon story: the goldens are single inputs with single answers, so planning, tool chains, and conversation repair are unevaluated.
- Success-theater risk: "iterate until all metrics pass" on a fixed tiny set rewards overfitting the set rather than improving the product, and no held-out split is suggested.

## Applicability
- Fits small teams building LLM features who need a repeatable gate before prompt, model, or architecture changes.
- Fits agent builders who already have tracing, since the instrumentation step (`@observe`, framework callbacks, drop-in clients) is the main setup cost.
- Fits RAG owners who can log `retrieval_context`, because faithfulness scoring depends entirely on capturing it at evaluation time.
- Does not fit teams without labeled goldens or access to users, since "good" must come from your own understanding of customers.
- Does not fit fast-moving prototypes where every run changes the task; the 100-golden gate pays off only once the task shape is stable.
- **Relevance to my work**
  - AI/ML engineering: adopt the 100-golden starter set plus the human-annotation alignment check (which metric combo matches ~100 judged outputs) before trusting any LLM judge.
  - Agentic systems: use the two-harness split — component unit tests (tool-selection accuracy, retrieval precision/recall) plus end-to-end regression on goldens run on every prompt, model, or wiring change.
  - Elisity data platform: mirror the RAG pattern — log retrieval context with each answer, score faithfulness and answer relevancy against it, and keep security evals (prompt injection, PII leakage, jailbreaks) as a separate non-negotiable gate.

## What this changes
- Build order: define "good" (goldens plus 3–5 metrics) before wiring the agent, instead of checking quality after.
- Dataset habit: curate 100 high-quality cases first and resist auto-generating thousands; quality is the lever, volume is the trap.
- Review habit: treat every prompt, model, or architecture change as a regression run over goldens, not a vibe check on a few examples.
- Metric habit: keep one near-universal default (task completion) plus a few custom criteria written from real user interactions, and verify them against human labels.
- Tracing habit: instrument first (`@observe`, `update_current_trace` with input, output, and `retrieval_context`) because unevaluated spans cannot be regressed.
- What it does not change: you still need your own users, your own thresholds, and your own drift maintenance — the article gives the loop, not the numbers.
- Practical next step this suggests: pick one agent flow, write 25 goldens with expected outputs, instrument tracing, and run task-completion plus one custom criterion before scaling to 100.
- Second next step: keep a held-out golden split you never iterate against, so passing the loop means the product improved and not just the test set.

## Verdict
- Useful as a practical getting-started loop with honest TDD warnings, weakened by toy examples, missing thresholds, and unquantified cost and flakiness advice.
- The security-plus-functionality and unit-plus-regression grids are worth keeping; the 100→500 rule is worth treating as a starting point, not a law.
- For my work the tracing-first, context-logged, human-aligned variant is the part to keep; the DeepEval-specific calls are replaceable plumbing.
- Verdict: **trial**
