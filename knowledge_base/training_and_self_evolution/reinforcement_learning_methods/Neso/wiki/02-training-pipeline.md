[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Training Pipeline for Neso-27B and 4B (Figure 3)

**In one sentence:** Neso-27B is trained in simulation in Stages 1–3 with progress-guided RL and a tree curriculum, then its filtered successful rollouts supervise a Neso-4B student in Stage 4 followed by on-policy RL in Stage 5.

## Key points
- Stages 1–3 train the 27B policy; its filtered rollouts provide supervision for the 4B student in Stage 4, followed by reinforcement learning in Stage 5.
- Neso-27B is first trained in simulation through on-policy reinforcement learning using verifiable physical progress to guide early exploration before shifting to trajectory-level refinement.
- Successful trajectories from the 27B policy are then used to fine-tune Neso-4B, with continued on-policy reinforcement learning for the smaller policy.
- Panel A of Figure 3 shows how child nodes unlock their parent in the curriculum tree; Panel B illustrates turn-level progress as the robot grasps, drops, and regrasps objects.
- Progress-Guided Policy Optimization builds on Group Relative Policy Optimization (GRPO), sampling a group of K trajectories and normalizing rewards within-group without a learned value function.
- Trajectory reward combines terminal success, final task progress, and gated efficiency: `R_i = z_i + α_p · p_s + α_e · e_i`, with `e_i = z_i · (1 − min(T_i / b, 1))`.
- Final turn advantage combines trajectory and turn-level corrections: `A_i,t = A_i^traj + λ A^turn_i,t`, where every trainable reasoning and tool-call token in turn t inherits this advantage.
- Curriculum training starts at leaf minimal skills and unlocks a parent only after each child reaches `c_unlock` qualified samples, with children retained until `c_complete`, then shifting toward complete root tasks.

---
## Training pipeline overview (Figure 3)

**Covers:** Figure 3 caption and pipeline introduction

![Training pipeline for Neso-27B and 4B](images/source-p5-1.png)

Verbatim caption from the chunk:

> Figure 3: **Training** **pipeline** **for** **Neso-27B** **and** **4B.** Stages 1-3 train the 27B policy. Its filtered rollouts provide supervision for the 4B student in Stage 4, followed by reinforcement learning in Stage 5. Panel A shows how child nodes unlock their parent in the curriculum tree. Panel B illustrates turn-level progress as the robot grasps, drops, and regrasps objects.

Pipeline statement:

> these interactions to train the two Neso policies. We first train Neso-27B in simulation through on-policy reinforcement learning, using verifiable physical progress to guide early exploration before shifting to trajectory-level refinement. We then use successful trajectories from the 27B policy to fine-tune Neso-4B and continue training the smaller policy with on-policy reinforcement learning.

## Progress-Guided Policy Optimization (Section 2.1)

**Covers:** Sections 2.1, task-progress definition, reward definition Eqs. (1)–(2), advantage estimation Eqs. (3)–(4), training objective Eqs. (5)–(6)

The method builds on Group Relative Policy Optimization (GRPO) [11, 42]:

> Given a task instruction _x_ and an initial state _s_ 0, GRPO samples a group of _K_ trajectories { _τi_ } from the behavior policy _π_ old and computes a trajectory-level advantage via within-group reward normalization.

> This advantage is broadcast uniformly across all tokens in _τi_, reinforcing higher-reward trajectories without requiring a learned value function.

Limitation and fix:

> However, outcome-only supervision fails to distinguish partial progress among unsuccessful trajectories or differentiate the contributions of individual turns within a trajectory. Inspired by the progress-based credit assignment in ProCredit [28], we incorporate verifiable physical task progress to both augment trajectory-level rewards and refine turn-level advantages.

### Task progress definition

> We formulate a reusable progress representation for simulated tasks using physical states and geometric measurements accessible from the simulator. For pick-and-place tasks, we divide manipulation progress into four stages ( _approaching_, _grasping_, _lifting_, and _placing_ ).

Each stage uses verifiable physical conditions; detailed implementation is in Appendix C.2. Formally, let _V_ denote the task's stage nodes and _c_v,s_ ∈ [0, 1] the credit assigned to node _v_ at state _s_, incorporating local score, prerequisite conditions, and credit-retention rules:

| Symbol | Meaning in chunk |
|---|---|
| _V_ | task's stage nodes |
| _c_v,s_ | credit for node _v_ at state _s_ |
| _w_v_ | nonnegative weights with Σ _w_v_ = 1 |
| _p_s_ | task progress: _p_s_ = Σ _v_ ∈ _V w_v c_v,s_, with _p_s_ = 1 upon verified task success |

> The same formulation extends to multi-object tasks by combining their stage nodes within the task graph.

### Reward definition

Consider trajectory _τi_ with _T_i_ decision turns; _s_i,t−1_ and _s_i,t_ are states before and after turn _t_, and _z_i_ ∈ {0, 1} indicates terminal success. Trajectory-level reward (Eq. 1):

> _R_i_ = _z_i_ + _αp_ ⋅ _p_si,Ti_ + _αe_ ⋅ _e_i,_ _e_i_ = _z_i_ ⋅ (1 − min (_T_i_ / _b_, 1))

where _b_ is a reference decision-turn budget, while _αp_ and _αe_ weight progress and efficiency terms:

> Gating _e_i_ by _z_i_ incentivizes faster completion on successful trajectories without rewarding premature termination on failed attempts.

Turn-level supervision (Eq. 2):

> _r_i,t_ = _αp_ ⋅ (_p_si,t_ − _p_si,t−1_) + **1** _t_ = _T_i_ ⋅ _z_i._

Anti-exploitation property:

> Moreover, because positive gains are canceled out by subsequent losses, turn-level progress differences sum strictly to the net progress change across the episode, preventing the policy from exploiting the reward through repetitive motions, such as repeatedly approaching and backing away or grasping and releasing an object.

### Advantage estimation (Eqs. 3–4)

> We compute the trajectory-level advantage _A_i^traj_ by normalizing the trajectory rewards _R_i_ within the sampled group. However, assigning this uniform advantage to every decision within a trajectory leaves differences in their downstream outcomes unresolved.

The fix uses undiscounted Monte Carlo return _G_i,t_, summing observed rewards from the current turn to termination, so both subsequent progress and terminal success inform credit assignment [44]. Turn-level advantage _A^turn_i,t_ is computed via within-group normalization over all decision turns pooled from sampled trajectories (Eq. 3):

> _G_i,t_ = Σ _u=t_^_T_i_ _r_i,u_, _Ḡ_ = (1/N) Σ _G_i,t_, _A^turn_i,t_ = (_G_i,t_ − _Ḡ_) / max(_σ_G_, _σ_min_)

where _σ_G_ is the sample standard deviation of pooled returns, and _σ_min_ = 0 prevents small return differences from being unduly amplified in the chunk text's rendering (`_σ_ min - 0`).

Combined advantage (Eq. 4):

> _A_i,t_ = _A_i^traj_ + _λ A^turn_i,t_

> where _λ_ controls the strength of the turn-level correction. The trajectory term promotes globally effective behavior, whereas the turn term differentiates individual decisions according to their downstream returns. Every trainable token generated in turn _t_ inherits this combined advantage, ensuring that both reasoning and tool-call tokens receive supervision.

### Training objective (Eqs. 5–6)

> We optimize the PPO-style clipped surrogate objective of GRPO [41, 42] using the combined turn-level advantages from Eq. (4).

Importance ratio for policy-generated token _y_i,t,j_ (Eq. 5):

> _ρ_i,t,j_(_θ_) = _π_θ_(_y_i,t,j_ ∣ _h_i,t_, _y_i,t,<j__) / _π_old_(_y_i,t,j_ ∣ _h_i,t_, _y_i,t,<j_)_

where _h_i,t_ is the interaction context at turn _t_. Following the Clip-Higher strategy in DAPO [54], lower and upper clipping thresholds are decoupled with _ε_high_ = 0.28, yielding (Eq. 6):

> _L_(_θ_) = −E[ min (_ρ_i,t,j_(_θ_) _A_i,t_, clip(_ρ_i,t,j_(_θ_), 1 − _ε_low_, 1 + _ε_high_) _A_i,t_) ]

> where we first average over trainable tokens within each trajectory and then equally across sampled trajectories, with _ε_ high = 0 _._ 28.

## Tree-Structured Curriculum Learning (Section 2.2)

**Covers:** Section 2.2 — motivation, task hierarchy, performance-guided node sampling, retirement

Motivation:

> When the initial policy rarely completes full manipulation tasks, binary outcome rewards provide little learning signal [45]. Building on curriculum learning [4], we recursively decompose each task into a tree with basic manipulation skills at the leaves and the complete task at root. Training begins at the leaves and unlocks each parent task once the policy meets the success criterion for each of its children.

> This curriculum facilitates early exploration and lets the policy build on previously learned skills to solve increasingly complex tasks.

Task hierarchy:

> We construct a curriculum tree for each complete task by recursively decomposing its objective into simpler, independently trainable subtask objectives, where the root represents the complete task, internal nodes represent intermediate multi-skill objectives, and leaves represent minimal manipulation skills (e.g., placing a bowl on a plate decomposes into picking up the bowl and placing it on the plate).

Each node specifies a task instruction, an initial-state generated via rule satisfying its prerequisites, and a success criterion directly defined by the completion condition of the corresponding task-graph node. Intermediate progress is computed over the node's objective and dependency subgraph with renormalized weights, providing dense supervision without replacing the Boolean success criterion.

Performance-guided sampling:

> Training begins at the leaf nodes, with composite nodes becoming eligible once their prerequisite subtasks are sufficiently mastered, and sampling is balanced across all currently eligible nodes.

For the _j_-th sample at node _n_, rollout a group of _K_ trajectories and record success rate _q_n,j_. A sample is qualified if _q_n,j_ meets threshold _τ_. Let _c_n_ be the cumulative number of distinct qualified samples at node _n_, each counted at most once. A composite node becomes eligible only after each immediate child has accumulated at least _c_unlock_ qualified samples:

> By requiring verified task completion across distinct initial configurations rather than relying on intermediate progress rewards, this criterion ensures robust prerequisite mastery and prevents premature promotion from isolated successful rollouts.

Retention and retirement:

> Unlocking a parent node does not immediately remove its children from training. Instead, each non-root node remains eligible until its qualification count reaches a higher retirement threshold, _c_ complete - _c_ unlock. Consequently, newly unlocked composite tasks are trained concurrently with their prerequisite subtasks, enabling the policy to learn skill composition while continuing to consolidate foundational skills.

> Within each eligible non-root node, the sampler selects previously unattempted initial-state samples or retries unqualified ones. Once unlocked, root nodes remain permanently eligible and are sampled with replacement from their full initial-state pools. As non-root nodes reach _c_ complete and retire, training progressively shifts toward complete tasks.

## Staged Annealing Strategy — Stage 1 (Section 2.3 start)

**Covers:** Section 2.3 introduction and Stage 1 Progress-Guided Bootstrapping; Figure 4 referenced but not embedded (belongs to training-dynamics plots)

> While long interaction contexts and dense progress supervision facilitate early exploration when policy competence is limited, maintaining both throughout training incurs substantial computational cost and risks over-reliance on surrogate rewards. We therefore adopt a staged annealing strategy that progressively withdraws these forms of training support as the policy matures. Figure 4 shows the rollout success rate and mean progress gain across the three training stages.

Stage 1:

> **Stage 1:** **Progress-Guided Bootstrapping.** Early in training, the policy tends to generate verbose reasoning traces that occupy a substantial portion of the context window. A generous context budget accommodates this reasoning while preserving the observations, prior actions, and execution feedback needed for multi-step planning and recovery from failed attempts.

> Meanwhile, dense progress supervision provides informative distinctions among partially successful trajectories even when terminal completions are infrequent. This stage establishes foundational manipulation competence and long-horizon task-solving behavior before tighter context constraints are imposed.

**Covers:** chunk `02-images-source-p5-1-png-figure-3-training-pipelin` (Figure 3 training pipeline for Neso-27B and 4B, Sections 2.1–2.2 and Section 2.3 Stage 1 start, Eqs. 1–6); Figure 4 images `source-p8-1.png` / `source-p8-2.png` appear in chunk body but describe Stage 1–3 training dynamics covered with the annealing/cost analysis.
