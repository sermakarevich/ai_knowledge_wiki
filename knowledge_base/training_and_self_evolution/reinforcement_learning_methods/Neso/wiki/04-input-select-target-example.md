[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Input & select the target — Category Matching trajectory and cross-scenario results
**In one sentence:** Neso-27B's 8-step Category Matching trajectory shows closed-loop target selection, grasp verification, and placement, and the surrounding evaluation shows simulation-only post-training transferring zero-shot to RoboDojo, real-world tasks, new geometric tools, and reusable robot-use patterns with higher training efficiency.
## Key points
- The chunk's defining transcript is an 8-turn real-world Category Matching rollout by Neso-27B: pick the orange on the table and place it into the bowl already containing an orange, verified by lifting before transport.
- On real-world tasks Neso-27B achieves 12/40 success (30%) and 38.8% average progress versus 0/20 and 0% for its Qwen3.8-27B backbone, succeeding in all four categories despite post-training only on LIBERO-Spatial bowl pick-and-place.
- On Bowl Stacking Neso-27B reaches 5/10 success (50%) and 60% progress versus 2/5 and 40%/40% for GPT-6 Astra, though its overall success remains lower (30% versus 50% for GPT-6 Astra over 40 vs 20 episodes).
- Zero-shot on RoboDojo (unseen Isaac Sim simulator, unseen environments, novel dual-arm ARX X5 embodiment, unseen tasks), Neso-27B averages 25.1% success versus its backbone, and Neso-4B lifts its Qwen3.5-4B backbone from 0.0% to 8.7% on General Pick-up (2.9% average SR).
- Without further training, geometric plugins raise Neso-27B's RoboDojo average from 11.7% SR / 14.5 score to 31.7% / 38.8 with Depth and 30.8% / 38.5 with Depth+Calibration on a 120-episode subset (20 per task).
- Basic transferred skills include visual identification, relative offset/orientation estimation, multi-step planning, precision grasping, and verified placement grounded in updated multi-view observations rather than replayed sequences.
- Advanced patterns are hand-switching between left/right arms by reachability despite single-arm training, spatial memory across turns, self-reflection/replanning after failed estimates, and risk/obstacle avoidance by repositioning and clearing interference.
- Training efficiency comes from intermediate progress supervision for incomplete trajectories plus early termination of stalled rollouts, yielding more signal-bearing trajectories per H100-equivalent GPU-hour than GRPO (sparse identical-failure groups give no contrast) and DAPO (dynamic sampling waits for mixed-outcome groups).
---
## 1. Category Matching trajectory (Figure 5)
**Covers:** Figure 5 trajectory, steps 1–8 with verbatim "thinking" text

Figure 5 is described in the chunk as: "A trajectory of the Category Matching task in real world obtained by Neso-27B."

Task definition from Table 3 caption: "pick up an orange and place it in the bowl that already contains oranges (Figure 5)."

Verbatim step labels and reasoning excerpts:

| Step | Label | Verbatim reasoning |
|---|---|---|
| 1 | Input & select the target | "I need to pick up the orange on the table and place it into the bowl that already contains an orange." |
| 2 | Approach the orange | "The gripper needs to move slightly forward and down to grasp it." |
| 3 | Adjust the grasp height | "The orange appears to be right below the gripper. … I need to lower it a bit more and then close." |
| 4 | Try closing the gripper | "IK failed on the downward motion. … Let me try closing the gripper." |
| 5 | Test the grasp | "Hard to tell whether it's being held. … Let me lift up and check." |
| 6 | Lift and transport | "The grasp succeeded … The orange is being carried. … I'll move [0.1, -0.1, 0.0] and observe." |
| 7 | Position above the bowl | "The gripper currently appears to be just above the bowl's opening. I'll open the left gripper." |
| 8 | Release into the bowl | "The gripper opened, and the orange dropped into the bowl. … the orange is visible inside the bowl." |

The chunk's interpretation: "Figure 5 illustrates this transfer: the model selects a bowl by its contents and uses visual feedback to verify the grasp before placing the orange."

![Figure 5 turn 1](images/source-p12-1.png)
![Figure 5 turn 2](images/source-p12-2.png)
![Figure 5 turn 3](images/source-p12-3.png)
![Figure 5 turn 4](images/source-p12-4.png)
![Figure 5 turn 5](images/source-p12-5.png)
![Figure 5 turn 6](images/source-p12-6.png)
![Figure 5 turn 7](images/source-p12-7.png)
![Figure 5 turn 8](images/source-p12-8.png)

## 2. Real-world evaluation (Table 3)
**Covers:** Table 3 caption, full table values, and overall comparison paragraph

Caption: "Table 3: **Real-world evaluation.** SR denotes success rate, Prog. denotes task progress (%)."

Task definitions: "**Bowl Stacking** : pick up one bowl and stack it on another (Figure 14, Case 1). **Object Lifting** : identify the red pot among multiple objects, grasp it, and lift it off the table (Figure 14, Case 3). **Category** **Matching** : pick up an orange and place it in the bowl that already contains oranges (Figure 5). **Container Selection** : choose a suitable container from a bowl and a pen holder, and place an orange inside (Figure 14, Case 2)."

| Method | Bowl Stacking SR | Bowl Stacking Prog. | Object Lifting SR | Object Lifting Prog. | Category Matching SR | Category Matching Prog. | Container Selection SR | Container Selection Prog. | Overall SR | Overall Prog. |
|---|---|---|---|---|---|---|---|---|---|---|
| GPT-6 Astra | 2/5 | 40 | 2/5 | 40 | 3/5 | 70 | 3/5 | 70 | 10/20 | 55 |
| DeepSeek-V4.1-Flash | 0/5 | 0 | 1/5 | 20 | 0/5 | 20 | 0/5 | 0 | 1/20 | 10 |
| Qwen3.8-27B | 0/5 | 0 | 0/5 | 0 | 0/5 | 0 | 0/5 | 0 | 0/20 | 0 |
| Neso-27B | 5/10 | 60 | 2/10 | 20 | 3/10 | 40 | 2/10 | 35 | 12/40 | 38.8 |

Overall claim, verbatim in substance: "Overall, Neso-27B achieves 30% success (12/40) and 38.8% average progress, compared with zero success and progress for Qwen3.8-27B, and succeeds in all four task categories."

Bowl-stacking comparison: "On bowl stacking, it achieves 50% success and 60% progress, compared with 40% and 40% for GPT-6 Astra, although its overall success rate remains lower (30% versus 50%)."

## 3. Cross-scenario performance (Section 3.3)
**Covers:** Section 3.3 RoboDojo and Real-world Tasks paragraphs

Setup claim: "Moving beyond in-scenario evaluation within LIBERO, we test a substantially more demanding generalization regime by evaluating Neso zero-shot on RoboDojo and Real-world Tasks without any additional training or adaptation."

RoboDojo shift: "Unlike our single-arm MuJoCo training setting, RoboDojo introduces an unseen simulator (Isaac Sim), unseen environments, a novel dual-arm embodiment (ARX X5), and entirely unseen manipulation tasks."

Baselines vs Neso on this transfer: "specialist visuomotor baselines (_π_ 0 _._ 5 and Fast-WAM) fail completely since the unaligned action space. In contrast, as Table 2 shows, Neso-27B substantially outperforms its Qwen3.8-27B backbone, achieving an average success rate of 25.1%."

Neso-4B: "Through trajectory distillation and RL, Neso-4B also acquires zero-shot cross-scenario generalization, lifting its Qwen3.5-4B backbone from 0.0% to 8.7% on General Pick-up (2.9% average SR)."

Scale note: "Compared with Neso-27B, however, its cross-scenario generalization remains weaker, suggesting that future distillation pipelines should incorporate trajectories covering a broader range of domains."

Sim-to-real claim: "Table 3 demonstrates transfer from simulation-only post-training to real-world manipulation. Despite being post-trained only on bowl pick-and-place tasks in LIBERO-Spatial, our model successfully handles scenes, objects, robot embodiments, and task objectives absent from its robot post-training data, without real-robot fine-tuning."

Interpretation sentence: "Together, these results suggest that our post-training goes beyond fitting LIBERO-Spatial trajectories, helping bridge the gap between embodied scene understanding and closed-loop robot control."

## 4. Generalization to additional tools (Section 3.4, Table 4)
**Covers:** Section 3.4 paragraph and Table 4 caption plus all row values

Caption: "Table 4: Geometric input plugins to our harness on RoboDojo. Results are reported as SR (_Score_ ), where SR is the success rate (%) and _Score_ is the process score, on a 120-episode subset with 20 episodes per task. Average reports the mean across all six tasks. Best results for each metric are in **bold**, and second-best results are underlined."

| Configuration | Put Bottles in Dustbin | Classify Objects | Stack Bowls | Classify by Language | General Pick-up | Solve Equation | Average |
|---|---|---|---|---|---|---|---|
| Neso-27B | 10.0 (_10.0_ ) | 55.0 (_55.0_ ) | 5.0 (_8.8_ ) | 0.0 (_3.5_ ) | 0.0 (_3.0_ ) | 0.0 (_6.8_ ) | 11.7 (_14.5_ ) |
| +Calibration | 25.0 (_25.0_ ) | 90.0 (_90.0_ ) | 0.0 (_7.5_ ) | 0.0 (_6.5_ ) | 0.0 (_5.3_ ) | 0.0 (_8.8_ ) | 19.2 (_23.8_ ) |
| +Depth | 50.0 (_50.0_ ) | **100.0** (_**100.0**_ ) | 20.0 (_29.0_ ) | 5.0 (_11.0_ ) | **10.0** (_24.0_ ) | **5.0** (_**18.8**_ ) | **31.7** (_**38.8**_ ) |
| +Depth+Calibration | **55.0** (_**55.0**_ ) | 80.0 (_80.0_ ) | **30.0** (_**37.5**_ ) | **10.0** (_**19.0**_ ) | **10.0** (_**24.3**_ ) | 0.0 (_15.5_ ) | 30.8 (_38.5_ ) |

Section claim: "Table 4 examines whether Neso retains the ability to use additional tools and interpret geometric information. Without further training, Neso benefits from both camera-triangulation and depth queries, improving the average success from 11.7% to 19.2% and 31.7%, respectively."

Interpretation: "It indicates that Neso can use tools outside training to guide robot decision-making, demonstrating its ability to generalize to new harness beyond its training configuration."

Pointer: "More details about tools, plugins and harness are shown in Appendix B.3."

## 5. Learned patterns (Section 3.5)
**Covers:** Section 3.5 basic and advanced robot-use patterns; Figures 6–7 references

Method note: "To understand how Neso enables zero-shot transfer to unseen environments and embodiments, we qualitatively examine representative RoboDojo rollouts and organize the observed behaviors into basic and advanced robot-use patterns."

Basic patterns: "Figure 6 illustrates a complete successful trajectory on the Solve Equation task in RoboDojo. Although Neso is trained exclusively on LIBERO-Spatial, foundational closed-loop skills—including visual object identification, relative offset and orientation estimation, multi-step motion planning, precision grasping, and verified placement—transfer cleanly to this unseen simulator and task."

Grounding claim: "Rather than replaying memorized action sequences, the policy continuously grounds each command in updated multi-view observations to progress through the task."

Figure 6 caption in chunk: "**A complete trajectory of the Solve Equation task in RoboDojo.** Sub-images 1 to 8 represent eight representative turns. The text below is the 'thinking' content of Neso." The chunk references 9 images for this figure (`source-p14-1.png` through `source-p14-9.png`); one representative turn is shown here:

![Solve Equation representative turn](images/source-p14-1.png)

Advanced patterns intro: "Beyond basic manipulation primitives, Neso exhibits higherlevel reasoning behaviors that are critical for reliable physical execution in unstructured settings:"

1. Hand-switching: "_(Hand-switching_ (steps 4–7 of Figure 6): despite being trained solely on a singlearm robot, Neso dynamically selects and alternates between the left and right arms according to workspace reachability, generalizing cleanly to dual-arm coordination;"
2. Spatial memory: "_Spatial memory_ (Figure 7 a): the policy retains previously observed object locations across turns and retrieves them later when targets leave the immediate field of view;"
3. Self-reflection and replanning: "(Figure 7 b): when visual feedback reveals an inaccurate estimate or failed attempt, the policy explicitly revises its judgment and adjusts its plan instead of repeating ineffective actions;"
4. Risk and obstacle avoidance: "_Risk_ _and_ _obstacle_ _avoidance_ (Figure 7 c, d): the policy anticipates unsafe operations or potential collisions, proactively repositioning the end-effector and clearing surrounding interference before retrying."

Figure 7 caption in chunk: "**Examples of advanced robot-use patterns during robot manipulation.** Paired observations and reasoning excerpts illustrate four patterns: (a) Memory, storing an object's position and reusing it later; (b) Reflection, revising an incorrect judgement; (c) Risk avoidance, anticipating an unsafe operation and choosing to reposition; and (d) Obstacle avoidance, identifying possible interference and clearing space before retrying." The chunk references 9 images for this figure (`source-p14-10.png` through `source-p14-18.png`); one representative panel is shown here:

![Advanced pattern representative panel](images/source-p14-10.png)

Closing claim: "Together, these qualitative cases indicate that Neso grounds the base model's reasoning in physical feedback, eliciting reusable decision-making patterns potential for complex manipulation tasks."

## 6. Efficiency analysis (Section 3.6)
**Covers:** Section 3.6 training-efficiency and inference-efficiency paragraphs; Figure 8; Table 5 values present in chunk

Training setup: "Sparse terminal rewards make long-horizon robot tasks costly to learn, particularly when the initial policy rarely succeeds. Neso uses intermediate task progress to supervise trajectories that fall short of full completion and terminates stalled rollouts early."

Comparison: "To evaluate the resulting training efficiency, we compare Neso-27B with GRPO and DAPO by tracking the rate and cumulative number of trajectories that provide a training signal over a common budget of H100-equivalent GPU hours (Figure 8)."

Result: "At the same compute budget, Neso-27B accumulates substantially more trajectories that provide a training signal than either baseline. Its rate of fully successful rollouts also rises over training."

Why baselines are less efficient here: "For GRPO, sparse successes leave many groups with identical failure rewards and thus no reward-based contrast for a policy update. DAPO filters out these groups through dynamic sampling, but must continue sampling until it collects enough groups with mixed outcomes to form an update batch. When such groups are rare, this delays the first updates and makes early exploration costly."

Mechanism restated: "Progress supervision allows Neso to learn from partial task execution during this period, while early termination limits the compute spent on stalled attempts."

Figure 8 caption in chunk: "**Neso-27B training efficiency.** The left panel shows success rate during training, and the right shows cumulative counts. For all RL method, we count effective trajectories with a nonzero training signal and also report the count of successful trajectories." Axis/legend text visible in chunk includes "Neso (Effective)", "Neso (Success)", "DAPO", "GRPO", "Stage 1", "Stage 2", "Stage 3", "0 250 500 750 1,000 GPU Hours", and cumulative-count ticks "50,000", "10,000", "2,000", "1,000", "500", "0".

![Training efficiency success rate panel](images/source-p15-1.png)
![Training efficiency cumulative count panel](images/source-p15-2.png)

Inference efficiency, as far as the chunk body goes: "We evaluate both Neso variants on LIBERO-Spatial, measuring generated tokens per turn, total tokens per trajectory, and average interaction steps across completed episodes (Table 5)." Caption fragment: "Table 5: **Inference** **efficiency** **on** **LIBERO- Spatial trajectories.**" Columns: "**Model** **Tokens** **Tokens** **Avg.**" with sub-columns "/ step", "/ traj.", "steps".

Values present in this chunk:

| Model | Tokens / step | Tokens / traj. | Avg. steps |
|---|---|---|---|
| GPT-6 Astra | 266 | 49,087 | 35 |
| DeepSeek-V4.1-Flash | 2,254 | 114,940 | 51 |
| **Neso-4B** | 200 | 21,564 | 25 |
| **Neso-27B** | 450 | 42,001 | 42 |

The chunk states: "Neso-4B reduces total token usage per trajectory by 48.7% relative to Neso-27B (21,564 vs. 42,001" — the sentence is cut off at the end of this chunk body, so no further inference-efficiency claim is recorded here.
