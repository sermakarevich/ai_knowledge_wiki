# **Retrieving** **visual** **history** **from** **world** **coordinates.**

**Retrieving** **visual** **history** **from** **world** **coordinates.** Visual history provides appearance references for entities
whose current states are stored by the world engine. We
index completed video blocks by camera pose to retrieve
earlier views [46, 48]. The first frame supplies initial appearance, the preceding block supports local continuity, and
two retrieved blocks provide context beyond the recent window. The first frame comes from the real video in training
and from GPT-Image at inference. Current box conditions
and historical video enter the same attention operation, allowing the video model to use earlier appearance together
with updated spatial conditions. Figure 5 shows how NPCs
appear in new positions when the camera returns. For the
next block, we rank earlier blocks, excluding the preceding
one, by how close their camera positions and orientations
are to those of the next block. The two closest blocks are
supplied in chronological order, each keeping all of its latent tokens.

**4. Experiments**

We evaluate JiT-World as a pipeline that connects agentdriven world construction to streaming video generation.
We test whether the video model follows box conditions
(Section 4.2), whether boxes reduce construction cost compared with coarse meshes (Section 4.3), and whether world
changes persist outside the current view (Section 4.4), followed by ablations (Section 4.5).

**4.1. Implementation Details**

**Backbone** **and** **data.** We build the video model on
MiniMax-H3 [27]. We freeze the pretrained weights and

5

**(a) Roaming.** Turn around on a boardwalk, passing the sea view

**(a) Roaming.** Turn around on a boardwalk, passing the sea view **(b) Folding.** Fold a towel in half, then in half again

|2.5 s|3.5 s|4.5 s|5.5 s|
|---|---|---|---|
|||||
|||||

|0.0 s|5.7 s|11.3 s|17.0 s|
|---|---|---|---|
|||||
|||||

**(c) Throw and catch.** Two players toss a ball back and forth

**(c) Throw and catch.** Two players toss a ball back and forth **(d) Hand–object.** Place a cup on a coaster

|0.0 s|3.3 s|6.6 s|9.9 s|
|---|---|---|---|
|||||
|||||

|0.0 s|5.7 s|11.3 s|17.0 s|
|---|---|---|---|
|||||
|||||

**(e) State change.** Close a box lid over the object inside

**(e) State change.** Close a box lid over the object inside **(f) Social.** Hand a cup to another person

|0.0 s|5.7 s|11.3 s|17.0 s|
|---|---|---|---|
|||||
|||||

|0.0 s|5.7 s|11.3 s|17.0 s|
|---|---|---|---|
|||||
|||||

Figure 3. **Qualitative** **results** **across** **exploration** **and** **interaction** **cases.** Each case shows the 3D box world (top), projected 2D boxes
(middle), and generated video (bottom) at four times. The video model generates video in streaming blocks from the first frame, 2D box
conditions, text, and generated visual history. It receives no 3D box geometry directly.

Table 1. **Video** **model** **comparison** **on** **30** **scenes.** Methods share the initial frame. LingBot-World-Fast and SANA-WM use camera
trajectories. Other methods use 2D boxes. Higher is better for all columns. Light blue shading and bold text mark column maxima.

GPT Astra ratings (0–4) VBench-I2V

Aesthetic

quality

Background

consistency

Motion
smoothness

Quality

score

Visual
quality

Imaging

quality

Subject
consistency

Dynamic

degree

Method IoU

Action
completion

SolarRenderer [7] 0.422 2.93 2.47 76.02 58.80 88.56 91.12 99.22 53.33 **78.95**
LynnReal-Omni [26] 0.501 3.60 3.33 **77.84** 55.13 88.79 90.90 **99.26** 46.67 78.03
EdenLive [19] 0.512 2.60 2.47 75.60 **59.63** 89.08 **91.22** 99.20 33.33 77.33
LingBot-World-Fast [31] 0.140 2.47 2.27 74.76 56.98 87.89 89.65 98.48 53.33 77.43
SANA-WM [55] 0.131 1.53 2.00 74.33 55.33 88.02 90.59 98.63 **66.67** 78.61

