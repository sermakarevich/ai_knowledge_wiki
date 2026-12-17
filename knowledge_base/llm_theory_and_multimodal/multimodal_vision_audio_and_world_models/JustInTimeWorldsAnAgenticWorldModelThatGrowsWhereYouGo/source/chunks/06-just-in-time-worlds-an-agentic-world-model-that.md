# **Just-in-Time Worlds: An Agentic World Model That Grows Where You Go** Supplementary Material

## **Just-in-Time Worlds: An Agentic World Model That Grows Where You Go** Supplementary Material



**Supplementary Overview**

This supplement examines how JiT-World supports openended exploration and persistent interaction. We show how
actions taken out of sight affect what the user sees on return,
evaluate the cost and spatial quality of world construction,
show how coarse mesh proxies mix the intended geometry
and placeholder geometry, measure video generation time,
and show diverse camera control and filming techniques
achieved with 2D boxes alone. Additional visualizations
illustrate the framework across a range of scenes and interactions.


**A. Different NPC Actions in the Same Scene**

In JiT-World, the world state determines what happens outside the camera’s view, as demonstrated in Figure S1. In
each scene, we keep the initial image and camera path fixed
and vary only the NPC action, which takes place while the
camera looks away. When the camera returns, each sequence shows the outcome of its own action, although no
generated frame showed the action and the retrieved history
still shows the scene before it. This shows that JiT-World
keeps what happens in an explicit, persistent world state
rather than in the generated pixels, so events that take place
out of view still determine what the user sees.


**B. Incremental World Construction**

We use DeepSeek Flash as our world construction agent and
evaluate boxes and coarse meshes in 12 exploration scenes.
For both representations, we measure single-chunk construction latency, token budget, and the quality of the generated scene layout. We use GPT-6.1 Sol to score anonymized
layouts using a simple rubric with two 0–5 scales. Prompt
adherence ranges from missing the core request (0) to meeting all substantive requirements (5). Layout plausibility
ranges from unusable (0) to having no evident issues (5),
considering support, unintended intersections, object scale,
and spatial organization and accessibility.

Boxes reduce construction latency and token use while
preserving spatial layout quality. Compared with coarse
meshes, boxes cut single-chunk latency from 14.09 s to
1.52 s and use 39% fewer input tokens and 95% fewer output tokens on the recorded layouts (Tab. S1). Each box encodes an object’s size and pose with a few parameters. This
compact description reduces the amount of geometry the
agent must generate and avoids mesh assembly errors such
as misaligned joints and unintended intersections between
parts. Because they avoid these errors, box layouts also



Table S1. **Representation cost and layout quality from scratch.**
Token counts are pooled over 1,771 chunks across 12 scenes. Latency is averaged over chunks with at least six objects. 3D boxes
cost substantially less to construct than coarse meshes and score
higher in prompt adherence and layout plausibility.


Metric 3D boxes Coarse mesh


score higher on prompt adherence and spatial plausibility,
while mesh layouts lose points to misassembled parts. Figure S2 shows how two box worlds expand along the user’s
route.


**C. Ambiguity of Coarse Mesh Proxies**


In this section, we present an example of the ambiguity that
existing proxy representations such as coarse meshes. A
coarse mesh encodes two kinds of content in the same geometry. Some of it is the intended appearance, which the
video should follow exactly. The rest is a placeholder that
the agent could only approximate, which the video should
correct. Nothing in the mesh indicates which is which. A
2D box does not have this ambiguity, since it specifies only
position, extent, and motion and leaves everything inside it
to the video model.

Figure S3 shows both kinds in one first-person ride. The
user wants the castle on the horizon to follow the given geometry, whereas the rider’s mitten-shaped hands, the blocky
horse being ridden, and the blocky herd only roughly approximate real hands, a real horse, and a galloping herd. A
generative model conditioned to follow the mesh treats both
alike. It keeps the castle as the user wants, and it also copies
the mitten-shaped hands, the wrong head and back of the
ridden horse, and the stiff, blocky herd. We use GPT Image to generate both the middle and bottom rows of Fig. S3.
GPT Image receives the coarse mesh for the middle row and
only boxes and their corresponding regional descriptions for
the bottom row. The results show that even a top-tier generative model faces this ambiguity when conditioned on a
coarse mesh. The boxes and descriptions specify where and
what to generate, leaving detailed shapes to the model and
avoiding the ambiguity of which proxy geometry to follow
and which to correct.

