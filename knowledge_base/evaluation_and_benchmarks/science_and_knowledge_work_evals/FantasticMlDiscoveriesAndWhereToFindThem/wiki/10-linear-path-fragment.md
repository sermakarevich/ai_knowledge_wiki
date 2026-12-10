[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Independent Linear Path and Table 4 Task Specifications (Fragment)
**In one sentence:** This fragment preserves Table 4's continued task specifications — research questions, reference methods, evaluation settings, and compute budgets — opening with the "Independent linear path [401]" flow-matching entry and extending through video, science, genomics, systems, interpretability, and engineering tasks plus the start of Appendix C on expert engagement.
## Key points
- The chunk opens with a flow-matching reference list headed by "**1** Independent linear path [401] **2**" alongside 10 further paths (trigonometric path, Minibatch OT-CFM, logit-normal timestep sampling, stochastic interpolant, Weighted CFM, LOOM-CFM, velocity-scheduled FM, DC-FM, CNA + OT, QAT-FM).
- Video/synthesis task budgets are fixed per environment: e.g., Video Diffusion Distillation (thu-ml/CausalForcing) at 2 × H100/H200 for 12.4 h (25 H100-h), Flow Map Training at 3 × H100/H200 for 11.7 h (35 H100-h), and 3D Gaussian Splatting Densification at 2 × H100/H200 for 1.4 h (2.8 H100-h).
- The Flow-Matching Probability Paths environment (facebookresearch/flow_matching + baofff/U-ViT) is budgeted at 3 × H100/H200 for 10.3 h (31 H100-h) and asks for the probability path whose flow-matching model samples best at low NFE at a fixed training budget.
- Climate Emulation (leap-stc/ClimSim) is budgeted at 3 × H100/H200 for 1.8 h (5.4 H100-h) with a 5-epoch budget and four emulator reference families, requiring prediction on warm/land regimes and an untrained warmer season.
- Genomics/biology environments span DNA Tokenization (4.4 h, 8.7 H100-h), Genomic Coverage Prediction (1 × H100/H200, 1.2 h), Single-Cell Batch Integration (4 × H100/H200, 0.1 h, 0.5 H100-h with 31 reference integration methods), Protein Inverse Folding (11.1 h, 33 H100-h), and Protein Conformational Ensembles (4 × H100, 5.3 h, 21 H100-h).
- Systems/efficiency environments each fix hardware and time, e.g., Post-Training Quantization (4 × H100/H200, 3.9 h, 16 H100-h), Speculative Decoding (4 × H100, 5.1 h, 20 H100-h), Video Sparse Attention (4 × H100, 3.7 h, 15 H100-h), and Delta-Rule Kernels (1 × H200, 0.4 h, 0.4 H100-h).
- The fragment ends with Appendix C, "Expert Engagement in Task Construction," whose "Choosing the question" examples cover weak-to-strong distillation, hyperparameter transfer beyond µP widths (greater depth, Muon width, longer training), and self-speculative decoding from 2022 early-exit methods.
---
## Table 4, continued — synthesis, flow-matching, and climate tasks
**Covers:** Table 4, continued (p. 45: flow-matching paths through Climate Emulation)

The reference-method block at the head of the chunk reads verbatim:

> **1** Independent linear path [401] **2** VP trigonometric path [244] **3** Minibatch OT-CFM [496] **4** Logit-normal timestep sampling [305] **5** Stochastic interpolant [243] **6** Weighted CFM [270] **7** LOOM-CFM [41] **8** Velocity-scheduled FM [264] **9** DC-FM [488] **10** CNA + OT [518] **11** QAT-FM [113]

The climate-emulator reference block reads verbatim:

> **1** CNN (ClimSim baseline), Encoder-decoder (ClimSim baseline), Heteroskedastic regression (ClimSim baseline) [547] **2** Climate-invariant MLP [261] **3** U-Net, expanded inputs (ClimSim-Online U-Net) [342] **4** Squeezeformer, Squeezeformer with weight EMA and AdamW second-moment decay 0.99, ConvNeXt, Pure ResLSTM [112]

| Task | Environment / budget | Research question (verbatim) |
|---|---|---|
| Video Diffusion Distillation | thu-ml/CausalForcing; 2 × H100/H200; 12.4 h, 25 H100-h | "Under a fixed compute budget, design the Stage-2 algorithm that turns a multi-step autoregressive video diffusion model into a few-step generator that samples best, in short clips and in longer rollouts, with 4, 2 and 1 steps per frame." |
| Flow Map Training | nmboffi/flow-maps; 3 × H100/H200; 11.7 h, 35 H100-h | "Under a fixed network, data and training budget, design the training objective of a two-time flow map so the same checkpoint generates better samples at 1, 2, 4 and 8 steps." |
| 3D Gaussian Splatting Densification | nerfstudioproject/gsplat; 2 × H100/H200; 1.4 h, 2.8 H100-h | "Under a fixed training and rendering pipeline and a per-scene cap on the number of Gaussians, design the densification strategy that improves novel-view quality on real scenes." |
| Flow-Matching Probability Paths | facebookresearch/flow_matching + baofff/U-ViT; 3 × H100/H200; 10.3 h, 31 H100-h | "At a fixed training budget, design the probability path whose flow-matching model samples best at low NFE." |
| Climate Emulation (**AI for Science** (6)) | leap-stc/ClimSim; 3 × H100/H200; 1.8 h, 5.4 H100-h | "On ClimSim's own training split at a fixed 5-epoch budget, design the emulator, from its architecture to its input variables, loss and training recipe, that maps a column state to sub-grid physics tendencies and still predicts well on warm and land regimes and on a warmer season it was not trained on." |

## Table 4, continued — DNA, genomics, single-cell, and protein tasks
**Covers:** Table 4, continued (p. 46: DNA Tokenization through Protein Conformational Ensembles)

| Task | Environment / budget | Research question (verbatim) |
|---|---|---|
| DNA Tokenization | kuleshov-group/caduceus; 2 × H100/H200; 4.4 h, 8.7 H100-h | "With two backbones (a bidirectional Mamba and a Transformer), the pretraining data, the nucleotide and compute budget and the downstream protocols fixed, design how DNA is turned into model tokens (vocabulary, learned segmentation, pretraining objective and the mapping back to nucleotides) so that the pretrained model transfers best across genomic tasks on either backbone." |
| Genomic Coverage Prediction | jmschrei/bpnetlite; 1 × H100/H200; 1.2 h, 1.2 H100-h | "With a BPNet-style model, its optimiser type, sampling and augmentation fixed, design the training objective, with the validation criterion it is selected on, clamped trainer settings and an optional bias model, that improves both base-resolution profile shape and total-signal prediction on held-out chromosomes." |
| Single-Cell Batch Integration | huggingface.co/ctheodoris/Geneformer; 4 × H100/H200; 0.1 h, 0.5 H100-h | "Given raw counts and batch labels of unlabelled multi-batch scRNA-seq datasets (a pretrained single-cell transformer optional), develop an unsupervised integration method that preserves biological variation while aligning comparable cells across batches, and that generalizes across datasets and sources of batch effects." |
| Protein Inverse Folding | A4Bio/ProteinInvBench; 3 × H100/H200; 11.1 h, 33 H100-h | "Design the structure-conditioned sequence model, its encoder, decoder, training objective and structure-only inference, that recovers a protein's sequence from its backbone coordinates." |
| Protein Conformational Ensembles | sokrypton/ColabFold; 4 × H100; 5.3 h, 21 H100-h | "Train a method, once, on a corpus of experimental structures so that for a protein it has never seen it returns structures covering both of its observed states and nominates the two." |

Evaluation settings stated in the chunk:

- DNA Tokenization: each tokenizer pretrained separately on each backbone; "NT = mean MCC over the NT benchmark's 18 tasks"; "BEND = chance-normalised mean over gene finding, chromatin accessibility, histone modification, CpG methylation, enhancer annotation and variant effects (expression, disease)"; backbones/settings listed as ① NT benchmark (revised) · Mamba backbone, ② BEND · Mamba backbone, ③ NT benchmark (revised) · Transformer backbone, ④ BEND · Transformer backbone.
- Genomic Coverage Prediction: ① K562 DNase-seq · held-out chromosomes; ② K562 ATAC-seq · held-out chromosomes; ③ mESC ChIP-nexus · four TFs · held-out chromosomes; ④ K562 PRO-cap · ProCapNet regions · held-out chromosomes.
- Single-Cell Batch Integration: seven settings — ① human pancreas, technology batches; ② human immune, donor/study batches; ③ human lung atlas, donor batches; ④ human kidney (diabetic kidney disease), donor batches, single-nucleus; ⑤ human cross-tissue atlas (GTEx), donor batches, single-nucleus; ⑥ human multi-organ atlas (Tabula Sapiens), donor-by-assay batches; ⑦ human cross-tissue immune atlas (Immune Cell Atlas), donor batches.
- Protein Inverse Folding: ① CATH 4.2 · recovery / perplexity; ② CATH 4.3 · recovery / perplexity; ③ TS50 · trained on CATH 4.2.
- Protein Conformational Ensembles: ① Both states previously observed (frozen board of switching protein pairs); ② One state unseen by pretrained models (frozen board of switching protein pairs).

Reference methods stated in the chunk:

- DNA tokenizers (8): "**1** Overlapping 6-mers [356] **2** Single-nucleotide tokens [441, 472] **3** Non-overlapping 6-mers [288] **4** Byte-pair encoding [579] **5** MxDNA [183] **6** DNAChunker, DNAChunker (camera-ready decoder) [97] **7** dnaHNet (H-Net dynamic chunking) [350, 474] **8** Single-nucleotide tokens without pretraining".
- Coverage objectives (8): BPNet (objective transfer), ChromBPNet bias-factorised, Puffin shape objective variants and Puffin-D pseudo-Poisson, CLIPNET cosine profile + log-quantity, Borzoi Poisson-multinomial, bpAI-TAC variants, AlphaGenome multinomial + Poisson, and Per-base MSE (all objective transfer).
- Batch integration (31 entries): ComBat, limma removeBatchEffect (R), scVI, fastMNN, Harmony, Scanorama, LIGER, scMerge2, Seurat v5 CCA/RPCA, BBKNN, STACAS, HVG + PCA, CLEAR-style contrastive objective, VICReg, SCALEX, Frozen Geneformer, Continued MLM, SCA, Zero-shot UCE (33-layer), scGPT-style ECS + DAB / Zero-shot scGPT / scGPT fine-tuned, DRVI, Zero-shot SCimilarity, Zero-shot CellPLM (85M), sysVI, scCRAFT, scCobra, Density-Adaptive BBSG, Zero-shot scPRINT (medium-v1.5), CONCORD, Constant embedding, Continued MLM on random targets.
- Inverse folding (8): GVP variants, ProteinMPNN variants, PiFold, VFN-IF variants, UniIF, ScFold, MapDiff (backbone only, 67 + 50 epochs), SurfFold (backbone only, 15 epochs).
- Conformational ensembles (8): AlphaFold2 on full MSA over weight sets and seeds, AF-Cluster, AlphaFlow-PDB base / ESMFlow-PDB base, AFsample2, BioEmu 1.1, elastic-network normal modes around AlphaFold2, depth-matched random MSA subsampling, matched-time coarse-grained simulation from AlphaFold2.

## Table 4, continued — ML Systems & Efficiency tasks
**Covers:** Table 4, continued (pp. 47–48: Post-Training Quantization through Availability Poisoning)

| Task | Environment / budget | Research question (verbatim) |
|---|---|---|
| Post-Training Quantization | vllm-project/llm-compressor; 4 × H100/H200; 3.9 h, 16 H100-h | "With the quantized format and its serving kernel fixed, how should the post-training quantization procedure that turns a BF16 reasoning model into that format (transformation, rounding, group scales and their tuning, learned integer codes and calibration data) be designed so that accuracy after long chains of thought is preserved, across architectures and formats?" |
| Speculative Decoding | deepseek-ai/DeepSpec; 4 × H100; 5.1 h, 20 H100-h | "Design the drafter, architecture, block construction and training objective, that reads the target's own features and proposes a block of tokens, so accepted tokens per target forward go up." |
| Semi-Structured Sparsity | locuslab/wanda; 2 × H200; 3.3 h, 6.7 H100-h | "With no retraining, prune a pretrained language model to the 2:4 semi-structured pattern that sparse tensor cores accelerate, deciding which weights go, what the survivors become and what, if anything, runs beside the sparse core, without giving back the 2:4 inference speedup." |
| Self-Speculative Decoding | facebookresearch/LayerSkip; 2 × H200; 2.1 h, 4.1 H100-h | "Choose which of the model's own layers draft, per round or per draft token, how many tokens to draft and when to stop, so that lossless self-speculative decoding generates the most tokens per unit of decoder compute and the most tokens per second relative to plain decoding." |
| Video Sparse Attention | Wan-Video/Wan2.1; 4 × H100; 3.7 h, 15 H100-h | "With a pretrained video diffusion transformer, its sampler and every layer except self-attention fixed, design a training-free self-attention algorithm (which query-key blocks to compute, at what precision and with which kernel, and where in the steps and blocks to stay exact) that makes the whole denoising loop faster while the videos stay at least as close to the dense-attention videos as with today's best training-free methods." |
| Delta-Rule Kernels | fla-org/flash-linear-attention; 1 × H200; 0.4 h, 0.4 H100-h | "How should chunked delta-rule attention be decomposed into GPU work for prefill, chunk size, intra-chunk solve, stored or recomputed chunk states, kernel fusion and per-batch dispatch, so that latency stays low from a few short sequences to packed batches of thousands of tokens, for both Gated DeltaNet and Kimi Delta Attention?" |
| Hyperparameter Transfer (**Interpretability, Theory & Robustness** (5)) | EleutherAI/nanoGPT-mup; 3 × H100/H200; 3.9 h, 12 H100-h | "Design the rule that carries hyperparameters tuned on small source models to larger targets it never tunes on, much deeper, trained far longer, or wider under Muon, the regimes where muP's width rules transfer the wrong optimum." |
| Availability Poisoning | HanxunH/UnlearnableExamples; 3 × H100; 2.0 h, 6.0 H100-h | "Given the whole labelled training set and an L-infinity budget, design the per-image perturbation that leaves a model trained from scratch on it useless." |

Evaluation settings stated in the chunk:

- Quantization: ① Qwen3.5-9B · W3A16 (INT3 g128 weights, BF16 activations, Humming kernel); ② Qwen3.5-9B · W4A8 (INT4 g128 weights, FP8 per-token activations, CUTLASS W4A8 kernel); ③ DeepSeek-R1-Distill-Llama-8B · W3A16; ④ DeepSeek-R1-Distill-Llama-8B · W4A8; each scored by served quantized-model accuracy in thinking mode on competition mathematics, graduate-level science multiple choice and verifiable instruction following, with checkpoint built from BF16 within at most 4 GPU-hours on one GPU per setting.
- Speculative Decoding: ①–③ same trained drafter with 7 drafts per round on GSM8K/MATH-500/AIME25, HumanEval/MBPP/LiveCodeBench, and MT-Bench/Alpaca/Arena-Hard v2; ④ all nine benchmarks · priced verification (c = 0.05); ⑤ decoding speed-up over plain decoding, batch 1 and batch 16; Qwen3-4B target.
- Sparsity: Llama-3.1-8B and Qwen3-8B-Base each at 2:4 on (WikiText-2 + C4 perplexity), 7-task zero-shot, and MMLU + GSM8K.
- Self-speculative: LayerSkip Llama-3.2-1B and Llama-3-8B on CNN/DailyMail 1-shot and XSUM 0-shot.
- Video Sparse Attention: Wan2.1-T2V-14B at 1280 × 720 · 81 frames with 50 and 25 steps, and Wan2.1-T2V-1.3B at 832 × 480 · 81 frames with 50 steps; scored by whole-denoising-loop speed-up over exact dense attention subject to staying close to dense-attention videos (PSNR, LPIPS, VBench quality).
- Delta-Rule Kernels: Gated DeltaNet prefill (Qwen3-Next layer, TP4) short (≤512 tokens) and long (513–8K tokens) batches; Kimi Delta Attention prefill (Kimi Linear layer, TP4) with 8 heads short/long, 64 heads long, 96 heads long; scored by GPU-time speed-up over starter (CUDA-graph replay) on held-out batch shapes with outputs/final states checked against operator reference on one H200.
- Hyperparameter Transfer: ① GPT on FineWeb, sources 4 and 8 layers → targets 32 and 128 layers; ② GPT on FineWeb with Muon, sources width 256 and 512 → targets width 1024 and 2048; ③ GPT on FineWeb, sources 250M and 500M → targets 1B and 4B training tokens.
- Availability Poisoning: CIFAR-10 · one release, six ResNet-18 learners (standard, grayscale, JPEG-10, adversarial training at 2, 4 and 8/255).

Reference methods stated in the chunk:

- Quantization (7): GPTQ; GPTQ with self-generated reasoning calibration; AWQ; QuaRot + GPTQ (offline rotations); SignRound (AutoRound); SpinQuant + GPTQ (learned rotations); GSQ (Gumbel-Softmax Quantization).
- Speculative drafters (9): Medusa-1, EAGLE-3, Gumiho, DFlash, DSpark, DFlash 2, Domino, PARD, No drafter (plain autoregressive decoding).
- Sparsity (14): SparseGPT, GBLM-Pruner, Wanda, RIA, ALPS, Pruner-Zero, SparseLLM, SparseSwaps, Thanos, Wanda++ RGS / Wanda++, FISTAPruner, NoWag-P, Wisp / Whisper, ARMOR.
- Self-speculation (7): LayerSkip self-speculation fixed exit, Draft & Verify, Finite-state draft length, DEL dynamic exit layer, SWIFT on-the-fly layer skipping, SpecBound bounded per-token exit, Random exit layer.
- Video sparse attention (13): Dense attention, Sparse VideoGen2, Radial Attention, SpargeAttention, SageAttention2, Sparse VideoGen, SPADE, SVOO, SVG-EAR, Sol-Attn, PISA, DFSAttn, Random block sparsity.
- Delta kernels (7): FLA Triton chunk kernels (UT transform), Sequential recurrence (FLA fused recurrent kernels), FlashInfer GDN prefill (CuTe-DSL, Hopper path), FlashKDA (fused CUTLASS forward), GDN prefill kernel (Kachua), FlashQLA (TileLang, gate-driven intra-card CP), Per-batch dispatch over the reference kernels.
- Hyperparameter transfer (16): muP, Depth-muP, Fitted LR scaling law, CompleteP, AdamW timescale rule, Power Lines, LR across token horizons, Muon RMS matching, muP for Muon, u-muP, Step Law, Linear decay to zero, Fitted LR selection across horizons, Critical-batch-size warmup, Complete(d)P with/without proxy search, Hyperball.
- Poisoning (10): Sample-wise / Class-wise error-minimizing and random noise, Linearly separable noise, Autoregressive perturbations, REM, EntF-push, SEM, Min-max-min with average-randomness constraint, MI-UE, PIL, Unmodified data.

## Table 4, continued — circuits, grokking, readout, and engineering tasks
**Covers:** Table 4, continued (pp. 49–50: Circuit Localization through Order-Book Generation)

| Task | Environment / budget | Research question (verbatim) |
|---|---|---|
| Circuit Localization | aaronmueller/MIB; 2 × H100/H200; 5.8 h, 12 H100-h | "From discovery examples alone, design the algorithm that explains a frozen language model faithfully and compactly, the circuit of computation-graph edges that preserves a behaviour, and the features of hidden representations that implement a variable of a high-level causal model, so that the explanation holds on examples it never saw." |
| Accelerating Grokking | KindXiaoming/Omnigrok; 2 × H100/H200; 1.4 h, 2.9 H100-h | "Design the training rule, update, training loss and metered use of the training data, that brings generalisation forward on grokking problems whose delay has different causes." |
| Activation Readout | anthropics/jacobian-lens; 3 × H100/H200; 1.9 h, 5.8 H100-h | "Design the map that transports a mid-layer residual into the final-layer basis so the model's own unembedding reads out its disposition faithfully." |
| Neural Operators (**AI for Engineering** (3)) | thuml/Neural-Solver-Library; 3 × H100/H200; 1.5 h, 4.6 H100-h | "With the CFD data (AirfRANS's 2D airfoil RANS solutions and NASA-CRM's 3D aircraft surface solutions), their splits and the training budget fixed, design the neural operator (architecture, conditioning on the freestream state, representation, objective or inference) whose predicted fields and integrated lift and drag stay accurate at Reynolds numbers, angles of attack and Mach numbers outside the training range, without losing accuracy in distribution." |
| Chip Macro Placement | lamda-bbo/WireMask-BBO; 48 CPUs; 2.4 h, no GPU | "With a fixed wire-mask greedy placer and a fixed budget of calls to it, design the search policy, over guiding layouts or by partial rip-up and re-place, that reaches the lowest wirelength on chips it was not tuned for." |
| Order-Book Generation | peernagy/lob_bench; 4 × H100/H200; 1.1 h, 4.4 H100-h | "Given the same-day history of a limit order book up to a point in time, a training set of real order-book days and a fixed compute budget, what generative model of the message stream produces continuations whose response to market events best matches the real market's?" |

Evaluation settings stated in the chunk:

- Circuits: ① Llama-3.1-8B · ARC-Challenge circuit; ② Gemma-2-2B · MCQA circuit; ③ Gemma-2-2B · arithmetic carry variable; ④ Gemma-2-2B · RAVEL country variable; ⑤ Llama-3.1-8B-Instruct · ARC-Easy answer-pointer variable; circuits scored by circuit-model distance (CMD) and circuit performance ratio (CPR), causal variables by interchange-intervention accuracy (IIA), on held-out examples.
- Grokking: ①–③ modular addition/arithmetic (1-layer transformer, two-hidden-layer MLP, 2-layer decoder); ④ Mano modular expressions, 2 operations, 20k training examples · 8-layer Llama decoder; ⑤–⑥ Brevo dependency closure, DAGs up to 16/12 nodes, 20k training examples · 8-layer Llama decoder.
- Readout: ① Qwen3.5-4B · multi-hop / multilingual / order-of-operations; ② Gemma-3-4B · typo / multi-hop / multilingual / order; ③ OLMo-3-7B · typo / multi-hop / multilingual / order; each model scored on readout quality over probes and on perturbation fidelity.
- Neural Operators: ① AirfRANS full split · in-distribution · fields, lift and drag; ② AirfRANS · angle-of-attack extrapolation; ③ AirfRANS · Reynolds-number extrapolation (ML4CFD 2024 OOD set); ④ NASA-CRM · 3D flight-envelope extrapolation in Mach number and angle of attack · surface fields, lift and drag.
- Placement: nine chip settings each with 2,000 placer calls — ISPD adaptec1/bigblue1/adaptec3/adaptec2/adaptec4/bigblue3 and ICCAD 2015 superblue18/superblue4/superblue16.
- Order-book: ① Large-tick stocks, months later; ② Small-tick stocks, months later; ③ Tickers unseen in training.

Reference methods stated in the chunk:

- Circuits (6): DBM (desiderata-based masking); EAP-IG-inputs (circuits) and DAS (causal variables); EAP; RelP (relevance patching); Random circuit / Full vector; MAttr (Matryoshka attribution).
- Grokking (10): AdamW; Fixed-norm sphere / Goldilocks-norm projection; z-loss; Grokfast MA/EMA; Muon; ⊥ AdamW / StableMax loss; NeuralGrok; GrokTransfer; Egalitarian Gradient Descent; Adam without weight decay.
- Readout (4): Logit lens; Tuned lens (plus float32 translators); Jacobian lens; Zero transport.
- Operators (12): PointNet, GraphSAGE, Transolver, Transolver++, GeoTransolver, Unisolver conditioning on Transolver, Erwin, AB-UPT, OB-GNN (offset-based graph convolution), LinearNO, LRSA, MARIO.
- Placement (6): WireMask-BO (TuRBO Bayesian optimization); WireMask random search / evolutionary search; EGPlace evolutionary rip-up and re-place; C2FPlace coarse-grained evolutionary search; OrderPlace placement-order search; Single decoded layout.
- Order-book (8): Cont-Stoikov-Talreja model; Queue-Reactive model; Conditional WGAN world agent; LOBS5; Compound Hawkes process; MarketGPT; MarS order model (plus with upstream cancel glue); TRADES diffusion model.

## Appendix C — Expert Engagement in Task Construction (opening)
**Covers:** Appendix C opening: "Choosing the question"

> "**C** **Expert Engagement in Task Construction**"
>
> "Each case below records what an expert asked of a task and how the task meets it. Figure 18 traces how experts shaped three tasks."
>
> "**Choosing** **the** **question.** _Weak-to-strong_ _distillation:_ experts asked for a teacher and a student of realistic size on the field's current reasoning benchmarks. The task distills on competition mathematics, and its teacher is no stronger than the student. _Hyperparameter transfer:_ an expert pointed out that across the widths of small networks the exponents of _µ_ P are provably the unique stable, maximally updating choice. The task therefore asks for hyperparameter transfer in regimes that _µ_ P does not cover, namely much greater depth, width under the Muon optimizer and much longer training. _Self-speculative decoding:_ a question built on the early-exit methods of 2022 became the draft controller that the field now studies."
