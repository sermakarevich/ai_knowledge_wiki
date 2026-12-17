# ure 2). Sections 3.1–3.4 cover the

ure 2). Sections 3.1–3.4 cover the box interface, the framework, world construction, and box-conditioned generation.

**3.1. Boxes as an Interface for World Intent**

JiT-World needs an intermediate representation between
agent-driven world construction and video generation.
Agents must build and update it quickly during exploration,
and the video model must follow it without losing its generative freedom. The representation should therefore separate
intended constraints from details left to generation. Coarse
geometry blurs this separation. A rough surface or character pose may express a deliberate choice or simply reflect an
approximation, yet the video model receives both through
the same geometric input. We use boxes to communicate
object-level spatial intent, giving agents control over the organization of a world while leaving its detailed visual realization to the video model.

Each entity has a persistent identity, a semantic description, and a 3D bounding box. The box specifies the object’s position and spatial extent while leaving its detailed
geometry unspecified. Shape, texture, articulated pose, and
secondary motion remain open to generation, guided by the
supplied text and visual history. In a scene described as
carrying an object, for example, character and object boxes
specify their relative positions and motion. The description supplies the carrying semantics, while the video model
generates the detailed actions. This division expresses an
action at object granularity while retaining freedom in its
visual execution.

Boxes connect world construction to accessible video
supervision. Agents create and modify object layouts by
specifying object categories, box sizes, and positions. The
world engine can move these entities, execute interactions,
and preserve their identities outside the current view. For
generation, 3D boxes project into 2D boxes under the user’s
camera. Corresponding 2D box–video pairs can be obtained
directly through detection and tracking. Thus, the learned
interface requires neither reconstructed training scenes nor
paired 3D annotations.

**3.2. Box-Centric Framework**

JiT-World separates world execution from visual generation
through a shared box interface. Starting from a world description, the construction agent plans unexplored regions
and NPC agents generate executable behavior. A shared
world engine turns their decisions into persistent entities,
trajectories, and interaction outcomes. The video model
generates observations from projected boxes, text, and visual history. World state stores object states, while visual
history stores their generated appearance. The engine can
therefore update an object outside the current view. When
the object becomes visible again, its current box provides
the spatial condition and visual history can supply an ap

3

~~_The u_~~ _s_ ~~_er_~~ ~~_observes_~~ _t_ ~~_he video and_~~ ~~_acts_~~

**Generated video**

![](../images/source-p4-1.png)

![](../images/source-p4-2.png)

![](../images/source-p4-3.png)

|Col1|First frame|
|---|---|
|||
|**Persistent 3D box world**<br>maintained by the world engine<br>**Projected boxes**<br>**Box-con**<br>**video**<br>**Training Data**<br>real videos<br>2D box tracks||

Figure 2. **Overview** **of** **JiT-World.** The construction agent expands unexplored regions, while NPC agents and user actions update a
shared 3D box world maintained by the world engine. Projected 2D boxes guide video generation together with visual history comprising
the first frame, the previous block, and blocks retrieved by camera pose. Generated video provides feedback for subsequent user actions
and updates the visual history. The lower training path extracts 2D box tracks from real videos to supervise box-conditioned generation.
Displayed video frames are pre-distillation outputs.

pearance reference.

We use _block_ for a generated video segment and _chunk_
for a spatial unit of world construction. For each user
input, the world engine executes user actions and ongoing NPC programs over the next block, adds newly constructed chunks, updates object states and camera poses,
and projects box trajectories _Bk_ . The video model then generates block _Xk_ conditioned on these boxes, scene text _s_,
entity descriptions _Dk_, and visual history _Hk_,

_Xk_ _∼_ _pθ_ ( _Xk_ _| Bk, s, Dk, Hk_ ) _._ (1)

Here, _Hk_ contains the first frame, the preceding generated
block, and two earlier generated blocks retrieved by camera
pose.

**3.3. Agentic World Construction and Interaction**

**Extending** **a** **coherent** **world.** Just-in-time construction
requires new content to fit the world already constructed.
We represent the world at block boundary _k_ as an identityindexed state _Sk_ = _{i ↦→_ _e_ _[k]_ _i_ _[}][i]_ _k_ [, where] _[ e][k]_ _i_ [= (] _[d][i][,]_ **[ b]** _i_ _[k][, η]_ _i_ _[k]_ [)]

_[k]_ _i_ _[}][i][∈V]_ _k_ [, where] _[ e][k]_ _i_

