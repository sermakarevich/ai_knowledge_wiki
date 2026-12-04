[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Abstract and Main Findings
**In one sentence:** An open-weight 27B reasoning model trained entirely in simulation with robot-use reinforcement learning and no demonstrations learns to natively operate real robots, jumping from 1.6% to 74.4% on LIBERO and from 0% to 60% on a real unseen dual-arm robot while staying robust to new tasks and keeping its general skills.
## Key points
- An open-weight 27B reasoning model is trained to use real robots natively through reinforcement learning, entirely in simulation and without demonstrations.
- Like a computer-use agent, the model observes the environment, reasons in a chain of thought, and generates the next end-effector pose without any harness.
- Training uses PEAR (Post-training Engine for Agentic Robotics) and robot-use reinforcement learning (RURL) at scale, mirroring how frontier models acquire computer use.
- On LIBERO, training raises success from 1.6% to 74.4%, approaching GPT-6 Astra and GPT-6.1 Sol at maximum reasoning effort.
- After training on LIBERO and RoboDojo in simulation, the model succeeds in 60% of trials on a real dual-arm robot, whereas the base model succeeds in none.
- Compared with π0.5, a vision-language-action model fine-tuned on demonstrations, the model is substantially more robust to task changes: on LIBERO-Pro with a new task in a familiar scene, π0.5 succeeds in 0.75% vs 57.4% for this model.
- The model retains general capabilities with no measurable degradation on nine reasoning, coding and vision benchmarks.
---
## Abstract claim
**Covers:** Abstract and main findings (LIBERO gains, robustness, sim-to-real).

> "We show that an open-weight 27B reasoning model can be trained to use real robots natively through reinforcement learning, entirely in simulation and without demonstrations."

| Claim | Exact number / detail from chunk |
|---|---|
| LIBERO gain | from 1.6% to 74.4% |
| Frontier comparison | approaching GPT-6 Astra and GPT-6.1 Sol at maximum reasoning effort |
| Real dual-arm robot (unseen, after LIBERO + RoboDojo sim training) | 60% trials succeed vs base model 0% |
| Robustness vs π0.5 on LIBERO-Pro, new task in familiar scene | π0.5: 0.75% vs ours: 57.4% |
| General capabilities | no measurable degradation on nine reasoning, coding and vision benchmarks |
| Generalization stated | transfer to an unseen robot, to the real world, and to novel instructions |

## Context: why this matters
**Covers:** Abstract and main findings (LIBERO gains, robustness, sim-to-real).

- Robot-use agents (RUAs) are a promising approach to general-purpose robot control.
- Strong performance so far only by frontier proprietary models such as GPT-6 Astra and Claude Fable 5.2, whereas open-weight models remain substantially less capable.
- Several works add a harness with skills and components such as segmentation model SAM 3 that turns motions into a small set of options; this helps open-weight models complete some tasks but may restrict action space and make other tasks infeasible.
- Computer-use agents are trained with RL on computer tasks, and the close resemblance suggests robot use could be learned the same way.

## How training works (from this chunk)
**Covers:** Abstract and main findings (LIBERO gains, robustness, sim-to-real).

- In each round the model observes camera images and robot state, reasons about the task, and outputs the next end-effector pose.
- Inverse kinematics converts the pose into joint targets, the robot controller executes the movement, then the model receives the next observation.
- Earlier rounds remain in context; each episode receives a binary reward for task completion.
- No perception tools, planners, or skill libraries are provided, so the model must localize objects, decide manipulations, and recognize failed actions itself.
- Because the model specifies poses and each robot's own inverse kinematics and controller execute them, the same interface applies in simulation and on a real robot.
- Training order in chunk: first LIBERO, then two tasks in RoboDojo.
- The checkpoint trained only on single-arm LIBERO tasks still succeeds in 23% of real dual-arm trials, supporting sim-based RL transferring to unseen real-world embodiments.
