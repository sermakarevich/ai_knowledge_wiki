# **Reproducible** **definitions.** Equations (6)–(7) assume finite

**Reproducible** **definitions.** Equations (6)–(7) assume finite nonnegative semantic check counts and strictly
positive divisors. FDR divisors range from 1 to 795, with a default of 82 for unrepresented families; seven
hygiene-check types are excluded from semantic counts. Valid CTRF grading yields _P/Df_ without upper
clipping or additive smoothing. Both rewards fall back to strict success _S_ = I _{r_ terminal _≥_ 1 _}_ when semantic
grading is unavailable. This success indicator comes from terminal verification, not completion declarations
or the fraction of executed checks passed.

**Calibration** **coverage** **and** **lookup** **tables.** The historical report records 2,087 valid CTRF trials, whereas
the retained 45-family calibration table accounts for 1,834 trials; these populations are not interchangeable.
Unrepresented families use the global fallback. The recalibrated 46-family table contains 2,304 samples.

18

The structured calibration records contain the old and new divisors, per-family sample counts, and source
provenance, including the discrepancy in historical coverage.

**Frozen** **distribution-adaptive** **table.** Calibration trades off suppression of high-scoring failures against
support for useful partial progress. Using trajectories from the first nine recorded steps, we apply the
following rules in priority order:

Calibration condition Divisor update

At least 20 failures with mean reward _≥_ 0 _._ 60 Double the divisor
Otherwise, at least 30 trajectories with mean length _≥_ 60 turns and mean reward Quarter the divisor
in (0 _,_ 0 _._ 40)

Container supply chain family Set to 12, the median
passed-check count among
successful calibration
trajectories

Eight divisors are doubled, nine are quartered, one is newly calibrated, and 28 remain unchanged. This
frozen lookup table defines the offline comparison. The saved Long-Reward RPR-2 launch configuration
selects SPR; matched online comparisons are required to isolate the effect of family calibration.

**Run-specific** **radar** **scaling.** Each profile uses 2,560 trajectories across 46 families, separately from
fixed-trajectory rescoring. Let _N_ ver denote a family’s pooled mean verifier count and _R_ its run-specific mean
reward. We plot _N_ ver _[∗]_ [= 100][ log][(1 +] _[ N]_ [ver][)] _[/]_ [ log][(1 +] _[ N]_ [ver] _[,]_ [max][)] [and] _[R][∗]_ [= 100] _[R/R]_ [max][,] [using] [shared] [maxima]

across profiles for each quantity. Counts and rewards retain different units; polygon area and smoothness do
not quantify variance or fairness.

**Trajectory** **populations** **and** **distribution** **migration.** The behavioral analysis contains 15,211 distinct
trajectories: 14,143 training and 1,068 evaluation trajectories, with 2,999 observed training tasks in the
nominal 3,000-task pool. The principal comparison uses 9,023 baseline and 4,352 later trajectories and
excludes earlier continuation segments. Across 2,802 shared tasks, the mean-length difference is _−_ 23 _._ 63
turns, with a task-bootstrap interval of [ _−_ 25 _._ 09 _, −_ 22 _._ 18].

Mean generated length decreases from 49,391 to 33,110 tokens, mean interaction length decreases from
69.04 to 44.28 turns, and success rises from 21.35% to 28.68%. In the later population, 3,104 failed trajectories
still receive 50.09% of total reward mass. The 748 early-declaration failures are distinct from the 468 failed
trajectories that terminate within ten turns. Across recorded steps 0–16, neither mean length nor mean
reward exhibits a sustained collapse.

**C** **Additional** **TB-GAE** **Derivations** **and** **Checks**

We compare estimators on the same retained chain with matched prefix values, trajectory boundaries, and

causal reward assignments. For a generated-token reference clock ( _γ, λ_ ), define _δj_ [gen] = _r_ ˜ _j_ + _γ_ (1 _−_ _dj_ ) _vj_ +1 _−_ _vj_ .

The TB-GAE recursion can then be rewritten as

[TB] _j_ = _δj_ [gen]

_j_ +1 [+] _[ c][j][,]_ (15)

_A_ [TB]

_j_ [gen] + _γλ_ (1 _−_ _dj_ ) _A_ [TB] _j_

_cj_ = (1 _−_ _dj_ )[(Γ _j_ _−_ _γ_ ) _vj_ +1 + (Γ _j_ Λ _j_ _−_ _γλ_ ) _A_ [TB] _j_ +1 []] _[.]_ (16)

