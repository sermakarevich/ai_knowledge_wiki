# Offline recalibration doubles divisors for high-reward-failure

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
