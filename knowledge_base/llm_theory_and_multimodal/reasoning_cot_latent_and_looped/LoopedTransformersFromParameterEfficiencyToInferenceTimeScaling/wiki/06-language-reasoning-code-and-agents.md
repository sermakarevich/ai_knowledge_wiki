> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Language Reasoning, Code and Agents: Replacing a Written Derivation

**In one sentence:** Replacing written intermediate steps with latent passes can preserve much of the accuracy at lower latency and sometimes lower total cost, but it trades away direct checkability and monitoring, spends extra arithmetic and memory, and only pays off when passes are allocated — per token, per position, or per attempt — to where they help most.

## Key points

- LOTUS, which assigns tokens from worked solutions to latent positions refined in parallel, reaches 70.0% on GSM8K with Llama-3.2-3B-Instruct against 71.5% for explicit reasoning on short mathematical expressions, while cutting the reasoning phase from 338.8 ms to 133.0 ms and the whole prompt-plus-answer time from 384.2 ms to 181.2 ms (a 2.55× reasoning speedup falling to 2.12× overall).
- Counting token–layer evaluations (Eq. 15), replacing written steps with latent computation changes both the number of positions and the work at each one: if _P_ = _Q_ = 0 and every position uses _R_ passes, doubling either _R_ or the response length _T_ doubles _W_ out, and even at the same _W_ out two schedules can require different numbers of arithmetic operations.
- At matched decoding cost on AIME 2024–2026 (Qwen3-1.7B-Base derivatives, 4K–16K output caps, 32 samples per problem), fitted accuracy rises per doubling of decoding computation by 1.79 percentage points for the conventional baseline, 2.12 for fixed-depth Ouro, 2.27 for adaptive Ouro, and 2.26 for Huginn — yet the baseline remains more accurate throughout the overlapping cost range despite its smaller slope.
- TaH2, which trains a controller to predict the benefit of an extra pass (limit: two passes), gains an estimated 2.74 points per doubling over the same output-cap range and reaches 15.4% against 12.0% for the baseline at 191.7 trillion decoding operations per response with caps up to 32K tokens — but generating the controller's training targets costs computation outside the inference budget.
- Parallel latent refinement buys latency at higher arithmetic and memory cost: on 128 coding prompts LLoCoT produces the first answer token in 0.09 s against 3.17 s for written reasoning (the shorter initial delay accounts for 3.08 s, about 83%, of the 3.69 s total saved), while peak memory rises from 3.3 to 6.3 GiB and estimated work from 1.7 to 2.8 trillion FLOPs, using 2 forward calls for reasoning against 81.5 on average.
- Moving computation into hidden states weakens explanation-based monitoring: for two Ouro Thinking models asked to conceal a prompt suggestion that helped at four, six, and eight passes, detection rates fall as depth increases on logic, science, and engineering questions (results vary across the other five tasks), while the looped Nanbeige4.2-3B shows no consistent drop against nonrecurrent models matched on size or depth.
- For code, depth helps unevenly and can be spent across attempts instead of within one: separately trained 7B LoopCoder models score 43.0%, 64.4%, 27.6%, and 22.4% on SWE-bench Verified at one to four passes (two passes best), and sampling four Huginn programs at depths 8, 12, 20, and 24 instead of depth 16 throughout raises the MBPP share with at least one correct program from 31.72% to 36.23% at the same summed depth of 64.
- Over complete agent interactions, added depth can be offset by fewer requests: MiMiMo's success on DeepSWE rises from 23.0% (47 layers) to 45.1% with an independent copy of a 22-layer block (44.0% when experts are shared across the two passes, at 69 layers per token), while requests per attempt fall from 185 to about 123 and tokens per attempt from about 122,000 to 83,000, leaving expected work at roughly 5.7 million token–layer evaluations either way.

---
## Replacing a written derivation

So far the model has had the option of writing out its intermediate steps; the question is whether it can use additional passes to perform some of those steps internally. As the chunk puts it:

> "A written partial sum can be checked directly. Recovering it from a hidden state is harder, as the readout experiments in Huginn illustrate (Lu et al., 2025)."

