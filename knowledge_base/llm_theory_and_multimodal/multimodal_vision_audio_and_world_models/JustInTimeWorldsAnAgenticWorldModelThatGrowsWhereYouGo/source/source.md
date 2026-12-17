# Just-in-Time Worlds: An Agentic World Model That Grows Where You Go
Source: https://arxiv.org/pdf/2612.22951
Kind: pdf
Fetched: 2026-12-17T09:15:34.390936+00:00
Tool: pdfparse
PDF: https://arxiv.org/pdf/2612.22951

## **Just-in-Time Worlds: An Agentic World Model That Grows Where You Go**



Canyu Zhao [1,2,*] Xunzhi Xiang [2,3,*] Zhu Yu [2,*] Wenbo Hu [2,†]



Kunhao Liu [2] Hao Chen [1] Mingyu Liu [1] Weijie Wang [1] Hua Geng [1]



Duochao Shi [1] Liyang Li [1] Ying Shan [2] Chunhua Shen [1]



1Zhejiang University 2Tencent ARC Lab 3Nanjing University

*Equal contribution. †Project lead.

|←Walk left|3D boxes 2D boxes Video model|Walk right →|
|---|---|---|
|_←_**Walk left**|~~**Being built**~~<br>~~**Being built**~~|~~**Being built**~~<br>~~**Being built**~~|
|**Forest trail**||**Old town**|
|**Forest trail**|||
||**Start**||



Figure 1. **A world that grows where you go.** JiT-World builds the world just in time as the user explores. Agents lay out each new region
with 3D boxes before the user arrives, and a video model renders the view from these boxes.



![](../images/source-p1-1.png)

**Abstract**


_We_ _aim_ _for_ _a_ _world_ _that_ _is_ _not_ _authored_ _in_ _advance_ _but_
_grows_ _wherever_ _the_ _user_ _goes._ _Such_ _a_ _just-in-time_ _world_
_must_ _create_ _new_ _regions_ _before_ _the_ _user_ _arrives,_ _respond_
_to interactions, and keep evolving outside the current view._
_Video_ _models_ _generate_ _realistic_ _detail_ _but_ _keep_ _no_ _ex-_
_plicit_ _world_ _state_ _to_ _preserve_ _such_ _changes,_ _whereas_ _cod-_
_ing_ _agents_ _can_ _build_ _and_ _update_ _explicit_ _worlds_ _but_ _can-_
_not practically model every surface and motion in real time._
_Combining_ _the_ _two_ _requires_ _an_ _interface_ _that_ _agents_ _can_
_construct_ _fast_ _enough_ _to_ _stay_ _ahead_ _of_ _the_ _user_ _and_ _video_
_models can learn_ _from,_ _yet_ _existing_ _proxies_ _such_ _as coarse_
_meshes_ _are_ _slow_ _to_ _build_ _online_ _and_ _costly_ _to_ _pair_ _with_
_real_ _videos_ _for_ _training._ _Our_ _key_ _insight_ _is_ _that_ _agents_
_only_ _need_ _to_ _specify_ _object-level_ _spatial_ _intent,_ _leaving_ _de-_
_tailed_ _geometry,_ _appearance,_ _and_ _motion_ _to_ _video_ _priors._
_Based on this insight, we propose Just-in-Time Worlds (JiT-_
_World), an agentic world model that connects coding agents_


Work done during Canyu Zhao’s internship at Tencent ARC Lab.



![](../images/source-p1-2.png)