Here _cj_ separates the change in discounting from the change in trace decay within the same recursion; it
neither adds a reward bonus nor subtracts independently computed advantage arrays. Preserving the original
token-time objective when skipping positions instead requires elapsed-position discounts such as _γ_ _[u][j]_ [+1] _[−][u][j]_
and appropriately aggregated rewards [13, 34].

For a complete terminal chain with terminal successor error _eL_ = 0, subtracting true-value residuals from
approximate-value residuals gives Γ _j_ (1 _−_ _dj_ ) _ej_ +1 _−_ _ej_ . At an interior nonterminal position, the coefficient of
_ek_ is _Wj,k−_ 1Γ _k−_ 1(1 _−_ Λ _k−_ 1), yielding Equation (13). When all trace coefficients equal one, only the initial
error term _−ej_ remains.

For square-integrable return _G_ and baseline _V_ under the same sampling distribution, the residual-variance
identity makes covariance explicit:

Var( _G −_ _V_ ) = Var( _G_ ) + Var( _V_ ) _−_ 2 Cov( _G, V_ ) _._ (17)

Return variance and return–value covariance, as well as value variance, determine residual variance. An
action-independent baseline preserves the expected unclipped on-policy Monte Carlo policy gradient when
the sampling policy is the differentiated policy and differentiation can be interchanged with integration

[9, 43].

**Consistency conditions.** Unit clocks with matched values, rewards, and episode endpoints recover standard
GAE at retained generated positions. Adding zero-reward observation nodes leaves TB-GAE unchanged

19

when retained prefix inputs and value predictions are fixed. Computational partitioning preserves the result
when both successor value and successor trace are transported without changing retained inputs. Context
summarization changes retained conditioning and is therefore outside this exact fixed-input invariance.

Reward sums alone are insufficient: with unit clocks, turn rewards 0.10 and 1.00 imply returns 1.10 and 1.00,
whereas moving their sum to termination incorrectly gives 1.10 to the second turn. Computational boundaries
must preserve episode identity, turn structure, and causal reward placement rather than automatically
terminate the episode. These invariances establish estimator properties rather than evidence of deployment
in a particular evaluated checkpoint.

**D** **Conditional** **KL** **Interpretation** **and** **Selection**

For a fixed task, reference trajectory law _P_ ref, reward _R_, and _β_ _>_ 0, assume _Pθ_ _≪_ _P_ ref, 0 _< Zβ_ = E _P_ ref _e_ _[R/β]_ _<_
_∞_, and finite expected reward and KL terms. The reward-tilted law _Qβ_ gives

_Qβ_ = _[P]_ [ref] _Z_ _[e]_ _β_ _[R/β]_ _,_ E _Pθ_ _R −_ _βD_ KL( _Pθ∥P_ ref ) = _β_ log _Zβ_ _−_ _βD_ KL( _Pθ∥Qβ_ ) _._ (18)

Here _Zβ_ normalizes the tilted law. The identity characterizes this KL-regularized objective rather than the
zero-KL clipped PPO objective used here [11].

For fixed accepted native trajectories with parameter-independent environment factors, assume _mj_ selects
all policy-generated decisions and excludes only environment and padding positions. Masked likelihood then
equals forward KL up to a parameter-independent constant:

_−_ E _Q_ clean

_j_

_mj_ log _πθ_ ( _yj_ _| huj_ ) = _D_ KL( _Q_ [clean] _∥Pθ_ ) + constant _._ (19)

Here _Q_ [clean] is the fixed replay distribution, and _huj_ is the public prefix before generated decision _yj_ . Lengthnormalized losses induce a correspondingly reweighted replay distribution. For a represented solution family
with target probability mass _q_ _>_ 0 and policy mass _p_, data processing gives

_D_ KL( _Q_ [clean] _∥Pθ_ ) _≥_ _q_ log( _q/p_ ) + (1 _−_ _q_ ) log[(1 _−_ _q_ ) _/_ (1 _−_ _p_ )] _._ (20)

Boundary terms are interpreted by continuity. For positive target mass, _p →_ 0 penalizes loss of represented
families, but the bound supplies no guarantee of discovering absent families or restoring entropy. Native
replay must preserve the task and protected verifier.

