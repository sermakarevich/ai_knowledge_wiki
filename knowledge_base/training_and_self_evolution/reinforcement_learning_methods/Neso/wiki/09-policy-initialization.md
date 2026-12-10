> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Main-Policy Initialization and Training Setup
**In one sentence:** The 27B main policy is initialized from Qwen3.8-27B and trained with staged RL, distillation, and LIBERO-Spatial/LIBERO-Enhance curricula under the exact rollout, optimization, reward, evaluation, and benchmark settings in Tables 9–11.
## Key points
- The main policy is initialized from Qwen3.8-27B and collects multi-turn interactions through the Codex-based harness using RGB observations, proprioceptive feedback, and interaction history, while reward-evaluation simulator states are kept hidden.
- The 27B policy uses tensor, pipeline, and context parallelism of 4, 2, and 1 (four data-parallel replicas), sequence parallelism, and full-layer activation recomputation, with 512 trajectories per rollout batch and global batch size 128 yielding four asymmetric PPO-clipped updates per rollout batch with truncated importance weighting and no KL or entropy regularization.
- Loss supervision covers only policy-generated reasoning and tool-call tokens (masking prompts, observations, tool responses, and compaction outputs), averaged per trajectory and weighted equally across trajectories.
- From Stage 2 onward (including RL continuation), context compaction is disabled and rollouts terminate early after 20 consecutive turns without a strict new maximum in task progress, receiving zero success reward while retaining progress.
- RL training uses only LIBERO-Spatial scenes/tasks decomposed into bowl grasping-and-lifting, placement, and the full task, with 500 rule-based, IK-verified initial states per node (1,500 total, disjoint from test) and qualification/unlock/retirement controlled by τ = 0.25, c_unlock = 2, and c_complete = 5.
- Distillation trains Qwen3.5-4B on ≈18k retained trajectories in D_distill via supervised next-token prediction restricted to assistant outputs, then continues with 30 on-policy RL updates on the 500 full-task LIBERO-Spatial instances under Stage III supervision.
- Evaluation uses task instructions, RGB observations, and robot states through a shared agent harness with 200 actions per LIBERO episode, 250 per RoboDojo episode, sampling temperature 1.0 / top-p 0.95 / top-k 20, 16,384-token response limit including 8,192 reasoning tokens, and 65,536-token context with compaction at 57,344 tokens.
- LIBERO-Enhance comprises 15 tasks with five fixed initial states each (75 episodes total, 25 per level) across unseen objects/goals (Level 1), new layouts (Level 2), and scene-grounded reasoning (Level 3), with Level 1/2 success requiring stable placement for five consecutive steps and Level 3 using object–support predicates with 6 cm or 3 cm horizontal thresholds.
---
## Main policy initialization and rollout harness
**Covers:** pp. 30–33, main-policy setup preceding Table 9

We initialize the main policy from Qwen3.8-27B and collect multi-turn interactions through the Codex-based harness (Appendix B) using RGB observations, proprioceptive feedback, and interaction history, while keeping reward-evaluation simulator states hidden.

Training parallelism and updates:

- Tensor, pipeline, and context parallelism of 4, 2, and 1 (four data-parallel replicas), plus sequence parallelism and full-layer activation recomputation.
- 512 trajectories per rollout batch and global batch size 128, so each rollout batch performs four asymmetric PPO-clipped updates with truncated importance weighting and no KL or entropy regularization.
- Loss supervision covers only policy-generated reasoning and tool-call tokens (masking prompts, observations, tool responses, and compaction outputs), averaged per trajectory and weighted equally across trajectories.
- From Stage 2 onward (including RL continuation), context compaction is disabled and rollouts terminate early after 20 consecutive turns without a strict new maximum in task progress, receiving zero success reward while retaining progress.

## RL rollout, optimization, reward, and curriculum hyperparameters (Table 9)
**Covers:** p. 30, Table 9

Verbatim table title in chunk:

> Table 9: Reinforcement learning rollout, decoding, optimization, reward, and curriculum configurations for the 27B policy.