One way to preserve the information while shortening the output is to use the written steps as targets for the model's internal states. LOTUS assigns tokens from worked solutions to latent positions that the model refines in parallel (Fan et al., 2026):

| Measure (GSM8K, Llama-3.2-3B-Instruct, greedy decoding, batch size 1, H100 NVL) | LOTUS (latent) | Explicit written reasoning |
|---|---:|---:|
| Accuracy | 70.0% | 71.5% |
| Intermediate computation (mean) | 133.0 ms | 338.8 ms |
| Prompt + reasoning + answer (mean) | 181.2 ms | 384.2 ms |

The written solutions consist of short mathematical expressions. The speedup falls from 2.55× for reasoning to 2.12× overall once prompt and answer are included (Fan et al., 2026, Tables 1–2).

## 5.4. Allocating computation between depth and length

Replacing written steps with latent computation changes both the number of positions and the work done at each one. A simple way to compare costs is to count token–layer evaluations. For a response of length _T_, let _R t_ count the passes at the position used to predict token _t_ (the first such position is the last token of the prompt). Summing Equation (3) over these _T_ positions gives Equation (15):

_W_ out = _T_ (_P_ + _Q_) + _B_ Σ _t_ =1 _T_ _R t_. (15)

The sum excludes all prompt positions except the last. If _P_ = _Q_ = 0 and every position uses _R_ passes, doubling either _R_ or _T_ doubles _W_ out. A longer sequence also creates more space for intermediate results and more keys to attend to; when _P_ + _Q_ > 0, each new token additionally incurs the cost of the unshared layers. Even at the same _W_ out, two schedules can require different numbers of arithmetic operations.

### Accuracy at matched decoding cost

You et al. (2026, Sec. 3.2) compare four models derived from Qwen3-1.7B-Base using the same post-training data: a conventional baseline, fixed-depth Ouro, adaptive Ouro, and Huginn. For each output limit from 4K to 16K tokens in steps of 2K, they sample 32 responses per problem on AIME 2024–2026 and fit mean accuracy as a function of the logarithm of decoding operations per response:

| Model | Fitted accuracy gain per doubling of decoding computation |
|---|---:|
| Conventional baseline | 1.79 percentage points |
| Fixed-depth Ouro | 2.12 percentage points |
| Adaptive Ouro | 2.27 percentage points |
| Huginn variant | 2.26 percentage points |

The baseline remains more accurate throughout the range of overlapping costs despite its smaller gain per doubling. These fitted slopes describe the effect of allowing longer solutions under each policy; they tell us little about where in a solution an extra pass would help most.

TaH2 trains the model jointly with a controller that predicts the benefit of an extra pass. With a limit of two passes, it gains an estimated 2.74 points per doubling over the same range of output caps. In an extended comparison allowing up to 32K tokens, TaH2 reaches 15.4% accuracy against 12.0% for the baseline at 191.7 trillion decoding operations per response (You et al., 2026, Fig. 4b). Generating the controller's training targets requires additional computation outside this inference budget.

### Time to the first answer token

Parallel execution can reduce latency even as arithmetic work increases. Like LOTUS, LLoCoT refines several latent positions at once, shortening the sequence of dependent operations before the first answer token at the expense of memory (Le et al., 2026, pp. 9 and 36).

On 128 coding prompts, timing each prompt three times on a single 80 GB H100 with one active request (excluding tokenization, sampling, and network overhead), a model trained to write out its reasoning takes 3.17 seconds on average to produce the first answer token, while LLoCoT takes 0.09 seconds (Grau García et al., 2026, Table 4):

| Measure | Written reasoning | NF-CoT (sequential latent) | LLoCoT |
|---|---:|---:|---:|
| Time to first answer token | 3.17 s | — | 0.09 s |
| Total latency | 15.16 s | — | 11.47 s |
| Remaining generation time | 11.99 s | 11.72 s | 11.38 s |
| Peak memory allocation | 3.3 GiB | — | 6.3 GiB |
| Estimated arithmetic work | 1.7 trillion FLOPs | — | 2.8 trillion FLOPs |
| Forward calls for reasoning | 81.5 on average | — | 2 |

