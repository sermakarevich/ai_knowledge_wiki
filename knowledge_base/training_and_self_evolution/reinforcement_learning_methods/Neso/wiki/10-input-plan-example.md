[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Input-and-Plan Robot-Use Transcript Excerpt
**In one sentence:** Neso-27B solves long-horizon manipulation tasks as explicit 8-step trajectories that pair quoted step-by-step reasoning with metric moves, gripper readings, and visual verification through to success.
## Key points
- The wine-bottle-to-rack trajectory plans 8 steps from input description through approach correction with move `[0.45, -0.01, 0.06]` to repositioning with move to `[0.2, -0.3, 0.2]` and final placement confirmed in the rack.
- The dark-container-onto-dish trajectory uses approach `move to [0.66, 0.27, 0.08]`, closed-gripper reading `0.00955 m`, lift to `z=0.15`, and two lower-inspect-recenter cycles before reporting "The container is on the plate."
- The breakfast-setting trajectory compares "Setting A (main-left): spoon + cup" versus "Setting B (main-right): spoon only" to infer adding a cup, probes height at `[0.4, -0.22, 0.3]`, checks a `0.052 m` closed gripper reading by lifting, and places the cup "in front of the spoon, matching the layout of the other place setting."
- The toy-lift trajectory sets rotation to `[0, 90, 90]`, confirms "the toy is being held between the fingers" in wrist view, and quantifies success as gripper motion from `z=0.7739` to `z=0.9231`, "a lift of about 15 cm, which is more than the required 10 cm."
- The three-bowl stack trajectory narrates moving a base bowl to center, recovering from "I closed the gripper inside the bowl without catching the rim," stacking two bowls, then aligning the third with `move_by [0, 0, 0.04]` and ~4 cm incremental lowering to a "concentric and upright" 3-bowl stack.
- The equation task solves `_ + 8 = 11 → _ = 3`, detects a missed grasp ("the gripper closed on nothing"), secures the "3" tile at gripper `0.044 m` ("not fully closed — it's hitting the tile!"), places it on the empty pad ("3 + 8 = 11"), and ends with "Both arms are within the reset tolerance."
- The sorting trajectories sort cars (2), plush (2), and cameras (3) into white/blue/red baskets and separately map "car objects into the left basket, wooden_toy objects into the middle basket, and watch objects into the right basket," using coordinates such as center camera at `[0.040, -0.113, ~0.78]`, adjustment `dz=-0.03`, car approach `z=0.78`, and car pinch reading `0.0381 m` before reset.
---
## Wine bottle to rack
**Covers:** Figure 11 segment, TASK INPUT "move the robot to the bottle, grab it, and place it on the rack" (p. 34)

| Step | Verbatim reasoning / action |
|---|---|
| 1 Input & plan | "I need to move the robot to the bottle, grab it, and place it on the rack. The rack is the wooden structure on the left." |
| 2 Correct the approach | "The bottle is roughly centered, maybe slightly to the right. … Let me move down and slightly forward: [0.45, -0.01, 0.06]." |
| 3 Grasp the bottle | "The gripper closed … the bottle is visible inside the gripper." |
| 4 Lift the bottle | "The bottle is being held … Next, I need to move to the rack. The rack is the wooden structure on the left side of the main image." |
| 5 Recover clearance | "The earlier movement might have been blocked by a temporary collision, or it could have been a path issue. Anyway, I can move." |
| 6 Find the rack slot | "The bottle is being held pointing downward … I need to lower it into the slot between the slats." |
| 7 Reposition above the rack | "In the main view, I can see the bottle being held above the rack area. … Let me try moving toward the rack: move to [0.2, -0.3, 0.2]." |
| 8 Success | "The wine bottle has been placed on the rack. … In the main image, the green bottle is clearly visible within the wooden rack area." |

![wine bottle trajectory frame](images/source-p34-1.png)

## Dark container onto flat dish
**Covers:** TASK INPUT "Lift the darkcolored container located adjacent to the flat dish and position it on top of the flat dish" (p. 34)

| Step | Verbatim reasoning / action |
|---|---|
| 1 Input & target | "The dark container … is to the right of the plate in the image." |
| 2 Approach the bowl | "I'll move to [0.66, 0.27, 0.08]." |
| 3 Grasp the bowl | "The gripper closed (gripper reading 0.00955 m — closed state). … First, lift up: move to z=0.15." |
| 4 Lift and transport | "The container is being held … The plate is to the right and slightly forward. I need to move the container to the plate's position." |
| 5 Lower onto the plate | "The container appears to be slightly to the left of the plate's center. I'll lower it a bit more and then open the gripper to release it onto the plate." |
| 6 Inspect the placement | "The container has been released and is now sitting on top of the plate … the container seems to be slightly offset from the plate's center" |
| 7 Recenter the bowl | "The plate's center now appears to be almost directly below the container … I'll lower it down onto the plate and release it." |
| 8 Success | "The container is on the plate." |

![dark container trajectory frame](images/source-p34-7.png)

## Breakfast setting completion
**Covers:** TASK INPUT "complete the unfinished breakfast setting so that it matches the other setting" (p. 34, dated December 3, 2026)

| Step | Verbatim reasoning / action |
|---|---|
| 1 Input & comparison | "Setting A (main-left): spoon + cup. Setting B (main-right): spoon only, with a fork nearby on the table. … So I need to add a cup to Setting B." |
| 2 Estimate the cup height | "It might be sitting on top of the microwave, or it might be on the table right next to it. … Let me try moving to [0.4, -0.22, 0.3] and see." |
| 3 Reconsider the height | "In the main view, the cup is displayed next to the microwave, not on top of it. Let me reconsider." |
| 4 Align with the cup | "The cup is slightly below my current position. I'll lower it a bit more and then close the gripper." |
| 5 Close and test the grasp | "The gripper closed (gripper reading 0.052 m — closed state). … I need to check whether I actually grabbed it. Let me lift up and see." |
| 6 Lift and transport | "Yes, the cup has been picked up. … I need to move to the unfinished place setting … and place the cup to match the other setting." |
| 7 Match the layout | "In the complete place setting, the cup was positioned closer to the robot than the spoon" |
| 8 Success | "The cup is on the mat in front of the spoon, matching the layout of the other place setting." |

Chunk caption for this group: "Figure 11: Neso-27B trajectories, each one on LIBERO-PRO Goal, Plus, and Enhance."

## Toy lift by 10 cm
**Covers:** TASK INPUT "Pick up the toy by 10 cm." (p. 35, dated December 3, 2026)

| Step | Verbatim reasoning / action |
|---|---|
| 1 Identify the toy | "The figurine is near the bowl, on the left side of the table. … In the head view, it's roughly center-left." |
| 2 Approach the toy | "move forward (+Y) and probably slightly left (-X), and descend." |
| 3 Orient for grasping | "The orientation isn't fully top-down … Let me set the rotation to [0, 90, 90] and move forward + down." |
| 4 Correct the approach | "move backward (-Y) and probably slightly left (-X), then descend." |
| 5 Align above the toy | "The toy's body is centered … descend … slightly forward." |
| 6 Close the gripper | "The toy is right below/between the fingers. Next I should close the gripper to grasp it, then lift up." |
| 7 Confirm the grasp | "In the wrist view, the toy is being held between the fingers. … Next, I'll lift it up more than 10 cm." |
| 8 Final lift | "The toy has been lifted … The gripper moved from z=0.7739 to z=0.9231, a lift of about 15 cm, which is more than the required 10 cm." |

![toy lift trajectory frame](images/source-p35-1.png)

## Stack three bowls
**Covers:** TASK INPUT "Stack the three bowls together." (p. 35)

| Step | Verbatim reasoning / action |
|---|---|
| 1 Plan the stack | "There are 3 bowls on the table. … move the left arm to the estimated bowl position, look with the wrist camera, adjust, then grab." |
| 2 Move the base bowl | "The bowl is being held. … Let's move the bowl to the center." |
| 3 Retry the rim grasp | "I closed the gripper inside the bowl without catching the rim." |
| 4 Complete two bowls | "In the head view, the two bowls are stacked — the held bowl has been released and is sitting on top of bowl 2. … The stack looks aligned." |
| 5 Approach the third bowl | "In the head view, the right gripper is positioned right above bowl 3. … The bowl's center appears to be about 2-3 cm to the left of the gripper." |
| 6 Retreat from reach limit | "The retreat was successful … The bowl is still being held. Next I'll try lifting. … move_by [0, 0, 0.04]." |
| 7 Align above the stack | "almost directly above the stack. … To be safe, lower in increments of about 4 cm and check." |
| 8 Final stack | "the 3-bowl stack is shown placed in the center of the table, looking concentric and upright." |

![bowl stacking trajectory frame](images/source-p35-5.png)

## Equation tile and reset
**Covers:** TASK INPUT "Complete the equation by selecting the correct missing number or operator and placing it on the pad, then reset the robot arm." (p. 35)

| Step | Verbatim reasoning / action |
|---|---|
| 1 Select tile 3 | '_ + 8 = 11 → _ = 3. … So I need to place the "3" tile on the empty pad.' |
| 2 Approach the tile | 'The "3" is now right below the gripper … I need to lower it a bit more … then close the gripper.' |
| 3 Recognize a missed grasp | "So the tile was never grasped in the first place! … So the grasp failed — the gripper closed on nothing" |
| 4 Secure the tile | 'The gripper closed to 0.044 m (not fully closed — it's hitting the tile!). … Next, lift it up and check.' |
| 5 Lift off the table | 'The lift succeeded! … In the head view, the blue "3" is now being held in the air by the left arm' |
| 6 Place on the empty pad | 'The tile "3" has been placed on the empty pad. … 3 + 8 = 11.' |
| 7 Check the placement | "So the second grasp failed. … The tile is still on the pad" |
| 8 Final placement and reset | "Placed it on the empty pad … Both arms are within the reset tolerance" |

