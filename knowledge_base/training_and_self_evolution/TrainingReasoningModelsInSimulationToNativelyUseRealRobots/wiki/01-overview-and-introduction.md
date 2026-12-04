> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Overview and Introduction: Robot-Use Agents Trained in Simulation
**In one sentence:** This paper trains a reasoning model (Qwen3.8-27B) with reinforcement learning entirely in simulation so it can observe, reason, and act directly on a real robot without a separate harness.
## Key points
- The robot-use agent (RUA) works like a computer-use agent: it observes the scene, reasons in a chain of thought, and outputs the next end-effector pose.
- Inputs are a task instruction (e.g. "Draw a simple line drawing of the attached picture …"), a robot description (dual-arm YAM and its workspace), and observations (camera frames plus arm state).
- Outputs are action end-effector poses such as `{"left_arm": {"x": 0.0, "y": 0.0, "z": 10.0, "roll": 0.0, "pitch": 0.0, "yaw": 0.0}, ..., "left_gripper": {"width": 0.0}, ...}`, executed via IK + controller.
- Training (called robot-use RL / RURL) happens entirely in simulation (Isaac Gym shown) with rollouts and rewards, then the same agent deploys on a real robot (observe → reason → act, sim to real).
- During RL, success on LIBERO (LIBERO-Goal, Spatial, Object + LIBERO-Long) rises from 1.6% to 74.4% over about 200 steps.
- The authors train Qwen3.8-27B in LIBERO and RoboDojo; code is at https://github.com/mit-han-lab/pear.
- Figure 1 previews results on LIBERO, instruction following (same scene, different task), robustness (trained on LIBERO only), transfer (unseen tasks, new robot, real world), and general capabilities (before vs after RL) — all without a harness.
---
## Title, authors and release
**Covers:** Title block, arXiv:2611.18562v1 [cs.RO] 13 Nov 2026

Paper title: Training Reasoning Models in Simulation to Natively Use Real Robots.

Authors listed in chunk: Jiaming Tang, Zhuoyang Zhang, Junxian Guo, Fangzhou Zhao, Yilong Zhao, Zekai Li, Xingyang Li, Yuyang Zhao, Song Bian, Zhijian Liu, Song Han (with affiliation markers 1–5, *, †, ‡ in source).

Code: https://github.com/mit-han-lab/pear

Simulators and open-weight models are shown as logos; the text states: "we train Qwen3.8-27B in LIBERO and RoboDojo."

## The robot-use agent loop (Figure 1, top)
**Covers:** Figure 1 top panel — Input → Output

| Input | Example from chunk |
|-------|--------------------|
| Task instruction | "Draw a simple line drawing of the attached picture …" |
| Robot description | dual-arm YAM and its workspace |
| Observation | camera frames, arm state |

| Output | Detail from chunk |
|--------|-------------------|
| Action end-effector pose | `{"left_arm": {"x": 0.0, "y": 0.0, "z": 10.0, "roll": 0.0, "pitch": 0.0, "yaw": 0.0}, ..., "left_gripper": {"width": 0.0}, ...}` |
| Execution | IK + controller |

Deployment loop on the real robot is labeled: observe → reason → act.

Verbatim caption sentence:

> "Figure 1. Overview of robot-use reinforcement learning (RURL). Like a computer-use agent, the robot-use agent (RUA) observes the scene, reasons in a chain of thought, and generates the next end-effector pose (top). It is trained with reinforcement learning entirely in simulation (left) and deployed on a real robot (right)."

## Training curve in simulation (Figure 1, left)
**Covers:** "Success on LIBERO during RL (%)" panel, 0–200 steps

- Suites named on the curve: LIBERO-Goal, Spatial, Object + LIBERO-Long.
- Start: 1.6%.
- End: 74.4%.
- Mechanism labels in the diagram: Isaac Gym, rollouts, reward, train; arrow "in / out" and "sim to real" toward "Robot-Use Agent" and "Real-world deployment".

## Results preview (Figure 1, bottom)
**Covers:** Figure 1 bottom panels (category labels only; exact bar-to-number mapping is garbled in this chunk)

Category labels present in the chunk:

- LIBERO: Frontier VLMs, by effort.
- Instruction following: Same scene, different task.
- Robustness: Both trained on LIBERO only (compares π0.5 vs Ours; numbers 96.9, 57.4, 74.4 appear in this region but the chunk does not cleanly attach each number to a bar, so they are not claimed here).
- Transfer: Tested where it was never trained (unseen tasks, new robot, real world; labels include LIBERO-Pro unseen, LIBERO-Plus unseen, LIBERO-Long unseen tasks, RoboDojo pickup new robot, real robot real world; numbers 62.1, 53.3, 60.0, 39.0, 39.9, 10.7, 0.4, 0.0 appear nearby but mapping is unclear in this chunk).
- General capabilities: Before and after RL (benchmarks listed: AIME, GPQA, IFBench, LiveCode, RealWorldQA, ERQA, MMMU, MMMU-Pro S, MMMU-Pro V; Base vs Ours).

Only number safely attached to a label in this chunk besides the training curve: the LIBERO panel shows values 74.4, 76.2, 80.6 next to grouped bars and 48.1, 49.3, 1.6, 0.75 nearby, but the chunk text is too fragmented to assign them to specific models, so they are recorded here as unassigned figure values, not claims.

**Covers:** Title/Figure 1 overview and introduction to robot-use agents (chunk 01-training-reasoning-models-in-simulation-to, 60 lines).
