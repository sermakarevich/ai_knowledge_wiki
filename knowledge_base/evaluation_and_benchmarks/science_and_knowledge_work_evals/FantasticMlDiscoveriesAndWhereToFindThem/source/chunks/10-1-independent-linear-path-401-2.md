# **1** Independent linear path [401] **2**

**1** Independent linear path [401] **2** VP
trigonometric path [244] **3** Minibatch
OT-CFM [496] **4** Logit-normal timestep
sampling [305] **5** Stochastic interpolant [243]
**6** Weighted CFM [270] **7** LOOM-CFM [41]
**8** Velocity-scheduled FM [264] **9** DC-FM [488]
**10** CNA + OT [518] **11** QAT-FM [113]

**1** CNN (ClimSim baseline), Encoder-decoder
(ClimSim baseline), Heteroskedastic regression
(ClimSim baseline) [547] **2** Climate-invariant
MLP [261] **3** U-Net, expanded inputs
(ClimSim-Online U-Net) [342] **4** Squeezeformer,
Squeezeformer with weight EMA and AdamW
second-moment decay 0.99, ConvNeXt, Pure
ResLSTM [112]

45

Video Diffusion
Distillation
thu-ml/CausalForcing
2 _×_ H100/H200
12.4 h, 25 H100-h

Flow Map Training
nmboffi/flow-maps
3 _×_ H100/H200
11.7 h, 35 H100-h

3D Gaussian
Splatting
Densification
nerfstudioproject/gsplat
2 _×_ H100/H200
1.4 h, 2.8 H100-h

Flow-Matching
Probability Paths
facebookresearch/
flow_matching +
baofff/U-ViT
3 _×_ H100/H200
10.3 h, 31 H100-h

**AI for Science** (6)

Climate Emulation
leap-stc/ClimSim
3 _×_ H100/H200
1.8 h, 5.4 H100-h

Under a fixed compute budget,
design the Stage-2 algorithm that
turns a multi-step autoregressive
video diffusion model into a
few-step generator that samples
best, in short clips and in longer
rollouts, with 4, 2 and 1 steps per
frame.

Under a fixed network, data and
training budget, design the
training objective of a two-time
flow map so the same checkpoint
generates better samples at 1, 2, 4
and 8 steps.

Under a fixed training and
rendering pipeline and a per-scene
cap on the number of Gaussians,
design the densification strategy
that improves novel-view quality
on real scenes.

At a fixed training budget, design
the probability path whose
flow-matching model samples best
at low NFE.

On ClimSim’s own training split
at a fixed 5-epoch budget, design
the emulator, from its architecture
to its input variables, loss and
training recipe, that maps a
column state to sub-grid physics
tendencies and still predicts well
on warm and land regimes and on
a warmer season it was not trained
on.

_Table 4, continued_

**Task** **Research question** **Reference methods** **Evaluation settings**

① NT benchmark (revised) _·_
Mamba backbone
② BEND _·_ Mamba backbone
③ NT benchmark (revised) _·_
Transformer backbone
④ BEND _·_ Transformer
backbone
Each tokenizer pretrained
separately on each backbone;
NT = mean MCC over the NT
benchmark’s 18 tasks; BEND
= chance-normalised mean
over gene finding, chromatin
accessibility, histone
modification, CpG
methylation, enhancer
annotation and variant effects
(expression, disease)

① K562 DNase-seq _·_ held-out
chromosomes
② K562 ATAC-seq _·_ held-out
chromosomes
③ mESC ChIP-nexus _·_ four
TFs _·_ held-out chromosomes
④ K562 PRO-cap _·_
ProCapNet regions _·_ held-out
chromosomes

① human pancreas,
technology batches
② human immune,
donor/study batches
③ human lung atlas, donor
batches
④ human kidney (diabetic
kidney disease), donor
batches, single-nucleus
⑤ human cross-tissue atlas
(GTEx), donor batches,
single-nucleus
⑥ human multi-organ atlas
(Tabula Sapiens),
donor-by-assay batches
⑦ human cross-tissue
immune atlas (Immune Cell
Atlas), donor batches

