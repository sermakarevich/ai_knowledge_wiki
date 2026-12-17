> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Just-in-Time Worlds: An Agentic World Model That Grows Where You Go

**In one sentence:** JiT-World grows a persistent, continuously explorable world just in time by having coding and NPC agents specify 3D boxes and executable programs on demand, a world engine execute them and project the boxes to 2D under the user's camera, and a streaming video model render each clip from those 2D boxes, text descriptions, and past clips retrieved by camera pose.

## Key points

- A just-in-time world must create each new region before the user reaches it, preserve the consequences of user and non-player character (NPC) actions, and keep evolving outside the current view.
- Video models generate realistic detail but keep no explicit world state to preserve changes, whereas coding agents can build and update explicit worlds but cannot practically model every surface and motion in real time, particularly foliage, fluids, and complex character interactions.
- The key insight is that agents only need to specify object-level spatial intent, leaving detailed geometry, appearance, and motion to video priors expressed in a box described as a few numbers per object.
- The interface between agents and the video model is 2D boxes: agents build 3D box layouts and programs for NPCs on demand, a world engine executes them and projects the boxes into 2D under the user's camera, and the video model generates each clip from these 2D boxes together with past clips retrieved by camera pose.
- Because 2D boxes can be tracked from in-the-wild videos, the video model learns this interface without expensive paired 3D annotations or scene reconstruction, unlike coarse meshes, depth maps, or semantic maps that fit the setting poorly.
- Each entity in the world has a persistent identity, a semantic description, and a 3D bounding box; a construction agent plans new regions as users explore, and LLM-driven NPC agents compose programs from their character profiles, observations, and execution histories.
- Experiments reported in this chunk claim on-demand world construction, persistent user and NPC interaction, and out-of-sight dynamics in one continuously explorable world, including folding a towel or handing a cup to another person without constructing detailed assets for each interaction.
- By delegating world construction and behavior to coding agents and visual realization to video models, JiT-World is claimed to benefit directly from future progress in both, with stronger agents building richer and more interactive worlds and stronger video models rendering them more realistically.

---

## Abstract

> "We aim for a world that is not authored in advance but grows wherever the user goes."

The abstract states that combining coding agents and a streaming video model requires an interface that agents can construct fast enough to stay ahead of the user and that video models can learn from, whereas existing proxies such as coarse meshes are slow to build online and costly to pair with real videos for training.

> "Our key insight is that agents only need to specify object-level spatial intent, leaving detailed geometry, appearance, and motion to video priors."

The system connects coding agents and a streaming video model through 2D boxes. Agents build 3D box layouts and programs for non-player characters (NPCs) on demand, and a world engine executes them and projects the boxes into 2D under the user's camera. The video model generates each clip from these 2D boxes together with past clips retrieved by camera pose.

![Figure 1. A world that grows where you go.](images/source-p1-1.png)

Figure 1 caption in the source: "A world that grows where you go. JiT-World builds the world just in time as the user explores. Agents lay out each new region with 3D boxes before the user arrives, and a video model renders the view from these boxes."

The abstract reports that experiments show JiT-World brings on-demand world construction, persistent user and NPC interaction, and out-of-sight dynamics into one continuously explorable world, which neither video models nor coding agents achieve alone. Homepage given in the chunk: https://volcverse.github.io/JiT-World.

## 1. Introduction

Meeting the just-in-time requirements is challenging for three reasons given in the source:

1. Video models keep no explicit world state. Memory mechanisms can recall past observations, but an object moved while out of view leaves no observation to recall.
2. LLM coding agents can build and update explicit 3D worlds and compose executable behavior, yet modeling every surface and motion in real time becomes impractical as the world expands, particularly for foliage, fluids, and complex character interactions.
3. Existing interfaces through coarse meshes, depth maps, or semantic maps fit poorly: writing mesh geometry slows construction when new regions must be ready as the user arrives; fine interactions need detailed shapes and articulated motion that agents cannot reliably specify; and training requires paired proxies and videos at scale, but aligned meshes and videos are scarce, and depth or semantic maps still need scene geometry to be rendered.

These complementary strengths suggest a division of responsibilities, in which agents and a world engine maintain what exists and how it changes, while a video model generates its detailed visual realization.

The proposed division in JiT-World is:

- Each entity has a persistent identity, a semantic description, and a 3D bounding box.
- A construction agent plans new regions as users explore.
- LLM-driven NPC agents compose programs from their character profiles, observations, and execution histories.
- A world engine executes these programs together with user actions, retains their consequences even outside the current view, and projects the 3D boxes into 2D boxes under the user's camera.
- The video model then generates each clip from these 2D boxes, text descriptions, and past clips retrieved by camera pose.

