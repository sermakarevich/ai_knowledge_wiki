> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Not Every Token Deserves Softmax
**In one sentence:** Attention Routing Kernels (Ark) learn to route each token, in every layer and KV group, to either a KV cache read with the exponential (softmax) kernel or a fixed-size recurrent state read with the linear kernel, so exact recall concentrates in a small retained set while everything else is compressed.
## Key points
- Softmax attention uses an exponential kernel that does not factorize, so it must cache every token (memory grows linearly with length) and pay quadratic training cost; linear attention uses a factorizable linear kernel that compresses the past into a fixed-size recurrent state at the cost of limited exact recall.
- Ark replaces the coarse per-layer hybrid split with a learned per-token router: each token in each KV group of each layer goes to exactly one of two memories — KV cache (exponential kernel) or recurrent state (linear kernel) — and every query reads both memories.
- The router sees only the token's own representation before any future query arrives, so it must predict which entries will need exact recall; it is trained to preserve the full decayed softmax attention distribution while meeting a compression target.
- Because the router sets the allocation, Ark uses a single homogeneous block with no hand-tuned layer ratio, and KV-cache memory can vary across layers, KV groups, and inputs, concentrating where retrieval needs it.
- Training combines a linear-time recurrent pass with pairwise attention over retained keys only; inference carries a fixed-size recurrent state plus the retained KV-cache entries, so cost scales with the number of retained entries.
- Across 400M–2B parameters, Ark is competitive with Transformers and with GLA/GDN hybrids while storing about 90% less memory than Transformers (about a tenth) and 25–53% fewer elements than hybrids.
- The smaller memory speeds up long-context decoding: at 64K context the 2B model is 1.8× faster than a GLA hybrid and 3.8× faster than FlashAttention-4.
---
## Abstract
**Covers:** Abstract (p. 1)

Softmax and linear attention sit at opposite ends of a memory tradeoff because they compare tokens with different kernels:

- Exponential kernel (softmax): caches every token, growing memory linearly with length.
- Linear kernel (linear attention): factorizes so the past compresses into a fixed-size recurrent state, at the cost of limited recall.
- In both cases the kernel is fixed, so neither adapts computation or memory to the input.

Ark proposal from the abstract:

> "We introduce **Attention Routing Kernels (Ark)**, an architecture that chooses the kernel separately for each token, in every layer and KV group. A learned router sends each token to exactly one of two memories: tokens that need the exponential kernel stay in a KV cache, and the rest are folded into a fixed-size recurrent state. Every query reads both memories."

Cost governed by the routing split:

- Training: linear-time recurrent pass plus pairwise attention over retained keys.
- Inference: fixed-size recurrent state plus retained entries in the KV cache.

Headline claims:

- Competitive with Transformers and with hybrids that interleave softmax- and linear-attention layers across 400M–2B parameters, while storing about 90% and 25–53% less memory, respectively.
- At 64K, the 2B model is 1.8× faster than a GLA hybrid and 3.8× faster than FlashAttention-4.
- Code: https://github.com/goombalab/ark.

## 1 Introduction — why per-token, not per-layer
**Covers:** §1 Introduction (p. 1–2)

How models read the past is set by the similarity kernel:

- Transformers compare each query to every past key through an exponential (softmax) kernel; because this kernel does not factorize, they must cache the entire history and pay quadratic training cost.
- Linear-attention and state-space models (SSMs) use interactions that factorize, so the past folds into a fixed-size recurrent state that is cheap to carry but cannot recover any single token exactly.
- Hybrids interleave the two, but the split is coarse: each layer is fixed in advance as attention or recurrent, and every attention layer still caches every token, so memory still grows with sequence length.

Motivation for per-token routing:

> "Bick et al. [2025c] show that although retrieval depends on exact attention, it runs through only a handful of heads, and within those heads only a few tokens are recalled."

Therefore:

> "The capability that separates attention from recurrence is therefore concentrated in a few heads and, within them, a small set of tokens, rather than spread across whole layers as a per-layer split assumes. The choice between the KV cache and the recurrent state should thus be made per token, not per layer."

Ark routing rule (per token, per KV group, per layer):

- Keep in KV cache and read through the exponential kernel, **or** fold into recurrent state and read through the linear kernel (Figure 1).
- Every query reads both memories.
- Router sees only the token's own representation before any future query arrives; trained to preserve the full decayed softmax attention distribution while meeting a compression target.

![Figure 1: Ark routes each token to one of two memories](images/source-p1-1.png)

Figure caption (verbatim):

> "Figure 1: **Ark** **routes** **each** **token** **to** **one** **of** **two** **memories.** **(a)** The routed readout for five tokens with routing r = [1, 0, 1, 0, 0]: retained keys are scored with the exponential kernel (blue), compressed keys with the linear kernel (orange); decay and normalization are suppressed. **(b)** The same five tokens over time: the router rt retains a token in the KV cache R (blue) or compresses it into the recurrent state S (orange). Every output ot reads both memories."

Consequence of router-set allocation:

> "Because the router sets the allocation, Ark needs no hand-tuned layer ratio. Every layer is the same Ark block, and the amount of KV-cache memory can vary across layers, KV groups, and inputs. The router learns to retain the entries whose exact recall the linear kernel cannot provide, so KV-cache memory concentrates where retrieval needs it."

Restated cost scaling: exponential attention runs only over retained entries; decoding stores a fixed-size recurrent state plus those entries.

Validation headline (introduction version):

- Competitive with strong Gated Linear Attention (GLA) and Gated DeltaNet (GDN) hybrids while storing 25–53% fewer elements and decoding faster at long context: at 64K, the 2B model is 1.8× faster than a GLA hybrid and 3.8× faster than FlashAttention-4.

## Contributions
**Covers:** Contributions list (p. 2)

**Per-entry kernel routing (§3).** Ark block chooses the exponential or linear kernel separately for each token in each KV group of each layer. A single homogeneous block replaces hand-tuned layer ratios; KV-cache memory can vary across layers, KV groups, and inputs. Router is trained to distill the full decayed softmax distribution from a few sampled queries, with a per-sequence compression target pooled across layers and KV groups.

**Efficient computation (§4).** Once routing is fixed, the two branches run independently: exponential attention over packed retained entries, and a log-space chunkwise linear pass with retained entries masked out. Training and inference costs scale with the number of retained entries; decoding carries a fixed-size recurrent state plus those entries.

**Empirical validation (§5).** Across 400M–2B parameters, competitive with Transformers and hybrids on language modeling and recall, and outperforms training-free KV eviction at equal memory. Stores about a tenth of a Transformer's memory and 25–53% less than hybrids; at 64K context, 1.8× faster than a GLA hybrid and 3.8× faster than FlashAttention-4.

**Ablations and analysis (§6–§7).** Ablations identify how to design the linear branch to complement the exponential branch (query–key LoRA adapters, normalizations, feature maps, and convolutions). A single sampled query per sequence suffices to train the router, which recalls better than allocations that ignore content, even when they get up to 4.6× more KV memory. Analysis of the trained model shows Ark handles commonsense tasks with its recurrent state alone but retrieves through a few KV-cache entries: moving only the answer tokens to the recurrent state cuts the 400M model's mean recall accuracy about sixfold.