_and_ _a_ _streaming_ _video_ _model_ _through_ _2D_ _boxes._ _Agents_
_build_ _3D_ _box_ _layouts_ _and_ _programs_ _for_ _non-player_ _char-_
_acters_ _(NPCs)_ _on_ _demand,_ _and_ _a_ _world_ _engine_ _executes_
_them and projects the boxes into 2D under the user’s cam-_
_era._ _The_ _video_ _model_ _generates_ _each_ _clip_ _from_ _these_ _2D_
_boxes together with past clips retrieved by camera pose. Be-_
_cause 2D boxes can be tracked from in-the-wild videos, the_
_video_ _model_ _learns_ _this_ _interface_ _without_ _expensive_ _paired_
_3D annotations or scene reconstruction._ _Experiments show_
_that_ _JiT-World_ _brings_ _on-demand_ _world_ _construction,_ _per-_
_sistent_ _user_ _and_ _NPC_ _interaction,_ _and_ _out-of-sight_ _dynam-_
_ics_ _into_ _one_ _continuously_ _explorable_ _world,_ _which_ _neither_
_video models nor coding agents achieve alone._ _By delegat-_
_ing_ _world_ _construction_ _and_ _behavior_ _to_ _coding_ _agents_ _and_
_visual_ _realization_ _to_ _video_ _models,_ _JiT-World_ _can_ _directly_
_benefit_ _from_ _future_ _progress_ _in_ _both,_ _with_ _stronger_ _agents_
_building_ _richer_ _and_ _more_ _interactive_ _worlds_ _and_ _stronger_
_video models rendering them more realistically. Homepage:_
_[https://volcverse.github.io/JiT-World.](https://volcverse.github.io/JiT-World)_



1

**1. Introduction**

Video world models offer a route to playable games and
interactive simulators. Recent advances in visual quality,
streaming generation, memory, and geometric consistency
make generated environments increasingly responsive and
coherent [6, 30, 32]. We aim for a world that is not authored in advance but grows wherever the user goes. Such
a just-in-time world must create each new region before the
user reaches it, preserve the consequences of user and nonplayer character (NPC) actions, and keep evolving outside
the current view.

Meeting these requirements is challenging for three reasons. First, video models keep no explicit world state.
Memory mechanisms can recall past observations [30, 32],
but an object moved while out of view leaves no observation to recall. Second, LLM coding agents can build and
update explicit 3D worlds and compose executable behavior [16, 29], yet modeling every surface and motion in real
time becomes impractical as the world expands, particularly for foliage, fluids, and complex character interactions.
These complementary strengths suggest a division of responsibilities, in which agents and a world engine maintain
what exists and how it changes, while a video model generates its detailed visual realization.

Finally, agents and the video model need an interface that
suits a just-in-time world. Existing methods connect executable scenes to video generation through coarse meshes,
depth maps, or semantic maps [5, 16, 48, 53], which fit
this setting poorly in three ways. Writing mesh geometry slows construction when new regions and interactions
must be ready as the user arrives. Fine interactions need
detailed shapes and articulated motion that agents cannot
reliably specify, so the generated video inherits the limitations of agent-built geometry. Training the video model
also requires paired proxies and videos at scale, but aligned
meshes and videos are scarce, and depth or semantic maps
still need scene geometry to be rendered.

Our key insight is that agents only need to specify objectlevel spatial intent, leaving detailed geometry, appearance,
and motion to video priors. A box expresses this intent with
a few numbers per object, so agents can write boxes quickly
enough to stay ahead of the user. Based on this insight, we
propose _Just-in-Time Worlds_ (JiT-World), an agentic world
model that connects coding agents and a streaming video
model through 2D boxes (Fig. 1). Specifically, each entity
in the world has a persistent identity, a semantic description,
and a 3D bounding box. A construction agent plans new regions as users explore, and LLM-driven NPC agents compose programs from their character profiles, observations,
and execution histories. A world engine executes these programs together with user actions, retains their consequences
even outside the current view, and projects the 3D boxes
into 2D boxes under the user’s camera. The video model



then generates each clip from these 2D boxes, text descriptions, and past clips retrieved by camera pose.

In contrast to proxy-based approaches that render predefined scenes such as MagPie [48], JiT-World builds its
world while the user explores and lets agents keep changing it. Boxes address all three limitations of existing proxies. The underlying 3D boxes are much cheaper for agents
to build than meshes, so new regions are ready before the
user arrives and new interactions are prepared several times
faster than with coarse meshes. Because boxes leave shape
and motion to the video model, fine interactions no longer
depend on how well agents can model them. Their 2D projections can also be tracked from in-the-wild videos, so the
video model learns this interface without expensive paired
3D annotations or scene reconstruction.
Qualitative results show that JiT-World supports openended exploration and interactions, such as folding a towel
or handing a cup to another person, without constructing
detailed assets for each interaction (Fig. 3). Compared with
five video-generation baselines, JiT-World follows the specified object motion most closely, achieving the highest IoU,
action-completion rating, and visual-quality rating (Tab. 1).
Boxes remove the boundary wait that coarse meshes incur
when the user enters a new region (Fig. 4). The generated
video shows NPCs at their updated positions when the camera returns (Fig. 5).

In summary, our contributions are as follows.

- We present JiT-World, an agentic world model that grows
the world wherever the user goes, unifying just-in-time
world construction, persistent user and NPC interaction,
and out-of-sight dynamics in a single continuously explorable world.

- We propose a 2D box interface that makes just-in-time
construction fast. Agents specify object-level spatial intent through 3D boxes, which reduce token cost and construction time compared with coarse meshes, and the
video model learns from 2D boxes tracked in in-the-wild
videos without paired 3D annotations.

- Experiments show that JiT-World follows box conditions
more closely than existing video-generation baselines
with the highest visual-quality rating, uses fewer output
tokens and prepares new regions and interactions faster
than coarse meshes, and reflects out-of-view changes
when users return.


**2. Related Work**

**2.1. Agents for World Construction and Behavior**

Building on the spatial reasoning and tool use of recent
MLLMs [1, 2, 38], LLM agents can build virtual worlds
and control their characters. Agents arrange 3D assets into
embodied environments [43], write Blender code refined
through visual feedback [16], and assemble simulation


2

ready scenes [29]. For behavior, generative agents plan
daily activities from memory and reflection [28], and
Voyager writes executable skills from environment feedback [36]. Because a graphics engine renders the result,
agents must model every visible surface and motion. JiTWorld keeps agents responsible for construction and behavior but asks them only for 3D boxes with text descriptions,
leaving detailed appearance and motion to the video model.

**2.2. Video World Models**

Advances in video diffusion models [3, 21, 33, 44] have enabled broad applications [13, 14, 35, 51], including video
world models that generate the observations of interactive
environments. Interactive models learn action-conditioned
generation from gameplay videos [4, 6, 34] and now run as
real-time causal streams with camera control [17, 41, 52].
For long-horizon consistency, they retrieve past frames by
camera pose or keep them in memory [30, 32, 40, 46]. Such
memory recalls only what the camera has seen, so an object
moved out of view leaves no observation to recall. Agents
in LingBot-World 2.0 choose character actions [11], and in
the concurrent AgiWorld an agent directs the camera journey [8], but their decisions persist only in generated views.
JiT-World keeps pose-based retrieval and adds an explicit
world state whose boxes specify where entities are now.

**2.3. Proxy-Conditioned Generation**

GLIGEN and EliGen ground entity descriptions in image
regions [22, 49], and LayoutGPT and AutoStory let language models plan these layouts [9, 39]. In video, box
sequences and trajectories control object motion [25, 37],
regional prompts guide editing [42], and 3D boxes control street-view synthesis [10]. These methods take given
boxes for one image or clip and keep no world state.
Closer to our setting, recent systems keep world state and
pass it to a video model through a proxy. MagPie generates game frames from white-box renders of designerbuilt scenes [48]. Code World Model learns coarse primitive and depth proxies from paired gameplay recordings [5].
JiT-World instead extends the world as users explore, lets
NPC agents decide their own actions, and learns from 2D
boxes tracked in in-the-wild videos. The concurrent Programmable World Model also renders engine-maintained
3D boxes with a video model [20], but its controls cover
only entities detected in the first frame, leaving the background uncontrolled and the world fixed to that initial scene.
JiT-World represents every scene element, including the
background, as boxes that agents construct as the user explores, so the world keeps growing.


**3. Method**

Given a world description and user actions, JiT-World generates an explorable world as a stream of video blocks (Fig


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


**History** **retrieval.** We measure visual consistency between the first and second visits to the same camera view
under different history settings. Retrieving history by camera pose gives the best scores on all four consistency metrics
(Tab. 4).



![](../images/source-p8-11.png)

![](../images/source-p8-12.png)

![](../images/source-p8-13.png)

![](../images/source-p8-14.png)

![](../images/source-p8-15.png)

![](../images/source-p8-16.png)

![](../images/source-p8-17.png)

![](../images/source-p8-18.png)

![](../images/source-p8-19.png)

![](../images/source-p8-20.png)

**5. Conclusion**


We presented JiT-World, an agentic world model that builds
new regions as users explore and keeps the world evolving outside the camera view. A box interface connects the
world state that agents construct and modify to the video
model that generates its visual detail. Agents specify object layouts and behavior in a shared 3D world, and the
video model learns to follow 2D boxes from object tracks
in real videos. In our experiments, boxes reduce the cost of
constructing regions and interactions compared with coarse
meshes. The world engine preserves the effects of user and
NPC actions in its state, so the video model can show those
effects when the camera returns, even if the actions occurred
out of sight. JiT-World provides a promising baseline for
open-ended world models driven by coding agents. Worlds
no longer need to be authored in advance: JiT-World builds
them on demand, just in time for wherever the user goes.



8

**Limitations.** Limited resources constrained the scale of
our video model training, which contributes to imperfections in appearance and fine-grained motion. Nevertheless,
we believe the results still show that the proposed framework can support on-demand construction and persistent interactions within a single world.


**References**


[1] Shuai Bai, Yuxuan Cai, Ruizhe Chen, Keqin Chen, Xionghui

Chen, Zesen Cheng, et al. Qwen3-VL technical report. _arXiv_
_preprint arXiv:2511.21631_, 2025. 2

[2] Shuai Bai, Keqin Chen, Xuejing Liu, Jialin Wang, Wenbin

Ge, Sibo Song, Kai Dang, Peng Wang, Shijie Wang, Jun
Tang, Humen Zhong, Yuanzhi Zhu, Mingkun Yang, Zhaohai Li, Jianqiang Wan, Pengfei Wang, Wei Ding, Zheren
Fu, Yiheng Xu, Jiabo Ye, Xi Zhang, Tianbao Xie, Zesen
Cheng, Hang Zhang, Zhibo Yang, Haiyang Xu, and Junyang Lin. Qwen2.5-VL technical report. _arXiv_ _preprint_
_arXiv:2502.13923_, 2025. 2

[3] Andreas Blattmann, Tim Dockhorn, Sumith Kulal, Daniel

Mendelevitch, Maciej Kilian, Dominik Lorenz, Yam Levi,
Zion English, Vikram Voleti, Adam Letts, Varun Jampani,
and Robin Rombach. Stable video diffusion: Scaling latent video diffusion models to large datasets. _arXiv preprint_
_arXiv:2311.15127_, 2023. 3

[4] Jake Bruce, Michael D. Dennis, Ashley Edwards, Jack

Parker-Holder, Yuge Shi, Edward Hughes, Matthew Lai,
Aditi Mavalankar, Richie Steigerwald, Chris Apps, Yusuf
Aytar, Sarah Bechtle, Feryal M. P. Behbahani, Stephanie
C. Y. Chan, Nicolas Heess, Lucy Gonzalez, Simon Osindero, Sherjil Ozair, Scott E. Reed, Jingwei Zhang, Konrad
Zolna, Jeff Clune, Nando de Freitas, Satinder Singh, and
Tim Rockt¨aschel. Genie: Generative interactive environments. In _International_ _Conference_ _on_ _Machine_ _Learning_,
pages 4603–4623, 2024. 3

[5] Yiwen Chen, Guosheng Lin, and Chi Zhang. Code world

model: Coding agent as world brain. _arXiv_ _preprint_
_arXiv:2608.25927_, 2026. 2, 3

[6] Decart, Julian Quevedo, Quinn McIntyre, Spruce Campbell,

Xinlei Chen, and Robert Wachen. Oasis: A universe in a
transformer. [https://oasis-model.github.io/,](https://oasis-model.github.io/)
2024. 2, 3

[7] Guian Fang, Shengju Qian, Dongyue Lu, Junchao Huang,

Lutao Jiang, Xin Wang, Yiren Song, Li Jiang, and
Mike Zheng Shou. SolarRenderer: Few-step generative reference rendering. _arXiv preprint arXiv:2610.28630_, 2026. 6,
7

[8] Shaoheng Fang, Yiqun Mei, Hanwen Jiang, Xin Sun, Haitian

Zheng, Hao Tan, Kalyan Sunkavalli, Georgios Pavlakos,
Qixing Huang, and Yiwei Hu. AgiWorld: An agentic video
world model for building persistent worlds. _arXiv_ _preprint_
_arXiv:2611.02341_, 2026. 3

[9] Weixi Feng, Wanrong Zhu, Tsu-Jui Fu, Varun Jampani, Ar
jun R. Akula, Xuehai He, Sugato Basu, Xin Eric Wang,
and William Yang Wang. LayoutGPT: Compositional visual
planning and generation with large language models. In _Ad-_
_vances in Neural Information Processing Systems_, 2023. 3




[10] Ruiyuan Gao, Kai Chen, Enze Xie, Lanqing Hong, Zhen
guo Li, Dit-Yan Yeung, and Qiang Xu. MagicDrive: Street
view generation with diverse 3D geometry control. In _In-_
_ternational_ _Conference_ _on_ _Learning_ _Representations_, 2024.
3

[11] Zelin Gao, Qiuyu Wang, Jiapeng Zhu, Jingye Chen, Zichen

Liu, Qingyan Bai, Jiahao Wang, et al. Infinite worlds
with versatile interactions. _arXiv preprint arXiv:2607.07534_,
2026. 3

[12] Yuchao Gu, Guian Fang, Yuxin Jiang, Weijia Mao, Song

Han, Han Cai, and Mike Zheng Shou. AnyFlow: Any-step
video diffusion model with on-policy flow map distillation.
_arXiv preprint arXiv:2605.13724_, 2026. 7

[13] Yuwei Guo, Ceyuan Yang, Anyi Rao, Zhengyang Liang,

Yaohui Wang, Yu Qiao, Maneesh Agrawala, Dahua Lin, and
Bo Dai. AnimateDiff: Animate your personalized text-toimage diffusion models without specific tuning. In _Interna-_
_tional Conference on Learning Representations_, 2024. 3

[14] Hao He, Yinghao Xu, Yuwei Guo, Gordon Wetzstein, Bo

Dai, Hongsheng Li, and Ceyuan Yang. CameraCtrl: Enabling camera control for video diffusion models. In _Inter-_
_national Conference on Learning Representations_, 2025. 3

[15] Kang He, Wenshuo Peng, Zihui Gao, Jiaming Tan, Kaipeng

Zhang, and Yongtao Ge. Sekai2: From world exploration to interactive world modeling. _arXiv_ _preprint_
_arXiv:2608.09449_, 2026. 6

[16] Ziniu Hu, Ahmet Iscen, Aashi Jain, Thomas Kipf, Yisong

Yue, David A. Ross, Cordelia Schmid, and Alireza Fathi.
SceneCraft: An LLM agent for synthesizing 3D scene as
blender code. _arXiv preprint arXiv:2403.01248_, 2024. 2

[17] Junchao Huang, Guian Fang, Shengju Qian, Xianghao Kong,

Zhuoran Zhao, Wei Huang, Yihua Du, Zixin Zhang, Justin
Cui, Yuchao Gu, Yukang Chen, Xinting Hu, Tianyu He,
Shaoshuai Shi, Zhuotao Tian, Xin Wang, Mike Zheng Shou,
and Li Jiang. SolarWM: Open data and scalable training for long-horizon video world models. _arXiv_ _preprint_
_arXiv:2609.02886_, 2026. 3, 7

[18] Ziqi Huang, Fan Zhang, Xiaojie Xu, Yinan He, Jiashuo Yu,

Ziyue Dong, Qianli Ma, Nattapol Chanpaisit, Chenyang Si,
Yuming Jiang, Yaohui Wang, Xinyuan Chen, Ying-Cong
Chen, Limin Wang, Dahua Lin, Yu Qiao, and Ziwei Liu.
VBench++: Comprehensive and versatile benchmark suite
for video generative models. _IEEE Transactions on Pattern_
_Analysis and Machine Intelligence_, 2025. 7

[19] Zehuan Huang, Tianxing Xu, Chunli Peng, Cheng Zhang,

Zeyi Zheng, Yifei Song, Zekai Gu, Zhipeng Yu, Peng Wang,
and Yanpei Cao. EdenLive: Real-time generative rendering
from any visual reference. [https://vast-eden.ai/](https://vast-eden.ai/?p=edenlive)
[?p=edenlive, 2026.](https://vast-eden.ai/?p=edenlive) 6, 7

[20] Zheng-Hui Huang, Guixu Lin, Jiacheng Lin, Yi-Chuan

Huang, Ruihan Yu, Muyao Niu, Siqi Yang, Yu-Lun Liu,
Yung-Yu Chuang, Kaipeng Zhang, and Zhixiang Wang. Programmable world model. _arXiv preprint arXiv:2609.10540_,
2026. 3

[21] Weijie Kong, Qi Tian, Zijian Zhang, Rox Min, Zuozhuo

Dai, Jin Zhou, Jiangfeng Xiong, Xin Li, Bo Wu, Jianwei Zhang, Kathrina Wu, Qin Lin, Junkun Yuan, Yanxin



9

Long, Aladdin Wang, Andong Wang, Changlin Li, Duojun
Huang, Fang Yang, Hao Tan, Hongmei Wang, Jacob Song,
Jiawang Bai, Jianbing Wu, Jinbao Xue, Joey Wang, Kai
Wang, Mengyang Liu, Pengyu Li, Shuai Li, Weiyan Wang,
Wenqing Yu, Xinchi Deng, Yang Li, Yi Chen, Yutao Cui,
Yuanbo Peng, Zhentao Yu, Zhiyu He, Zhiyong Xu, Zixiang
Zhou, Zunnan Xu, Yangyu Tao, Qinglin Lu, Songtao Liu,
Daquan Zhou, Hongfa Wang, Yong Yang, Di Wang, Yuhong
Liu, Jie Jiang, and Caesar Zhong. HunyuanVideo: A systematic framework for large video generative models. _arXiv_
_preprint arXiv:2412.03603_, 2024. 3

[22] Yuheng Li, Haotian Liu, Qingyang Wu, Fangzhou Mu, Jian
wei Yang, Jianfeng Gao, Chunyuan Li, and Yong Jae Lee.
GLIGEN: Open-set grounded text-to-image generation. In
_Proceedings_ _of_ _the_ _IEEE/CVF_ _Conference_ _on_ _Computer_ _Vi-_
_sion and Pattern Recognition_, pages 22511–22521, 2023. 3

[23] Zhen Li, Chuanhao Li, Xiaofeng Mao, Shaoheng Lin, Ming

Li, Shitian Zhao, et al. Sekai: A video dataset towards world
exploration. In _Advances in Neural Information Processing_
_Systems_, 2025. 6

[24] Shilong Liu, Zhaoyang Zeng, Tianhe Ren, Feng Li, Hao

Zhang, Jie Yang, Qing Jiang, Chunyuan Li, Jianwei Yang,
Hang Su, Jun Zhu, and Lei Zhang. Grounding DINO: Marrying DINO with grounded pre-training for open-set object
detection. _arXiv preprint arXiv:2303.05499_, 2023. 7

[25] Wan-Duo Kurt Ma, John P. Lewis, and W. Bastiaan Kleijn.

TrailBlazer: Trajectory control for diffusion-based video
generation. In _SIGGRAPH_ _Asia_ _Conference_ _Papers_, pages
97:1–97:11, 2024. 3

[26] Xiaofeng Mao, Peijia Lin, Shaohao Rui, Yibo Zhang, Haibin

Wan, and Weijie Ma. LynnReal-Omni: Native multimodal video generation for agentic visual workflows. _arXiv_
_preprint arXiv:2609.15863_, 2026. 6, 7

[27] MiniMax. MiniMax-H3. [https://github.com/](https://github.com/MiniMax-AI/MiniMax-H3)
[MiniMax-AI/MiniMax-H3, 2026.](https://github.com/MiniMax-AI/MiniMax-H3) 5

[28] Joon Sung Park, Joseph C. O’Brien, Carrie J. Cai, Mered
ith Ringel Morris, Percy Liang, and Michael S. Bernstein.
Generative agents: Interactive simulacra of human behavior.
In _Proceedings_ _of_ _the_ _ACM_ _Symposium_ _on_ _User_ _Interface_
_Software and Technology_, pages 2:1–2:22, 2023. 3

[29] Nicholas Pfaff, Thomas Cohn, Sergey Zakharov, Rick

Cory, and Russ Tedrake. SceneSmith: Agentic generation of simulation-ready indoor scenes. _arXiv_ _preprint_
_arXiv:2602.09153_, 2026. 2, 3

[30] Runjia Qian, Zile Wang, Jihai Zhang, Kai Zou, Wei Yu, Jiax
ing Li, Zexiang Liu, Yaokun Li, Fei Kang, Kaichen Huang,
Mengyin An, Haobo Zhang, Biao Jiang, Jiahua Wang,
Haofeng Sun, Yang Liu, and Yangguang Li. Matrix-Game
3.5: Enhancing real-time streaming interactive world models with patch memory. _arXiv_ _preprint_ _arXiv:2608.29910_,
2026. 2, 3

[31] Robbyant Team, Zelin Gao, Qiuyu Wang, Yanhong Zeng,

Jiapeng Zhu, Ka Leong Cheng, et al. Advancing open-source
world models. _arXiv preprint arXiv:2601.20540_, 2026. 6, 7

[32] Wenqiang Sun, Haiyu Zhang, Haoyuan Wang, Junta Wu,

Zehan Wang, Zhenwei Wang, Yunhong Wang, Jun Zhang,
Tengfei Wang, and Chunchao Guo. WorldPlay: Towards



long-term geometric consistency for real-time interactive
world modeling. _arXiv preprint arXiv:2512.14614_, 2025. 2,
3

[33] Team Wan et al. Wan: Open and advanced large-scale video

generative models. _arXiv preprint arXiv:2503.20314_, 2025.
3

[34] Dani Valevski, Yaniv Leviathan, Moab Arar, and Shlomi

Fruchter. Diffusion models are real-time game engines.
In _International_ _Conference_ _on_ _Learning_ _Representations_,
2025. 3

[35] Vikram Voleti, Chun-Han Yao, Mark Boss, Adam Letts,

David Pankratz, Dmitry Tochilkin, Christian Laforte, Robin
Rombach, and Varun Jampani. SV3D: novel multi-view synthesis and 3D generation from a single image using latent
video diffusion. In _European_ _Conference_ _on_ _Computer_ _Vi-_
_sion_, pages 439–457, 2024. 3

[36] Guanzhi Wang, Yuqi Xie, Yunfan Jiang, Ajay Mandlekar,

Chaowei Xiao, Yuke Zhu, Linxi Fan, and Anima Anandkumar. Voyager: An open-ended embodied agent with large
language models. _Transactions_ _on_ _Machine_ _Learning_ _Re-_
_search_, 2024. 3

[37] Jiawei Wang, Yuchen Zhang, Jiaxin Zou, Yan Zeng, Guo
qiang Wei, Liping Yuan, and Hang Li. Boximator: Generating rich and controllable motions for video synthesis. In _In-_
_ternational Conference on Machine Learning_, pages 52274–
52289, 2024. 3

[38] Weiyun Wang, Zhangwei Gao, Lixin Gu, Hengjun Pu, Long

Cui, Xingguang Wei, et al. InternVL3.5: Advancing opensource multimodal models in versatility, reasoning, and efficiency. _arXiv preprint arXiv:2508.18265_, 2025. 2

[39] Wen Wang, Canyu Zhao, Hao Chen, Zhekai Chen, Kecheng

Zheng, and Chunhua Shen. AutoStory: Generating diverse
storytelling images with minimal human efforts. _Interna-_
_tional Journal of Computer Vision_, 133(6):3083–3104, 2025.
3

[40] Zeqi Xiao, Yushi Lan, Yifan Zhou, Wenqi Ouyang, Shuai

Yang, Yanhong Zeng, and Xingang Pan. WorldMem: Longterm consistent world simulation with memory. In _Advances_
_in Neural Information Processing Systems_, 2025. 3

[41] Jiacong Xu, Hanwen Jiang, Zhixin Shu, Kalyan Sunkavalli,

Vishal M. Patel, and Yiqun Mei. Wonder: Video world
model done better. _arXiv preprint arXiv:2607.26037_, 2026.
3

[42] Xiangpeng Yang, Linchao Zhu, Hehe Fan, and Yi Yang.

VideoGrain: Modulating space-time attention for multigrained video editing. In _International Conference on Learn-_
_ing Representations_, 2025. 3, 5

[43] Yue Yang, Fan-Yun Sun, Luca Weihs, Eli VanderBilt, Al
varo Herrasti, Winson Han, Jiajun Wu, Nick Haber, Ranjay
Krishna, Lingjie Liu, Chris Callison-Burch, Mark Yatskar,
Aniruddha Kembhavi, and Christopher Clark. Holodeck:
Language guided generation of 3D embodied AI environments. In _Proceedings of the IEEE/CVF Conference on Com-_
_puter_ _Vision_ _and_ _Pattern_ _Recognition_, pages 16227–16237,
2024. 2

[44] Zhuoyi Yang, Jiayan Teng, Wendi Zheng, Ming Ding, Shiyu

Huang, Jiazheng Xu, Yuanming Yang, Wenyi Hong, Xiaohan Zhang, Guanyu Feng, Da Yin, Yuxuan Zhang, Weihan



10

Wang, Yean Cheng, Bin Xu, Xiaotao Gu, Yuxiao Dong, and
Jie Tang. CogVideoX: Text-to-video diffusion models with
an expert transformer. In _International Conference on Learn-_
_ing Representations_, 2025. 3

[45] Tianwei Yin, Micha¨el Gharbi, Richard Zhang, Eli Shecht
man, Fredo Durand, William T. Freeman, and Taesung Park.
One-step diffusion with distribution matching distillation. In
_Proceedings_ _of_ _the_ _IEEE/CVF_ _Conference_ _on_ _Computer_ _Vi-_
_sion and Pattern Recognition_, 2024. 7

[46] Jiwen Yu, Jianhong Bai, Yiran Qin, Quande Liu, Xintao

Wang, Pengfei Wan, Di Zhang, and Xihui Liu. Context as
memory: Scene-consistent interactive long video generation
with memory retrieval. _arXiv_ _preprint_ _arXiv:2506.03141_,
2025. 3, 5

[47] Shenghai Yuan, Yuanyang Yin, Zongjian Li, Xinwei Huang,

Xiao Yang, and Li Yuan. Helios: Real real-time long video
generation model. _arXiv_ _preprint_ _arXiv:2603.04379_, 2026.
7

[48] Xiaoyu Zhan, Xinyu Wang, Xiaohong Zhang, Huanjie Zhu,

Tengjiao Sun, Pengcheng Fang, Jiaxing Yu, Yanwen Guo,
and Dongjie Fu. Magpie: Real-time world renderer for interactive games. _arXiv preprint arXiv:2608.27168_, 2026. 2,
3, 5

[49] Hong Zhang, Zhongjie Duan, Xingjun Wang, Yingda

Chen, and Yu Zhang. EliGen: Entity-level controlled
image generation with regional attention. _arXiv_ _preprint_
_arXiv:2501.01097_, 2025. 3

[50] Zhixiong Zhang, Yizhuo Li, Shuangrui Ding, Yuhang Zang,

Shengyuan Ding, Long Xing, Yibin Wang, Qiaosheng
Zhang, and Jiaqi Wang. SetCon: Towards open-ended referring segmentation via set-level concept prediction. _arXiv_
_preprint arXiv:2605.20110_, 2026. 6

[51] Canyu Zhao, Mingyu Liu, Wen Wang, Weihua Chen,

Fan Wang, Hao Chen, Bo Zhang, and Chunhua Shen.
MovieDreamer: Hierarchical generation for coherent long
visual sequences. In _International_ _Conference_ _on_ _Learning_
_Representations_, 2025. 3

[52] Min Zhao, Hongzhou Zhu, Bokai Yan, Zihan Zhou, Yimin

Chen, Honglie Wang, Wenqiang Sun, Zhengwei Fang,
Zizheng Xun, Zihao Li, Kaiwen Zheng, Guande He, Xiao
Yang, Chongxuan Li, Fan Bao, and Jun Zhu. minWM:
A full-stack open-source framework for real-time interactive video world models. _arXiv preprint arXiv:2605.30263_,
2026. 3

[53] Yueming Zhao, Hongyu Yang, and Di Huang. SceneGenesis:

3D scene synthesis via semantic structural priors and meshguided video-geometry fusion. _Proceedings_ _of_ _the_ _AAAI_
_Conference_ _on_ _Artificial_ _Intelligence_, 40(16):13305–13313,
2026. 2

[54] Yang Zhou, Yifan Wang, Jianjun Zhou, Wenzheng Chang,

Haoyu Guo, Zizun Li, et al. OmniWorld: A multi-domain
and multi-modal dataset for 4D world modeling. In _Interna-_
_tional Conference on Learning Representations_, 2026. 6

[55] Haoyi Zhu, Haozhe Liu, Yuyang Zhao, Tian Ye, Jun
song Chen, Jincheng Yu, Tong He, Song Han, and Enze
Xie. SANA-WM: Efficient minute-scale world modeling
with hybrid linear diffusion transformer. _arXiv_ _preprint_
_arXiv:2605.15178_, 2026. 6, 7



11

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