In contrast to proxy-based approaches that render predefined scenes such as MagPie, JiT-World builds its world while the user explores and lets agents keep changing it. The source claims boxes address all three proxy limitations: the underlying 3D boxes are much cheaper for agents to build than meshes, so new regions are ready before the user arrives and new interactions are prepared several times faster than with coarse meshes; because boxes leave shape and motion to the video model, fine interactions no longer depend on how well agents can model them; and their 2D projections can be tracked from in-the-wild videos, so the video model learns this interface without expensive paired 3D annotations or scene reconstruction. No exact numeric speedup, token count, IoU, or rating values are given in this chunk; the results are referred to Tab. 1 and Figs. 3–5.

Qualitative and comparative claims in the introduction:

- JiT-World supports open-ended exploration and interactions, such as folding a towel or handing a cup to another person, without constructing detailed assets for each interaction (Fig. 3).
- Compared with five video-generation baselines, JiT-World follows the specified object motion most closely, achieving the highest IoU, action-completion rating, and visual-quality rating (Tab. 1).
- Boxes remove the boundary wait that coarse meshes incur when the user enters a new region (Fig. 4).
- The generated video shows NPCs at their updated positions when the camera returns (Fig. 5).

Contributions listed in the source:

- JiT-World, an agentic world model that grows the world wherever the user goes, unifying just-in-time world construction, persistent user and NPC interaction, and out-of-sight dynamics in a single continuously explorable world.
- A 2D box interface that makes just-in-time construction fast: agents specify object-level spatial intent through 3D boxes, reducing token cost and construction time compared with coarse meshes, and the video model learns from 2D boxes tracked in in-the-wild videos without paired 3D annotations.
- Experiments showing JiT-World follows box conditions more closely than existing video-generation baselines with the highest visual-quality rating, uses fewer output tokens and prepares new regions and interactions faster than coarse meshes, and reflects out-of-view changes when users return.

## 2. Related Work

### 2.1. Agents for World Construction and Behavior

LLM agents can build virtual worlds and control their characters: they arrange 3D assets into embodied environments, write Blender code refined through visual feedback, and assemble simulation-ready scenes. For behavior, generative agents plan daily activities from memory and reflection, and Voyager writes executable skills from environment feedback. Because a graphics engine renders the result in those approaches, agents must model every visible surface and motion. JiT-World keeps agents responsible for construction and behavior but asks them only for 3D boxes with text descriptions, leaving detailed appearance and motion to the video model.

### 2.2. Video World Models

Video diffusion advances have enabled video world models that generate the observations of interactive environments. Interactive models learn action-conditioned generation from gameplay videos and now run as real-time causal streams with camera control. For long-horizon consistency, they retrieve past frames by camera pose or keep them in memory. Such memory recalls only what the camera has seen, so an object moved out of view leaves no observation to recall. Agents in LingBot-World 2.0 choose character actions, and in the concurrent AgiWorld an agent directs the camera journey, but their decisions persist only in generated views. JiT-World keeps pose-based retrieval and adds an explicit world state whose boxes specify where entities are now.

### 2.3. Proxy-Conditioned Generation

GLIGEN and EliGen ground entity descriptions in image regions, and LayoutGPT and AutoStory let language models plan these layouts. In video, box sequences and trajectories control object motion, regional prompts guide editing, and 3D boxes control street-view synthesis. These methods take given boxes for one image or clip and keep no world state.

Closer systems that keep world state and pass it to a video model through a proxy include MagPie, which generates game frames from white-box renders of designer-built scenes, and Code World Model, which learns coarse primitive and depth proxies from paired gameplay recordings. JiT-World instead extends the world as users explore, lets NPC agents decide their own actions, and learns from 2D boxes tracked in in-the-wild videos. The concurrent Programmable World Model also renders engine-maintained 3D boxes with a video model, but its controls cover only entities detected in the first frame, leaving the background uncontrolled and the world fixed to that initial scene. JiT-World represents every scene element, including the background, as boxes that agents construct as the user explores, so the world keeps growing.

## 3. Method

The chunk ends at the opening of this section: "Given a world description and user actions, JiT-World generates an explorable world as a stream of video blocks (Fig" — the sentence and figure reference are truncated in the supplied chunk, so no further method details are stated here.

**Covers:** Title page and author/affiliation lines, Abstract, §1 Introduction, §2 Related Work (§§2.1–2.3), and opening lines of §3 Method.
