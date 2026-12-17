> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Streaming, Multiview Geometry, and Recurrent Generators
**In one sentence:** Looping helps visual models preserve evidence that would otherwise disappear, revise geometric estimates across views, and refine a fixed sample inside a generator — but whether extra passes help depends on the carried state, the supervision, how the budget is split between passes and sampler steps, and whether the metric rewards fidelity or coverage.

## Key points
- In RecurrentVLM, each recurrent layer computes keys and values from its outputs for use by the same layer on the next group of frames; after 2,500 training steps it tracks a ball through 50 swaps in 99 of 100 shell games, but disabling the recurrent cache at inference drops this to 30, whereas VLoop instead revisits a fixed set of sampled frames within one evaluation.
- In DéjàView, each pass receives the endpoints of an interval on a unit time axis, so doubling the planned pass count halves the span of each update, and read-out metrics for estimated 3D points and camera poses improve on average over the trained range.
- For LoFT on the same 81 SpatialBench scenes, widening the initial local window radius from one to three frames cuts absolute trajectory error from 0.5453 to 0.3743 on densely sampled full sequences but raises it from 0.2039 to 0.2482 on medium-length sequences sampled at stride two.
- In LoopMap's synthetic camera ring, a single pass through four global attention layers reaches three hops, while a four-layer model trained with one to eight passes reaches 32 hops in 13 passes and 64 hops in 26–27 passes — about 2.4 hops per pass on average, even though the longest path required in training was 32 hops.
- On real images, after adjustment for dataset, view order, and view count, LoopMap needs an average of 2.2 passes at graph radius one and 3.7 passes at radius seven or greater to reach its tolerance, and AUC@5 rises from 75.5 to 83.9 at radius one and from 63.0 to 81.2 at radius seven or greater between the first pass and adaptive exit.
- Generator cost splits into sampler steps and inner passes: doubling the number of denoiser calls \(S\) at fixed mean pass count doubles layer evaluations, while doubling every \(R_s\) adds fewer whenever \(P+Q>0\); LoopREG's schedule (three passes at \(t \ge 0.6\), two at \(t < 0.6\), averaging 2.416 per call) cuts recurrent-core applications by 19.47% but total block evaluations by only 4.17% versus three passes throughout.
- At 32 block evaluations from 17 distinct blocks, Looped-DiT with exclusive self-attention (XSA) scores 59.1 versus the MiniT2I baseline's 55.2 with standard attention (+3.9 points at the same parameter count, but more computation in training and inference), and at approximately equal inference FLOPs per image, four passes per call beat a single pass with more denoising steps on all four benchmarks.
- A third pass can improve FID while lowering recall for every checkpoint: LoopSiT's FID worsens from 34.45 to 46.41 while LoopREG's improves from 14.71 to 5.34 (and LoopREPA's from 21.93 to 16.74 without a semantic token), yet LoopREG-B/2's recall falls from 0.631 to 0.508 as its precision rises from 0.650 to 0.796.

---
## Streaming introduces a different constraint

Past frames may no longer be available, so the model must preserve evidence as new frames arrive. In RecurrentVLM, each recurrent layer computes keys and values from its outputs for use by the same layer on the next group of frames (Ye et al., 2026a, Sec. 3). After 2,500 training steps, the model tracks a ball through 50 swaps in 99 of 100 shell games. Disabling the recurrent cache at inference reduces that count to 30 (Ye et al., 2026a, Table 4). The cache carries information across groups of frames. VLoop instead revisits a fixed set of sampled frames within one evaluation.

## Revising a geometric estimate

When several views of the same scene are available together, a model can revisit them to estimate the geometry of the scene. It can carry its solution in latent features or pass on an explicit estimate of the geometry. In DéjàView, a shared block alternates attention within and across views to predict scene depth, camera rays, and pose (Burzio et al., 2026, Secs. 3.3–3.5). Training samples a pass count for each batch and supervises the final estimate.

Each DéjàView pass receives the endpoints of an interval on a unit time axis. Doubling the planned pass count halves the span of each update. For example, after four passes a model scheduled for eight is only halfway through that axis, whereas a model scheduled for four has reached the end. To measure progress within a single run, the authors read out successive states without altering the schedule. Metrics for the estimated 3D points and camera poses improve on average over the trained range (Burzio et al., 2026, Fig. 3).

The Looped Foundation Transformer (LoFT) carries latent features through one recurrent stage and explicit geometric estimates through a second (Chen et al., 2026d). During feature aggregation, each frame exchanges information with its temporal neighbors on local passes and with all other frames on global passes. The local window widens as computation proceeds. In the second stage, camera tokens carry estimates of pose and field of view from one pass to the next. The network can take a partial step toward a proposed pose using the geometry of rigid transformations and refine the result on the next pass.

How far a local update should reach varies with the sequence. On the same 81 SpatialBench scenes, increasing the initial window radius from one to three frames changes absolute trajectory error as follows (Chen et al., 2026d, Table 5):

| Sequence type (81 SpatialBench scenes) | Radius 1 | Radius 3 |
|---|---|---|
| Densely sampled full sequences | 0.5453 | 0.3743 |
| Medium-length, stride two | 0.2039 | 0.2482 |

These sequences differ in length as well as spacing. The window controls which frames interact directly during local updates, while global updates already permit comparisons between any pair of frames.

## Extending the range of geometric information

Two cameras may share no visible landmarks even when global attention links their images. Estimating their relative orientation may then require combining rotations through other views. LoopMap isolates the problem of combining rotations in a synthetic ring of cameras. Each pair of overlapping views contributes one link, or hop. A small model receives the relative rotations for these links directly, removing the need to infer them from pixels (Pan et al., 2026, Sec. 5 and App. H).

> The model's _reach_ is the largest _r_ for which it recovers poses on at least 90% of test rings at each distance from one to _r_ hops.

A single pass through four global attention layers reaches three hops. A four-layer model trained with one to eight passes reaches 32 hops in 13 passes and 64 hops in 26–27 passes. The longest path required in training was 32 hops. In the graph task of Section 5.2, a mask limits propagation to one edge per step. Here every view can attend to every other view, and the model's reach grows by about 2.4 hops per pass on average.

For real images, the authors reverse the comparison. They group scenes by how far apart their views are and measure the depth needed to estimate the poses. Two views are linked if their covisibility score is at least 0.1. The _graph radius_ is the smallest number of hops in which some view can reach every other view. A scene has radius one, for instance, if one camera shares enough of its view with every other camera.

> Unlike the reach of a model, the radius is a property of the input.

Let _e∗_ denote the lowest aligned trajectory error in a 32-pass run. The authors record the first pass whose error comes within max(0.05_e∗_, 0.001) of _e∗_. After adjustment for dataset, view order, and view count, the model needs an average of 2.2 passes at radius one and 3.7 at radius seven or greater to reach this tolerance (Pan et al., 2026, Fig. 3 and App. I).

How much do extra passes help when a single view already overlaps every other view? On scenes solved by all methods, the authors report the dataset-adjusted area under the cumulative pose-error curve up to 5° (AUC@5):

| Graph radius | AUC@5, first pass | AUC@5, adaptive exit |
|---|---|---|
| 1 | 75.5 | 83.9 |
| ≥ 7 | 63.0 | 81.2 |

The question pairs in Table 7 show a related pattern. Naming the intermediate entity shortens the chain of lookups, just as a central view shortens the path between cameras. Extra passes still help in both settings. Improvements on short paths are consistent with refinement, although the accuracy measurements leave open which operation changed.

## 6.5. Recurrent computation within a generator

### Denoiser calls and shared-block calls

A reconstruction model revisits the same observations. In diffusion and flow-based generation, each sampling step changes the image the model will see next. The model can still refine a representation several times before that change. At denoiser evaluation _s_, the noisy sample and conditioning input stay fixed while the model applies a shared block _R_s_ times.

Looped-DiT, for instance, updates both image and text representations inside the block (Chng et al., 2026). Only the final readout returns a prediction to the sampler.

Let _S_ count denoiser calls along one sampling trajectory for one guidance branch, including any additional evaluations required by the integrator. With _P_ prefix layers, _B_ layers per pass, and _Q_ suffix layers in each call, the total number of layer evaluations is

$$D_{\mathrm{gen}} = S(P+Q) + B\sum_{s=1}^{S} R_s. \qquad (17)$$

Equation (17) extends the count for one call in Wang et al. (2026g, Eq. 5). It omits projections and differences in the cost per layer. Doubling _S_ at a fixed mean pass count doubles the number of layer evaluations. Doubling every _R_s_ adds fewer evaluations whenever _P_ + _Q_ > 0. An extra pass also revisits the current sample, whereas a sampler step changes it and may require several denoiser calls.

For example, LoopREG runs three passes at diffusion times _t ≥_ 0.6 and two at _t <_ 0.6, averaging 2.416 per call. Compared with three passes throughout, this schedule reduces applications of the recurrent core by 19.47% but total block evaluations by only 4.17% (Wang et al., 2026g, App. D.2). The layers outside the core still run on every call.

### Comparisons at fixed budgets

Looped-DiT applies a five-block segment four times between two stacks of six blocks, giving 32 block evaluations from 17 distinct blocks (Chng et al., 2026). With exclusive self-attention (XSA), Looped-DiT scores 59.1 on average, 3.9 points above the MiniT2I baseline with standard attention at 55.2 (Table 10). The two models have the same parameter count, but Looped-DiT uses more computation in both training and inference.

At 32 block evaluations with deep supervision, the ranking depends on the attention mechanism. With standard attention, Looped-DiT trails the untied model by 0.6 points (57.5 versus 58.1). XSA projects each head's output away from the token's own value direction (Chng et al., 2026, Eqs. 5–6). This change raises the looped score by 1.6 points and the untied score by 0.7, leaving Looped-DiT ahead by 0.3 points (59.1 versus 58.8).

| Denoiser | Parameters (M) | Training cost (GFLOPs) | Inference cost (GFLOPs) | Standard | XSA | Change |
|---|---|---|---|---|---|---|
| MiniT2I | 260 | 441 | 146 | 55.2 | 55.1 | −0.1 |
| Wider | 489 | 805 | 268 | 58.6 | – | – |
| Deeper | 473 | 809 | 267 | 57.7 | – | – |
| Deeper, DS | 473 | 1246 | 267 | 58.1 | 58.8 | +0.7 |
| Looped, DS | 260 | 1246 | 267 | 57.5 | 59.1 | +1.6 |

_Table 10._ Cost and generation quality of B/32 denoisers (Chng et al., 2026, Tables 2, 4, 5, and 8). Training cost is per sample per step and inference cost per denoiser call. Scores average DPG-Bench, PRISM-Bench, T2I-CoReBench, and SpatialGenEval. The last column gives the change from standard to exclusive self-attention (XSA). The last two rows use deep supervision (DS) at depth 32. Dashes mark variants outside the XSA comparison.

Within a single checkpoint, the choice is how to divide an inference budget between recurrent passes and denoising steps. At approximately equal inference FLOPs per image, four passes per call score higher than a single pass with more denoising steps on all four benchmarks (Chng et al., 2026, Fig. 6). For the tested sampler and resolution, this ordering holds across the reported budgets.

### Supervising a shared representation

The benefit of repeating the denoiser can change with the training objective. LoopREG aligns the output of the recurrent segment with features extracted from the clean image by a frozen visual teacher (Wang et al., 2026g). The model denoises a semantic token alongside the image representation, giving the shared block a prediction to refine in each space.

Consider two B/2 checkpoints trained with two passes for class-conditional ImageNet generation at 256 × 256. With the sampler fixed at 250 calls, a third pass has opposite effects on Fréchet Inception Distance (FID, lower is better). For LoopSiT, trained to predict image velocity alone, FID rises from 34.45 to 46.41. For LoopREG it falls from 14.71 to 5.34 (Wang et al., 2026g, Table 1).

LoopREG changes both the supervision and the semantic input. LoopREPA retains feature alignment but omits the semantic token. Its FID also improves, from 21.93 to 16.74, so the gain in this setting does not require a semantic token.

A lower FID can coincide with poorer coverage of the reference distribution. Recall falls on the third pass for all five checkpoints in Figure 7, including the four whose FID improves. For LoopREG-B/2, recall drops from 0.631 to 0.508 while precision rises from 0.650 to 0.796. By these measures, more of the generated samples resemble real images, but they cover less of the variation in the reference data.

| Checkpoint (trained with 2 passes, 250 denoiser calls) | FID reduction (2-pass − 3-pass) | Precision change, pp (3 − 2) | Recall change, pp (3 − 2) |
|---|---|---|---|
| LoopSiT-B/2 | −11.96 | −6.9 | −2.1 |
| LoopREPA-B/2 | +5.19 | +2.8 | −3.6 |
| LoopREG-B/2 | +9.37 | +14.6 | −12.3 |
| LoopREG-L/2\* | +1.02 | +10.7 | −12.2 |
| LoopREG-XL/2 | +0.54 | +8.1 | −8.6 |

_Figure 7._ A third pass improves FID for four of the five models but lowers recall for all five. Positive values indicate improvement. Each row corresponds to a checkpoint trained with two passes and evaluated with 250 denoiser calls per image (Wang et al., 2026g, Table 1). \* L/2 estimates rely on aggregate results because the original evaluation files were unavailable (Wang et al., 2026g, App. A).

Training LoopREG-B/2 with four passes changes the effect of the third. FID improves from 93.86 to 44.20 and recall from 0.644 to 0.713. The metrics diverge again when the model exceeds its training depth. From pass four to pass five, FID falls from 13.24 to 5.87 and recall from 0.634 to 0.552 (Wang et al., 2026g, App. H.1). Recall peaks at three passes, whereas FID continues to improve through six.

### Learning a range of depths

One way to prepare a model for several inference depths is to use its longest run to teach it how to make earlier predictions. In Elastic Looped Transformers (ELT), the longest path serves as the teacher (Goyal et al., 2026, Sec. 4, Figs. 7–8). A sampled intermediate exit shares the initial passes of the full run and receives both task supervision and a target derived from the final prediction. Training stops gradients through that target. The authors test this approach in masked image generation, image diffusion, and parallel video decoding.

Distill to Loop starts from a separate pretrained generator. Each intermediate target lies between the student's previous estimate of image velocity and the teacher's estimate. Training treats the previous estimate as constant when computing gradients. The final target equals the teacher's output (Wang & An, 2026). As in DéjàView, a continuous depth coordinate lets the model vary the size of its updates. A change in planned depth can then alter intermediate states even when the sampler takes the same steps.

### Allocating passes across an image

A high-resolution image may need more work in some regions than in others. LoopHR processes every window to a common minimum depth, then continues on a fraction of the windows whose image tokens changed most (Liu et al., 2026). The fraction grows within each sampling stage, and a reference trajectory helps preserve smooth regions. A useful control would update a random set of eligible windows of the same size at each step, keeping the reference trajectory fixed.

### From images to masked text

Masked text generation poses a similar allocation problem. The model can spend extra computation on the tokens still to be predicted or on the context used to predict them. In dLoop, the partially masked sequence stays fixed while the model repeats six middle layers. It chooses which tokens to reveal only after processing the final layers. Reverting selected states just before those layers tests which positions need to retain the extra update.

On the first 700 GSM8K test problems, Li et al. (2026a, Table 3) apply this intervention throughout decoding:

| Update retained at | Accuracy | Mean denoising steps |
|---|---|---|
| Undecided positions only | 73.14% | 24.96 |
| Prompt and committed positions only | 71.43% | 26.10 |
| All positions (full update) | 74.43% | — |
| No positions (all revert) | 70.86% | — |

Relative to reverting every position, retaining the update at undecided positions adds 2.28 points and retaining it elsewhere adds 0.57. The joint gain of 3.57 points exceeds their sum. Because the experiment discards updates only after computing them, masked tokens can still read revised features at other positions. Skipping those updates from the outset would remove that source of information.

## 7. Multimodal and Specialized Models

In masked generation, revising the context can improve predictions at positions the model has yet to fill. In visual question answering, the context includes the image. Two questions about the same scene may call for different details. Letting the question guide visual processing can bring out those details, but the model may then have to process the image again for each question.

Where the recurrent block sits determines both what can guide its updates and how often it must run. Figure 8 compares three placements, in a visual encoder, a denoiser, and an action predictor. The same design choice arises in speech and in models of scientific data.

![Figure 8a](images/source-p34-1.png)
![Figure 8b](images/source-p34-2.png)

_Figure 8._ **Where recurrence occurs in three applications.** Solid return arrows repeat an update on a fixed input. Dashed arrows lead to a new input. (a) LoopLook uses the question to guide visual processing (Ye et al., 2026b). (b) Looped-DiT updates image and text features before the sampler changes the noisy sample (Chng et al., 2026). (c) RD-VLA refines a proposed sequence of actions before the robot moves (Tur et al., 2026).

### 7.1. Vision and language

**Access to the question.** A dual-encoder retrieval system can index images before the first text query arrives. Recursive CLIP preserves this property by repeating blocks within the vision encoder or within both encoders separately (Mazurek et al., 2026). The authors vary the number of distinct blocks and the number of passes while holding their product fixed. Even when an image passes through the same four blocks three times, its embedding remains independent of the query.

A single network that receives both the image and the question can have the same limitation. Suppose the image tokens come first and every operation, including gating and input injection, respects causal order. On the first pass the image tokens can then use only the image prefix. By induction, the same holds on each later pass (Hu & Zhang, 2026, Proposition 1). At any fixed depth the question can influence how the decoder reads the visual states, but it cannot change their contents.

Even when the question can change the visual states, those changes may have little bearing on retrieval. Alternating the order of image and text makes some converted models sensitive to the query, yet freezing later visual updates has little effect on their diagnostic scores (Hu & Zhang, 2026, Fig. 3). In LoopVL, image and instruction tokens can attend to one another from the first pass (Qian et al., 2026, Sec. 2.1). To test whether the model uses this access, Hu & Zhang (2026, Fig. 4) keep the text states of a retrieval-adapted LoopVL-1B intact. They replace its second-pass image states with those for the same image paired with a different query.

The authors construct diagnostic candidate pools from the Massive Multimodal Embedding Benchmark (MMEB-v2). Averaged over two seeds, the substitution changes top-1 retrieval hit rate as follows:

| Diagnostic pool | Change in top-1 hit rate (pp) |
|---|---|
| A-OKVQA | −11.1 |
| RefCOCO | −9.8 |
| CIRR (query specifies a change to a reference image) | +0.1 |

**Reliance on a trained pass.** A model can learn to rely on a second pass even when a single pass would have sufficed under different training conditions. On a 16-dataset subset of MMEB-v2, removing the second pass from a causal model converted from Qwen3.5-2B costs 1.27 points. Yet its two-pass score averages 0.47 points below a separately trained single-pass control (Hu & Zhang, 2026, Tables 1–2).

> Removing the pass measures how much the trained model relies on it. The control tests what one pass could achieve on its own.

The full MMEB-v2 evaluation covers 78 datasets. It uses top-1 hit rates for image and video tasks and normalized discounted cumulative gain at rank five for document tasks, all on a 0–100 scale. In one run, the converted model scores 64.14 against 64.60 for the control. The native two-pass LoopVL-1B scores 43.19 against 38.96 for its single-pass control, which trained for longer. The two comparisons differ in architecture and pretraining.

**Conditioning the visual encoder.** One way to give the question direct influence over image features is to supply it to the vision encoder itself. LoopLook does this in a repeated segment of the encoder. The instruction embedding, a summary of the current visual state, and the pass index jointly determine how the segment processes the image (Ye et al., 2026b). A gate chooses one depth for the entire image. A separate router then combines states from the completed passes using different weights for each visual token. Two patches can receive the same number of updates yet contribute information from different passes to the final representation.

Running the recurrent block in the visual encoder adds work before generation begins. On an RTX 5090 at the 300K resolution setting, adding LoopLook to Qwen2.5-VL-3B raises time to the first token from 67.2 to 71.6 ms. Decoding takes 21.6 ms per token for the unmodified model and 21.7 ms for LoopLook. For 64 generated tokens, total latency rises from 1.425 to 1.435 seconds (Ye et al., 2026b, Table 4).

**Reusing the language backbone.** When the language backbone itself recurs, intermediate predictions can guide both training and the allocation of work. RecursiveVLM uses separate visual and textual connectors to combine states from several depths. During training it gives extra weight to tokens whose cross-entropy increases from one pass to the next (Xu et al., 2026). MoR-MLLM chooses which positions to send through each group of shared layers again (Zheng et al., 2026).

LoopZip uses attention patterns from two applications of a shared layer to decide which visual tokens to keep. It adjusts the retained value vectors to approximate the original attention outputs (Huang et al., 2026b). Waiting for a second pass can reveal a token overlooked on the first, but it leaves fewer layers to benefit from the shorter sequence.

### 7.2. Speech recognition, audio perception, and synthesis

**Frame-level updates.** An audio encoder faces a similar choice about which parts of a signal merit further processing. It can revisit an acoustic frame without waiting for new audio. The Universal Speech Transformer learns when to stop updating each frame without an explicit depth embedding (Zhao et al., 2020). A different design repeats the middle segment of a Whisper encoder a fixed number of times (Rolland et al., 2026, Fig. 1 and Table 2). In the L1 group, word error rates on LibriSpeech test-other are:

| Passes through repeated Whisper segment | Word error rate, LibriSpeech test-other |
|---|---|
| 5 | 4.92% |
| 10 | 4.94% |
| 20 | 5.30% |

Each score comes from a separate training run with the same number and width of distinct layers.

A pass can also deliver information to a neighboring frame. The Loop Audio Recurrent Model (LARM) uses a shared connectionist temporal classification (CTC) head to predict a distribution over tokens at each frame (Kaloga et al., 2026). It projects those distributions and shifts them forward by one frame. The next pass combines the shifted predictions with encoder outputs and the original acoustic features. A correction at one frame can then influence how the model interprets the next.

LARM conditions each update on the current depth and the position within a four-pass supervision interval. Word error falls from one supervised exit to the next. With less training data, however, it can rise between these exits (Kaloga et al., 2026, Fig. 1). Evaluating only at the supervised depths would miss the risk of stopping between them.

**Covers:** Vision and visual generation: visual representations, reasoning, dense prediction, video/multiview geometry, recurrent generators and streaming constraints — from the streaming-constraint passage and multiview geometry discussion through Sec. 6.5 (recurrent computation within a generator), Sec. 7 introduction, Sec. 7.1 (vision and language), and the opening of Sec. 7.2 (speech frame-level updates).
