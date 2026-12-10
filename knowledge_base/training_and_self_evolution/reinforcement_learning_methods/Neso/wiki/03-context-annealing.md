[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Stage 2: Context Annealing
**In one sentence:** Stage 2 tightens the context budget while keeping full turn-level progress supervision and adds termination after 20 turns without progress gain (~50% efficiency gain), then Stage 3 keeps the short context while removing the turn-level term and rewarding peak progress, and Stages 4–5 distill 27B rollouts into ~18,000 SFT trajectories for a 4B model followed by RL on 500 LIBERO-Spatial instances, evaluated on LIBERO, LIBERO-Enhance, RoboDojo, and a real robot.
## Key points
- Stage 2 tightens the context budget while retaining full turn-level progress supervision, reducing attention computation and KV-cache overhead to accelerate rollout generation and policy updates.
- Dense supervision is kept through the context transition so the policy can rapidly adapt to reasoning and acting over a more compact interaction history.
- Progress-based early termination ends a rollout if its running maximum task progress fails to increase over 20 consecutive decision turns, improving training efficiency by approximately 50%.
- The early-termination rule remains active across all subsequent RL stages.
- Stage 3 maintains the short context budget, removes the turn-level advantage correction `A^turn_i,t`, and replaces final task progress with maximum progress across the trajectory in Eq. (1) while keeping the success reward.
- Stage 4 reuses successful 27B RL rollouts (more than 40k verified multi-turn completions) filtered to approximately 18,000 trajectories fitting within 64K tokens for supervised fine-tuning of Qwen3.5-4B.
- Stage 5 continues RL from the distilled checkpoint on 500 full-task LIBERO-Spatial instances to yield the final Neso-4B policy.
- Neso-27B reaches 70.6% and Neso-4B 71.6% on LIBERO-Spatial-Origin from near-zero bases, with Neso-27B losing only 2.8 and 2.4 points under Plus/Pro perturbations and reaching 64.0%/64.0%/36.0% on LIBERO-Enhance Levels 1–3.
---
## Stage 2: Context Annealing
**Covers:** Section 2.3 Stage 2 (p. 8)
> **Stage** **2:** **Context** **Annealing.** In the second stage, we tighten the context budget while retaining full turn-level progress supervision.
> A shorter context reduces attention computation and KV-cache overhead, accelerating both rollout generation and policy updates.
> Because this transition requires the policy to reason and act over a more compact interaction history, keeping dense supervision supplies strong learning signals for rapid adaptation.
> In addition, we introduce progress-based early termination.
> Prolonged stagnation indicates that the policy has entered an unproductive behavioral loop or a state from which recovery is difficult, making eventual completion unlikely.
> We therefore terminate a rollout if its running maximum task progress fails to increase over 20 consecutive decision turns.
> This mechanism avoids spending further compute and simulator time on unpromising trajectories, improving training efficiency by approximately 50%.
> The early-termination rule remains active across all subsequent RL stages.
## Stage 3: Refinement with Outcome Reward
**Covers:** Section 2.3 Stage 3 (pp. 8–9)
> **Stage** **3:** **Refinement** **with** **Outcome** **Reward.** Once the policy has acquired sufficient manipulation competence, we maintain the short context budget and remove the turn-level advantage correction _A_ [turn] _i,t_.
> [Although dense supervision facilitates early learning, retaining] it at this stage can encourage the policy to exploit imperfections in the proxy reward and converge to narrow reward-seeking behaviors.
> Removing this turn-level term eliminates such local incentives, giving the policy greater freedom to discover effective strategies beyond those favored by intermediate shaping.
> We also replace final task progress with the maximum progress achieved across the trajectory when computing the trajectory-level reward in Eq. (1).
> Peak progress captures the highest level of task advancement reached during execution, even when a subsequent mistake degrades the final state.
> It therefore offers a more informative measure of trajectory quality than the terminal state alone, while the success reward continues to distinguish completed tasks from partial achievements.
## Policy Transfer to a Smaller Model (Stages 4–5)
**Covers:** Section 2.4, Stage 4 Trajectory Distillation and Stage 5 Continued RL (p. 9)
> **Stage 4:** **Trajectory Distillation.** To train a compact policy for resource-constrained hardware, we reuse successful trajectories generated during the RL training of Neso-27B.
> This yields more than 40k multi-turn rollouts with verified task completion, each containing the visual observations, reasoning traces, tool calls, and execution feedback from the episode.
> We retain complete interaction histories that fit within 64K tokens and discard rollouts with state or formatting errors, context compression, or excessive regressions in task progress.
> We remove duplicates based on identical or near-identical initial states and favor trajectories with steady progress.
> For underrepresented scenes, we relax the intermediate quality filters while retaining the terminal success and length requirements.
> The resulting dataset _D_ distill contains approximately 18,000 trajectories used for supervised fine-tuning of Qwen3.5-4B.
> **Stage 5:** **Continued RL.** Starting from the distilled checkpoint, we continue training on 500 full-task LIBERO-Spatial instances.
> The model now generates its own trajectories in simulation and learns from the outcomes of its own actions to yield the final Neso-4B policy.
| Quantity | Value in chunk |
|---|---|
| Successful 27B rollouts reused | more than 40k multi-turn rollouts with verified task completion |
| Retained history limit | fit within 64K tokens |
| Distillation dataset _D_ distill | approximately 18,000 trajectories |
| Stage 5 RL pool | 500 full-task LIBERO-Spatial instances |
## Implementation details
**Covers:** Section 3.1 Training setup, Training data, Inference setup (p. 9)
> We initialize Neso-27B from Qwen3.8-27B [39] and post-train it with onpolicy reinforcement learning.
> The curriculum starts with grasping and placement subtasks and introduces full tasks once the policy meets the prerequisite success thresholds.
> We use turn-level progress supervision in the first two stages and a trajectory reward based on task completion and peak progress in the final stage.
> We initialize Neso-4B from Qwen3.54B [46], fine-tune it on successful 27B rollouts, and then continue with reinforcement learning.
> All RL experiments run on 32 NVIDIA H20 GPUs.
> We report H100-equivalent GPU-hours by multiplying H20 GPU-hours by the ratio of H20 to H100 theoretical peak TFLOPS under the same numerical precision.
> All robot post-training data come from simulation tasks derived from LIBERO-Spatial.
> The training pool for Neso-27B contains 1,500 task and initial-state pairs, evenly split among full tasks, picking, and placement.
> For Neso-4B, we retain approximately 18,000 successful trajectories during RL training of Neso-27B for supervised fine-tuning and use 500 full-task instances for subsequent reinforcement learning.
> Language-model policies receive the task instruction, RGB images, and robot state through a shared harness and issue end-effector translation, rotation, and gripper commands.
> The core Neso configuration uses no depth inputs, camera calibration, external perception models, or external action policies.
## Benchmarks, baselines, and real-robot setup
**Covers:** Section 3.1 Baselines, Benchmarks, Real-robot setup (pp. 9–10)
> We compare with proprietary language models (GPT-6 Astra), specialist visuomotor policies (_π_ 0 _._ 5 [36] and Fast-WAM [56]), and open-weight language models (Qwen3.5-4B [46], Qwen3.8-27B [39], and DeepSeek-V4.1-Flash [48]).
> We report task success rate (SR, %) across benchmarks and the official process reward (0–100) on RoboDojo.
> For in-domain evaluation, we use the Spatial subsets of LIBERO [22], LIBEROPlus [12], and LIBERO-PRO [63].
> These subsets cover the original Spatial tasks and their perturbed variants.
> Our out-of-distribution evaluation includes the Goal subsets of the same three benchmarks, LIBERO-Enhance, RoboDojo, and real-robot tasks.
> The Goal subsets introduce different task objectives, while LIBERO-Enhance varies the objects, placement targets, and scenes, and includes goals that require reasoning from visual cues and physical constraints.
> RoboDojo [8] tests transfer to Isaac Sim and expands the action space from single-arm control during training to dual-arm control on the ARX X5.
> We deploy our policies on an OpenArm robot with two 7-DoF arms and two-finger grippers.
> Observations comprise four RGB views (main, third-person, and two wrist views), measured end-effector poses, and gripper states.
> End-effector poses are defined at the robot flange and expressed in a common world frame.
> The gripper interface accepts only open and close, mapped internally to jaw-position targets.
## In-scenario performance (LIBERO)
**Covers:** Section 3.2 In-Scenario Performance, Table 1 (pp. 10–11)
![LIBERO success-rate table](images/source-p10-1.png)
> Table 1: **Success rate (%) on LIBERO.** Three Spatial subsets are used for in-domain (ID) evaluation, LIBERO-Goal and LIBERO-Enhance are used for out-of-distribution (OOD) evaluation.
> Since Neso is trained exclusively on LIBERO-Spatial, the three LIBERO-Spatial subsets serve as in-distribution (ID) evaluations, while LIBERO-Goal and LIBERO-Enhance assess out-ofdistribution (OOD) generalization across unseen objectives, scenes, and reasoning demands.
> On original LIBERO-Spatial tasks, our training pipeline drives a dramatic leap from the near-zero base models (Qwen3.8-27B and Qwen3.5-4B) to 70.6% for Neso-27B and 71.6% for Neso-4B within a controllable training budget.
> This places Neso clearly at the forefront among open-weight language models—far exceeding DeepSeek-V4.1-Flash (6.0%).
> Moreover, compared with frontier proprietary models such as GPT-6 Astra, Neso achieves approaching performance with tens of times fewer parameters.
> Although specialist visuomotor policies achieve high accuracy on the original LIBERO-Spatial tasks owing to extensive expert demonstrations, they degrade sharply under visual, spatial, and linguistic perturbations: _π_ 0 _._ 5 drops by 8.8 and 30.2 percentage points on LIBERO-Plus and LIBERO-PRO, while Fast-WAM falls by 25.3 and 49.9 points.
> In contrast, Neso-27B loses only 2.8 and 2.4 percentage points under perturbation.
> On LIBERO-PRO-Spatial, it matches _π_ 0 _._ 5 (68.0%) and outperforms Fast-WAM by 21.5 points.
> On LIBERO-Goal, Neso-27B transfers zero-shot to achieve 30.4%, 26.5%, and 24.4% on Origin, Plus, and Pro, respectively, retaining tight perturbation stability (a 3.9–6.0 point drop) and significantly outperforming the base model and DeepSeek-V4.1-Flash across all three splits.
> When all methods face genuinely unseen tasks and reasoning requirements on LIBERO-Enhance, specialist policies collapse ( _π_ 0 _._ 5: 28.0%, 32.0%, and 4.0%; Fast-WAM: 0.0% across all levels).
> In sharp contrast, without ever seeing these scenes or task definitions in training, Neso-27B reaches 64.0%, 64.0%, and 36.0% on Levels 1, 2, and 3—surpassing both DeepSeek-V4.1-Flash (48.0%, 48.0%, and 12.0%) at every level.
> Neso-4B exhibits a similar profile of perturbation robustness, task generalization, and reasoning ability.
> It matches Neso-27B on Spatial-Origin (71.6% vs. 70.6%), retains strong performance in other settings.
## Zero-shot evaluation on RoboDojo (Table 2)
**Covers:** Section 3.2 Table 2 (p. 11)
> Table 2: **Zero-shot** **evaluation** **on** **RoboDojo** **subsets.** SR denotes the success rate (%), and _Score_ is the process reward. Both Neso-4B and Neso-27B are evaluated zero-shot on RoboDojo.
| Model | Solve Equation SR / Score | General Pick-up SR / Score | Stack Bowls SR / Score | Average SR / Score |
|---|---|---|---|---|
| GPT-6 Astra | 40.0 / 40.0 | 84.0 / 84.0 | 62.0 / 66.5 | 62.0 / 63.5 |
| _π_ 0 _._ 5 | 0.0 / 0.0 | 0.0 / 0.0 | 0.0 / 0.0 | 0.0 / 0.0 |
| Fast-WAM | 0.0 / 0.0 | 0.0 / 0.0 | 0.0 / 0.0 | 0.0 / 0.0 |
| DeepSeek-V4.1-Flash | 0.0 / 0.0 | 30.0 / 30.0 | 0.0 / 3.0 | 10.0 / 11.0 |
| Qwen3.5-4B | 0.0 / 0.0 | 0.0 / 0.0 | 0.0 / 0.0 | 0.0 / 0.0 |
| Qwen3.8-27B | 0.0 / 0.0 | 26.7 / 26.7 | 0.0 / 1.1 | 8.9 / 9.3 |
| Neso-4B | 0.0 / 0.0 | 8.7 / 8.8 | 0.0 / 0.0 | 2.9 / 2.9 |
| Neso-27B | 11.3 / 11.3 | 60.0 / 60.8 | 4.0 / 5.7 | 25.1 / 25.9 |
**Covers:** chunk `03-stage-2-context-annealing-in-the` (Stage 2 context annealing through Stage 5 distillation/continued RL, Section 3.1 implementation/benchmarks/setup, Section 3.2 LIBERO and RoboDojo results, Tables 1–2, figure `source-p10-1.png`); task-input line `Pick up the orange and place it into the bowl containing the same kind of object` appears truncated in the chunk without an associated outcome and is not stated as a result.