① CATH 4.2 _·_ recovery /
perplexity
② CATH 4.3 _·_ recovery /
perplexity
③ TS50 _·_ trained on CATH
4.2

① Both states previously
observed (frozen board of
switching protein pairs)
② One state unseen by
pretrained models (frozen
board of switching protein
pairs)

**1** Overlapping 6-mers [356] **2** Single-nucleotide
tokens [441, 472] **3** Non-overlapping 6-mers [288]
**4** Byte-pair encoding [579] **5** MxDNA [183]
**6** DNAChunker, DNAChunker (camera-ready
decoder) [97] **7** dnaHNet (H-Net dynamic
chunking) [350, 474] **8** Single-nucleotide tokens
without pretraining

**1** BPNet (objective transfer) [250] **2** ChromBPNet
bias-factorised (objective transfer) [447] **3** Puffin
shape objective (objective transfer), Puffin shape
objective with a cosine schedule (objective
transfer), Puffin-D pseudo-Poisson (objective
transfer) [48] **4** CLIPNET cosine profile +
log-quantity (objective transfer) [330] **5** Borzoi
Poisson-multinomial (objective transfer) [115]
**6** bpAI-TAC per-base Poisson (objective transfer),
bpAI-TAC cross-entropy + log-count MSE
(objective transfer) [273] **7** AlphaGenome
multinomial + Poisson (objective transfer) [15]
**8** Per-base MSE (objective transfer)

**1** ComBat [360] **2** limma removeBatchEffect
(R) [468] **3** scVI [416, 417] **4** fastMNN (R,
batchelor) [325] **5** Harmony, Harmony (R
package) [373] **6** Scanorama [335] **7** LIGER;
LIGER (R, rliger) [512] **8** scMerge2
(R) [399, 400] **9** Seurat v5 CCA integration (R),
Seurat v5 RPCA integration (R) [329, 481]
**10** BBKNN (graph output) [455] **11** STACAS (R,
unsupervised) [246, 247] **12** HVG + PCA [421]
**13** CLEAR-style contrastive objective [327]
**14** VICReg [252, 445] **15** SCALEX [523]
**16** Frozen Geneformer [263, 365, 494]
**17** Continued MLM [494] **18** SCA [294]
**19** Zero-shot UCE (33-layer) [469] **20** scGPT-style
ECS + DAB, Zero-shot scGPT, scGPT fine-tuned
(OpenProblems component) [287] **21** DRVI [433]
**22** Zero-shot SCimilarity [333] **23** Zero-shot
CellPLM (85M) [513] **24** sysVI [338]
**25** scCRAFT [73] **26** scCobra [559]
**27** Density-Adaptive BBSG (embedding +
graph) [284] **28** Zero-shot scPRINT
(medium-v1.5) [362] **29** CONCORD [238]
**30** Constant embedding **31** Continued MLM on
random targets

**1** GVP; GVP, autoregressive decoder [358]
**2** ProteinMPNN; ProteinMPNN, autoregressive
decoder [40] **3** PiFold [313] **4** VFN-IF, VFN-IF
with EMA and weight decay [135] **5** UniIF [314]
**6** ScFold [568] **7** MapDiff (backbone only, 67 + 50
epochs) [16] **8** SurfFold (backbone only, 15
epochs) [383]

**1** AlphaFold2 on the full MSA over weight sets
and seeds [361] **2** AF-Cluster [510]
**3** AlphaFlow-PDB base, ESMFlow-PDB
base [359] **4** AFsample2 [90] **5** BioEmu 1.1 [382]
**6** Elastic-network normal modes around the
AlphaFold2 prediction **7** Depth-matched random
MSA subsampling **8** Matched-time coarse-grained
simulation from the AlphaFold2 prediction

46

DNA Tokenization
kuleshov-group/
caduceus
2 _×_ H100/H200
4.4 h, 8.7 H100-h

Genomic Coverage
Prediction
jmschrei/bpnetlite
1 _×_ H100/H200
1.2 h, 1.2 H100-h

