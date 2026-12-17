> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Retrieving visual history from world coordinates
**In one sentence:** JiT-World indexes completed video blocks by camera pose to supply the first frame, the preceding block, and the two closest earlier blocks as appearance history alongside current box conditions, and its experiments show this pose-based retrieval and box interface improve spatial control and consistency at far lower construction cost than coarse meshes.
## Key points
- Completed video blocks are indexed by camera pose: the first frame supplies initial appearance, the preceding block supports local continuity, and two retrieved blocks provide context beyond the recent window.
- The first frame comes from the real video in training and from GPT-Image at inference, and current box conditions and historical video enter the same attention operation.
- For the next block, earlier blocks excluding the preceding one are ranked by closeness of camera position and orientation to the next block; the two closest are supplied in chronological order, each keeping all of its latent tokens.
- The video model is built on MiniMax-H3 with frozen pretrained weights, LoRA adapters of rank 128 and scaling $\alpha = 128$, 832 × 480 video, and approximately 100,000 clips from Sekai, Sekai2, and OmniWorld.
- Training has three stages: 124-frame box-to-video adaptation at learning rate $10^{-4}$, teacher-forcing adaptation in 17-frame blocks with the preceding block dropped with probability 0.5, and distribution-matching distillation to four denoising steps at learning rate $10^{-5}$.
- On 30 scenes in Table 1, JiT-World reaches IoU 0.691, GPT Astra action completion 3.80, and GPT Astra visual quality 3.53 versus 3.33 for the strongest baseline, with its VBench quality score within 1.61 points of the best baseline.
- On 30 paired 96-object scenes, DeepSeek Flash uses 981.0 output tokens for 3D boxes versus 11,214.3 tokens (11.43×) for Three.js coarse meshes, and a chunk takes 1.52 s with boxes versus 14.09 s with coarse meshes during exploration.
- Pose-based history retrieval gives the best appearance-consistency numbers in Table 4 (DINO 0.825, LPIPS 0.154, PSNR 20.10, SSIM 0.504), while box conditioning ablation shows removing regional attention lowers keyframe IoU from 0.960 to 0.874 and removing the box-outline video lowers it to 0.695.
---
## Retrieving visual history from world coordinates
Visual history provides appearance references for entities whose current states are stored by the world engine. Completed video blocks are indexed by camera pose to retrieve earlier views. The first frame supplies initial appearance, the preceding block supports local continuity, and two retrieved blocks provide context beyond the recent window.

> "Current box conditions and historical video enter the same attention operation, allowing the video model to use earlier appearance together with updated spatial conditions."

For the next block, earlier blocks are ranked excluding the preceding one by how close their camera positions and orientations are to those of the next block. The two closest blocks are supplied in chronological order, each keeping all of its latent tokens. Figure 5 shows how NPCs appear in new positions when the camera returns (see Section 4.4 below).

## 4. Experiments
JiT-World is evaluated as a pipeline connecting agent-driven world construction to streaming video generation: whether the video model follows box conditions (Section 4.2), whether boxes reduce construction cost compared with coarse meshes (Section 4.3), whether world changes persist outside the current view (Section 4.4), and ablations (Section 4.5).

### 4.1. Implementation Details
**Backbone and data.** The video model is built on MiniMax-H3, with pretrained weights frozen and LoRA adapters trained at rank 128 and scaling parameter $\alpha = 128$ in the attention query, key, value, and output projections and the feed-forward layers. Videos are processed at 832 × 480 resolution. The training set contains approximately 100,000 clips from Sekai [23], Sekai2 [15], and OmniWorld [54]. Qwen3.8 provides scene descriptions and object categories, and SetCon [50] tracks the corresponding instances. Tracked masks are converted into tight 2D boxes and paired with their trajectories and text descriptions and the original videos.

