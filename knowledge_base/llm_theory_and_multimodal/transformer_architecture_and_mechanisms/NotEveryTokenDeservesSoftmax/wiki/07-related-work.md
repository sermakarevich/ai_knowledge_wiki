[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 8 Related Work
**In one sentence:** Ark is positioned as learned per-entry, per-KV-group routing between an exact KV cache and a recurrent state, differing from prior retrieval-gap analyses, attention approximations/distillations, sparse attention, recurrent memories, fixed-ratio hybrids, and KV-cache eviction/reduction methods that fix heads/layers, discard tokens, or compress representations instead.
## Key points
- SSMs struggle with precise copying and associative recall, localized to a subset of attention heads performing a “gather-and-aggregate” operation concentrated on few context positions, and Ark learns where to allocate exact KV capacity so this behavior develops where useful rather than in preassigned heads.
- Part of the SSM recall gap is interference rather than capacity — writing each token to a few memory slots recovers constant-memory recall — but recall whose demand grows with context still exceeds any fixed-size state, motivating Ark's exact entries plus learned allocation.
- Prior attention linearization works across layers or heads — Hedgehog's learnable feature map, LoLCATs' attention transfer plus LoRA with sliding-window softmax, MOHAWK's multi-phase distillation, Mamba-in-the-Llama, and Retrieval-Aware Distillation keeping softmax fidelity only in gather-and-aggregate heads — while Ark makes the exact-or-compressed decision per key and KV group.
- Sparse attention restricts token pairs via fixed patterns (Longformer local windows plus global tokens), learned top-k selection (DSA), block summaries plus sliding window (NSA), or learned block selection (MoBA), whereas Ark decides at key-processing time and folds excluded keys into a recurrent state readable by later queries.
- Fixed-size recurrent models (Mamba, GLA, GDN) compress every token into the same bounded memory with content-dependent updates, while growing-memory variants use predetermined partitions — logarithmic Fenwick-tree buckets with _O_(_T_ log _T_) training complexity (Guo et al.) or fixed-size blocks with gated top-k aggregation (Behrouz et al.) — versus Ark's per-entry explicit-vs-recurrent choice.
- Layer-wise hybrids fix the attention-to-recurrence ratio (Jamba, Zamba, Samba, Nemotron-H, GLA hybrid baseline, Qwen3-Next with GDN) or run mechanisms in parallel with shared projections and scheduled switching (Hymba, Oryx), while Ark assigns each entry to exactly one memory so only retained entries enter the KV cache.
- KV-cache eviction (StreamingLLM recency/sinks, H2O accumulated mass, SnapKV observation-window scores, AdaKV adaptive head budgets, learned NAtS retention durations, DuoAttention full-vs-sink heads) retains post-training and discards evicted entries, whereas Ark learns allocation during training and compresses nonretained entries into a readable recurrent state; representation-level reductions (MQA, GQA, MLA, YOCO) are complementary because they change what is stored per entry, not which entries stay explicit.
---
## The Retrieval Problem of SSMs
A growing body of work identifies in-context retrieval as the key capability separating Transformers from recurrent alternatives. SSMs struggle with precise copying or associative recall, and Bick et al. localize this gap to a subset of heads performing a "gather-and-aggregate" operation — collecting information from specific positions and combining it for the output — with retrieval concentrated on a small set of context positions.

Raven shows part of this gap is interference rather than capacity: writing each token to a few memory slots recovers recall needing constant memory, but recall whose demand grows with context still exceeds any fixed-size state. Ark builds on this by keeping exact entries in a KV cache and learning where to allocate capacity across tokens and KV groups.

## Approximating Attention
Linear attention replaces the exponential kernel with factorizable _φ_(_q_)⊤ _φ_(_k_), enabling recurrence; random Fourier features approximate shift-invariant kernels, and Performer uses positive random features to approximate the softmax kernel.

Distillation variants convert pretrained softmax Transformers to linear surrogates: Hedgehog trains a learnable feature map to match softmax weights; LoLCATs matches softmax outputs then fine-tunes with LoRA while keeping sliding-window softmax for local context; MOHAWK progressively replaces softmax layers with recurrent ones; Mamba-in-the-Llama distills a hybrid Mamba model, applied also to reasoning models; Retrieval-Aware Distillation identifies gather-and-aggregate heads needing softmax fidelity and converts the rest. These linearize across layers or heads, sometimes keeping a fixed window or selected heads; Ark makes the exact-or-compressed decision per key and KV group.

## Sparse Attention
Longformer uses fixed local windows and global tokens; DeepSeek Sparse Attention learns an indexer selecting top-_k_ past tokens per query; NSA attends to compressed block summaries, selects blocks for token-level attention, and uses a sliding window for nearby tokens; MoBA learns to select blocks of past keys per query. In Ark, the cache decision is made when each key is processed, and excluded keys enter a recurrent state.

A related router line lets some tokens skip full attention at a layer so skipped tokens contribute no keys or values there; keys excluded from exact attention in Ark enter a recurrent state later queries can read.

## Recurrent Memory Models
Linear recurrent models such as Mamba, GLA, and GDN carry a fixed-size state with content-dependent updates, compressing every token into the same bounded memory.

Growing-memory variants relax this: Guo et al. replace linear-attention hidden state with logarithmically growing states via Fenwick-tree partitioning, achieving _O_(_T_ log _T_) training complexity, while Behrouz et al. segment into fixed-size blocks, cache each block's final state, and attend via gated aggregation to all or top-_k_ memories. Their units follow predetermined partitions — logarithmic buckets or fixed segments — though queries can content-select among memories; Ark decides per entry whether to store explicitly or fold into recurrent state.

## Recurrent and KV Memory Hybrids
Most layer-wise hybrids fix the ratio: Jamba, Zamba, Samba, and Nemotron-H interleave attention and recurrent layers; the GLA hybrid baseline instantiates this pattern with GLA; Qwen3-Next combines attention and GDN. Hymba runs attention and SSM heads in parallel within each layer. Oryx shares projections between attention and a linear mixer, updates both memories with every token, and switches output mixer on a fixed or inference-chosen schedule. These fix the mechanism per layer/head or update both; Ark learns to assign each entry to exactly one memory, so only retained entries enter the KV cache.

HAM is closest: a router caches selected tokens while recurrent state absorbs every token. Ark differs in three ways: routing is per KV group rather than shared across heads; retained entries do not also update the recurrent state; and the router is supervised by sampled full-softmax attention, with both memories combined under one normalization and one shared decay.

## KV-Cache Eviction
Eviction reduces inference memory by removing entries future queries cannot attend: StreamingLLM uses recency and attention sinks, H2O uses accumulated attention mass, SnapKV uses observation-window scores, AdaKV adapts retention budgets across heads. Unlike Ark, these choose retention after training and discard evicted entries. Learned policies include NAtS (how long to keep each token) and DuoAttention (which heads need every entry vs. first plus recent). Ark learns allocation during training and compresses nonretained entries into a recurrent state later queries can still read.

## KV-Cache Reduction
MQA and GQA share key/value projections across heads, MLA compresses keys and values into low-rank latent space, and YOCO reuses KV states across layers. These reduce or reuse the representation stored for many tokens and are complementary to Ark: they change the representation per entry, while Ark decides which entries remain explicit.

## Conclusion fragment present in chunk
The chunk also contains Section 9 Conclusion text: Ark replaces the hand-designed attention/recurrent split with a learned per-entry kernel choice where every layer uses the same block and a router keeps or folds each token and KV group. Reported claims in this fragment: competitive with strong hybrids at 400M–2B while storing less; at 2B, 45% fewer stored elements than 1:4 hybrids at 8K context and within one point of the best hybrid on zero-shot accuracy; at 10% retention and 64K context, 3.8× FlashAttention-4 and 1.8× GLA-hybrid decoding throughput; limitations are write-time-only routing, fixed shared retention budget with linear growth at roughly a tenth the full rate, and scalar decay versus GDN's richer delta rule on harder multi-key 8K tasks.

**Covers:** Section 8 Related Work (chunk file also contains Section 9 Conclusion fragment through fixed-budget/scalar-decay limitations)
