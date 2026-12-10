> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: Eval-Driven Development for LLM Systems | TMLS.NYC

## Claims vs. evidence
- Claim: spot-checking outputs ("vibes") causes silent regressions. Evidence: strong as engineering logic — non-determinism plus no exact oracle means one fix can break un-rechecked cases; presented as mechanism, not a measured rate.
- Claim: a strong LLM judge agrees with humans 80%+ of the time, near human-human agreement. Evidence: moderate — rests on one foundational study plus G-Eval/Chatbot Arena corroboration; no per-task guarantee, and agreement varies by domain and rubric.
- Claim: 20–50 real production failures catch most regressions early. Evidence: moderate — justified by large early effect sizes, i.e. big bugs are easy to detect; not a measured recall figure, and it only holds if the seed reflects real user traffic.
- Claim: the code/model/human pyramid (cheap-side down) is the efficient shape. Evidence: strong on cost logic, weaker as prescription — the exact ratios are judgment, not derived from data in the digest.
- Claim: unvalidated judges cannot be trusted; validation via human labels and Cohen's kappa fixes this. Evidence: strong directionally — position, verbosity, and self-preference biases are documented with mitigations (both-order judging, rubrics, cross-family judges); but no fully general trustworthy-judge recipe exists.
- Claim: grade outcomes to gate, record trajectories to debug. Evidence: moderate — Anthropic guidance plus harness-sensitivity finding (same model, different scaffold, ~20-point swing); sensible but largely expert consensus, not controlled comparison.
- Claim: comparisons need confidence intervals and paired tests; the CI gate is a significance test. Evidence: strong — the math (interval shrinks as √n; 82% vs 80% on n=100 is noise) is uncontroversial, with concrete tests named (McNemar, Wilcoxon, bootstrap, pass@k).
- Claim: wiring evals into CI with dashboards and production feedback prevents drift. Evidence: moderate — tooling exists (Promptfoo, Inspect, LangSmith, Braintrust) and the loop is coherent, but no before/after adoption data is cited.
- Claim: synthetic generation bootstraps RAG evals before labels exist. Evidence: weak-to-moderate — plausible mechanism (build multi-hop questions from your own corpus) but synthetic cases may miss the real distribution; best read as scaffolding, not ground truth.
- Claim: reference architecture (versioned set, multi-trial runner, statistics layer, transcript store) makes evals first-class. Evidence: moderate — architecturally coherent and matches CI best practice, but presented as synthesis rather than a tested deployment study.

## Genuinely new vs. repackaged
- Repackaged: most of the discipline is classic software engineering — versioned suites, regression tests per escaped bug, CI gates, held-out splits, dashboards. EDD is TDD/CI with the assertion generalized.
- Repackaged: "start small, grow with failures" is the same advice as minimal viable test suites; synthetic/adversarial cases mirror unit-test edge cases and fuzzing.
- Genuinely new: the assertion itself — from equality on one deterministic output to a scored criterion over samples of stochastic outputs. This redefinition is the core contribution.
- Genuinely new: LLM-as-judge as a measurement instrument, with its own calibration science (bias catalog, both-order wins, kappa validation, report agreement alongside scores).
- Genuinely new: statistics as gate logic — paired tests against a pinned baseline, multi-trial runners, clustered errors for non-independent cases, adaptive sampling for cost.
- Genuinely new: the outcome/trajectory split for agents plus harness disclosure, driven by the finding that scaffolding moves scores by ~20 points.
- Genuinely new: online evals as a two-speed system — real-time code guardrails on every response plus sampled model grading for drift — closing the loop from live traffic back into the offline set.
- Judgment call: the piece is honest about what is settled (statistics, regression discipline) versus open (judge reliability, standardization, contamination), which is rarer than it should be in LLM advice.

