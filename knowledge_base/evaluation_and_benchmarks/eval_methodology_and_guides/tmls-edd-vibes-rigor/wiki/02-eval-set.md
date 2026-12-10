> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Building and Growing the Eval Set

**In one sentence:** Seed the eval set with 20–50 real production failures, grow it with every escaped bug plus held-out, synthetic, and adversarial cases, and score it with a bias-mitigated, human-validated LLM judge that gates on outcomes, debugs via trajectories, and claims improvements only through paired statistical tests with confidence intervals.

## Key points

- Seed with 20–50 tasks drawn from actual production failures and real user cases, not synthetic happy paths, because early changes have large effect sizes and a small set of real failures catches most regressions.
- Begin small and gate on the set immediately — a perfect eval set is not a prerequisite, and the worst eval program is the one postponed until it could be comprehensive.
- Add the failing case to the eval set for every bug that reaches production (regression-test discipline), and hold out an evaluation split the system is never trained or tuned on to avoid overfitting the prompt to the set.
- Supplement with synthetic generation (e.g. building test questions, including multi-hop ones, from your own corpus for RAG) where labels are scarce, plus adversarial/edge cases for safety and robustness.
- A strong model judge agrees with human preferences more than 80% of the time on open-ended tasks (about the human–human agreement rate), but must be engineered against position, verbosity, self-preference, and style/sycophancy biases — e.g. judging each pair in both orders and counting only consistent wins.
- Calibrate before gating: label a few hundred cases by humans, compute chance-corrected agreement (Cohen's kappa), re-validate whenever the model, prompt, or rubric changes, and report judge–human agreement alongside eval results.
- Gate releases on outcome metrics and debug with trajectory metrics (recording full transcripts: tool calls, reasoning, interactions); disclose the harness, since the same model under two scaffolds can differ by 20 points.
- Treat every score as an estimate: on n=100 cases an 82% vs 80% gap may be pure noise, intervals shrink only as the square root of n (hundreds–thousands of cases needed for small gaps), and improvements require a paired test (McNemar for pass/fail, Wilcoxon signed-rank for graded scores).

---

## Building and growing the eval set

**Covers:** Building and growing the eval set (Figure 4)

The eval set is the asset, built from reality rather than imagination. The starting point is "twenty to fifty tasks drawn from actual production failures and the cases users actually send, not synthetic happy-path examples, because early in a project changes have large effect sizes and a small set of real failures catches most regressions."

Growth rule: "Every time a bug reaches production, the fix includes adding the failing case to the eval set, exactly as a good engineering culture adds a regression test for every escaped defect, so the suite becomes a memory of every way the system has failed and a guard against repeating it."

Hold-out rule: "Hold out an evaluation set the system is never trained or tuned on, to avoid the eval equivalent of overfitting, where a prompt is iterated against the same cases until it memorizes them."

Synthetic bootstrap: "Where labeled data is scarce, synthetic generation helps: frameworks can build test questions, including multi-hop ones, from your own corpus, which is how RAG evaluation in particular gets off the ground before human labels exist."

| Source | Why | Caution |
|---|---|---|
| Real production failures | Highest-signal, realistic | Needs production traffic to mine |
| Escaped-bug regressions | Prevents repeat failures | Discipline to add every time |
| Synthetic generation | Bootstraps before labels exist | May miss real distribution |
| Adversarial / edge cases | Probes safety and robustness | Can over-weight rare cases |
| Held-out split | Detects overfitting to the set | Never tune against it |

Figure 4 summary: "Seed from real failures, hold out a clean evaluation split, add a case for every escaped bug, and supplement with synthetic and adversarial cases. The set is a living asset, not a one-time artifact."

## The LLM-as-judge: power and bias

**Covers:** The LLM-as-judge: power and bias (Figures 5–6)

Foundational result: "a strong model judge agrees with human preferences more than eighty percent of the time on open-ended tasks, which is about the rate at which humans agree with one another." Methods such as G-Eval, "which has the judge reason through a rubric before scoring, push alignment with humans higher still." Chatbot Arena, "which aggregates millions of human pairwise votes, both validates and complements automated judging as a source of ground-truth preference."

Biases and mitigations:

| Bias | What it is | Mitigation |
|---|---|---|
| Position | Favors the answer shown first | Swap order; count only consistent wins |
| Verbosity | Favors longer answers | Rubric scoring concision; length-normalize |
| Self-preference | Rates its own outputs higher | Cross-family judge; judge panel |
| Style / sycophancy | Rewards confident or familiar style | Calibrated rubric; few-shot anchors |
| All of the above | Compound, judge-dependent | Validate vs human labels; report agreement |

Mechanisms per the chunk: the choice of judge model "is the single largest factor" in position-bias severity, with "judges becoming fairer as the genuine quality gap widens"; verbosity bias persists "partly because stronger models tend to write longer, so length correlates with quality in the judge's training and it over-generalizes"; self-preference "correlates linearly with the model's ability to recognize its own outputs"; and "a broader survey catalogs a dozen such biases and quantifies their impact."

Position-swap technique: "Each pair is judged in both orders; a candidate wins only if it is preferred in both, which cancels the order effect and converts ties-by-position into honest ties" (A wins only if preferred in both orders, B wins only if preferred in both, otherwise a tie marked position-sensitive).

Figure 5 note: "None of these is a reason to abandon model grading; each is a reason to engineer it and to validate the judge against human labels before trusting its scores."

## Calibrating and validating the judge

**Covers:** Calibrating and validating the judge

"A judge is an instrument, and an uncalibrated instrument produces precise nonsense." Procedure: "Collect a few hundred cases, have humans label them, run your judge on the same cases, and compute agreement, not just raw percentage agreement but a chance-corrected measure such as Cohen's kappa, because two graders that both say pass most of the time will agree often by accident." Reference point: "a strong judge reaches better than eighty percent agreement with humans on open-ended tasks, so a judge well below that on your task is not ready to gate."

Validation is not one-time: "When you change the model under test, the prompt, or the rubric, the judge's behavior on the new distribution may differ, so re-validate periodically against fresh human labels and treat a drop in judge-human agreement as its own regression."

Reliability practices: "Use a judge from a different model family than the system under test for high-stakes comparisons, to neutralize self-preference, or aggregate a panel of judges whose biases differ." And "report the judge's agreement rate alongside the eval results, the way a paper reports inter-annotator agreement, so a reader can weigh the measurement; a score from a judge whose agreement you cannot state is a number floating free of its instrument."

## Trajectory versus outcome evaluation

**Covers:** Trajectory versus outcome evaluation (Figure 7)

Anthropic's guidance, endorsed by the chunk: "grade what the agent produced, not the path it took, because agents regularly find valid approaches their designers did not anticipate, and over-prescribing the path makes the eval brittle and penalizes legitimate creativity." Outcome evaluation "is what should gate a release, because it measures what the user receives."

Trajectory evaluation's job is debugging: "When an outcome is wrong, the trajectory tells you where it went wrong, which tool was misused, where the agent failed to recover, where it blew its budget, which is exactly the localization a single outcome score cannot provide." Synthesis: "use outcome metrics to gate releases and trajectory metrics to debug them."

Prerequisites: "recording the full transcript, the tool calls, reasoning, and interactions, for every trial, which is where evaluation meets observability and the OpenTelemetry generative-AI conventions." Harness disclosure: "when you report an agent benchmark, disclose the harness, because the same model under two scaffolds can differ by twenty points, so a score without its harness is not comparable."

Figure 7 summary: "The outcome grader scores the final result and decides whether a change ships; the trajectory, recorded for every trial, is consulted when an outcome is wrong to localize the cause."

## Statistical rigor: the part everyone skips

**Covers:** Statistical rigor: the part everyone skips (Figure 8)

"An eval score is an estimate of a random quantity, and treating it as an exact number is the field's most consequential error. If model A scores 82 percent and model B scores 80 percent on a hundred cases, the two-point gap may be pure noise."

For a pass rate p measured over n independent cases, the approximate 95% confidence interval is p ± 1.96·√(p(1−p)/n). "That interval shrinks only as the square root of n, which is why small eval sets produce wide, often overlapping intervals that cannot distinguish two close systems, and why a properly powered comparison of a small quality gap can require hundreds or thousands of cases."

Two cautions: "With fewer than a few hundred cases, the normal-approximation interval above is too narrow and overstates certainty, so bootstrap intervals are safer at small samples." And "when cases are not independent, drawn from a few documents or users, you need clustered standard errors, because the naive formula assumes independence you do not have."

Paired comparisons: "Because both systems run on the same cases, use a paired test, McNemar's test for pass/fail outcomes or the Wilcoxon signed-rank test for graded scores, which has far more power than comparing two independent means." For code generation, "report pass@k, the probability that at least one of k samples is correct, with its interval rather than a single run."

Rule: "size the eval to the decision, report an interval on every metric, and only claim an improvement when a paired test says the difference is real." Figure 8: "Confidence-interval half-width versus sample size for a pass rate near 50 percent… distinguishing an 80 percent system from an 82 percent one needs far more cases than teams typically run."
