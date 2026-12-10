# |1 Plan the bottle transfers<br>“pick up

|1 Plan the bottle transfers<br>“pick up each bottle and throw it into<br>the dustbin. … the dustbin might be<br>out of reach of one arm”|2 Locate the yellow bottle<br>“Yellow bottle is currently lying down:<br>center of body is approximately<br>[-0.2425, -0.146, 0.8135].”|3 Check the first drop<br>“The bottle appears to be inside the<br>bin! … the bottle is no longer visible<br>in the head view (it's inside the bin).”|4 Lift the pink bottle<br>“Grasp successful — in the head<br>view, the pink bottle is dangling<br>below the gripper, lifted off the table<br>… Next, transport it to the bin.”|
|---|---|---|---|
|**5 Prepare for handover**<br>“The bottle is now being held …<br>move toward the center”|**6 Detect a missed grasp**<br>“The left arm's gripper is closed and<br>empty. … So the grasp failed.”|**7 Lift the last bottle**<br>“The lift succeeded — the gripper<br>reading is still 0.0542 m (holding), …<br>the green bottle is clearly being held<br>up by the left arm.”|**8 Final bottle placement**<br>“All 4 bottles are inside the bin …<br>confirmed via the left_wrist image”|

![](../images/source-p36-15.png)

![](../images/source-p36-16.png)

![](../images/source-p36-17.png)

![](../images/source-p36-18.png)

![](../images/source-p36-19.png)

![](../images/source-p36-20.png)

![](../images/source-p36-21.png)

![](../images/source-p36-22.png)

![](../images/source-p36-23.png)

![](../images/source-p36-24.png)

Figure 13: Complete manipulation trajectories from Neso-27B w/ depth plugin on Classify
Objects, Classify by Language, and Put Bottles in Dustbin tasks in RoboDojo.

36

**TASK INPUT** ：Pick up the bowl on the left and stack it on the bowl on the right.

December 3, 2026

|1 Input & choose the bowl<br>“move the left arm toward the left<br>bowl in small steps and observe.”|2 Approach the rim<br>“I need to move forward a bit more<br>and downward to reach the rim.”|3 Retry with smaller steps<br>“The move wasn't applied … Let me<br>try smaller moves: first just<br>downward, or just forward.”|4 Align with the rim<br>“The gripper is open (0.6). Next, I'll<br>close the gripper and grab the rim.”|
|---|---|---|---|
|**5 Grasp the rim**<br>“the left arm is holding the bowl.<br>Next, I'll lift the bowl up off the table.”|**6 Lift and transport**<br>“The bowl is clearly off the table. …<br>move the bowl above the right bowl.”|**7 Align above the right bowl**<br>“The bowl being held is now almost<br>directly above the right bowl.”|**8 Lower into place**<br>“Move -y 0.05 and lower it by 0.1.”|

![](../images/source-p37-1.png)

![](../images/source-p37-2.png)

![](../images/source-p37-3.png)

![](../images/source-p37-4.png)

**TASK INPUT** ：Pick up the orange and place it in the container.

|1 Input & choose a container<br>“Both the basket and the bowl would<br>work. … Let's use the bowl.”|2 Approach the orange<br>“The gripper is open. The orange<br>appears to be slightly to the left of<br>the gripper center.”|3 Align the gripper<br>“I'll move [0.03, -0.02, -0.02].”|4 Grasp the orange<br>“the orange is visible between the<br>fingers. It looks like it's grasped.”|
|---|---|---|---|
|**5 Lift and transport**<br>“The orange is being held … I need<br>to move it to the bowl.”|**6 Simplify the movement**<br>“IK is failing … Let me try smaller,<br>single-axis moves.”|**7 Position above the bowl**<br>“I need to lower it into the bowl.”|**8 Lower into the bowl**<br>“The orange is now inside the bowl<br>… The gripper is still holding it.”|

![](../images/source-p37-5.png)

![](../images/source-p37-6.png)

![](../images/source-p37-7.png)

![](../images/source-p37-8.png)

![](../images/source-p37-9.png)

![](../images/source-p37-10.png)

![](../images/source-p37-11.png)

![](../images/source-p37-12.png)

![](../images/source-p37-13.png)

![](../images/source-p37-14.png)

![](../images/source-p37-15.png)

![](../images/source-p37-16.png)

**TASK INPUT** ：Grasp the red cooking pot … lift it at least 10 cm above its initial height. … Keep holding the pot steadily … do not release it.

|1 Input & choose the arm<br>“Let me move the right arm forward<br>and toward the center, then check.”|2 Approach the pot<br>“Move the right arm down by 0.1 m.”|3 Align around the pot<br>“the pot is between the fingers. …<br>Let me close the right gripper.”|4 Test the grasp<br>“It might be grasping the rim. … I'll lift<br>the right arm up by 0.1 m.”|
|---|---|---|---|
|**5 Lift the pot**<br>“The pot is now being held … The<br>task requires lifting the pot at least 10<br>cm above its initial height.”|**6 Check the lift**<br>“In the third-person view, the pot is<br>clearly lifted off the table and is being<br>held by the right gripper.”|**7 Keep the pot in view**<br>“I need to be careful not to lift it so<br>high that it goes out of the camera's<br>view or hits something.”|**8 Hold the pot steady**<br>“the pot is suspended well above the<br>table, held by the right gripper.”|

![](../images/source-p37-17.png)

![](../images/source-p37-18.png)

![](../images/source-p37-19.png)

![](../images/source-p37-20.png)

![](../images/source-p37-21.png)

![](../images/source-p37-22.png)

![](../images/source-p37-23.png)

![](../images/source-p37-24.png)

Figure 14: Complete manipulation trajectories from Neso-27B on Bowl Stacking, Orange
Placement into a Container, and Red Pot Lifting in real world.

37