Chunk caption: "Figure 12: Complete manipulation trajectories from Neso-27B on General Pick-up, Stack Bowls, and Solve Equation tasks in RoboDojo."

## Category sorting into baskets
**Covers:** TASK INPUT "Sort the objects by category into the three baskets." and TASK INPUT "Put car objects into the left basket, wooden_toy objects into the middle basket, and watch objects into the right basket, then reset the robot arm." (p. 36, dated December 3, 2026)

| Step | First sorting task — verbatim | Second sorting task — verbatim |
|---|---|---|
| 1 | "cars (2), plush (2), cameras (3). … Three baskets: white, blue, red." / "Plan the categories" | "Let's measure the surface points to get accurate coordinates." / "Read the basket mapping" |
| 2 | "the car has lifted off the table and is being carried by the left arm. … Next, move to the white basket" / "Lift the first car" | "The car is centered between the fingers. … Next, lower it down to the car. Move to z=0.78." / "Approach the first car" |
| 3 | "two failed grasp attempts, which suggests there's a spatial mismatch … where the gripper actually closes." / "Reassess the grasp" | "The car has been grasped — in the head view, the white car is visible hanging below the raised left arm … Next, move to the left basket." / "Lift the car" |
| 4 | "The white basket already has the red car in it. … Next step: place the beige car into the white basket." / "Place the second car" | "The gripper closed at 0.0381 m — pinched the car … Next, lift it up and check with a gradual motion." / "Retry with a gradual lift" |
| 5 | "The left arm is holding plushie #2 … I need to move to the blue basket." / "Carry the second plush" | "Now I can see two wooden toys in the left wrist view. … Let me try to grasp the central one." / "Approach a wooden toy" |
| 6 | "The second camera has been released into the red basket. Next is the third camera — the center one at [0.040, -0.113, ~0.78]." / "Sort the cameras" | "the toy is positioned above the blue basket, roughly centered, perhaps slightly toward the front." / "Lower into the blue basket" |
| 7 | "The camera is just below the gripper, centered, and maybe slightly forward. … I'll lower it by dz=-0.03." / "Align the last camera" | "the watch has been released inside the red basket … Next, I need to find watch 2, which is still on the table." / "Release into the red basket" |
| 8 | "The left arm is also at home. … All objects have been sorted" / "Final sorting and reset" | "Both arms have returned … All objects have been sorted" / "Final sorting and reset" |

![category sorting trajectory frame](images/source-p36-1.png)

## Truncated dustbin task
**Covers:** TASK INPUT "Pick up the bottles and throw them into the dustbin, using handover when needed." (p. 36, chunk ends here)

- The chunk ends immediately after this TASK INPUT line; no 8-step table, quotes, numbers, or outcome for the dustbin task are present in the chunk.
