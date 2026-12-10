[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# What Kinds of Evals Are There?
**In one sentence:** Mature eval suites layer cheap deterministic code checks, biased-but-engineerable LLM judges, and sparse human ground truth — scoring outcomes to gate releases and trajectories to debug, and sizing sets with confidence intervals so only statistically significant regressions block CI.
## Key points
- Three eval families stack in decreasing volume: cheap deterministic code-based checks at the bottom, model-graded LLM judges in the middle, and expensive human evals at the top as the ground truth the other two are calibrated against.
- Code-based evals verify rule-checkable properties (valid JSON, regex match, required field, unit-test pass) and belong on every commit; model-graded evals score uncodifiable qualities (helpfulness, faithfulness, tone) with or without a reference; humans are reserved for high-stakes cases and judge validation.
- A strong LLM judge agrees with human preferences more than 80% of the time — comparable to human-human agreement — but carries systematic position bias (favors first-shown answer), verbosity bias (favors longer answers), and self-preference bias (rates its own outputs higher).
- Judge bias is engineered down by evaluating pairs in both orders and counting only consistent wins, rubrics rewarding correctness and concision plus length normalization, avoiding same-family self-judging or aggregating a diverse panel, asking the judge to reason before scoring, few-shot calibration, and measuring agreement on human labels: "A judge you have not validated is a number you cannot trust."
- Score both agent outcome and trajectory: outcomes (the final product) gate releases because they measure what the user receives without penalizing unanticipated valid solutions; trajectories (tool calls, error recovery, budget) localize failures for debugging.
- Size the set to the decision: 20–50 realistic failure-derived tasks catch most regressions early when effect sizes are large, but claiming one model or prompt beats another for small gaps needs hundreds to thousands of cases — a point estimate from a handful of runs never settles a comparison.
- Statistical rigor means reporting bootstrap or standard-error confidence intervals on every score, using paired tests (McNemar's, Wilcoxon signed-rank) on shared cases, recognizing intervals from fewer than a few hundred cases are too narrow, and failing CI only on statistically significant regressions — code checks on every commit, model-graded on PRs/releases with subset-then-full runs via Promptfoo, Inspect, OpenAI Evals, or commercial platforms.
---
## The three families
A mature suite combines code-based evals (parse as valid JSON, match a regex, contain the required field, pass a unit test — cheap, deterministic, on every commit), model-graded evals (LLM judge scoring helpfulness, faithfulness, or tone, against a reference or reference-free), and human evals (most expensive, ground truth the other two calibrate against, reserved for what matters most and judge validation): "mostly code-based at the bottom, model-graded in the middle, and human at the top, in decreasing volume."

## How reliable is an LLM judge?
Reliable enough to use, biased enough to engineer: the foundational study found "a strong model judge agreeing with human preferences more than eighty percent of the time on open-ended tasks, which is comparable to how often humans agree with each other," so it is a legitimate measurement tool — but position, verbosity, and self-preference biases mean "never report a judge score without having validated the judge."

## Reducing judge bias
Stack mitigations: both-order pairwise evaluation counting only consistent wins (neutralizes order effect); explicit correctness-and-concision rubrics plus length normalization (verbosity); avoiding same-family self-judging in high-stakes comparisons or aggregating a panel (self-preference); plus reason-before-scoring, few-shot calibrated examples, and human-label agreement measurement. Verbatim rule: "A judge you have not validated is a number you cannot trust."

## Trajectory vs. final output
Both, for different purposes: "Outcome evaluation scores what the agent ultimately produced" and gates releases; "Trajectory evaluation scores the path: which tools were called, whether the agent recovered from an error, whether it stayed in budget" and debugs. Per Anthropic's guidance, grade what the agent produced rather than over-prescribing the path while recording trajectories for failure analysis: "Use outcomes to decide what ships and trajectories to decide what to fix."

## How many examples and why rigor matters
Start with 20–50 realistic failure-derived tasks (large early effect sizes, catches most regressions, far better than none); conclude comparisons only with powered sets (hundreds or thousands for small gaps) and confidence intervals. Because outputs are random variables, "If model A scores 82 percent and model B scores 80 percent on a hundred cases, the difference may well be noise" — so report bootstrap/standard-error intervals, use McNemar's or Wilcoxon signed-rank paired tests, distrust naive intervals under a few hundred cases, and treat comparisons as A/B tests: "a result without an interval is a result you cannot defend."

## Evals in CI/CD
Like unit tests with cost/noise adjustments: code-based evals run on every commit as a fast gate; model-graded evals run per pull request or pre-release (representative subset for speed, full suite on main); the gate compares against baseline and "fails the build on a statistically significant regression, not on a single noisy run," with Promptfoo, Inspect, OpenAI Evals, and commercial platforms providing CI integrations, dashboards, and trend tracking.

**Covers:** Taxonomy of eval types: code, model-judge, and human graders
