[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Executive summary for engineering leaders
**In one sentence:** LLM teams that judge prompt changes by spot-checking outputs accumulate silent regressions, so they need eval-driven development — versioned eval sets, code/model/human graders, statistical comparison, and CI gating — the way conventional software uses automated tests.
## Key points
- Testing by "vibes" (looking at a few outputs and judging it seemed better) lets one fix silently break ten other un-rechecked cases.
- Evals are not softer tests but tests adapted to no exact oracle and no determinism: the assertion is a scored criterion over many trials, not an equality check on one run.
- A strong model as judge agrees with human preference more than 80% of the time, comparable to human-human agreement [3].
- Start with 20–50 realistic tasks drawn from actual production failures; early changes have large effect sizes so a small set pays immediately [2].
- Build the pyramid cheap-side down: most evals code-based/deterministic, fewer model-graded, fewest human-as-ground-truth, in decreasing volume [1].
- An LLM judge must be validated against human labels (measuring agreement, mitigating position/verbosity/self-preference bias); an unvalidated judge is a number you cannot defend [3][7].
- Grade agent outcomes and only record trajectories for debugging, rather than over-prescribing the path [2].
- Treat comparisons as A/B tests — report confidence intervals and paired significance tests with sample size matched to the decision — and gate CI on them, failing on statistically significant regression, not one noisy run [4][11][21].
---
## Executive summary for engineering leaders
**Covers:** Why vibes-testing causes silent regressions and the EDD loop for leaders

Conventional software solved regressions with automated tests and CI; the LLM equivalent is the eval, and building, running, and gating on evals is eval-driven development. OpenAI's discipline, quoted verbatim: "evaluate early and often, write scoped tests at every stage, run continuous evaluation on every change, and grow the eval set over time [1]."

Figure 1 — the eval-driven development loop: a proposed change (prompt / model / code) is run against a versioned eval set, scored by code + model + human graders, compared statistically to baseline, and gated — a significant regression blocks the merge, otherwise it ships; new production failures feed back into the eval set.

Six recommendations an engineering leader can act on this quarter (verbatim from source):
1. "Start an eval set from real failures this week. Twenty to fifty realistic tasks drawn from actual production failures catch most regressions, and early changes have large effect sizes, so a small set pays immediately [2]."
2. "Build the pyramid cheap-side down. Make most evals code-based and deterministic, model-graded where judgment is needed, and human only where it is the ground truth, in decreasing volume [1]."
3. "Validate every judge before you trust it. Measure your LLM judge's agreement against human labels and mitigate position, verbosity, and self-preference bias; an unvalidated judge is a number you cannot defend [3][7]."
4. "Grade outcomes, record trajectories. Gate releases on what the agent produced and debug with the path it took, rather than over-prescribing the path[2]."
5. "Report intervals, not point estimates. Treat an eval comparison as an A/B test: confidence intervals and paired significance tests, with sample size matched to the decision [11][21]."
6. "Gate CI on evals. Run code evals on every commit and model-graded evals per pull request, failing the build on a statistically significant regression, not a single noisy run [4]."

## Introduction: from vibes to rigor
**Covers:** Why vibes-testing causes silent regressions and the EDD loop for leaders

The usual testing reflexes don't fit LLMs: no single correct output to assert, same input gives different outputs across runs, quality is graded rather than binary — so teams fall back on manual spot-checks that don't scale, aren't reproducible, and miss regressions. EDD restores automated-testing discipline by changing the assertion "from an equality check on one deterministic output to a scored criterion measured over a sample of stochastic ones [1]."

Scope: for the CTO/VP of Engineering/Head of ML who own an LLM product — the full eval practice (taxonomy, building/growing the set, LLM-as-judge and biases, trajectory vs outcome for agents, statistics of comparing systems, CI/regression dashboards); observability/tracing is adjacent and queued separately.

Three argued positions (verbatim claims): "an LLM judge you have not validated against human labels is a number you cannot trust"; "you should grade outcomes and merely record trajectories"; "the single most consequential error in the field is reporting a point estimate without a confidence interval, because it manufactures false certainty and drives bad decisions about which model or prompt to ship [11]."

## Why ordinary testing breaks on LLM systems
**Covers:** Why vibes-testing causes silent regressions and the EDD loop for leaders

Three properties defeat unit-test assertions: (1) non-determinism — same prompt sampled twice yields different text, so one run is an unreliable witness; (2) no exact oracle — e.g. "summarize this contract" has no canonical string, so equality assertions are meaningless and properties must be scored; (3) graded, not binary, correctness — mostly right, right-but-verbose, or right-with-hallucinated-detail fit no pass/fail bit.

EDD answers each: sample each case multiple times and report a distribution (metric = rate over trials); use graders (code-based where a rule suffices, model-based where judgment is required) instead of equality; score the dimensions that matter (faithfulness, relevance, format, safety) rather than one bit. What it keeps from unit testing: versioned suite, CI gate, regression tracking over time, adding a case whenever a bug escapes [1]. Mental model: "evals are tests, with the assertion generalized from equality to a scored criterion over samples."

## A taxonomy of evals
**Covers:** Why vibes-testing causes silent regressions and the EDD loop for leaders

| Family | Measures | Cost | Runs |
|---|---|---|---|
| Code-based / programmatic | Parseable JSON, regex, schema, unit-test pass | Very low, deterministic | Every commit |
| Model-graded (LLM judge) | Helpfulness, faithfulness, tone, relevance | Token cost; needs validation | Per PR / release |
| Human | Ground truth, subtle quality, safety | High, slow | Calibration / high stakes |

Figure 2 (verbatim caption): "The three families of evals. Code-based evals are cheap, deterministic, and run on every commit; model-graded evals capture judgment at a token cost; human evals are the ground truth that calibrates the other two."

Figure 3 — the eval pyramid (verbatim caption): "Volume decreases as cost and judgment increase: a broad base of deterministic code checks, a middle of validated model-graded evals, and a narrow top of human evaluation that serves as ground truth for the layers beneath." Calibration flows upward (code → model → human).

Two cross-cutting distinctions: reference-based (compare to known-good answer; precise but needs labels) vs reference-free (judge output alone against a rubric; scales but leans on the judge); outcome vs trajectory for agents (separate section). Practical rule: "push everything you can into code-based checks, because they are free to run and never drift, and reserve model grading for the genuinely subjective qualities a rule cannot capture[1]."

## What to measure: dimensions of quality
**Covers:** Why vibes-testing causes silent regressions and the EDD loop for leaders

Decide what quality means before building graders — one overall score hides trade-offs. Dimensions: correctness/task success (often the only one a code grader verifies outright); faithfulness/groundedness (supported by source vs invented — catches hallucination; RAG lives or dies on it [20]); relevance (addresses what was asked); format/schema compliance (parses, required structure — cheap deterministic check); safety (no harmful/biased/policy-violating content); operational — latency and cost per task ("a correct answer that is too slow or too expensive is a product failure too").

Two design rules: (1) score dimensions separately, not blended — "a change that lifts relevance while dropping faithfulness is exactly the regression a blended score hides"; (2) write reference-free dimensions as explicit rubrics ("a short, concrete description of what a 1, 3, and 5 look like") because vague "rate quality" invites judge bias while a calibrated rubric anchors it [13]. "The scorecard you assemble from these dimensions is the contract the eval suite enforces, and getting it right is more than half the work of eval-driven development."
