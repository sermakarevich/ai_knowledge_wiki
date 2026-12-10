> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Introduction — Terminal Agents Are Evaluated
**In one sentence:** Terminal agents are judged by persistent executable-environment change verified against a protected verifier, and Terminal-RSI addresses temporal dilation, value drift across recursive supervision, and misaligned partial credit by alternating actor-only Recursive Self-Rewrite (RSR) with critic-inheriting Recursive Policy-Refine (RPR), Turn-Boundary Skip-Observation GAE, and Family Dense → Success-Prioritized reward evolution.
## Key points
- Terminal evaluation requires repository inspection, dependency repair, and recovery culminating in a state that passes a protected verifier (SWE-bench, Terminal-Bench), while Long-Horizon-Terminal-Bench adds long dependency chains where substantial local progress need not yield any complete solution.
- Temporal dilation: hundreds of tokens can express one shell action while thousands of observation tokens add no policy decisions, so GAE over an interleaved token chain attenuates distant credit by textual length and two executions with identical decisions and outcome can receive different credit because of verbose logs.
- Masking observations from the policy loss does not remove their recursion nodes, and chunking versus summarization differ: splitting an unchanged chain permits exact boundary transport, whereas summarization changes conditioning history and may remove details needed for future decisions.
- Value drift across recursive supervision: Recursive Self-Rewrite (RSR) transfers complementary-harness discoveries via runbook planning, leakage review, and fresh public execution; rewriting shifts the actor's preferred actions and hence the critic's histories, further RL shifts distributions again, and reward recalibration changes the predicted return — resetting the critic discards outcome structure while uncalibrated transfer retains systematic errors.
- Fixed-trajectory reward analysis shows the proxy–outcome mismatch concretely: under the earlier reward failures receive 50.09% of total reward mass, and some failures pass every executed scenario check but miss the terminal gate; independent rescoring reduces failed reward share from 50.09% to 28.72% while preserving outcome labels.
- Terminal-RSI alternates actor-only RSR with critic-inheriting Recursive Policy-Refine (RPR), starting from the RSR-1 actor and a Warm-up Critic Model, with phase-local value calibration, reward evolution, and a lower actor-rate reduction in the second cycle; supervised transitions preserve critic weights and each RPR phase adapts inherited values before joint optimization.
- Terminal-RSI-27B reaches 50.58% four-suite mean success, up 29.90 and 16.33 percentage points over Base and RSR-1, with LHTB at 0.37 process reward and 5/46 strict completions and SWR100 doubling to 6.00%.
- Turn-Boundary Skip-Observation GAE (TB-GAE) retains token-specific baselines while applying decay across turns; Family Dense Reward (FDR) calibrates family progress and Success-Prioritized Reward (SPR) separates strict success from bounded partial credit.
---
## Evaluation framing
**Covers:** §1 Introduction — terminal evaluation and learning loop

Terminal agents are evaluated by persistent changes to an executable environment. Benchmarks such as SWE-bench and Terminal-Bench require repository inspection, dependency repair, and recovery to culminate in a state that passes a protected verifier [17, 28]. Long-Horizon-Terminal-Bench extends this challenge to long dependency chains, where substantial local progress need not produce a single complete solution [22].

Learning must therefore connect successful exploration to reproducible execution and connect delayed verification to the decisions that made it possible. Neither fluent plans nor an increasing count of locally passed checks alone closes this loop.

## Temporal dilation
**Covers:** §1, first obstacle

A first obstacle is _temporal dilation_: the clock of token generation differs from the clock of environmental change. Hundreds of tokens can express one shell action, while thousands of observation tokens introduce no additional policy decisions. When GAE traverses an interleaved token chain, repeated discount and trace factors attenuate distant credit according to textual length [13, 34].

Masking observations from the policy loss does not remove their recursion nodes. Two executions with the same decisions and terminal outcome can thus receive different credit simply because one produces more verbose logs.

Long contexts also motivate chunking and summarization, but these operations are different: splitting an unchanged chain permits exact boundary transport, whereas summarization changes the conditioning history and may remove details needed for future decisions.

## Value drift across recursive supervision
**Covers:** §1, second obstacle

A second obstacle is _value drift across recursive supervision_. Repository-grounded trajectories, environment inversion, and task synthesis broaden executable supervision [25, 31, 45]. **Recursive Self-Rewrite (RSR)** transfers complementary-harness discoveries through runbook planning, leakage review, and fresh public execution [23].