## Weaknesses and blind spots
- Judge reliability is admitted unsolved: mitigations reduce bias but no validated cross-domain recipe exists, so the middle of the pyramid rests on an acknowledged open problem.
- Statistics guidance is strict but operationally thin: teams get test names but little on flaky-gate tuning, multiple-comparison correction across dimensions, or what significance level should block a merge.
- Human-label bottleneck is underpriced: a few hundred labels per validation round, re-validation on every model/prompt/rubric change — expensive and slow for small teams.
- Small-sample honesty cuts both ways: the piece warns naive intervals understate uncertainty below a few hundred cases, yet still recommends starting with 20–50 — useful for catching big bugs, but those early "wins" have wide error bars.
- Overfitting and contamination get a rule (held-out split, private corpus evals) but no detection method: how do you know the prompt memorized the set or the benchmark leaked into training?
- Cost-of-rigor tension is flagged (multi-trial paired evals cost tokens and time) with adaptive sampling as future work — today's answer is "pay it," which prices out frequent model-graded CI for some teams.
- Missing: security/adversarial eval depth, multi-agent and long-horizon task guidance, human-eval protocol design (annotator instructions, disagreement resolution), and migration advice for teams with zero eval infrastructure.
- Blind spot: dimension trade-offs are named (relevance up, faithfulness down) but there is no guidance on weighting dimensions or resolving conflicts when one gate passes and another fails.
- Blind spot: the dashboard story assumes someone watches it — without ownership, alerting thresholds, and a runbook for drift, trend plots become wallpaper.
- Reproducibility angle: multi-trial runners and pinned baselines help, but model-version churn underneath (provider updates, deprecations) can shift scores without any team change — the piece does not say how to separate platform drift from product drift.

## Applicability
- Fits any team shipping prompts, RAG, or agents where quality is graded and outputs vary run to run — which is nearly every production LLM system.
- Does not fit one-off prototypes or demos: the versioning, baselines, and dashboards pay off only once changes are frequent enough to regress.
- Prerequisites are modest: production traffic (or realistic tasks) to seed the set, a few hundred human labels for judge calibration, and CI that can run a subset per PR.
- **Relevance to my work**
  - AI/ML engineering: adopt the loop directly — versioned eval set beside code, code checks per commit, model-graded checks per PR, pinned baseline with paired tests, judge agreement reported with every score.
  - Agentic systems: gate on outcome metrics, keep full trajectories (tool calls, recovery, budget) in a transcript store for debugging, and always disclose the harness when comparing scaffolds.
  - Elisity data platform: mine low-scoring live traffic back into the offline set via structured traces (OpenTelemetry gen-AI conventions); layer cheap code guardrails on every response (schema, format, citation) plus sampled model grading for drift.

## What this changes
- Changes the unit of review from "looks good on three examples" to "paired test vs pinned baseline passed" — shipping decisions become statistical, not impressionistic.
- Makes the eval set a versioned asset like code, with escaped bugs automatically becoming regression cases and production traces feeding the next release gate.
- Elevates judge calibration to first-class work: agreement metrics ship with results, and a drop in judge-human agreement is itself a regression.
- Reframes agent eval: stop prescribing paths, score what the user receives, and treat scaffolding as part of the system under test.
- Sets a floor teams can meet this quarter: small real-failure set, one validated judge, intervals on every comparison — rigor available without waiting for the open problems to close.
- Shifts cost thinking: eval tokens and label hours become a budgeted quality line item, with subset-per-PR plus full-suite-on-main as the cost-control pattern.
- Raises the bar for claims: any "model B beats model A" statement without an interval and a paired test reads as noise, not news — including vendor benchmarks.

## Verdict
- The diagnosis (vibes-testing fails on stochastic, oracle-free systems) and the core loop (seed from failures, validate the judge, gate CI on significance) are sound and actionable today; the open problems qualify the ceiling, not the floor.
- Main risk is over-trust: an unvalidated judge plus point estimates manufactures false certainty, which is worse than admitting uncertainty — follow the calibration and intervals rules literally.
- First steps this week: collect 20–50 real failures, push every rule-checkable property into code evals, and calibrate one judge before it gates anything.
- For production LLM and agent work with real users, the expected value is clearly positive: start small, measure honestly, grow the set with every escape. **adopt**
