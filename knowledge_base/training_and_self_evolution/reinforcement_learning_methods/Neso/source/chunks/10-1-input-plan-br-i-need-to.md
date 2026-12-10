# |1 Input & plan<br>“I need to

|1 Input & plan<br>“I need to move the robot to the<br>bottle, grab it, and place it on the<br>rack. The rack is the wooden<br>structure on the left.”|2 Correct the approach<br>“The bottle is roughly centered,<br>maybe slightly to the right. … Let me<br>move down and slightly forward:<br>[0.45, -0.01, 0.06].”|3 Grasp the bottle<br>“The gripper closed … the bottle is<br>visible inside the gripper.”|4 Lift the bottle<br>“The bottle is being held … Next, I<br>need to move to the rack. The rack is<br>the wooden structure on the left side<br>of the main image.”|
|---|---|---|---|
|**5 Recover clearance**<br>“The earlier movement might have<br>been blocked by a temporary<br>collision, or it could have been a path<br>issue. Anyway, I can move.”|**6 Find the rack slot**<br>“The bottle is being held pointing<br>downward … I need to lower it into<br>the slot between the slats.”|**7 Reposition above the rack**<br>“In the main view, I can see the bottle<br>being held above the rack area. …<br>Let me try moving toward the rack:<br>move to [0.2, -0.3, 0.2].”|**8 Success**<br>“The wine bottle has been placed on<br>the rack. … In the main image, the<br>green bottle is clearly visible within<br>the wooden rack area.”|

![](../images/source-p34-1.png)

![](../images/source-p34-2.png)

![](../images/source-p34-3.png)

![](../images/source-p34-4.png)

![](../images/source-p34-5.png)

![](../images/source-p34-6.png)

**TASK INPUT** ：Lift the darkcolored container located adjacent to the flat dish and position it on top of the flat dish

|1 Input & target<br>“The dark container … is to the right<br>of the plate in the image.”|2 Approach the bowl<br>“I'll move to [0.66, 0.27, 0.08].”|3 Grasp the bowl<br>“The gripper closed (gripper reading<br>0.00955 m — closed state). … First,<br>lift up: move to z=0.15.”|4 Lift and transport<br>“The container is being held … The<br>plate is to the right and slightly<br>forward. I need to move the container<br>to the plate's position.”|
|---|---|---|---|
|**5 Lower onto the plate**<br>“The container appears to be slightly<br>to the left of the plate's center. I'll<br>lower it a bit more and then open the<br>gripper to release it onto the plate.”|**6 Inspect the placement**<br>“The container has been released<br>and is now sitting on top of the plate<br>… the container seems to be slightly<br>offset from the plate's center”|**7 Recenter the bowl**<br>“The plate's center now appears to<br>be almost directly below the<br>container … I'll lower it down onto the<br>plate and release it.”|**8 Success**<br>“The container is on the plate.”|

![](../images/source-p34-7.png)

![](../images/source-p34-8.png)

![](../images/source-p34-9.png)

![](../images/source-p34-10.png)

![](../images/source-p34-11.png)

![](../images/source-p34-12.png)

**TASK INPUT** ：complete the unfinished breakfast setting so that it matches the other setting

December 3, 2026

|1 Input & comparison<br>“Setting A (main-left): spoon + cup.<br>Setting B (main-right): spoon only,<br>with a fork nearby on the table. … So<br>I need to add a cup to Setting B.”|2 Estimate the cup height<br>“It might be sitting on top of the<br>microwave, or it might be on the<br>table right next to it. … Let me try<br>moving to [0.4, -0.22, 0.3] and see.”|3 Reconsider the height<br>“In the main view, the cup is<br>displayed next to the microwave, not<br>on top of it. Let me reconsider.”|4 Align with the cup<br>“The cup is slightly below my current<br>position. I'll lower it a bit more and<br>then close the gripper.”|
|---|---|---|---|
|**5 Close and test the grasp**<br>“The gripper closed (gripper reading<br>0.052 m — closed state). … I need to<br>check whether I actually grabbed it.<br>Let me lift up and see.”|**6 Lift and transport**<br>“Yes, the cup has been picked up. …<br>I need to move to the unfinished<br>place setting … and place the cup to<br>match the other setting.”|**7 Match the layout**<br>“In the complete place setting, the<br>cup was positioned closer to the<br>robot than the spoon”|**8 Success**<br>“The cup is on the mat in front of the<br>spoon, matching the layout of the<br>other place setting.”|

