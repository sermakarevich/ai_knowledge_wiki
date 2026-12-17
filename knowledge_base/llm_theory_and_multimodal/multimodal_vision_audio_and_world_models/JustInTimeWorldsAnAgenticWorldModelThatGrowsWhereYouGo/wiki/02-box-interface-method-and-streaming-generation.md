> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Box Interface, Framework, and Box-Conditioned Streaming Generation
**In one sentence:** JiT-World separates persistent world execution from visual generation through 3D boxes — agents and a world engine maintain entity identity, description, position, and interaction state, while a video model conditioned on projected boxes, text, and visual history retains freedom over detailed appearance and motion.
## Key points
- Boxes are the intermediate representation between agent-driven construction and video generation: each entity carries a persistent identity, a semantic description, and a 3D box specifying position and spatial extent, while shape, texture, articulated pose, and secondary motion are left to generation, guided by text and visual history.
- Coarse geometry would blur deliberate intent with approximation, whereas boxes communicate intent at object granularity — in a carrying scene, character and object boxes give relative positions and motion, the description supplies the carrying semantics, and the video model generates the detailed action.
- Training needs no reconstructed scenes or paired 3D annotations because 3D boxes project to 2D boxes under the user's camera, and corresponding 2D box–video pairs can be obtained directly through detection and tracking in real videos.
- The box-centric framework (Figure 2) splits labour three ways: a construction agent plans unexplored regions, NPC agents generate executable behaviour, and a shared world engine turns their decisions into persistent entities, trajectories, and interaction outcomes; the video model generates observations from projected boxes, text, and visual history.
- Generation is per block: for each user input the engine executes user actions and ongoing NPC programs over the next block, adds newly constructed chunks, updates object states and camera poses, and projects box trajectories $B_k$, then the model samples $X_k \sim p_\theta(X_k \mid B_k, s, D_k, H_k)$ (Eq. 1), where $H_k$ contains the first frame, the preceding block, and two earlier blocks retrieved by camera pose.
- World state $S_k$ is identity-indexed, with each entity $e_i = (d_i, \mathbf{b}_i, \eta_i)$ holding description, 3D box, and interaction state (including motion and object relations); construction adds entities while interaction updates them, and a regional plan $P_r = (A_r, L_r)$ — object descriptions/box templates plus spatial organization — is cached and reused so chunks in a region stay consistent.
- Exploration-driven construction builds unexplored areas around and ahead of the user, prioritising the nearest unbuilt chunks, runs asynchronously outside a limited viewing range so it stays out of sight, and loads saved state on revisit instead of rebuilding; entities finished during block $k$ enter $S_{k+1}$ and are projectable from the next block onward.
- NPCs persist off screen because their LLM-written programs (composing navigation, manipulation, and communication) read structured world state that ignores camera and occlusion — e.g., placing the yellow stool left of the workbench is executed and saved by the engine, and the video model sees the change only through projected boxes since scene and entity text stay fixed across blocks.
- Streaming generation projects boxes to match training boxes (smallest axis-aligned rectangle over the visible, non-occluded pixels, normalised by image size; fully hidden entities omitted), encodes them as a VAE-encoded box-outline video concatenated as in-context tokens, and binds descriptions to moving regions via joint regional + temporal masked attention (Eq. 2) in which history tokens provide visual context only.
---
**Covers:** Figure 2 continuation and Sections 3.1–3.4 (box interface, box-centric framework, agentic world construction and interaction, box-conditioned streaming generation)
## 3.1. Boxes as an Interface for World Intent
JiT-World needs an intermediate representation between agent-driven world construction and video generation: agents must build and update it quickly during exploration, and the video model must follow it without losing its generative freedom. The representation therefore separates intended constraints from details left to generation. Coarse geometry blurs that separation — a rough surface or character pose may be a deliberate choice or merely an approximation, yet the model receives both through the same geometric input. Hence:

> "We use boxes to communicate object-level spatial intent, giving agents control over the organization of a world while leaving its detailed visual realization to the video model."

