> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Just-in-Time Worlds: An Agentic World Model That Grows Where You Go — Intermediate

## The problem

A world that grows where you go must satisfy three requirements at the same time. Each new region must be finished before
the user arrives, so construction has to run ahead of movement. The consequences of user and non-player character (NPC)
actions must be preserved, so looking away and returning cannot reset the scene. And the world must keep evolving outside
the current view, so an NPC who leaves the frame keeps acting where the camera is not watching. For a working engineer this
is a latency budget, a state budget, and a consistency budget at once: build fast enough to stay ahead, store explicit state
that survives off-screen time, and render consistently enough that the stored state is what the user sees on return.

Video models meet the rendering part and fail the other parts. They produce realistic detail and motion, but keep no
explicit world state. Their usual answer is memory, and memory only recalls observations the camera has made. If an object
moves while out of view, there is no observation to recall, so a video-only world drifts back to what was last seen when the
camera returns. Coding agents have the opposite profile. Code-writing agents can build and update an explicit
three-dimensional world, give entities persistent identities, and compose executable behaviour. What they cannot do
practically, in real time at expanding scale, is model every surface and motion themselves. Foliage, fluids, cloth, and
articulated interactions such as folding a towel or handing a cup to another person need detail an agent would have to
specify exhaustively, and that cost grows with the world.

The obvious bridge, a coarse mesh, depth map, or semantic map rendered as a guide for the video model, fails on all three
budgets. Writing mesh geometry is slow when a region must be ready on arrival. Fine interactions need detailed shapes and
articulated motion that agents cannot reliably specify. Training needs paired proxies and videos at scale, while aligned
meshes and videos are scarce, and depth or semantic maps still need scene geometry rendered first. Worse, a coarse mesh
mixes appearance the model should follow exactly with placeholder geometry it should correct, and nothing marks which is
which, so the model copies placeholder errors along with intended design. JiT-World therefore seeks a thin interface: cheap
enough for agents to write ahead of the user, learnable from abundant video, and precise enough that the renderer knows what
to follow and what to invent.

## Main ideas

1. **The 2D Box Interface for Object-Level Spatial Intent.** Agents specify only position, extent, and motion, through a
   three-dimensional bounding box plus a short text description per entity, projected to a tight two-dimensional box under
   the user's camera. A box states intent and nothing inside it, so there is no follow-versus-correct ambiguity as with a
   coarse mesh. The same box meaning holds in training, where boxes come from detection and tracking in in-the-wild videos
   without reconstructed scenes or paired three-dimensional annotations, and at inference, where agents write the boxes. The
   interface is therefore cheap to supervise and leaves detailed geometry, appearance, and motion to the video model.

2. **The Box-Centric Framework with a Persistent World Engine.** Labour is split three ways: a construction agent plans
   unexplored regions, NPC agents write executable programs, and a shared world engine executes user actions and NPC
   programs, updates object states and camera poses, and projects box trajectories for the next block. World state is
   indexed by entity identity, each entity holding a description, a three-dimensional box, and interaction state covering
   motion and object relations. Construction adds entities, interaction updates them, identities persist off screen, a
   cached regional plan keeps chunks in a region consistent, and the engine enforces support, collision, and passage
   constraints, returning infeasible layouts.

3. **Exploration-Driven Just-in-Time Construction and Out-of-Sight NPC Behaviour.** Unexplored areas are built around and
   ahead of the user asynchronously, nearest unbuilt chunk first, outside a limited viewing range so construction stays out
   of sight. Entities finished during a block enter the next state, and saved state is loaded on revisit rather than
   rebuilt. NPCs read structured state — nearby objects with identities, categories, positions, sizes, and supported
   operations, the user's position, reachable points, and room outlines, plus profile, dialogue, and execution feedback —
   and queries ignore camera and occlusion. An NPC can carry the yellow stool left of the workbench off screen, the engine
   saves the new location, and the renderer shows it only through projected boxes on return.

4. **Box-Conditioned Streaming Generation with Joint Regional and Temporal Masked Attention.** Each three-dimensional box is
   projected under the camera pose, occluded parts removed, and reduced to the smallest axis-aligned rectangle over visible
   pixels, normalised by image size, with fully hidden entities omitted. Trajectories are encoded as a box-outline video
   concatenated with video tokens as in-context tokens. Joint attention combines a global group — scene prompt,
   box-condition tokens, and all video tokens — with one regional group per entity pairing its description tokens with video
   tokens whose temporally compressed patches overlap its box in any covered frame. A temporal mask lets the current block
   attend to current conditions and all history, while history cannot attend to the current block, so history is visual
   context only.

