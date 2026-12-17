> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Supplementary Material: Out-of-Sight Persistence, Box Construction Cost, Mesh Ambiguity, Video Timing, and Camera Control

**In one sentence:** The supplement shows that JiT-World keeps events in an explicit persistent world state rather than in generated pixels, that 3D boxes construct worlds far more cheaply and plausibly than coarse meshes and avoid the mesh follow-vs-correct ambiguity, and that the resulting box-only conditioning still supports fast streaming video and diverse camera control.

## Key points
- Out-of-view actions persist: with the initial image and camera path fixed and only the NPC action varied while the camera looks away, the view on return shows that action's outcome even though no generated frame showed the action and the retrieved history still shows the scene before it (Figure S1).
- Boxes are much cheaper to construct: across 12 exploration scenes with DeepSeek Flash as the world construction agent, boxes cut single-chunk latency from 14.09 s for coarse meshes to 1.52 s and used 39% fewer input tokens and 95% fewer output tokens on the recorded layouts, pooled over 1,771 chunks.
- Box layouts also score higher: GPT-6.1 Sol scored anonymized layouts on 0–5 prompt-adherence and layout-plausibility rubrics, and boxes scored higher on both, because a few size-and-pose parameters avoid mesh-assembly errors such as misaligned joints and unintended part intersections.
- A coarse mesh is ambiguous by representation: the same geometry mixes intended appearance the video should follow exactly with placeholder geometry it should correct, and nothing marks which is which — in the castle/hands/horse example, a mesh-conditioned model keeps the castle but also copies the mitten-shaped hands, the wrong horse head and back, and the stiff blocky herd.
- Boxes remove that ambiguity because they state only position, extent, and motion (where an entity is and how large it is), carry the same meaning in training and at inference, and leave everything inside the box to the video model, preserving the video model's generative capability rather than reducing it to a quality enhancer for rendered geometry.
- Video generation is blockwise and fast: across four GPUs, a 17-frame block at 832 × 480 with four denoising steps takes 1.255 s total (1.143 s denoise + 0.112 s decode; stated as 1.26 s in prose), rendering successive world-engine updates as the user explores and interacts.
- Camera control needs no camera poses: conditioning on the first frame, projected 2D boxes, text prompt, and entity descriptions alone — box changes over time are the only camera-motion cue — produces Hitchcock/dolly zooms, snap zoom, vehicle rigs, arc/tracking/helicopter shots, frozen and locked-off shots, and fast-moving highway traffic.

---
## Supplementary Overview

The supplement states its scope directly: it examines how JiT-World supports open-ended exploration and persistent interaction; shows how "actions taken out of sight affect what the user sees on return"; evaluates the cost and spatial quality of world construction; shows how coarse mesh proxies mix intended geometry and placeholder geometry; measures video generation time; and shows diverse camera control and filming techniques achieved with 2D boxes alone.

## A. Different NPC Actions in the Same Scene

"In JiT-World, the world state determines what happens outside the camera's view" (Figure S1). The control is exact: in each scene the initial image and camera path are kept fixed and only the NPC action — which takes place while the camera looks away — is varied. On return, each sequence shows the outcome of its own action, "although no generated frame showed the action and the retrieved history still shows the scene before it."

The six actions shown are: **move the bench right** / **carry the blue box left of the stool**; **walk to the right of the bench** / **walk to the back of the blue box**; and **raise a hand** / **bend toward the blue box**. The conclusion stated is that JiT-World "keeps what happens in an explicit, persistent world state rather than in the generated pixels, so events that take place out of view still determine what the user sees."

![Figure S1: NPC actions across a camera turn — initial view, side view while the camera looks away, and view after return](images/source-p12-1.png)

*Figure S1. NPC actions across a camera turn. Each sequence shows the initial view, the side view while the camera looks away, and the view after the return. Sequences in the same scene share the initial image and camera path and differ only in the action.*