![](../images/source-p34-13.png)

![](../images/source-p34-14.png)

![](../images/source-p34-15.png)

![](../images/source-p34-16.png)

![](../images/source-p34-17.png)

![](../images/source-p34-18.png)

![](../images/source-p34-19.png)

![](../images/source-p34-20.png)

![](../images/source-p34-21.png)

![](../images/source-p34-22.png)

![](../images/source-p34-23.png)

![](../images/source-p34-24.png)

Figure 11: Neso-27B trajectories, each one on LIBERO-PRO Goal, Plus, and Enhance.

34

**TASK INPUT** ：Pick up the toy by 10 cm.

December 3, 2026

|1 Identify the toy<br>“The figurine is near the bowl, on the<br>left side of the table. … In the head<br>view, it's roughly center-left.”|2 Approach the toy<br>“move forward (+Y) and probably<br>slightly left (-X), and descend.”|3 Orient for grasping<br>“The orientation isn't fully top-down<br>… Let me set the rotation to [0, 90,<br>90] and move forward + down.”|4 Correct the approach<br>“move backward (-Y) and probably<br>slightly left (-X), then descend.”|
|---|---|---|---|
|**5 Align above the toy**<br>“The toy's body is centered …<br>descend … slightly forward.”|**6 Close the gripper**<br>“The toy is right below/between the<br>fingers. Next I should close the<br>gripper to grasp it, then lift up.”|**7 Confirm the grasp**<br>“In the wrist view, the toy is being<br>held between the fingers. … Next, I'll<br>lift it up more than 10 cm.”|**8 Final lift**<br>“The toy has been lifted … The<br>gripper moved from z=0.7739 to<br>z=0.9231, a lift of about 15 cm, which<br>is more than the required 10 cm.”|

![](../images/source-p35-1.png)

![](../images/source-p35-2.png)

![](../images/source-p35-3.png)

![](../images/source-p35-4.png)

**TASK INPUT** ：Stack the three bowls together.

|1 Plan the stack<br>“There are 3 bowls on the table. …<br>move the left arm to the estimated<br>bowl position, look with the wrist<br>camera, adjust, then grab.”|2 Move the base bowl<br>“The bowl is being held. … Let's<br>move the bowl to the center.”|3 Retry the rim grasp<br>“I closed the gripper inside the bowl<br>without catching the rim.”|4 Complete two bowls<br>“In the head view, the two bowls are<br>stacked — the held bowl has been<br>released and is sitting on top of bowl<br>2. … The stack looks aligned.”|
|---|---|---|---|
|**5 Approach the third bowl**<br>“In the head view, the right gripper is<br>positioned right above bowl 3. … The<br>bowl's center appears to be about<br>2-3 cm to the left of the gripper.”|**6 Retreat from reach limit**<br>“The retreat was successful … The<br>bowl is still being held. Next I'll try<br>lifting. … move_by [0, 0, 0.04].”|**7 Align above the stack**<br>“almost directly above the stack. …<br>To be safe, lower in increments of<br>about 4 cm and check.”|**8 Final stack**<br>“the 3-bowl stack is shown placed in<br>the center of the table, looking<br>concentric and upright.”|

![](../images/source-p35-5.png)

![](../images/source-p35-6.png)

![](../images/source-p35-7.png)

![](../images/source-p35-8.png)

![](../images/source-p35-9.png)

![](../images/source-p35-10.png)

![](../images/source-p35-11.png)

![](../images/source-p35-12.png)

![](../images/source-p35-13.png)

![](../images/source-p35-14.png)

![](../images/source-p35-15.png)

![](../images/source-p35-16.png)

**TASK INPUT** ：Complete the equation by selecting the correct missing number or operator and placing it on the pad, then reset the robot arm.

