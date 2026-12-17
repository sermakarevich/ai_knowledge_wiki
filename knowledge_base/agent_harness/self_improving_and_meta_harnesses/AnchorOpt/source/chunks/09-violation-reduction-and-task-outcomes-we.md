# Violation reduction and task outcomes. We

Violation reduction and task outcomes. We use 140 training and 60 test tasks, with two evaluations
per task. Table 16 separates violations from completion metrics. Total violations decrease on both
splits, but solve rate and perfect solve rate are unchanged; training accuracy decreases slightly. The
experiment therefore demonstrates selective mitigation of a local constraint failure, not comprehensive constraint enforcement or an increase in task completion.

Intervention-frequency ablation. On training episodes, the one-shot policy removes 188 length violations while introducing 23 redundant identical tool calls. Firing on every eligible turn removes 326
length violations but introduces 409 redundant calls. The additional violation reduction therefore incurs considerably more execution waste. This is a focused illustration of the need to evaluate down

AnchorOpt: Structured Runtime Optimization 27

Round Change Training (%) Dev. (%)

T0 Native harness 30.03 16.67
T1 Capacity recovery 33.66 19.05
T2 Missing-identifier recovery 34.65 19.05
T3 Duplicate-identifier suppression 38.61 22.62
T4 Expand signals; portfolio unchanged 38.61 22.62
T5 No-tool-call recovery 42.24 26.19
T6 No-remaining-slots recovery 43.56 34.52
T7 Blob-overflow handling 45.87 40.48
T8 Destructive-clear suppression 47.52 40.48
T9 Weak-retrieval response 52.48 48.81

Table 17. Human-guided BFCL progression on its development surfaces. These figures are not the blind autonomous
portfolio’s test results.

stream task value and intervention cost jointly, rather than optimizing the number of local violations
prevented.

The controller targets one observable condition and leaves other constraint classes unresolved. Its
two evaluations per task use a deterministic single-worker setup; these repeated records should not
be mistaken for a resampling-based estimate of generalization.

F Autonomous and Human-Guided Controller Discovery

F.1 Protocol and Distinct Roles

The human-guided BFCL progression uses author input to identify conditions and draft interventions
from residual trajectories; the runtime still evaluates executable activation and promotes controllers
against the current incumbent. The blind autonomous progression withholds earlier controller identities, conditions, policies, and measured gains from the learner. It may reuse matching frozen native
trajectories, but must propose and evaluate new controllers through the live adapter. These are different learning conditions: the earlier human-guided progression is not folded into the blind autonomous
portfolio, and its development results are not an independent test comparison with the autonomous
arm.

An acceptance audit distinguishes a proposed controller, one that is feasible and installed, one that
executes a non-NoOp action, and one that satisfies downstream acceptance criteria. Missing observations or actions at an adapter boundary can prevent a valid diagnosis from becoming an executable
controller. Such cases are implementation or expressiveness limitations, not negative measurements
of the intended intervention.

F.2 Human-Guided Progression

Table 17 retains the chronological _accepted-portfolio_ record because it illustrates the sequential optimization and explicit signal-expansion step in Algorithm 1. Each row reports the resulting incumbent,
not a gain measured for the named controller in isolation. T4 expands the available signal representation without changing the installed portfolio.

F.3 Blind Discovery Outcomes and Limits

The autonomous Opus → Granite result in the main BFCL table is a five-controller portfolio:
optimization-set success increases from 30.0% to 37.6%, and test success from 16.7% to 21.4%.
MiniMax’s accepted two-controller portfolio increases test success from 42.7% to 46.7%; the Qwen
workstream retains 𝐻0. The human-guided progression yields the larger reported training gain, but

AnchorOpt: Structured Runtime Optimization 28

its search conditions and evaluation surfaces are distinct, so this difference is not an estimate of the
value of human guidance under a matched optimization budget.

The blind learner independently identifies a thin-content condition: a vector retrieval returns successfully but provides insufficient usable evidence, motivating a selective cross-container merge before the final response. It also rediscovers an archived no-tool-call controller without being given its
earlier condition or policy. The thin-content condition is related to the human-guided weak-retrieval
signal, rather than a wholly unrelated failure category. These examples establish useful autonomous
controller discovery while also showing why observed search failures must be separated from unavailable adapter signals, incompatible actions, and insufficient execution evidence. The optimization
model is used for attribution and proposal offline; the resulting portfolio runs around the fixed host
without requiring that model on every task.