JiT-World **0.691** **3.80** **3.53** 76.19 55.71 **90.05** 90.39 99.21 40.00 77.34

train LoRA adapters with rank 128 and scaling parameter
_α_ = 128 in the attention query, key, value, and output projections and the feed-forward layers. Videos are processed
at 832 _×_ 480 resolution. Our training set contains approximately 100,000 clips from Sekai [23], Sekai2 [15], and
OmniWorld [54]. Qwen3.8 provides scene descriptions and

object categories, and SetCon [50] tracks the corresponding instances. We convert the tracked masks into tight 2D
boxes and pair their trajectories and text descriptions with
the original videos. Training consists of three stages.

6

**Stage 1:** **Box-to-video adaptation.** We train the adapters
with a flow-matching objective to generate RGB video conditioned on the first frame, box-outline video, a global
prompt, and entity descriptions. The first frame provides an
appearance reference, while regional attention binds each
entity description to its box trajectory. This stage uses 124frame clips and a learning rate of 10 _[−]_ [4] with AdamW. It
establishes spatial and semantic control through the box interface before streaming adaptation.

**Stage** **2:** **Teacher-forcing** **adaptation.** We adapt the
box-conditioned model to causal generation in 17-frame
blocks [12, 17]. During training, the target block is conditioned on the first frame, the preceding ground-truth block,
and two complete earlier ground-truth blocks sampled from
the same recording. The preceding block is dropped with
probability 0 _._ 5 to encourage use of nonlocal history. This
stage trains the model to generate a new block from observed history. At inference, history consists of previously
generated blocks.

**Stage** **3:** **Distribution** **matching** **distillation.** We distill
the causal model to four denoising steps with DMD [45]
and timestep shift 3. The student and critic use a learning
rate of 10 _[−]_ [5], with five critic updates per student update. We
perturb retained history [47] with Gaussian noise.

**4.2. Main Results**

**Qualitative** **results.** The results in Figure 3 demonstrate
how JiT-World combines object-level control with detailed
visual generation across exploration and interaction. The
boxes communicate object positions and motion, while the
video model supplies detailed appearance and actions. For
example, the towel-folding case represents the changing object extent with boxes, leaving cloth shape and hand motion to generation. These sequences illustrate how the same
interface accommodates different interactions without detailed animated assets for each one. Supplementary Sec. F
shows more results.

**Video** **model** **comparison.** Table 1 compares JiT-World
with five video-generation baselines on 30 scenes. SolarRenderer [7], LynnReal-Omni [26], and EdenLive [19] receive the same 2D box conditions. LingBot-World-Fast [31]
and SANA-WM [55] accept camera trajectories, so they
serve as references for camera-controlled world models
rather than equal-condition baselines. IoU measures overlap between projected target boxes and Grounding DINO
detections [24] on moving tracks, sampled at 2 fps, with
missed detections scored zero. We use GPT Astra to rate
action completion and visual quality on a 0–4 scale from
anonymized frame sequences. We also report six VBenchI2V dimensions and the weighted quality score [18]. JiT

Table 2. **Output** **tokens** **per** **96-object** **scene.** We average
DeepSeek Flash’s first responses over 30 paired scenes. Both representations share the same scene brief and layout constraints.

Proxy Mean output tokens _↓_ Relative cost _↓_

3D box **981.0** 1 _._ 00 _×_
Three.js coarse mesh 11,214.3 11 _._ 43 _×_

Table 3. **Box-conditioning ablation** using bidirectional models.

VBench
quality score _↑_

Setting

Keyframe
geometric IoU _↑_

Box video only 0.874 **82.82**
Regional attention only 0.695 82.30
Both **0.960** 82.67

World obtains the highest IoU, action-completion rating,
and visual-quality rating, with a visual-quality rating of 3.53
compared with 3.33 for the strongest baseline. Its VBench
quality score is within 1.61 points of the best baseline.