The shorter initial delay accounts for 3.08 of the 3.69 seconds saved, about 83%; the remaining generation times are similar even though answer lengths vary. LLoCoT can run much of this work in parallel because it refines several latent positions at once.

### Monitoring explanations

As more computation moves into hidden states, a written explanation may reveal less about how a model reached its answer. Wang et al. (2026a) test whether a monitor can tell from the explanation that a suggestion in the prompt helped the model answer correctly. For two Ouro Thinking models, they select questions on which the suggestion helps at four, six, and eight passes, and then ask the models to conceal it. On logic, science, and engineering questions, detection rates fall as depth increases; results vary across the other five tasks (Wang et al., 2026a, Figs. 2–3). Compared with nonrecurrent models matched on size or depth, the looped Nanbeige4.2-3B shows no consistent drop in detection rates (Wang et al., 2026a, Table 3).

## 5.5. Code generation and software engineering

For generated code, execution provides an independent test of correctness even when the model omits its reasoning — an otherwise accurate completion can fail every test because of one incorrect argument. LoopCoder adapts a dense model through recurrent pretraining and instruction tuning for cross-file completion, synthesis, execution reasoning, and repository-level tasks (Yang et al., 2026c).

LoopCoder-v2 changes how passes exchange information so that adjacent passes can process different positions concurrently (Wu et al., 2025; Yang et al., 2026a). At position _i_, a later pass receives the embedding at _i_ and the preceding pass's state at _i_ − 1; global attention continues to use first-pass keys and values (Yang et al., 2026a, Eqs. 1–2).

In the 7B series, the authors train a separate model at each of four depths. From one to four passes, SWE-bench Verified scores are 43.0%, 64.4%, 27.6%, and 22.4% (Yang et al., 2026a, Table 2) — the two-pass model scores highest among these separately trained models. Varying the test depth of a single checkpoint, as in Figure 6 of the source, would isolate the effect of extra passes at inference.

The two-pass models themselves differ in training and output format: on LiveCodeBench, a variant fine-tuned to generate written reasoning scores 62.3% compared with 35.4% for the instruction-tuned model (Yang et al., 2026a, Table 4). Both fine-tuning and the use of additional reasoning tokens may contribute to the difference.

When several programs can be tested, a different use of depth is to vary it across attempts. Hao et al. (2026, Table 2A) sample four programs from one Huginn checkpoint, either at depth 16 throughout or at depths 8, 12, 20, and 24. On MBPP, the share of problems with at least one correct program rises from 31.72% to 36.23%. A system still has to identify the correct program to realize this gain; the assigned depths sum to 64 in both cases, but the lengths of the programs also affect the total number of layer evaluations.

## 5.6. Tool calls and interaction with an environment

Running a program gives a model a way to check its answer; an agent can also use the output of one tool to decide what to do next. If a later call simply takes that output as an argument, the agent can specify both calls in advance; if the value determines which function to call, the agent may need to wait for a reply. Scoring a complete plan tests how well the agent expresses dependencies but can leave its ability to react to new evidence untested.

Popescu et al. (2026b) adapt two backbones for function calling with matched fine-tuning data and optimization schedules. On the Berkeley Function Calling Leaderboard (BFCL), a _Simple_ item calls one supplied function once, while a _Parallel_ item calls it several times with independent arguments. Both recurrent adaptations improve on Parallel items (Table 8). On API-Bank, the fraction of parseable calls falls for both models, yet functional correctness rises for Llama and falls for OLMo.

_Table 8._ Function calling after supervised fine-tuning (Popescu et al., 2026b, Tables 1 and 3a). Each backbone has a nonrecurrent control and an eight-pass adaptation. Scores average three training seeds per model. BFCL compares the standardized abstract syntax tree of each call with a reference tree. API-Bank scores correctness and parseability separately.

| Benchmark | Measure | OLMo-2-1B Control | OLMo-2-1B Eight passes | Llama-3.2-1B Control | Llama-3.2-1B Eight passes |
|---|---|---:|---:|---:|---:|
| BFCL v3 | Simple calls | 58.1 | 56.1 | 31.2 | 42.1 |
| BFCL v3 | Parallel calls | 16.1 | 25.4 | 11.8 | 28.4 |
| API-Bank | Correct calls | 36.2 | 33.7 | 15.8 | 18.2 |
| API-Bank | Parseable calls | 98.9 | 91.1 | 55.0 | 44.2 |

