# 42,001), driven by both shorter per-turn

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