This ambiguity lies in the representation, not in a partic


12



![](../images/source-p12-1.png)

Initial view Look away Look back Initial view Look away Look back
Move the bench right Carry the blue box left of the stool


Walk to the right of the bench Walk to the back of the blue box


Raise a hand Bend toward the blue box


Figure S1. **NPC actions across a camera turn.** Each sequence shows the initial view, the side view while the camera looks away, and the
view after the return. Sequences in the same scene share the initial image and camera path and differ only in the action.



![](../images/source-p13-1.png)

![](../images/source-p13-2.png)

![](../images/source-p13-3.png)

![](../images/source-p13-4.png)

![](../images/source-p13-5.png)

![](../images/source-p13-6.png)

![](../images/source-p13-7.png)

![](../images/source-p13-8.png)

![](../images/source-p13-9.png)

Table S2. **Generation** **time** **per** **17-frame** **block.** Mean time at
832 _×_ 480 with four denoising steps, including denoising and decoding.


Method Denoise (s) Decode (s) Total (s)

SolarRenderer 0.959 0.199 1.158
JiT-World 1.143 0.112 1.255


ular renderer. Mesh–video training pairs teach a model to
follow the mesh, but they do not teach it to distinguish geometry that should be kept from geometry that only roughly
approximates the intended content. At inference, agents
approximate geometry in ways that the training pairs do
not cover, so the model has no basis for deciding what
to correct. Making meshes precise enough to remove the
ambiguity would require agents to model detailed geometry, which is the cost that just-in-time construction avoids.
Boxes carry the same meaning in training and at inference:
boxes tracked from real videos and boxes written by agents
both state only where an entity is and how large it is. The
video model therefore never has to infer which part of its
input to correct. Boxes also preserve much of the video
model’s own generative capability, rather than reducing it
to a quality enhancer for rendered geometry.


**D. Video Model Inference Time**


In a distributed deployment across four GPUs, JiT-World’s
video model generates a 17-frame block in 1.26 s (Tab. S2).
It renders successive updates from the world engine as the
user explores and interacts. This blockwise design provides
a foundation for real-time, closed-loop world generation.



![](../images/source-p13-10.png)

![](../images/source-p13-11.png)

![](../images/source-p13-12.png)

![](../images/source-p13-13.png)

![](../images/source-p13-14.png)

![](../images/source-p13-15.png)

![](../images/source-p13-16.png)

![](../images/source-p13-17.png)

![](../images/source-p13-18.png)

**E. Camera Control with 2D Boxes**

The video model is not given camera poses. Its conditions
are the first frame, the projected 2D boxes, the text prompt,
and the entity descriptions, so changes in the boxes over
time provide the only cue for camera motion. We show
results of filming techniques controlled through 2D boxes
in Figs. S4 and S5. The model generates a range of camera moves, including the Hitchcock zoom, and fast-moving
scenes such as highway traffic.


**F. Additional Visualizations**

Figures S6 and S7 show additional visualizations alongside
the 3D box world and projected 2D boxes. Figures S8, S9,
and S10 provide further examples of roaming, on-screen
NPC interactions, and off-screen NPC interactions, respectively. We believe JiT-World offers a promising approach
to just-in-time world modeling, with coding agents building
and updating open-ended worlds on demand.



13

**(a) Snow station**


4 m _·_ 12 chunks 36 m _·_ 40 chunks 77 m _·_ 71 chunks

**(b) Grassland to lake**


9 m _·_ 22 chunks 105 m _·_ 103 chunks 153 m _·_ 139 chunks


Figure S2. **Box** **worlds** **and** **construction** **maps** **during** **exploration.** Each follow-camera frame is paired with a top-down map at the
same walking distance. The pale line shows the route, green tiles show built chunks, and the yellow sector shows the current view. The
counts report all chunks built by that point. See the supplementary webpage for a visualization of the construction process.


**User:** _“Keep the castle as modeled.”_ **User:** _“Real hands on a real horse.”_ **User:** _“Horses galloping beside me.”_



![](../images/source-p14-1.png)

![](../images/source-p14-2.png)

![](../images/source-p14-3.png)

![](../images/source-p14-4.png)

![](../images/source-p14-5.png)



![](../images/source-p14-6.png)

![](../images/source-p14-7.png)

![](../images/source-p14-8.png)