NESTful tests whether a plan links earlier outputs to later inputs. On the full evaluation, both adapted models and their nonrecurrent controls score zero (Popescu et al., 2026b, Sec. 5). A separate experiment varies the depth of two Ouro models pretrained with recurrence: on a fixed subset of 500 examples, the fraction solved by executing the predicted calls rises for both models from one to four passes (Popescu et al., 2026b, Fig. 3). To isolate the ability to track a dependency, one could hold the functions and other arguments fixed while varying which earlier result a later call needs.

### Cost over complete interactions

More computation per prediction can reduce the number of calls an agent needs. In the MiMiMo study, the original 47-layer model succeeds in 23.0% of DeepSWE attempts after 87 billion tokens of supervised fine-tuning. Adding an independent copy of a 22-layer block raises the rate to 45.1%; sharing experts across the two passes retains most of the gain, with 44.0% success at the same depth of 69 layers per token (Zeng et al., 2026b, Table E.1).

The MiMiMo agent makes about 123 model requests per attempt, compared with 185 for the original model, and the two generate similar numbers of tokens per request, so the average over an entire attempt falls from about 122,000 to 83,000 tokens. The difference persists when both agents succeed: under a protocol allowing three attempts per task and a four-hour limit, the sets of tasks they solve overlap on 47 of 113 tasks, and averaging successful attempts within each of those 47 tasks (then giving each task equal weight) yields 70,000 tokens for MiMiMo and 104,000 for the original agent (Zeng et al., 2026b, Fig. 9 and App. B).

To estimate the expected work of an attempt, failures must be included as well as successes. Applying Equation (15) to the reported means gives roughly 122,000 × 47 token–layer evaluations for the original model and 83,000 × 69 for MiMiMo — both about 5.7 million. In this comparison, shorter interactions almost exactly offset the added depth per token. Completion time also includes prompt processing and delays while the agent waits for tools and the environment.

## 6. Vision and Visual Generation

In language generation, a model can extend a partial solution by appending tokens. A vision model often has to revise its prediction in place, preserving the parts that are already correct. The location of an error then matters as much as its frequency: correcting one cell can solve a grid puzzle, while changing a few pixels in a segmentation mask can erase a small object. The chunk examines how successive passes exchange information across locations, first within images and then across frames and camera views.

### 6.1. Visual representations under shared weights

**Weight sharing in visual encoders.** A visual encoder can process an image repeatedly without reading every pixel on every pass. Perceiver separates access to the input from computation on an array of latent vectors (Jaegle et al., 2021, Sec. 3.1). With _n_ pixels and _m_ latent vectors, cross-attention to the image requires _mn_ scores per head, while self-attention among the latents requires _m_ ². When _m_ ≪ _n_, several latent updates can require fewer attention scores than a single read of the image. The ImageNet model reads the image eight times, with dedicated weights for the first cross-attention module and shared weights for the remaining seven (Jaegle et al., 2021, Sec. 4.1).

The Sliced Recursive Transformer (SReT) keeps a representation for every patch but limits which patches interact. It partitions _n_ patch tokens into groups that can change between passes (Shen et al., 2022). For _g_ equal, disjoint groups, each head computes _g_(_n_/_g_)² = _n_²/_g_ attention scores per pass (excluding special tokens); grouping accounts for the reduction in attention work, while the parameter savings come from sharing attention and feedforward weights within a recursive unit, with separate nonlinear projections connecting successive applications.

How much accuracy does an encoder lose when it shares weights? Byra et al. (2026) compare a vision Transformer (ViT) with a model that repeats a single block (bViT). Within each row of Table 9, both models have the same width, number of heads, training recipe, and execution depth. At depth twelve, the gap narrows from 10.1 percentage points at width 384 to 1.0 point at width 768 — and the number of heads also doubles between rows. Separate ablations on the small model help distinguish these effects: widening the block helps more than adding heads at the original width or repeating the narrow block beyond twelve passes (Byra et al., 2026, App. A, Fig. 7).

