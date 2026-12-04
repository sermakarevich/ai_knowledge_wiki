[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Model Quality and Inference Efficiency
**In one sentence:** U-MoLT/MoLT outperforms OLMo3 on perplexity and downstream accuracy at 700M dense and 3B MoE scales after 400B tokens, while MoL-Hybrid decoding cuts looped-decoding latency to match single-loop models.
## Key points
- U-MoLT consistently outperforms OLMo3 at both 700M dense and 3B MoE scales after 400B tokens on validation perplexity across 10 domains and downstream accuracy across 10 tasks.
- At 700M scale, MoLT-R raises 10-task accuracy by 2.6 percentage points and U-MoLT raises it by 2.5 percentage points over OLMo3.
- U-MoLT matches OLMo3's final mean validation cross-entropy with 1.7× token efficiency at 700M scale.
- On 3B MoE models with 660M active parameters, U-MoLT lowers 10-domain perplexity by 0.75 and raises 10-task accuracy by 2.1 percentage points.
- In continued pretraining on Qwen3.5-0.8B-Base, U-MoLT reduces validation cross-entropy on all 11 domains over the matched 100B-token baseline with 1.4× mean token efficiency.
- MoL-Hybrid decoding pairs parallel fixed-loop prefill with single-traversal MoL decoding, reducing fixed 2-loop latency to a level comparable to single-loop OLMo3.
- On S-size (~113M) models with 4,096-token prefill and 64 single-token decoding steps, U-MoLT with MoL-Hybrid-2 runs in 996.6 ms, matching non-looped OLMo3 at 1,000.6 ms.
- MoL-Hybrid decoding cuts fixed 2-loop latency by 32–50% on S-size MoLT-KV and U-MoLT for 4,096-token prompts and 64 decoding steps while preserving prediction quality.
---
## Figure 2: Model quality and inference efficiency
**Covers:** Figure 2 caption, panels (a)–(b)

> "Figure 2 Model quality and inference efficiency. (a) Validation perplexity across 10 domains on the left and downstream accuracy across 10 tasks on the right, comparing OLMo3 and U-MoLT at 700M dense and 3B MoE scales after 400B tokens. U-MoLT consistently outperforms OLMo3 at both scales. Each axis is linearly scaled between its observed extrema, labeled at the inner (worst) and outer (best) rings, so that outward indicates better performance. (b) Inference latency in milliseconds of S-size (∼113M) models for 4,096-token prefill and 64 single-token decoding steps. Using 1- and 2-loop parallel prefill followed by single-traversal MoL decoding, MoL-Hybrid-1 and MoL-Hybrid-2 reduce fixed 2-loop latency to a level comparable to single-loop OLMo3."

| Panel | Setup | Result stated in chunk |
|---|---|---|
| (a) Quality | OLMo3 vs U-MoLT, 700M dense and 3B MoE, 400B tokens; 10 perplexity domains + 10 downstream tasks | U-MoLT consistently outperforms OLMo3 at both scales |
| (b) Latency | S-size (~113M), 4,096-token prefill + 64 decoding steps | MoL-Hybrid-1 and MoL-Hybrid-2 reduce fixed 2-loop latency to single-loop OLMo3 level; U-MoLT MoL-Hybrid-2: 996.6 ms vs OLMo3 1,000.6 ms |

## 1 Introduction
**Covers:** Section 1 (pp. 2–3 in chunk)

Core mechanism question:

> "What should be passed as a Transformer loops?"

Standard answer and its bottleneck:

> "The standard answer is loop residual, which passes each loop's output directly into the next loop. This choice bottlenecks both expressivity and efficiency. Repeatedly compressing computation into a single residual stream causes information dilution across layers and loops, leading to representational degradation. Moreover, each token depends on its own preceding-loop output, forcing inference to run every loop sequentially."

Proposed answer:

> "Instead of relying solely on a residual stream, our answer is to pass computed keys and values (KV) as memory for selective reuse across depths and loops."

Architecture family:

> "We introduce Mixture-of-Loops Transformer (MoLT), whose Mixture-of-Loops Attention (MoLA) lets each layer jointly attend to KV from different depths and loops (Fig. 1)."

- Under loop residual, MoLT-R keeps the residual stream across loops; MoLA reads current-loop and preceding-loop local KV at the same token position, mitigating information dilution through selective reuse.
- The loop KV paradigm restarts each loop from embeddings; MoLT-KV jointly reads memory KV projected from the preceding loop's outputs at strictly earlier positions plus current-loop local KV at the current token.
- Loop forcing supervises every loop while training each feedback loop in parallel from preceding-loop memory KV rather than sequentially decoded prefixes.
- Because each loop restarts from embeddings and reads memory KV only from earlier positions, a token no longer depends on its own preceding-loop output, unlocking Mixture-of-Loops (MoL) decoding: each new token skips preceding loops and traverses the shared stack once, reading cached prefix memory KV plus current-loop local KV and appending new memory KV.
- MoL-Hybrid decoding pairs parallel fixed-loop prefill with MoL decoding for fast prompt processing.
- U-MoLT separates memory construction from prediction readout: a loop KV MoLT Encoder plus a cross-only MoLT Decoder that reads the normalized encoder output through independent per-layer decoder KV projections; the decoder stays outside the encoder loop, so U-MoLT skips decoder traversals at intermediate loops and non-final prompt positions without changing next-token prediction.

Contributions as listed in chunk:

> "• We address the expressivity–efficiency bottleneck of looped Transformers and propose a new family of model architectures, MoLT, spanning MoLT-R (loop residual), MoLT-KV (loop KV), and U-MoLT."
> "• We introduce loop-forcing training and MoL decoding. To our knowledge, MoL decoding is the first single-traversal scheme that runs looped Transformers beyond the training loop horizon."
> "• We provide extensive empirical evidence and comprehensive ablations showing that MoLT consistently outperforms non-looped baselines across scales and architectures."

## 2 Related Work (as present in this chunk)
**Covers:** Section 2 opening: looped Transformers, attention across depth, prefix feedback and loop forcing

- Looped Transformers share weights across depth back to Universal Transformers and ALBERT; recent work scales looped LMs across dense and MoE, varies loop depth via routing/elastic budgets, stabilizes deep unrolls, and adapts pretrained models into looped backbones — primarily carrying computation across loops through the residual state, whereas MoLT uses KV as memory.
- Attention across depth: DenseFormer aggregates earlier layer outputs with static weights; MoDA and Attention Residuals use input-dependent weights; MoDA jointly reads sequence KV and same-token depth KV within a single pass; MoLA unifies cross-loop KV reuse and same-token depth attention within one attention distribution.
- Prefix feedback lineage: Transformer-XL same-level recurrence; Staircase Attention and Feedback Transformer expose higher-level representations as memory; LCKV shares top-layer KV under strict-prefix mask; Recurrent Transformer attends to layer-output prefix KV alongside own-input KV.
- MoLT-KV's loop KV paradigm pairs strict-prefix memory KV projected per layer from the preceding loop's output with current-loop local KV at the current token; loop forcing supervises next-token prediction at every loop from the initial memory-building pass onward, yielding finite-prefix stabilization in token order without contraction assumptions or iterative root finding (Section B.1).
