# Terminal-RSI: Recursive Self-Improving Terminal Agents via Recursive Self-Rewrite and Policy-Refine
> PDF original (not vendored, >2 MB): https://arxiv.org/pdf/2610.22192
Source: https://arxiv.org/pdf/2610.22192
Kind: pdf
Fetched: 2026-12-10T16:37:09.402983+00:00
Tool: pdfparse



**1** **Introduction**


Terminal agents are evaluated by persistent changes to an executable environment. Benchmarks such as
SWE-bench and Terminal-Bench require repository inspection, dependency repair, and recovery to culminate
in a state that passes a protected verifier [17, 28]. Long-Horizon-Terminal-Bench extends this challenge
to long dependency chains, where substantial local progress need not produce a single complete solution

[22]. Learning must therefore connect successful exploration to reproducible execution and connect delayed
verification to the decisions that made it possible. Neither fluent plans nor an increasing count of locally
passed checks alone closes this loop.

A first obstacle is _temporal_ _dilation_ : the clock of token generation differs from the clock of environmental
change. Hundreds of tokens can express one shell action, while thousands of observation tokens introduce no
additional policy decisions. When GAE traverses an interleaved token chain, repeated discount and trace
factors attenuate distant credit according to textual length [13, 34]. Masking observations from the policy
loss does not remove their recursion nodes. Two executions with the same decisions and terminal outcome
can thus receive different credit simply because one produces more verbose logs. Long contexts also motivate
chunking and summarization, but these operations are different: splitting an unchanged chain permits exact
boundary transport, whereas summarization changes the conditioning history and may remove details needed
for future decisions.

A second obstacle is _value_ _drift_ _across_ _recursive_ _supervision_ . Repository-grounded trajectories, environment
inversion, and task synthesis broaden executable supervision [25, 31, 45]. **Recursive** **Self-Rewrite** **(RSR)**
transfers complementary-harness discoveries through runbook planning, leakage review, and fresh public
execution [23]. Rewriting changes which actions the actor prefers and therefore which histories its critic
encounters. Subsequent reinforcement changes these distributions again; reward recalibration additionally
changes the return being predicted. Resetting the critic discards learned outcome structure, whereas
transferring it without calibration can retain systematic prediction errors.

Reward alignment introduces a related difficulty. Terminal task families expose different numbers of
semantic checks, and a failed trajectory can accumulate many passing checks without satisfying the complete
execution contract. A single global scale can overemphasize families with large verifiers; a purely proportional
progress reward can continue to favor incomplete behavior after the policy becomes capable of strict success.
Our fixed-trajectory analysis makes this distinction concrete: under the earlier reward, failures receive 50.09%
of total reward mass, and some failures pass every executed scenario check but miss the terminal gate. The
objective is not to eliminate partial credit, which supports exploration, but to keep such credit subordinate
to verified completion as training progresses.

We introduce **Terminal-RSI**, alternating actor-only RSR with critic-inheriting **Recursive** **Policy-Refine**
**(RPR)** . Starting from the RSR-1 actor and a **Warm-up** **Critic** **Model**, RPR coordinates phase-local value

calibration with reward evolution and a lower actor-rate reduction in the second cycle. We build on T1
terminal infrastructure, PPO, GAE, and value-preparation precedents [35, 46, 49, 50]. Their recursive coupling
is the focus: supervised transitions preserve critic weights, and each new policy-refinement phase adapts
inherited values before joint optimization. Asynchronous execution further requires distinguishing pipeline
scheduling from the likelihood mismatch induced by policy updates and training–inference implementation
differences [47].


**Contributions.**
(i) **A** **recursive** **actor–critic** **framework.** We specify Base, RSR-1, RPR-1, RSR-2, and RPR-2 through

verified rewriting, critic handoff, and phase-adaptive optimization. The initial critic-only epoch and
four-update phase-local calibrations serve distinct roles, preserving useful return structure without
assuming that values remain calibrated after each actor transition.
(ii) **Credit** **assignment** **and** **reward** **evolution.** **Turn-Boundary** **Skip-Observation** **GAE** **(TB-**

**GAE)** retains token-specific baselines while applying decay across turns. We characterize fixed-input
continuation, truncation error, and conditional variance. **Family** **Dense** **Reward** **(FDR)** calibrates
family progress; **Success-Prioritized** **Reward** **(SPR)** separates strict success from bounded partial
credit. Independent rescoring reduces failed reward share from 50.09% to 28.72%, preserving outcome
labels across reward variants and isolating their allocation of credit.
(iii) **Extensive** **evaluation** **cross** **multiple** **terminal** **benchmarks.** **Terminal-RSI-27B** reaches **50.58%**

four-suite mean success, up 29.90 and 16.33 percentage points over Base and RSR-1. LHTB reaches **0.37**
process reward and **5/46** strict completions; SWR100 doubles to **6.00%** .


2

#### Terminal-RSI:.Overall.Framework







![](../images/source-p3-1.png)















**Figure** **2:** **The** **recursive** **loop** **carries** **critic** **weights** **through** **supervised** **transitions.** Blue blocks distinguish
actor-only RSR from joint actor–critic RPR; the bypass preserves the critic, and feedback returns the retained policy
to the next cycle. The initial actor is RSR-1; Warm-up Critic Model denotes the prepared value network.


**2** **Terminal-RSI** **Method**


**2.1** **Interaction,** **supervision,** **and** **parameter** **handoff**

Let _x_ _∼D_ specify a task, sandbox, and protected verifier, with public instruction _x_ pub. Given history
_ht_ = ( _x_ pub _, o_ 0 _, a_ 0 _, . . ., ot_ ), the actor samples _at_ _∼_ _πθ_ ( _· | ht_ ) and the environment returns _ot_ +1. For _T_ turns,
the trajectory law factors into actor decisions and environment transitions:



_Pθ_ ( _τ_ _| x_ ) = _P_ ( _o_ 0 _| x_ )



_T −_ 1



_t_ =0



_πθ_ ( _at_ _| ht_ ) _P_ ( _ot_ +1 _| ht, at_ ) _._ (1)



Strict success _S_ _∈{_ 0 _,_ 1 _}_ requires the complete protected verifier rather than an agent declaration or a subset
of passed checks. We follow T1’s Token-In, Token-Out contract to preserve sampled output-token identities
and mask observations from direct policy loss; reconstructed histories can still differ in conditioning [46].

**Verified** **rewriting.** Following Li et al. [23], discovery retains ( _x, τ, H_ ) generated by the retained actor
_θk_ [+] [under] [harness] _[H]_ _[∈H]_ [only] [when] _[V][x]_ [(] _[τ]_ [)] [=] [1][.] [The] [planner] [receives] _[p]_ [plan] [=] _[I]_ [plan] _[ ⊕]_ _[x]_ [pub] _[ ⊕C]_ [(] _[τ]_ [)][,] [where]

_⊕_ concatenates inputs and _C_ removes harness-control messages. A reviewer seeing only the public task
and runbook applies the binary schema, artifact, and compatibility gate _q_ ( _x, b_ ). Let _Ek_ ( _x, b_ ) denote fresh
execution by _θk_ [+] [under] [target] [harness] _[H]_ [0][,] [with] [private] [guidance] _[I]_ [exec] _[⊕]_ _[x]_ [pub] _[⊕]_ _[b]_ [;] _[a][x]_ [(] _[τ]_ [)] [=] _[V][x]_ [(] _[τ]_ [)] _[q]_ [leak][(] _[τ]_ [)]

combines verification and leakage screening. Accepted replay and actor-only supervision are



_bℓ_ _∼_ _πθk_ + [(] _[· |][ p]_ [plan][)] _[,]_



_τ_  - _ℓm_ _∼_ _Ek_ ( _x, bℓ_ ) _,_ _q_ ( _x, bℓ_ ) = 1 _,_

_Q_ [clean] _k_ = Unif _{P_ ( _τ_ - _ℓm_ ) : _ax_ ( _τ_ - _ℓm_ ) = 1 _},_ (2)



_L_ RSR( _θ_ ) = _−_ E _Q_ clean _k_






_j_



_mj_ log _πθ_ ( _yj_ _| hj_ ) _._ (3)



Here _ℓ_ _≤_ _K_ and _m ≤_ _M_ index runbooks and execution repeats; _P_ removes private runbooks and reviewer
dialogue. Uniform sampling preserves the accepted multiset’s multiplicities. For nonempty _Q_ [clean] _k_, _mj_ _∈{_ 0 _,_ 1 _}_

selects generated decisions _yj_ with public prefixes _hj_, while critic weights remain fixed. The forward-KL
interpretation requires Appendix D’s native-replay and masking assumptions.

**Critic** **initialization** **and** **transfer.** One SWR epoch with the RSR-1 actor frozen prepares the **Warm-up**
**Critic** **Model**, _ϕ_ seed, for RPR-1. RPR-2 inherits the retained RPR-1 critic through actor-only RSR-2,
building on value-preparation precedents [46, 49, 50]. Retained parameters ( _θk_ [+] _[, ϕ]_ _k_ [+][)][ initialize the next rewrite]

and critic calibration, keeping the actor fixed during value updates:




[clean] _k_ ) _, ϕ_ [+] _k_



( _θ_ [0]



_k_ [0] +1 _[, ϕ]_ [0] _k_




[0] _k_ +1 [) = (RSR(] _[θ]_ _k_ [+]



_k_ [+] _[, Q]_ _k_ [clean]



_k_ [)] _[,]_



_ϕ_ [warm]




[warm] _k_ +1 [= Warmup] 4 [(] _[ϕ]_ [0] _k_




[0] _k_ +1 [;] _[ θ]_ _k_ [0]



_k_ +1 [fixed][)] _[.]_ (4)



Thus ∆ _ϕ|_ RSR = 0. Each RPR phase recalibrates the critic with its actor frozen before joint updates; these
four updates are distinct from the initial full epoch. Weight transfer preserves learned return structure
without assuming continued calibration after policy and reward changes.


3

##### Terminal-RSI:.Single.Recursive.Step



![](../images/source-p4-1.png)



























**Figure** **3:** **Rewriting** **and** **policy** **refinement** **update** **different** **parameters.** The left branch discovers, rewrites,
and verifies actor demonstrations; Recursive Policy-Refine (RPR) combines inherited values, reward calibration, and
Turn-Boundary Skip-Observation GAE (TB-GAE). Phase-local critic calibration comprises four critic-only updates
before joint training, not before each PPO minibatch.


**Policy** **refinement.** For generated positions _uj_ in phase _k_, define the actor- and reward-dependent value:



_q−_ 1



_i_ = _j_



� _rq_ [(] _[k]_ [)]







_Vk_ _[π]_ [(] _[h][u]_ _j_ [) =][ E] _[π]_ _θk_



 _L−_ 1

 


_q_ = _j_













_huj_  _._ (5)
������



Γ _i_ (1 _−_ _di_ )



_q_



Here _L_ counts generated tokens, distinct from _T_ interaction turns and _M_ execution repeats. Section 2.3
defines Γ _i_, termination indicator _di_, and turn mapping _t_ ( _j_ ). The reward module supplies _r_ - [(] _[k]_ [)] ; TB-GAE
supplies advantages and targets for joint PPO updates.


**2.2** **Reward** **evolution:** **family** **calibration** **and** **success** **prioritization**


**FDR** **calibrates** **partial** **progress;** **SPR** **separates** **strict** **success** **from** **bounded** **partial** **credit.**


Let _P_ _≥_ 0 count passed non-hygiene checks, _S_ _∈{_ 0 _,_ 1 _}_ indicate strict terminal success, and _f_ identify the
task family. Both rewards use valid Common Test Report Format (CTRF) grading or fall back to _S_ .


**Family** **Dense** **Reward** **(FDR).** FDR normalizes progress by _Df_ = _q_ 0 _._ 90( _N_ _| f_ ) _>_ 0, the historical family
quantile of total non-hygiene calibration checks _N_, with fallback 82:



_R_ FDR =




max( _P/Df_ _,_ 0 _._ 00) _,_ if the verification report is valid _,_
(6)
_S,_ otherwise _._



Divisors are frozen within a phase. For valid grading, the lower bound is redundant under _P_ _≥_ 0; FDR
has constant marginal credit 1 _/Df_, no separate completion bonus, and no uniform upper bound over check
counts. Appendix B details the calibration population and family table.


**Success-Prioritized** **Reward** **(SPR).** In 4,352 audited trajectories, failures receive 50.09% of FDR reward
mass; 158 failures score at least one, and 48 pass every executed scenario check but fail the terminal gate.
This proxy–outcome mismatch motivates success prioritization and bounded partial credit [2]:



_Df_ _[′]_ _[>]_ [ 0] _[.]_ (7)



_R_ SPR =








_P_
_S_ +
_P_ + _D_ _[′]_



_,_ if the verification report is valid _,_



_f_



 _S,_ otherwise _,_



Offline recalibration doubles divisors for high-reward-failure families and quarters them for long, low-reward
families, with failure suppression taking precedence (Appendix B). The resulting lookup is frozen within
phase; it introduces neither per-batch normalization nor a current-trajectory length bonus.
**Ordering** **and** **stability.** SPR’s progress term _gf_ ( _P_ ) = _P/_ ( _P_ + _D_ _[′]_ [)] [has] _[g][′]_ [(] _[P]_ [) =] _[ D][′]_ _[/]_ [(] _[P]_ [+] _[ D][′]_ [)][2] _[>]_ [ 0] [and]



**Ordering** **and** **stability.** SPR’s progress term _gf_ ( _P_ ) = _P/_ ( _P_ + _Df_ _[′]_ [)] [has] _[g]_ _f_ _[′]_ [(] _[P]_ [) =] _[ D]_ _f_ _[′]_ _[/]_ [(] _[P]_ [+] _[ D]_ _f_ _[′]_ [)][2] _[>]_ [ 0] [and]

_g_ _[′′]_ [(] _[P]_ [)] [=] _[−]_ [2] _[D][′]_ _[/]_ [(] _[P]_ [+] _[ D][′]_ [)][3] _[<]_ [0][.] [Every] [failure] [scores] [below] [one] [and] [every] [success] [at] [least] [one;] [matched]



_f_ _[′]_ [)] [has] _[g][′]_