5. **Pose-Based Visual History Retrieval and Three-Stage Training on Tracked Boxes.** Completed blocks are indexed by camera
   pose. Each new block is conditioned on the first frame for initial appearance, the preceding block for local continuity,
   and the two earlier blocks closest in camera position and orientation to the next block, in chronological order with all
   latent tokens retained, entering the same attention as current box conditions. The renderer starts from frozen pretrained
   weights with low-rank adapters, learns from tracked masks converted to tight boxes in in-the-wild clips, and is trained
   through longer-clip box-to-video adaptation, causal blockwise adaptation with the preceding block sometimes dropped, and
   distillation to few steps.

## How it works

The loop repeats per generated block. The engine holds every known entity by persistent identity, with description,
three-dimensional box, and interaction state. It executes the user's action and any running NPC programs, adds chunks
finished in the previous block, updates states and camera pose, and projects box trajectories. The video model then samples
the next block from those boxes, scene text, entity descriptions, and retrieved history. Keeping world state separate from
visual history is the key decision: the engine owns what exists and where it is now, past clips own what things looked like.
An object can therefore change off screen and reappear correctly, its current box from the engine and its appearance
reference from history.

Construction is regional before it is local. From the world description and neighbouring context, the construction agent
produces a regional plan fixing object descriptions, box templates, and spatial organisation such as interiors and activity
sites. Local placement instantiates that plan per chunk, and the engine adjusts placements for support, collision, and
passage, returning infeasible interiors for revision. Accepted entities gain persistent identities, later chunks reuse the
cached plan, and movement schedules the work: while the user explores finished ground, construction runs asynchronously
ahead of them, nearest chunk first, outside the viewing range. Prepaid during travel in built space, this agent work is off
the critical path — affordable only because boxes are cheap to write.

NPC behaviour runs through the engine, not the renderer. Each NPC's language model decides what to do and writes a program
composing navigation, manipulation, and communication from engine-supported actions. Inputs are structured, not visual:
nearby objects with identities, categories, positions, sizes, and supported operations, the user's position, reachable
points, room outlines, the NPC's profile and dialogue, and execution feedback, with re-querying as a program runs. Because
queries ignore camera and occlusion, an NPC asked to place the yellow stool left of the workbench writes a carrying program,
the engine checks path and placement, executes the transport, and saves the result. Scene and entity text stay fixed, so the
renderer receives the change solely as moved boxes.

Rendering makes inference boxes match training boxes. The three-dimensional box is projected under the camera pose, hidden
parts are removed, and the visible remainder becomes a tight two-dimensional box. The outline trajectories pass through the
video autoencoder and join the video tokens as in-context conditions. Regional attention then binds each description to the
region its box traces, because temporally compressed tokens belong to an entity if their patch overlaps its box in any
covered frame, while global attention keeps scene context and cross-region interaction available. The temporal mask blocks
history from depending on the current block. The renderer is told where and what to generate, and invents shape, texture,
pose, and secondary motion inside each box — how towel folding or a cup handover is rendered without any bespoke asset.

History and training close the loop. Blocks are indexed by camera pose; the next block gets the first frame, the preceding
block, and the two closest earlier blocks excluding the preceding one, in chronological order, all latent tokens kept, all
entering the same attention as the current boxes. Training uses a frozen backbone with low-rank adapters in the attention
and feed-forward layers, on in-the-wild clips whose tracked masks become tight boxes paired with
descriptions and the original videos. Adaptation moves from longer box-conditioned clips, to causal short blocks with the
preceding block sometimes dropped so non-local history is learned, to distillation for fast closed-loop sampling. The
renderer never receives camera poses: box changes over time are the only camera-motion cue, yet dolly zooms, snap zooms,
vehicle rigs, and arc, tracking, and helicopter shots are produced from boxes alone.

## Evidence

On a shared initial frame across thirty scenes, JiT-World reaches an IoU of 0.691 against 0.512 for EdenLive, the strongest
other box-conditioned method, against 0.501 for LynnReal-Omni, and against 0.422 for SolarRenderer, with camera-trajectory
references at 0.140 for LingBot-World-Fast and 0.131 for SANA-WM in that same comparison. GPT Astra action completion
reaches 3.80 on a scale running to 4, against 3.60 for LynnReal-Omni as next best in that comparison, and visual quality
reaches 3.53 on the same scale against 3.33 for LynnReal-Omni as strongest baseline there. Overall VBench-I2V quality is the
exception JiT-World does not win: its 77.34 sits within 1.61 points of the best baseline score of 78.95 from SolarRenderer,
so spatial control improves without a large overall quality loss.