![](../images/source-p14-9.png)

![](../images/source-p14-10.png)

![](../images/source-p14-11.png)

![](../images/source-p14-12.png)

![](../images/source-p14-13.png)

![](../images/source-p14-14.png)



![](../images/source-p14-15.png)



![](../images/source-p14-16.png)

![](../images/source-p14-17.png)

![](../images/source-p14-18.png)

![](../images/source-p14-19.png)

![](../images/source-p14-20.png)

![](../images/source-p14-21.png)

Figure S3. **The same coarse mesh carries different user intents.** Each column shows one region of the same first-person ride. The mesh
is the final design for the castle but only a rough approximation of the hands and the horses. The results following the mesh (middle row)
treat all three alike. The bottom row shows the results the user wants, which are generated from box inputs of the same scene.


14

**(a) Vehicle rig**


**(b) Snap zoom**


**(c) Dolly zoom, pulling back**


**(d) Dolly zoom, pushing in**


**(e) Dolly zoom in a temple**


Figure S4. **Camera control with 2D boxes:** **rigs and lenses.** The camera path and field of view are set in the 3D box world, and the video
model sees only the projected 2D boxes, the first frame, and the text.


15



![](../images/source-p15-1.png)

![](../images/source-p15-2.png)

![](../images/source-p15-3.png)

![](../images/source-p15-4.png)

![](../images/source-p15-5.png)

![](../images/source-p15-6.png)

![](../images/source-p15-7.png)

![](../images/source-p15-8.png)

![](../images/source-p15-9.png)

![](../images/source-p15-10.png)

![](../images/source-p15-11.png)

![](../images/source-p15-12.png)

![](../images/source-p15-13.png)

![](../images/source-p15-14.png)

![](../images/source-p15-15.png)

![](../images/source-p15-16.png)

![](../images/source-p15-17.png)

![](../images/source-p15-18.png)

![](../images/source-p15-19.png)

![](../images/source-p15-20.png)

**(a) Frozen moment**


**(b) Arc shot**


**(c) Tracking shot**


**(d) Helicopter tracking shot**


**(e) Locked-off shot**


Figure S5. **Camera control with 2D boxes:** **moving cameras and moving subjects.**


16



![](../images/source-p16-1.png)

![](../images/source-p16-2.png)

![](../images/source-p16-3.png)

![](../images/source-p16-4.png)

![](../images/source-p16-5.png)

![](../images/source-p16-6.png)

![](../images/source-p16-7.png)

![](../images/source-p16-8.png)

![](../images/source-p16-9.png)

![](../images/source-p16-10.png)

![](../images/source-p16-11.png)

![](../images/source-p16-12.png)

![](../images/source-p16-13.png)

![](../images/source-p16-14.png)

![](../images/source-p16-15.png)

![](../images/source-p16-16.png)

![](../images/source-p16-17.png)

![](../images/source-p16-18.png)

![](../images/source-p16-19.png)

![](../images/source-p16-20.png)

**(a) Hand–object.** Pick up a picture frame and set it upright **(b) Carrying.** Move a crate to nearby ground (oblique view)


**(c) Throw and catch.** Toss a ball to another person **(d) Throw and bounce.** Throw a ball onto the ground


Figure S6. **Additional visualizations.** Box trajectories guide object manipulation and movement through the scene.



![](../images/source-p17-1.png)

![](../images/source-p17-2.png)

**(a) Occlusion.** A cart passes behind a stone partition



![](../images/source-p17-3.png)

![](../images/source-p17-4.png)

**(a) Occlusion.** A cart passes behind a stone partition **(b) Occlusion.** A ball rolls behind a hedge




|0.0 s|3.5 s|5.5 s|9.9 s|
|---|---|---|---|
|||||
|||||


|0.0 s|3.5 s|5.5 s|9.9 s|
|---|---|---|---|
|||||
|||||



**(c) Look away.** A ball rolls behind a hedge while the camera is away



**(c) Look away.** A ball rolls behind a hedge while the camera is away **(d) Out of view.** A pedestrian crosses a courtyard, out of the initial view




|0.0 s|4.5 s|7.0 s|9.9 s|
|---|---|---|---|
|||||
|||||


|0.0 s|4.5 s|6.0 s|9.9 s|
|---|---|---|---|
|||||
|||||



**(e) NPC task.** An NPC moves a flowerpot while the camera is away



