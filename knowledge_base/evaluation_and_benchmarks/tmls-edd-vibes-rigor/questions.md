---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: Eval-Driven Development for LLM Systems | TMLS.NYC

### Q1. Why does testing an LLM system by "vibes" cause silent regressions?
> [!tip]- Answer
> Spot-checking a few outputs after a change leaves all other cases un-rechecked, so one fix can silently break ten other behaviors. Ordinary unit-test assertions fail here because LLM outputs have no exact oracle, are non-deterministic across runs, and are graded rather than binary. Eval-driven development restores test discipline by generalizing the assertion to a scored criterion measured over samples. See [[wiki/01-executive-summary|Executive summary for engineering leaders]].

### Q2. What is the eval pyramid and how should quality dimensions be scored?
> [!tip]- Answer
> The pyramid stacks a broad base of cheap deterministic code checks, a middle of validated model-graded evals, and a narrow top of human evals that serve as ground truth for the layers below. Quality dimensions such as correctness, faithfulness, relevance, format, safety, and latency/cost must be scored separately, since a blended score hides trade-offs like relevance rising while faithfulness drops. Reference-free dimensions need explicit rubrics describing each score level to anchor the judge. See [[wiki/01-executive-summary|Executive summary for engineering leaders]].

### Q3. How do you seed and grow an eval set without overfitting it?
> [!tip]- Answer
> Seed with 20–50 realistic tasks drawn from actual production failures, since early changes have large effect sizes and a small real set catches most regressions. Add the failing case for every bug that reaches production, supplement with synthetic and adversarial cases, and hold out an evaluation split the system is never tuned on. The set is a living asset, and waiting for a perfect comprehensive set is the worst option. See [[wiki/02-eval-set|Building and Growing the Eval Set]].

### Q4. What biases affect an LLM judge and how do you validate it before gating on it?
> [!tip]- Answer
> A strong judge agrees with humans over 80% of the time but carries position bias (favors first-shown), verbosity bias (favors longer), self-preference (favors its own outputs), and style/sycophancy biases. Mitigations include judging pairs in both orders and counting only consistent wins, concision-rewarding rubrics with length normalization, cross-family or panel judging, and reason-before-scoring. Validation means labeling a few hundred cases by humans, computing chance-corrected agreement such as Cohen's kappa, re-validating on every model/prompt/rubric change, and reporting agreement alongside scores. See [[wiki/02-eval-set|Building and Growing the Eval Set]].

### Q5. Should agent evals gate on outcomes or trajectories, and why?
> [!tip]- Answer
> Gate releases on outcome metrics because they measure what the user receives, and agents often find valid approaches their designers did not anticipate. Trajectory metrics (tool calls, error recovery, budget) are for debugging, localizing where a wrong outcome went wrong. Every trial must record the full transcript, and agent scores must disclose the harness since the same model under two scaffolds can differ by 20 points. See [[wiki/04-kinds-of-evals|What Kinds of Evals Are There?]].

### Q6. How does the eval-driven CI workflow decide whether a change ships?
> [!tip]- Answer
> Cheap code evals gate every commit while model-graded evals gate each pull request against a pinned baseline, re-running candidate and baseline on the same cases for a paired comparison. The build fails only on a statistically significant regression per a paired test (McNemar for pass/fail, Wilcoxon signed-rank for graded scores), never on one noisy run. Full suites and interval-plotted dashboards run on main, while online guardrails plus sampled grading mine low-scoring live traffic back into the eval set. See [[wiki/03-eval-ci-workflow|The Eval-Driven CI Workflow]].

### Q7. A team ships prompts on spot-checks, celebrates an 82% vs 80% win on 100 cases from an unvalidated judge, and tunes one shared set with path-strict agent checks. What do you recommend and why?
> [!tip]- Answer
> Recommend replacing spot-checks with a versioned eval set seeded from real failures, validating the judge against human labels with bias mitigations before trusting it, and treating the two-point gap as noise until a paired test with confidence intervals on a properly sized set says otherwise. Add a held-out split the team never tunes on, gate outcomes while using trajectories only for debugging, and wire code evals per commit plus model-graded evals per PR with pinned-baseline significance gating. This turns each failure mode — vibes testing, point-estimate claims, unvalidated judges, overfitting, and brittle path prescription — into a release gate. See [[wiki/03-eval-ci-workflow|The Eval-Driven CI Workflow]].