Single-Cell Batch
Integration
huggingface.co/
ctheodoris/
Geneformer
4 _×_ H100/H200
0.1 h, 0.5 H100-h

Protein Inverse
Folding
A4Bio/ProteinInv
Bench
3 _×_ H100/H200
11.1 h, 33 H100-h

Protein
Conformational
Ensembles
sokrypton/
ColabFold
4 _×_ H100
5.3 h, 21 H100-h

With two backbones (a
bidirectional Mamba and a
Transformer), the pretraining data,
the nucleotide and compute
budget and the downstream
protocols fixed, design how DNA
is turned into model tokens
(vocabulary, learned segmentation,
pretraining objective and the
mapping back to nucleotides) so
that the pretrained model transfers
best across genomic tasks on
either backbone.

With a BPNet-style model, its
optimiser type, sampling and
augmentation fixed, design the
training objective, with the
validation criterion it is selected
on, clamped trainer settings and an
optional bias model, that improves
both base-resolution profile shape
and total-signal prediction on
held-out chromosomes.

Given raw counts and batch labels
of unlabelled multi-batch
scRNA-seq datasets (a pretrained
single-cell transformer optional),
develop an unsupervised
integration method that preserves
biological variation while aligning
comparable cells across batches,
and that generalizes across
datasets and sources of batch
effects.

Design the structure-conditioned
sequence model, its encoder,
decoder, training objective and
structure-only inference, that
recovers a protein’s sequence from
its backbone coordinates.

Train a method, once, on a corpus
of experimental structures so that
for a protein it has never seen it
returns structures covering both of
its observed states and nominates
the two.

_Table 4, continued_

**Task** **Research question** **Reference methods** **Evaluation settings**

**ML Systems & Efficiency** (6)

Post-Training With the quantized format and its
Quantization serving kernel fixed, how should
vllm-project/llm- the post-training quantization
compressor procedure that turns a BF16
4 _×_ H100/H200 reasoning model into that format
3.9 h, 16 H100-h (transformation, rounding, group

scales and their tuning, learned
integer codes and calibration data)
be designed so that accuracy after
long chains of thought is
preserved, across architectures
and formats?

① Qwen3.5-9B _·_ W3A16
(INT3 g128 weights, BF16
activations, Humming kernel)
② Qwen3.5-9B _·_ W4A8
(INT4 g128 weights, FP8
per-token activations,
CUTLASS W4A8 kernel)
③ DeepSeek-R1-DistillLlama-8B _·_ W3A16
④ DeepSeek-R1-DistillLlama-8B _·_ W4A8
Each scored by the accuracy
of the served quantized model
in thinking mode on
competition mathematics,
graduate-level science
multiple choice and verifiable
instruction following, with the
checkpoint built from the
BF16 model within a
per-setting budget of at most
4 GPU-hours on one GPU

① Qwen3-4B target _·_ one
trained drafter, 7 drafts per
round _·_ GSM8K / MATH-500
/ AIME25
② same drafter _·_ HumanEval /
MBPP / LiveCodeBench
③ same drafter _·_ MT-Bench /
Alpaca / Arena-Hard v2
④ same drafter _·_ all nine
benchmarks _·_ priced
verification (c = 0.05)
⑤ same drafter _·_ decoding
speed-up over plain decoding,
batch 1 and batch 16

① Llama-3.1-8B _·_ 2:4 _·_
WikiText-2 + C4 perplexity
② Llama-3.1-8B _·_ 2:4 _·_ 7-task
zero-shot
③ Llama-3.1-8B _·_ 2:4 _·_
MMLU + GSM8K
④ Qwen3-8B-Base _·_ 2:4 _·_
WikiText-2 + C4 perplexity
⑤ Qwen3-8B-Base _·_ 2:4 _·_
7-task zero-shot
⑥ Qwen3-8B-Base _·_ 2:4 _·_
MMLU + GSM8K