_Table 9._ ViT and its weight-sharing variant bViT on ImageNet-1K (Byra et al., 2026, Table 1). Total parameters and the difference in mean validation accuracy in percentage points (pp), using the published rounded means; within each row, width, heads, recipe, and execution depth match.

| Width | Depth | ViT parameters (M) | bViT parameters (M) | bViT − ViT accuracy (pp) |
|---:|---:|---:|---:|---:|
| 384 | 12 | 22.0 | 2.5 | −10.1 |
| 768 | 12 | 86.6 | 8.6 | −1.0 |
| 1024 | 24 | 304.3 | 14.6 | −0.3 |

Although bViT uses the same attention projections on every pass, a head can shift its focus as the patch features change. On ImageNet-S, Byra et al. (2026, Fig. 2) measure how often the patch receiving the most attention from the class token lies inside the object; for bViT-B, this localization rate peaks earlier than classification accuracy on ImageNet-1K. Measuring both on the same images would show how often locating the object precedes identifying it correctly.

**Routing parameters, features, and computation.** As attention shifts, a model can also vary which parameters it uses, which features it reads out, or which patches it updates. In reViT, the router interpolates the parameters of feedforward experts according to each pass's relative position in the schedule (Bulat et al., 2026, Eq. 1): in a three-pass run the second pass lies halfway between first and last, in a five-pass run only a quarter of the way through — so the second update can change with the planned depth even though all patches and images use the same mixture at a given step. Soft Mixture-of-Recursions (SoftMoR) combines features instead: the input to the recursive unit determines, for each patch, how much weight to give the representations produced by successive passes, so neighboring patches can draw most of their information from different passes even when they undergo exactly the same number of updates (Lee & Park, 2026). MergeOver reduces the number of tokens that receive those updates: within an SReT stage it merges similar tokens and records the assignments so it can restore the grid before convolutional pooling, and the restored grid has its original dimensions although two locations can now share the same feature (Kim et al., 2026b).

### 6.2. Visual reasoning and the persistence of an answer

Losing information at even one location can be decisive in the Abstraction and Reasoning Corpus (ARC): a solver infers a transformation from example grids and applies it to a new grid, and every cell in the predicted grid must be correct. A pass that fixes many cells but introduces a new error on each grid may leave the number of solved grids unchanged.

LoopViT combines global attention with a depthwise convolution in a gated feedforward layer (Shu et al., 2026). The convolution operates on spatial tokens, task tokens exchange information through attention, and a learned embedding identifies the pass. The solver can stop when the mean predictive entropy across cells falls below a threshold — but with _K_ colors and _n_ cells, even a maximally uncertain cell contributes only (log _K_)/_n_ to that mean, so as the grid grows an uncertain cell matters less to the stopping rule while one wrong cell still invalidates the entire prediction.

To let a model revise one part of a grid while preserving another, LoopSight maintains a memory separate from its recurrent core. On each pass the core proposes new features; a gate uses the proposal, current task state, and previous memory to decide how much to write at each patch and channel (Wang et al., 2026f). The model predicts the grid from the memory, so its core can continue to change without overwriting parts of an earlier solution. On ARC-AGI-1, replacing a scalar write gate with the full gated memory raises pass@2 from 64.4% to 67.4% (Wang et al., 2026f, Table 2), where the two attempts are the two distinct grids with the most votes after task-specific fine-tuning and data augmentation, a query succeeds if either grid matches the target exactly, and the score averages over queries within each task and then over tasks. Tracking successive predictions on training-task queries with each checkpoint held fixed, LoopSight's exact-grid accuracy stays near its peak even as features in the core change (Wang et al., 2026f, Fig. 4); applying Equation (14) to whole grids would show whether the same grids remain solved or whether new solutions offset the loss of earlier ones.

### 6.3. Dense prediction and spatial confidence