Each entity has a persistent identity, a semantic description, and a 3D bounding box. The box specifies position and spatial extent while leaving detailed geometry unspecified; shape, texture, articulated pose, and secondary motion remain open to generation, guided by the supplied text and visual history. In a carrying scene, character and object boxes specify relative positions and motion, the description supplies the carrying semantics, and the video model generates the detailed actions — an action expressed at object granularity with freedom retained in visual execution.

Boxes also connect construction to accessible supervision. Agents create and modify layouts by specifying object categories, box sizes, and positions; the world engine moves entities, executes interactions, and preserves identities outside the current view. For generation, 3D boxes project into 2D boxes under the user's camera, and corresponding 2D box–video pairs can be obtained directly through detection and tracking — so the learned interface requires neither reconstructed training scenes nor paired 3D annotations.

## 3.2. Box-Centric Framework
JiT-World separates world execution from visual generation through the shared box interface. Starting from a world description, the construction agent plans unexplored regions and NPC agents generate executable behaviour; a shared world engine turns their decisions into persistent entities, trajectories, and interaction outcomes; the video model generates observations from projected boxes, text, and visual history. World state stores object states while visual history stores generated appearance, so the engine can update an object outside the current view, and when it becomes visible again its current box provides the spatial condition while visual history can supply an appearance reference.

![Figure 2: Generated video examples](images/source-p4-1.png)
![Figure 2: Generated video examples](images/source-p4-2.png)
![Figure 2: Generated video examples](images/source-p4-3.png)

Figure 2 (overview of JiT-World): the construction agent expands unexplored regions, while NPC agents and user actions update a shared 3D box world maintained by the world engine; projected 2D boxes guide video generation together with visual history (first frame, previous block, blocks retrieved by camera pose); generated video feeds back into subsequent user actions and updates visual history; the lower training path extracts 2D box tracks from real videos to supervise box-conditioned generation. Displayed video frames are pre-distillation outputs.

Terminology: a *block* is a generated video segment; a *chunk* is a spatial unit of world construction. For each user input, the world engine executes user actions and ongoing NPC programs over the next block, adds newly constructed chunks, updates object states and camera poses, and projects box trajectories $B_k$. The video model then generates block $X_k$ conditioned on these boxes, scene text $s$, entity descriptions $D_k$, and visual history $H_k$:

$$X_k \sim p_\theta\left(X_k \mid B_k, s, D_k, H_k\right). \qquad (1)$$

Here $H_k$ contains the first frame, the preceding generated block, and two earlier generated blocks retrieved by camera pose.

## 3.3. Agentic World Construction and Interaction
### Extending a coherent world
Just-in-time construction requires new content to fit the world already constructed. The world at block boundary $k$ is an identity-indexed state $S_k$ mapping entity identities to $e_i = (d_i, \mathbf{b}_i, \eta_i)$ — description, 3D box, and interaction state including motion and object relations. Construction adds entities to this state; interaction updates existing entities.

| Component | Role in $S_k$ / construction |
|---|---|
| $d_i$ | Entity's semantic description |
| $\mathbf{b}_i$ | Entity's 3D box (position and spatial extent) |
| $\eta_i$ | Interaction state, including motion and object relations |
| $P_r = (A_r, L_r)$ | Regional plan: $A_r$ = object descriptions and box templates; $L_r$ = spatial organization, including building interiors and activity sites |

The construction agent separates regional spatial intent from local placement. Given the world description and neighbouring context it produces the regional plan $P_r$; local choices of content, density, and layout instantiate that plan in requested chunks. The world engine adjusts placements to satisfy support, collision, and passage constraints and returns infeasible interior layouts for revision. Accepted entities acquire persistent identities and extend $S_k$, and chunks in a region reuse its cached plan, keeping the region consistent across construction requests.
### Constructing regions as users explore
As users move, unexplored areas are built around them and ahead in their direction of travel, prioritising the nearest unbuilt chunks. Planning and construction run asynchronously while users explore completed regions, so new regions can be ready before users arrive (Figure 4(a)). The viewing range is limited and new regions are built outside it, keeping construction out of sight. Entities in chunks completed during block $k$ enter $S_{k+1}$ and can be projected from the next block onward; on revisit, the engine loads the saved state instead of constructing the region again.
### Making interactions persist
Interactions must change world state, not only generated frames, so consequences persist off screen. Each NPC uses an LLM to decide what to do and writes programs composing navigation, manipulation, and communication from the world engine's supported actions. It reads a structured state of the loaded world around itself — nearby objects with identities, categories, positions, sizes, and supported operations, plus the user's position, reachable points, and room outlines — completed by its character profile, dialogue, and execution feedback; running programs can query the state again. Crucially:

> "These queries ignore the user's camera and occlusion, so NPCs can act on objects outside the current view."

For example, asked to place the yellow stool left of the workbench, an NPC writes a carrying program naming the stool and its target location; the engine checks path and placement, executes the transport, and saves the stool's new location after release. The video model receives this change only through the projected boxes, because scene and entity text remain fixed across blocks.

## 3.4. Box-Conditioned Streaming Generation
### Projecting the box world into video conditions
Projected boxes should match the training boxes, which tightly enclose tracked visible masks. For entity $i$ at frame $t$, the engine projects its 3D box under camera pose $(p_t, R_t)$ and removes parts hidden behind other boxes; its 2D box $\beta_{i,t}$ is the smallest axis-aligned rectangle enclosing the remaining visible pixels, with coordinates normalised by image size, and fully hidden entities are omitted. The box trajectories $B_k$ collect the pairs $(i, \beta_{i,t})$ of all visible entities over the frames of block $k$, and persistent identities associate projected boxes with entity descriptions $D_k = \{(i, d_i)\}$. Trajectories are encoded as a box-outline video, preserving spatial layout while leaving appearance to generation; the outline video is VAE-encoded and concatenated as in-context tokens with the video tokens.
### Binding descriptions to moving entities
Box trajectories specify where entities appear, but geometry alone does not specify what they are or how they should look. Each description $d_i$ is therefore bound to the video region traced by its box through regional attention: the global prompt $s$ provides scene-wide context, while entity descriptions guide content within their regions. Because video latents are temporally compressed, each video token covers a spatial patch over several frames; a token belongs to entity $i$'s region $\Omega_i$ if its patch overlaps the entity's box in any of those frames. This keeps moving entities inside their regions after compression, and a token covered by several boxes belongs to all of their regions.

| Group | Contents | Conditions |
|---|---|---|
| $G_0$ | Global-prompt tokens, box-condition tokens, and all video tokens | Scene-wide context for every token |
| $G_i$, $i \ge 1$ | Description tokens $T_i$ plus region tokens $\Omega_i$ | Entity $i$'s description applies only inside its traced region |

Global and regional conditioning combine in a single joint attention over video tokens from the current block $X_k$ and visual history $H_k$ (first frame, preceding block $X_{k-1}$, and two retrieved blocks). Entity regions contain only tokens of $X_k$, so box trajectories and entity descriptions condition only the current block; history tokens serve only as visual context. The regional mask $M^{[\mathrm{reg}]}$ lets a query token $u$ attend to a key token $v$ only when they share a group, setting $M^{[\mathrm{reg}]}_{uv} = 0$ for such pairs and $-\infty$ otherwise, so blocked pairs receive zero attention weight. The streaming temporal mask $M^{[\mathrm{temp}]}$ uses the same values to control visibility across blocks: tokens of $X_k$ can attend to the text and box-condition tokens of the current block and to all history tokens, while history tokens cannot attend to $X_k$. Attention is then

$$O = \mathrm{softmax}\left(\frac{QK^\top}{\sqrt{d_h}} + M^{[\mathrm{reg}]} + M^{[\mathrm{temp}]}\right)V, \qquad (2)$$

where $Q, K, V$ come from the joint sequence and $d_h$ is the head dimension. Each video token can thus attend to global context and to the descriptions of all entities whose regions contain it, subject to temporal visibility, with all permitted keys sharing one softmax normalisation that jointly weights scene-wide context and entity-specific semantics in the same token update. Entity text has no direct connection to global or other entity text, so descriptions stay separate, while video tokens receive both global and regional guidance. Unlike inter-region visual separation [42], cross-region video connections remain available for scene context and interactions.