## B. Incremental World Construction

**Setup.** DeepSeek Flash is the world construction agent. Boxes and coarse meshes are evaluated in 12 exploration scenes, measuring single-chunk construction latency, token budget, and generated-scene layout quality. GPT-6.1 Sol scores anonymized layouts on two 0–5 scales:

- **Prompt adherence:** 0 = missing the core request; 5 = meeting all substantive requirements.
- **Layout plausibility:** 0 = unusable; 5 = no evident issues, considering support, unintended intersections, object scale, and spatial organization and accessibility.

**Result (Table S1).** "Boxes reduce construction latency and token use while preserving spatial layout quality" — in fact scoring higher on both rubrics, while mesh layouts lose points to misassembled parts:

| Metric | 3D boxes | Coarse mesh |
|---|---|---|
| Single-chunk latency | 1.52 s | 14.09 s |
| Input tokens | 39% fewer than coarse mesh | reference |
| Output tokens | 95% fewer than coarse mesh | reference |
| Prompt adherence (0–5) | higher | lower |
| Layout plausibility (0–5) | higher | lower |

*Table S1 caption: "Representation cost and layout quality from scratch. Token counts are pooled over 1,771 chunks across 12 scenes. Latency is averaged over chunks with at least six objects. 3D boxes cost substantially less to construct than coarse meshes and score higher in prompt adherence and layout plausibility." The prose quantifies the latency and token reductions; it does not state the absolute 0–5 scores.*

The mechanism given is compactness: "Each box encodes an object's size and pose with a few parameters," which "reduces the amount of geometry the agent must generate and avoids mesh assembly errors such as misaligned joints and unintended intersections between parts."

**Growth along a route (Figure S2).** Two box worlds expand as the user walks, each follow-camera frame paired with a top-down map at the same walking distance (pale line = route, green tiles = built chunks, yellow sector = current view; counts = all chunks built by that point):

| World | Stage 1 | Stage 2 | Stage 3 |
|---|---|---|---|
| (a) Snow station | 4 m · 12 chunks | 36 m · 40 chunks | 77 m · 71 chunks |
| (b) Grassland to lake | 9 m · 22 chunks | 105 m · 103 chunks | 153 m · 139 chunks |

## C. Ambiguity of Coarse Mesh Proxies

**The defect.** A coarse mesh encodes two kinds of content in the same geometry: intended appearance "which the video should follow exactly," and placeholder geometry the agent "could only approximate, which the video should correct." "Nothing in the mesh indicates which is which." A 2D box has no such ambiguity, since it "specifies only position, extent, and motion and leaves everything inside it to the video model."

**Defining example (Figure S3).** One first-person ride contains both kinds at once:

| Region | User instruction | Mesh status | Following the mesh produces |
|---|---|---|---|
| Castle on the horizon | "Keep the castle as modeled." | Final design; follow exactly | Kept as the user wants |
| Rider's hands | "Real hands on a real horse." | Rough approximation | Mitten-shaped hands copied |
| Horse being ridden | "Real hands on a real horse." | Rough approximation | Wrong head and back, blocky horse |
| Herd beside the rider | "Horses galloping beside me." | Rough approximation | Stiff, blocky herd copied |

GPT Image generated both comparison rows: the middle row from the coarse mesh, the bottom row from boxes and their regional descriptions only. Even a top-tier generative model, conditioned to follow the mesh, "treats both alike." With boxes, "the boxes and descriptions specify where and what to generate, leaving detailed shapes to the model."

**Why it is a representation defect, not a model defect.** Mesh–video training pairs "teach a model to follow the mesh, but they do not teach it to distinguish geometry that should be kept from geometry that only roughly approximates the intended content," and at inference agents approximate geometry in ways the training pairs do not cover. Making meshes precise enough to remove the ambiguity "would require agents to model detailed geometry, which is the cost that just-in-time construction avoids." Boxes mean the same in training (tracked from real videos) and at inference (written by agents): "Boxes also preserve much of the video model's own generative capability, rather than reducing it to a quality enhancer for rendered geometry."

