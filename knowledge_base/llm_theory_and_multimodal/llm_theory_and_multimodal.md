# LLM Theory & Multimodal

Research on **core LLM theory, transformer architecture, reasoning mechanics, scaling properties, and multimodal models** (vision + audio + language).

## Papers

- [[InterpretableWeightSpaceProgramming/summary]] — An LLM coding agent writes model weights and features directly in code over 30–50 iterations; models become readable programs, ~166 parameters on 13 algorithmic tasks.
- [[AgenticWorldModeling/summary]] — Survey of 400+ works proposing L1–L3 capability levels (Predictor, Simulator, Evolver) for world models across four governing-law regimes; replaces generative metrics with decision-centric ASR/COD evaluation.
- [[AllElementaryFunctionsFromASingleOperator/summary]] — A single binary operator `eml(x,y)=exp(x)-ln(y)` generates all 36 standard math functions — continuous NAND universality.
- [[ASurveyOfLargeLanguageModels/summary]] — Comprehensive encyclopedia of LLMs: pre-training, RLHF, prompting, emergent abilities, evaluation.
- [[AttentionIsAllYouNeed/summary]] — The original Transformer paper: attention replaces recurrence, parallelizes training, and sets the architecture every modern LLM descends from.
- [[DirectEditingExecutablesDecodingBottleneck/summary]] — Six models edit stripped AArch64 executables from bits alone; a listing lifts DeepSeek from 238/500 to 490/500, separating a decoding bottleneck from a patch-writing one.
- [[FormalComparisonCoTLatentThought/summary]] — Formal proof that CoT enables PSPACE reasoning via sequential token positions while latent thought is bounded by NC; yields principled criteria for choosing between the two paradigms.
- [[HowEmotionShapesTheBehaviorOfLLMsAndAgents/summary]] — E-STEER injects emotions via SAEs; positive valence +14.5% reasoning, dominance +28% agent success.
- [[HowTransformersLearnToPlanViaMultiTokenPrediction/summary]] — Multi-token prediction enables goal-first reverse reasoning; 87% on 3-SAT vs. 10% for NTP.
- [[LittleBookGenerativeAIFoundations/summary]] — Mathematical primer unifying 10 generative model families (VAE, DDPM, score-based diffusion, normalizing flows, GANs, EBMs) from first principles; step-by-step derivations with explicit cross-paradigm bridges (PCA→PPCA→VAE, energy gradients = score fields).
- [[LLMReasoningIsLatent/summary]] — "Reasoning" conflates visible CoT, latent state dynamics, and generic compute; dominant factor depends on task.
- [[LlmsGetLostInMultiTurnConversation/summary]] — Multi-turn drops 39% vs. single-turn; degradation is unreliability, not reduced peak, triggers at 2 turns.
- [[LoopThinkGeneralize/summary]] — Recurrent-depth transformers overcome systematic generalization and depth-extrapolation failures via three-stage grokking; scaling inference-time iterations extends reasoning to chain lengths never seen during training.
- [[MechanisticAnalysisLoopedReasoning/summary]] — Looped transformers develop per-layer cyclic fixed points; each iteration recapitulates staged inference.
- [[MixtureOfDepthsAttention/summary]] — Single-softmax attention over both sequence tokens and depth-stream KVs from all preceding layers; combats Transformer information dilution with +1.76–2.11% downstream task gains at 97.3% FlashAttention-2 efficiency.
- [[MixtureOfLoopsTransformer/summary]] — Later reasoning passes read saved notes from earlier passes instead of one shared channel; variants cut depth or compute per token.
- [[MossTtsd/summary]] — MOSS-TTSD reframes synthesis as script-to-conversation: tagged dialogue scripts with 1–5 cloned voices rendered as continuous expressive audio up to 60 minutes per session.
- [[NeuralComputers/summary]] — Unified computation/memory/IO as video generation; strong PSNR but only 4% native arithmetic accuracy.
- [[PowerAndLimitationsOfAggregation/summary]] — Characterizes when aggregating identical LLM outputs expands achievable outputs; three necessary mechanisms.
- [[Qwen3Omni/summary]] — MoE Thinker-Talker omni-modal model with text/image/audio/video input and real-time text/speech output.
- [[RecurrentTransformer/summary]] — Layerwise recurrent KV memory boosts effective depth without extra parameters; RT 6-layer at 300M params outperforms 24-layer Transformer baseline; O(N log N) tiling cuts HBM traffic.
- [[SparserFasterLighterLLMs/summary]] — Unstructured >99% sparsity in FFN layers via mild L1 + ReLU, converted to real speedups with custom TwELL sparse GPU kernels; 20.5% inference and 21.9% training speedup at 2B params, no accuracy loss.
- [[ScientificTheoryOfDeepLearning/summary]] — Synthesis paper proposing "learning mechanics": five lines of evidence (solvable settings, limits, empirical laws, hyperparameters, universality) for an emerging physics-style theory of deep learning.
- [[StepsTowardArtificialIntelligence/summary]] — Minsky 1961 foundational survey: Search, Pattern-Recognition, Learning, Planning, Induction; credit assignment.
- [[TextResNet/summary]] — Residual-style textual gradient routing; decouples local vs. upstream errors; +21 F1 over TextGrad.
- [[TextualEquilibriumPropagation/summary]] — Local two-phase optimization (free + nudged) solves exploding/vanishing textual gradients.
- [[ThePriceReversalPhenomenon/summary]] — In 22% of model comparisons, cheaper-listed API model costs more due to thinking-token variance.
- [[ThinkingWithVisualPrimitives/summary]] — Visual coordinates embedded directly into multimodal chain-of-thought close the "Reference Gap"; 7,056× image compression achieves SOTA on spatial reasoning and maze navigation benchmarks at 13B parameters.
- [[UnderstandingTransformersAndAttentionMechanisms/summary]] — Applied-math introduction to transformers: tokenization, attention, position handling, and decoding explained from the ground up.
- [[WhyWeThink/summary]] — Survey of test-time compute & chain-of-thought: why extended thinking helps and may not be transparent.

## Tutorials

- [[tutorials/llm_blocks/index|llm_blocks]] — LLM building blocks with intuition, from-scratch PyTorch, tests against transformers, and reproducible plots: neural-net basics, tokens/embeddings, attention (GQA, QK-norm, KV cache), RoPE, normalization/residuals, SwiGLU MLP and MoE, linear attention/Gated DeltaNet, sampling, training dynamics, assembling a decoder that matches Qwen3 exactly.

## Articles

- [[../../media/2026-11-01-llm-architecture/article|LLM architecture article]] — article (2026-11-01): what is inside a language model and which parts set speed, memory, context limit and price; tokenizer and embeddings, attention (MHA, GQA, MLA, sliding window, sinks, KV cache), feed-forward and mixture of experts, residual stream and norms, output head and sampling, architecture families (dense, MoE, encoder-only, encoder-decoder, state-space and hybrids, diffusion, multimodal), scale and scaling laws, what training changes, inference components; running example gpt-oss-20b traced token by token with its parameter budget (lives in `knowledge/media/2026-11-01-llm-architecture/`).