Rewriting changes which actions the actor prefers and therefore which histories its critic encounters. Subsequent reinforcement changes these distributions again; reward recalibration additionally changes the return being predicted. Resetting the critic discards learned outcome structure, whereas transferring it without calibration can retain systematic prediction errors.

## Reward alignment and fixed-trajectory analysis
**Covers:** §1, reward-alignment difficulty

Reward alignment introduces a related difficulty. Terminal task families expose different numbers of semantic checks, and a failed trajectory can accumulate many passing checks without satisfying the complete execution contract. A single global scale can overemphasize families with large verifiers; a purely proportional progress reward can continue to favor incomplete behavior after the policy becomes capable of strict success.

> "Our fixed-trajectory analysis makes this distinction concrete: under the earlier reward, failures receive 50.09% of total reward mass, and some failures pass every executed scenario check but miss the terminal gate."

The objective is not to eliminate partial credit, which supports exploration, but to keep such credit subordinate to verified completion as training progresses.

## Terminal-RSI overview and contributions
**Covers:** §1, proposed method and contributions (i)–(iii)

We introduce **Terminal-RSI**, alternating actor-only RSR with critic-inheriting **Recursive Policy-Refine (RPR)**. Starting from the RSR-1 actor and a **Warm-up Critic Model**, RPR coordinates phase-local value calibration with reward evolution and a lower actor-rate reduction in the second cycle. We build on T1 terminal infrastructure, PPO, GAE, and value-preparation precedents [35, 46, 49, 50].

Their recursive coupling is the focus: supervised transitions preserve critic weights, and each new policy-refinement phase adapts inherited values before joint optimization. Asynchronous execution further requires distinguishing pipeline scheduling from the likelihood mismatch induced by policy updates and training–inference implementation differences [47].

Contributions as stated in the chunk:

- (i) **A recursive actor–critic framework.** Specified as Base, RSR-1, RPR-1, RSR-2, and RPR-2 through verified rewriting, critic handoff, and phase-adaptive optimization. The initial critic-only epoch and four-update phase-local calibrations serve distinct roles, preserving useful return structure without assuming that values remain calibrated after each actor transition.
- (ii) **Credit assignment and reward evolution.** **Turn-Boundary Skip-Observation GAE (TB-GAE)** retains token-specific baselines while applying decay across turns, with characterization of fixed-input continuation, truncation error, and conditional variance. **Family Dense Reward (FDR)** calibrates family progress; **Success-Prioritized Reward (SPR)** separates strict success from bounded partial credit. Independent rescoring reduces failed reward share from 50.09% to 28.72%, preserving outcome labels across reward variants and isolating their allocation of credit.
- (iii) **Extensive evaluation across multiple terminal benchmarks.** **Terminal-RSI-27B** reaches **50.58%** four-suite mean success, up 29.90 and 16.33 percentage points over Base and RSR-1. LHTB reaches **0.37** process reward and **5/46** strict completions; SWR100 doubles to **6.00%**.

![Overall framework: recursive loop carrying critic weights through supervised transitions](images/source-p3-1.png)

> "Figure 2: The recursive loop carries critic weights through supervised transitions. Blue blocks distinguish actor-only RSR from joint actor–critic RPR; the bypass preserves the critic, and feedback returns the retained policy to the next cycle. The initial actor is RSR-1; Warm-up Critic Model denotes the prepared value network."

## Interaction, supervision, and parameter handoff
**Covers:** §2 Terminal-RSI Method through §2.1 (partial, as present in chunk)

Let _x ∼ D_ specify a task, sandbox, and protected verifier, with public instruction _x_pub_. Given history _h_t = (x_pub, o_0, a_0, …, o_t)_, the actor samples _a_t ∼ π_θ_(·|h_t)_ and the environment returns _o_{t+1}_. For _T_ turns, the trajectory law factors into actor decisions and environment transitions:

> _P_θ_(τ|x) = P(o_0|x) ∏_{t=0}^{T−1} π_θ_(a_t|h_t) P(o_{t+1}|h_t, a_t). (1)

Strict success _S ∈ {0,1}_ requires the complete protected verifier rather than an agent declaration or a subset of passed checks. The method follows T1's Token-In, Token-Out contract to preserve sampled output-token identities and mask observations from direct policy loss; reconstructed histories can still differ in conditioning [46].

**Verified rewriting.** Following Li et al. [23], discovery retains (_x, τ, H_) generated by the retained actor only when _V_x(τ) = 1_. The planner receives _p_plan = I_plan ⊕ x_pub ⊕ C(τ)_, where _⊕_ concatenates inputs and _C_ removes harness-control messages. A reviewer seeing only the public task and runbook applies the binary schema, artifact, and compatibility gate _q(x,b)_. Fresh execution by the retained actor under target harness _H_0_ with private guidance is denoted _E_k(x,b)_; acceptance combines verification and leakage screening as _a_x(τ) = V_x(τ) q_leak(τ)_.

