# Transformer Architecture and Mechanisms

Part of [[../llm_theory_and_multimodal|llm_theory_and_multimodal]] — The engine room: attention, MoD/MoE variants, recurrence, multi-token training objectives, consolidation, and sparsity.

## Papers

-AttentionIsAllYouNeed/summary]] — The original Transformer paper: attention replaces recurrence, parallelizes training, and sets the architecture every modern LLM descends from.
-UnderstandingTransformersAndAttentionMechanisms/summary]] — Applied-math introduction to transformers: tokenization, attention, position handling, and decoding explained from the ground up.
-MixtureOfDepthsAttention/summary]] — Single-softmax attention over both sequence tokens and depth-stream KVs from all preceding layers; combats Transformer information dilution with +1.76–2.11% downstream task gains at 97.3% FlashAttention-2 efficiency.
-MixtureOfLoopsTransformer/summary]] — Later reasoning passes read saved notes from earlier passes instead of one shared channel; variants cut depth or compute per token.
-RecurrentTransformer/summary]] — Layerwise recurrent KV memory boosts effective depth without extra parameters; RT 6-layer at 300M params outperforms 24-layer Transformer baseline; O(N log N) tiling cuts HBM traffic.
-HowTransformersLearnToPlanViaMultiTokenPrediction/summary]] — Multi-token prediction enables goal-first reverse reasoning; 87% on 3-SAT vs. 10% for NTP.
-SparserFasterLighterLLMs/summary]] — Unstructured >99% sparsity in FFN layers via mild L1 + ReLU, converted to real speedups with custom TwELL sparse GPU kernels; 20.5% inference and 21.9% training speedup at 2B params, no accuracy loss.

- [[LanguageModelsNeedSleep/summary]] — Adds offline recurrent sleep passes that consolidate evicted context into fast weights, improving deep multi-hop and math reasoning while keeping single-pass wake latency.