A provisional solution can also guide where the model looks next. In loopxDINO, a frozen DINOv2 encoder supplies visual features to a shared decoder whose queries attend to cached keys and values (An et al., 2026b); the predicted mask biases the next cross-attention update toward locations inside the mask. An accurate outline helps focus attention on the object, but an incomplete outline may draw it away from a missing region.

On Pascal VOC 2012, two passes of the shared decoder achieve 87.62% mean intersection over union (mIoU), close to the 88.02% of a two-layer untied decoder with a matched feature pyramid (An et al., 2026b, Table 1). The shared decoder uses 14.85 million trainable parameters and the untied model 22.55 million, most parameters in both systems belonging to the frozen backbone. The shared decoder was trained for four passes; running it for eight lowers mIoU to 81.13%.

On ADE20K, the two-pass decoder predicts more accurate boundaries than a six-layer decoder but scores lower on region overlap: after six epochs on 4,000 training images, the two models score 49.37% and 42.54% on boundary IoU across 1,000 validation images, while their mIoU scores are 18.91% and 19.38%, respectively (An et al., 2026b, Sec. 6.2). Within the recurrent checkpoint, both metrics improve from one pass to two and decline from two to four; only the comparison between models suggests a trade-off between boundaries and regions.

**Two measures of spatial uncertainty.** LoopViT computes entropy at each site and averages the results (Shu et al., 2026, Eq. 11); loopxDINO first averages the logits and then computes entropy (An et al., 2026b, Eq. 24). Let _z i_ denote the logits at site _i_ and _h_(_z_) the entropy of softmax(_z_). Ignoring normalization and numerical safeguards, the two statistics (Eq. 16) are:

_H_ site = (1/_n_) Σ _i_ =1 _n_ _h_(_z i_),  _H_ pool = _h_((1/_n_) Σ _i_ =1 _n_ _z i_).

Consider two classes with logits (_a_, −_a_) on one half of the image and (−_a_, _a_) on the other. As _a_ grows, the prediction at every pixel becomes more confident and _H_ site tends to zero; the opposite logits cancel, leaving _H_ pool at log 2, the same value as if every pixel were maximally uncertain. A stopping rule based on pooled entropy can therefore request another pass even on a perfectly segmented image.

### 6.4. Video reasoning and multiview geometry

**Temporal reasoning.** In video, the information needed to revise a prediction may be spread across frames. When a model misses a brief event, the sampled frames may omit the event or the model may fail to interpret their order: sampling more densely can help in the first case, while in the second the model may benefit from examining the same evidence again.

VLoop encodes the sampled video once and caches the keys and values of the video prefix. A repeated middle segment of the language decoder updates the question tokens and a set of latent slots, and on each pass these positions can issue new queries to the same video (An et al., 2026a). The authors count only the additional loops, so their zero-loop condition corresponds to _R_ = 1 here; it retains the latent slots, keeping the space for intermediate results fixed.

The authors rank questions by how much a larger model benefits from seeing the frames in order compared with shuffled frames, a single frame, or no video. Across six benchmarks, VLoop leads Qwen2.5-VL by 3.3 percentage points overall and by 8.1 points on the top 5% of questions in this ranking (An et al., 2026a, Fig. 5). With VLoop's weights fixed, the first additional pass accounts for most of the improvement from depth, and its learned exit policy also outperforms random selection with the same depth frequencies (An et al., 2026a, Fig. 7).

The cost of another pass varies sharply with which tokens it updates. Using the same training data and 16 frames, An et al. (2026a, Fig. 6 and App. E) train variants that repeat different parts of the computation: two extra passes over the question and slots increase estimated inference FLOPs by 2.4% over a baseline that includes visual encoding, prompt processing, and a ten-token answer, while including the video tokens raises the overhead to 57% for similar accuracy. Repeating only the latent slots yields little improvement — revising the query to the video costs far less than revising the entire video representation.

**Covers:** "Replacing a written derivation" (closing discussion of replacing written steps with latent computation) through §5.4 "Allocating computation between depth and length", §5.5 "Code generation and software engineering", §5.6 "Tool calls and interaction with an environment", and §6 "Vision and Visual Generation" through §6.4 "Video reasoning and multiview geometry" (pp. 25–29 as printed in the chunk).
