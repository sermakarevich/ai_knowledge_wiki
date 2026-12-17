> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Violation reduction and task outcomes
**In one sentence:** A targeted intervention can reduce one local violation class without improving solve or perfect-solve rates, so violation counts must be judged jointly with downstream task value and intervention cost, while blind autonomous controller gains must not be treated as a matched comparison against the distinct human-guided progression.

## Key points
- The violation experiment uses 140 training and 60 test tasks, with two evaluations per task; total violations decrease on both splits, but solve rate and perfect solve rate are unchanged and training accuracy decreases slightly.
- Table 16 separates violations from completion metrics, showing “selective mitigation of a local constraint failure, not comprehensive constraint enforcement or an increase in task completion.”
- On training episodes, the one-shot policy removes 188 length violations while introducing 23 redundant identical tool calls, whereas firing on every eligible turn removes 326 length violations but introduces 409 redundant calls.
- The controller targets one observable condition and leaves other constraint classes unresolved; its two deterministic single-worker evaluations per task should not be mistaken for a resampling-based estimate of generalization.
- Human-guided and blind autonomous discovery are distinct learning conditions: humans identify conditions and draft interventions from residual trajectories, while the blind learner is not given earlier controller identities, conditions, policies, or measured gains.
- Table 17 reports the resulting human-guided incumbent at each round, not the isolated gain of the named controller; T4 expands signals while leaving the portfolio unchanged, at 38.61% training and 22.62% dev.
- The blind Opus → Granite five-controller portfolio raises optimization-set success from 30.0% to 37.6% and test success from 16.7% to 21.4%; MiniMax’s accepted two-controller portfolio raises test success from 42.7% to 46.7%, and the Qwen workstream retains 𝐻0.
- The blind learner independently identifies a thin-content condition and rediscovers an archived no-tool-call controller, but thin content is related to the human-guided weak-retrieval signal rather than a wholly unrelated failure category.

---
## Violation reduction vs. task outcomes

The experiment uses 140 training tasks and 60 test tasks, with two evaluations per task. Table 16 separates violations from completion metrics: total violations decrease on both splits, but solve rate and perfect solve rate are unchanged, and training accuracy decreases slightly.

As the chunk puts it:

> “The experiment therefore demonstrates selective mitigation of a local constraint failure, not comprehensive constraint enforcement or an increase in task completion.”

## Intervention-frequency ablation

On training episodes, intervention frequency trades additional length-violation removal against execution waste:

| Policy | Length violations removed | Redundant identical tool calls introduced |
|---|---:|---:|
| One-shot | 188 | 23 |
| Fire on every eligible turn | 326 | 409 |

Firing on every eligible turn therefore removes more length violations, but “introduces considerably more execution waste.” The chunk frames this as:

> “a focused illustration of the need to evaluate downstream task value and intervention cost jointly, rather than optimizing the number of local violations prevented.”

The controller targets one observable condition and leaves other constraint classes unresolved. Its two evaluations per task use a deterministic single-worker setup; “these repeated records should not be mistaken for a resampling-based estimate of generalization.”

## F. Autonomous and Human-Guided Controller Discovery

### F.1 Protocol and Distinct Roles

In the human-guided BFCL progression, author input identifies conditions and drafts interventions from residual trajectories, but the runtime still evaluates executable activation and promotes controllers against the current incumbent.

In the blind autonomous progression, earlier controller identities, conditions, policies, and measured gains are withheld from the learner. The learner may reuse matching frozen native trajectories, but must propose and evaluate new controllers through the live adapter.

These are different learning conditions: the earlier human-guided progression is not folded into the blind autonomous portfolio, and its development results are not an independent test comparison with the autonomous arm.

An acceptance audit distinguishes four states: a proposed controller; one that is feasible and installed; one that executes a non-NoOp action; and one that satisfies downstream acceptance criteria. Missing observations or actions at an adapter boundary can prevent a valid diagnosis from becoming an executable controller; such cases are implementation or expressiveness limitations, “not negative measurements of the intended intervention.”

### F.2 Human-Guided Progression

Table 17 retains the chronological accepted-portfolio record because it illustrates sequential optimization and the explicit signal-expansion step in Algorithm 1. Each row reports the resulting incumbent, not a gain measured for the named controller in isolation. T4 expands the available signal representation without changing the installed portfolio.

| Round | Change | Training (%) | Dev. (%) |
|---|---|---:|---:|
| T0 | Native harness | 30.03 | 16.67 |
| T1 | Capacity recovery | 33.66 | 19.05 |
| T2 | Missing-identifier recovery | 34.65 | 19.05 |
| T3 | Duplicate-identifier suppression | 38.61 | 22.62 |
| T4 | Expand signals; portfolio unchanged | 38.61 | 22.62 |
| T5 | No-tool-call recovery | 42.24 | 26.19 |
| T6 | No-remaining-slots recovery | 43.56 | 34.52 |
| T7 | Blob-overflow handling | 45.87 | 40.48 |
| T8 | Destructive-clear suppression | 47.52 | 40.48 |
| T9 | Weak-retrieval response | 52.48 | 48.81 |

Table 17 caption: “Human-guided BFCL progression on its development surfaces. These figures are not the blind autonomous portfolio’s test results.”

### F.3 Blind Discovery Outcomes and Limits

The autonomous Opus → Granite result in the main BFCL table is a five-controller portfolio: optimization-set success increases from 30.0% to 37.6%, and test success from 16.7% to 21.4%. MiniMax’s accepted two-controller portfolio increases test success from 42.7% to 46.7%; the Qwen workstream retains 𝐻0.

The human-guided progression yields the larger reported training gain, but its search conditions and evaluation surfaces are distinct, so this difference “is not an estimate of the value of human guidance under a matched optimization budget.”

The blind learner independently identifies a thin-content condition — a vector retrieval returns successfully but provides insufficient usable evidence — motivating a selective cross-container merge before the final response. It also rediscovers an archived no-tool-call controller without being given its earlier condition or policy. The thin-content condition is related to the human-guided weak-retrieval signal, rather than a wholly unrelated failure category.

These examples establish useful autonomous controller discovery while showing why observed search failures must be separated from unavailable adapter signals, incompatible actions, and insufficient execution evidence. The optimization model is used for attribution and proposal offline; the resulting portfolio runs around the fixed host without requiring that model on every task.

**Covers:** Violation-reduction/task-outcome discussion and intervention-frequency ablation (Table 16 referenced), and Appendix F.1–F.3 including Table 17.