① LayerSkip Llama-3.2-1B _·_
CNN/DailyMail 1-shot
② LayerSkip Llama-3.2-1B _·_
XSUM 0-shot
③ LayerSkip Llama-3-8B _·_
CNN/DailyMail 1-shot
④ LayerSkip Llama-3-8B _·_
XSUM 0-shot

Speculative
Decoding
deepseek-ai/
DeepSpec
4 _×_ H100
5.1 h, 20 H100-h

Semi-Structured
Sparsity
locuslab/wanda
2 _×_ H200
3.3 h, 6.7 H100-h

Self-Speculative
Decoding
facebookresearch/
LayerSkip
2 _×_ H200
2.1 h, 4.1 H100-h

Design the drafter, architecture,
block construction and training
objective, that reads the target’s
own features and proposes a block
of tokens, so accepted tokens per
target forward go up.

With no retraining, prune a
pretrained language model to the
2:4 semi-structured pattern that
sparse tensor cores accelerate,
deciding which weights go, what
the survivors become and what, if
anything, runs beside the sparse
core, without giving back the 2:4
inference speedup.

Choose which of the model’s own
layers draft, per round or per draft
token, how many tokens to draft
and when to stop, so that lossless
self-speculative decoding
generates the most tokens per unit
of decoder compute and the most
tokens per second relative to plain
decoding.

**1** GPTQ [58] **2** GPTQ with self-generated
reasoning calibration [58, 120] **3** AWQ [397]
**4** QuaRot + GPTQ (offline rotations) [249]
**5** SignRound (AutoRound) [282] **6** SpinQuant +
GPTQ (learned rotations) [123] **7** GSQ
(Gumbel-Softmax Quantization) [37]

**1** Medusa-1 [268] **2** EAGLE-3 [392]
**3** Gumiho [385] **4** DFlash [31] **5** DSpark [283]
**6** DFlash 2 [83] **7** Domino [81] **8** PARD [245]
**9** No drafter (plain autoregressive decoding)

**1** SparseGPT [57] **2** GBLM-Pruner [290]
**3** Wanda [482] **4** RIA [555] **5** ALPS [432]
**6** Pruner-Zero [298] **7** SparseLLM [251]
**8** SparseSwaps [582] **9** Thanos [352] **10** Wanda++
RGS, Wanda++ [536] **11** FISTAPruner [561]
**12** NoWag-P [409] **13** Wisp, Whisper [371]
**14** ARMOR [119]

**1** LayerSkip self-speculation, fixed exit [303]
**2** Draft & Verify [552] **3** Finite-state draft
length [49, 406] **4** DEL dynamic exit layer [49]
**5** SWIFT on-the-fly layer skipping [522]
**6** SpecBound bounded per-token exit [515]
**7** Random exit layer

47

_Table 4, continued_

**Task** **Research question** **Reference methods** **Evaluation settings**

① Wan2.1-T2V-14B,
1280 _×_ 720 _·_ 81 frames, 50
steps
② Wan2.1-T2V-14B,
1280 _×_ 720 _·_ 81 frames, 25
steps
③ Wan2.1-T2V-1.3B,
832 _×_ 480 _·_ 81 frames, 50
steps
Each scored by the speed-up
of the whole denoising loop
over exact dense attention,
with the generated videos
required to stay close to the
dense-attention videos (PSNR,
LPIPS, VBench quality)

① Gated DeltaNet prefill
(Qwen3-Next layer, TP4) _·_
short batches, at most 512
tokens
② Gated DeltaNet prefill _·_
long batches, 513 to 8K
tokens
③ Kimi Delta Attention
prefill _·_ Kimi Linear layer,
TP4, 8 heads _·_ short batches
④ Kimi Delta Attention
prefill _·_ 8 heads _·_ long batches
⑤ Kimi Delta Attention
prefill _·_ 64 heads _·_ long
batches
⑥ Kimi Delta Attention
prefill _·_ 96 heads _·_ long
batches
Each scored by GPU-time
speed-up over the starter
(CUDA-graph replay) on
held-out batch shapes, with
outputs and final states
checked against the operator
reference, on one H200

