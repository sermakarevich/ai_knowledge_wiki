[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Unlocking Robot-Use Capability in LLMs Efficiently via Reinforcement Learning
**In one sentence:** Neso trains open-weight LLMs (27B and 4B) to directly control robots via efficient simulated RL — using progress-guided rewards, a tree-structured curriculum, and staged context annealing — reaching ~71% on LIBERO-Spatial from 0.2% and generalizing zero-shot across simulators, embodiments, and real robots.
## Key points
- Neso is a family of open-weight robot-use agents (RUA) with 4B and 27B variants for closed-loop manipulation that issue end-effector commands directly from task instructions, visual observations, and robot state.
- Neso-27B, built on Qwen3.8-27B, is trained through simulated interaction on LIBERO-Spatial tasks without expert demonstrations or external action policies.
- Neso-RL addresses reward sparsity with Progress-Guided Policy Optimization, which uses verifiable task progress as a dense reward to distinguish partial completion and assign credit to individual turns.
- Neso-RL accelerates exploration with Tree-Structured Curriculum Learning, which decomposes each task into a prerequisite-linked tree of subtasks and progressively unlocks parent tasks once the policy masters their children.
- Neso-RL reduces long-rollout cost with a Staged Annealing Strategy that tightens the context budget across stages and uses early stopping to terminate stalled episodes.
- Post-training raises LIBERO-Spatial success from 0.2% (base) to 70.6% (Neso-27B), while distilled-plus-RL Neso-4B reaches 71.6%; training cost is approximately 1,000 H100-equivalent GPU-hours.
- Neso-27B retains 67.8% and 68.2% on the Spatial subsets of LIBERO-Plus and LIBERO-PRO, achieves 60.0% zero-shot on RoboDojo general pick-up (dual-arm ARX-X5 in simulation), and succeeds in 12 of 40 trials across four unseen real-robot OpenARM tasks despite training only on a single-arm Franka in simulation.
- Neso-4B is trained from only 18K RL rollouts from Neso-27B; both Neso-4B and the Neso-18K dataset are open-sourced for local deployment.
---
## Abstract
**Covers:** Abstract (p. 1)

Neso is introduced as a family of open-weight robot-use agents with 4B and 27B variants for closed-loop robot manipulation. Both models issue end-effector commands directly from task instructions, visual observations, and robot state.

Training details from the abstract:

- Neso-27B is trained through simulated interaction on LIBERO-Spatial tasks, without expert demonstrations or external action policies.
- Neso-RL facilitates efficient RL via three mechanisms: a tree-structured curriculum to accelerate exploration on full tasks, verifiable task progress to address sparse rewards, and staged context annealing to reduce the cost of long rollouts.
- Successful RL rollouts of Neso-27B are distilled into Neso-4B and refined with RL to enable local deployment.

Reported results:

| Benchmark / setting | Model | Success rate |
|---|---|---|
| LIBERO-Spatial (base) | base model | 0.2% |
| LIBERO-Spatial (post-training) | Neso-27B | 70.6% |
| LIBERO-Spatial | Neso-4B | 71.6% |
| LIBERO-Plus Spatial subset | Neso-27B | 67.8% |
| LIBERO-PRO Spatial subset | Neso-27B | 68.2% |
| RoboDojo general-pickup (dual-arm ARX-X5 in sim, zero-shot) | Neso-27B | 60.0% |
| Four unseen real-robot tasks (OpenARM) | Neso-27B | 12 of 40 trials |

> "This study provides an efficient approach for robot-use agent training, showing promising potential for scaling and generalizing to demanding real-world tasks."

![Overview of Neso training and capabilities](images/source-p1-1.png)

*Figure 1: "Overview of Neso training and capabilities. Neso-RL unlocks LLMs' robotuse capabilities through simulated interaction, enabling Neso-4B/27B to generalize across environments and transfer to real-world robots."*
## 1 Introduction
**Covers:** §1 Introduction (pp. 3–4)

### Background paradigms

Vision-language-action (VLA) models trained on large-scale robot demonstrations have made substantial progress, but rely on costly data collection and struggle to generalize under distribution shifts.

Recent work explores using VLMs directly as robot policies: in this setting, an LLM reads the task, visual observations, robot feedback, and interaction history, and directly selects the next action. Other approaches:

- rely on learned skills,
- generate programs that call perception and control modules,
- use depth observations to construct 3D representations, or
- delegate action execution to external VLA policies.

Methods in the last category retain a hierarchical architecture in which a high-level model plans and a specialized low-level policy executes actions, leaving manipulation capability constrained by the underlying action policies.

Large closed-source models such as GPT-6 Astra have demonstrated the potential to directly select actions and complete real-world manipulation tasks through visual feedback, but their weights are unavailable, restricting robot-specific post-training and self-hosted deployment. RL in simulation is presented as a natural fit because it learns from rollouts of the model's own actions without costly teleoperation and has been shown to improve generalization.

Central question (verbatim):

> "How can LLMs efficiently acquire robot-use capabilities and generalize to real-world scenes?"

![Robot-control paradigms, panel 1](images/source-p4-1.png)
![Robot-control paradigms, panel 2](images/source-p4-2.png)
![Robot-control paradigms, panel 3](images/source-p4-3.png)
![Robot-control paradigms, panel 4](images/source-p4-4.png)

*Figure 2: "Overview of robot-control paradigms. Neso enables direct robot control (d) through an observe–reason–act loop: it observes the environment and robot state, reasons over episode context, and generates robot commands, using execution feedback to guide the next turn. Its agentic design also supports integration with other robot-control paradigms."*

### Two main RL challenges

To act as a robot policy, a general-purpose LLM must ground instructions in the scene, reason about spatial relationships, and use feedback to guide and correct its actions. Learning these capabilities with RL poses two challenges:

1. **Reward sparsity.** A rollout that lifts the object but fails to place it receives the same outcome reward as one that never grasps it, so a terminal-success-only reward provides little guidance on which failed attempts made progress.
2. **Long-horizon rollouts.** Each turn adds new images, reasoning tokens, and robot feedback to the interaction history, causing context to grow rapidly; stalled rollouts continue to consume memory and simulator time even when recovery is unlikely.

### Neso-RL solution and efficiency claim

Neso-RL equips a general-purpose LLM with robot-use capabilities through:

- **Progress-Guided Policy Optimization**, which uses verifiable task progress as a dense reward to distinguish partial completion and assign credit to individual turns, bootstrapping early learning;
- **Tree-Structured Curriculum Learning**, which decomposes each task into a prerequisite-linked tree of subtasks and progressively unlocks parent tasks once the policy masters their children, facilitating exploration on full tasks;
- **Staged Annealing Strategy**, which tightens the context budget across stages and uses early stopping to terminate stalled episodes, mitigating long-horizon rollout cost.

Together these enable Neso-27B to learn generalizable manipulation policies through efficient RL. Successful trajectories generated during RL are reused at no extra data cost to train the compact Neso-4B for on-device deployment.

Built on Qwen3.8-27B, Neso-27B achieves 70.6% on LIBERO-Spatial (up from 0.2%) with approximately 1,000 H100-equivalent GPU-hours of RL post-training, retains 67.8% and 68.2% on the Spatial subsets of LIBERO-Plus and LIBERO-PRO, reaches 60.0% zero-shot on RoboDojo General Pick-up through a dual-arm interface, succeeds in 12 of 40 trials on a physical robot, and is matched on LIBERO-Spatial by Neso-4B at 71.6%.

Contributions (verbatim, threefold):

- "We release **Neso-27B**, a robot-use agent trained for direct robot control without expert demonstrations or agent trajectories distilled from larger models. Neso-27B is robust to various task perturbations and enables **zero-shot** generalization across unseen environments, tasks, and even embodiments."
- "We introduce **Neso-RL**, an efficient RL training pipeline to address the issues of reward sparsity and compute efficiency. With Neso-RL, our training reaches the same level of success rate and progress reward with only 1,000 H100-equivalent GPU-hours–far less than those required by standard GRPO [42] and DAPO [54]."
- "We build **Neso-4B**, a competitive 4B model trained with minimal effort using only 18K RL rollouts from Neso-27B. We open-source Neso-4B as well as the Neso-18K dataset to advance the progress of local robot-use agent."

### Lead-in to §2 Neso-RL

Robotic manipulation is formulated as a multi-turn decision process: given a task instruction *x* and the interaction history, an LLM policy *πθ* reasons about its next action and issues tool calls for perception or control. The resulting observations and execution feedback update the history on which the next decision is based.
