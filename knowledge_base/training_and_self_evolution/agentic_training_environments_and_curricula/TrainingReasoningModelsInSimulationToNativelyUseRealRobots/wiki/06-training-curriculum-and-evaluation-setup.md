[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Training Curriculum and Evaluation Setup
**In one sentence:** The final Qwen3.8-27B-PEAR checkpoint (labeled Ours, with an intermediate Ours LIBERO only) is evaluated on LIBERO, LIBERO-Plus, LIBERO-Pro, RoboDojo, RoboLab-120 and a real dual-arm YAM against frontier VLMs and pi0.5, and RL on LIBERO raises it from ~1.6% to 74.4%.
## Key points
- The last checkpoint is the final model, Qwen3.8-27B-PEAR, deployed on the real robot and labeled Ours, with Ours (LIBERO only) used in figures and tables.
- LIBERO evaluation is success rate over 2,000 episodes (50 for each of 40 tasks); LIBERO-Plus uses 10,030 episodes across seven perturbation dimensions; LIBERO-Pro uses four perturbation types at 2,000 episodes each.
- RoboDojo evaluates general pickup and align blocks with 163 to 200 episodes per task with 95% Wilson intervals, and its Figure 6 training reports 78.8, 73.0, 71.2, 39.9, 24.3, 17.0, 13.0, 10.7 with gains +31.3 and +61.8.
- RoboLab-120 comprises 120 tabletop tasks at three difficulty levels on a single-arm Franka with Robotiq gripper, run as ten episodes per task (1,200 total) with the mean of two runs for the final model.
- Real-robot YAM trials run 30 trials per model with a 25-round and 32k-tokens-per-round failure cutoff, where invalid actions that inverse kinematics cannot solve trigger a retry that also counts as a round.
- Baselines use the same protocol for GPT-6.1 Sol and GPT-6 Astra at medium and max effort, while pi0.5 results are taken from reported checkpoints, including a different DROID-trained pi0.5 checkpoint on RoboLab-120.
- RL on LIBERO Goal, Spatial and Object rises from about 2% base success to about 70% within 148 steps, transfers to 39.0% on unseen LIBERO-Long (from 0.4%), and reaches 74.4% by step 225, approaching GPT-6 Astra at 80.6% and GPT-6.1 Sol at 76.2% max effort.
---
## Model labels
**Covers:** checkpoint labeling (Ours vs Ours LIBERO only)

> "The last checkpoint is the final model, Qwen3.8-27B-PEAR, which we deploy on the real robot and label Ours."

- `Ours` = final model checkpoint Qwen3.8-27B-PEAR, deployed on real robot.
- `Ours (LIBERO only)` = intermediate label used in figures and tables.

## Evaluation protocol
**Covers:** LIBERO / LIBERO-Plus / LIBERO-Pro / RoboDojo / RoboLab-120 / real YAM

| Benchmark | Episodes / setup | Perturbations / details |
|---|---|---|
| LIBERO (Liu et al., 2023) | 2,000 evaluation episodes (50 for each of 40 tasks) | success rate |
| LIBERO-Plus (Fei et al., 2026) | 10,030 episodes for our model | seven dimensions: camera, lighting, background, sensor noise, instruction wording, layout and the robot's initial state |
| LIBERO-Pro (Zhou et al., 2025) | four types, 2,000 episodes each for our model | different task in same scene, swapped object positions, reworded instruction and restyled objects |
| RoboDojo (Chen et al., 2026) | general pickup and align blocks with 163 to 200 episodes per task | report 95% Wilson intervals |
| RoboLab-120 (Yang et al., 2026b) | 120 tabletop tasks at three levels of difficulty, single-arm Franka with Robotiq gripper; ten episodes per task (1,200 total) | report mean of two evaluation runs for final model |
| Real dual-arm YAM | 30 trials per model: two in each of five scenes plus two for each of ten objects | scene instruction: "Use the set square to push the three blocks into a straight, aligned row, then release the set square and reset the robot arm"; object instruction: "Pick up the <object> by 10 cm." |

Failure and execution rules on YAM:

- "A trial fails if it takes more than 25 rounds or if the model reasons for more than 32k tokens in a single round."
- "When the model outputs an invalid action that inverse kinematics cannot solve, it retries, and the retry also counts as a round."
- "Unless stated otherwise, our models run at xhigh effort."

## Baselines
**Covers:** frontier VLMs, pi0.5 sources, RoboLab-120 leaderboard policies

- "Frontier vision-language models use the same protocol as our model (Section 3.1): GPT-6.1 Sol (OpenAI, 2026a) and GPT-6 Astra (OpenAI, 2026b) at the medium and max effort settings."
- "Effort is each model's own setting for how long it reasons."
- "π0.5 (Black et al., 2025a) is a VLA supervised fine-tuned on demonstrations of every LIBERO task."
- "We do not evaluate π0.5 ourselves and use results reported for its released checkpoint."
- pi0.5 LIBERO sources in chunk: LIBERO results from the openpi repository (Physical Intelligence, 2025), LIBERO-Plus result from Yan et al. (2026), LIBERO-Pro results are per-suite results of Zhou et al. (2025) averaged over four suites.
- "On RoboLab-120, we compare with four generalist robot policies from the RoboLab leaderboard (NVIDIA, 2026c): Cosmos3-Nano-Policy (NVIDIA, 2026a), π0.5, DreamZero (Ye et al., 2026) and GR00T N1.6 (NVIDIA GEAR Team, 2025)."
- "All four are checkpoints trained on the real-robot dataset DROID (Khazatsky et al., 2024) and evaluated by the RoboLab organizers, so this π0.5 is a different checkpoint from the LIBERO one above."

## 4.1 Learning robot use on LIBERO
**Covers:** Section 4.1 RL curve, transfer to LIBERO-Long, comparison to frontier models

- "RL improves the policy from a near-zero start. On Goal, Spatial and Object, the base model succeeds in about 2% of rollouts, so almost every rollout ends with no reward."
- "The training success rate on these three suites still rises to about 70% within 148 steps (Figure 3a)."
- "At step 148, before it is trained on LIBERO-Long, the model solves 39.0% of it, up from 0.4% for the base model (Figure 5a)."
- "Its success rate on LIBERO as a whole is 64.0% at this point, and we return to this transfer in Section 4.3."
- "Training on all four suites from step 149 then raises the success rate to 69.5% at step 184 and to 74.4% at step 225, each about 5 points above the last."
- "At 74.4%, our model approaches GPT-6 Astra (80.6%; OpenAI, 2026b) and GPT-6.1 Sol (76.2%; OpenAI, 2026a) at max effort and exceeds both at medium effort (49.3% and 48.1%; Figure 3b)."
- "These results show that a base model with a low initial success rate can be trained to a high success rate with RL alone, from 1.6% to 74.4% in this case."

## Figure 6 RoboDojo training curve (as captured in chunk)
**Covers:** Figure 6a-6b caption and plotted values

Caption in chunk:

> "Figure 6. Training curve on RoboDojo subset and success rate before and after RL. The final model continues from the LIBERO-only model with RURL on two RoboDojo tasks, entirely in simulation. (a) Success rate of training rollouts per RL step (thin line) and smoothed (thick line). (b) Success rate on the two tasks before and after this training; error bars are 95% Wilson intervals."

Values visible in chunk text for Figure 6b panels general pickup / align blocks: 24.3, 73.0, 78.8, 71.2, 10.7, 39.9, 17.0, 13.0, with deltas +31.3 and +61.8; x-axis 0, 20, 40, 60, 80, 100 RL steps; y-axis Success (%) 0, 50, 100.
