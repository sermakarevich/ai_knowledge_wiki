# Neso: Unlocking Robot-Use Capability in LLMs Efficiently via Reinforcement Learning
Source: https://arxiv.org/pdf/2612.02557
Kind: pdf
Fetched: 2026-12-10T16:36:34.552311+00:00
Tool: pdfparse

December 3, 2026

## **: Unlocking Robot-Use Capability** **in LLMs Efficiently via Reinforcement Learning**


**MolinX Team**


[Homepage](https://molinx.com/research/neso/) | [GitHub](https://github.com/molinx-ai/Neso) | [Hugging Face](https://huggingface.co/collections/molinx-ai/neso)


**Abstract**


We introduce Neso, a family of open-weight robot-use agent (RUA) with
4B and 27B variants for closed-loop robot manipulation. Both models issue
end-effector commands directly from task instructions, visual observations, and robot state. We train Neso-27B through simulated interaction
on LIBERO-Spatial tasks, without expert demonstrations or external action
policies. To facilitate efficient reinforcement learning (RL) for Neso-27B,
we devise Neso-RL that uses a tree-structured curriculum to accelerate
exploration on full tasks, verifiable task progress to address sparse rewards,
and staged context annealing to reduce the cost of long rollouts. We further
distill the successful RL rollouts of Neso-27B into Neso-4B and refine it with
RL to enable local deployment of RUA. On LIBERO-Spatial, post-training
raises the success rate of Neso-27B from 0.2% to 70.6%, and the 4B model
even reaches 71.6%. In addition, Neso-27B shows strong robustness to
various task perturbations, obtaining 67.8% and 68.2% success rates on
the Spatial subsets of LIBERO-Plus and LIBERO-PRO, respectively. More
surprisingly, although trained only on a single-arm Franka in simulation,
it achieves 60.0% zero-shot success rate on the general-pickup task of RoboDojo (dual-arm ARX-X5 in simulation) and succeeds in 12 of 40 trials on
four unseen real-robot tasks (OpenARM). This study provides an efficient
approach for robot-use agent training, showing promising potential for
scaling and generalizing to demanding real-world tasks.




































|Neso-RL<br>Rτ<br>Bootstrapping Context Annealing Policy Refinement<br>Progress supervision Short context Trajectory reward|Col2|Experience Distillation<br>4B<br>27B rollouts Distill to 4B Continue RL<br>Successful trajectories Supervised fine-tuning On-policy updates|Col4|
|---|---|---|---|
|||||
|**Training in simulation**<br>**Reason**<br>The gripper is close to the bowl.<br>Move down 2 cm, then check<br>alignment...<br>**Act**<br>move_by([0, 0, -0.02])<br>Environment feedback<br>**Robot-Use Agents**<br>**Capability Transfer**<br>**Cross-Task**<br>**Cross-Simulator**<br>**Sim-to-Real**<br>**27B Success Rate**<br>**Cross-Embodiment**<br>LIBERO-Enhance<br>RoboDojo<br>Dual-arm<br>Real robot<br>**Observe**<br>**Neso-27B**<br>**Neso-4B**<br>**Scene**<br>**Wrist**<br>0%<br>20%<br>40%<br>60%<br>200<br>400<br>600<br>800<br>1000<br>GPU hours<br>Stage 1<br>Stage 2<br>Stage 3|**Robot-Use Agents**|**Robot-Use Agents**|**Robot-Use Agents**|



![](../images/source-p1-1.png)













































Figure 1: **Overview** **of** **Neso** **training** **and** **capabilities.** Neso-RL unlocks LLMs’ robotuse capabilities through simulated interaction, enabling Neso-4B/27B to generalize across
environments and transfer to real-world robots.


1

December 3, 2026


**Contents**


**Abstract** **1**


**1** **Introduction** **3**


**2** **Neso-RL** **4**
2.1 Progress-Guided Policy Optimization . . . . . . . . . . . . . . . . . . . . . . 5
2.2 Tree-Structured Curriculum Learning . . . . . . . . . . . . . . . . . . . . . . 7
2.3 Staged Annealing Strategy . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8
2.4 Policy Transfer to a Smaller Model . . . . . . . . . . . . . . . . . . . . . . . . 9


**3** **Experimental Results** **9**
3.1 Implementation Details . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 9
3.2 In-Scenario Performance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10
3.3 Cross-Scenario Performance . . . . . . . . . . . . . . . . . . . . . . . . . . . . 12
3.4 Generalization to Additional Tools . . . . . . . . . . . . . . . . . . . . . . . . 13
3.5 Analysis on Learned Patterns . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
3.6 Analysis on Efficiency . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 15
3.7 Performance on General Benchmarks . . . . . . . . . . . . . . . . . . . . . . 16


**4** **Related Works** **16**
4.1 Robot-Specific Foundation Models . . . . . . . . . . . . . . . . . . . . . . . . 16
4.2 General Foundation Models for Robot Manipulation . . . . . . . . . . . . . . 16
4.3 Reinforcement Learning . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 17


**5** **Limitations and Future Horizons** **17**


**6** **Conclusion** **18**


**Appendix** **25**


**A** **Contributors** **25**


**B** **Robot Interaction Harness** **25**
B.1 Core Agent Loop . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 25
B.2 Robot Interaction Interfaces . . . . . . . . . . . . . . . . . . . . . . . . . . . . 25
B.3 Extensibility . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 28


**C** **Implementation Details** **29**
C.1 Training framework . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 29
C.2 Task Progress Computation . . . . . . . . . . . . . . . . . . . . . . . . . . . . 29
C.3 Reinforcement Learning Configurations . . . . . . . . . . . . . . . . . . . . . 30
C.4 Distillation Configurations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 31
C.5 Evaluation and Inference Settings . . . . . . . . . . . . . . . . . . . . . . . . . 32


**D** **Details of the LIBERO-Enhance Benchmark** **32**


**E** **More Representative Results** **33**


2

December 3, 2026


**1** **Introduction**


Vision-language-action (VLA) models trained on large-scale robot demonstrations have
made substantial progress in robotic manipulation [5, 6, 7, 18, 31]. However, they rely on
costly data collection and struggle to generalize to unseen scenarios under distribution
shifts [23]. To bring the knowledge and reasoning capabilities of general-purpose large
language models (LLMs) into robot decision-making, recent work has explored using VLMs
directly as robot policies [9, 29].


In this setting, an LLM reads the task, visual observations, robot feedback, and interaction history, and directly selects the next action. Other approaches rely on learned skills [1],
generate programs that call perception and control modules [21], use depth observations to
construct 3D representations [15], or delegate action execution to external VLA policies [43].
Methods in the last category retain a hierarchical architecture in which a high-level model
plans and a specialized low-level policy executes actions, leaving their manipulation capabilities constrained by the underlying action policies. Figure 2 provides an overview of
these robot-control paradigms.


Meanwhile, large closed-source models such as GPT-6 Astra [33] have demonstrated
the potential to directly select actions and complete real-world manipulation tasks through
visual feedback [29]. However, their model weights are unavailable, restricting robotspecific post-training and self-hosted deployment. To bring this capability to open-weight
models, reinforcement learning (RL) in simulation is a natural fit: it learns from rollouts
of the model’s own actions without costly teleoperation and has been shown to improve
generalization. This raises a central question:


_How can LLMs efficiently acquire robot-use capabilities and generalize to real-world scenes?_


To act as a robot policy, a general-purpose LLM must ground instructions in the scene,
reason about spatial relationships, and use feedback to guide and correct its actions. Learning these capabilities with RL poses two main challenges. The first is **reward sparsity** . A
rollout that lifts the object but fails to place it receives the same outcome reward as one that
never grasps it. A reward based only on terminal success therefore provides little guidance
on which failed attempts made progress. The second is the **long-horizon rollouts** . Each
turn adds new images, reasoning tokens, and robot feedback to the interaction history,
causing the context to grow rapidly over long-horizon episodes. Stalled rollouts continue to
consume memory and simulator time even when recovery is unlikely.


We address these challenges with Neso-RL, a training strategy that equips a generalpurpose LLM with robot-use capabilities. To overcome reward sparsity and bootstrap early
learning, we introduce **Progress-Guided Policy Optimization**, which uses verifiable task
progress as a dense reward to distinguish partial completion and assign credit to individual
turns. To facilitate exploration on full tasks, **Tree-Structured Curriculum Learning** decomposes each task into a prerequisite-linked tree of subtasks and progressively unlocks parent
tasks once the policy masters their children. To mitigate the cost of long-horizon rollouts,
we apply a **Staged Annealing Strategy** that tightens the context budget across stages and
uses early stopping to terminate stalled episodes. Together, these components enable **Neso** 27B to learn generalizable manipulation policies through efficient reinforcement learning.
Moreover, the successful trajectories generated during RL can be reused at no extra data
cost to train a compact model (Neso-4B) for on-device deployment with minimal compute.


3

December 3, 2026



![](../images/source-p4-1.png)



![](../images/source-p4-2.png)



![](../images/source-p4-3.png)

























![](../images/source-p4-4.png)





















Figure 2: **Overview** **of** **robot-control** **paradigms.** Neso enables direct robot control (d)
through an observe–reason–act loop: it observes the environment and robot state, reasons
over episode context, and generates robot commands, using execution feedback to guide the
next turn. Its agentic design also supports integration with other robot-control paradigms.


Built on Qwen3.8-27B [39], Neso-27B achieves 70.6% success rate on LIBERO-Spatial, up
from 0.2% for the base model, with approximately 1,000 H100-equivalent GPU-hours of RL
post-training. Its success rate remains close to this level under perturbations, reaching 67.8%
and 68.2% on the Spatial subsets of LIBERO-Plus and LIBERO-PRO, respectively. Beyond its
single-arm training environment, the policy achieves 60.0% zero-shot success on RoboDojo
General Pick-up through a dual-arm interface and succeeds in 12 of 40 trials across four
tasks on a physical robot. The smaller Neso-4B reaches 71.6% on LIBERO-Spatial, matching
the 27B policy on this benchmark. Together, these results show that a modest post-training
budget can yield a manipulation policy that transfers across robot platforms, while the
experience it generates provides a practical route to training compact embodied models.


In summary, our main contributions are threefold:


  - We release **Neso-27B**, a robot-use agent trained for direct robot control without
expert demonstrations or agent trajectories distilled from larger models. Neso-27B
is robust to various task perturbations and enables **zero-shot** generalization across
unseen environments, tasks, and even embodiments.


  - We introduce **Neso-RL**, an efficient RL training pipeline to address the issues of
reward sparsity and compute efficiency. With Neso-RL, our training reaches the
same level of success rate and progress reward with only 1,000 H100-equivalent
GPU-hours–far less than those required by standard GRPO [42] and DAPO [54].


  - We build **Neso-4B**, a competitive 4B model trained with minimal effort using only
18K RL rollouts from Neso-27B. We open-source Neso-4B as well as the Neso-18K
dataset to advance the progress of local robot-use agent.


**2** **Neso-RL**


We formulate robotic manipulation as a multi-turn decision process. Given a task instruction
_x_ and the interaction history, an LLM policy _πθ_ reasons about its next action and issues
tool calls for perception or control [51]. The resulting observations and execution feedback
update the history on which the next decision is based. Figure 3 illustrates how we use


4

December 3, 2026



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


**Stage** **2:** **Context** **Annealing.** In the second stage, we tighten the context budget while
retaining full turn-level progress supervision. A shorter context reduces attention computation and KV-cache overhead, accelerating both rollout generation and policy updates.
Because this transition requires the policy to reason and act over a more compact interaction
history, keeping dense supervision supplies strong learning signals for rapid adaptation. In
addition, we introduce progress-based early termination. Prolonged stagnation indicates
that the policy has entered an unproductive behavioral loop or a state from which recovery
is difficult, making eventual completion unlikely. We therefore terminate a rollout if its
running maximum task progress fails to increase over 20 consecutive decision turns. This
mechanism avoids spending further compute and simulator time on unpromising trajectories, improving training efficiency by approximately 50%. The early-termination rule
remains active across all subsequent RL stages.


**Stage** **3:** **Refinement** **with** **Outcome** **Reward.** Once the policy has acquired sufficient
manipulation competence, we maintain the short context budget and remove the turn-level
advantage correction _A_ [turn] _i,t_ [.] [Although dense supervision facilitates early learning, retaining]

it at this stage can encourage the policy to exploit imperfections in the proxy reward and
converge to narrow reward-seeking behaviors. Removing this turn-level term eliminates


8

December 3, 2026


such local incentives, giving the policy greater freedom to discover effective strategies
beyond those favored by intermediate shaping. We also replace final task progress with
the maximum progress achieved across the trajectory when computing the trajectory-level
reward in Eq. (1). Peak progress captures the highest level of task advancement reached
during execution, even when a subsequent mistake degrades the final state. It therefore
offers a more informative measure of trajectory quality than the terminal state alone, while
the success reward continues to distinguish completed tasks from partial achievements.


**2.4** **Policy Transfer to a Smaller Model**


**Stage 4:** **Trajectory Distillation.** To train a compact policy for resource-constrained hardware, we reuse successful trajectories generated during the RL training of Neso-27B. This
yields more than 40k multi-turn rollouts with verified task completion, each containing the
visual observations, reasoning traces, tool calls, and execution feedback from the episode.
We retain complete interaction histories that fit within 64K tokens and discard rollouts with
state or formatting errors, context compression, or excessive regressions in task progress.
We remove duplicates based on identical or near-identical initial states and favor trajectories
with steady progress. For underrepresented scenes, we relax the intermediate quality filters
while retaining the terminal success and length requirements. The resulting dataset _D_ distill
contains approximately 18,000 trajectories used for supervised fine-tuning of Qwen3.5-4B.


**Stage 5:** **Continued RL.** Starting from the distilled checkpoint, we continue training on
500 full-task LIBERO-Spatial instances. The model now generates its own trajectories in
simulation and learns from the outcomes of its own actions to yield the final Neso-4B policy.


**3** **Experimental Results**


**3.1** **Implementation Details**


**Training setup.** We initialize Neso-27B from Qwen3.8-27B [39] and post-train it with onpolicy reinforcement learning. The curriculum starts with grasping and placement subtasks
and introduces full tasks once the policy meets the prerequisite success thresholds. We use
turn-level progress supervision in the first two stages and a trajectory reward based on
task completion and peak progress in the final stage. We initialize Neso-4B from Qwen3.54B [46], fine-tune it on successful 27B rollouts, and then continue with reinforcement learning.
Section 2 describes the training recipe. All RL experiments run on 32 NVIDIA H20 GPUs.
We report H100-equivalent GPU-hours by multiplying H20 GPU-hours by the ratio of H20
to H100 theoretical peak TFLOPS under the same numerical precision.


**Training** **data.** All robot post-training data come from simulation tasks derived from
LIBERO-Spatial. The training pool for Neso-27B contains 1,500 task and initial-state pairs,
evenly split among full tasks, picking, and placement. For Neso-4B, we retain approximately
18,000 successful trajectories during RL training of Neso-27B for supervised fine-tuning and
use 500 full-task instances for subsequent reinforcement learning.


**Inference setup.** Language-model policies receive the task instruction, RGB images, and
robot state through a shared harness and issue end-effector translation, rotation, and gripper commands. The core Neso configuration uses no depth inputs, camera calibration,
external perception models, or external action policies. Appendix C provides the training
hyperparameters, inference settings, and detailed evaluation protocols.


9

December 3, 2026


Table 1: **Success rate (%) on LIBERO.** Three Spatial subsets are used for in-domain (ID)
evaluation, LIBERO-Goal and LIBERO-Enhance are used for out-of-distribution (OOD) evaluation. [♢] Results retrieved from Tang et al. [45]. [♡] Results retrieved from Zhou et al. [64].
Best results within open-weight models are in **bold** and second best are underlined.


**LIBERO-Spatial (ID)** **LIBERO-Goal (OOD)** **LIBERO-Enhance (OOD)**


**Model** Origin Plus Pro Origin Plus Pro Level 1 Level 2 Level 3


**Baselines** **and** **metrics.** We compare with proprietary language models (GPT-6 Astra),
specialist visuomotor policies ( _π_ 0 _._ 5 [36] and Fast-WAM [56]), and open-weight language
models (Qwen3.5-4B [46], Qwen3.8-27B [39], and DeepSeek-V4.1-Flash [48]). We report task
success rate (SR, %) across benchmarks and the official process reward (0–100) on RoboDojo.


**Benchmarks.** We evaluate Neso on six benchmarks, spanning simulation and real-robot
experiments. For in-domain evaluation, we use the Spatial subsets of LIBERO [22], LIBEROPlus [12], and LIBERO-PRO [63]. These subsets cover the original Spatial tasks and their
perturbed variants. Our out-of-distribution evaluation includes the Goal subsets of the same
three benchmarks, LIBERO-Enhance, RoboDojo, and real-robot tasks. The Goal subsets
introduce different task objectives, while LIBERO-Enhance varies the objects, placement
targets, and scenes, and includes goals that require reasoning from visual cues and physical
constraints. RoboDojo [8] tests transfer to Isaac Sim and expands the action space from
single-arm control during training to dual-arm control on the ARX X5. The real-robot
experiments further test transfer to a different robot platform and camera viewpoints.
Appendix D describes the construction of LIBERO-Enhance.


**Real-robot setup.** We deploy our policies on an OpenArm robot with two 7-DoF arms
and two-finger grippers. Observations comprise four RGB views (main, third-person,
and two wrist views), measured end-effector poses, and gripper states. We wrap our
custom robot-control software in an MCP server (6) exposing init, get_observation,
get_environment_info, move_to, move_by, and set_gripper, which the Codex harness invokes to observe and control the robot. End-effector poses are defined at the robot flange
and expressed in a common world frame. The gripper interface accepts only open and close,
mapped internally to jaw-position targets.


**3.2** **In-Scenario Performance**


We first evaluate in-scenario performance on the LIBERO benchmark (Table 1). Since
Neso is trained exclusively on LIBERO-Spatial, the three LIBERO-Spatial subsets serve as


10



![](../images/source-p10-1.png)

December 3, 2026


Table 2: **Zero-shot** **evaluation** **on** **RoboDojo** **subsets.** SR denotes the success rate (%),
and _Score_ is the process reward. Both Neso-4B and Neso-27B are evaluated zero-shot on
RoboDojo. Excluding proprietary LLMs, best results for each metric are in **bold**, and secondbest results are underlined.


**Model** **Solve Equation** **General Pick-up** **Stack Bowls** **Average**


**SR** **Score** **SR** **Score** **SR** **Score** **SR** **Score**


**Proprietary LLMs**
GPT-6 Astra 40.0 _40.0_ 84.0 _84.0_ 62.0 _66.5_ 62.0 _63.5_


**Specialist VLAs or WAMs**
_π_ 0 _._ 5 0.0 _0.0_ 0.0 _0.0_ 0.0 _0.0_ 0.0 _0.0_
Fast-WAM 0.0 _0.0_ 0.0 _0.0_ 0.0 _0.0_ 0.0 _0.0_


**Open-weight LLMs**
DeepSeek-V4.1-Flash 0.0 _0.0_ 30.0 _30.0_ 0.0 _3.0_ 10.0 _11.0_
Qwen3.5-4B 0.0 _0.0_ 0.0 _0.0_ 0.0 _0.0_ 0.0 _0.0_
Qwen3.8-27B 0.0 _0.0_ 26.7 _26.7_ 0.0 _1.1_ 8.9 _9.3_


**Ours**
**Neso-4B** 0.0 _0.0_ 8.7 _8.8_ 0.0 _0.0_ 2.9 _2.9_
**Neso-27B** **11.3** _**11.3**_ **60.0** _**60.8**_ **4.0** _**5.7**_ **25.1** _**25.9**_


in-distribution (ID) evaluations, while LIBERO-Goal and LIBERO-Enhance assess out-ofdistribution (OOD) generalization across unseen objectives, scenes, and reasoning demands.


**In-distribution** **performance.** On original LIBERO-Spatial tasks, our training pipeline
drives a dramatic leap from the near-zero base models (Qwen3.8-27B and Qwen3.5-4B)
to 70.6% for Neso-27B and 71.6% for Neso-4B within a controllable training budget. This
places Neso clearly at the forefront among open-weight language models—far exceeding
DeepSeek-V4.1-Flash (6.0%). Moreover, compared with frontier proprietary models such as
GPT-6 Astra, Neso achieves approaching performance with tens of times fewer parameters.


**Perturbation robustness.** Although specialist visuomotor policies achieve high accuracy on
the original LIBERO-Spatial tasks owing to extensive expert demonstrations, they degrade
sharply under visual, spatial, and linguistic perturbations: _π_ 0 _._ 5 drops by 8.8 and 30.2
percentage points on LIBERO-Plus and LIBERO-PRO, while Fast-WAM falls by 25.3 and 49.9
points. In contrast, Neso-27B loses only 2.8 and 2.4 percentage points under perturbation.
On LIBERO-PRO-Spatial, it matches _π_ 0 _._ 5 (68.0%) and outperforms Fast-WAM by 21.5 points.


**OOD task and reasoning generalization.** On LIBERO-Goal, Neso-27B transfers zero-shot
to achieve 30.4%, 26.5%, and 24.4% on Origin, Plus, and Pro, respectively, retaining tight
perturbation stability (a 3.9–6.0 point drop) and significantly outperforming the base model
and DeepSeek-V4.1-Flash across all three splits. When all methods face genuinely unseen
tasks and reasoning requirements on LIBERO-Enhance, specialist policies collapse ( _π_ 0 _._ 5:
28.0%, 32.0%, and 4.0%; Fast-WAM: 0.0% across all levels). In sharp contrast, without ever
seeing these scenes or task definitions in training, Neso-27B reaches 64.0%, 64.0%, and 36.0%
on Levels 1, 2, and 3—surpassing both DeepSeek-V4.1-Flash (48.0%, 48.0%, and 12.0%) at
every level—underscoring its ability to generalize reasoning-driven control to completely
novel manipulation tasks.


**Compact distilled policy.** Neso-4B exhibits a similar profile of perturbation robustness,
task generalization, and reasoning ability. It matches Neso-27B on Spatial-Origin (71.6% vs.
70.6%), retains strong performance in other settings. This confirms that trajectory distillation
followed by RL can compress generalist robot-use capabilities into a lightweight 4B model.


11

**TASK INPUT** ：Pick up the orange and place it into the bowl containing the same kind of object.









December 3, 2026


|1 Input & select the target<br>“I need to pick up the orange on the<br>table and place it into the bowl that<br>already contains an orange.”|2 Approach the orange<br>“The gripper needs to move slightly<br>forward and down to grasp it.”|3 Adjust the grasp height<br>“The orange appears to be right<br>below the gripper. … I need to lower<br>it a bit more and then close.”|4 Try closing the gripper<br>“IK failed on the downward motion.<br>… Let me try closing the gripper.”|
|---|---|---|---|
|**5 Test the grasp**<br>“Hard to tell whether it's being held.<br>… Let me lift up and check.”|**6 Lift and transport**<br>“The grasp succeeded … The<br>orange is being carried. … I'll move<br>[0.1, -0.1, 0.0] and observe.”|**7 Position above the bowl**<br>“The gripper currently appears to be<br>just above the bowl's opening. I'll<br>open the left gripper.”|**8 Release into the bowl**<br>“The gripper opened, and the orange<br>dropped into the bowl. … the orange<br>is visible inside the bowl.”|



![](../images/source-p12-1.png)

![](../images/source-p12-2.png)

![](../images/source-p12-3.png)

![](../images/source-p12-4.png)

![](../images/source-p12-5.png)

![](../images/source-p12-6.png)

![](../images/source-p12-7.png)

![](../images/source-p12-8.png)

Figure 5: A trajectory of the Category Matching task in real world obtained by Neso-27B.


Table 3: **Real-world evaluation.** SR denotes success rate, Prog. denotes task progress (%).
**Bowl Stacking** : pick up one bowl and stack it on another (Figure 14, Case 1). **Object Lifting** :
identify the red pot among multiple objects, grasp it, and lift it off the table (Figure 14,
Case 3). **Category** **Matching** : pick up an orange and place it in the bowl that already
contains oranges (Figure 5). **Container Selection** : choose a suitable container from a bowl
and a pen holder, and place an orange inside (Figure 14, Case 2).


**Method** **Bowl Stacking** **Object Lifting** **Category Matching** **Container Selection** **Overall**


SR Prog. SR Prog. SR Prog. SR Prog. SR Prog.


GPT-6 Astra 2/5 40 2/5 40 3/5 70 3/5 70 10/20 55
DeepSeek-V4.1-Flash 0/5 0 1/5 20 0/5 20 0/5 0 1/20 10


Qwen3.8-27B 0/5 0 0/5 0 0/5 0 0/5 0 0/20 0
Neso-27B 5/10 60 2/10 20 3/10 40 2/10 35 12/40 38.8


**3.3** **Cross-Scenario Performance**


Moving beyond in-scenario evaluation within LIBERO, we test a substantially more demanding generalization regime by evaluating Neso zero-shot on RoboDojo and Real-world
Tasks without any additional training or adaptation.


**RoboDojo.** Unlike our single-arm MuJoCo training setting, RoboDojo introduces an unseen
simulator (Isaac Sim), unseen environments, a novel dual-arm embodiment (ARX X5), and
entirely unseen manipulation tasks. Under this cross-embodiment transfer setting, specialist
visuomotor baselines ( _π_ 0 _._ 5 and Fast-WAM) fail completely since the unaligned action space.
In contrast, as Table 2 shows, Neso-27B substantially outperforms its Qwen3.8-27B backbone,
achieving an average success rate of 25.1%. Through trajectory distillation and RL, Neso-4B
also acquires zero-shot cross-scenario generalization, lifting its Qwen3.5-4B backbone from
0.0% to 8.7% on General Pick-up (2.9% average SR). Compared with Neso-27B, however, its
cross-scenario generalization remains weaker, suggesting that future distillation pipelines
should incorporate trajectories covering a broader range of domains.


**Real-world** **Tasks.** Table 3 demonstrates transfer from simulation-only post-training to
real-world manipulation. Despite being post-trained only on bowl pick-and-place tasks
in LIBERO-Spatial, our model successfully handles scenes, objects, robot embodiments,
and task objectives absent from its robot post-training data, without real-robot fine-tuning.


12

December 3, 2026


Table 4: Geometric input plugins to our harness on RoboDojo. Results are reported as SR
( _Score_ ), where SR is the success rate (%) and _Score_ is the process score, on a 120-episode
subset with 20 episodes per task. Average reports the mean across all six tasks. Best results
for each metric are in **bold**, and second-best results are underlined.



**Put Bottles**
**in Dustbin** **Average**



**Classify**

**Objects**



**Stack**
**Bowls**



**Classify by**

**Language**



**General**
**Pick-up**



**Configuration**



**Solve**
**Equation**



Neso-27B 10.0 ( _10.0_ ) 55.0 ( _55.0_ ) 5.0 ( _8.8_ ) 0.0 ( _3.5_ ) 0.0 ( _3.0_ ) 0.0 ( _6.8_ ) 11.7( _14.5_ )
+Calibration 25.0 ( _25.0_ ) 90.0 ( _90.0_ ) 0.0 ( _7.5_ ) 0.0 ( _6.5_ ) 0.0 ( _5.3_ ) 0.0 ( _8.8_ ) 19.2 ( _23.8_ )
+Depth 50.0 ( _50.0_ ) **100.0** ( _**100.0**_ ) 20.0 ( _29.0_ ) 5.0 ( _11.0_ ) **10.0** ( _24.0_ ) **5.0** ( _**18.8**_ ) **31.7** ( _**38.8**_ )
+Depth+Calibration **55.0** ( _**55.0**_ ) 80.0 ( _80.0_ ) **30.0** ( _**37.5**_ ) **10.0** ( _**19.0**_ ) **10.0** ( _**24.3**_ ) 0.0 ( _15.5_ ) 30.8 ( _38.5_ )


Overall, Neso-27B achieves 30% success (12/40) and 38.8% average progress, compared
with zero success and progress for Qwen3.8-27B, and succeeds in all four task categories.
On bowl stacking, it achieves 50% success and 60% progress, compared with 40% and
40% for GPT-6 Astra, although its overall success rate remains lower (30% versus 50%).
Figure 5 illustrates this transfer: the model selects a bowl by its contents and uses visual
feedback to verify the grasp before placing the orange. Together, these results suggest that
our post-training goes beyond fitting LIBERO-Spatial trajectories, helping bridge the gap
between embodied scene understanding and closed-loop robot control.


**3.4** **Generalization to Additional Tools**


Table 4 examines whether Neso retains the ability to use additional tools and interpret geometric information. Without further training, Neso benefits from both camera-triangulation
and depth queries, improving the average success from 11.7% to 19.2% and 31.7%, respectively. It indicates that Neso can use tools outside training to guide robot decision-making,
demonstrating its ability to generalize to new harness beyond its training configuration.
More details about tools, plugins and harness are shown in Appendix B.3.


**3.5** **Analysis on Learned Patterns**


To understand how Neso enables zero-shot transfer to unseen environments and embodiments, we qualitatively examine representative RoboDojo rollouts and organize the observed behaviors into basic and advanced robot-use patterns.


**Basic robot-use patterns.** Figure 6 illustrates a complete successful trajectory on the Solve
Equation task in RoboDojo. Although Neso is trained exclusively on LIBERO-Spatial,
foundational closed-loop skills—including visual object identification, relative offset and
orientation estimation, multi-step motion planning, precision grasping, and verified placement—transfer cleanly to this unseen simulator and task. Rather than replaying memorized
action sequences, the policy continuously grounds each command in updated multi-view
observations to progress through the task.


**Advanced robot-use patterns.** Beyond basic manipulation primitives, Neso exhibits higherlevel reasoning behaviors that are critical for reliable physical execution in unstructured
settings: (1) _Hand-switching_ (steps 4–7 of Figure 6): despite being trained solely on a singlearm robot, Neso dynamically selects and alternates between the left and right arms according
to workspace reachability, generalizing cleanly to dual-arm coordination; (2) _Spatial memory_
(Figure 7 a): the policy retains previously observed object locations across turns and retrieves
them later when targets leave the immediate field of view; (3) _Self-reflection and replanning_


13

December 3, 2026



![](../images/source-p14-1.png)











![](../images/source-p14-2.png)



![](../images/source-p14-3.png)



![](../images/source-p14-4.png)



![](../images/source-p14-5.png)



![](../images/source-p14-6.png)

![](../images/source-p14-7.png)

![](../images/source-p14-8.png)

![](../images/source-p14-9.png)

Figure 6: **A complete trajectory of the Solve Equation task in RoboDojo.** Sub-images 1 to
8 represent eight representative turns. The text below is the "thinking" content of Neso.



![](../images/source-p14-10.png)









![](../images/source-p14-11.png)

![](../images/source-p14-12.png)

![](../images/source-p14-13.png)

![](../images/source-p14-14.png)

![](../images/source-p14-15.png)

![](../images/source-p14-16.png)

![](../images/source-p14-17.png)

![](../images/source-p14-18.png)

Figure 7: **Examples of advanced robot-use patterns during robot manipulation.** Paired
observations and reasoning excerpts illustrate four patterns: (a) Memory, storing an object’s position and reusing it later; (b) Reflection, revising an incorrect judgement; (c) Risk
avoidance, anticipating an unsafe operation and choosing to reposition; and (d) Obstacle
avoidance, identifying possible interference and clearing space before retrying.


(Figure 7 b): when visual feedback reveals an inaccurate estimate or failed attempt, the
policy explicitly revises its judgment and adjusts its plan instead of repeating ineffective
actions; and (4) _Risk_ _and_ _obstacle_ _avoidance_ (Figure 7 c, d): the policy anticipates unsafe


14

December 3, 2026


Neso (Effective) Neso (Success) DAPO GRPO



60


50


40


30


20


10


0



Stage 1 Stage 2 Stage 3


0 250 500 750 1,000
GPU Hours



50,000


10,000


2,000


1,000


500


0



Stage 1 Stage 2 Stage 3


0 250 500 750 1,000
GPU Hours



![](../images/source-p15-1.png)

![](../images/source-p15-2.png)

Figure 8: **Neso-27B training efficiency.** The left panel shows success rate during training,
and the right shows cumulative counts. For all RL method, we count effective trajectories
with a nonzero training signal and also report the count of successful trajectories.


operations or potential collisions, proactively repositioning the end-effector and clearing
surrounding interference before retrying. Together, these qualitative cases indicate that Neso
grounds the base model’s reasoning in physical feedback, eliciting reusable decision-making
patterns potential for complex manipulation tasks.


**3.6** **Analysis on Efficiency**


**Training efficiency.** Sparse terminal rewards make long-horizon robot tasks costly to learn,
particularly when the initial policy rarely succeeds. Neso uses intermediate task progress to
supervise trajectories that fall short of full completion and terminates stalled rollouts early.
To evaluate the resulting training efficiency, we compare Neso-27B with GRPO and DAPO
by tracking the rate and cumulative number of trajectories that provide a training signal over
a common budget of H100-equivalent GPU hours (Figure 8). At the same compute budget,
Neso-27B accumulates substantially more trajectories that provide a training signal than
either baseline. Its rate of fully successful rollouts also rises over training. For GRPO, sparse
successes leave many groups with identical failure rewards and thus no reward-based
contrast for a policy update. DAPO filters out these groups through dynamic sampling, but
must continue sampling until it collects enough groups with mixed outcomes to form an
update batch. When such groups are rare, this delays the first updates and makes early
exploration costly. Progress supervision allows Neso to learn from partial task execution
during this period, while early termination limits the compute spent on stalled attempts.



**Inference** **efficiency.** We evaluate both Table 5: **Inference** **efficiency** **on** **LIBERO-**
Neso variants on LIBERO-Spatial, measur- **Spatial trajectories.**
ing generated tokens per turn, total tokens **Model** **Tokens** **Tokens** **Avg.**
per trajectory, and average interaction steps **/ step** **/ traj.** **steps**
across completed episodes (Table 5). Neso- GPT-6 Astra 266 49,087 35
4B reduces total token usage per trajectory DeepSeek-V4.1-Flash 2,254 114,940 51
by 48.7% relative to Neso-27B (21,564 vs. **Neso-4B** 200 21,564 25

**Neso-27B** 450 42,001 42

42,001), driven by both shorter per-turn outputs (200 vs. 450 tokens) and fewer steps per episode (25 vs. 42). Such gains are particularly
valuable for closed-loop robot control, where even modest per-step savings compound over
long sequences of model calls.



Table 5: **Inference** **efficiency** **on** **LIBERO-**
**Spatial trajectories.**



**Model** **Tokens**



**Tokens**



**/ step**



**/ traj.**



**Avg.**
**steps**



GPT-6 Astra 266 49,087 35


DeepSeek-V4.1-Flash 2,254 114,940 51


**Neso-4B** 200 21,564 25


**Neso-27B** 450 42,001 42



15

December 3, 2026



Qwen backbone Neso-27B Neso-4B



100


80


60


40


20



















0

|83.0 81.3|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|90.3|91.1|Col13|
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|83.0<br>77.5<br>81.3<br>77.2|83.0<br>77.5<br>81.3<br>77.2|83.0<br>77.5<br>81.3<br>77.2|83.0<br>77.5<br>81.3<br>77.2|83.0<br>77.5<br>81.3<br>77.2|83.0<br>77.5<br>81.3<br>77.2|83.0<br>77.5<br>81.3<br>77.2|83.0<br>77.5<br>81.3<br>77.2|83.0<br>77.5<br>81.3<br>77.2|83.0<br>77.5<br>81.3<br>77.2||||
|60.3<br>57.0|60.3<br>57.0|60.3<br>57.0|60.3<br>57.0||||||||||
||||||||||||||
||||||||||||||
||||||||||||||

ERQA RealWorldQA IFBench LiveCodeBench v6


|Col1|Col2|Col3|Col4|79.5|75.2|Col7|Col8|Col9|Col10|Col11|Col12|Col13|
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|~~54.0~~<br>~~50.5~~|~~54.0~~<br>~~50.5~~|~~54.0~~<br>~~50.5~~|~~54.0~~<br>~~50.5~~|||59.2<br>55.8<br>58.3<br>63.5|59.2<br>55.8<br>58.3<br>63.5|59.2<br>55.8<br>58.3<br>63.5|59.2<br>55.8<br>58.3<br>63.5|59.2<br>55.8<br>58.3<br>63.5|59.2<br>55.8<br>58.3<br>63.5|59.2<br>55.8<br>58.3<br>63.5|
||||||||||||||
||||||||||||||
||||||||||||||



ERQA RealWorldQA IFBench LiveCodeBench v6



Figure 9: **General benchmark performance before and after robot-use post-training.** We
compare the Qwen backbones with Neso-27B (left) and Neso-4B (right) on four general
benchmarks. Numbers above the bars indicate scores (%).


**3.7** **Performance on General Benchmarks**


We evaluate whether learning robot manipulation through interaction preserves the broader
capabilities of the Qwen backbones. We test both Neso variants on ERQA and RealWorldQA
for visual question answering, IFBench for instruction following, and LiveCodeBench v6 for
coding (Figure 9). Relative to their respective backbones, the two variants score within 4.34
percentage points on ERQA and RealWorldQA and within one point on IFBench. Both also
improve on LiveCodeBench v6, gaining 0.75 percentage points at 27B and 7.68 points at 4B.
Together with the gains in manipulation, these results show that RL-based post-training
can teach a general-purpose model to operate a robot without expert demonstrations while
retaining much of its performance on general benchmarks.


**4** **Related Works**


**4.1** **Robot-Specific Foundation Models**


While visuomotor imitation learning methods such as Diffusion Policy [10] and ACT [61]
map observations directly to actions, their generalization is limited by scarce physical
demonstration data. To address this, vision-language-action (VLA) models adapt pretrained
foundation models to control via autoregressive action prediction (RT-2 [6], OpenVLA [18]),
flow-based generation ( _π_ 0 [5]), or heterogeneous co-training ( _π_ 0 _._ 5 [36]). Relatedly, world action models (WAMs) such as DreamZero and LingBot-VA jointly predict future observations
and actions to transfer video dynamical priors into control [20, 52].


Despite strong pretraining priors, grounding these models in executable behavior still relies on limited robot-action supervision. Robustness benchmarks such as LIBERO-PRO [63]
and Plus [12] expose severe performance drops under perturbations to goals, objects, initial
states, viewpoints, and instructions. Zero-shot generalization is even harder, with sharper
degradation on unseen manipulation tasks [58, 62] and novel robot embodiments [30, 49].


**4.2** **General Foundation Models for Robot Manipulation**


Unlike specialized VLAs, frontier foundation models deployed as closed-loop agents—such
as GPT-6 Astra [59], Gemini 4 Argon [40], and Claude Opus 5.5 [3]—achieve strong zero-shot
manipulation by generating end-effector commands and self-correcting over multi-turn
feedback. However, closed weights, latency, and API costs hinder customization and local
deployment, motivating open-source efforts along two directions:


16

December 3, 2026


**Harness** **design.** Robot-use harnesses bridge VLM reasoning and physical control via:
(1) _geometric grounding_ with depth, calibration, or coordinate overlays [15, 53, 55, 64]; (2)
_external_ _perception_ such as SAM-based segmentation [43, 50]; and (3) _control_ _abstractions_
including programmatic APIs [21], motion primitives [9], and callable policies [60], while
also managing execution history, retries, and observation filtering [43, 55]. Yet keeping the
VLM frozen bottlenecks spatial grounding and embodied reasoning, forcing reliance on
external modules and privileged inputs.


**Fine-tuning open-weight models.** Another line of work strengthens embodied reasoning
and control via simulation reinforcement learning (RL). Early approaches such as AgenticRoboRL [24], PyRUA-Lean Coder [43], and ZAP [37], still operate within harnesses relying
on external dependencies, including fixed perception/execution modules, Python primitives, frozen VLAs, or segmentation-assisted 3D depth. The recent work PEAR [45] directly
applies vanilla DAPO in simulation to learn robot control. However, relying solely on sparse
outcome rewards incurs high computational cost when the initial policy rarely succeeds.
In contrast, our Neso-RL framework substantially improves training and rollout efficiency,
enabling effective policy learning from weak initial models without external dependencies.


**4.3** **Reinforcement Learning**


**RL for robotic manipulation.** Reinforcement learning (RL) has advanced robotic manipulation via real-world interaction [17, 26, 27] and sim-to-real transfer [34]. More recently,
RL has pushed pretrained VLAs beyond demonstration coverage through online optimization with learned process rewards (VLA-RL [25]), unified simulation frameworks
(RLinf-VLA [57]), and RECAP-based integration of demonstrations, autonomous rollouts,
and expert corrections ( _π_ 0 [∗] _._ 6 [[][35][]).] [These gains in interaction-driven refinement motivate]

analogous optimization for reasoning-based robot control.


**RL** **for** **large** **language** **models.** In parallel, RL elicits LLM reasoning from outcome rewards without dense supervision—exemplified by DeepSeek-R1 [11] and GRPO [42], with
DAPO [54] and SAPO [13] further improving stability and exploration. Beyond single turns,
agentic RL trains models to invoke tools and adapt plans over multi-turn environment
feedback (e.g., Search-R1 [16], WebRL [38]), a paradigm now standard in foundation-model
post-training [14, 19] and directly transferable to closed-loop manipulation.


Our work bridges these directions within the agentic paradigm: unlike visuomotor RL,
we optimize a language policy that reasons over interaction histories and issues tool calls; unlike response-level RL, actions are grounded in physical progress. To address sparse rewards
and costly rollouts under weak initial policies, we combine verifiable progress supervision,
a dependency-based curriculum, and staged context and supervision annealing.


**5** **Limitations and Future Horizons**


Constrained by compute, our exploration is limited to training on a single task suite. Even
so, this limited training already yields zero-shot generalization across scenes and tasks, and
even transfers from simulation to the real world, suggesting that scaling up training can
further strengthen generalization. We therefore identify two key future directions: largerscale scaling of models and training environments, and improved execution efficiency.


**Model scaling.** Our base models are relatively small, which bounds their reasoning and
generalization capacity. Scaling to larger backbones is a promising path to stronger perfor

17

December 3, 2026


mance. Moreover, as general-purpose models, they are not specialized for physical-world
understanding. Continued training before RL can strengthen egocentric perception, spatial
understanding, and localization.


**Environment, task, and embodiment scaling.** Scaling diversity across scenes, tasks, and
embodiments is essential for developing generalist policies. This can be achieved by agentdriven automatic generation of simulated environments and tasks, and by extending reinforcement learning to real robots to close the sim-to-real gap.


**Efficiency.** Multi-turn reasoning incurs inference latency that limits reactivity in fast or
contact-rich interactions. A dual-system architecture that pairs our policy as a high-level
planner (System 2) with a high-frequency visuomotor policy (System 1) can reduce control
latency while preserving long-horizon reasoning.


**6** **Conclusion**


Our work shows that reinforcement learning from simulated interaction can teach a generalpurpose LLM to act directly as a robot policy, without expert demonstrations or an external
action policy. In Neso, the introduction of verifiable physical progress allows the policy to
learn even when full-task successes are rare. With a tree-structured curriculum, the policy
practices simple manipulation separately before attempting full tasks, making exploration
more tractable. In the later stages, training shifts toward completing tasks under trajectorylevel supervision, and successful rollouts provide the experience used to train the compact
Neso-4B policy. Crucially, the 27B policy generalizes beyond its training environment.
Trained on single-arm manipulation in LIBERO-Spatial, Neso-27B transfers to a dual-arm
interface in RoboDojo and carries out instructed tasks on a physical robot without further
training. These findings point to a path toward more general embodied policies: broadening
the range of tasks and robots encountered during simulated interaction may allow a single
policy to serve a wider range of physical platforms.


**References**


[1] Michael Ahn et al. Do As I Can, Not As I Say: Grounding Language in Robotic

Affordances, 2022. [URL https://arxiv.org/abs/2204.01691.](https://arxiv.org/abs/2204.01691)


[2] Anthropic. Introducing the Model Context Protocol. Online, November 2024. URL

[https://www.anthropic.com/news/model-context-protocol.](https://www.anthropic.com/news/model-context-protocol) Accessed: 2026-11-29.


[3] Omid Bagherieh, Naveen Nikamanth Appiah Balaji, Chen Chen, Jesse T. Gonzalez,

Negin Heravi, Fahad Islam, Xueting Li, Jean-Baptiste Regli, Kejia Ren, Petr Švec,
David J. Yoon, Matthias Müller, and Vladlen Koltun. On Agentic Manipulation Policies,
2026. [URL https://arxiv.org/abs/2611.09892.](https://arxiv.org/abs/2611.09892)


[4] Yoshua Bengio, Jérôme Louradour, Ronan Collobert, and Jason Weston. Curriculum

learning. In _Proceedings of the 26th annual international conference on machine learning_, pp.
41–48, 2009.


[5] Kevin Black, Noah Brown, Danny Driess, Adnan Esmail, Michael Equi, Chelsea Finn,

Niccolo Fusai, Lachy Groom, Karol Hausman, Brian Ichter, Szymon Jakubczak, Tim
Jones, Liyiming Ke, Sergey Levine, Adrian Li-Bell, Mohith Mothukuri, Suraj Nair,
Karl Pertsch, Lucy Xiaoyang Shi, James Tanner, Quan Vuong, Anna Walling, Haohuan


18

December 3, 2026


Wang, and Ury Zhilinsky. _π_ 0: A Vision-Language-Action Flow Model for General
Robot Control, 2024. [URL https://arxiv.org/abs/2410.24164.](https://arxiv.org/abs/2410.24164)


[6] Anthony Brohan, Noah Brown, Justice Carbajal, Yevgen Chebotar, Xi Chen, Krzysztof

Choromanski, Tianli Ding, Danny Driess, Avinava Dubey, Chelsea Finn, Pete Florence,
Chuyuan Fu, Montse Gonzalez Arenas, Keerthana Gopalakrishnan, Kehang Han,
Karol Hausman, Alexander Herzog, Jasmine Hsu, Brian Ichter, Alex Irpan, Nikhil
Joshi, Ryan Julian, Dmitry Kalashnikov, Yuheng Kuang, Isabel Leal, Lisa Lee, TsangWei Edward Lee, Sergey Levine, Yao Lu, Henryk Michalewski, Igor Mordatch, Karl
Pertsch, Kanishka Rao, Krista Reymann, Michael Ryoo, Grecia Salazar, Pannag Sanketi,
Pierre Sermanet, Jaspiar Singh, Anikait Singh, Radu Soricut, Huong Tran, Vincent
Vanhoucke, Quan Vuong, Ayzaan Wahid, Stefan Welker, Paul Wohlhart, Jialin Wu, Fei
Xia, Ted Xiao, Peng Xu, Sichun Xu, Tianhe Yu, and Brianna Zitkovich. RT-2: VisionLanguage-Action Models Transfer Web Knowledge to Robotic Control, 2023. URL
[https://arxiv.org/abs/2307.15818.](https://arxiv.org/abs/2307.15818)


[7] Anthony Brohan et al. RT-1: Robotics Transformer for Real-World Control at Scale,

2022. [URL https://arxiv.org/abs/2212.06817.](https://arxiv.org/abs/2212.06817)


[8] Tianxing Chen et al. RoboDojo: A Unified Sim-and-Real Benchmark for Comprehensive

Evaluation of Generalist Robot Manipulation Policies, 2026. [URL https://arxiv.org/](https://arxiv.org/abs/2607.04434)
[abs/2607.04434.](https://arxiv.org/abs/2607.04434)


[9] Yanzhe Chen, Zechen Bai, Zhijun Cao, Wenzheng Zeng, Kevin Qinghong Lin, Yiqi Lin,

Guoqiang Liang, Kevin Yuchen Ma, Qiming Huang, and Mike Zheng Shou. ShowHarness: Just a VLM agent can play robots. _arXiv preprint arXiv:2609.10522_, 2026. URL
[https://arxiv.org/abs/2609.10522.](https://arxiv.org/abs/2609.10522)


[10] Cheng Chi, Zhenjia Xu, Siyuan Feng, Eric Cousineau, Yilun Du, Benjamin Burchfiel,

Russ Tedrake, and Shuran Song. Diffusion Policy: Visuomotor Policy Learning via
Action Diffusion, 2023. [URL https://arxiv.org/abs/2303.04137.](https://arxiv.org/abs/2303.04137)


[11] DeepSeek-AI. DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Rein
forcement Learning, 2025. [URL https://arxiv.org/abs/2501.12948.](https://arxiv.org/abs/2501.12948)


[12] Senyu Fei, Siyin Wang, Junhao Shi, Zihao Dai, Jikun Cai, Pengfang Qian, Li Ji, Xinzhe

He, Shiduo Zhang, Zhaoye Fei, Jinlan Fu, Jingjing Gong, and Xipeng Qiu. LIBERO-Plus:
A progressive robustness benchmark for visual-language-action models. In _Proceedings_
_of the IEEE/CVF Conference on Computer Vision and Pattern Recognition_, pp. 38574–38583,
June 2026. [URL https://openaccess.thecvf.com/content/CVPR2026/html/Fei_LIBE](https://openaccess.thecvf.com/content/CVPR2026/html/Fei_LIBERO-Plus_A_Progressive_Robustness_Benchmark_for_Visual-Language-Action_Models_CVPR_2026_paper.html)
[RO-Plus_A_Progressive_Robustness_Benchmark_for_Visual-Language-Action_Mode](https://openaccess.thecvf.com/content/CVPR2026/html/Fei_LIBERO-Plus_A_Progressive_Robustness_Benchmark_for_Visual-Language-Action_Models_CVPR_2026_paper.html)
[ls_CVPR_2026_paper.html.](https://openaccess.thecvf.com/content/CVPR2026/html/Fei_LIBERO-Plus_A_Progressive_Robustness_Benchmark_for_Visual-Language-Action_Models_CVPR_2026_paper.html)


[13] Chang Gao, Chujie Zheng, Xiong-Hui Chen, Kai Dang, Shixuan Liu, Bowen Yu,

An Yang, Shuai Bai, Jingren Zhou, and Junyang Lin. Soft adaptive policy optimization.
_arXiv preprint arXiv:2511.20347_, 2025.


[14] GLM-5-Team et al. GLM-5: From vibe coding to agentic engineering. _arXiv preprint_

_arXiv:2602.15763_, 2026. doi: 10.48550/arXiv.2602.15763. [URL https://arxiv.org/abs/](https://arxiv.org/abs/2602.15763)
[2602.15763.](https://arxiv.org/abs/2602.15763)


[15] Wenlong Huang, Chen Wang, Ruohan Zhang, Yunzhu Li, Jiajun Wu, and Li Fei-Fei.

VoxPoser: Composable 3D value maps for robotic manipulation with language models.


19

December 3, 2026


In _Proceedings_ _of_ _the_ _7th_ _Conference_ _on_ _Robot_ _Learning_, volume 229 of _Proceedings_ _of_
_Machine Learning Research_, pp. 540–562. PMLR, 2023. [URL https://proceedings.mlr.](https://proceedings.mlr.press/v229/huang23b.html)
[press/v229/huang23b.html.](https://proceedings.mlr.press/v229/huang23b.html)


[16] Bowen Jin, Hansi Zeng, Zhenrui Yue, Jinsung Yoon, Sercan Arik, Dong Wang, Hamed

Zamani, and Jiawei Han. Search-R1: Training LLMs to reason and leverage search
engines with reinforcement learning. _arXiv preprint arXiv:2503.09516_, 2025. doi: 10.485
50/arXiv.2503.09516. [URL https://arxiv.org/abs/2503.09516.](https://arxiv.org/abs/2503.09516)


[17] Dmitry Kalashnikov, Alex Irpan, Peter Pastor, Julian Ibarz, Alexander Herzog, Eric

Jang, Deirdre Quillen, Ethan Holly, Mrinal Kalakrishnan, Vincent Vanhoucke, and
Sergey Levine. QT-Opt: Scalable deep reinforcement learning for vision-based robotic
manipulation. _arXiv preprint arXiv:1806.10293_, 2018. doi: 10.48550/arXiv.1806.10293.
[URL https://arxiv.org/abs/1806.10293.](https://arxiv.org/abs/1806.10293)


[18] Moo Jin Kim, Karl Pertsch, Siddharth Karamcheti, Ted Xiao, Ashwin Balakrishna, Suraj

Nair, Rafael Rafailov, Ethan Foster, Grace Lam, Pannag Sanketi, Quan Vuong, Thomas
Kollar, Benjamin Burchfiel, Russ Tedrake, Dorsa Sadigh, Sergey Levine, Percy Liang,
and Chelsea Finn. OpenVLA: An Open-Source Vision-Language-Action Model, 2024.
[URL https://arxiv.org/abs/2406.09246.](https://arxiv.org/abs/2406.09246)


[19] Kimi Team et al. Kimi K2: Open agentic intelligence. _arXiv preprint arXiv:2507.20534_,

2025. doi: 10.48550/arXiv.2507.20534. [URL https://arxiv.org/abs/2507.20534.](https://arxiv.org/abs/2507.20534)


[20] Lin Li, Qihang Zhang, Yiming Luo, Shuai Yang, Ruilin Wang, Fei Han, Mingrui Yu,

Zelin Gao, Nan Xue, Xing Zhu, Yujun Shen, and Yinghao Xu. Causal World Modeling
for Robot Control, 2026. [URL https://arxiv.org/abs/2601.21998.](https://arxiv.org/abs/2601.21998)


[21] Jacky Liang, Wenlong Huang, Fei Xia, Peng Xu, Karol Hausman, Brian Ichter, Pete

Florence, and Andy Zeng. Code as policies: Language model programs for embodied
control. In _2023 IEEE International Conference on Robotics and Automation (ICRA)_ . IEEE,
2023. doi: 10.1109/ICRA48891.2023.10160591. [URL https://doi.org/10.1109/ICRA48](https://doi.org/10.1109/ICRA48891.2023.10160591)
[891.2023.10160591.](https://doi.org/10.1109/ICRA48891.2023.10160591)


[22] Bo Liu et al. LIBERO: Benchmarking Knowledge Transfer for Lifelong Robot Learning,

2023. [URL https://arxiv.org/abs/2306.03310.](https://arxiv.org/abs/2306.03310)


[23] Jijia Liu et al. What Can RL Bring to VLA Generalization? An Empirical Study, 2025.

[URL https://arxiv.org/abs/2505.19789.](https://arxiv.org/abs/2505.19789)


[24] Xinxin Liu, Bingxin Xu, Wenrui Bao, Ming Li, Wentao Bao, Chen Chen, and Yuzhang

Shang. Agenticroborl: Bringing coding-agent post-training to agentic robotics. _arXiv_
_preprint arXiv:2610.28589_, 2026.


[25] Guanxing Lu et al. VLA-RL: Towards Masterful and General Robotic Manipulation

with Scalable Reinforcement Learning, 2025. [URL https://arxiv.org/abs/2505.187](https://arxiv.org/abs/2505.18719)
[19.](https://arxiv.org/abs/2505.18719)


[26] Jianlan Luo, Zheyuan Hu, Charles Xu, You Liang Tan, Jacob Berg, Archit Sharma, Stefan

Schaal, Chelsea Finn, Abhishek Gupta, and Sergey Levine. SERL: A software suite for
sample-efficient robotic reinforcement learning. _arXiv preprint arXiv:2401.16013_, 2024.
doi: 10.48550/arXiv.2401.16013. [URL https://arxiv.org/abs/2401.16013.](https://arxiv.org/abs/2401.16013)


20

December 3, 2026


[27] Jianlan Luo, Charles Xu, Jeffrey Wu, and Sergey Levine. Precise and dexterous
robotic manipulation via human-in-the-loop reinforcement learning. _arXiv preprint_
_arXiv:2410.21845_, 2024. doi: 10.48550/arXiv.2410.21845. [URL https://arxiv.org/abs/](https://arxiv.org/abs/2410.21845)
[2410.21845.](https://arxiv.org/abs/2410.21845)


[28] Ming Ma, Yi Zhu, Yiran Zhong, Feida Zhu, Chonghan Liu, Pengkun Jiao, Qichao Wang,

Yanhao Jia, Tianming Yang, and Steven Hoi. Procredit: From outcome rewards to
progress credit in agentic reinforcement learning. _arXiv preprint arXiv:2609.27532_, 2026.


[29] Achu Menon, Sravanthi Machcha, Sabrina Zou, Tzu Kit Chan, and Jay Chooi. GPT-6

Astra on Robotic Manipulation. Robocurve, 2026. [URL https://openai.robocurve.o](https://openai.robocurve.org/gpt-6-astra/)
[rg/gpt-6-astra/.](https://openai.robocurve.org/gpt-6-astra/)


[30] Jeremy Morgan, Prajwal Vijay, et al. Colosseum v2: Benchmarking generalization for

vision language action models. _arXiv preprint arXiv:2605.27759_, 2026.


[31] Open X-Embodiment Collaboration. Open X-Embodiment: Robotic Learning Datasets

and RT-X Models, 2023. [URL https://arxiv.org/abs/2310.08864.](https://arxiv.org/abs/2310.08864)


[32] OpenAI. Codex CLI: An open-source coding agent. GitHub repository, 2025. URL

[https://github.com/openai/codex.](https://github.com/openai/codex) Accessed: 2026-11-29.


[33] OpenAI. GPT-6 Astra: A new generation of intelligence, sep 2026. URL [https:](https://openai.com/index/gpt-6-astra/)

[//openai.com/index/gpt-6-astra/.](https://openai.com/index/gpt-6-astra/) Model release and technical overview.


[34] OpenAI, Marcin Andrychowicz, Bowen Baker, Maciek Chociej, Rafal Jozefowicz, Bob

McGrew, Jakub Pachocki, Arthur Petron, Matthias Plappert, Glenn Powell, Alex Ray,
Jonas Schneider, Szymon Sidor, Josh Tobin, Peter Welinder, Lilian Weng, and Wojciech
Zaremba. Learning dexterous in-hand manipulation. _arXiv preprint arXiv:1808.00177_,
2018. doi: 10.48550/arXiv.1808.00177. [URL https://arxiv.org/abs/1808.00177.](https://arxiv.org/abs/1808.00177)


[35] Physical Intelligence, Ali Amin, Raichelle Aniceto, Ashwin Balakrishna, Kevin Black,

Ken Conley, Grace Connors, James Darpinian, Karan Dhabalia, Jared DiCarlo, Danny
Driess, Michael Equi, Adnan Esmail, Yunhao Fang, Chelsea Finn, Catherine Glossop,
Thomas Godden, Ivan Goryachev, Lachy Groom, Hunter Hancock, Karol Hausman,
Gashon Hussein, Brian Ichter, Szymon Jakubczak, Rowan Jen, Tim Jones, Ben Katz,
Liyiming Ke, Chandra Kuchi, Marinda Lamb, Devin LeBlanc, Sergey Levine, Adrian
Li-Bell, Yao Lu, Vishnu Mano, Mohith Mothukuri, Suraj Nair, Karl Pertsch, Allen Z.
Ren, Charvi Sharma, Lucy Xiaoyang Shi, Laura Smith, Jost Tobias Springenberg, Kyle
Stachowicz, Will Stoeckle, Alex Swerdlow, James Tanner, Marcel Torne, Quan Vuong,
Anna Walling, Haohuan Wang, Blake Williams, Sukwon Yoo, Lili Yu, Ury Zhilinsky,
and Zhiyuan Zhou. _π_ 0 [∗] _._ 6 [:] [a] [VLA] [That] [Learns] [From] [Experience,] [2025.] [URL] [[https:]](https://arxiv.org/abs/2511.14759)

[//arxiv.org/abs/2511.14759.](https://arxiv.org/abs/2511.14759)


[36] Physical Intelligence, Kevin Black, Noah Brown, James Darpinian, Karan Dha
balia, Danny Driess, Adnan Esmail, Michael Equi, Chelsea Finn, Niccolo Fusai,
Manuel Y. Galliker, Dibya Ghosh, Lachy Groom, Karol Hausman, Brian Ichter, Szymon Jakubczak, Tim Jones, Liyiming Ke, Devin LeBlanc, Sergey Levine, Adrian
Li-Bell, Mohith Mothukuri, Suraj Nair, Karl Pertsch, Allen Z. Ren, Lucy Xiaoyang
Shi, Laura Smith, Jost Tobias Springenberg, Kyle Stachowicz, James Tanner, Quan
Vuong, Homer Walke, Anna Walling, Haohuan Wang, Lili Yu, and Ury Zhilinsky.
_π_ 0 _._ 5: a Vision-Language-Action Model with Open-World Generalization, 2025. URL
[https://arxiv.org/abs/2504.16054.](https://arxiv.org/abs/2504.16054)


21

December 3, 2026


[37] Benjamin Pikus, Daniel Saunders, Mircea Mironenco, Salman Mohammadi,
Mathew Mathew, Sirou Zhu, Divya Makkar, Xuhua Huang, Qinbo Li, Supreeth
Narasimhaswamy, et al. Pretraining knows what, simulation teaches how: Compositional generalization for agentic robotics. _arXiv e-prints_, pp. arXiv–2610, 2026.


[38] Zehan Qi, Xiao Liu, Iat Long Iong, Hanyu Lai, Xueqiao Sun, Wenyi Zhao, Yu Yang,

Xinyue Yang, Jiadai Sun, Shuntian Yao, Tianjie Zhang, Wei Xu, Jie Tang, and Yuxiao
Dong. WebRL: Training LLM web agents via self-evolving online curriculum reinforcement learning. _arXiv preprint arXiv:2411.02337_, 2024. doi: 10.48550/arXiv.2411.02337.
[URL https://arxiv.org/abs/2411.02337.](https://arxiv.org/abs/2411.02337)


[39] Qwen Team. Qwen3.8-max: A new bar for coding and cowork, August 2026. URL

[https://qwen.ai/blog?id=qwen3.8.](https://qwen.ai/blog?id=qwen3.8)


[40] Kanishka Rao. Gemini 4 Argon for Robotics. Google Developers Blog, October 2026.

[URL https://developers.googleblog.com/en/gemini-4-argon-for-robotics/.](https://developers.googleblog.com/en/gemini-4-argon-for-robotics/)


[41] John Schulman, Filip Wolski, Prafulla Dhariwal, Alec Radford, and Oleg Klimov.

Proximal policy optimization algorithms. _arXiv preprint arXiv:1707.06347_, 2017.


[42] Zhihong Shao, Peiyi Wang, Qihao Zhu, Runxin Xu, Junxiao Song, Xiao Bi, Haowei

Zhang, Mingchuan Zhang, YK Li, Yang Wu, et al. Deepseekmath: Pushing the limits
of mathematical reasoning in open language models. _arXiv preprint arXiv:2402.03300_,
2024.


[43] Ruiyang Si et al. Fewer Tokens, Better Action: GPT-6 Astra Robot Agents with 14%

Higher Success Rate but 65% Fewer Tokens, 2026. [URL https://arxiv.org/abs/2610](https://arxiv.org/abs/2610.01939)
[.01939.](https://arxiv.org/abs/2610.01939)


[44] Richard S. Sutton and Andrew G. Barto. _Reinforcement Learning:_ _An Introduction_ . MIT

Press, Cambridge, MA, 2 edition, 2018. ISBN 9780262039246.


[45] Jiaming Tang, Zhuoyang Zhang, Junxian Guo, Fangzhou Zhao, Yilong Zhao, Zekai

Li, Xingyang Li, Yuyang Zhao, Song Bian, Zhijian Liu, and Song Han. Training
Reasoning Models in Simulation to Natively Use Real Robots, 2026. URL [https:](https://arxiv.org/abs/2611.18562)
[//arxiv.org/abs/2611.18562.](https://arxiv.org/abs/2611.18562)


[46] Qwen Team. Qwen3.5: Towards native multimodal agents, February 2026. URL

[https://qwen.ai/blog?id=qwen3.5.](https://qwen.ai/blog?id=qwen3.5)


[47] Zimo Wen et al. RoboRSI: Stable, Efficient, and Reusable Robot Self-Evolution in

Complex Real-World Environments, 2026. [URL https://arxiv.org/abs/2610.12424.](https://arxiv.org/abs/2610.12424)


[48] Anyi Xu, B Li, Bangcai Lin, Bing Xue, BingCheng Xian, Bingzheng Xu, Bochao Wu,

Bowei Zhang, Boyi Deng, CC Yu, et al. Deepseek-v4. 1-flash: Pushing the limits of kv
cache compression. _arXiv preprint arXiv:2609.19969_, 2026.


[49] Mi Yan, Wenhao Zhang, Zhiqi Zhang, Yu Peng, Tangxinyu Wang, Lingfei Zhai, Jiayi

Su, Shengliang Deng, et al. Zeta: A controlled study of zero-shot cross-embodiment
vla transfer for tabletop manipulation. In _Conference on Robot Learning (CoRL)_, 2026.


[50] Yuanbo Yang, Siyi Chen, Jun Gao, and Hao Zhang. ORA: Open robot-use agents. Hao

AI Lab blog, October 2026. [URL https://haoailab.com/blogs/ora/.](https://haoailab.com/blogs/ora/)


22

December 3, 2026


[51] Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, and

Yuan Cao. React: Synergizing reasoning and acting in language models. _arXiv preprint_
_arXiv:2210.03629_, 2022.


[52] Seonghyeon Ye, Yunhao Ge, Kaiyuan Zheng, Shenyuan Gao, Sihyun Yu, George Kurian,

Suneel Indupuru, You Liang Tan, Chuning Zhu, Jiannan Xiang, Ayaan Malik, Kyungmin Lee, William Liang, Nadun Ranawaka, Jiasheng Gu, Yinzhen Xu, Guanzhi Wang,
Fengyuan Hu, Avnish Narayan, Johan Bjorck, Jing Wang, Gwanghyun Kim, Dantong
Niu, Ruijie Zheng, Yuqi Xie, Jimmy Wu, Qi Wang, Ryan Julian, Danfei Xu, Yilun Du,
Yevgen Chebotar, Scott Reed, Jan Kautz, Yuke Zhu, Linxi "Jim" Fan, and Joel Jang. World
Action Models are Zero-shot Policies, 2026. [URL https://arxiv.org/abs/2602.15922.](https://arxiv.org/abs/2602.15922)


[53] Jingkun Yi, Shujie Zhang, Zirui Zhou, Haoxiao Wang, Haiyang Sun, Yuhang Dong,

Xudong Xu, Xing Shen, Tao Zhang, Yong Liu, and Jiangning Zhang. VLMs are Native
Action Models: Unleashing the Manipulation Capabilities of VLMs with Explicit
Action-Space Grounding, 2026. [URL https://arxiv.org/abs/2610.12832.](https://arxiv.org/abs/2610.12832)


[54] Qiying Yu, Zheng Zhang, Ruofei Zhu, Yufeng Yuan, Xiaochen Zuo, Yu Yue, Weinan Dai,

Tiantian Fan, Gaohong Liu, et al. Dapo: An open-source llm reinforcement learning
system at scale. _Advances in Neural Information Processing Systems_, 38:113222–113244,
2025.


[55] Jiarui Yuan, Yuxin Zuo, Xiaoyu Huang, Wenbo Zhang, Kwanyoung Park, Junlin Yang,

Tianxiang Zhang, Ruoqu Chen, Yutao Ouyang, Bingxiang He, Xingtai Lv, Hongjin Wu,
Jiajun Liu, Jiahao Zhao, Tianwei Luo, Haozhan Li, Cheng Qian, Jiaxin Ge, Huan-ang
Gao, Kaisen Yang, Jiaqi Deng, Qixin Xu, Siqiao Huang, Bowen Zhou, Mengdi Xu,
Zhiyuan Liu, Pieter Abbeel, and Ning Ding. Democratizing Robot-Use Agents: A
Unified Harness with Open Models, 2026. [URL https://arxiv.org/abs/2611.01560.](https://arxiv.org/abs/2611.01560)


[56] Tianyuan Yuan, Zibin Dong, Yicheng Liu, and Hang Zhao. Fast-wam: Do world action

models need test-time future imagination? _arXiv preprint arXiv:2603.16666_, 2026.


[57] Hongzhi Zang, Mingjie Wei, Si Xu, Yongji Wu, Zhen Guo, Yuanqing Wang, Hao

Lin, Peihong Wang, Liangzhi Shi, Yuqing Xie, Zhexuan Xu, Zhihao Liu, Kang Chen,
Wenhao Tang, Quanlu Zhang, Weinan Zhang, Chao Yu, and Yu Wang. RLinf-VLA: A
unified and efficient framework for reinforcement learning of vision-language-action
models. _arXiv preprint arXiv:2510.06710_, 2025. doi: 10.48550/arXiv.2510.06710. URL
[https://arxiv.org/abs/2510.06710.](https://arxiv.org/abs/2510.06710)


[58] Shiduo Zhang, Zhe Xu, Peiju Liu, Xiaopeng Yu, Yuan Li, Qinghui Gao, Zhaoye Fei,

Zhangyue Yin, Zuxuan Wu, Yu-Gang Jiang, and Xipeng Qiu. Vlabench: A largescale benchmark for language-conditioned robotics manipulation with long-horizon
reasoning tasks. _arXiv preprint arXiv:2412.18194_, 2024.


[59] Wenbo Zhang, Kaixuan Wang, Yutao Ouyang, Xiaoyu Huang, Liyang Li, Kailun Su,

Weiyang Jin, Wenhao Chai, Haotian Liang, Zhiyang Dou, Yue Chen, and Tianxing
Chen. An Unexpected Robot Policy: Early Evaluations of GPT-6 Astra on RoboDojo
and Beyond, 2026. [URL https://arxiv.org/abs/2609.24170.](https://arxiv.org/abs/2609.24170)


[60] Yixian Zhang, Huanming Zhang, Feng Gao, Xiao Li, Zhihao Liu, Yi Nie, Chunyang

Zhu, Jiaxing Qiu, Yuchen Yan, Jiyuan Liu, Wenhao Tang, Jiaji Rao, Zhengru Fang,
Changxu Wei, Yu Wang, Wenbo Ding, and Chao Yu. Harness VLA: Steering Frozen
VLAs into Reliable Manipulation Primitives via Memory-Guided Agents, 2026. URL
[https://arxiv.org/abs/2607.08448.](https://arxiv.org/abs/2607.08448)


23

December 3, 2026


[61] Tony Z. Zhao, Vikash Kumar, Sergey Levine, and Chelsea Finn. Learning Fine-Grained

Bimanual Manipulation with Low-Cost Hardware, 2023. [URL https://arxiv.org/ab](https://arxiv.org/abs/2304.13705)
[s/2304.13705.](https://arxiv.org/abs/2304.13705)


[62] Jiaming Zhou, Ke Ye, Jiayi Liu, Teli Ma, Zifan Wang, Ronghe Qiu, Kun-Yu Lin, Zhilin

Zhao, and Junwei Liang. Exploring the limits of vision-language-action manipulation in
cross-task generalization. In _Advances in Neural Information Processing Systems (NeurIPS)_,
2025.


[63] Xueyang Zhou, Yangming Xu, Guiyao Tie, Yongchao Chen, Guowen Zhang, Duanfeng

Chu, Pan Zhou, and Lichao Sun. LIBERO-PRO: Towards Robust and Fair Evaluation
of Vision-Language-Action Models Beyond Memorization, 2025. [URL https://arxiv.](https://arxiv.org/abs/2510.03827)
[org/abs/2510.03827.](https://arxiv.org/abs/2510.03827)


[64] Youwei Zhou, Bohan Hou, Yankai Fu, Yaoxu Lyu, Yifan Ye, Shilin Shan, Chen Guo,

Jiaming Liu, Ran He, Caifeng Shan, Shanghang Zhang, Jianfei Yang, and Zhihe Lu.
Large multimodal models for direct robot control: GPT-6 as a beginning. _arXiv preprint_
_arXiv:2610.28259_, 2026. [URL https://arxiv.org/abs/2610.28259.](https://arxiv.org/abs/2610.28259)


[65] Zilin Zhu, Chengxing Xie, Xin Lv, and slime Contributors. slime: An LLM post-training

framework for RL scaling. [https://github.com/THUDM/slime, 2025.](https://github.com/THUDM/slime) GitHub repository.


24

December 3, 2026


**Appendix**


**A** **Contributors**


**Core contributors:** Kehan Li, Kun Xiang, Zesen Cheng, Pengchong Qiao, Minghao Zhu,
Bohan Hou, Xin Li.
**Contributors:** Minghua Zeng, Siteng Huang, Yaxi Zhao, Xu Wang, Siheng Li.
**Senior advisory:** Chengju Liu, Jianfei Yang, Deli Zhao, Mingxiu Chen.


**B** **Robot Interaction Harness**


**B.1** **Core Agent Loop**


Our harness is developed on top of Codex CLI [32] and follows the interleaved reasoningand-acting structure of ReAct [51]. At each turn, the policy reasons over the task instruction
and interaction history, generates tool calls, and incorporates the resulting observations and
execution feedback into the context for subsequent decisions. To support extended interaction, we use Codex’s native context-compaction mechanism to summarize the preceding
history when the configured context threshold is reached, allowing the episode to continue
within the available context budget without resetting the physical environment. The context window, compaction threshold, and permitted number of compaction operations are
configurable for each training or evaluation setting. We retain the same base prompt used
by the Codex agent runtime and provide the robotic task through the user instruction. A
representative task instruction is shown below:



![](../images/source-p25-1.png)





**B.2** **Robot Interaction Interfaces**


Embodiment-specific capabilities are exposed through a registered Model Context Protocol
(MCP) [2] server. Rather than prescribing manipulation sequences or delegating control
to an external planner, the harness provides a minimal closed-loop interface in which the
policy decides when to query observations and which robot primitives to invoke. Singlearm setups use unprefixed field names (e.g., eef_position, eef_rotation_deg, gripper),
whereas dual-arm embodiments add left_ and right_ prefixes (e.g., left_eef_position,
right_gripper) so either or both arms can be controlled. Unless noted otherwise, the
examples below illustrate the single-arm schema with synthetic values.


The server exposes six tools whose JSON schemas are generated automatically for the
active backend and arm configuration. Table 6 summarizes all six tools, followed by the definitions of the environment_info, observation, and action structures they exchange. Below,
we detail the three core structures referenced in Table 6: environment_info, observation,
and the action semantics underlying move_by, move_to, and set_gripper.


**Environment** **Information.** The environment_info payload provides the static embodiment conventions needed to interpret observations and issue commands: the


25

December 3, 2026


Table 6: Summary of the six MCP tools exposed by the robot interaction server.


**Tool** **Arguments (Single-Arm)** **Return Payload** **Key Semantics**



init {} (empty) environment_info,
initial observation



init {} (empty) environment_info, Must be called first, once per
initial observation episode (repeats rejected).

get_environment_info {} (empty) environment_info Read-only; returns units,
cameras, and frame conventions.
get_observation {} (empty) Multimodal observation Read-only; queries state and
images without advancing
physics.
move_by eef_position_delta?, Multimodal observation Relative EEF pose target from
eef_rotation_delta_deg? entry state; ≥ 1 arg required.



move_by eef_position_delta?, Multimodal observation Relative EEF pose target from
eef_rotation_delta_deg? entry state; ≥ 1 arg required.

move_to eef_position?, Multimodal observation Absolute EEF pose target in
eef_rotation_deg? declared frame; ≥ 1



move_to eef_position?, Multimodal observation Absolute EEF pose target in
eef_rotation_deg? declared frame; ≥ 1 arg required.

set_gripper gripper: "open" | Multimodal observation Discrete gripper command while
"close" holding current EEF pose.


A trailing ? marks optional fields; omitted pose components retain their call-entry measured values,
and omitted gripper or motion targets preserve prior gripper setpoints.


robot type (robot_type), camera names and viewpoint descriptions (images), units
(position_unit in meters, rotation_unit in degrees), optional maximum gripper opening (gripper_max_opening_m), and coordinate_system. Backend construction parameters,
reset arguments, and task-evaluation internals are omitted.


Because coordinate origins differ across platforms—LIBERO uses the robot mounting
base and RoboDojo uses a shared scene frame—coordinate_system states the frame definition explicitly. Within this frame, positions track the measured grip_site, and orientations
use fixed-axis XYZ Euler angles [ _rx, ry, rz_ ] in degrees under the right-hand rule (rotations
applied sequentially around fixed _X_, _Y_, and _Z_ axes). Observations and move_to use this
absolute convention, whereas move_by applies a relative rotation matrix to the current
orientation rather than adding Euler angles component-wise.



Multimodal observation Discrete gripper command while
holding current EEF pose.



![](../images/source-p26-1.png)





26

December 3, 2026


},
"robot_base_positions_m": {

"left": [0.0, 0.0, 0.0]
}
}
}
}


**Observation.** Each observation pairs a measured proprioceptive state with multimodal
camera images. The state contains the 3D end-effector position (eef_position, in meters),
3D fixed-axis XYZ Euler orientation (eef_rotation_deg, in degrees), and measured gripper
opening (gripper, in meters or backend-normalized units). All state values are physical
measurements rather than echoed commands, enabling the policy to detect discrepancies between requested and realized motion; similarly, gripper opening measures finger separation
rather than grasp success.


In accordance with the MCP multimodal format, RGB frames (such as the external
main view and wrist-mounted wrist view in LIBERO) are returned as separate image content blocks, while the text JSON block carries only the state and image metadata without
Base64 pixel data. Thus, visual observations enter directly through the VLM’s vision encoder. Because every action tool (init, move_by, move_to, set_gripper) returns an updated
observation, separate get_observation calls are only needed when re-inspecting the scene
without acting.



![](../images/source-p27-1.png)





**Action.** The policy issues high-level task-space and gripper commands through move_by,
move_to, and set_gripper. For move_to, the arguments specify the absolute target position


27

December 3, 2026


and orientation directly in the declared reference frame. For move_by, the target pose is
computed once at call entry from the current measured pose—adding the position offset to
the entry position and applying the incremental rotation to the entry orientation—rather
than accumulating increments step by step. In both cases, omitted pose fields keep their
call-entry measured values, and active gripper targets remain unchanged.


An environment adapter translates each policy action into the backend’s native coordinate frame and executes the corresponding multi-step controller sequence within a single
MCP call. Depending on the backend, end-effector motion is realized through smooth
trajectory interpolation, without built-in collision avoidance—so choosing collision-free intermediate waypoints remains the policy’s responsibility. For set_gripper, discrete "open"
and "close" commands actuate the fingers while holding the current end-effector pose.


**B.3** **Extensibility**


Built atop Codex CLI [32], our harness inherits a modular extension mechanism based on
_skills_ and _plugins_, decoupling optional capabilities and embodiment backends from the core
agent loop. Specifically, _skills_ inject reusable procedural guidance and domain conventions
into the agent context, _plugins_ package auxiliary callable tools together with their usage
instructions and session lifecycle hooks, and dedicated MCP servers connect diverse robot
embodiments or simulators behind a unified observation-and-control interface. Leveraging
this plugin mechanism, we integrate external tools at deployment to validate both the
modular extensibility of our harness and the general tool-use capability retained by the
post-trained model. To determine which auxiliary capabilities are most valuable to expose,
we first ablate key modules across representative existing harnesses, and then instantiate
the most impactful capability class as plug-and-play plugins within our framework.


We ablate key modules across two representative tool-augmented harnesses—RoboRSI [47] and uni-robot-agent [55]—on a shared 40-episode LIBERO
subset (Tables 7 and 8). Across both harnesses, 3D spatial localization grounded in sensor
and camera priors contributes substantially more than reusable skill libraries or standalone
2D perception: disabling depth and camera calibration causes the sharpest performance
collapse even when detectors, segmentation models, or skills remain active, whereas
retaining calibrated multiview triangulation without depth still preserves meaningful
localization utility. These results indicate that scene-prior-assisted 3D localization—via
RGB-D projection when depth is available, and calibrated multiview triangulation when
only RGB views are present—is the most valuable tool extension for bridging 2D perception
and 3D robot control. Motivated by this finding, we implement two plug-and-play
geometric localization plugins on our harness—covering both RGB-D and RGB-only
calibrated setups—while leaving target selection and motion decisions entirely to the policy:


**RGB-D grounding.** The RGB-D grounding plugin maps policy-selected image pixels in the
main or wrist view to metric 3D surface coordinates in the robot-base frame using aligned
depth and camera calibration. Following a two-step verify-then-confirm workflow, selecting
a pixel first returns an annotated image and an enlarged local crop for visual verification;
upon explicit confirmation, the plugin back-projects the depth measurement bound to that
specific observation, preventing confirmation against stale or updated views.


**RGB triangulation.** Building on calibrated multiview localization in uni-robot-agent [55],
the depth-free triangulation plugin estimates 3D surface points from cross-view correspondences between the main and wrist cameras. We structure correspondence selection as a


28

Table 7: Component ablations on
RoboRSI [47] (40 LIBERO episodes).
Disabled modules are removed in direct and
fallback calls; VLM pointing and primitive
tools remain active.


**Removed** **Success (%)** ∆ **(pp)**


None (reference) 12.5 Ref.


Depth + calibration 0.0 −12 _._ 5


Detector (OWLv2) 2.5 −10 _._ 0


Segmentation (SAM) 5.0 −7 _._ 5


Detector + segmentation 0.0 −12 _._ 5


Geometry + OWLv2 + SAM 0.0 −12 _._ 5



December 3, 2026


Table 8: Component ablations on uni-robotagent [55] (40 LIBERO episodes). Removing
depth retains multiview triangulation; also
removing calibration leaves only primitive
tools.


**Removed** **Success (%)** ∆ **(pp)**


None (reference) 15.0 Ref.
Depth 10.0 −5 _._ 0
Depth + calibration 2.5 −12 _._ 5
Segmentation (SAM) 7.5 −7 _._ 5
Reusable skill library 10.0 −5 _._ 0
Segmentation + skill library 7.5 −7 _._ 5
Geometry + SAM + skills 5.0 −10 _._ 0



two-stage epipolar-guided interaction: selecting a point in the main view projects an epipolar
search band onto the wrist view (accompanied by annotated local crops, with out-of-band
picks rejected prior to triangulation). Candidate 3D points are accepted only if they pass
parallax, positive-depth, and reprojection-consistency checks, while failed queries return
bounded corrective or viewpoint-adjustment hints.


Attaching either plugin zero-shot to a fixed Neso-27B checkpoint on RoboDojo without
retraining substantially boosts task success from 11.7% on raw RGB to 19.2% with RGB
triangulation and 31.7% with RGB-D grounding (Section 3, Table 4), confirming that targeted
geometric localization plugins serve as effective plug-and-play enhancers.


**C** **Implementation Details**


**C.1** **Training framework**


We build on slime [65], adapting its rollout and training interfaces to support multimodal
robot trajectories and progress-supervised policy optimization. A Ray-based resource
manager integrates simulation environments into the distributed pipeline by allocating
environment slots across inference nodes and coordinating their lifecycles. Each rollout executes in an independent worker process pairing an isolated agent session with a dedicated
simulator subprocess, preventing CPU-intensive multimodal processing from blocking a
shared event loop or stalling concurrent rollouts. Each environment further separates its
policy-facing MCP frontend (exposing observations and control primitives) from an internal
evaluation backend (computing task progress and training feedback), cleanly decoupling
agent interaction from reward computation. To balance inference workloads while preserving node locality and session affinity, a load-aware router combines session-based consistent
hashing with active in-flight request counts—tracking only active model-generation requests
and excluding episodes awaiting tool execution. Rollout generation and policy optimization
alternate synchronously on 32 NVIDIA H20 GPUs.


**C.2** **Task Progress Computation**


Following Section 2, the evaluation backend computes verifiable task progress _ps_ =
∑ _v_ ∈ _V wvcv,s_ ∈ [0 _,_ 1] from privileged simulator states (hidden from the policy) and sets
_ps_ = 1 upon verified task completion. On single-object pick-and-place branches, the four
stages—approaching, grasping, lifting, and placing—carry weights of 0 _._ 2, 0 _._ 2, 0 _._ 2, and 0 _._ 4;


29

December 3, 2026


for curriculum subtasks (e.g., picking or placement only), weights over the active subgraph
are renormalized to sum to 1. Each stage credit _cv,s_ ∈ [0 _,_ 1] is computed as follows:


_(1)_ _Approaching._ We measure the distance from the gripper reference point to an object
specific grasp region—for bowls, a circular ring along the wall positioned half a bowl height
below the fitted rim (zero default tolerance, with a fallback scale of six times the fitted
radius if initially within tolerance). This distance is normalized into a proximity score
relative to the geometric tolerance and initial separation, and combined with wrist-camera
target visibility and orientation alignment (15 [◦] tolerance, where applicable) in a normalized
3 ∶ 1 ∶ 1 ratio. Completion requires reaching the target region with valid visibility and
orientation, encouraging visually grounded pre-grasp alignment.


_(2)_ _Grasping._ Grasp establishment is evaluated continuously through simulator contact

checks, assigning a binary credit for valid contact. Requiring physical contact predicates
encourages grounded grasp acquisition rather than closing the gripper near the object.


_(3) Lifting._ We measure the object’s vertical displacement relative to its initial reference height.
A valid lift requires maintaining an active grasp, raising the object beyond _h_ lift = 0 _._ 05 m
(or a task-specific threshold), and breaking supporting contact with non-robot geometry to
distinguish true lifting from pushing. Completion grants a retained binary milestone credit
throughout subsequent transport and placement so that lowering the object does not erase
prior progress.


_(4) Placing._ We combine geometric alignment to the destination with task-specific contact

conditions—for bowl-on-plate placement, measuring horizontal and vertical offsets with
horizontal tolerance _ϵxy_ = 0 _._ 03 m and shaping scale _ℓ_ place = 0 _._ 15 m—and map this offset to
a smooth proximity score that doubles upon physical contact with the destination. Once the
grasped object leaves its initial support, credit is measured as net gain over the initial layout
so favorable starting configurations yield no unearned progress. Placement predicates are
evaluated continuously: an inaccurate or crooked placement lowers the proximity score, and
releasing while misaligned forfeits grasping credit without earning placement completion,
causing a net progress drop that discourages off-center release.


**C.3** **Reinforcement Learning Configurations**


We initialize the main policy from Qwen3.8-27B and collect multi-turn interactions through
the Codex-based harness (Appendix B) using RGB observations, proprioceptive feedback,
and interaction history, while keeping reward-evaluation simulator states hidden. Table 9
summarizes all rollout, decoding, optimization, reward, and curriculum hyperparameters,
and Table 10 lists the stage-specific schedule across Stages 1–3. The 27B policy is trained
with tensor, pipeline, and context parallelism of 4, 2, and 1 (four data-parallel replicas),
sequence parallelism, and full-layer activation recomputation; given 512 trajectories per
rollout batch and a global batch size of 128, each rollout batch performs four asymmetric
PPO-clipped updates with truncated importance weighting and no KL or entropy regularization. Loss supervision covers only policy-generated reasoning and tool-call tokens
(masking prompts, observations, tool responses, and compaction outputs), averaged per
trajectory and weighted equally across trajectories. From Stage 2 onward (including RL continuation), context compaction is disabled and rollouts terminate early after 20 consecutive
turns without a strict new maximum in task progress, receiving zero success reward while
retaining progress.


30

December 3, 2026


Table 9: Reinforcement learning rollout, decoding, optimization, reward, and curriculum
configurations for the 27B policy.



**Parameter** **Value**


**Rollout & Decoding**
Inference engines 8 (SGLang)
Tensor parallelism per engine 4
Concurrent requests per engine 32
Maximum concurrent environments 256
Task groups per rollout batch 64
Trajectories per group _K_ 8
Trajectories per rollout batch 512
Maximum response length 16,384 tokens
Reasoning-token budget 8,192 tokens
Reasoning effort medium
Sampling temperature 1.0
Top- _p_ 1.0
Top- _k_ filtering Disabled
**Curriculum**
Qualification threshold _τ_ 0.25
Unlock count _c_ unlock 2
Retirement count _c_ complete 5



**Parameter** **Value**


**Policy Optimization**
Global optimization batch size 128
Epochs per collected batch 1
Optimizer Adam
Learning rate 10 [−][6]

Learning-rate schedule Constant
Adam ( _β_ 1 _, β_ 2) (0 _._ 9 _,_ 0 _._ 98)
Weight decay / dropout 0 / 0
Lower clipping _ε_ low 0.2
Upper clipping _ε_ high 0.28
Importance-weight upper bound 2
KL and entropy coefficients 0
**Rewards & Advantages**
Success / failure reward 1 / 0
Progress coefficient _αp_ 0.5
Efficiency coefficient _αe_ 0.05
Efficiency reference budget _b_ 64 turns
Turn-return std. floor _σ_ min 0.01



Table 10: Stage-specific training configuration. All stages use the same context window,
while context compaction is enabled only in Stage 1.


**Parameter** **Stage 1** **Stage 2** **Stage 3**


Context window (tokens) 65,536 65,536 65,536
Compaction threshold (tokens) 57,344 - Maximum compactions per episode 2 0 0
Turn-level advantage weight _λ_ 1 1 0
Trajectory progress source Final Final Peak
Progress-stagnation limit (turns) Disabled 20 20
Training steps 30 20 82


Our RL training uses only the scenes and tasks from LIBERO-Spatial: we decompose the
curriculum into two subtasks—bowl grasping-and-lifting and placement—together with the
full task, and use rule-based generation to synthesize 500 initial states disjoint from the test
set for each subtask and the full task (1,500 training instances in total), verifying every state
via inverse kinematics (IK). During training, instances are sampled uniformly across eligible
curriculum nodes; each distinct sample qualifies once its group success rate strictly exceeds
_τ_ (≥ 3/8 successes), unlocking a parent when all immediate children reach _c_ unlock qualified
samples while keeping non-root children active until _c_ complete and sampling unlocked roots
with replacement.


**C.4** **Distillation Configurations**


Following the trajectory curation pipeline in Section 2, we distill Qwen3.5-4B on _D_ distill via
supervised next-token prediction restricted to assistant outputs (masking system prompts,
user messages, images, and tool responses under the chat template). Training uses BF16
precision, FlashAttention, full-layer activation recomputation, and a distributed optimizer,
with hyperparameters listed in Table 11. The distilled checkpoint then undergoes on-policy
RL continuation on the 500 full-task LIBERO-Spatial instances for 30 updates under Stage III
supervision using the same RL pipeline.


31

December 3, 2026



Table 11: Supervised distillation configuration.



**Parameter** **Value**


Retained trajectories ≈18k
Optimizer Adam
Learning rate 2 × 10 [−][6]

Learning-rate schedule Constant



**Parameter** **Value**


Global batch size 64
Microbatch size 1
Training epochs 2
Weight decay 0



**LEVEL 1 | Objects and placement goals** Move Destination



**L1-01** **Blue mug**


Blue mug to dinner plate.



**L1-02** **Deep coral dish**


Deep coral dish to dinner plate.



**L1-04** **Soup bowl**


Soup bowl to dinner plate.


**L2-04** **Soup bowl**


Soup bowl to ivory plate.


**L3-04** **Complete the tray**


Loose fork to the tray
missing a fork.



**L1-05** **Spoon**


Spoon to dinner plate.


**L2-05** **Spoon**


Spoon to ivory plate.


**L3-05** **Choose the largest fit**


Largest fitting bowl to
the square opening.



![](../images/source-p32-1.png)

![](../images/source-p32-2.png)

**LEVEL 2 | New scene layouts**



**L2-01** **Blue mug**


Blue mug to ivory plate.



**L2-02** **Deep coral dish**


Deep coral dish to ivory plate.



![](../images/source-p32-3.png)

![](../images/source-p32-4.png)

**LEVEL 3 | Goals requiring reasoning**



**L3-01** **Complete breakfast**


Loose mug to the unfinished
breakfast setting.



**L3-02** **Match the drying rack**


Loose spoon to the gap in
the incomplete rack.



**L1-03** **Fork**


Fork to dinner plate.


**L2-03** **Fork**


Fork to ivory plate.


**L3-03** **Serve the tea guest**


Cookie bowl to the placemat
with the teapot.



![](../images/source-p32-5.png)

![](../images/source-p32-6.png)

![](../images/source-p32-7.png)

![](../images/source-p32-8.png)

![](../images/source-p32-9.png)

![](../images/source-p32-10.png)

![](../images/source-p32-11.png)

![](../images/source-p32-12.png)

![](../images/source-p32-13.png)

![](../images/source-p32-14.png)

![](../images/source-p32-15.png)

Figure 10: **Overview of LIBERO-Enhance tasks.** Each panel shows the first of five fixed
initial states per task (15 tasks, 75 episodes total). Orange circles mark target manipulation
objects, dashed teal circles mark destination supports, and arrows indicate intended transfers
(explanatory overlays only, withheld from the policy). Levels 1 and 2 pair the same five
objects across existing LIBERO scenes (dinner-plate goals) and rearranged layouts (ivory
serving-plate goals); Level 3 requires resolving relational or geometric constraints from the
scene, evaluated via the designated object–support placement predicate.


**C.5** **Evaluation and Inference Settings**


We evaluate Neso on simulators using task instructions, RGB observations, and robot states
through a shared agent harness. Each episode starts from a predefined task-specific scene
configuration, with a budget of 200 robot actions for LIBERO and 250 for RoboDojo. We
use a sampling temperature of 1.0, top-p of 0.95, and top-k of 20. Each model response is
limited to 16,384 tokens, including a reasoning budget of 8,192 tokens. The context window
is set to 65,536 tokens, with automatic compaction triggered at 57,344 tokens.


**D** **Details of the LIBERO-Enhance Benchmark**


**Evaluation objective.** LIBERO-Enhance evaluates tabletop pick-and-place generalization
beyond familiar training distributions across three difficulty tiers (Figure 10): Level 1
introduces unseen target objects and placement goals in existing LIBERO scenes, Level 2


32

December 3, 2026


alters scene layouts while preserving the same objects, and Level 3 requires inferring the
target object, destination, or both from language and visual scene context.


 - _Level 1 (Unseen objects and goals):_ Five tasks placed in existing LIBERO tabletop scenes
using a blue mug, deep coral dish, fork, soup bowl, and spoon; instructions explicitly
name the target object and an existing dinner plate as the destination.


 - _Level 2 (New scene layouts):_ Five object-paired tasks using the same objects in rearranged
tabletops with an ivory serving plate and additional clutter, isolating robustness to
layout and target-plate shifts under matched grasp-and-place skills.


 - _Level 3 (Scene-grounded reasoning):_ Five tasks whose goals depend on visual relationships
or geometric constraints—completing an unfinished breakfast setting, matching symmetry across a drying rack, serving cookies to the guest who ordered tea, mirroring a
reference tray, and selecting the largest bowl that fits entirely inside a square opening.


**Dataset construction and validation.** The benchmark comprises 15 tasks with five fixed
initial states per task (75 episodes total, 25 per level), each pairing an English instruction with
scene assets and a simulator goal. We adjust the dimensions and collision geometry of the
forks, spoons, bowls, and deep coral dish to match the simulated gripper, and widen selected
tray and rack clearances accordingly. Candidate layouts are generated under fixed random
seeds by independently repositioning loose objects and supports (placemats, trays, racks)
subject to tabletop-boundary and clearance checks, while moving supported items together
with their supports to preserve relational cues; settled states are saved and shared across
all evaluations. Each saved state is validated by restoring the simulator, confirming the
goal is initially unsatisfied, and replaying a single-grasp-and-place reference sequence—all
75 states pass. At test time, the policy receives state, instruction and RGB observations
(reference actions and goal renderings are used solely for validation and illustration).


**Success criteria.** In Levels 1 and 2, success requires the target object to remain stably placed
on the designated plate for five consecutive steps. In Level 3, success is recorded on the
first step satisfying the designated object–support placement predicate: for the breakfast,
tea, and tray tasks, physical contact with the object reference point at or above the support
reference point and horizontal distance < 6 cm; for the drying-rack and bowl tasks, the
standard LIBERO placement predicate with a 3 cm horizontal threshold. Note that Level 3
evaluation scores this object–support placement relationship without separately enforcing
full-arrangement matching, upright orientation, or whole-rim containment.


**E** **More Representative Results**


We present four additional figures illustrating representative successful trajectories. The
first includes placing a wine bottle on a rack in LIBERO-PRO, placing a bowl on a plate
in LIBERO-Plus, and completing a breakfast setting in Kitchen75, as shown in Figure 11.
The second covers general pick-up, stack bowls, and slove equation in RoboDojo, as shown
in Figure 12. The third shows put bottles in dustbin, classify by language, and classify
objects in RoboDojo, as shown in Figure 13. The fourth presents real-world trajectories for
bowl stacking, orange placement into a container, and red pot lifting, as shown in Figure 14.
Each trajectory is illustrated with keyframes from the initial observation to task completion,
paired with selected excerpts of the model’s reasoning.


33

**TASK INPUT** ：Put the wine bottle on the rack








|1 Input & plan<br>“I need to move the robot to the<br>bottle, grab it, and place it on the<br>rack. The rack is the wooden<br>structure on the left.”|2 Correct the approach<br>“The bottle is roughly centered,<br>maybe slightly to the right. … Let me<br>move down and slightly forward:<br>[0.45, -0.01, 0.06].”|3 Grasp the bottle<br>“The gripper closed … the bottle is<br>visible inside the gripper.”|4 Lift the bottle<br>“The bottle is being held … Next, I<br>need to move to the rack. The rack is<br>the wooden structure on the left side<br>of the main image.”|
|---|---|---|---|
|**5 Recover clearance**<br>“The earlier movement might have<br>been blocked by a temporary<br>collision, or it could have been a path<br>issue. Anyway, I can move.”|**6 Find the rack slot**<br>“The bottle is being held pointing<br>downward … I need to lower it into<br>the slot between the slats.”|**7 Reposition above the rack**<br>“In the main view, I can see the bottle<br>being held above the rack area. …<br>Let me try moving toward the rack:<br>move to [0.2, -0.3, 0.2].”|**8 Success**<br>“The wine bottle has been placed on<br>the rack. … In the main image, the<br>green bottle is clearly visible within<br>the wooden rack area.”|



![](../images/source-p34-1.png)

![](../images/source-p34-2.png)

![](../images/source-p34-3.png)

![](../images/source-p34-4.png)

![](../images/source-p34-5.png)

![](../images/source-p34-6.png)

**TASK INPUT** ：Lift the darkcolored container located adjacent to the flat dish and position it on top of the flat dish








|1 Input & target<br>“The dark container … is to the right<br>of the plate in the image.”|2 Approach the bowl<br>“I'll move to [0.66, 0.27, 0.08].”|3 Grasp the bowl<br>“The gripper closed (gripper reading<br>0.00955 m — closed state). … First,<br>lift up: move to z=0.15.”|4 Lift and transport<br>“The container is being held … The<br>plate is to the right and slightly<br>forward. I need to move the container<br>to the plate's position.”|
|---|---|---|---|
|**5 Lower onto the plate**<br>“The container appears to be slightly<br>to the left of the plate's center. I'll<br>lower it a bit more and then open the<br>gripper to release it onto the plate.”|**6 Inspect the placement**<br>“The container has been released<br>and is now sitting on top of the plate<br>… the container seems to be slightly<br>offset from the plate's center”|**7 Recenter the bowl**<br>“The plate's center now appears to<br>be almost directly below the<br>container … I'll lower it down onto the<br>plate and release it.”|**8 Success**<br>“The container is on the plate.”|



![](../images/source-p34-7.png)

![](../images/source-p34-8.png)

![](../images/source-p34-9.png)

![](../images/source-p34-10.png)

![](../images/source-p34-11.png)

![](../images/source-p34-12.png)

**TASK INPUT** ：complete the unfinished breakfast setting so that it matches the other setting









December 3, 2026


|1 Input & comparison<br>“Setting A (main-left): spoon + cup.<br>Setting B (main-right): spoon only,<br>with a fork nearby on the table. … So<br>I need to add a cup to Setting B.”|2 Estimate the cup height<br>“It might be sitting on top of the<br>microwave, or it might be on the<br>table right next to it. … Let me try<br>moving to [0.4, -0.22, 0.3] and see.”|3 Reconsider the height<br>“In the main view, the cup is<br>displayed next to the microwave, not<br>on top of it. Let me reconsider.”|4 Align with the cup<br>“The cup is slightly below my current<br>position. I'll lower it a bit more and<br>then close the gripper.”|
|---|---|---|---|
|**5 Close and test the grasp**<br>“The gripper closed (gripper reading<br>0.052 m — closed state). … I need to<br>check whether I actually grabbed it.<br>Let me lift up and see.”|**6 Lift and transport**<br>“Yes, the cup has been picked up. …<br>I need to move to the unfinished<br>place setting … and place the cup to<br>match the other setting.”|**7 Match the layout**<br>“In the complete place setting, the<br>cup was positioned closer to the<br>robot than the spoon”|**8 Success**<br>“The cup is on the mat in front of the<br>spoon, matching the layout of the<br>other place setting.”|



![](../images/source-p34-13.png)

![](../images/source-p34-14.png)

![](../images/source-p34-15.png)

![](../images/source-p34-16.png)

![](../images/source-p34-17.png)

![](../images/source-p34-18.png)

![](../images/source-p34-19.png)

![](../images/source-p34-20.png)

![](../images/source-p34-21.png)

![](../images/source-p34-22.png)

![](../images/source-p34-23.png)

![](../images/source-p34-24.png)

Figure 11: Neso-27B trajectories, each one on LIBERO-PRO Goal, Plus, and Enhance.


34

**TASK INPUT** ：Pick up the toy by 10 cm.







December 3, 2026


|1 Identify the toy<br>“The figurine is near the bowl, on the<br>left side of the table. … In the head<br>view, it's roughly center-left.”|2 Approach the toy<br>“move forward (+Y) and probably<br>slightly left (-X), and descend.”|3 Orient for grasping<br>“The orientation isn't fully top-down<br>… Let me set the rotation to [0, 90,<br>90] and move forward + down.”|4 Correct the approach<br>“move backward (-Y) and probably<br>slightly left (-X), then descend.”|
|---|---|---|---|
|**5 Align above the toy**<br>“The toy's body is centered …<br>descend … slightly forward.”|**6 Close the gripper**<br>“The toy is right below/between the<br>fingers. Next I should close the<br>gripper to grasp it, then lift up.”|**7 Confirm the grasp**<br>“In the wrist view, the toy is being<br>held between the fingers. … Next, I'll<br>lift it up more than 10 cm.”|**8 Final lift**<br>“The toy has been lifted … The<br>gripper moved from z=0.7739 to<br>z=0.9231, a lift of about 15 cm, which<br>is more than the required 10 cm.”|



![](../images/source-p35-1.png)

![](../images/source-p35-2.png)

![](../images/source-p35-3.png)

![](../images/source-p35-4.png)

**TASK INPUT** ：Stack the three bowls together.








|1 Plan the stack<br>“There are 3 bowls on the table. …<br>move the left arm to the estimated<br>bowl position, look with the wrist<br>camera, adjust, then grab.”|2 Move the base bowl<br>“The bowl is being held. … Let's<br>move the bowl to the center.”|3 Retry the rim grasp<br>“I closed the gripper inside the bowl<br>without catching the rim.”|4 Complete two bowls<br>“In the head view, the two bowls are<br>stacked — the held bowl has been<br>released and is sitting on top of bowl<br>2. … The stack looks aligned.”|
|---|---|---|---|
|**5 Approach the third bowl**<br>“In the head view, the right gripper is<br>positioned right above bowl 3. … The<br>bowl's center appears to be about<br>2-3 cm to the left of the gripper.”|**6 Retreat from reach limit**<br>“The retreat was successful … The<br>bowl is still being held. Next I'll try<br>lifting. … move_by [0, 0, 0.04].”|**7 Align above the stack**<br>“almost directly above the stack. …<br>To be safe, lower in increments of<br>about 4 cm and check.”|**8 Final stack**<br>“the 3-bowl stack is shown placed in<br>the center of the table, looking<br>concentric and upright.”|



![](../images/source-p35-5.png)

![](../images/source-p35-6.png)

![](../images/source-p35-7.png)

![](../images/source-p35-8.png)

![](../images/source-p35-9.png)

![](../images/source-p35-10.png)

![](../images/source-p35-11.png)

![](../images/source-p35-12.png)

![](../images/source-p35-13.png)

![](../images/source-p35-14.png)

![](../images/source-p35-15.png)

![](../images/source-p35-16.png)

**TASK INPUT** ：Complete the equation by selecting the correct missing number or operator and placing it on the pad, then reset the robot arm.










|1 Select tile 3<br>“_ + 8 = 11 → _ = 3. … So I need to<br>place the "3" tile on the empty pad.”|2 Approach the tile<br>“The "3" is now right below the<br>gripper … I need to lower it a bit<br>more … then close the gripper.”|3 Recognize a missed grasp<br>“So the tile was never grasped in the<br>first place! … So the grasp failed —<br>the gripper closed on nothing”|4 Secure the tile<br>“The gripper closed to 0.044 m (not<br>fully closed — it's hitting the tile!). …<br>Next, lift it up and check.”|
|---|---|---|---|
|**5 Lift off the table**<br>“The lift succeeded! … In the head<br>view, the blue "3" is now being held<br>in the air by the left arm”|**6 Place on the empty pad**<br>“The tile "3" has been placed on the<br>empty pad. … 3 + 8 = 11.”|**7 Check the placement**<br>“So the second grasp failed. … The<br>tile is still on the pad”|**8 Final placement and reset**<br>“Placed it on the empty pad … Both<br>arms are within the reset tolerance”|



![](../images/source-p35-17.png)

![](../images/source-p35-18.png)

![](../images/source-p35-19.png)

![](../images/source-p35-20.png)

![](../images/source-p35-21.png)

![](../images/source-p35-22.png)

![](../images/source-p35-23.png)

![](../images/source-p35-24.png)

Figure 12: Complete manipulation trajectories from Neso-27B on General Pick-up, Stack
Bowls, and Solve Equation tasks in RoboDojo.


35

**TASK INPUT** ：Sort the objects by category into the three baskets.









December 3, 2026


|1 Plan the categories<br>“cars (2), plush (2), cameras (3). …<br>Three baskets: white, blue, red.”|2 Lift the first car<br>“the car has lifted off the table and is<br>being carried by the left arm. … Next,<br>move to the white basket”|3 Reassess the grasp<br>“two failed grasp attempts, which<br>suggests there's a spatial mismatch<br>… where the gripper actually closes.”|4 Place the second car<br>“The white basket already has the<br>red car in it. … Next step: place the<br>beige car into the white basket.”|
|---|---|---|---|
|**5 Carry the second plush**<br>“The left arm is holding plushie #2 …<br>I need to move to the blue basket.”|**6 Sort the cameras**<br>“The second camera has been<br>released into the red basket. Next is<br>the third camera — the center one at<br>[0.040, -0.113, ~0.78].”|**7 Align the last camera**<br>“The camera is just below the<br>gripper, centered, and maybe slightly<br>forward. … I'll lower it by dz=-0.03.”|**8 Final sorting and reset**<br>“The left arm is also at home. … All<br>objects have been sorted”|



![](../images/source-p36-1.png)

![](../images/source-p36-2.png)

![](../images/source-p36-3.png)

![](../images/source-p36-4.png)

![](../images/source-p36-5.png)

![](../images/source-p36-6.png)

![](../images/source-p36-7.png)

![](../images/source-p36-8.png)

**TASK INPUT** ：Put car objects into the left basket, wooden_toy objects into the middle basket, and watch objects into the right basket, then reset the robot arm.








|1 Read the basket mapping<br>“Let's measure the surface points to<br>get accurate coordinates.”|2 Approach the first car<br>“The car is centered between the<br>fingers. … Next, lower it down to the<br>car. Move to z=0.78.”|3 Lift the car<br>“The car has been grasped — in the<br>head view, the white car is visible<br>hanging below the raised left arm …<br>Next, move to the left basket.”|4 Retry with a gradual lift<br>“The gripper closed at 0.0381 m —<br>pinched the car … Next, lift it up and<br>check with a gradual motion.”|
|---|---|---|---|
|**5 Approach a wooden toy**<br>“Now I can see two wooden toys in<br>the left wrist view. … Let me try to<br>grasp the central one.”|**6 Lower into the blue basket**<br>“the toy is positioned above the blue<br>basket, roughly centered, perhaps<br>slightly toward the front.”|**7 Release into the red basket**<br>“the watch has been released inside<br>the red basket … Next, I need to find<br>watch 2, which is still on the table.”|**8 Final sorting and reset**<br>“Both arms have returned … All<br>objects have been sorted”|



![](../images/source-p36-9.png)

![](../images/source-p36-10.png)

![](../images/source-p36-11.png)

![](../images/source-p36-12.png)

![](../images/source-p36-13.png)

![](../images/source-p36-14.png)

**TASK INPUT** ：Pick up the bottles and throw them into the dustbin, using handover when needed.










|1 Plan the bottle transfers<br>“pick up each bottle and throw it into<br>the dustbin. … the dustbin might be<br>out of reach of one arm”|2 Locate the yellow bottle<br>“Yellow bottle is currently lying down:<br>center of body is approximately<br>[-0.2425, -0.146, 0.8135].”|3 Check the first drop<br>“The bottle appears to be inside the<br>bin! … the bottle is no longer visible<br>in the head view (it's inside the bin).”|4 Lift the pink bottle<br>“Grasp successful — in the head<br>view, the pink bottle is dangling<br>below the gripper, lifted off the table<br>… Next, transport it to the bin.”|
|---|---|---|---|
|**5 Prepare for handover**<br>“The bottle is now being held …<br>move toward the center”|**6 Detect a missed grasp**<br>“The left arm's gripper is closed and<br>empty. … So the grasp failed.”|**7 Lift the last bottle**<br>“The lift succeeded — the gripper<br>reading is still 0.0542 m (holding), …<br>the green bottle is clearly being held<br>up by the left arm.”|**8 Final bottle placement**<br>“All 4 bottles are inside the bin …<br>confirmed via the left_wrist image”|



![](../images/source-p36-15.png)

![](../images/source-p36-16.png)

![](../images/source-p36-17.png)

![](../images/source-p36-18.png)

![](../images/source-p36-19.png)

![](../images/source-p36-20.png)

![](../images/source-p36-21.png)

![](../images/source-p36-22.png)

![](../images/source-p36-23.png)

![](../images/source-p36-24.png)

Figure 13: Complete manipulation trajectories from Neso-27B w/ depth plugin on Classify
Objects, Classify by Language, and Put Bottles in Dustbin tasks in RoboDojo.


36

**TASK INPUT** ：Pick up the bowl on the left and stack it on the bowl on the right.









December 3, 2026


|1 Input & choose the bowl<br>“move the left arm toward the left<br>bowl in small steps and observe.”|2 Approach the rim<br>“I need to move forward a bit more<br>and downward to reach the rim.”|3 Retry with smaller steps<br>“The move wasn't applied … Let me<br>try smaller moves: first just<br>downward, or just forward.”|4 Align with the rim<br>“The gripper is open (0.6). Next, I'll<br>close the gripper and grab the rim.”|
|---|---|---|---|
|**5 Grasp the rim**<br>“the left arm is holding the bowl.<br>Next, I'll lift the bowl up off the table.”|**6 Lift and transport**<br>“The bowl is clearly off the table. …<br>move the bowl above the right bowl.”|**7 Align above the right bowl**<br>“The bowl being held is now almost<br>directly above the right bowl.”|**8 Lower into place**<br>“Move -y 0.05 and lower it by 0.1.”|



![](../images/source-p37-1.png)

![](../images/source-p37-2.png)

![](../images/source-p37-3.png)

![](../images/source-p37-4.png)

**TASK INPUT** ：Pick up the orange and place it in the container.






|1 Input & choose a container<br>“Both the basket and the bowl would<br>work. … Let's use the bowl.”|2 Approach the orange<br>“The gripper is open. The orange<br>appears to be slightly to the left of<br>the gripper center.”|3 Align the gripper<br>“I'll move [0.03, -0.02, -0.02].”|4 Grasp the orange<br>“the orange is visible between the<br>fingers. It looks like it's grasped.”|
|---|---|---|---|
|**5 Lift and transport**<br>“The orange is being held … I need<br>to move it to the bowl.”|**6 Simplify the movement**<br>“IK is failing … Let me try smaller,<br>single-axis moves.”|**7 Position above the bowl**<br>“I need to lower it into the bowl.”|**8 Lower into the bowl**<br>“The orange is now inside the bowl<br>… The gripper is still holding it.”|



![](../images/source-p37-5.png)

![](../images/source-p37-6.png)

![](../images/source-p37-7.png)

![](../images/source-p37-8.png)

![](../images/source-p37-9.png)

![](../images/source-p37-10.png)

![](../images/source-p37-11.png)

![](../images/source-p37-12.png)

![](../images/source-p37-13.png)

![](../images/source-p37-14.png)

![](../images/source-p37-15.png)

![](../images/source-p37-16.png)

**TASK INPUT** ：Grasp the red cooking pot … lift it at least 10 cm above its initial height. … Keep holding the pot steadily … do not release it.










|1 Input & choose the arm<br>“Let me move the right arm forward<br>and toward the center, then check.”|2 Approach the pot<br>“Move the right arm down by 0.1 m.”|3 Align around the pot<br>“the pot is between the fingers. …<br>Let me close the right gripper.”|4 Test the grasp<br>“It might be grasping the rim. … I'll lift<br>the right arm up by 0.1 m.”|
|---|---|---|---|
|**5 Lift the pot**<br>“The pot is now being held … The<br>task requires lifting the pot at least 10<br>cm above its initial height.”|**6 Check the lift**<br>“In the third-person view, the pot is<br>clearly lifted off the table and is being<br>held by the right gripper.”|**7 Keep the pot in view**<br>“I need to be careful not to lift it so<br>high that it goes out of the camera's<br>view or hits something.”|**8 Hold the pot steady**<br>“the pot is suspended well above the<br>table, held by the right gripper.”|



![](../images/source-p37-17.png)

![](../images/source-p37-18.png)

![](../images/source-p37-19.png)

![](../images/source-p37-20.png)

![](../images/source-p37-21.png)

![](../images/source-p37-22.png)

![](../images/source-p37-23.png)

![](../images/source-p37-24.png)

Figure 14: Complete manipulation trajectories from Neso-27B on Bowl Stacking, Orange
Placement into a Container, and Red Pot Lifting in real world.


37