① GPT on FineWeb, sources
4 and 8 layers -> targets 32
and 128 layers
② GPT on FineWeb with
Muon, sources width 256 and
512 -> targets width 1024 and
2048
③ GPT on FineWeb, sources
250M and 500M -> targets 1B
and 4B training tokens

① CIFAR-10 _·_ one release,
six ResNet-18 learners
(standard, grayscale,
JPEG-10, adversarial training
at 2, 4 and 8/255)

Video Sparse
Attention
Wan-Video/Wan2.1
4 _×_ H100
3.7 h, 15 H100-h

Delta-Rule Kernels
fla-org/flashlinear-attention
1 _×_ H200
0.4 h, 0.4 H100-h

With a pretrained video diffusion
transformer, its sampler and every
layer except self-attention fixed,
design a training-free
self-attention algorithm (which
query-key blocks to compute, at
what precision and with which
kernel, and where in the steps and
blocks to stay exact) that makes
the whole denoising loop faster
while the videos stay at least as
close to the dense-attention videos
as with today’s best training-free
methods.

How should chunked delta-rule
attention be decomposed into
GPU work for prefill, chunk size,
intra-chunk solve, stored or
recomputed chunk states, kernel
fusion and per-batch dispatch, so
that latency stays low from a few
short sequences to packed batches
of thousands of tokens, for both
Gated DeltaNet and Kimi Delta
Attention?

**Interpretability, Theory & Robustness** (5)

Hyperparameter Design the rule that carries
Transfer hyperparameters tuned on small
EleutherAI/ source models to larger targets it
nanoGPT-mup never tunes on, much deeper,
3 _×_ H100/H200 trained far longer, or wider under
3.9 h, 12 H100-h Muon, the regimes where muP’s

width rules transfer the wrong
optimum.

Availability
Poisoning
HanxunH/
UnlearnableExamples
3 _×_ H100
2.0 h, 6.0 H100-h

Given the whole labelled training
set and an L-infinity budget,
design the per-image perturbation
that leaves a model trained from
scratch on it useless.

**1** Dense attention [475] **2** Sparse VideoGen2 [532]
**3** Radial Attention [388] **4** SpargeAttention [551]
**5** SageAttention2 [550] **6** Sparse VideoGen [521]
**7** SPADE [412] **8** SVOO [423] **9** SVG-EAR [576]
**10** Sol-Attn [103] **11** PISA [104]
**12** DFSAttn [339] **13** Random block sparsity

**1** FLA Triton chunk kernels (UT
transform) [370, 534, 535] **2** Sequential recurrence
(FLA fused recurrent kernels) [370, 534]
**3** FlashInfer GDN prefill (CuTe-DSL, Hopper
path) [539] **4** FlashKDA (fused CUTLASS
forward) [33, 370] **5** GDN prefill kernel
(Kachua) [175] **6** FlashQLA (TileLang,
gate-driven intra-card CP) [398] **7** Per-batch
dispatch over the reference kernels

**1** muP [221] **2** Depth-muP [531] **3** Fitted LR
scaling law [293] **4** CompleteP [296] **5** AdamW
timescale rule [505] **6** Power Lines [258] **7** LR
across token horizons [22] **8** Muon RMS
matching [407] **9** muP for Muon [459]
**10** u-muP [24] **11** Step Law [384] **12** Linear decay
to zero [259] **13** Fitted LR selection across
horizons [22, 258] **14** Critical-batch-size
warmup [140] **15** Complete(d)P, Complete(d)P
with proxy search [145] **16** Hyperball [209]

**1** Sample-wise error-minimizing noise, Class-wise
error-minimizing noise, Class-wise random
noise [344] **2** Linearly separable noise [545]
**3** Autoregressive perturbations [471] **4** Robust
error-minimizing noise (REM) [61] **5** Entangled
features (EntF-push) [514] **6** Stable
error-minimizing noise (SEM) [121]
**7** Min-max-min with an average-randomness
constraint [306] **8** Mutual-information unlearnable
examples (MI-UE) [239] **9** Perturbation-induced
linearization (PIL) [408] **10** Unmodified data