**4.3. Benefit of Boxes as a Proxy**

**Lower construction cost.** On 30 paired 96-object scenes,
DeepSeek Flash uses 11 _._ 43 _×_ as many output tokens for
Three.js coarse meshes as for boxes (Table 2). During exploration, a chunk takes 1.52 s to construct with boxes and
14.09 s with coarse meshes on average, and box layouts also
score higher in layout plausibility (supplementary Sec. B).

**Preparing** **new** **regions** **ahead** **of** **the** **user.** The engine
projects boxes as soon as the layout is ready. In the forest example (Fig. 4), boxes are ready on arrival and coarse
meshes take another 7.69 s. Fast box construction lets the
system prepare new regions ahead of the user.

**Faster** **setup** **for** **open-ended** **interactions.** For lift-andcarry and tray handover, box setup takes 1.21 and 1.03 s.
Coarse meshes take 4.53 and 6.56 s (Fig. 4). The box interface combines planning by coding agents with fine-grained
motion generation by the video model.

**4.4. Out-of-Sight Dynamics**

In Fig. 5, the world engine keeps updating NPCs, a duck,
and a pedestrian after they leave the view. When the camera returns, the video model renders their updated positions
from the projected boxes. Supplementary Sec. A varies only
the NPC action within the same scene.

**4.5. Ablation Studies**

**Box** **conditioning.** We use bidirectional models for the
box-conditioning ablation. Removing regional attention
lowers keyframe IoU from 0.960 to 0.874, and removing the
box-outline video lowers it to 0.695, while VBench quality

7

**(a) Forest streaming.** Walk into a new 32 m _×_ 32 m forest region **(b) Interaction generation.** Generate a trajectory from an empty scene
Starting area New forest (64 objects) Lift and carry a box Hand over a tray

|Col1|Wait at boundary 0.00 s|
|---|---|
||Wait at boundary 7.69 s|

|Generation 1.21 s|Generation 1.03 s|
|---|---|
|Generation 4.53 s|Generation 6.56 s|

Figure 4. **Boxes versus coarse meshes as the construction interface.** Both representations are generated by the same LLM with shared
object lists, sizes, and constraints. (a) Waiting time at the boundary of a new 64-object forest region, with construction starting 16 m ahead.
(b) Time from the LLM request until the interaction trajectory and required assets are saved and checked.

**(a) An NPC steps onto a stone bench** **(b) An NPC walks to the red stool and stops**
Initial view Look away Look back Initial view Look away Look back

**(c) Duck drifts behind the planting island and reappears** **(d) Pedestrian walks right and out of the original view**
Initial view Look away Look back Initial view Look away Look back

Figure 5. **Out-of-sight dynamics.** When the camera returns, an NPC is standing on the stone bench in (a), and another has stopped next to
the red stool in (b). The duck in (c) continues behind a planting island and reappears. The pedestrian in (d) walks into the side view and is
outside the frame when the camera turns back. Please refer to supplementary material for more visualizations.

![](../images/source-p8-1.png)

![](../images/source-p8-2.png)

![](../images/source-p8-3.png)

![](../images/source-p8-4.png)

![](../images/source-p8-5.png)

![](../images/source-p8-6.png)

![](../images/source-p8-7.png)

![](../images/source-p8-8.png)

![](../images/source-p8-9.png)

![](../images/source-p8-10.png)

Table 4. **History retrieval ablation.** Random and pose-based retrieval add two earlier blocks to the previous block.

History IoU _↑_ DINO _↑_ LPIPS _↓_ PSNR _↑_ SSIM _↑_

Random history 0.543 0.746 0.237 17.82 0.450
Previous block only **0.600** 0.711 0.275 16.85 0.397
Pose-based retrieval 0.592 **0.825** **0.154** **20.10** **0.504**

changes by at most 0.37 points (Tab. 3). The box-outline
video provides most of the spatial control. Regional attention enables finer-grained control by letting text descriptions specify which object appears in each box region and
how it looks.
