> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Reproducible Definitions: Equations (6)–(7) Assume Finite Counts and Positive Divisors
**In one sentence:** This chunk fixes reproducible reward, calibration, scaling, population, estimator-derivation, KL-selection, and evaluation-provenance definitions, including finite-count/positive-divisor assumptions for Equations (6)–(7), frozen divisor-update rules, run-specific radar normalization, TB-GAE/conditional-KL identities, and supplementary evaluation aggregates.
## Key points
- Equations (6)–(7) assume finite nonnegative semantic check counts and strictly positive divisors; FDR divisors range from 1 to 795 with default 82 for unrepresented families, seven hygiene-check types are excluded from semantic counts, valid CTRF grading yields _P/Df_ without upper clipping or additive smoothing, and both rewards fall back to strict success _S_ = I_{r terminal ≥ 1} when semantic grading is unavailable.
- Calibration coverage is not interchangeable: 2,087 valid CTRF trials versus 1,834 trials in the retained 45-family table, unrepresented families use the global fallback, and the recalibrated 46-family table contains 2,304 samples with old/new divisors, per-family counts, and source provenance.
- The frozen distribution-adaptive table is built from trajectories from the first nine recorded steps with priority-ordered rules — double the divisor for ≥20 failures with mean reward ≥ 0.60, otherwise quarter it for ≥30 trajectories with mean length ≥ 60 turns and mean reward in (0, 0.40), and set container-supply-chain family to 12 — yielding 8 doubled, 9 quartered, 1 newly calibrated, and 28 unchanged.
- Run-specific radar scaling uses 2,560 trajectories across 46 families with pooled family mean verifier count _N_ver_ and run-specific mean reward _R_, plotting _N_ver[*] = 100 log(1 + N_ver)/log(1 + N_ver,max)_ and _R[*] = 100 R/R_max_ with shared maxima, while counts and rewards retain different units and polygon area/smoothness do not quantify variance or fairness.
- The behavioral analysis contains 15,211 distinct trajectories (14,143 training and 1,068 evaluation; 2,999 observed training tasks in the nominal 3,000-task pool); the principal comparison uses 9,023 baseline and 4,352 later trajectories with mean-length difference −23.63 turns and task-bootstrap interval [−25.09, −22.18].
- Mean generated length falls from 49,391 to 33,110 tokens, mean interaction length from 69.04 to 44.28 turns, and success rises from 21.35% to 28.68%; in the later population 3,104 failed trajectories still receive 50.09% of total reward mass, 748 early-declaration failures are distinct from 468 failed trajectories terminating within ten turns, and across recorded steps 0–16 neither mean length nor mean reward exhibits sustained collapse.
- Estimator and selection appendices state TB-GAE recursion/correction identities (15)–(16), residual-variance identity (17), consistency/invariance conditions, conditional-KL tilted-law/masked-likelihood/data-processing bounds (18)–(20), and evaluation rules including three-run arithmetic means, mean@R/pass@R definitions (21), LHTB completed-task ledger entries, historical denominators, and a direct-PPO Table 4 control.
---
## Reproducible definitions
**Covers:** Equations (6)–(7) assumptions through strict-success fallback

> "Equations (6)–(7) assume finite nonnegative semantic check counts and strictly positive divisors."

- FDR divisors range from 1 to 795, with a default of 82 for unrepresented families.
- Seven hygiene-check types are excluded from semantic counts.
- Valid CTRF grading yields _P/Df_ without upper clipping or additive smoothing.
- Both rewards fall back to strict success _S_ = I_{r terminal ≥ 1} when semantic grading is unavailable.
- Verbatim: "This success indicator comes from terminal verification, not completion declarations or the fraction of executed checks passed."

## Calibration coverage and lookup tables
**Covers:** historical report versus retained/recalibrated tables

- Historical report records 2,087 valid CTRF trials.
- Retained 45-family calibration table accounts for 1,834 trials.
- Verbatim: "these populations are not interchangeable."
- Unrepresented families use the global fallback.
- Recalibrated 46-family table contains 2,304 samples.
- Structured calibration records contain old and new divisors, per-family sample counts, and source provenance, including the discrepancy in historical coverage.

## Frozen distribution-adaptive table
**Covers:** calibration tradeoff and priority-ordered divisor updates

Verbatim tradeoff: "Calibration trades off suppression of high-scoring failures against support for useful partial progress."

Using trajectories from the first nine recorded steps, rules in priority order:

| Calibration condition | Divisor update |
|---|---|
| At least 20 failures with mean reward ≥ 0.60 | Double the divisor |
| Otherwise, at least 30 trajectories with mean length ≥ 60 turns and mean reward in (0, 0.40) | Quarter the divisor |
| Container supply chain family | Set to 12, the median passed-check count among successful calibration trajectories |