| Stage | Conditioning / objective | Key settings |
|---|---|---|
| Stage 1: Box-to-video adaptation | Flow-matching objective to generate RGB video conditioned on the first frame, box-outline video, a global prompt, and entity descriptions; regional attention binds each entity description to its box trajectory | 124-frame clips, learning rate $10^{-4}$ with AdamW |
| Stage 2: Teacher-forcing adaptation | Causal generation in 17-frame blocks; target block conditioned on the first frame, the preceding ground-truth block, and two complete earlier ground-truth blocks from the same recording | Preceding block dropped with probability 0.5 to encourage use of nonlocal history; at inference history consists of previously generated blocks |
| Stage 3: Distribution matching distillation | Distill the causal model with DMD [45]; retained history perturbed with Gaussian noise [47] | Four denoising steps, timestep shift 3, student and critic learning rate $10^{-5}$, five critic updates per student update |

### 4.2. Main Results
**Qualitative results.** Figure 3 covers six cases: (a) Roaming — turn around on a boardwalk, passing the sea view; (b) Folding — fold a towel in half, then in half again; (c) Throw and catch — two players toss a ball back and forth; (d) Hand–object — place a cup on a coaster; (e) State change — close a box lid over the object inside; (f) Social — hand a cup to another person. Each case shows the 3D box world (top), projected 2D boxes (middle), and generated video (bottom) at four times. The video model generates video in streaming blocks from the first frame, 2D box conditions, text, and generated visual history.

> "It receives no 3D box geometry directly."

In the towel-folding case, boxes represent the changing object extent, leaving cloth shape and hand motion to generation.

**Video model comparison.** Table 1 compares JiT-World with five baselines on 30 scenes. Methods share the initial frame. SolarRenderer, LynnReal-Omni, and EdenLive receive the same 2D box conditions; LingBot-World-Fast and SANA-WM use camera trajectories, so they serve as references for camera-controlled world models rather than equal-condition baselines. IoU measures overlap between projected target boxes and Grounding DINO detections [24] on moving tracks, sampled at 2 fps, with missed detections scored zero. GPT Astra rates action completion and visual quality on a 0–4 scale from anonymized frame sequences. Six VBench-I2V dimensions and the weighted quality score are also reported. Higher is better for all columns.

Table 1. Video model comparison on 30 scenes (exact values; the six VBench-I2V dimension values are listed in source order).

| Method | IoU | GPT Astra action completion (0–4) | GPT Astra visual quality (0–4) | VBench-I2V dimensions (source order) | VBench quality score |
|---|---|---|---|---|---|
| SolarRenderer [7] | 0.422 | 2.93 | 2.47 | 76.02, 58.80, 88.56, 91.12, 99.22, 53.33 | 78.95 |
| LynnReal-Omni [26] | 0.501 | 3.60 | 3.33 | 77.84, 55.13, 88.79, 90.90, 99.26, 46.67 | 78.03 |
| EdenLive [19] | 0.512 | 2.60 | 2.47 | 75.60, 59.63, 89.08, 91.22, 99.20, 33.33 | 77.33 |
| LingBot-World-Fast [31] | 0.140 | 2.47 | 2.27 | 74.76, 56.98, 87.89, 89.65, 98.48, 53.33 | 77.43 |
| SANA-WM [55] | 0.131 | 1.53 | 2.00 | 74.33, 55.33, 88.02, 90.59, 98.63, 66.67 | 78.61 |
| JiT-World | 0.691 | 3.80 | 3.53 | 76.19, 55.71, 90.05, 90.39, 99.21, 40.00 | 77.34 |

JiT-World obtains the highest IoU, action-completion rating, and visual-quality rating, with a visual-quality rating of 3.53 compared with 3.33 for the strongest baseline. Its VBench quality score is within 1.61 points of the best baseline.

### 4.3. Benefit of Boxes as a Proxy
**Lower construction cost.** On 30 paired 96-object scenes, DeepSeek Flash uses 11.43× as many output tokens for Three.js coarse meshes as for boxes (Table 2). Both representations share the same scene brief and layout constraints, and the values average DeepSeek Flash's first responses over the 30 paired scenes.

Table 2. Output tokens per 96-object scene.

