> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: Evaluation best practices | OpenAI API

## Claims vs. evidence
- Claim: traditional software testing is insufficient because generative AI is variable (same input, different output), so evals are required. Evidence in digest/wiki: asserted as premise with no experiment or comparison data; plausible but unproven here.
- Claim: evals are structured tests for accuracy, performance, and reliability, and "one of the only ways" to improve LLM-app performance via fine-tuning. Evidence: stated, not demonstrated; no fine-tuning lift numbers or case study.
- Claim: scores alone (often 0–1) are not enough; combine metrics with human judgment and calibrate automated scoring with human feedback. Evidence: procedural advice (multiple review rounds, show-rather-than-tell scorecards, consensus votes) but no agreement statistics (e.g. kappa, correlation) from OpenAI's own use.
- Claim: the five-part workflow (objective → dataset → metrics → run/compare → continuous evaluation) works. Evidence: two worked targets — transcript summarization (1000 held-out pairs, ROUGE-L ≥ 0.40, G-Eval coherence ≥ 80%) and docs Q&A (recall ≥ 0.85, precision > 0.7, 70%+ positive ratings). Concrete, but thresholds are given without justification of why those values mean "good".
- Claim: LLMs discriminate better than they generate, so favor pairwise comparison, classification, and criterion scoring over open-ended generation. Evidence: design heuristic only; no cited study or head-to-head numbers.
- Claim: evaluate wherever nondeterminism enters — inputs (instruction following), outputs (functional correctness), tool choice (selection), tool args (data precision), handoffs (routing accuracy). Evidence: retail triage/customer-service walkthrough applied consistently across single-turn, workflow, single-agent, and multi-agent patterns; coherent as a framework, anecdotal as proof.
- Claim: start single-agent and let evals drive any move to multi-agent, since multi-agent adds complexity and slows time to production. Evidence: warning plus handoff-failure examples (wrong triage, circular handoffs); sensible engineering advice, no latency/cost/accuracy tradeoff data.
- Claim: LLM judges scale once they agree with humans — start with gpt-6-astra, validate agreement, then optimize cost/latency; add chain-of-thought before scoring, control length and position bias. Evidence: practical recipe with named biases and grader types (pairwise, single-answer, reference-guided); no agreement thresholds or cost figures supplied.
- Claim: per-step workflow evals catch faults that end-to-end scores hide — e.g. triage intent right but Order ID extraction or final-answer assembly wrong. Evidence: step-wise eval questions for the retail pipeline; logical but without a worked failure it caught.
- Claim: mature evals become the lever for improving performance rather than just measuring it. Evidence: closing-line assertion only; no loop shown from eval failure to fix to re-measure.

## Genuinely new vs. repackaged
- Genuinely useful framing: "place evals where nondeterminism enters" mapped to four architectures in a table (input/output/tool/handoff → what to check → example question). Most eval guides list metrics; few give this placement rule.
- Genuinely useful ladder: metric evals (exact match, ROUGE/BLEU, function-call accuracy, executable text-to-SQL) → human evals → LLM judges, with explicit scale-up gate (judge must match humans first). The gate logic is the contribution, not the metric list.
- Repackaged: eval-driven development ("evaluate early and often, scoped tests at every stage"), log everything and mine logs, task-specific over generic metrics (perplexity/BLEU), avoid vibe-checks and production-skewed datasets. Standard ML/QA wisdom restated.
- Repackaged: dataset sourcing mix (synthetic, domain, purchased, human-curated, production, historical), edge-case taxonomy (multilingual, XML/JSON/CSV, typos, multi-intent, long context, ambiguous tool fields like "on: 123", jailbreaks, format requests). Comprehensive checklist, but familiar from annotation and robustness literature.
- Repackaged: human-eval hygiene (multiple rounds, example-anchored rubrics with 1/3/8-of-10 samples, pass/fail alongside scores, consensus votes) and anti-patterns (generic metrics, skewed datasets, vibe-based sign-off, uncalibrated automation). Sound, but textbook.
- Repackaged: "use gpt-6-astra to collect edge cases" and "include typical, edge, and adversarial cases with expert labellers" — useful reminder, ordinary practice.
- Platform wrinkle: the "Run via Evals API / dashboard" step is already dated — the same page announces Evals read-only on 2026-10-31 and shutdown on 2026-11-30. The workflow survives; the button it points to does not.

