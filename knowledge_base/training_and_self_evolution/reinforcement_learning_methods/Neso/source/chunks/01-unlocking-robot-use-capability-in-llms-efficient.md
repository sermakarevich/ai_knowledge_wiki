# **: Unlocking Robot-Use Capability** **in LLMs Efficiently via Reinforcement Learning**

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