The box-versus-mesh cost case tests the just-in-time claim directly. On thirty paired scenes of 96 objects each, under the
same brief and layout constraints for both representations, DeepSeek Flash spends 981.0 output tokens per scene writing
boxes against 11,214.3 output tokens writing Three.js coarse meshes, an 11.43-fold difference for the same scenes. Chunk
construction during exploration takes 1.52 seconds with boxes against 14.09 seconds with coarse meshes. Interaction setup
shows the same gap smaller: 1.21 seconds for lift-and-carry with boxes against 4.53 seconds with meshes, and 1.03 seconds
for tray handover with boxes against 6.56 seconds with meshes. Pooled over 1,771 chunks across twelve scenes in the
supplement, boxes use 39 percent fewer input tokens than meshes and 95 percent fewer output tokens than meshes, while
scoring higher than meshes on prompt adherence and layout plausibility, since few size-and-pose parameters avoid misaligned
joints and unintended intersections.

That gap removes the boundary wait a mesh pipeline imposes. In a forest of sixty-four objects across thirty-two metres by
thirty-two metres, built starting sixteen metres ahead, boxes are ready on arrival whereas meshes need a further 7.69
seconds after arrival. Growth along routes shows the same staging, for example one world compared with its own earlier stage
expanding from twelve chunks at four metres, to forty chunks at thirty-six metres, to seventy-one chunks at seventy-seven
metres. Out-of-sight persistence is controlled in the supplement: initial image and camera path fixed, only the off-screen
NPC action varied between sequences, yet on return each sequence shows its own action's outcome although no generated frame
showed the action and retrieved history still shows the earlier scene. The main results match this when NPCs, a duck, and a
pedestrian reappear at updated positions after leaving view.

Ablations locate the control. Keyframe IoU reaches 0.960 with both box components, against 0.874 when regional attention is
removed from that full setting and against 0.695 when the box-outline video is removed from that full setting, while VBench
quality moves by at most 0.37 points across those settings — the outline video gives most control, regional attention finer
control, at negligible quality cost. On appearance consistency between first and second visits to the same view, pose-based
retrieval reaches DINO 0.825 against 0.746 for random history and 0.711 for previous-block-only history; LPIPS 0.154 against
0.237 for random history and 0.275 for previous-block-only history; PSNR 20.10 against 17.82 for random history and 16.85
for previous-block-only history; and SSIM 0.504 against 0.450 for random history and 0.397 for previous-block-only history,
best on all four measures despite IoU of 0.592 against 0.600 for previous-block-only history and 0.543 for random history.
Speed supports closed loop use: a block of seventeen frames at 832 by 480 with four denoising steps takes 1.255 seconds
across four GPUs, against 1.158 seconds for SolarRenderer at the same block size, resolution, and step count, faster on
decode at 0.112 seconds against 0.199 seconds and slower on denoise at 1.143 seconds against 0.959 seconds. Qualitatively, a
mesh-conditioned model copies mitten hands, a wrong horse head and back, and a stiff herd it should correct along with the
castle it should keep, whereas boxes specify only where and what to generate.

## How to apply it

Put the boundary between state and pixels where JiT-World puts it. Keep a persistent, identity-indexed state — descriptions,
three-dimensional boxes, interaction state — in a service you control, and let agents and the engine write it while the
renderer only reads projections. If an action cannot change stored state, it will not survive looking away, whatever the
renderer's memory does. Design that schema first, treat every user and NPC action as a validated state transition before any
frame is generated, and use the thinnest proxy that carries the instruction: a tight box per entity plus region-bound text.
Resist a mesh upgrade unless intent can be marked separately from placeholder, because an unmarked mesh teaches the renderer
to copy its approximations.

Schedule construction against movement, not requests. Build asynchronously around and ahead of the user, nearest chunk
first, outside the viewing range, reusing a cached regional plan, checking support, collision, and passage with infeasible
layouts returned for revision. Enter finished entities at block boundaries and load saved state on revisit instead of
rebuilding. Budget agent cost per chunk against the box-versus-mesh gap in the evidence, since that choice decides whether
ground is ready on arrival. Expose structured state to NPC programs without camera or occlusion filtering — identities,
categories, positions, sizes, supported operations, reachable points, outlines — or the behaviour layer silently inherits
the renderer's memory limit.

Train the interface you will serve. If agents write boxes at inference, learn boxes from tracked detection in in-the-wild
video, where masks convert cheaply to tight boxes, rather than scarce paired meshes that bias copying. Bind descriptions
regionally, keep history as context that cannot attend to the current block, index history by camera pose, and distil to few
steps, measuring denoise and decode together against a same-resolution baseline before claiming closed-loop viability.
Evaluate in failure order: whether the renderer follows boxes, whether per-chunk construction stays ahead of the user,
whether a varied off-screen action under a fixed camera path changes the return view, and only then whether general quality
stays near the best baseline. The authors' stated limitation calibrates expectations: limited training scale left appearance
and fine-motion imperfections, so buy quality with more renderer training behind the same interface, and richer worlds with
stronger agents, not a heavier interface for either side.