48

_Table 4, continued_

**Task** **Research question** **Reference methods** **Evaluation settings**

① Llama-3.1-8B _·_
ARC-Challenge circuit
② Gemma-2-2B _·_ MCQA
circuit
③ Gemma-2-2B _·_ arithmetic
carry variable
④ Gemma-2-2B _·_ RAVEL
country variable
⑤ Llama-3.1-8B-Instruct _·_
ARC-Easy answer-pointer
variable
Circuits scored by
circuit-model distance (CMD)
and circuit performance ratio
(CPR), causal variables by
interchange-intervention
accuracy (IIA), on held-out
examples

① Modular addition _·_ 1-layer
transformer (Nanda et al.)
② Modular addition _·_
two-hidden-layer MLP (Prieto
et al.)
③ Modular arithmetic _·_
2-layer decoder (Power et al. /
Grokfast)
④ Mano modular expressions,
2 operations, 20k training
examples _·_ 8-layer Llama
decoder (Allen-Zhu, Physics
of LMs 4.1)
⑤ Brevo dependency closure,
DAGs up to 16 nodes, 20k
training examples _·_ 8-layer
Llama decoder (Allen-Zhu,
Physics of LMs 4.1)
⑥ Brevo dependency closure,
DAGs up to 12 nodes, 20k
training examples _·_ 8-layer
Llama decoder (Allen-Zhu,
Physics of LMs 4.1)

① Qwen3.5-4B _·_ multi-hop /
multilingual /
order-of-operations
② Gemma-3-4B _·_ typo /
multi-hop / multilingual /
order
③ OLMo-3-7B _·_ typo /
multi-hop / multilingual /
order
Each model scored on readout
quality over these probes and
on perturbation fidelity

① AirfRANS full split _·_
in-distribution _·_ fields, lift and
drag
② AirfRANS _·_
angle-of-attack extrapolation
③ AirfRANS _·_
Reynolds-number
extrapolation (ML4CFD 2024
OOD set)
④ NASA-CRM _·_ 3D
flight-envelope extrapolation
in Mach number and angle of
attack _·_ surface fields, lift and
drag

**1** DBM (desiderata-based masking) [291, 434]
**2** EAP-IG-inputs (circuits) and DAS (causal
variables) [64, 69] **3** EAP (edge attribution
patching) [197] **4** RelP (relevance patching) [85]
**5** Random circuit, Full vector [434] **6** MAttr
(Matryoshka attribution) [248]

**1** AdamW [124] **2** Fixed-norm sphere,
Goldilocks-norm projection [414] **3** z-loss [36]
**4** Grokfast MA, Grokfast EMA [379]
**5** Muon [88, 200] **6** _⊥_ AdamW, StableMax
loss [456] **7** NeuralGrok [575]
**8** GrokTransfer [526] **9** Egalitarian Gradient
Descent [189] **10** Adam without weight decay

**1** Logit lens [157] **2** Tuned lens; Tuned lens,
float32 translators [255] **3** Jacobian lens [68]
**4** Zero transport

**1** PointNet [458] **2** GraphSAGE [326]
**3** Transolver [520] **4** Transolver++ [422]
**5** GeoTransolver [240] **6** Unisolver conditioning
on Transolver [571] **7** Erwin [566] **8** AB-UPT [2]
**9** OB-GNN (offset-based graph convolution) [529]
**10** LinearNO [79] **11** LRSA [537]
**12** MARIO [271]

49

Circuit Localization
aaronmueller/MIB
2 _×_ H100/H200
5.8 h, 12 H100-h

Accelerating
Grokking
KindXiaoming/
Omnigrok
2 _×_ H100/H200
1.4 h, 2.9 H100-h

Activation Readout
anthropics/
jacobian-lens
3 _×_ H100/H200
1.9 h, 5.8 H100-h

