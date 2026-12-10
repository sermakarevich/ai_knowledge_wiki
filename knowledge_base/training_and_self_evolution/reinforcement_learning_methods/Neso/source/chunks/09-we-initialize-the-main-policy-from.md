# We initialize the main policy from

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