_f_ _[′]_ [(] _[P]_ [) =] _[ D][′]_



_f_ _[′]_ _[/]_ [(] _[P]_ [+] _[ D][′]_



_gf_ _[′′]_ [(] _[P]_ [)] [=] _[−]_ [2] _[D]_ _f_ _[′]_ _[/]_ [(] _[P]_ [+] _[ D]_ _f_ _[′]_ [)][3] _[<]_ [0][.] [Every] [failure] [scores] [below] [one] [and] [every] [success] [at] [least] [one;] [matched]

counts, family, and report validity give success exactly one extra unit. There is no uniform positive margin,



_f_ _[′′]_ [(] _[P]_ [)] [=] _[−]_ [2] _[D][′]_



_f_ _[′]_ _[/]_ [(] _[P]_ [+] _[ D][′]_



4

nor equivalence to maximizing success probability or potential-based policy invariance [29]. The bound
0 _≤_ _R_ SPR _<_ 2 implies reward variance at most one, not lower gradient variance or convergence.
Both rewards are computed at rollout completion: density means progress resolution, unlike step-level
reasoning supervision [24]. Credit assignment must preserve each reward’s causal location and multiplicity.


**2.3** **TB-GAE:** **turn-boundary** **credit** **assignment**

Standard GAE uses _δi_ = _ri_ + _γ_ (1 _−_ _di_ ) _Vi_ +1 _−_ _Vi_ and _Ai_ = _δi_ + _γλ_ (1 _−_ _di_ ) _Ai_ +1 [34]. Observation nodes
introduce decay without policy decisions, even when their losses are masked. SAO skips observation gaps;
TB-GAE adds a turn-boundary clock and fixed-input cross-partition continuation [13].

TB-GAE links generated positions _uj_ with pre-token values _vj_ = _V_ ( _huj_ ), turn IDs _t_ ( _j_ ), and causally
assigned rewards _r_ ˜ _j_ . Observations condition values but are not recursion nodes. The clock is



(Γ _j,_ Λ _j_ ) =




(1 _,_ 1) _,_ _t_ ( _j_ + 1) = _t_ ( _j_ ) _,_
(8)
( _γ_ turn _, λ_ turn) _,_ _t_ ( _j_ + 1) = _t_ ( _j_ ) _._



Here 0 _≤_ _γ_ turn _, λ_ turn _≤_ 1, _dj_ marks true termination, and _wj_ = Γ _j_ Λ _j_ (1 _−_ _dj_ ). At termination use zero
successor value and trace, with Γ _j_ = Λ _j_ = 1 without querying a nonexistent turn. The recursion is


_δj_ [TB] = _r_ ˜ _j_ + Γ _j_ (1 _−_ _dj_ ) _vj_ +1 _−_ _vj,_



_A_ [TB]




[TB] _j_ = _δj_ [TB]



_j_ [TB] + _wjA_ [TB] _j_



_j_ +1 _[.]_ (9)




[TB] _j_ + _vj_, weights _Wj,k_ = [�] _i_ _[k]_ = _[−]_ _j_ [1]



With target _G_ [�] _j_ = _A_ [TB] _j_



_i_ = _j_ _[w][i]_ [,] [empty] [products] [one,] [and] [terminal] _[v][L]_ [=] _[ A][L]_ [= 0][,]



_A_ [TB] _j_ =



_L−_ 1



_k_ = _j_



_Wj,kδk_ [TB] _[.]_ (10)



Crossing _B_ turn boundaries gives attenuation ( _γ_ turn _λ_ turn) _[B]_ for fixed retained inputs, independently of
observation length or within-turn token count. Changing clocks removes text-length-driven decay but also
changes the discounted objective.

**Prefix** **sensitivity** **and** **sparse** **feedback.** If turn _t_ has reward _rt_ only at its final generated token, let _n_
start the next turn and _dt_ mark current-turn termination. Telescoping within the turn yields


_Ut_ = _rt_ + _γ_ turn(1 _−_ _dt_ )( _vn_ + _λ_ turn _An_ ) _,_

(11)
_Aj_ = _Ut −_ _vj,_ _G_               - _j_ = _Ut._


Distinct _vj_ give prefix-specific advantages despite a shared return. Terminal successor terms vanish; each
reward occurs once. Unit clocks yield _Aj_ = [�] _q_ _[L]_ = _[−]_ _j_ [1] _[r]_ [˜] _[q][ −]_ _[v][j]_ [on] [complete] [episodes,] [matching] [standard] [GAE]

only when inputs, values, reward placement, and endpoints agree.

**Exact** **cross-chunk** **continuation.** Keeping the value bootstrap but resetting the trace at _b_ loses




[full] _j_ _−_ _A_ [cut] _j_



_A_ [full]




[cut] _j_ = _Wj,b_ +1 _A_ [full] _b_



_b_ +1 _[.]_ (12)



Exact continuation requires both _vb_ +1 and _Ab_ +1, or an unsplit reverse scan. Task-defined terminal budgets
set _d_ = 1; sampling cuts and computational partitions do not automatically terminate the task. Unknown
future traces require approximate cutoffs.
**Critic** **error** **and** **conditional** **variance.** For a complete terminal episode, define _ej_ = _vj_ _−_ _vj_ _[π]_ [and]

_Bj,k_ = _Wj,k−_ 1Γ _k−_ 1(1 _−_ _dk−_ 1). Critic error contributes



∆ _Aj_ = _−ej_ +



_L−_ 1



_k_ = _j_ +1



_Bj,k_ (1 _−_ Λ _k−_ 1) _ek._ (13)



Observation bootstrap terms are absent and intermediate within-turn errors cancel, while _−ej_ remains.
With fixed retained-chain weights, Var( _Aj_ ) = _**W**_ _j_ _[⊤]_ [Σ] _[δ]_ _**[W]**_ _[j]_ [,] [where] [Σ] _[δ]_ [is] [residual] [covariance.] [Appendix] [C] [gives]

derivations and boundary checks.


**2.4** **RPR** **objectives** **and** **two-level** **critic** **warmup**


**Joint** **optimization.** RPR-1 recomputes _π_ old using the training-side old actor. Our asynchronous onestep-ahead execution decouples sampling from gradient updates, maximizing compute utilization while
maintaining robust off-policy stability under bounded implementation latency [47]. Let _yj_ be the token at


5

retained position _uj_, with detached pre-update _vj_, _Aj_, and _G_ [�] _j_, and _ρj_ = _πθ_ ( _yj_ _|_ _huj_ ) _/π_ old( _yj_ _|_ _huj_ ). For
batch _B_, define E _j_ [ _fj_ ] = _|B|_ _[−]_ [1][ �] _τ_ _∈B_ [(][�] _j_ _[m][τj][f][τj]_ [)] _[/]_ [(][�] _j_ _[m][τj]_ [)][,] [with] [each] [sample] [containing] [at] [least] [one] [valid]

token. Samples, not individual batch tokens, receive equal weight:



_τ_ _∈B_ [(][�]



_j_ _[m][τj][f][τj]_ [)] _[/]_ [(][�]



_Lπ_ = _−_ E _j_ min _{ρjAj,_ clip( _ρj,_ 1 _−_ _ϵℓ,_ 1 + _ϵh_ ) _Aj},_

_LV_ = E _j_ max _{_ ( _Vϕ_ ( _huj_ ) _−_ _G_ [�] _j_ ) [2] _,_ ( _V_ [¯] _j_ _−_ _G_ [�] _j_ ) [2] _}._ (14)


Here _V_ [¯] _j_ = _vj_ + clip( _Vϕ_ ( _huj_ ) _−_ _vj, −ϵV, ϵV_ ) and both phases use _ϵV_ = 4 _._ 00. Policy clipping uses _ϵℓ_ = 0 _._ 30
and _ϵh_ = 5 _._ 00, giving surrogate thresholds 0.70 and 6.00, [13, 35, 48]; effectively accommodating high-value
exploratory actions while suppressing destructive ratio divergence during off-policy updates. No KL or
entropy term is used; both coefficients are 0.00.

**Scope.** TB-GAE is utilized to handle long-horizon turn boundaries and prevent variance accumulation
as interaction depth increases. To evaluate the precise shaping of SPR without confounds from policy and
optimizer shifts, fixed-trajectory rescoring directly verifies reward-assignment fidelity prior to online policy
optimization.


**3** **Implementation** **and** **Empirical** **Results**


**3.1** **Infrastructure** **and** **phase-adaptive** **training** **configuration**





**Backbone** **and** **asynchronous** **infrastructure.** We instantiate Terminal-RSI on Qwen3.8-27B with a
262,144-token model context capacity, adopting T1’s slime coordination, Megatron optimization, SGLang
sampling, and Harbor-based execution [12, 38, 46, 55, 56]. Rollouts overlap optimization in a one-rolloutbatch-ahead pipeline, corresponding to the step-wise off-policy setting of one.


**Training** **data.** Our 3,000-task pool combines 2,400 semantic-verifier tasks and 600 supplementary terminal
tasks. Scientific Workflow Reconstruction (SWR) supplies execution-grounded supervision through hidden
semantic checks on reconstructed scientific programs [20]. SWR100 has no task overlap with this training
pool. Semantic grading resolves partial progress at verification, not necessarily after every action.

**Stage-specific** **hyperparameter** **curriculum.** We adapt refinement to each stage’s starting policy
(Table 1). RPR-1 uses actor rate 5 _×_ 10 _[−]_ [7] and critic rate 1 _._ 5 _×_ 10 _[−]_ [5], updating values on a faster optimization

scale. After RSR-2, RPR-2 reduces the actor rate fivefold to 1 _×_ 10 _[−]_ [7] while retaining the critic rate; both
actor schedules are constant within phase. The smaller actor rate is intended to limit disruptive changes
while the inherited critic recalibrates. This schedule accompanies FDR in RPR-1 and SPR in the retained
Long-Reward RPR-2 branch; ordinary RPR-2 retains FDR. Critic preparation and phase-local calibration
follow Section 2.1, building on value-initialization precedents [46, 49, 50].


**Table** **1:** **Refinement** **adapts** **policy** **updates** **while** **preserving** **the** **critic** **learning** **scale.** Shared settings
appear below; the ordinary RPR-2 branch uses FDR rather than SPR.


Setting RPR-1 RPR-2


Initial actor RSR-1 RSR-2
Initial critic Warm-up Critic Model Retained RPR-1 critic
Reward FDR SPR
Actor learning rate 5 _×_ 10 _[−]_ [7] 1 _×_ 10 _[−]_ [7]

Critic learning rate 1 _._ 5 _×_ 10 _[−]_ [5] 1 _._ 5 _×_ 10 _[−]_ [5]

Critic-only calibration 4 updates 4 updates
Value / critic-gradient clip 4.00 / 100.00 4.00 / 100.00
Retained local step 20 18


**Sequence** **budgets,** **distributed** **parallelisms,** **and** **load** **balancing.** Both optimization phases configure
global batches of 256 with oversampling to 288 requests to minimize long-tail sample latency, generating
one response per task. To accommodate the extreme 256k sequence capacity across distributed workers, we
apply Megatron 3D parallelism coupled with context parallelism of degree 4, setting the per-GPU token
budget to 8,192 and the log-probability chunk size to 1,024. Across both stages, PPO retains conservative
policy clipping with bounds [0 _._ 30 _,_ 5 _._ 00] of _ϵlow_ and _ϵhigh_, an actor gradient clipping threshold of 1.00, and
zero KL penalties. Additionally, RPR-2 incorporates dynamic sample balancing, a unit microbatch size, and
sequence padding aligned to multiples of 2,048 tokens to address heterogeneous trajectory lengths. Finally,
the retained local optimization steps of 20 and 18 are distinguished from the nominal rollout horizon.


6

**Table** **2:** **The** **retained** **sequence** **improves** **all** **benchmark** **scores** **over** **Base.** Retained-stage rows report
Mean@3 success (%); the separate PPO row is a historical aggregate under Appendix E’s protocol. Best scores,
including ties, are bold. Arrows give percentage-point changes from retained predecessors, or the primary Base entry
for PPO. Terminal-Bench 4.0, Terminal-Bench 2.1, Terminal-Bench 3.0, Terminal-Bench Hard and SWR100 use
percentage of accuracy as performance, LHTB use dense process reward as performance for evaluation.



Terminal-Bench
Checkpoint



Terminal-Bench
4.0 2.1



Terminal-Bench
2.1 3.0



Terminal-Bench
3.0 Hard



LHTB SWR100
Hard



Base 0.00 51.70 0.00 31.00 0.21 3.00

PPO 0.00 = **0.00** 48.31 _**↓**_ **3.39** 1.43 _**↑**_ **1.43** 39.00 _**↑**_ **8.00** - 
RSR-1 6.10 _**↑**_ **6.10** 70.10 _**↑**_ **18.40** 6.80 _**↑**_ **6.80** 54.00 _**↑**_ **23.00** 0.29 _**↑**_ **0.08** 5.00 _**↑**_ **2.00**

RPR-1 16.67 _**↑**_ **10.57** 77.53 _**↑**_ **7.43** 14.29 _**↑**_ **7.49** 69.50 _**↑**_ **15.50** 0.30 _**↑**_ **0.01** **6.00** _**↑**_ **1.00**

RSR-2 17.46 _**↑**_ **0.79** **86.52** _**↑**_ **8.99** 15.00 _**↑**_ **0.71** 76.00 _**↑**_ **6.50** 0.31 _**↑**_ **0.01** **6.00** = **0.00**

**Terminal-RSI-27B** **19.84** _**↑**_ **2.38** **86.52** = **0.00** **16.95** _**↑**_ **1.95** **79.00** _**↑**_ **3.00** **0.37** _**↑**_ **0.06** **6.00** = **0.00**


**Benchmarks.** We evaluate Terminal-Bench 2.1, 3.0, 4.0, and Hard, together with LHTB and SWR100

[19, 20, 22, 27, 28, 41]. LHTB filters 120 candidate projects to 46 tasks with reference solutions and hidden
tests; broken projects require multi-turn repair across long dependency chains, with weighted subtask grading
and hidden stress cases. We report mean process reward and strict completion at score 1.00, not the 0.95
near-completion threshold. The source SWR benchmark derives six variants from each of 500 executable
workflows spanning 46 families and six domains; this construction is distinct from our 2,400-plus-600 training
mixture. SWR100 tests 100 reconstructions from public input–output examples against hidden semantic
configurations, structural checks, and anti-shortcut checks.


**Evaluation** **protocol.** Each retained stage checkpoint is evaluated on each benchmark in three independent
runs, reporting their arithmetic mean (Mean@3), not pass@3 or a union of solved tasks. LHTB counts use
the compact notation mean strictly completed tasks/46. Sampling uses temperature 0.60 and top- _p_ = 0 _._ 95,
at most 8,192 output tokens per turn, and 96,000 input tokens per call. Up to 100,000 turns are permitted,
subject to benchmark termination and time limits. Proactive summarization triggers at 32,000 accumulated
tokens, compressing prior context before execution continues; it is not a terminal event. Following standard
evaluation practices for large-scale RL, multiple independent evaluation runs rigorously capture stochastic
inference variance and ensure result reliability. Appendices H and E document the separate qualitative and
historical PPO protocols.


**Terminal-Bench 4.0** **Terminal-Bench 2.1**



GPT-6 Astra

(high)

Claude Opus 5

(high)

GPT-6 Sol

(high)

Claude Haiku 5.5

(high)

GPT-5.6 Sol

(high)

**Terminal-RSI-27B**

**(Ours)**

Gemini 3.8 Flash

(high)

DeepSeek V4 Pro

(max)

Kimi K3

(max)

DeepSeek V4 Flash 0731

(max)





Claude Opus 5

(high)



GPT-6 Astra

(high)





DeepSeek V4 Flash 0731

(max)



Gemini 3.8 Flash

(high)



GPT-5.6 Sol

(high)



**Terminal-RSI-27B**

**(Ours)**



GPT-6 Sol

(high)



Kimi K3

(max)



Kimi K3

(max)

GLM-5.3

(max)



GLM-5.3





DeepSeek V4 Pro 0813

(max)


|Col1|Col2|54.|
|---|---|---|
|||~~46.00%~~|
||~~26.30%~~||
||~~21.70%~~||
||~~20.70%~~||
||~~**19.84%**~~||
||~~19.70%~~||
|~~14~~|~~.60%~~||
|~~12.~~|~~0%~~||
|~~12.~~|~~0%~~||
||||


|Col1|89.90|
|---|---|
||~~87.60%~~|
||~~87.60%~~|
||~~87.30%~~|
||~~**86.52%**~~|
||~~85.40%~~|
||~~85.00%~~|
||~~83.90%~~|
||~~78.70%~~|
||~~78.70%~~|
|||



5.00% 20.00% 40.00% 60.00%
Success (%)



50.00% 75.00% 100.00%
Success (%)



**Figure** **4:** **Performance** **comparison** **between** **Terminal-RSI-27B** **and** **state-of-the-art** **frontier** **models** **on**
**terminal** **agent** **task** **benchmarks.** Blue bars highlight the success rate achieved by our proposed Terminal-RSI-27B
model, while gray bars present the corresponding scores of all included reference frontier models. The left and right
panels separately demonstrate the comparative results on Terminal-Bench 4.0 and Terminal-Bench 2.1


7

**3.2** **Retained** **stages** **and** **initialization** **order**





**Both** **rewrite** **and** **refinement** **stages** **improve** **retained** **performance.** Table 2 uses one shared
checkpoint across Terminal-Bench 4.0, Terminal-Bench 2.1, Terminal-Bench 3.0 and Terminal-Bench Hard
four benchmarks per stage. RPR-1 improves over RSR-1 by 7.43, 7.49, 10.57, and 15.50 percentage points on
Terminal-Bench 2.1, 3.0, 4.0, and Hard, respectively. RSR-2 adds 8.99, 0.71, 0.79, and 6.50 points on those
suites. The final RPR-2 checkpoint, **Terminal-RSI-27B** yields **19.84%** on **Terminal-Bench** **4.0**, **86.52%**
on **Terminal-Bench** **2.1**, **16.95%** on **Terminal-Bench** **3.0**, and **79.00%** on **Terminal-Bench** **Hard** .


**Comparison** **with** **reference** **models.** In Figure 4,
Terminal-RSI-27B scores 19.84% on Terminal-Bench 4.0, **Mean Success Progression**
compared with 19.70% for Gemini 3.8 Flash and 14.60% Across Terminal-Bench 4.0, 3.0, 2.1, and Hard
for DeepSeek V4 Pro in the reference table. On Terminal
60.00%

Bench 2.1, its 86.52% exceeds the listed 85.40% for GPT
benchmark-specific: GPT-6 Sol is higher on Terminal- 50.00%
Bench 4.0, and Gemini 3.8 Flash is higher on TerminalBench 2.1. Reference model scores are quoted directly 40.00%

dard evaluation practice.

30.00%

**Mean** **success** **advances** **through** **both** **cycles.** Fig

20.00%

scores. Success progresses through 20.68%, 34.25%,
44.50%, 48.75%, and **50.58%** . The final failure complement is 49.42%, versus 79.33% at Base and 65.75% 10.00%

Base RSR-1 RPR-1 RSR-2 **RPR-2**

at RSR-1. Computed before rounding, these reductions
are **29.90** and **16.33** percentage points, or 37.70% and
24.83% relative to initial failure. This suite mean excludes **Figure** **5:** **Mean** **Success** **Progression.** EvaluaSWR100 and LHTB and is not task-weighted. tion across Terminal-Bench 4.0, 3.0, 2.1, and Hard

yields an equal-weight success mean rising from

**RSR-first** **outperforms** **direct** **PPO** **in** **this** **setting.**

20.68% to **50.58%** . The vertical axis spans 10.00%–

At local step 20, RPR-1 exceeds Direct PPO by 29.22,

60.00%.

12.86, 16.67, and 30.50 percentage points on TerminalBench 2.1, 3.0, 4.0, and Hard. Direct PPO records no Terminal-Bench 4.0 success at steps 5, 10, 15, and 20.
TMax demonstrates direct optimization without SFT on capable bases in another setting [16]. Appendix E
specifies the historical control protocol.


**3.3** **Training** **dynamics** **and** **checkpoint** **comparison**


**Shared-checkpoint** **retention** **balances** **nonmonotonic,** **benchmark-dependent** **changes.**


Figure 6 includes all 30 observations per Terminal-Bench suite: Direct PPO, the discarded RPR-1
continuation, ordinary RPR-2, and Long-Reward RPR-2 through step 20. The phase-ordinal axis aligns
local steps without merging branches or equating total compute. All final results use the same checkpoint.

**Continuations** **expose** **cross-suite** **tradeoffs.** After retained RPR-1 step 20, Terminal-Bench 4.0 falls
from 16.67% to 11.11% at step 35, while Terminal-Bench 2.1 rises to 78.95%. Ordinary FDR RPR-2,
initialized from RSR-2, falls from 17.46% at step 6 to 11.11% at step 10 on Terminal-Bench 4.0. The
retained SPR Long-Reward checkpoint instead reaches 19.84%, up 5.55 points from its step 6, and 86.52%
on Terminal-Bench 2.1. At step 18 it exceeds ordinary RPR-2 on three suites but scores 0.19 points lower on
Terminal-Bench 3.0. Long-Reward also regresses: continuing to step 20 preserves Terminal-Bench 2.1 but
loses 2.66, 2.38, and 3.00 points on Terminal-Bench 3.0, 4.0, and Hard. These tradeoffs favor cross-suite
strict-success monitoring over reward alone.

**Training** **signals** **retain** **distinct** **clocks.** RPR-1 displays the first 30 observations per metric at _t_ = 20 _i/_ 30,
_i_ = 1 _, . . .,_ 30, with no origin sample. Training traces use causal means of up to five observations without
resetting at the mismatch-log restart. RPR-2 retains all reward and turn observations on separate native
clocks; Appendix G gives coverage and provenance.

**RPR-1** **gains** **accompany** **longer** **interaction.** The first and last five-observation means rise from 0.11 to
0.16 for dense reward, 0.29 to 0.41 for binary reward, and 50.00 to 84.80 turns (Figure 7). These concurrent
trends confirm that the policy undertakes progressively thorough multi-turn repairs, reflecting an end-to-end
synergy across heterogeneous task regimes.


8



**Mean Success Progression**



Across Terminal-Bench 4.0, 3.0, 2.1, and Hard



60.00%



50.00%



![](../images/source-p8-1.png)





40.00%





30.00%





20.00%



10.00%
Base RSR-1 RPR-1 RSR-2 **RPR-2**



**Figure** **5:** **Mean** **Success** **Progression.** Evaluation across Terminal-Bench 4.0, 3.0, 2.1, and Hard
yields an equal-weight success mean rising from
20.68% to **50.58%** . The vertical axis spans 10.00%–
60.00%.

![](../images/source-p9-1.png)





30.00%


25.00%


20.00%


15.00%


10.00%


5.00%





**Terminal-Bench 4.0**









30.00%


25.00%


20.00%


15.00%


10.00%


5.00%


|Col1|Terminal-Bench 3.0|
|---|---|
|||
||**16.95%**<br>|
||~~**14.29%**~~<br>~~14.29%~~<br>14.29%|
||~~**6.80%**~~<br><br>~~14.29%~~|
||~~**15.00%**~~<br>~~0.00%~~<br><br>|
||~~1.43%~~|



85.00%


70.00%


55.00%


40.00%









0.00%
**Base** **RSR-1** **RPR-1** **RSR-2** **RPR-2**


**Terminal-Bench 2.1**

100.00%



0.00%
**Base** **RSR-1** **RPR-1** **RSR-2** **RPR-2**


100.00%





85.00%


70.00%


55.00%



![](../images/source-p9-2.png)



















40.00%
**Base** **RSR-1** **RPR-1** **RSR-2** **RPR-2**



25.00%

|Col1|Terminal-Bench Hard|Col3|
|---|---|---|
||~~**76.00%**~~<br>~~79.00%~~|~~**76.00%**~~<br>~~79.00%~~|
||||
||~~**69.50%**~~<br>**79.00%**<br>39.00%<br>68.50%<br>76.00%|~~**69.50%**~~<br>**79.00%**<br>39.00%<br>68.50%<br>76.00%|
||31.00%|~~**54.00%**~~<br>|
||||

**Base** **RSR-1** **RPR-1** **RSR-2** **RPR-2**



**Figure** **6:** **Retained** **gains** **coexist** **with** **benchmark-dependent** **regressions.** Diamonds denote RSR, stars
retained RPR, and gray branches discarded alternatives; the larger final star marks Terminal-RSI-27B at RPR-2
step 18. Values are success (%): retained stages use Mean@3, while the separate PPO control retains its historical
protocol (Appendix E). Lower panels begin at 40.00% and 25.00%. Stage spacing is ordinal, not equal compute.



0.20


0.15


0.10


0.50


0.40


0.30


0.20



**Dense Reward**


0 5 10 15 20

**Binary Reward**


0 5 10 15 20

Training Step



100.00


50.00


5.00


4.80


4.60



**Interaction Turns**


0 5 10 15 20

**Train-Inference Mismatch**


0 5 10 15 20

Training Step



![](../images/source-p9-3.png)

![](../images/source-p9-4.png)

![](../images/source-p9-5.png)

![](../images/source-p9-6.png)

Raw Observations Smoothed Curve


**Figure** **7:** **Dense** **and** **binary** **rewards** **rise** **over** **the** **displayed** **RPR-1** **window.** Interaction length varies and
train–inference mismatch remains nonzero. Pale traces show raw observations; dark traces show causal means of up
to five observations.


The absolute training–inference log-probability gap ranges from 4 _._ 66 _×_ 10 _[−]_ [3] to 4 _._ 98 _×_ 10 _[−]_ [3] . The minimal
training–inference log-probability discrepancy confirms that the asynchronous pipeline operates within
a well-regulated off-policy regime, while moving averages highlight steady, non-oscillating optimization
dynamics.

**RPR-2** **reward** **and** **interaction** **trends** **diverge** **across** **settings.** Under FDR, first-to-last five

9

**Dense Reward**


0.56


0.48


0.40


4.00 8.00 12.00 16.00 20.00
Training Step



**Interaction Turns**


150.00


100.00


50.00


0.00 25.00 50.00 75.00
Training Step



![](../images/source-p10-1.png)

![](../images/source-p10-2.png)

RPR-2 (SPR) RPR-2 (FDR branch)


**Figure** **8:** **RPR-2** **reward** **rises** **under** **both** **settings,** **while** **interaction** **length** **diverges.** Blue solid curves
denote SPR; dark-gray dashed curves denote the FDR branch. Pale traces show raw observations and emphasized
curves causal means of up to five observations. Reward and turn panels retain distinct native clocks; different shaping
scales are not comparable strict-success rates.


observation means change from 0.45 to 0.48 for dense reward and 75.80 to 61.40 turns; under SPR, they
change from 0.50 to 0.53 and 83.80 to 116.80, respectively. These net trends retain separate clocks and
different reward scales. Length alone identifies neither better exploration nor repeated-check exploitation.
Fixed-trajectory rescoring directly tests reward allocation (Section 3.4).



**Critic** **preparation** **and** **recursive** **handoff.** Explained
variance is EV = 1 _−_ Var( _G −_ _Vϕ_ ) _/_ Var( _G_ ), distinct from
squared correlation. Figure 9 contains 18 Warm-Up, 17
RPR-1, and 16 RPR-2 observations. Warm-Up rises from

_−_ 1 _._ 15 to 0.01, indicating reduced residual variance relative
to target variance across the endpoints. RPR-1 starts at
0.03, peaks at 0.33, and ends at 0.27, including a transient

_−_ 0 _._ 04. All 16 RPR-2 observations remain above zero
(0.01–0.52), indicating sustained positive value calibration

despite fluctuations. The step-19 endpoint is distinct from
the retained step-18 evaluation. Section 2.3 explains how
critic errors enter advantages, motivating the preparation
and recalibration protocol.



0.60


0.30


0.00


-0.50


-1.00


-1.30


|Col1|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
||||||
||Inh<br>Pea|erited crit<br>k EV = 0.|ic in RPR-2<br>   52||
|Init<br>Wa|ial critic val<br>rm-Up EV =<br>|ue error<br>   -1.15<br>|||
||<br>Warm-Up|<br>RPR|-1<br>RPR|-2|



4 7 11 14 18 21
Rollout / Optimization Step





**Long-horizon** **progress** **becomes** **strict** **completion.**
LHTB’s weighted final-state subtask grading separates **Figure** **9:** **RPR-2** **critic** **EV** **remains** **positive**
fine-grained progress from complete resolution under hid- **throughout** **the** **recorded** **window.** Warm-Up beden stress tests [22]. Across Base, RSR-1, RPR-1, RSR- gins negative and RPR-1 briefly crosses zero. All 16
2, and RPR-2, process reward follows 0.21, 0.29, 0.30, RPR-2 observations remain positive without smooth0.31, and **0.37** : a gain of **0.16**, or 76.19% relative to ing or imputation.
Base. Mean strictly completed tasks are 0/46, 0/46, 2/46
(4.35%), 4/46 (8.70%), and **5/46** **(10.87%)** under the strict 1.00 criterion. RSR-1 improves partial progress

without strict completion; RPR-2 advances both signals over RSR-2, adding 0.06 process reward and one
mean completed task. The reported gains do not establish that solved-task sets are nested across training
stages.

**Scientific-workflow** **reconstruction** **improves,** **then** **plateaus.** SWR100 tests executable scientific
reconstructions against hidden semantic configurations and structural and anti-shortcut checks [20]. Unlike
LHTB’s long-horizon progress, this suite measures correct scientific behavior beyond visible examples. Success
follows 3.00%, 5.00%, 6.00%, 6.00%, and **6.00%** across the five stages. Terminal-RSI-27B doubles Base
success, gaining 3.00 percentage points, or 100.00% relatively, on tasks excluded from our training pool.
Equal final-three-stage scores indicate a plateau; complete five-stage evaluation distinguishes this maintained
performance from continuing LHTB improvement (Figure 14).


**3.4** **Difficulty-stratified** **outcomes** **and** **reward** **sensitivity**



**Figure** **9:** **RPR-2** **critic** **EV** **remains** **positive**
**throughout** **the** **recorded** **window.** Warm-Up begins negative and RPR-1 briefly crosses zero. All 16
RPR-2 observations remain positive without smoothing or imputation.





**Frozen** **structural-proxy** **strata.** Difficulty is defined before observing model outcomes. Across 468


10

80.00%


60.00%


40.00%


20.00%


0.00%



|Col1|Col2|Col3|
|---|---|---|
||65.68%<br>72.46%<br>**72.88%**<br>|65.68%<br>72.46%<br>**72.88%**<br>|
||~~59.46%~~<br>46.23%|46.70%<br>55.66%<br>~~**58.96%**~~<br>48.25%<br>48.25%<br>**49.12%**|
||31.78%<br>23.58%<br>31.58%||
||14.91%<br>~~0.00%~~<br>4.88%<br>10.98%<br>6.10%<br>**10.98%**|14.91%<br>~~0.00%~~<br>4.88%<br>10.98%<br>6.10%<br>**10.98%**|
||||


Base RSR-1 RPR-1 RSR-2 RPR-2



Easy Medium Hard Extreme









**Figure** **10:** **Structural** **strata** **reveal** **uneven** **capability** **gains.** Darker curves denote harder fixed groups; bold
labels mark RPR-2. Values use one linear scale. Easy reaches 72.88%, while Extreme dips and recovers. Scores are
task-weighted; the Terminal-Bench 2.1 RSR-1 analysis uses an alternative rewrite checkpoint.


benchmark–task pairs from six suites, each task receives the mean empirical percentile rank of checker scale,
file footprint, and instruction length. Quartile cutoffs define Easy, Medium, Hard, and Extreme; assignments
remain fixed across checkpoints. Cutoffs are approximately 0.37, 0.51, and 0.69 for display, while classification
uses full-precision thresholds and places ties in the lower stratum. Appendix F specifies proxy definitions,
missing-field rules, and their effect on the fixed assignments.

The four-suite subset contains 322 benchmark–task pairs: 118 Easy, 106 Medium, 57 Hard, and 41 Extreme.
Scores average full-pass indicators within each task’s recorded repeats, then weight tasks equally; existing
attempts without rewards count as failures. The Terminal-Bench 2.1 RSR-1 analysis uses an alternative
rewrite checkpoint because the corresponding task-level evaluation is unavailable. This substitution and task
weighting distinguish the stratified analysis from the primary suite-level Mean@3 comparison.


**Medium** **and** **Hard** **improve;** **Extreme** **remains** **nonmonotonic.** Medium rises from 23.58% to 58.96%
and Hard from 14.91% to 49.12%, with Hard at 48.25% for both RPR-1 and RSR-2. Easy rises from 31.78%
at Base to 72.46% at RSR-2 and 72.88% at RPR-2. Extreme falls from 10.98% at RPR-1 to 6.10% at RSR-2
before recovering to 10.98%. Terminal-Bench 2.1 and Hard contain no Extreme tasks under this proxy;
structural composition matters without implying those suites lack difficult problems.

**Per-family** **reward** **profiles.** Each radar spoke represents one of 46 families, ordered by mean verifier
count. Each run-specific profile contains 2,560 trajectories, separate from the rescoring population below.
Verifier means pool the runs; reward means remain run-specific. Counts use a logarithmic display transform
and rewards a linear one, with quantity-specific shared maxima (Appendix B). Reward dispersion does not
fall: family-mean standard deviation rises from 0.34 to 0.47 and trajectory-level standard deviation from
0.50 to 0.59.

**Fixed-trajectory** **rescoring** **prioritizes** **completion.** On the same 4,352 trajectories with unchanged
outcome labels, mean success/failure rewards change from 1.01/0.41 under FDR to 1.50/0.24 under SPR.
Failures’ share of reward mass falls from **50.09%** to **28.72%**, and failures scoring at least one fall from 158
to zero. These offline results isolate reward allocation, not policy-training outcomes (Appendix B).

Family calibration trades off failure suppression and useful partial credit: selected divisors raise mean
reward in nine long, low-return families from 0.23 to 0.32, at a slightly higher failed reward share than
retaining the old divisors. Early-declaration failures receive 0.22 instead of 0.47 mean reward. These 748
failed trajectories declare completion within ten turns but may continue executing afterward.


**3.5** **From** **local** **repairs** **to** **complete** **verification**

Task-level studies reveal the execution contracts behind aggregate scores. We examine embedding-drift
monitoring with 11 semantic assertions and a Rust–C expression evaluator with two terminal gates. Separate
from benchmark Mean@3, 11 drift trials yield 1, 3, 2, 2, and 2 scored repeats, excluding one unscored Base
trial; ten evaluator trials yield two per stage. Scores average checker completion, not best-run or binary task
success. RSR-2 and **Terminal-RSI-27B** have separate event records and verifier outputs, both reaching
100.00% checker completion on both tasks (Appendix H).


11

**��������.�����(**


**(a) RPR-1 (FDR)** **(b) RPR-2 (SPR)**



![](../images/source-p12-1.png)



![](../images/source-p12-2.png)





**�������������)����(����Verifier Count (Dashed)** **������������RPR-1 (FDR)** **������������RPR-2 (SPR)**



**Figure** **11:** **Rewar** ~~**d**~~ ~~**all**~~ **ocation** **varies** **across** **fa** ~~**milie**~~ **s** **and** **phases.** Pa ~~nels~~ show FDR and SPR profiles for the
same 46 families. Solid curves encode mean reward; dashed curves show pooled verifier counts on a separate scale.
Polygon area and smoothness are not variance measures.



**(a)** **Terminal-Bench** **4.0**
**Embedding-drift** **Closure**


Stage Mean Base Reference



100.00


80.00


60.00


40.00



**(b)** **Terminal-Bench** **Hard**

**Rust–C** **FFI** **Equivalence**


Stage Mean Base Reference





100.00


90.00


80.00





















70.00

|Col1|96.97 100.00 100.00 100.00|Col3|Col4|Col5|
|---|---|---|---|---|
||MMD gate<br>~~passed~~|MMD gate<br>~~passed~~|MMD gate<br>~~passed~~|All checks<br>passed|
||**81.82**|**81.82**|||
||||||
||Zero-vector<br>guards<br>Cosine<br>repaired<br>Numerical<br>self-checks|Zero-vector<br>guards<br>Cosine<br>repaired<br>Numerical<br>self-checks|Zero-vector<br>guards<br>Cosine<br>repaired<br>Numerical<br>self-checks|Zero-vector<br>guards<br>Cosine<br>repaired<br>Numerical<br>self-checks|

**Base** **RSR-1** **RPR-1** **RSR-2** **RPR-2**



20.00

|Col1|100.00 100.00|Col3|Col4|
|---|---|---|---|
||**75.00**|**75.00**|Fuzz gates<br>~~passed~~|
|||||
||~~**50.00**~~<br>~~**50.00**~~|~~verifed~~|~~verifed~~|
||<br>~~First fuzz~~|<br>~~First fuzz~~|<br>~~First fuzz~~|
||~~Executable~~<br>wrapper<br>~~Build scripts~~<br>checked<br> <br>success|~~Executable~~<br>wrapper<br>~~Build scripts~~<br>checked<br> <br>success|~~Executable~~<br>wrapper<br>~~Build scripts~~<br>checked<br> <br>success|

**Base** **RSR-1** **RPR-1** **RSR-2** **RPR-2**



**Figure** **12:** **Final-stage** **replays** **satisfy** **the** **tested** **execution** **contracts.** Blue stairs show mean checker
completion, gray dots scored repeats, and dashed lines Base. The blue star marks RPR-2 (Terminal-RSI-27B),
evaluated separately from RSR-2; both attain 100.00% in two repeats per task. Axes begin at 70.00% and 20.00%,
respectively. These checker-level means are not benchmark Mean@3 success.


**Statistical** **semantics** **distinguish** **repair** **from** **resolution.** Base passes nine of 11 drift assertions in its
scored repeat; one of three RSR-1 repeats still fails the maximum mean discrepancy (MMD) gate after cosine
repair. RPR-1, RSR-2, and RPR-2 pass all assertions in two repeats each. Equal scores accompany different
procedures: RSR-2 probes alert state and signed MMD, whereas Terminal-RSI-27B repairs six modules,
preserving reference isolation, signed MMD, zero-norm handling, and split-half calibration. Both final-model
trials pass distance, calibration, reference-isolation, hysteresis, and CLI checks. This is completion within
the tested contract, not an additional checker-accuracy gain over RSR-2.


**Output** **equivalence** **exposes** **a** **verifier-coverage** **gap.** The Rust–C evaluator stays at 50.00% through
RSR-1: the wrapper passes but exact-output fuzz testing fails. RPR-1 reaches 75.00%, with one repeat
passing both gates and the other failing notation-sensitive equivalence despite ten successful local comparisons.
RSR-2 and Terminal-RSI-27B each reach 100.00% in two repeats. The final model builds C/Rust components


12

and an automatically compiled musl-target wrapper. However, its first trial uses the C interface only for a
linkage smoke test and delegates expression evaluation to Python to preserve numeric formatting. Fuzz-test
success establishes tested output equivalence, not a native Rust–C AST execution path.


**4** **Related** **Work**


**Recursive** **supervision.** STaR, ReST, and ReST-EM establish generate–filter–train approaches, while
Reflexion improves behavior through verbal feedback [10, 37, 39, 42, 51]. RSR rewrites cross-harness
discoveries; its runbook reviewer is not a learned value critic [23]. T1 combines terminal PPO, token fidelity,
and warm-started values [46]. Terminal-RSI couples these components through critic-preserving transitions.

**Policy** **optimization** **for** **long-horizon** **agents.** Building on clipped surrogate objectives, critic-free
methods estimate advantages via group, leave-one-out, or batch normalization with tailored token aggregation

[1, 14, 35, 36, 48]. Other variants stabilize updates through length-normalized sequence ratios, secondmoment token masking, or mismatch-adaptive clipping, whereas Terminal-RSI adopts fixed asymmetric
clipping [47, 53, 54]. Meanwhile, critic-based approaches leverage learned value baselines, initialization, and
skip-observation credit assignment [13, 49, 50]. Alternative formulations regress log-ratios toward optimal
advantages, approximate critic-free mirror descent, center prefix-conditional scores [26, 32, 40, 52].

**Long-interaction** **and** **asynchronous** **training** **systems.** Recent agentic training pipelines support
interaction-chunk optimization with persistent runtime states and couple synthesized tasks with mismatchcontrolled asynchronous updates, enabling direct policy optimization on capable base models without
supervised fine-tuning [16, 33]. Concurrently, distributed reinforcement learning architectures decouple
actor trajectory generation from learner policy updates across varying compute scales to maximize system
throughput [5, 8, 30]. Furthermore, scalable post-training infrastructures accelerate large-scale reinforcement
learning by bridging distributed model-parallel training backends with high-throughput structured rollout
execution engines [38, 55, 56].

**Tasks,** **environments,** **and** **the** **object** **of** **recursion.** TerminalTraj supplies executable-verified
trajectories, while CLI-Gym constructs repair tasks by environment inversion [25, 45]. Terminal-TaskGen combines adapted and skill-synthesized data; SkillSynth samples scenario–skill graphs; CLI-Universe
grounds fail-to-pass tasks in technical documentation [6, 15, 31]. RST recursively expands aligned solutions,
environments, and verifiers and studies multistage supervised and policy optimization [19]. Environment
Evolution schedules scenario and skill complexity; Terminal-Universe reconstructs environments from
trajectories [7, 44]. These construction curricula complement our critic handoff and reward calibration. SWR
and LHTB separate progress resolution from feedback frequency [20–22].


**5** **Limitations** **and** **Conclusion**


**Causal** **attribution.** Compute-matched alternation, isolated TB-GAE, matched online reward, and
inherited-versus-reset critic controls remain necessary. Stage-specific learning rates, rewards, and initialization
change together; estimator identities and offline rescoring do not isolate their training effects.

**Evaluation** **and** **selection.** Three evaluations do not replace independent training seeds or establish
statistical superiority. Checkpoint selection requires protected validation, not adaptation to final benchmarks.

**Verification** **coverage.** Tests certify enforced requirements only: the Rust–C case exposes a nativearchitecture gap. Reward calibration may retain shortcuts, while replay filtering may discard useful behavior.

**Scope.** SWR100 is training-disjoint; broader repository and pretraining overlap remain incompletely
audited. Five stages of one 27B backbone establish neither scaling laws nor universal monotonicity.

Terminal-RSI coordinates verified rewriting, critic-inheriting refinement, turn-aware credit, and evolving
rewards. Terminal-RSI-27B reaches **50.58%** macro-average success, with **19.84%** on **Terminal-Bench** **4.0**,
**86.52%** on **Terminal-Bench** **2.1**, **16.95%** on **Terminal-Bench** **3.0**, and **79.00%** on **Terminal-Bench**
**Hard** . LHTB process reward rises from 0.21 to **0.37** with **5/46** strict completions; SWR100 reaches **6.00%**,
twice Base but unchanged after RPR-1. Controlled studies should establish how these components interact
under matched training budgets. Matched task exposure, inference budgets, and checkpoint selection would
distinguish the separate contributions of critic transfer and reward evolution.


13

**References**


[1] Arash Ahmadian, Chris Cremer, Matthias Gallé, Marzieh Fadaee, Julia Kreutzer, Olivier Pietquin,

Ahmet Üstün, and Sara Hooker. Back to basics: Revisiting REINFORCE style optimization for learning
from human feedback in LLMs, 2024. URL `[https://arxiv.org/abs/2402.14740](https://arxiv.org/abs/2402.14740)` .


[2] Dario Amodei, Chris Olah, Jacob Steinhardt, Paul Christiano, John Schulman, and Dan Mané. Concrete

problems in AI safety, 2016. URL `[https://arxiv.org/abs/1606.06565](https://arxiv.org/abs/1606.06565)` .


[3] Marcin Andrychowicz, Anton Raichuk, Piotr Stanczyk, Manu Orsini, Sertan Girgin, Raphael Marinier,

Leonard Hussenot, Matthieu Geist, Olivier Pietquin, Marcin Michalski, Sylvain Gelly, and Olivier
Bachem. What matters in on-policy reinforcement learning? a large-scale empirical study. In _Interna-_
_tional_ _Conference_ _on_ _Learning_ _Representations_, 2021.


[4] Logan Engstrom, Andrew Ilyas, Shibani Santurkar, Dimitris Tsipras, Firdaus Janoos, Larry Rudolph,

and Aleksander Madry. Implementation matters in deep policy gradients: A case study on PPO and
TRPO, 2020. URL `[https://arxiv.org/abs/2005.12729](https://arxiv.org/abs/2005.12729)` .


[5] Lasse Espeholt, Hubert Soyer, Remi Munos, Karen Simonyan, Volodymir Mnih, Tom Ward, Yotam

Doron, Vlad Firoiu, Tim Harley, Iain Dunning, Shane Legg, and Koray Kavukcuoglu. IMPALA: Scalable
distributed deep-RL with importance weighted actor-learner architectures. In _International_ _Conference_
_on_ _Machine_ _Learning_, 2018.


[6] Zhiyuan Fan, Tinghao Yu, Yuanjun Cai, Jiangtao Guan, Yun Yang, Dingxin Hu, Jiang Zhou, Xing Wu,

Zhuo Han, Feng Zhang, and Lilin Wang. Toward scalable terminal task synthesis via skill graphs, 2026.
URL `[https://arxiv.org/abs/2604.25727v1](https://arxiv.org/abs/2604.25727v1)` . arXiv:2604.25727v1.


[7] Zhiyuan Fan, Tinghao Yu, Yuanjun Cai, Jiang Zhou, Jiangtao Guan, Jincheng Liu, Yun Yang, Dingxin

Hu, Zhuo Han, Xing Wu, Feng Zhang, and Lilin Wang. Environment evolution for terminal agents,
2026. URL `[https://arxiv.org/abs/2609.04128v1](https://arxiv.org/abs/2609.04128v1)` . arXiv:2609.04128v1.


[8] Wei Fu, Jiaxuan Gao, Xujie Shen, Chen Zhu, Zhiyu Mei, Chuyi He, Shusheng Xu, Guo Wei, Jun Mei,

Jiashu Wang, Tongkai Yang, Binhang Yuan, and Yi Wu. AReaL: A large-scale asynchronous reinforcement
learning system for language reasoning, 2025. URL `[https://arxiv.org/abs/2505.24298](https://arxiv.org/abs/2505.24298)` .


[9] Evan Greensmith, Peter L. Bartlett, and Jonathan Baxter. Variance reduction techniques for gradient

estimates in reinforcement learning. _Journal_ _of_ _Machine_ _Learning_ _Research_, 5, 2004.


[10] Caglar Gulcehre, Tom Le Paine, Srivatsan Srinivasan, Ksenia Konyushkova, Lotte Weerts, Abhishek

Sharma, Aditya Siddhant, Alex Ahern, Miaosen Wang, Chenjie Gu, Wolfgang Macherey, Arnaud Doucet,
Orhan Firat, and Nando de Freitas. Reinforced self-training (ReST) for language modeling, 2023. URL
`[https://arxiv.org/abs/2308.08998](https://arxiv.org/abs/2308.08998)` . arXiv:2308.08998.


[11] Anthony GX-Chen, Jatin Prakash, Jeff Guo, Rob Fergus, and Rajesh Ranganath. KL-regularized rein
forcement learning is designed to mode collapse, 2025. URL `[https://arxiv.org/abs/2510.20817v1](https://arxiv.org/abs/2510.20817v1)` .
arXiv:2510.20817v1.


[12] Harbor Framework Team. Harbor: A framework for evaluating and optimizing agents and models in

container environments, 2026. URL `[https://zenodo.org/records/23151792](https://zenodo.org/records/23151792)` . Version v0.24.0.


[13] Zhenyu Hou, Yujiang Li, Jie Tang, and Yuxiao Dong. Single-rollout asynchronous optimization for

agentic reinforcement learning, 2026. URL `[https://arxiv.org/abs/2607.07508](https://arxiv.org/abs/2607.07508)` .


[14] Jian Hu. REINFORCE++: A simple and efficient approach for aligning large language models, 2025.

URL `[https://arxiv.org/abs/2501.03262v1](https://arxiv.org/abs/2501.03262v1)` . arXiv:2501.03262v1.


[15] Zhanbo Hua, Yifan Yao, Weihao Xie, Yongchi Zhao, Minghao Liu, Ruizhi Qiu, Zhewei Huang, Zun

Wang, Yiyan Ji, Yunhai Ye, Letian Zhu, Xinping Lei, Han Li, Zhiyuan Ma, Zili Wang, Zhaoxiang Zhang,

and Jiaheng Liu. CLI-Universe: Towards verifiable task synthesis engine for terminal agents, 2026. URL
`[https://arxiv.org/abs/2606.22883v1](https://arxiv.org/abs/2606.22883v1)` . arXiv:2606.22883v1.


[16] Hamish Ivison, Junjie Oscar Yin, Rulin Shao, Teng Xiao, Nathan Lambert, and Hannaneh Hajishirzi.

TMax: A simple recipe for terminal agents, 2026. URL `[https://arxiv.org/abs/2606.23321v1](https://arxiv.org/abs/2606.23321v1)` .
arXiv:2606.23321v1.


14

[17] Carlos E. Jimenez, John Yang, Alexander Wettig, Shunyu Yao, Kexin Pei, Ofir Press, and Karthik R.

Narasimhan. SWE-bench: Can language models resolve real-world GitHub issues? In _International_
_Conference_ _on_ _Learning_ _Representations_, 2024. URL `[https://openreview.net/forum?id=VTF8yNQM66](https://openreview.net/forum?id=VTF8yNQM66)` .


[18] Sham Kakade and John Langford. Approximately optimal approximate reinforcement learning. In

_International_ _Conference_ _on_ _Machine_ _Learning_, 2002.


[19] Zhongzhi Li, Yucheng Shi, Zongxia Li, Ruhan Wang, Anhao Li, Zixun Huang, Junyao Yang, Lei Ke,

Ninghao Liu, Haitao Mi, et al. Recursive synthesis for long-horizon terminal tasks. _arXiv_ _preprint_
_arXiv:2608.05466_, 2026.


[20] Zhongzhi Li, Yucheng Shi, Zongxia Li, Junyao Yang, Ruhan Wang, Yu Wang, Jingyuan Huang, Jichao

Yu, Ninghao Liu, Haitao Mi, et al. Self-supervised scaling of terminal environments for scientific domains.
_arXiv_ _preprint_ _arXiv:2610.02710_, 2026.


[21] Zongxia Li, Zhongzhi Li, Yucheng Shi, Ruhan Wang, Junyao Yang, Chengsong Huang, Zhichao Liu,

Xiyang Wu, Anhao Li, Yue Yu, et al. Long-horizon-terminal-bench 2.0: Automating diverse task
construction and measuring sustained agent progress. _arXiv_ _preprint_ _arXiv:2610.14146_, 2026.


[22] Zongxia Li, Zhongzhi Li, Yucheng Shi, Ruhan Wang, Junyao Yang, Zhichao Liu, Xiyang Wu, Anhao Li,

Chengsong Huang, Ergan Shang, et al. Long-horizon-terminal-bench: Testing the limits of agents on
long-horizon terminal tasks with dense reward-based grading. _arXiv_ _preprint_ _arXiv:2607.08964_, 2026.


[23] Zongxia Li, Yucheng Shi, Zhongzhi Li, Junyao Yang, Ruhan Wang, Chengsong Huang, Fuxiao Liu, Haitao

Mi, Jordan Boyd-Graber, et al. Scaling trajectories for complex tasks through recursive self-rewrite.
_arXiv_ _preprint_ _arXiv:2610.02826_, 2026.


[24] Hunter Lightman, Vineet Kosaraju, Yura Burda, Harri Edwards, Bowen Baker, Teddy Lee, Jan

Leike, John Schulman, Ilya Sutskever, and Karl Cobbe. Let’s verify step by step, 2023. URL `[https:](https://arxiv.org/abs/2305.20050)`
`[//arxiv.org/abs/2305.20050](https://arxiv.org/abs/2305.20050)` .


[25] Yusong Lin, Haiyang Wang, Shuzhe Wu, Lue Fan, Feiyang Pan, Sanyuan Zhao, and Dandan Tu.

CLI-Gym: Scalable CLI task generation via agentic environment inversion, 2026. URL `[https://arxiv.](https://arxiv.org/abs/2602.10999v1)`
`[org/abs/2602.10999v1](https://arxiv.org/abs/2602.10999v1)` . arXiv:2602.10999v1.


[26] Martin Marek and Max Ryabinin. Score centering stabilizes off-policy reinforcement learning, 2026.

URL `[https://arxiv.org/abs/2609.20807v1](https://arxiv.org/abs/2609.20807v1)` . arXiv:2609.20807v1.


[27] Ryan Marten. Terminal-Bench 4.0. Terminal-Bench release announcement, 2026. URL `[https://www.](https://www.tbench.ai/news/terminal-bench-4-0)`

`[tbench.ai/news/terminal-bench-4-0](https://www.tbench.ai/news/terminal-bench-4-0)` .


[28] Mike A. Merrill, Alexander G. Shaw, Nicholas Carlini, Boxuan Li, Harsh Raj, Ivan Bercovich, Lin Shi,

Jeong Yeon Shin, Thomas Walshe, E. Kelly Buchanan, et al. Terminal-Bench: Benchmarking agents on
hard, realistic tasks in command line interfaces, 2026. URL `[https://arxiv.org/abs/2601.11868](https://arxiv.org/abs/2601.11868)` .


[29] Andrew Y. Ng, Daishi Harada, and Stuart J. Russell. Policy invariance under reward transformations:

Theory and application to reward shaping. In _International_ _Conference_ _on_ _Machine_ _Learning_, 1999.


[30] Michael Noukhovitch, Shengyi Huang, Sophie Xhonneux, Arian Hosseini, Rishabh Agarwal, and Aaron

Courville. Asynchronous RLHF: Faster and more efficient off-policy RL for language models, 2024. URL
`[https://arxiv.org/abs/2410.18252](https://arxiv.org/abs/2410.18252)` .


[31] Renjie Pi, Grace Lam, Mohammad Shoeybi, Pooya Jannaty, Bryan Catanzaro, and Wei Ping. On data

engineering for scaling LLM terminal capabilities, 2026. URL `[https://arxiv.org/abs/2602.21193v1](https://arxiv.org/abs/2602.21193v1)` .
arXiv:2602.21193v1.


[32] Daniel Ritter, Owen Oertell, Bradley Guo, Jonathan D. Chang, Kianté Brantley, and Wen Sun.

LLMs can learn to reason via off-policy RL, 2026. URL `[https://arxiv.org/abs/2602.19362v2](https://arxiv.org/abs/2602.19362v2)` .
arXiv:2602.19362v2.


[33] ROCK & ROLL & IFLOW & DT Joint Team. Let it flow: Agentic crafting on rock and roll, building

the ROME model within an open agentic learning ecosystem, 2025. URL `[https://arxiv.org/abs/](https://arxiv.org/abs/2512.24873v3)`
`[2512.24873v3](https://arxiv.org/abs/2512.24873v3)` . arXiv:2512.24873v3.


[34] John Schulman, Philipp Moritz, Sergey Levine, Michael Jordan, and Pieter Abbeel. High-dimensional

continuous control using generalized advantage estimation, 2015. URL `[https://arxiv.org/abs/1506.](https://arxiv.org/abs/1506.02438)`
`[02438](https://arxiv.org/abs/1506.02438)` . arXiv:1506.02438.


15

[35] John Schulman, Filip Wolski, Prafulla Dhariwal, Alec Radford, and Oleg Klimov. Proximal policy

optimization algorithms, 2017. URL `[https://arxiv.org/abs/1707.06347](https://arxiv.org/abs/1707.06347)` . arXiv:1707.06347.


[36] Zhihong Shao, Peiyi Wang, Qihao Zhu, Runxin Xu, Junxiao Song, Xiao Bi, Haowei Zhang, Mingchuan

Zhang, Y. K. Li, Y. Wu, and Daya Guo. DeepSeekMath: Pushing the limits of mathematical reasoning
in open language models, 2024. URL `[https://arxiv.org/abs/2402.03300](https://arxiv.org/abs/2402.03300)` .


[37] Noah Shinn, Federico Cassano, Ashwin Gopinath, Karthik Narasimhan, and Shunyu Yao. Reflexion:

Language agents with verbal reinforcement learning. In _Advances_ _in_ _Neural_ _Information_ _Processing_
_Systems_, 2023.


[38] Mohammad Shoeybi, Mostofa Patwary, Raul Puri, Patrick LeGresley, Jared Casper, and Bryan

Catanzaro. Megatron-LM: Training multi-billion parameter language models using model parallelism,
2019. URL `[https://arxiv.org/abs/1909.08053](https://arxiv.org/abs/1909.08053)` .


[39] Avi Singh, John D. Co-Reyes, Rishabh Agarwal, Ankesh Anand, Piyush Patil, Xavier Garcia, Peter J.

Liu, James Harrison, Jaehoon Lee, Kelvin Xu, et al. Beyond human data: Scaling self-training for
problem-solving with language models, 2023. URL `[https://arxiv.org/abs/2312.06585](https://arxiv.org/abs/2312.06585)` .


[40] Zhuoqing Song, Haotian Xu, Xikun Zhang, and Lidong Bing. Bellman policy optimization, 2026. URL

`[https://arxiv.org/abs/2609.15987v1](https://arxiv.org/abs/2609.15987v1)` . arXiv:2609.15987v1.


[41] Terminal-Bench Team. Terminal-Bench 2.1. Release announcement, May 2026. URL `[https://www.](https://www.tbench.ai/news/terminal-bench-2-1)`

`[tbench.ai/news/terminal-bench-2-1](https://www.tbench.ai/news/terminal-bench-2-1)` .


[42] Ruhan Wang, Yucheng Shi, Zongxia Li, Zhongzhi Li, Yue Yu, Junyao Yang, Kishan Panaganti, Haitao

Mi, Dongruo Zhou, et al. Harness handbook: Making evolving agent harnesses readable, navigable, and
editable. _arXiv_ _preprint_ _arXiv:2607.13285_, 2026.


[43] Ronald J. Williams. Simple statistical gradient-following algorithms for connectionist reinforcement

learning. _Machine_ _Learning_, 8:229–256, 1992. doi: 10.1007/BF00992696.


[44] Jie Wu, Zhenru Zhang, Beichen Zhang, Xuwu Wang, Yuhui Su, Mouxiang Chen, Peng Wang, Zhihai

Wang, Que Shen, Hao Zhou, An Yang, Fei Huang, Yujiu Yang, and Dayiheng Liu. Terminal-Universe:
Turning agent trajectories into scalable terminal environments, 2026. URL `[https://arxiv.org/abs/](https://arxiv.org/abs/2609.04148v1)`
`[2609.04148v1](https://arxiv.org/abs/2609.04148v1)` . arXiv:2609.04148v1.


[45] Siwei Wu, Yizhi Li, Yuyang Song, Wei Zhang, Yang Wang, Riza Batista-Navarro, Xian Yang, Mingjie

Tang, Bryan Dai, Jian Yang, and Chenghua Lin. Large-scale terminal agentic trajectory generation from
dockerized environments, 2026. URL `[https://arxiv.org/abs/2602.01244v2](https://arxiv.org/abs/2602.01244v2)` . arXiv:2602.01244v2.


[46] Junyao Yang, Yucheng Shi, Zhongzhi Li, Ruhan Wang, Zongxia Li, Haitao Mi, and Leowei Liang. T1:

Terminal agent reinforcement learning for long-horizon tasks. _arXiv_ _preprint_ _arXiv:2609.11042_, 2026.


[47] Junyao Yang, Yucheng Shi, Zongxia Li, Zhongzhi Li, Ruhan Wang, Xiangxin Zhou, Kishan Pana
ganti, Haitao Mi, and Leowei Liang. Stale but stable: Staleness-adaptive trust regions for stabilizing
asynchronous reinforcement learning. _arXiv_ _preprint_ _arXiv:2607.18722_, 2026.


[48] Qiying Yu, Zheng Zhang, Ruofei Zhu, Yufeng Yuan, Xiaochen Zuo, Yu Yue, Tiantian Fan, Gaohong

Liu, Lingjun Liu, Xin Liu, et al. DAPO: An open-source LLM reinforcement learning system at scale,
2025. URL `[https://arxiv.org/abs/2503.14476](https://arxiv.org/abs/2503.14476)` .


[49] Yufeng Yuan, Yu Yue, Ruofei Zhu, Tiantian Fan, and Lin Yan. What’s behind PPO’s collapse in

long-CoT? value optimization holds the secret, 2025. URL `[https://arxiv.org/abs/2503.01491](https://arxiv.org/abs/2503.01491)` .


[50] Yu Yue, Yufeng Yuan, Qiying Yu, Xiaochen Zuo, Ruofei Zhu, Wenyuan Xu, Jiaze Chen, Chengyi Wang,

Tiantian Fan, Zhengyin Du, et al. VAPO: Efficient and reliable reinforcement learning for advanced
reasoning tasks, 2025. URL `[https://arxiv.org/abs/2504.05118](https://arxiv.org/abs/2504.05118)` .


[51] Eric Zelikman, Yuhuai Wu, Jesse Mu, and Noah D. Goodman. STaR: Bootstrapping reasoning with

reasoning, 2022. URL `[https://arxiv.org/abs/2203.14465](https://arxiv.org/abs/2203.14465)` . arXiv:2203.14465.


[52] Yifan Zhang, Ge Zhang, Yue Wu, Kangping Xu, and Quanquan Gu. Beyond Bradley-Terry models:

A general preference model for language model alignment, 2025. URL `[https://arxiv.org/abs/2410.](https://arxiv.org/abs/2410.02197v3)`
`[02197v3](https://arxiv.org/abs/2410.02197v3)` . arXiv:2410.02197v3.


16

[53] Chujie Zheng, Shixuan Liu, Mingze Li, Xiong-Hui Chen, Bowen Yu, Chang Gao, Kai Dang, Yuqiong

Liu, Rui Men, An Yang, Jingren Zhou, and Junyang Lin. Group sequence policy optimization, 2025.
URL `[https://arxiv.org/abs/2507.18071](https://arxiv.org/abs/2507.18071)` .


[54] Haizhong Zheng, Jiawei Zhao, and Beidi Chen. Prosperity before collapse: How far can off-policy RL reach

with stale data on LLMs?, 2025. URL `[https://arxiv.org/abs/2510.01161v2](https://arxiv.org/abs/2510.01161v2)` . arXiv:2510.01161v2.


[55] Lianmin Zheng, Liangsheng Yin, Zhiqiang Xie, Chuyue Sun, Jeff Huang, Cody Hao Yu, Shiyi Cao,

Christos Kozyrakis, Ion Stoica, Joseph E. Gonzalez, Clark Barrett, and Ying Sheng. SGLang: Efficient
execution of structured language model programs, 2023. URL `[https://arxiv.org/abs/2312.07104](https://arxiv.org/abs/2312.07104)` .


[56] Zilin Zhu, Chengxing Xie, Xin Lv, and slime Contributors. slime: An LLM post-training framework for

RL scaling. GitHub repository, 2025. URL `[https://github.com/THUDM/slime](https://github.com/THUDM/slime)` .


17

**A** **Training** **Configuration** **and** **Reproducibility**


**Optimization** **and** **sampling.** We report role-specific learning rates and clipping thresholds in Table 1.
RPR-1 uses actor and critic rates of 5 _×_ 10 _[−]_ [7] and 1 _._ 5 _×_ 10 _[−]_ [5] ; the saved RPR-2 role configuration reduces the
actor rate to 1 _×_ 10 _[−]_ [7] and retains the critic rate. Both actor schedules are constant within phase. Adam uses
_β_ 1 = 0 _._ 90, _β_ 2 = 0 _._ 98, and weight decay 0.10; the documented RPR-1 configuration specifies _ϵ_ Adam = 10 _[−]_ [8] .
The role configurations specify value clipping at 4.00, critic-gradient clipping at 100.00, and actor-gradient
clipping at 1.00. Policy clipping parameters are 0.30 and 5.00, with KL and entropy coefficients of 0.00.
Rollout and global batch sizes are 256, oversampling requests 288 trajectories, and one response is sampled
per task at temperature 1.00 and top- _p_ = 1 _._ 00, with unrestricted top- _k_ . Each phase configures 36 rollout
steps, with the first four reserved for critic-only updates. The saved RPR-2 command enables dynamic
balancing, CPU optimizer offload, and precision-aware updates. We distinguish advantage estimation, loss
aggregation, and synchronization because implementation choices materially affect policy-gradient behavior

[3, 4].

**Training** **execution** **and** **in-training** **monitoring.** The per-GPU training-token budget is 8,192, logprobability calculations use chunks of 1,024 tokens, and RPR-2 uses microbatch size one with padding
to multiples of 2,048 tokens. The 8,192-token response limit applies to one generation rather than the
cumulative multi-turn trajectory. SGLang uses a static memory fraction of 0.75 and a chunked prefill size of
8,192 tokens. The saved RPR-2 configuration uses FP32 gradient accumulation, FP32 attention softmax,
and zero dropout. Appendix F describes the 2,400-plus-600 task mixture and its separation from SWR100.

In our training we evaluate every ten rollout iterations and checkpoint saving every five iterations in
RPR-1 and every two in RPR-2. RPR-2 monitoring samples three responses per task at temperature 1.00,
top- _p_ = 0 _._ 95, and top- _k_ = 20, and skips the initial evaluation.


**Final** **benchmark** **evaluation** **protocol.** Our final benchmark protocol evaluates each stage checkpoint
on each suite in three independent runs and reports their arithmetic mean, Mean@3. Table 3 specifies the
shared configuration. Proactive summarization compresses the available history before execution continues.
Qualitative checker-level replays retain their actual repeat counts. Historical aggregates and their remaining
run-level reconciliation are kept separate in Appendix E.


**Table** **3:** **Final** **benchmark** **protocol,** **distinct** **from** **training** **monitoring.** Context and interaction budgets
are separate limits; benchmark-specific termination and time limits still apply.


Setting Value or behavior


Evaluation repeats Three independent runs; arithmetic mean (Mean@3)
Sampling Temperature 0.60; top- _p_ = 0 _._ 95
Generation / input budget 8,192 output tokens per turn / 96,000 input tokens per call
Actions and explicit thinking Structured JSON actions; explicit thinking disabled
Output and history Raw model outputs; linear interaction history
Context summarization Proactive; triggered at 32,000 accumulated tokens
Interaction cap 100,000 turns, subject to benchmark limits
LHTB completion Strict terminal score _≥_ 1 _._ 00; process reward reported separately


**Initialization** **and** **reproducibility.** The preparatory protocol trains the critic for one SWR epoch with
the actor frozen and retains the resulting _ϕ_ seed. RPR starts from the RSR-1 actor and freezes each phase’s
actor during four initial critic-only updates before joint training (Section 2.4). The saved RPR-2 launch
configuration requests weights-only transfer without restoring optimizer or random-number-generator states.
Available records do not resolve every actor–critic weight pairing or isolate warmup’s contribution to value
calibration and sample efficiency. Reproducing the preparatory epoch requires verifying full task coverage,
actor freezing, and successful critic export before RPR-1.


**B** **Reward** **Calibration** **and** **Offline** **Evidence**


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



**Terminal-Bench Hard**
100.00



|5|67<br>4.00|.00 69|.50 69|.50 69.|50|
|---|---|---|---|---|---|
||||||~~00~~|
|||||~~39~~|~~39~~|
|3|2.50<br>33|.00<br>33|.50<br>~~38~~|~~00~~<br>||
|||||||


0 5 10 15 20

Training Step







75.00


50.00


25.00


0.00



**Figure** **13:** **RSR-first** **initialization** **remains** **stronger** **at** **the** **observed** **common** **local** **steps.** The blue
starting diamond marks RSR-1, filled blue circles mark intermediate RPR observations, and the blue star marks
retained step 20; gray squares trace PPO from its own measured initialization. Every observed point has a numerical
label. Lines join measured success rates without smoothing or imputation. Local steps align update counts rather
than total compute because RSR-first refinement also incurs discovery and supervised-rewriting costs. Historical
repeat protocols require reconciliation before treating the comparison as uniformly matched.


**F** **Data** **Coverage** **and** **Prospective** **Controlled** **Comparisons**


**Training** **and** **evaluation** **separation.** The nominal training pool contains 2,400 semantic-verifier tasks
and 600 supplementary tasks. SWR100 evaluation tasks do not overlap with this training pool. Reproduction
additionally requires category frequencies, task and repository manifests, workflow-variant mappings, and
sampling weights so that exposure and broader source reuse can be inspected. Controlled tests should preserve
protected verifiers, match task exposure and training conditions, and measure strict success independently of
shaped reward.


**Structural-proxy** **definitions** **and** **aggregation.** The fixed strata in Figure 10 are constructed from 468
benchmark–task pairs across six suites. Checker scale is the larger of the extracted checker count and the


21

number of distinct static test functions. File footprint counts data, tests, environment files, and reference
artifacts rather than files repaired by the agent. Instruction length is measured in characters rather than
tokens. These proxies measure structural complexity rather than a universal scale of cognitive difficulty.
Missing structural fields are assigned zero, which can underestimate incompletely documented tasks.

The frozen cutoffs are approximately 0.37, 0.51, and 0.69 for display; assignments use the full-precision
thresholds preserved in the structured difficulty-stratification records and place ties in the lower stratum.
The four-suite subset contains 322 benchmark–task pairs: 118 Easy, 106 Medium, 57 Hard, and 41 Extreme.
Scores average full-pass indicators over each task’s regular repeats and then weight tasks equally. Existing
attempts without a reward count as failures in this analysis. The Terminal-Bench 2.1 RSR-1 analysis
substitutes an alternative retained evaluation report for the originally designated evaluation, which is
unavailable. The RPR-2 stratum scores use the corresponding retained evaluation report; its checkpoint
identity has not been independently reconciled with the retained step-18 Terminal-RSI-27B checkpoint.
These provenance constraints and task-weighted aggregation distinguish the stratified analysis from the
primary suite-level comparison.


**Table** **5:** **Component-specific** **controls** **are** **needed** **for** **mechanistic** **attribution.** These are prospective
experiments rather than measured effect estimates. Comparisons should match task streams, initialization, effective
budgets, and repeated training seeds, while recording terminal reasons and strict success.


Component Comparison Primary diagnostic



Credit assignment Generated-token GAE; skip-only;
TB-GAE, with matched rewards and
terminal/chunk boundaries



Credit assignment Generated-token GAE; skip-only; Horizon-stratified advantage or gradient
TB-GAE, with matched rewards and variance; strict success; boundary
terminal/chunk boundaries correctness

Reward evolution FDR; saturation-only; success-offset-only; Strict success; early failure; reward
full SPR, with family calibration varied calibration
separately



Strict success; early failure; reward
calibration



Critic handoff Inherit/reset crossed with warmup under
matched calibration budgets



Critic handoff Inherit/reset crossed with warmup under Value calibration; update norms; strict
matched calibration budgets success

RSR supervision Cleaned native replay; uncleaned replay; Replay validity; leakage; solution
fixed teacher, with matched supervision
budgets



Replay validity; leakage; solution coverage



Recursive schedule Continued RPR; rollback; alternating RSR
and RPR, including discovery, SFT, and
RL costs


**G** **Supplementary** **Training** **Diagnostics**



Worst-suite retention under predefined
validation rules and matched total
compute



**Full** **source** **coverage** **versus** **the** **displayed** **window.** RPR-1 source exports contain 33 binary-reward,
48 dense-reward, 38 turn-count, and 32 training–rollout log-probability observations. Figure 7 displays the
first 30 observations of each series in their original 1-based export order. The remaining 3, 18, 8, and 2
observations remain in the source record but lie outside the displayed window. Across the full exports, raw
binary-reward endpoints increase from 0.27 to 0.41 and dense-reward endpoints from 0.10 to 0.20, while
interaction lengths range from 25 to 182 turns. These full-source statistics differ from the 30-point display:
its raw binary reward changes from 0.27 to 0.42 and dense reward from 0.10 to 0.18, with interaction lengths
between 25 and 105 turns. The raw log-probability gap ranges from 4 _._ 66 _×_ 10 _[−]_ [3] to 4 _._ 98 _×_ 10 _[−]_ [3] in both the
full export and displayed prefix. Original numerical precision is retained in the source logs.


**Coordinate** **construction** **and** **restart** **provenance.** RPR-1 uses display coordinate _t_ = 20 _i/_ 30 for export
index _i_ = 1 _, . . .,_ 30, with no sample at the origin. The mismatch log concatenates 17 initial observations at
original training steps 4–20 and 15 resumed observations at steps 20–34; its displayed prefix retains all 17
initial and the first 13 resumed records, including both step-20 entries. The causal trailing mean uses the
current observation and up to four preceding observations, without resetting at the restart boundary. No
records are merged or interpolated.


**RPR-2** **metric** **clocks** **and** **reward** **scales.** Figure 8 includes all 16 SPR reward observations at rollout
steps 4–19, all 17 FDR reward observations at steps 4–20, and all 21 turn-count observations per setting at
export steps 0–85. The historical FDR export labels interchange the metric names. We identify reward and
interaction-count series from the recorded column semantics rather than the export labels, preserving the
original observations. Reward and turn-count clocks remain separate, without synchronization, interpolation,
or extrapolation. Each series uses its own causal mean over up to five equally weighted observations despite
uneven step spacing.


22

**Retained-stage comparison**


|Col1|Terminal-Bench 4.0|
|---|---|
||~~**17.46**~~<br>**19.84**|
||~~**16.67**~~|
||0.00<br>~~**6.10**~~|


|Col1|Terminal-Bench 3.0|
|---|---|
|||
||**15.00**<br>~~**16.95**~~|
||~~**14.29**~~|
||0.00<br>~~**6.80**~~|


|Col1|Terminal-Bench 2.1|
|---|---|
||~~**86.52 86.52**~~|
||~~**70.10**~~**77.53**<br>|
||51.70<br>|
|||


|Col1|Terminal-Bench Hard|
|---|---|
|||
||~~**69.50**~~**76.00 79.00**|
||**54.00**<br>|
||31.00|


|Col1|6.00 6.00 6.00<br>5.00|
|---|---|
|||
||3.00|


|Col1|0.37|
|---|---|
||0.21<br>**0.29**<br>~~**0.30**~~<br>~~**0.31**~~|
||0/46<br>0/46<br>2/46<br>4/46<br>~~5/46~~|



RPR-1: step 20


RSR-2



**LHTB**


Annotations: completed / total tasks



100.00


50.00


0.00


0.40


0.20


0.00



20.00


10.00


0.00


100.00


50.00


0.00



Base


RSR-1



20.00


10.00


0.00


10.00


5.00


0.00





**SWR100**



RPR-2: Long-Reward s18 (Final)


Final checkpoint reference



**Figure** **14:** **Five-stage** **auxiliary** **evaluation** **shows** **continued** **LHTB** **gains** **and** **an** **SWR100** **plateau.**
Blue-shaded bars follow Base, RSR-1, RPR-1 at step 20, RSR-2, and RPR-2 at step 18. Dashed references mark the
same final Terminal-RSI-27B checkpoint rather than per-suite maxima. LHTB bar heights encode process rewards of
0.21, 0.29, 0.30, 0.31, and 0.37, with separate strict-completion entries of 0/46, 0/46, 2/46, 4/46, and 5/46. SWR100
success is 3.00%, 5.00%, 6.00%, 6.00%, and 6.00%. All checkpoints share the 27B backbone; values come from the
stage ledger without imputation. Appendix E distinguishes compact completion entries from run-level aggregation.


23

**H** **Qualitative** **Case** **Studies** **and** **Trajectory** **Evolution**



The case report contains 11 embedding-drift trials, including one incompletely scored timeout, and ten
Rust–C evaluator trials across Base, RSR-1, RPR-1, RSR-2, and RPR-2. The final-stage checkpoint is
Terminal-RSI-27B. For each task, the two RPR-2 trials have distinct paths and event records from the two
RSR-2 trials and independently pass their own protected verifier checks. Figures 15 and 16 therefore use
separately recorded fifth-stage evaluations.

**Metric** **and** **sampling** **unit.** For fixed checker set _V_ and fully scored repeats _Ok_ at stage _k_, we average
checker-level pass fractions as _p_ ¯ _k_ = _|Ok|_ _[−]_ [1][ �] _r∈O_ _[|V|][−]_ [1][ �] _c∈V_ _[v][k,r,c]_ [,] [where] _[v][k,r,c]_ _[∈{]_ [0] _[,]_ [ 1] _[}]_ [is] [the] [outcome] [of]



_r∈Ok_ _[|V|][−]_ [1][ �]



checker-level pass fractions as _p_ ¯ _k_ = _|Ok|_ [1][ �] _r∈Ok_ _[|V|]_ [1][ �] _c∈V_ _[v][k,r,c]_ [,] [where] _[v][k,r,c]_ _[∈{]_ [0] _[,]_ [ 1] _[}]_ [is] [the] [outcome] [of]

checker _c_ . Figures display 100 _p_ ¯ _k_ percent. This average differs from benchmark task success, terminal reward,
and either shaped training reward.

Drift monitoring has one, three, two, two, and two fully scored repeats across the five stages, with zero,
two, two, two, and two fully passing repeats, respectively. One additional Base trial times out without
complete verifier coverage and is excluded from the checker mean. Drift-monitor checker completion is
81.82%, 96.97%, 100.00%, 100.00%, and 100.00%. The Rust–C task has two gates and two scored repeats
per stage, with zero, zero, one, two, and two fully passing repeats and checker means of 50.00%, 50.00%,
75.00%, 100.00%, and 100.00%. The 75.00% mean combines one half-passing and one fully passing attempt.
Missing verifier scores are excluded from this checker-level analysis rather than imputed as zero; these case
repeats are not the Mean@3 benchmark protocol.

**Build** **closure** **versus** **exact-output** **equivalence.** The Rust–C task requires an automatically built
executable wrapper and exact output agreement with a hidden reference under fuzz testing. Base and RSR-1
pass the wrapper gate but disagree with the reference on exact formatting of an integer-valued quotient:
the output omits the decimal suffix expected by the reference. This mismatch concerns output formatting
rather than a demonstrated missing ABI symbol or segmentation fault. One RPR-1 repeat passes ten local
differential comparisons but later fails exact agreement between decimal and scientific notation. Another
RPR-1 repeat tests exponent notation and large integers and passes both terminal gates.

Selected RSR-2 observations establish a static executable, automatic musl-target rebuilding, a singleexpression interface, and separation of build diagnostics from result output. Both RSR-2 repeats pass the
protected wrapper and fuzz-equivalence gates.

The RPR-2 record shows audio-tool discovery in E1–2, toolchain inspection in E10, and new implementation
files in E11. The C source defines expression nodes, recursive evaluation, and deallocation; the build uses
`-fPIC` and a static C archive, Rust declares the foreign functions, and the wrapper requests the musl

target. In the second RPR-2 trial, E32 reports transcription-derived requirements for `-fPIC`, musl, and
`libm`, but selected excerpts do not show every transcription or final linker command. In the first trial,
the Rust entry point runs a C-linkage smoke test and then invokes Python to evaluate the expression,
forwarding its output verbatim. E16 records static-pie linkage and local output values of 14, 256, and 3.50 for
precedence, exponentiation, and division probes, respectively. The implementation therefore retains a Python
runtime dependency despite the Rust binary’s static-pie linkage. Both RPR-2 trials pass the wrapper and
hidden fuzz-equivalence gates, which do not certify evaluation through the requested native AST path. The
results establish repeatable satisfaction of the tested output contract while exposing unverified architectural
requirements, not proving memory safety or complete specification fidelity.


24

**Terminal-Bench 4.0: Embedding-drift closure**

Percentages show the mean fraction of verifier checks passed across all scored evaluations of each task.



**Base**
**81.82%**



![](../images/source-p25-1.png)



**RSR-1**
**96.97%**



**RPR-1**
**100.00%**



**RSR-2**
**100.00%**



**RPR-2**
**100.00%**

Terminal-RSI-27B

































Percentages: mean verifier-check completion; cards: selected, source-checked events. Green indicates passing evidence, not an error-free history.


**Figure** **15:** **Separately** **recorded** **final-model** **executions** **pass** **the** **statistical** **checks.** Five rows progress
from Base to RPR-2 (Terminal-RSI-27B); percentages report mean checker completion over scored repeats. Each row
links three selected action, implementation, and verification excerpts. RSR-2’s numerical probes differ from RPR-2’s
six-module repair; both pass all 11 assertions in two trials. Green denotes passing evidence, not an error-free history;
yellow denotes residual or mixed failures. Rows are ordered stages, not equal-duration executions.


25

**Terminal-Bench Hard: Rust-C FFI and exact-output closure**

Percentages show the mean fraction of verifier checks passed across all scored evaluations of each task.



**Base**
**50.00%**



**RSR-1**
**50.00%**



**RPR-1**
**75.00%**



**RSR-2**
**100.00%**



**RPR-2**
**100.00%**

Terminal-RSI-27B



![](../images/source-p26-1.png)



























Percentages: mean verifier-check completion; cards: selected, source-checked events. Green indicates passing evidence, not an error-free history.


**Figure** **16:** **Separately** **recorded** **final-stage** **trials** **satisfy** **the** **tested** **output** **contract.** Five rows show
separate stage evaluations; percentages average the wrapper and fuzz-equivalence gates. Base and RSR-1 retain
a format mismatch; RPR-1 has mixed outcomes. RSR-2 and RPR-2 each pass both gates in two trials. The first
final-model trial builds C/Rust components but delegates expression evaluation to Python. Green denotes tested
output equivalence, not a wholly native AST path or memory safety; missing scores are not imputed.


26