## D. Video Model Inference Time

In a deployment distributed across four GPUs, JiT-World's video model "generates a 17-frame block in 1.26 s" (Table S2), rendering successive world-engine updates as the user explores and interacts — a blockwise design presented as "a foundation for real-time, closed-loop world generation."

| Method | Denoise (s) | Decode (s) | Total (s) |
|---|---|---|---|
| SolarRenderer | 0.959 | 0.199 | 1.158 |
| JiT-World | 1.143 | 0.112 | 1.255 |

*Table S2. Generation time per 17-frame block. Mean time at 832 × 480 with four denoising steps, including denoising and decoding. JiT-World's prose figure of 1.26 s is the rounded 1.255 s total; its decode stage (0.112 s) is faster than SolarRenderer's (0.199 s) while its denoise stage is slower (1.143 s vs 0.959 s).*

## E. Camera Control with 2D Boxes

"The video model is not given camera poses." Its conditions are the first frame, the projected 2D boxes, the text prompt, and the entity descriptions, so "changes in the boxes over time provide the only cue for camera motion." The camera path and field of view are set in the 3D box world; the video model sees only the projected 2D boxes, the first frame, and the text.

- **Figure S4 — rigs and lenses:** (a) vehicle rig, (b) snap zoom, (c) dolly zoom pulling back, (d) dolly zoom pushing in, (e) dolly zoom in a temple. The text also names the Hitchcock zoom among the camera moves generated.
- **Figure S5 — moving cameras and moving subjects:** (a) frozen moment, (b) arc shot, (c) tracking shot, (d) helicopter tracking shot, (e) locked-off shot.
- Fast-moving scenes such as highway traffic are also shown as achievable through 2D boxes alone.

## F. Additional Visualizations

- **Figure S6 — box trajectories guide manipulation:** (a) *Hand–object:* pick up a picture frame and set it upright; (b) *Carrying:* move a crate to nearby ground (oblique view); (c) *Throw and catch:* toss a ball to another person; (d) *Throw and bounce:* throw a ball onto the ground. Shown alongside the 3D box world and projected 2D boxes.
- **Figure S7 — exploration and out-of-sight dynamics:** (a) occlusion — a cart passes behind a stone partition; (b) occlusion — a ball rolls behind a hedge; (c) look away — a ball rolls behind a hedge while the camera is away; (d) out of view — a pedestrian crosses a courtyard, out of the initial view; (e) NPC task — an NPC moves a flowerpot while the camera is away; (f) roaming — walk a greenhouse aisle, glancing right then left. The camera stays fixed in (a)–(b) and turns away and back in (c)–(e); in (f) the frames show the start, the glances right and left, and the final view. "All cases select two generated history blocks by camera pose."
- **Figure S8 — roaming** (frames at 0.0 s, 3.3 s, 6.6 s, 9.9 s): covered walkway looking right; orchard walking straight; coastal dunes walking straight; harbor path looking left; rock valley trail; dune station; lakeside park.
- **Figure S9 — on-screen NPC interactions** (same 0.0–9.9 s sampling): man approaching a flowerpot; woman pushing a barrel; golden retriever playing with a ball; rabbit eating a carrot; lamb walking around a feed box; goat eating from a trough.
- **Figure S10 — off-screen NPC interactions:** the camera turns to a side view and then returns (before turn 1.0 s; looking away 5.5 s; after return 9.9 s). In the lamb panel, the lamb reappears on the other side of the wooden box, and the cat and ball appear at updated positions.

The supplement closes by stating the belief that JiT-World is a promising approach to just-in-time world modeling, "with coding agents building and updating open-ended worlds on demand."

**Covers:** Supplementary Material, Sections A–F with Tables S1–S2 and Figures S1–S10 (chunk pp. 12–20).
