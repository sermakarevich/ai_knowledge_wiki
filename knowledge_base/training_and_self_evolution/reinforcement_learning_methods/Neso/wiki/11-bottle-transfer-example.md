[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Plan the Bottle Transfers — Pickup Transcript Excerpt
**In one sentence:** Neso-27B with depth plugin executes an 8-step bottle-to-dustbin transfer with handover and missed-grasp detection in RoboDojo, and Neso-27B executes 8-step bowl-stacking, orange-placement, and red-pot-lifting trajectories in the real world with stepwise visual and gripper verification.
## Key points
- The dustbin task plans "pick up each bottle and throw it into the dustbin" with the explicit constraint that "the dustbin might be out of reach of one arm," motivating handover via "move toward the center."
- The yellow bottle is localized while lying down with body center approximately `[-0.2425, -0.146, 0.8135]`.
- Drops are verified visually: "The bottle appears to be inside the bin! … the bottle is no longer visible in the head view (it's inside the bin)," and the finale reports "All 4 bottles are inside the bin … confirmed via the left_wrist image."
- Grasp state is checked via gripper and vision: a missed grasp is declared because "The left arm's gripper is closed and empty," while a successful hold shows gripper reading still `0.0542 m (holding)` with the green bottle "clearly being held up by the left arm" and the pink bottle "dangling below the gripper, lifted off the table."
- Bowl stacking proceeds rim-first with gripper open (`0.6`), then "close the gripper and grab the rim," recovery with smaller moves when "The move wasn't applied," and final placement as "Move -y 0.05 and lower it by 0.1" after aligning "almost directly above the right bowl."
- Orange placement chooses the bowl ("Both the basket and the bowl would work. … Let's use the bowl."), aligns with move `[0.03, -0.02, -0.02]`, retreats to "smaller, single-axis moves" when "IK is failing," and ends with "The orange is now inside the bowl … The gripper is still holding it."
- Red-pot lifting requires lifting "at least 10 cm above its initial height" and holding steadily without release, using "Move the right arm down by 0.1 m," closing when "the pot is between the fingers," testing with "lift the right arm up by 0.1 m," and limiting height so it stays in camera view.
---
## Put bottles in dustbin
**Covers:** Steps 1–8 "Plan the bottle transfers" through "Final bottle placement" (p. 36), Figure 13 group

| Step | Verbatim reasoning / action |
|---|---|
| 1 Plan the bottle transfers | "pick up each bottle and throw it into the dustbin. … the dustbin might be out of reach of one arm" |
| 2 Locate the yellow bottle | "Yellow bottle is currently lying down: center of body is approximately [-0.2425, -0.146, 0.8135]." |
| 3 Check the first drop | "The bottle appears to be inside the bin! … the bottle is no longer visible in the head view (it's inside the bin)." |
| 4 Lift the pink bottle | "Grasp successful — in the head view, the pink bottle is dangling below the gripper, lifted off the table … Next, transport it to the bin." |
| 5 Prepare for handover | "The bottle is now being held … move toward the center" |
| 6 Detect a missed grasp | "The left arm's gripper is closed and empty. … So the grasp failed." |
| 7 Lift the last bottle | "The lift succeeded — the gripper reading is still 0.0542 m (holding), … the green bottle is clearly being held up by the left arm." |
| 8 Final bottle placement | "All 4 bottles are inside the bin … confirmed via the left_wrist image" |

![bottle transfer trajectory frame](images/source-p36-15.png)

Chunk caption: "Figure 13: Complete manipulation trajectories from Neso-27B w/ depth plugin on Classify Objects, Classify by Language, and Put Bottles in Dustbin tasks in RoboDojo."

## Bowl stacking
**Covers:** TASK INPUT "Pick up the bowl on the left and stack it on the bowl on the right." steps 1–8 (p. 37, dated December 3, 2026)

| Step | Verbatim reasoning / action |
|---|---|
| 1 Input & choose the bowl | "move the left arm toward the left bowl in small steps and observe." |
| 2 Approach the rim | "I need to move forward a bit more and downward to reach the rim." |
| 3 Retry with smaller steps | "The move wasn't applied … Let me try smaller moves: first just downward, or just forward." |
| 4 Align with the rim | "The gripper is open (0.6). Next, I'll close the gripper and grab the rim." |
| 5 Grasp the rim | "the left arm is holding the bowl. Next, I'll lift the bowl up off the table." |
| 6 Lift and transport | "The bowl is clearly off the table. … move the bowl above the right bowl." |
| 7 Align above the right bowl | "The bowl being held is now almost directly above the right bowl." |
| 8 Lower into place | "Move -y 0.05 and lower it by 0.1." |

![bowl stacking trajectory frame](images/source-p37-1.png)

## Orange placement into a container
**Covers:** TASK INPUT "Pick up the orange and place it in the container." steps 1–8 (p. 37)

| Step | Verbatim reasoning / action |
|---|---|
| 1 Input & choose a container | "Both the basket and the bowl would work. … Let's use the bowl." |
| 2 Approach the orange | "The gripper is open. The orange appears to be slightly to the left of the gripper center." |
| 3 Align the gripper | "I'll move [0.03, -0.02, -0.02]." |
| 4 Grasp the orange | "the orange is visible between the fingers. It looks like it's grasped." |
| 5 Lift and transport | "The orange is being held … I need to move it to the bowl." |
| 6 Simplify the movement | "IK is failing … Let me try smaller, single-axis moves." |
| 7 Position above the bowl | "I need to lower it into the bowl." |
| 8 Lower into the bowl | "The orange is now inside the bowl … The gripper is still holding it." |

![orange placement trajectory frame](images/source-p37-5.png)

## Red pot lifting
**Covers:** TASK INPUT "Grasp the red cooking pot … lift it at least 10 cm above its initial height. … Keep holding the pot steadily … do not release it." steps 1–8 (p. 37)

| Step | Verbatim reasoning / action |
|---|---|
| 1 Input & choose the arm | "Let me move the right arm forward and toward the center, then check." |
| 2 Approach the pot | "Move the right arm down by 0.1 m." |
| 3 Align around the pot | "the pot is between the fingers. … Let me close the right gripper." |
| 4 Test the grasp | "It might be grasping the rim. … I'll lift the right arm up by 0.1 m." |
| 5 Lift the pot | "The pot is now being held … The task requires lifting the pot at least 10 cm above its initial height." |
| 6 Check the lift | "In the third-person view, the pot is clearly lifted off the table and is being held by the right gripper." |
| 7 Keep the pot in view | "I need to be careful not to lift it so high that it goes out of the camera's view or hits something." |
| 8 Hold the pot steady | "the pot is suspended well above the table, held by the right gripper." |

![red pot lifting trajectory frame](images/source-p37-17.png)

Chunk caption: "Figure 14: Complete manipulation trajectories from Neso-27B on Bowl Stacking, Orange Placement into a Container, and Red Pot Lifting in real world."
