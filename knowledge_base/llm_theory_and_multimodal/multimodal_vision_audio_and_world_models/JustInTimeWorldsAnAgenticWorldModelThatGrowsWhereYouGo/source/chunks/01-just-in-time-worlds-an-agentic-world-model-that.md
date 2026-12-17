# **Just-in-Time Worlds: An Agentic World Model That Grows Where You Go**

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