_[k]_ _i_ [= (] _[d][i][,]_ **[ b]** _i_ _[k]_

_[k]_ _i_ _[, η]_ _i_ _[k]_

indexed state _Sk_ = _{i ↦→_ _ei_ _[}][i][∈V]_ _k_ [, where] _[ e]_ _i_ [= (] _[d][i][,]_ **[ b]** _i_ _[, η]_ _i_ [)]

contains an entity’s description, 3D box, and interaction
state, including motion and object relations. Construction
adds entities to this state, while interaction updates existing
entities.

The construction agent separates regional spatial intent
from local placement. Given the world description and
neighboring context, it produces a regional plan _Pr_ =
( _Ar, Lr_ ), where _Ar_ specifies object descriptions and box
templates, and _Lr_ specifies their spatial organization, including building interiors and activity sites. Local choices
of content, density, and layout instantiate this plan in requested chunks. The world engine adjusts placements to

satisfy support, collision, and passage constraints and returns infeasible interior layouts for revision. Accepted entities acquire persistent identities and extend _Sk_ . Chunks
in a region reuse its cached plan, which keeps the region
consistent across construction requests.

**Constructing** **regions** **as** **users** **explore.** As users move,
we build unexplored areas around them and ahead in their
direction of travel, prioritizing the nearest unbuilt chunks.
Planning and construction run asynchronously while users
explore completed regions, so new regions can be ready before users arrive (Figure 4(a)). We limit the viewing range
and build new regions outside it to keep construction out
of sight. Entities in chunks completed during block _k_ enter _Sk_ +1 and can be projected from the next block onward.
When users revisit a region, the world engine loads its saved
state instead of constructing it again.

**Making** **interactions** **persist.** Interactions must change
the world state, not only the generated frames, so that their
consequences persist off screen. Each NPC uses an LLM to
decide what to do and writes programs that compose navigation, manipulation, and communication from the world
engine’s supported actions. It reads a structured state of
the loaded world around itself, listing nearby objects with
their identities, categories, positions, sizes, and supported
operations, as well as the user’s position, reachable points,
and room outlines. Its character profile, dialogue, and execution feedback complete the input, and running programs
can query the state again. These queries ignore the user’s
camera and occlusion, so NPCs can act on objects outside
the current view. For example, when asked to place the

4

yellow stool left of the workbench, an NPC writes a carrying program that names the stool and its target location.
The world engine checks the path and placement, executes
the transport, and saves the stool’s new location after release. The video model receives this change only through
the projected boxes, because scene and entity text remain
fixed across blocks.

**3.4. Box-Conditioned Streaming Generation**

**Projecting** **the** **box** **world** **into** **video** **conditions.** Projected boxes should match the training boxes, which tightly
enclose tracked visible masks. For entity _i_ at frame _t_, the
engine therefore projects its 3D box under camera pose
( _pt, Rt_ ) and removes the parts hidden behind other boxes.
Its 2D box _βi,t_ is the smallest axis-aligned rectangle enclosing the remaining visible pixels, with coordinates normalized by image size. Fully hidden entities are omitted. The box trajectories _Bk_ collect the pairs ( _i, βi,t_ ) of
all visible entities over the frames of block _k_ . Persistent
identities associate projected boxes with entity descriptions
_Dk_ = _{_ ( _i, di_ ) _}_ . We encode the trajectories as a box-outline
video, preserving the spatial layout while leaving appearance to generation. The outline video is VAE-encoded and
concatenated as in-context tokens with the video tokens.

**Binding** **descriptions** **to** **moving** **entities.** Box trajectories specify where entities appear, but their geometry alone
does not specify what those entities are or how they should
look. To give box conditions semantic control, we bind each
entity description _di_ to the video region traced by its box
through regional attention. The global prompt _s_ provides
scene-wide context, while entity descriptions guide the content within their associated regions. Because video latents
are temporally compressed, each video token covers a spatial patch over several frames. A token belongs to the region Ω _i_ of entity _i_ if its patch overlaps the entity’s box in
any of these frames. This keeps moving entities inside their
regions after compression, and a token covered by several
boxes belongs to all of their regions.

Global and regional conditioning are combined in a single joint attention operation. Its video tokens come from
the current block _Xk_ and the visual history _Hk_ in Eq. 1,
which consists of the first frame, the preceding block _Xk−_ 1,
and two retrieved blocks. The global group _G_ 0 contains
global-prompt, box-condition, and all video tokens. For entity _i ≥_ 1, group _Gi_ = _Ti∪_ Ω _i_ contains description tokens _Ti_
and their region. Entity regions contain only tokens of _Xk_,
so box trajectories and entity descriptions condition only the
current block. History tokens serve only as visual context.

The regional mask _M_ [reg] lets a query token _u_ attend to
a key token _v_ only when the two share a group. It sets
_Muv_ [reg] = 0 for such pairs and _−∞_ otherwise, so blocked

pairs receive zero attention weight. The streaming tempo

ral mask _M_ [temp] uses the same values to control visibility
across blocks. Tokens of _Xk_ can attend to the text and boxcondition tokens of the current block and to all history tokens, while history tokens cannot attend to _Xk_ . Attention is
then

(︃ _QK_ _⊤_

_V,_ (2)

)︃

+ _M_ [reg] + _M_ [temp]

_O_ = softmax

~~_√_~~
_dh_

where _Q, K, V_ come from the joint sequence and _dh_ is the
head dimension. Each video token can attend to global
context and the descriptions of all entities whose regions
contain it, subject to temporal visibility. These permitted keys share one softmax normalization, jointly weighting scene-wide context and entity-specific semantics in the
same token update. Entity text has no direct connection to
global or other entity text, so the descriptions stay separate.
Video tokens, in contrast, receive both global and regional
guidance. Unlike inter-region visual separation [42], crossregion video connections remain available for scene context
and interactions.
