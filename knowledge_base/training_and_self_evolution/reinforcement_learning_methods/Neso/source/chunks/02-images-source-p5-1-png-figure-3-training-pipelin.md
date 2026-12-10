# ![](../images/source-p5-1.png) Figure 3: **Training** **pipeline** **for**

![](../images/source-p5-1.png)

Figure 3: **Training** **pipeline** **for** **Neso-27B** **and** **4B.** Stages 1-3 train the 27B policy. Its
filtered rollouts provide supervision for the 4B student in Stage 4, followed by reinforcement
learning in Stage 5. Panel A shows how child nodes unlock their parent in the curriculum
tree. Panel B illustrates turn-level progress as the robot grasps, drops, and regrasps objects.

these interactions to train the two Neso policies. We first train Neso-27B in simulation
through on-policy reinforcement learning, using verifiable physical progress to guide early
exploration before shifting to trajectory-level refinement. We then use successful trajectories
from the 27B policy to fine-tune Neso-4B and continue training the smaller policy with
on-policy reinforcement learning.

**2.1** **Progress-Guided Policy Optimization**

Our policy optimization builds on Group Relative Policy Optimization (GRPO) [11, 42].
Given a task instruction _x_ and an initial state _s_ 0, GRPO samples a group of _K_ trajectories
{ _τi_ } _[K]_ _i_ =1 [from the behavior policy] _[ π]_ old [and computes a trajectory-level advantage via within-]

group reward normalization. This advantage is broadcast uniformly across all tokens
in _τi_, reinforcing higher-reward trajectories without requiring a learned value function.
However, outcome-only supervision fails to distinguish partial progress among unsuccessful
trajectories or differentiate the contributions of individual turns within a trajectory. Inspired
by the progress-based credit assignment in ProCredit [28], we incorporate verifiable physical
task progress to both augment trajectory-level rewards and refine turn-level advantages.

**Task progress definition.** We formulate a reusable progress representation for simulated
tasks using physical states and geometric measurements accessible from the simulator. For
pick-and-place tasks, we divide manipulation progress into four stages ( _approaching_, _grasping_,
_lifting_, and _placing_ ). We define each stage using verifiable physical conditions that encourage
the corresponding behavior. The detailed implementation is described in Appendix C.2.
Let _V_ denote the task’s stage nodes and _cv,s_ ∈ [0 _,_ 1] the credit assigned to node _v_ at state _s_,
incorporating its local score, prerequisite conditions, and credit-retention rules. We compute
the task progress as _ps_ = ∑ _v_ ∈ _V wvcv,s_, with nonnegative weights satisfying ∑ _v_ ∈ _V wv_ = 1,
and set _ps_ = 1 upon verified task success. The same formulation extends to multi-object
tasks by combining their stage nodes within the task graph.

**Reward definition.** Consider a trajectory _τi_ comprising _Ti_ decision turns. Let _si,t_ −1 and
_si,t_ denote the environment states immediately before and after turn _t_, respectively, and let

5

December 3, 2026

_zi_ ∈ {0 _,_ 1} indicate terminal task success. The trajectory-level reward combines terminal
success, final task progress, and execution efficiency:

_Ri_ = _zi_ + _αp_ ⋅ _psi,Ti_ + _αe_ ⋅ _ei,_ _ei_ = _zi_ ⋅ (1 − min ( _[T]_ _b_ _[i]_ _[,]_ [ 1][))] _[ .]_ (1)

Here, _b_ denotes a reference decision-turn budget, while _αp_ and _αe_ weight the progress and
efficiency terms, respectively. Gating _ei_ by _zi_ incentivizes faster completion on successful
trajectories without rewarding premature termination on failed attempts.

For turn-level supervision, we reward the progress gained across each turn and add the
success bonus at the terminal turn:

_ri,t_ = _αp_ ⋅ ( _psi,t_                    - _psi,t_ −1) + **1** _t_ = _Ti_ ⋅ _zi._ (2)

