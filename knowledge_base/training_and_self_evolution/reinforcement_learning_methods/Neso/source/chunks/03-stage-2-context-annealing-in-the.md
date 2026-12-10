# **Stage** **2:** **Context** **Annealing.** In the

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