**(e) NPC task.** An NPC moves a flowerpot while the camera is away **(f) Roaming.** Walk a greenhouse aisle, glancing right then left




|0.0 s|7.0 s|14.0 s|17.0 s|
|---|---|---|---|
|||||
|||||


|0.0 s|5.3 s|7.8 s|9.9 s|
|---|---|---|---|
|||||
|||||



Figure S7. **Exploration and out-of-sight dynamics.** Rows follow Fig. S6. The camera stays fixed in (a) and (b) and turns away and back
in (c)–(e). In (f), the four frames show the start, the glances right and left, and the final view. All cases select two generated history blocks
by camera pose.


17

0.0 s 3.3 s 6.6 s 9.9 s

**Covered walkway, looking right**


**Orchard, walking straight**


**Coastal dunes, walking straight**


**Harbor path, looking left**


**Rock valley trail**


**Dune station**


**Lakeside park**


Figure S8. **Additional visualizations of roaming generated by JiT-World.**


18



![](../images/source-p18-1.png)

![](../images/source-p18-2.png)

![](../images/source-p18-3.png)

![](../images/source-p18-4.png)

![](../images/source-p18-5.png)

![](../images/source-p18-6.png)

![](../images/source-p18-7.png)

![](../images/source-p18-8.png)

![](../images/source-p18-9.png)

![](../images/source-p18-10.png)

![](../images/source-p18-11.png)

![](../images/source-p18-12.png)

![](../images/source-p18-13.png)

![](../images/source-p18-14.png)

![](../images/source-p18-15.png)

![](../images/source-p18-16.png)

![](../images/source-p18-17.png)

![](../images/source-p18-18.png)

![](../images/source-p18-19.png)

![](../images/source-p18-20.png)

![](../images/source-p18-21.png)

![](../images/source-p18-22.png)

![](../images/source-p18-23.png)

![](../images/source-p18-24.png)

![](../images/source-p18-25.png)

![](../images/source-p18-26.png)

![](../images/source-p18-27.png)

![](../images/source-p18-28.png)

0.0 s 3.3 s 6.6 s 9.9 s

**Man approaching a flowerpot**


**Woman pushing a barrel**


**Golden retriever playing with a ball**


**Rabbit eating a carrot**


**Lamb walking around a feed box**


**Goat eating from a trough**


Figure S9. **On-screen NPC interactions.** JiT-World supports interactions with scene objects for different types of NPCs.


19



![](../images/source-p19-1.png)

![](../images/source-p19-2.png)

![](../images/source-p19-3.png)

![](../images/source-p19-4.png)

![](../images/source-p19-5.png)

![](../images/source-p19-6.png)

![](../images/source-p19-7.png)

![](../images/source-p19-8.png)

![](../images/source-p19-9.png)

![](../images/source-p19-10.png)

![](../images/source-p19-11.png)

![](../images/source-p19-12.png)

![](../images/source-p19-13.png)

![](../images/source-p19-14.png)

![](../images/source-p19-15.png)

![](../images/source-p19-16.png)

![](../images/source-p19-17.png)

![](../images/source-p19-18.png)

![](../images/source-p19-19.png)

![](../images/source-p19-20.png)

![](../images/source-p19-21.png)

![](../images/source-p19-22.png)

![](../images/source-p19-23.png)

![](../images/source-p19-24.png)

Before turn (1.0 s) Looking away (5.5 s) After return (9.9 s)

**(a) Lamb walks around a wooden box**


3D world


2D boxes


Generated


3D world


2D boxes


Generated


Figure S10. **Off-screen NPC interactions.** The camera turns to a side view and then returns. The lamb reappears on the other side of the
wooden box, and the cat and ball appear at updated positions.


20



![](../images/source-p20-1.png)

![](../images/source-p20-2.png)

![](../images/source-p20-3.png)

![](../images/source-p20-4.png)

![](../images/source-p20-5.png)

![](../images/source-p20-6.png)

![](../images/source-p20-7.png)

![](../images/source-p20-8.png)

![](../images/source-p20-9.png)

![](../images/source-p20-10.png)

![](../images/source-p20-11.png)

![](../images/source-p20-12.png)

![](../images/source-p20-13.png)

![](../images/source-p20-14.png)

![](../images/source-p20-15.png)

![](../images/source-p20-16.png)

![](../images/source-p20-17.png)

![](../images/source-p20-18.png)