| Proxy | Mean output tokens ↓ | Relative cost ↓ |
|---|---|---|
| 3D box | 981.0 | 1.00× |
| Three.js coarse mesh | 11,214.3 | 11.43× |

During exploration, a chunk takes 1.52 s to construct with boxes and 14.09 s with coarse meshes on average, and box layouts also score higher in layout plausibility (supplementary Sec. B).

**Preparing new regions ahead of the user.** The engine projects boxes as soon as the layout is ready. In the forest example (Fig. 4), boxes are ready on arrival and coarse meshes take another 7.69 s. Figure 4(a) shows waiting time at the boundary of a new 64-object, 32 m × 32 m forest region, with construction starting 16 m ahead.

**Faster setup for open-ended interactions.** For lift-and-carry and tray handover, box setup takes 1.21 s and 1.03 s. Coarse meshes take 4.53 s and 6.56 s (Fig. 4). Figure 4(b) measures time from the LLM request until the interaction trajectory and required assets are saved and checked. Both representations in Figure 4 are generated by the same LLM with shared object lists, sizes, and constraints.

### 4.4. Out-of-Sight Dynamics
In Fig. 5, the world engine keeps updating NPCs, a duck, and a pedestrian after they leave the view. When the camera returns, the video model renders their updated positions from the projected boxes. Supplementary Sec. A varies only the NPC action within the same scene.

Figure 5 cases: (a) an NPC steps onto a stone bench and is standing on it when the camera returns; (b) an NPC walks to the red stool, stops, and has stopped next to the red stool on return; (c) a duck drifts behind the planting island and reappears; (d) a pedestrian walks right and out of the original view, into the side view, and is outside the frame when the camera turns back.

![Figure 5, out-of-sight dynamics](images/source-p8-1.png)
![Figure 5, out-of-sight dynamics](images/source-p8-2.png)
![Figure 5, out-of-sight dynamics](images/source-p8-3.png)
![Figure 5, out-of-sight dynamics](images/source-p8-4.png)
![Figure 5, out-of-sight dynamics](images/source-p8-5.png)
![Figure 5, out-of-sight dynamics](images/source-p8-6.png)
![Figure 5, out-of-sight dynamics](images/source-p8-7.png)
![Figure 5, out-of-sight dynamics](images/source-p8-8.png)
![Figure 5, out-of-sight dynamics](images/source-p8-9.png)
![Figure 5, out-of-sight dynamics](images/source-p8-10.png)

### 4.5. Ablation Studies
**Box conditioning.** Bidirectional models are used for the box-conditioning ablation.

Table 3. Box-conditioning ablation using bidirectional models.

| Setting | Keyframe geometric IoU ↑ | VBench quality score ↑ |
|---|---|---|
| Box video only | 0.874 | 82.82 |
| Regional attention only | 0.695 | 82.30 |
| Both | 0.960 | 82.67 |

> "Removing regional attention lowers keyframe IoU from 0.960 to 0.874, and removing the box-outline video lowers it to 0.695, while VBench quality changes by at most 0.37 points (Tab. 3). The box-outline video provides most of the spatial control. Regional attention enables finer-grained control by letting text descriptions specify which object appears in each box region and how it looks."

**History retrieval.** Table 4 states that random and pose-based retrieval add two earlier blocks to the previous block.

Table 4. History retrieval ablation.

| History | IoU ↑ | DINO ↑ | LPIPS ↓ | PSNR ↑ | SSIM ↑ |
|---|---|---|---|---|---|
| Random history | 0.543 | 0.746 | 0.237 | 17.82 | 0.450 |
| Previous block only | 0.600 | 0.711 | 0.275 | 16.85 | 0.397 |
| Pose-based retrieval | 0.592 | 0.825 | 0.154 | 20.10 | 0.504 |

**Covers:** Retrieving visual history from world coordinates, plus Section 4 Experiments through Section 4.5 Ablation Studies (implementation details, main results, benefit of boxes as a proxy, out-of-sight dynamics, and box-conditioning and history-retrieval ablations).