|1 Select tile 3<br>“_ + 8 = 11 → _ = 3. … So I need to<br>place the "3" tile on the empty pad.”|2 Approach the tile<br>“The "3" is now right below the<br>gripper … I need to lower it a bit<br>more … then close the gripper.”|3 Recognize a missed grasp<br>“So the tile was never grasped in the<br>first place! … So the grasp failed —<br>the gripper closed on nothing”|4 Secure the tile<br>“The gripper closed to 0.044 m (not<br>fully closed — it's hitting the tile!). …<br>Next, lift it up and check.”|
|---|---|---|---|
|**5 Lift off the table**<br>“The lift succeeded! … In the head<br>view, the blue "3" is now being held<br>in the air by the left arm”|**6 Place on the empty pad**<br>“The tile "3" has been placed on the<br>empty pad. … 3 + 8 = 11.”|**7 Check the placement**<br>“So the second grasp failed. … The<br>tile is still on the pad”|**8 Final placement and reset**<br>“Placed it on the empty pad … Both<br>arms are within the reset tolerance”|

![](../images/source-p35-17.png)

![](../images/source-p35-18.png)

![](../images/source-p35-19.png)

![](../images/source-p35-20.png)

![](../images/source-p35-21.png)

![](../images/source-p35-22.png)

![](../images/source-p35-23.png)

![](../images/source-p35-24.png)

Figure 12: Complete manipulation trajectories from Neso-27B on General Pick-up, Stack
Bowls, and Solve Equation tasks in RoboDojo.

35

**TASK INPUT** ：Sort the objects by category into the three baskets.

December 3, 2026

|1 Plan the categories<br>“cars (2), plush (2), cameras (3). …<br>Three baskets: white, blue, red.”|2 Lift the first car<br>“the car has lifted off the table and is<br>being carried by the left arm. … Next,<br>move to the white basket”|3 Reassess the grasp<br>“two failed grasp attempts, which<br>suggests there's a spatial mismatch<br>… where the gripper actually closes.”|4 Place the second car<br>“The white basket already has the<br>red car in it. … Next step: place the<br>beige car into the white basket.”|
|---|---|---|---|
|**5 Carry the second plush**<br>“The left arm is holding plushie #2 …<br>I need to move to the blue basket.”|**6 Sort the cameras**<br>“The second camera has been<br>released into the red basket. Next is<br>the third camera — the center one at<br>[0.040, -0.113, ~0.78].”|**7 Align the last camera**<br>“The camera is just below the<br>gripper, centered, and maybe slightly<br>forward. … I'll lower it by dz=-0.03.”|**8 Final sorting and reset**<br>“The left arm is also at home. … All<br>objects have been sorted”|

![](../images/source-p36-1.png)

![](../images/source-p36-2.png)

![](../images/source-p36-3.png)

![](../images/source-p36-4.png)

![](../images/source-p36-5.png)

![](../images/source-p36-6.png)

![](../images/source-p36-7.png)

![](../images/source-p36-8.png)

**TASK INPUT** ：Put car objects into the left basket, wooden_toy objects into the middle basket, and watch objects into the right basket, then reset the robot arm.

|1 Read the basket mapping<br>“Let's measure the surface points to<br>get accurate coordinates.”|2 Approach the first car<br>“The car is centered between the<br>fingers. … Next, lower it down to the<br>car. Move to z=0.78.”|3 Lift the car<br>“The car has been grasped — in the<br>head view, the white car is visible<br>hanging below the raised left arm …<br>Next, move to the left basket.”|4 Retry with a gradual lift<br>“The gripper closed at 0.0381 m —<br>pinched the car … Next, lift it up and<br>check with a gradual motion.”|
|---|---|---|---|
|**5 Approach a wooden toy**<br>“Now I can see two wooden toys in<br>the left wrist view. … Let me try to<br>grasp the central one.”|**6 Lower into the blue basket**<br>“the toy is positioned above the blue<br>basket, roughly centered, perhaps<br>slightly toward the front.”|**7 Release into the red basket**<br>“the watch has been released inside<br>the red basket … Next, I need to find<br>watch 2, which is still on the table.”|**8 Final sorting and reset**<br>“Both arms have returned … All<br>objects have been sorted”|

![](../images/source-p36-9.png)

![](../images/source-p36-10.png)

![](../images/source-p36-11.png)

![](../images/source-p36-12.png)

![](../images/source-p36-13.png)

![](../images/source-p36-14.png)

**TASK INPUT** ：Pick up the bottles and throw them into the dustbin, using handover when needed.