## Weaknesses and blind spots
- Toy-example ceiling: one retail triage story (order status, order ID extraction, tracking number) carries the whole guide. No retrieval quality at scale, no long-horizon planning, no multi-tool chaining with real failure traces.
- No statistics: 1000 held-out transcripts is the only sample size given; nothing on confidence intervals, flakiness from model nondeterminism, seed/temperature control, or how many repeats make a 0.40 vs 0.42 ROUGE-L difference meaningful.
- No economics: continuous evaluation on every change, human labeling by experts, and LLM-judge-everything all cost money and latency. No guidance on sampling rates, tiered evals (fast/smoke vs nightly/deep), or when to stop.
- Thin on contamination and drift: production-mined eval cases plus "grow the set over time" risks train-test leakage and stale gold labels; no versioning, quarantine, or refresh policy.
- Judge calibration is hand-wavy: "validate agreement then scale" without a metric (correlation, win-rate agreement, pass/fail parity), a bar (e.g. ≥ 90% agreement), or what to do when judges and humans disagree systematically.
- Safety and security are footnotes: jailbreaks and prompt conflicts appear as one edge-case bullet, with no red-teaming, PII, or policy-eval depth despite the customer-service agent handling accounts and refunds.
- Missing operational detail: no CI wiring, no pass/fail gates, no regression-triage workflow, no ownership of eval sets. "Run and compare" assumes a platform that is being deprecated.
- Missing negative results: no discussion of when evals mislead — overfit gold sets, judge sycophancy, metric gaming (e.g. longer summaries scoring higher on coherence). The biases are named but their fixes are asserted, not shown.
- Missing scope guidance: which of the four architectures fits which problem beyond "complexity increases"? The triage story never shows a case where workflows beat agents or vice versa on measured grounds.
- Source-quality caveat: one of three digest chunks is pure search/nav boilerplate and the wiki pages carry heavy sidebar noise, so the signal-to-noise ratio of the fetch itself is low; conclusions rest on roughly two substantive chunks.

## Applicability
- Directly applicable as a team checklist for any LLM feature: define objective first, pin a held-out set, pick one metric plus one human/judge check per nondeterminism point, run on every change.
- The architecture-to-eval table ports well to design reviews: ask "where does nondeterminism enter here?" before approving single- vs multi-agent proposals.
- The edge-case list ports well to test-plan reviews: multilingual, non-text formats, short/long context, multi-intent, ambiguous tool payloads, multi-call arg errors, circular handoffs.
- The discrimination-over-generation tip is immediately usable: rewrite open-ended golden checks as pairwise, multiple-choice, or pass/fail rubric items to raise judge reliability.
- Do not copy verbatim: thresholds (0.40/80%/0.85/0.7/70%), the Evals API steps, and the gpt-6-astra default need replacing with local stack equivalents and locally calibrated bars.
- **Relevance to my work**
  - AI/ML engineering: adopt the objective–dataset–metrics–compare–continuous loop as the definition of done for prompt, retrieval, and fine-tuning changes; replace vibe-checks with a small smoke set plus a versioned held-out set.
  - Agentic systems: use the tool-selection / data-precision / handoff-accuracy split for every agent (correct tool? correct args? correct handoff?); require eval evidence before splitting one agent into many.
  - Elisity data platform: mine support and pipeline logs for eval cases (typical, edge, adversarial), label with domain experts, and gate data-facing answers on recall/precision-style checks plus human spot review before rollout.

## What this changes
- Makes "evals at each nondeterminism point" the default review question rather than a single end-to-end score.
- Shifts dataset habits from static gold sets to living, log-mined sets with expert labels — while flagging the leakage risk the guide underplays.
- Shifts judge usage from ad-hoc ("ask the model if output looks good") to gated (human labels first, agreement bar second, scale third, with length/position controls).
- Downgrades multi-agent from starting pattern to earned complexity — complexity must be justified by eval deltas.
- Forces a near-term tooling decision: the guide's Evals API path sunsets November 2026, so any adoption needs a replacement harness (e.g. Promptfoo, custom CI, vendor-neutral store) now.

## Verdict
- Useful as a process and placement framework, weak as an empirical or operational manual: no stats, no costs, one toy domain, and a deprecated execution path.
- Still worth keeping on the desk because the core loop and the nondeterminism-placement table prevent the two most common failures.
- That failure duo — evals added too late and agents scaled too early — is exactly what the guide's placement rule and complexity warning guard against.
- Complements rather than replaces deeper sources: pair it with a statistics-aware eval reference and a red-teaming guide before building production gates.
- Action: extract the checklist, recalibrate thresholds locally, and rehouse the harness off the retiring platform — **trial**
