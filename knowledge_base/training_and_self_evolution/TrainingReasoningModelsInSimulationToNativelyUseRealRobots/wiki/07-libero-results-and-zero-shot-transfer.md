> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# LIBERO Results and Zero-Shot Transfer
**In one sentence:** Trained only on LIBERO, the reasoning model keeps following instructions under task and layout changes where π0.5 collapses, and transfers zero-shot to LIBERO-Long, RoboDojo, and RoboLab-120.
## Key points
- On observation-only shifts (LIBERO-Plus: camera, lighting, background, sensor noise), both policies drop similarly: π0.5 by 11.2 points and our model by 12.2 points.
- On LIBERO-Pro, which also changes goals and object layouts, our model again loses about 12 points but π0.5 loses 43.6, turning its 22.5-point LIBERO lead into an 8.8-point deficit (Figure 4a).
- On task perturbation (same scene and initial state, instruction for a different task), π0.5 falls from 96.9% to 0.75% (96.2-point drop) while our model falls from 74.4% to 57.4% (17.0-point drop), because π0.5 repeats the trained task and ours obeys the new instruction (Figure 4b).
- On position perturbation (same instruction, swapped object positions requiring different motion), π0.5 drops 76.1 points to 20.8% while our model drops 16.9 points to 57.5% (Figure 4c).
- π0.5 still leads on rewording/restyling perturbations that leave the original task and correct motion in place (Figure 10b); the chunk attributes the difference to imitating demonstrations versus reasoning about instruction plus scene, with RL teaching the model to act on what it reads.
- Without any LIBERO-Long training episodes, our model reaches 39.0% on LIBERO-Long versus 0.4% for the base model; adding LIBERO-Long to training at step 149 supplies successful episodes as RL signal and raises success to 53.2% (Figure 5a).
- Trained only on LIBERO (single-arm Franka simulator), our model reaches 39.9% on RoboDojo general pickup and 17.0% on align blocks (dual-arm ARX, different simulator) versus 10.7% and 13.0% for the base model (Figure 5b).
- The final model (RL only on LIBERO and RoboDojo) succeeds in 37.3% of RoboLab-120's 1,200 episodes versus 5.4% base, on par with Cosmos3-Nano-Policy at 36.8% and above π0.5 at 28.0%, DreamZero at 25.7%, and GR00T N1.6 at 7.2%.
---
## 4.2 Robustness and instruction following
**Covers:** Section 4.2, Figures 4a–4c and 10b

Trained only on LIBERO, the model "remains robust when they are perturbed and follows instructions that it has never seen (Figure 4)." π0.5 "outperforms our model on LIBERO, where it is supervised fine-tuned on demonstrations of every task, but it loses this lead when a task's goal or object layout changes."

Both policies are tested on LIBERO-Plus and LIBERO-Pro, "which perturb the training tasks in ways that neither policy has seen":

| Benchmark | What changes | π0.5 drop | Our model drop |
|---|---|---|---|
| LIBERO-Plus | Observation only: camera, lighting, background, sensor noise | 11.2 points | 12.2 points |
| LIBERO-Pro | Goals and object layouts as well | 43.6 points | about 12 points |

Result: "its 22.5-point lead on LIBERO becomes an 8.8-point deficit (Figure 4a)."

| Perturbation | Setup | π0.5 | Ours |
|---|---|---|---|
| Task perturbation (Figure 4b) | Same training scene and initial state, instruction for a different task | 96.9% → 0.75% (drop of 96.2 points) | 74.4% → 57.4% (drop of 17.0 points) |
| Position perturbation (Figure 4c) | Same instruction, objects' positions swapped so following it needs a different motion | drops by 76.1 points to 20.8% | drops by 16.9 points to 57.5% |

Behavior: "π0.5 tends to carry out the task it was trained on in that scene, while our model does what the new instruction asks."

The other two perturbations "reword the instruction or restyle the objects but leave the original task in place (Figure 10b)," and "π0.5 still leads" there. The chunk summarizes: "π0.5 remains robust when the motion it was shown is still correct and fails when the motion has to change, whereas our model loses between 1 and 17 points on each perturbation but keeps following the instruction." Proposed mechanism: "This difference may come from imitating demonstrations versus reasoning about the task: our model keeps the base model's ability to read an instruction and a scene, and RL teaches it to act on what it reads."

## 4.3 Zero-shot transfer to unseen tasks and robots
**Covers:** Section 4.3, Figures 5a–5b, RoboLab-120 result

LIBERO-Long transfer:

- "Without training on LIBERO-Long episodes, our model reaches 39.0% on LIBERO-Long, where the base model succeeds in 0.4% of episodes (Figure 5a)."
- "RL could hardly have learned LIBERO-Long from the base model, because a model that almost never succeeds receives almost no reward and has little to learn from."
- "Transfer from the other three suites changes this: when LIBERO-Long is added to training at step 149, the model's successes on it give RL a signal to train on, and its success rate on LIBERO-Long reaches 53.2%."

Simulator-plus-robot transfer (RoboDojo):

- "RoboDojo ... is a different environment, and its tasks use a dual-arm ARX instead of LIBERO's single-arm Franka."
- "Trained only on LIBERO, our model succeeds in 39.9% of RoboDojo's general pickup episodes and 17.0% of its align blocks episodes, compared with 10.7% and 13.0% for the base model (Figure 5b)."
- "What the model learns on LIBERO is therefore not tied to LIBERO's simulator or to its robot."

Third-benchmark transfer (RoboLab-120):

- "It was trained with RL only on LIBERO and RoboDojo (Section 3.3), and RoboLab's tasks and scenes are new to it."
- "It succeeds in 37.3% of RoboLab-120's 1,200 episodes, while the base model succeeds in 5.4%."
- "This is on par with Cosmos3-Nano-Policy (NVIDIA, 2026a) at 36.8% and above π0.5 (Black et al., 2025a) at 28.0%, DreamZero (Ye et al., 2026) at 25.7% and GR00T N1.6 (NVIDIA GEAR Team, 2025) at 7.2%, four generalist robot policies."

## Figure 7 real-robot caption (as present in chunk)
**Covers:** Figure 7 caption; chart numbers in chunk are garbled OCR

Verbatim caption from chunk:

> "Figure 7. Real-robot evaluation on a dual-arm YAM. Our training does not include this robot and uses no real-robot data. (a) General pickup: three trials in which the final model picks up the object and the base model does not; the bar chart gives each model's successful trials out of 20, two for each of ten objects. (b) Align blocks: three rounds of one trial in which the final model succeeds and the base model fails; the bar chart gives each model's successful trials out of ten. (c) Reasoning tasks: the final model draws a simple line version of a painting and selects a reagent that shows whether a solution is alkaline."

Instructions quoted in chunk: (a) "Pick up the ⟨object⟩ by 10 cm." (b) "Use the set square to push the three blocks into a straight, aligned row, then release the set square and reset the robot arm." (c) "Draw a simple line drawing of the attached picture on the whiteboard." and "Choose a suitable reagent to test whether this solution is 1 alkaline." Objects named in chunk: "Dishwashing liquid", "Remote control", "Spray can". Per-page bar-chart numerals (e.g. 12/20, 6/20, 0/20, 6/10, 1/10, 0/10) are garbled in the chunk text and are not restated here as exact claims.