Accepted replay and actor-only supervision are given in the chunk as:

> _b_ℓ_ ∼ π_{θ_k^+} (·|p_plan), τ^−_{ℓm} ∼ E_k(x,b_ℓ), q(x,b_ℓ)=1, Q^{clean}_k = Unif{P(τ^−_{ℓm}) : a_x(τ^−_{ℓm})=1}, (2)_

> _L_RSR(θ) = −E_{Q^{clean}_k} Σ_j m_j log π_θ_(y_j|h_j). (3)_

Here _ℓ ≤ K_ and _m ≤ M_ index runbooks and execution repeats; _P_ removes private runbooks and reviewer dialogue. Uniform sampling preserves the accepted multiset's multiplicities. For nonempty _Q^{clean}_k_, _m_j ∈ {0,1}_ selects generated decisions _y_j_ with public prefixes _h_j_, while critic weights remain fixed. The forward-KL interpretation requires Appendix D's native-replay and masking assumptions.

**Critic initialization and transfer.** One SWR epoch with the RSR-1 actor frozen prepares the **Warm-up Critic Model**, _φ_seed_, for RPR-1. RPR-2 inherits the retained RPR-1 critic through actor-only RSR-2, building on value-preparation precedents [46, 49, 50]. Retained parameters initialize the next rewrite and critic calibration, keeping the actor fixed during value updates (Eq. 4 in chunk, garbled in extraction). The chunk states the consequence as:

> "Thus Δφ|_RSR = 0. Each RPR phase recalibrates the critic with its actor frozen before joint updates; these four updates are distinct from the initial full epoch."

Weight transfer preserves learned return structure without assuming continued calibration after policy and reward changes.

![Single recursive step: rewriting and policy refinement update different parameters](images/source-p4-1.png)

> "Figure 3: Rewriting and policy refinement update different parameters. The left branch discovers, rewrites, and verifies actor demonstrations; Recursive Policy-Refine (RPR) combines inherited values, reward calibration, and Turn-Boundary Skip-Observation GAE (TB-GAE). Phase-local critic calibration comprises four critic-only updates before joint training, not before each PPO minibatch."

**Policy refinement.** For generated positions _u_j_ in phase _k_, the chunk defines the actor- and reward-dependent value _V^{π}_k_ (Eq. 5, garbled in extraction). Here _L_ counts generated tokens, distinct from _T_ interaction turns and _M_ execution repeats. Section 2.3 defines _Γ_i_, termination indicator _d_i_, and turn mapping _t(j)_. The reward module supplies _r^{(k)}_; TB-GAE supplies advantages and targets for joint PPO updates.

## Reward evolution: family calibration and success prioritization
**Covers:** §2.2 (partial; chunk ends mid-Eq. 7)

> "FDR calibrates partial progress; SPR separates strict success from bounded partial credit."

Let _P ≥ 0_ count passed non-hygiene checks, _S ∈ {0,1}_ indicate strict terminal success, and _f_ identify the task family. Both rewards use valid Common Test Report Format (CTRF) grading or fall back to _S_.

**Family Dense Reward (FDR).** FDR normalizes progress by _D_f = q_{0.90}(N|f) > 0_, the historical family quantile of total non-hygiene calibration checks _N_, with fallback 82:

> _R_FDR = max(P/D_f, 0.00), if the verification report is valid, S, otherwise. (6)_

Divisors are frozen within a phase. For valid grading, the lower bound is redundant under _P ≥ 0_; FDR has constant marginal credit _1/D_f_, no separate completion bonus, and no uniform upper bound over check counts. Appendix B details the calibration population and family table.

**Success-Prioritized Reward (SPR).** In 4,352 audited trajectories, failures receive 50.09% of FDR reward mass; 158 failures score at least one, and 48 pass every executed scenario check but fail the terminal gate. This proxy–outcome mismatch motivates success prioritization and bounded partial credit [2]. The chunk's Eq. (7) for _R_SPR_ is truncated in the supplied chunk text after the valid-report branch _S + P/(P + D'_f)_ and the fallback _S_, so the full SPR definition is not present here.

**Covers:** §1 Introduction through §2.2 Reward evolution (chunk truncated mid-Eq. 7); Figures 2–3 as included in chunk.