| Parameter | Value |
|---|---|
| **Rollout & Decoding** |  |
| Inference engines | 8 (SGLang) |
| Tensor parallelism per engine | 4 |
| Concurrent requests per engine | 32 |
| Maximum concurrent environments | 256 |
| Task groups per rollout batch | 64 |
| Trajectories per group _K_ | 8 |
| Trajectories per rollout batch | 512 |
| Maximum response length | 16,384 tokens |
| Reasoning-token budget | 8,192 tokens |
| Reasoning effort | medium |
| Sampling temperature | 1.0 |
| Top-_p_ | 1.0 |
| Top-_k_ filtering | Disabled |
| **Curriculum** |  |
| Qualification threshold _τ_ | 0.25 |
| Unlock count _c_ unlock | 2 |
| Retirement count _c_ complete | 5 |
| **Policy Optimization** |  |
| Global optimization batch size | 128 |
| Epochs per collected batch | 1 |
| Optimizer | Adam |
| Learning rate | 10⁻⁶ |
| Learning-rate schedule | Constant |
| Adam (_β_1, _β_2) | (0.9, 0.98) |
| Weight decay / dropout | 0 / 0 |
| Lower clipping _ε_ low | 0.2 |
| Upper clipping _ε_ high | 0.28 |
| Importance-weight upper bound | 2 |
| KL and entropy coefficients | 0 |
| **Rewards & Advantages** |  |
| Success / failure reward | 1 / 0 |
| Progress coefficient _αp_ | 0.5 |
| Efficiency coefficient _αe_ | 0.05 |
| Efficiency reference budget _b_ | 64 turns |
| Turn-return std. floor _σ_ min | 0.01 |

## Stage-specific schedule (Table 10)
**Covers:** p. 30, Table 10

Verbatim table title in chunk:

> Table 10: Stage-specific training configuration. All stages use the same context window, while context compaction is enabled only in Stage 1.

| Parameter | Stage 1 | Stage 2 | Stage 3 |
|---|---:|---:|---:|
| Context window (tokens) | 65,536 | 65,536 | 65,536 |
| Compaction threshold (tokens) | 57,344 | - | - |
| Maximum compactions per episode | 2 | 0 | 0 |
| Turn-level advantage weight _λ_ | 1 | 1 | 0 |
| Trajectory progress source | Final | Final | Peak |
| Progress-stagnation limit (turns) | Disabled | 20 | 20 |
| Training steps | 30 | 20 | 82 |

## Training curriculum: LIBERO-Spatial instances and sampling
**Covers:** pp. 30–31, RL training instances and curriculum sampling

- Uses only the scenes and tasks from LIBERO-Spatial.
- Decomposes the curriculum into two subtasks — bowl grasping-and-lifting and placement — together with the full task.
- Uses rule-based generation to synthesize 500 initial states disjoint from the test set for each subtask and the full task (1,500 training instances in total), verifying every state via inverse kinematics (IK).
- During training, instances are sampled uniformly across eligible curriculum nodes.
- Each distinct sample qualifies once its group success rate strictly exceeds _τ_ (≥ 3/8 successes).
- Unlocks a parent when all immediate children reach _c_ unlock qualified samples while keeping non-root children active until _c_ complete and sampling unlocked roots with replacement.

## Distillation configurations (C.4, Table 11)
**Covers:** p. 31, Section C.4 Distillation Configurations

Following the trajectory curation pipeline in Section 2, Qwen3.5-4B is distilled on _D_ distill via supervised next-token prediction restricted to assistant outputs (masking system prompts, user messages, images, and tool responses under the chat template).

Training uses BF16 precision, FlashAttention, full-layer activation recomputation, and a distributed optimizer, with hyperparameters in Table 11. The distilled checkpoint then undergoes on-policy RL continuation on the 500 full-task LIBERO-Spatial instances for 30 updates under Stage III supervision using the same RL pipeline.

Verbatim table title in chunk:

> Table 11: Supervised distillation configuration.

| Parameter | Value |
|---|---|
| Retained trajectories | ≈18k |
| Optimizer | Adam |
| Learning rate | 2 × 10⁻⁶ |
| Learning-rate schedule | Constant |
| Global batch size | 64 |
| Microbatch size | 1 |
| Training epochs | 2 |
| Weight decay | 0 |

## LIBERO-Enhance task overview (Figure 10)
**Covers:** p. 32, LEVEL 1–3 task list and Figure 10 caption

Chunk lists these task/goal pairs:

- LEVEL 1 | Objects and placement goals: L1-01 Blue mug to dinner plate; L1-02 Deep coral dish to dinner plate; L1-04 Soup bowl to dinner plate; L2-04 Soup bowl to ivory plate; L3-04 Complete the tray (loose fork to tray missing a fork); L1-05 Spoon to dinner plate; L2-05 Spoon to ivory plate; L3-05 Choose the largest fit (largest fitting bowl to square opening).
- LEVEL 2 | New scene layouts: L2-01 Blue mug to ivory plate; L2-02 Deep coral dish to ivory plate.
- LEVEL 3 | Goals requiring reasoning: L3-01 Complete breakfast (loose mug to unfinished breakfast setting); L3-02 Match the drying rack (loose spoon to gap in incomplete rack); L1-03 Fork to dinner plate; L2-03 Fork to ivory plate; L3-03 Serve the tea guest (cookie bowl to placemat with teapot).

Verbatim Figure 10 caption in chunk:

> Figure 10: **Overview of LIBERO-Enhance tasks.** Each panel shows the first of five fixed initial states per task (15 tasks, 75 episodes total). Orange circles mark target manipulation objects, dashed teal circles mark destination supports, and arrows indicate intended transfers (explanatory overlays only, withheld from the policy). Levels 1 and 2 pair the same five objects across existing LIBERO scenes (dinner-plate goals) and rearranged layouts (ivory serving-plate goals); Level 3 requires resolving relational or geometric constraints from the scene, evaluated via the designated object–support placement predicate.

Example panels referenced by the chunk (first Level 1 dinner-plate panel and first Level 2 rearranged-layout panel):

![Level 1 example panel](images/source-p32-1.png)

![Level 2 example panel](images/source-p32-3.png)

Example Level 3 scene-grounded-reasoning panel referenced by the chunk:

![Level 3 example panel](images/source-p32-5.png)

The chunk references fifteen panels in total (`source-p32-1.png` through `source-p32-15.png`); the three panels above are shown as representatives and the remainder are not embedded to avoid redundancy.

## Evaluation and inference settings (C.5)
**Covers:** p. 32, Section C.5 Evaluation and Inference Settings

- Neso is evaluated on simulators using task instructions, RGB observations, and robot states through a shared agent harness.
- Each episode starts from a predefined task-specific scene configuration, with a budget of 200 robot actions for LIBERO and 250 for RoboDojo.
- Sampling temperature 1.0, top-p 0.95, and top-k 20.
- Each model response is limited to 16,384 tokens, including a reasoning budget of 8,192 tokens.
- Context window is 65,536 tokens, with automatic compaction triggered at 57,344 tokens.

## LIBERO-Enhance benchmark details (D)
**Covers:** pp. 32–33, Section D Details of the LIBERO-Enhance Benchmark

Evaluation objective: LIBERO-Enhance evaluates tabletop pick-and-place generalization beyond familiar training distributions across three difficulty tiers (Figure 10):

- Level 1 (Unseen objects and goals): five tasks in existing LIBERO tabletop scenes using blue mug, deep coral dish, fork, soup bowl, and spoon; instructions explicitly name the target object and an existing dinner plate as destination.
- Level 2 (New scene layouts): five object-paired tasks using the same objects in rearranged tabletops with an ivory serving plate and additional clutter, isolating robustness to layout and target-plate shifts under matched grasp-and-place skills.
- Level 3 (Scene-grounded reasoning): five tasks whose goals depend on visual relationships or geometric constraints — completing an unfinished breakfast setting, matching symmetry across a drying rack, serving cookies to the guest who ordered tea, mirroring a reference tray, and selecting the largest bowl that fits entirely inside a square opening.

Dataset construction and validation:

- 15 tasks with five fixed initial states per task (75 episodes total, 25 per level), each pairing an English instruction with scene assets and a simulator goal.
- Dimensions and collision geometry of forks, spoons, bowls, and deep coral dish adjusted to match the simulated gripper; selected tray and rack clearances widened accordingly.
- Candidate layouts generated under fixed random seeds by independently repositioning loose objects and supports (placemats, trays, racks) subject to tabletop-boundary and clearance checks, while moving supported items together with their supports to preserve relational cues; settled states saved and shared across all evaluations.
- Each saved state validated by restoring the simulator, confirming the goal is initially unsatisfied, and replaying a single-grasp-and-place reference sequence — all 75 states pass.
- At test time, the policy receives state, instruction and RGB observations (reference actions and goal renderings used solely for validation and illustration).

Success criteria:

- Levels 1 and 2: target object must remain stably placed on the designated plate for five consecutive steps.
- Level 3: success recorded on the first step satisfying the designated object–support placement predicate: for breakfast, tea, and tray tasks, physical contact with the object reference point at or above the support reference point and horizontal distance < 6 cm; for drying-rack and bowl tasks, the standard LIBERO placement predicate with a 3 cm horizontal threshold.
- Level 3 evaluation scores this object–support placement relationship without separately enforcing full-arrangement matching, upright orientation, or whole-rim containment.

## More representative results (E)
**Covers:** p. 33, Section E More Representative Results

Four additional figures illustrate representative successful trajectories:

- First: placing a wine bottle on a rack in LIBERO-PRO, placing a bowl on a plate in LIBERO-Plus, and completing a breakfast setting in Kitchen75 (Figure 11).
- Second: general pick-up, stack bowls, and solve equation in RoboDojo (Figure 12).
- Third: put bottles in dustbin, classify by language, and classify objects in RoboDojo (Figure 13).
- Fourth: real-world trajectories for bowl stacking, orange placement into a container, and red pot lifting (Figure 14).
- Each trajectory is illustrated with keyframes from initial observation to task completion, paired with selected excerpts of the model’s reasoning.
- The chunk ends mid-example at `**TASK INPUT** ：Put the wine bottle on the rack`; no further trajectory content for this chunk is present.
