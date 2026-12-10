# **1** **Introduction** Terminal agents are evaluated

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