Moreover, because positive gains are canceled out by subsequent losses, turn-level progress
differences sum strictly to the net progress change across the episode, preventing the policy
from exploiting the reward through repetitive motions, such as repeatedly approaching and
backing away or grasping and releasing an object.

traj

**Advantage estimation.** We compute the trajectory-level advantage _Ai_ by normalizing the

trajectory rewards _Ri_ within the sampled group. However, assigning this uniform advantage to every decision within a trajectory leaves differences in their downstream outcomes
unresolved. We therefore introduce a turn-level advantage to refine credit assignment.
Because a decision can affect both immediate progress and eventual task completion, its
immediate reward alone provides an incomplete measure of its contribution. We therefore
use the undiscounted Monte Carlo return _Gi,t_, obtained by summing the observed rewards
from the current turn to episode termination, so that both subsequent progress and terminal
success inform credit assignment [44]. We then compute the turn-level advantage _A_ [turn] _i,t_ via

**Advantage estimation.** We compute the trajectory-level advantage _A_

success inform credit assignment [44]. We then compute the turn-level advantage _Ai,t_ via

within-group normalization over all decision turns pooled from the sampled trajectories:

_K_
∑

_i_ =1

_K_ _Ti_
∑ ∑

_i_ =1 _t_ =1

_Gi,t_  - _G_ [¯]

_N_ =
max( _σG, σ_ min) _[,]_

_Gi,t_ =

_Ti_
∑

_u_ = _t_

_ri,u,_ _G_ ¯ = _N_ [1]

_Gi,t,_ _A_ [turn] _i,t_ =

_Ti._ (3)

Here, _σG_ denotes the sample standard deviation of the pooled returns, and _σ_ min - 0 prevents
small return differences from being unduly amplified. The resulting turn-level advantage
_A_ [turn] _i,t_ provides a turn-specific correction to the trajectory-level baseline, yielding the final

turn-level advantage _Ai,t_ as:

traj
_i_ + _λA_ [turn] _i,t_

_Ai,t_ = _A_

_i,t_ _[,]_ (4)

where _λ_ controls the strength of the turn-level correction. The trajectory term promotes
globally effective behavior, whereas the turn term differentiates individual decisions according to their downstream returns. Every trainable token generated in turn _t_ inherits this
combined advantage, ensuring that both reasoning and tool-call tokens receive supervision.

**Training objective.** We optimize the PPO-style clipped surrogate objective of GRPO [41, 42]
using the combined turn-level advantages from Eq. (4). For each policy-generated token
_yi,t,j_, the importance ratio _ρi,t,j_ ( _θ_ ) is defined as:

_ρi,t,j_ ( _θ_ ) =

_πθ_ ( _yi,t,j_ ∣ _hi,t, yi,t,_ < _j_ )

(5)
_π_ old( _yi,t,j_ ∣ _hi,t, yi,t,_ < _j_ ) _[,]_

where _hi,t_ denotes the interaction context available at turn _t_ . Following the Clip-Higher
strategy in DAPO [54], we decouple the lower and upper clipping thresholds by setting

6

December 3, 2026

_ε_ high - _ε_ low, yielding the training loss:

_L_ ( _θ_ ) = −E[ min ( _ρi,t,j_ ( _θ_ ) _Ai,t,_ clip ( _ρi,t,j_ ( _θ_ ) _,_ 1 − _ε_ low _,_ 1 + _ε_ high) _Ai,t_ )] _,_ (6)

where we first average over trainable tokens within each trajectory and then equally across
sampled trajectories, with _ε_ high = 0 _._ 28.

**2.2** **Tree-Structured Curriculum Learning**

When the initial policy rarely completes full manipulation tasks, binary outcome rewards
provide little learning signal [45]. Building on curriculum learning [4], we recursively
decompose each task into a tree with basic manipulation skills at the leaves and the complete
task at root. Training begins at the leaves and unlocks each parent task once the policy meets
the success criterion for each of its children. This curriculum facilitates early exploration
and lets the policy build on previously learned skills to solve increasingly complex tasks.