Prospective checkpoint selection requires predefined validation objectives, patience, tolerances, evaluation
frequency, and retention criteria. The reported sequence records retained checkpoints. Repeated selection
using final benchmark feedback would confound learning with test-set adaptation. Conservative policyimprovement arguments likewise distinguish surrogate gain from distribution-shift error [18]. Five stages of
one 27B backbone establish neither a model-size scaling law nor an equal-compute benefit of recursion.

**E** **Supplementary** **Evaluation** **and** **Provenance**

We use the designated stage evaluation ledger as the primary display source and keep historical runs and

the direct-initialization control separate. Our final benchmark protocol reports the arithmetic mean of
three independent evaluation runs (Appendix A). Historical summaries contain heterogeneous repeat counts;
stating the final protocol retroactively supply missing runs or independently recompute their aggregates.
Neither a historical two-run label nor a three-response training-monitor configuration establishes the repeat
count of every historical entry.

For binary success _sir_ _∈{_ 0 _,_ 1 _}_ on task _i_ in run _r_, a complete common set of _n_ tasks and _R_ repeats yields

_s_ �avg = [100] _nR_

_n_ _R_

- 

_i_ =1 _r_ =1

_sir,_ _s_ �pass@R = [100] _n_

_n_

_i_ =1

I _{_ max [= 1] _[}][.]_ (21)

1 _≤r≤R_ _[s][ir]_

Mean@R averages binary attempts.

**LHTB** **process** **reward** **and** **strict** **completion.** We report mean process reward separately from
strict completion at terminal score _≥_ 1 _._ 00. On three complete runs over the same 46 tasks, the mean
completed-task count is _C_ [¯] = [1] �3 �46 _[s][ir]_ [and] [the] [corresponding] [success] [percentage] [is] [100][ ¯] _[C/]_ [46][.] [The]

completed-task count is _C_ [¯] = [1] 3 �3 _r_ =1 �46 _i_ =1 _[s][ir]_ [and] [the] [corresponding] [success] [percentage] [is] [100][ ¯] _[C/]_ [46][.] [The]

stage ledger records completed-task entries of 0/46, 0/46, 2/46, 4/46, and 5/46. The result is a three-run
mean performance for model’s evaluation on LHTB.

**Historical** **task** **coverage.** The nominal historical denominators are 89, 70, 63, and 100 tasks for TerminalBench 2.1, 3.0, 4.0, and Hard, respectively. Earlier records instead use 74 Terminal-Bench 3.0 tasks and
66 Terminal-Bench 4.0 tasks. Task manifests, run-level results, and infrastructure-failure handling must
therefore be reconciled before assuming identical coverage or independently verifying every aggregate against
the final protocol.

[1] 3 �3 _r_ =1

20

**E.1** **Separate** **base-initialized** **comparison**

**Table** **4:** **Direct** **PPO** **primarily** **improves** **Terminal-Bench** **Hard** **within** **the** **observed** **budget.** Rows give
local update steps and columns give measured success percentages.

Terminal-Bench

Terminal-Bench
3.0 4.0

Terminal-Bench
4.0 Hard

Hard

Local step

Terminal-Bench
2.1 3.0

0 47.75 0.00 0.00 32.50
5 47.19 0.71 0.00 33.00
10 49.40 0.00 0.00 33.50
15 47.19 1.43 0.00 38.00
20 48.31 1.43 0.00 39.00

**Initialization Comparison**

**Terminal-Bench 2.1**
100.00

25.00

20.00

15.00

10.00

5.00

0.00

20.00

15.00

10.00

5.00

0.00

**Terminal-Bench 4.0**

|Col1|16|.67|Col4|16.|67|
|---|---|---|---|---|---|
||~~**.10**~~<br>|14|.29<br>14|.29||
|||||||
|||||||
|0.|00<br>0.|00<br>0.|00<br>0.|00<br>0.|00|
|||||||

0 5 10 15 20
Training Step

**Terminal-Bench 3.0**

|7|0.10<br>69|73<br>.10|.04 71|77.<br>.91|53|
|---|---|---|---|---|---|
|4|7.75<br>47|.19<br>49|.40<br>47|.19<br>48|.31|
|||||||

|Col1|Col2|12|.14|14.|29|
|---|---|---|---|---|---|
|**6**|**.80**<br>10|.71<br>|10|.00||
|||||||
|0.|00<br>0.|71<br>0.|00<br>1.|43<br>1.|43|
|0.|00<br>0.|71<br>0.|00<br>1.|||
|||||||

0 5 10 15 20

Training Step

75.00

50.00

25.00

0 5 10 15 20
Training Step
