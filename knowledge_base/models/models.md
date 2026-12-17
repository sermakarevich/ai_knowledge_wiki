# Models

Specific **LLM and multimodal model releases** — flagship and frontier model cards, technical reports, and architectural release notes (e.g. MoE, Mamba-Transformer hybrids, omnimodal stacks). Architecture-only and theory papers live in `llm_theory_and_multimodal`; Anthropic-specific cards live in `claude_ecosystem`.

## Papers

- [[AnImageIsWorth16x16Words/summary]] — Vision Transformer (ViT): 16x16 patches + standard Transformer; matches/beats CNNs at scale.
- [[HyperloopTransformers/summary]] — Combines looped (recurrent-depth) Transformers with hyper-connections (loop-boundary matrix residuals) for ~50% parameter reduction with competitive or better performance; diagonal transition matrices and loop position embeddings improve quantization robustness at scales up to 2B.
- [[IntroducingMuseSpark/summary]] — Meta's natively multimodal reasoning model with Contemplating Mode; 58% on HLE, >10x compute efficiency vs Llama 4.
- [[JinaDecisionV1/summary]] — Closed questions answered without generating an answer token: 267 marker rows read the prompt state and return a distribution over offered choices; 82.3 on a 14-task security benchmark.
- [[LanguageModelsAreFewShotLearners/summary]] — GPT-3 (175B): scaling enables strong few-shot in-context learning across NLP tasks without fine-tuning.
- [[Nemotron3Super/summary]] — 120B/12B active MoE hybrid Mamba-Transformer achieving 7.5x higher throughput via LatentMoE routing, MTP speculative decoding, and NVFP4 end-to-end 4-bit pre-training on 25T tokens.
- [[OpenEmbed/summary]] — Open-data/code/weights multimodal embedding family covering caption-to-photo through chart QA; matches proprietary retrieval models across search formats.
- [[Qwen35Omni/summary]] — Fully omnimodal (text/image/audio/video in, text+speech out) with Thinker-Talker + ARIA streaming.
- [[Qwen36-35B-A3B/summary]] — Open-weight sparse 35B-total/3B-active MoE multimodal model with novel Gated DeltaNet hybrid attention and MTP training; 73.4% SWE-bench Verified, runs on single RTX 4090.
- [[QwenImage21AGeneralFastAndStrongOpenImageGenerationFoundationModel/summary]] — 7B open image model unifying text-to-image, single/multi-image editing and transparent RGBA output; hybrid causal attention reuses KV cache for a reported 6.70× speedup at 1024² with eight references.
- [[RaschkaOpenWeightAIExplosion/summary]] — Podcast dissection of Kimi K3, GLM-5.2, DeepSeek V4, and Qwen 3.5/3.6 architecture trends (hybrid/linear attention, latent MoE, effort-level specialists); argues most "smarter model" gains are product-layer, not training-layer, innovations.
- [[ReflectionBeam/summary]] — Reflection's 501B open-weight MoE (23B active per token), trained on 23.8T tokens with an RL practice phase; the specialist-team model as a release.
- [[RunningLocalModelsIsGoodNow/summary]] — Quantized Gemma 4/Qwen via llama.cpp/LM Studio now achieve ~75% of frontier accuracy; practitioner documents routine coding workflows (refactoring, test gen, repo bootstrapping) completing without API fallback in mid-2026.
- [[SakanaFugu/summary]] — Multi-agent orchestration layer exposed as a single OpenAI-compatible API; TRINITY 3-role architecture + Conductor RL coordinator benchmark at/above frontier models on coding, reasoning, and science.

## Articles
- [[../../media/2026-12-17-dec-priority-papers/index|December 2026 priority papers (2026-12-17)]] — 22 papers on fixed-quality search, agents building systems, memory control, multi-agent worlds, latent-context harnesses, evaluation under scrutiny and new models, each with its distilled wiki summary and a diagram where applicable.