- Outcome: eight divisors are doubled, nine are quartered, one is newly calibrated, and 28 remain unchanged.
- This frozen lookup table defines the offline comparison.
- Verbatim: "The saved Long-Reward RPR-2 launch configuration selects SPR; matched online comparisons are required to isolate the effect of family calibration."

## Run-specific radar scaling
**Covers:** 2,560-trajectory profiles and shared-maxima normalization

- Each profile uses 2,560 trajectories across 46 families, separately from fixed-trajectory rescoring.
- Let _N_ver_ denote a family's pooled mean verifier count and _R_ its run-specific mean reward.
- Plot _N_ver[*] = 100 log(1 + N_ver)/log(1 + N_ver,max)_ and _R[*] = 100 R/R_max_, using shared maxima across profiles for each quantity.
- Verbatim: "Counts and rewards retain different units; polygon area and smoothness do not quantify variance or fairness."

## Trajectory populations and distribution migration
**Covers:** 15,211-trajectory behavioral analysis and shared-task comparison

- Behavioral analysis contains 15,211 distinct trajectories: 14,143 training and 1,068 evaluation trajectories.
- 2,999 observed training tasks in the nominal 3,000-task pool.
- Principal comparison uses 9,023 baseline and 4,352 later trajectories and excludes earlier continuation segments.
- Across 2,802 shared tasks, mean-length difference is −23.63 turns, with task-bootstrap interval [−25.09, −22.18].
- Mean generated length decreases from 49,391 to 33,110 tokens.
- Mean interaction length decreases from 69.04 to 44.28 turns.
- Success rises from 21.35% to 28.68%.
- In the later population, 3,104 failed trajectories still receive 50.09% of total reward mass.
- The 748 early-declaration failures are distinct from the 468 failed trajectories that terminate within ten turns.
- Across recorded steps 0–16, neither mean length nor mean reward exhibits a sustained collapse.

## C Additional TB-GAE derivations and checks
**Covers:** Appendix C, Equations (15)–(17) and consistency conditions

Estimators are compared on the same retained chain with matched prefix values, trajectory boundaries, and causal reward assignments. For a generated-token reference clock (_γ, λ_), define _δj_[gen] = _r̃_j_ + _γ_(1 − _d_j_)_v_j+1_ − _v_j_.

TB-GAE recursion:

```text
A[TB]_j = δj[gen] + c_j + γλ(1 − d_j) A[TB]_{j+1}  (15)
c_j = (1 − d_j)[(Γ_j − γ) v_{j+1} + (Γ_j Λ_j − γλ) A[TB]_{j+1}]  (16)
```

- Verbatim: "Here _c_j_ separates the change in discounting from the change in trace decay within the same recursion; it neither adds a reward bonus nor subtracts independently computed advantage arrays."
- Preserving the original token-time objective when skipping positions instead requires elapsed-position discounts such as _γ_{u_j+1 − u_j}_ and appropriately aggregated rewards [13, 34].
- For a complete terminal chain with terminal successor error _e_L_ = 0, subtracting true-value residuals from approximate-value residuals gives _Γ_j_(1 − _d_j_)_e_{j+1}_ − _e_j_.
- At an interior nonterminal position, the coefficient of _e_k_ is _W_{j,k−1}Γ_{k−1}_(1 − _Λ_{k−1}_), yielding Equation (13).
- When all trace coefficients equal one, only the initial error term −_e_j_ remains.
- For square-integrable return _G_ and baseline _V_ under the same sampling distribution:

```text
Var(G − V) = Var(G) + Var(V) − 2 Cov(G, V).  (17)
```

- Return variance and return–value covariance, as well as value variance, determine residual variance.
- An action-independent baseline preserves the expected unclipped on-policy Monte Carlo policy gradient when the sampling policy is the differentiated policy and differentiation can be interchanged with integration [9, 43].

Consistency conditions:

- Unit clocks with matched values, rewards, and episode endpoints recover standard GAE at retained generated positions.
- Adding zero-reward observation nodes leaves TB-GAE unchanged when retained prefix inputs and value predictions are fixed.
- Computational partitioning preserves the result when both successor value and successor trace are transported without changing retained inputs.
- Verbatim: "Context summarization changes retained conditioning and is therefore outside this exact fixed-input invariance."
- Reward sums alone are insufficient: with unit clocks, turn rewards 0.10 and 1.00 imply returns 1.10 and 1.00, whereas moving their sum to termination incorrectly gives 1.10 to the second turn.
- Computational boundaries must preserve episode identity, turn structure, and causal reward placement rather than automatically terminate the episode.
- Verbatim: "These invariances establish estimator properties rather than evidence of deployment in a particular evaluated checkpoint."

## D Conditional KL interpretation and selection
**Covers:** Appendix D, Equations (18)–(20) and checkpoint-selection caveats

For fixed task, reference trajectory law _P_ref_, reward _R_, and _β_ > 0, assume _P_θ_ ≪ _P_ref_, 0 < _Z_β_ = E_{P_ref}_e^{R/β}_ < ∞, and finite expected reward and KL terms. The reward-tilted law _Q_β_ gives:

```text
Q_β = P_ref e^{R/β} / Z_β, E_{P_θ} R − β D_KL(P_θ ∥ P_ref) = β log Z_β − β D_KL(P_θ ∥ Q_β).  (18)
```

- _Z_β_ normalizes the tilted law.
- Verbatim: "The identity characterizes this KL-regularized objective rather than the zero-KL clipped PPO objective used here [11]."
- For fixed accepted native trajectories with parameter-independent environment factors, assume _m_j_ selects all policy-generated decisions and excludes only environment and padding positions. Masked likelihood then equals forward KL up to a parameter-independent constant:

```text
−E_{Q_clean} Σ_j m_j log π_θ(y_j | h_uj) = D_KL(Q_clean ∥ P_θ) + constant.  (19)
```

- Here _Q_clean_ is the fixed replay distribution, and _h_uj_ is the public prefix before generated decision _y_j_.
- Length-normalized losses induce a correspondingly reweighted replay distribution.
- For a represented solution family with target probability mass _q_ > 0 and policy mass _p_, data processing gives:

```text
D_KL(Q_clean ∥ P_θ) ≥ q log(q/p) + (1 − q) log[(1 − q)/(1 − p)].  (20)
```

- Boundary terms are interpreted by continuity.
- For positive target mass, _p_ → 0 penalizes loss of represented families, but the bound supplies no guarantee of discovering absent families or restoring entropy.
- Native replay must preserve the task and protected verifier.
- Prospective checkpoint selection requires predefined validation objectives, patience, tolerances, evaluation frequency, and retention criteria.
- The reported sequence records retained checkpoints.
- Verbatim: "Repeated selection using final benchmark feedback would confound learning with test-set adaptation."
- Conservative policy-improvement arguments likewise distinguish surrogate gain from distribution-shift error [18].
- Five stages of one 27B backbone establish neither a model-size scaling law nor an equal-compute benefit of recursion.

## E Supplementary evaluation and provenance
**Covers:** Appendix E through E.1, Equation (21) and Table 4

- Designated stage evaluation ledger is the primary display source; historical runs and the direct-initialization control are kept separate.
- Final benchmark protocol reports the arithmetic mean of three independent evaluation runs (Appendix A).
- Historical summaries contain heterogeneous repeat counts.
- Verbatim caveat: historical summaries do not retroactively supply missing runs or independently recompute their aggregates under the final protocol.
- Neither a historical two-run label nor a three-response training-monitor configuration establishes the repeat count of every historical entry.
- For binary success _s_ir_ ∈ {0, 1} on task _i_ in run _r_, a complete common set of _n_ tasks and _R_ repeats yields Equation (21) for mean@R and pass@R; mean@R averages binary attempts.

LHTB process reward and strict completion:

- Mean process reward is reported separately from strict completion at terminal score ≥ 1.00.
- On three complete runs over the same 46 tasks, the stage ledger records completed-task entries of 0/46, 0/46, 2/46, 4/46, and 5/46.
- The result is a three-run mean performance for the model's evaluation on LHTB.

Historical task coverage:

- Nominal historical denominators are 89, 70, 63, and 100 tasks for TerminalBench 2.1, 3.0, 4.0, and Hard, respectively.
- Earlier records instead use 74 Terminal-Bench 3.0 tasks and 66 Terminal-Bench 4.0 tasks.
- Verbatim: "Task manifests, run-level results, and infrastructure-failure handling must therefore be reconciled before assuming identical coverage or independently verifying every aggregate against the final protocol."

### E.1 Separate base-initialized comparison
**Covers:** Table 4 direct-PPO control

Table 4: "Direct PPO primarily improves Terminal-Bench Hard within the observed budget. Rows give local update steps and columns give measured success percentages."

| Local step | Terminal-Bench 2.1 | Terminal-Bench 3.0 | Terminal-Bench 4.0 | Hard |
|---:|---:|---:|---:|---:|
| 0 | 47.75 | 0.00 | 0.00 | 32.50 |
| 5 | 47.19 | 0.71 | 0.00 | 33.00 |
| 10 | 49.40 | 0.00 | 0.00 | 33.50 |
| 15 | 47.19 | 1.43 | 0.00 | 38.00 |
| 20 | 48.31 | 1.43 | 0.00 | 39.00 |

- The chunk's embedded chart/table extraction around Table 4 is garbled/partial, so only the five tabular rows above are reproduced as explicit numeric claims; surrounding fragments are not interpreted as additional results.

**Covers:** chunk 07-reproducible-definitions-equations-6-7-assume-fi; reproducible definitions, calibration coverage/lookup tables, frozen distribution-adaptive table, run-specific radar scaling, trajectory populations/migration, Appendix C TB-GAE derivations, Appendix D conditional-KL interpretation/selection, and Appendix E–E.1 supplementary evaluation/provenance including Table 4.