**Task** **hierarchy.** We construct a curriculum tree for each complete task by recursively
decomposing its objective into simpler, independently trainable subtask objectives, where
the root represents the complete task, internal nodes represent intermediate multi-skill
objectives, and leaves represent minimal manipulation skills (e.g., placing a bowl on a plate
decomposes into picking up the bowl and placing it on the plate). Each node specifies a
task instruction, an initial-state generated via rule satisfying its prerequisites, and a success
criterion directly defined by the completion condition of the corresponding task-graph node
as described in the task progress definition. Intermediate progress is computed over the
node’s objective and dependency subgraph with renormalized weights, providing dense
supervision without replacing the Boolean success criterion.

**Performance-guided node sampling.** We dynamically adapt the sampling distribution over
the curriculum tree based on the policy’s demonstrated competence. Training begins at the
leaf nodes, with composite nodes becoming eligible once their prerequisite subtasks are
sufficiently mastered, and sampling is balanced across all currently eligible nodes.

For the _j_ -th sample at node _n_, we rollout a group of _K_ trajectories and record the success
rate _qn,j_ . We consider a sample qualified if _qn,j_ - _τ_, where _τ_ is a predefined success-rate
threshold. Let _cn_ denote the cumulative number of distinct qualified samples at node _n_, with
each sample counted at most once. A composite node becomes eligible for sampling only
after each of its immediate children has accumulated at least _c_ unlock qualified samples. By
requiring verified task completion across distinct initial configurations rather than relying
on intermediate progress rewards, this criterion ensures robust prerequisite mastery and
prevents premature promotion from isolated successful rollouts.

Unlocking a parent node does not immediately remove its children from training. Instead, each non-root node remains eligible until its qualification count reaches a higher
retirement threshold, _c_ complete - _c_ unlock. Consequently, newly unlocked composite tasks
are trained concurrently with their prerequisite subtasks, enabling the policy to learn skill
composition while continuing to consolidate foundational skills.

Within each eligible non-root node, the sampler selects previously unattempted initialstate samples or retries unqualified ones. Once unlocked, root nodes remain permanently
eligible and are sampled with replacement from their full initial-state pools. As non-root
nodes reach _c_ complete and retire, training progressively shifts toward complete tasks.

7

**60%**

**45%**

**30%**

**15%**

**Stage 1** **Stage 2** **Stage 3**

![](../images/source-p8-1.png)

**0%**
**0** **20** **40** **60** **80** **100** **120**

**Training step**

December 3, 2026

**Stage 1** **Stage 2** **Stage 3**

**0.8**

**0.6**

**0.4**

**0.2**

**0.0**
**0** **20** **40** **60** **80** **100** **120**

**Training step**

![](../images/source-p8-2.png)

Figure 4: **Training dynamics of Neso-27B.** The left and right panels show episode success
rates and mean progress gains at each training step, respectively.

**2.3** **Staged Annealing Strategy**

While long interaction contexts and dense progress supervision facilitate early exploration
when policy competence is limited, maintaining both throughout training incurs substantial
computational cost and risks over-reliance on surrogate rewards. We therefore adopt a
staged annealing strategy that progressively withdraws these forms of training support as
the policy matures. Figure 4 shows the rollout success rate and mean progress gain across
the three training stages.

**Stage 1:** **Progress-Guided Bootstrapping.** Early in training, the policy tends to generate
verbose reasoning traces that occupy a substantial portion of the context window. A
generous context budget accommodates this reasoning while preserving the observations,
prior actions, and execution feedback needed for multi-step planning and recovery from
failed attempts. Meanwhile, dense progress supervision provides informative distinctions
among partially successful trajectories even when terminal completions are infrequent. This
stage establishes foundational manipulation competence and long-horizon task-solving
behavior before tighter context constraints are imposed.