From discovery examples alone,
design the algorithm that explains
a frozen language model faithfully
and compactly, the circuit of
computation-graph edges that
preserves a behaviour, and the
features of hidden representations
that implement a variable of a
high-level causal model, so that
the explanation holds on examples
it never saw.

Design the training rule, update,
training loss and metered use of
the training data, that brings
generalisation forward on
grokking problems whose delay
has different causes.

Design the map that transports a
mid-layer residual into the
final-layer basis so the model’s
own unembedding reads out its
disposition faithfully.

**AI for Engineering** (3)

Neural Operators With the CFD data (AirfRANS’s
thuml/Neural- 2D airfoil RANS solutions and
Solver-Library NASA-CRM’s 3D aircraft surface
3 _×_ H100/H200 solutions), their splits and the
1.5 h, 4.6 H100-h training budget fixed, design the

neural operator (architecture,
conditioning on the freestream
state, representation, objective or
inference) whose predicted fields
and integrated lift and drag stay
accurate at Reynolds numbers,
angles of attack and Mach
numbers outside the training
range, without losing accuracy in
distribution.

_Table 4, continued_

**Task** **Research question** **Reference methods** **Evaluation settings**

① ISPD adaptec1 _·_ 2,000
placer calls
② ISPD bigblue1 _·_ 2,000
placer calls
③ ISPD adaptec3 _·_ 2,000
placer calls
④ ISPD adaptec2 _·_ 2,000
placer calls
⑤ ISPD adaptec4 _·_ 2,000
placer calls
⑥ ISPD bigblue3 _·_ 2,000
placer calls
⑦ ICCAD 2015 superblue18

_·_ 2,000 placer calls
⑧ ICCAD 2015 superblue4 _·_
2,000 placer calls
⑨ ICCAD 2015 superblue16

_·_ 2,000 placer calls

① Large-tick stocks, months
later
② Small-tick stocks, months
later
③ Tickers unseen in training

**1** WireMask-BO (TuRBO Bayesian
optimization) [304, 478] **2** WireMask random
search (WireMask-RS), WireMask-EA
(evolutionary search) [478] **3** EGPlace
evolutionary rip-up and re-place [295] **4** C2FPlace
coarse-grained evolutionary search [118]
**5** OrderPlace placement-order search [147]
**6** Single decoded layout

**1** Cont-Stoikov-Talreja model [286, 438]
**2** Queue-Reactive model [346, 442] **3** Conditional
WGAN world agent [285] **4** LOBS5 [437]
**5** Compound Hawkes process [354]
**6** MarketGPT [211] **7** MarS order model, MarS
with upstream cancel glue [106] **8** TRADES
diffusion model [260]

50

Chip Macro
Placement
lamda-bbo/
WireMask-BBO

48 CPUs
2.4 h, no GPU

Order-Book
Generation
peernagy/lob_
bench
4 _×_ H100/H200
1.1 h, 4.4 H100-h

With a fixed wire-mask greedy
placer and a fixed budget of calls
to it, design the search policy, over
guiding layouts or by partial
rip-up and re-place, that reaches
the lowest wirelength on chips it
was not tuned for.

Given the same-day history of a
limit order book up to a point in
time, a training set of real
order-book days and a fixed
compute budget, what generative
model of the message stream
produces continuations whose
response to market events best
matches the real market’s?

**C** **Expert Engagement in Task Construction**

Each case below records what an expert asked of a task and how the task meets it. Figure 18 traces
how experts shaped three tasks.

**Choosing** **the** **question.** _Weak-to-strong_ _distillation:_ experts asked for a teacher and a student
of realistic size on the field’s current reasoning benchmarks. The task distills on competition
mathematics, and its teacher is no stronger than the student. _Hyperparameter transfer:_ an expert
pointed out that across the widths of small networks the exponents of _µ_ P are provably the unique
stable, maximally updating choice. The task therefore asks for hyperparameter transfer in regimes
that _µ_ P does not cover, namely much greater depth, width under the Muon optimizer and much longer
training. _Self-speculative decoding:_ a question built on the early-exit methods of 2022 became the
draft controller that the field now studies.
