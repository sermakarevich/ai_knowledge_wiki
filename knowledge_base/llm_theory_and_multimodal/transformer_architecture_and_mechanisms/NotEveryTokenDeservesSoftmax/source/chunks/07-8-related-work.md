# **8 Related Work**

### **8 Related Work**


**The Retrieval Problem of SSMs.** A growing body of work identifies in-context retrieval as the key capability separating

Transformers from recurrent alternatives [Bick et al., 2025c, Jelassi et al., 2024, Arora et al., 2023a, 2024]. SSMs struggle

with tasks requiring precise copying or associative recall from context, and Bick et al. [2025c] localize this gap to a subset

of attention heads that perform a “gather-and-aggregate” operation—collecting information from specific positions and

combining it for the output. Within these heads, retrieval is concentrated on a small set of context positions. Raven [Afzal

et al., 2026] shows that part of this gap is interference rather than capacity: writing each token to a few memory slots

recovers recall that needs constant memory, but recall whose demand grows with context still exceeds any fixed-size state.

Ark builds on these insights: it keeps exact entries in a KV cache and learns where to allocate this capacity across tokens

and KV groups, so gather-and-aggregate behavior can develop where useful rather than in preassigned heads.


**Approximating Attention.** A long line of work seeks to approximate softmax attention with sub-quadratic alternatives.
Linear attention [Katharopoulos et al., 2020] replaces the exponential kernel with a linear kernel _𝜙_ ( _𝑞_ ) [⊤] _𝜙_ ( _𝑘_ ) that factorizes,

enabling recurrent computation. Random Fourier features (RFF) approximate shift-invariant kernels [Rahimi and Recht,

2007]; Performer [Choromanski et al., 2021] uses positive random features to approximate the softmax attention kernel.


A complementary direction distills a pretrained softmax Transformer into a linear surrogate. Hedgehog [Zhang et al.,

2024] trains a learnable feature map to match softmax attention weights, LoLCATs [Zhang et al., 2025] first trains linear

attention to match softmax outputs (attention transfer) and then fine-tunes with LoRA, keeping sliding-window softmax for

local context, MOHAWK [Bick et al., 2025b,a] uses a multi-phase distillation pipeline that progressively replaces softmax

layers with recurrent ones, Mamba-in-the-Llama [Wang et al., 2024] distills a hybrid Mamba model, and both have been

applied to reasoning models [Paliotta et al., 2025]. Retrieval-Aware Distillation [Bick et al., 2026] identifies the specific

gather-and-aggregate heads that require softmax fidelity, distilling only those while converting the rest to linear. These

methods linearize attention across layers or heads, sometimes keeping softmax in a fixed window or in selected heads. Ark

makes the exact-or-compressed decision per key and KV group.


**Sparse Attention.** Sparse attention restricts full attention to selected token pairs. Longformer [Beltagy et al., 2020]

uses a fixed pattern of local windows and global tokens, whereas DeepSeek Sparse Attention (DSA) [DeepSeek-AI, 2025]

learns an indexer that selects the top- _𝑘_ past tokens for each query. NSA [Yuan et al., 2025] attends to compressed block

summaries, uses their scores to select blocks for token-level attention, and attends to nearby tokens through a sliding

window. MoBA [Lu et al., 2025] learns to select blocks of past keys for each query. In Ark, the cache decision is made when

each key is processed, and excluded keys enter a recurrent state.


Another line of work [Raposo et al., 2024, Jiang et al., 2024, Sharma et al., 2025] uses learned routers to let some tokens skip

full attention at a given layer; the skipped tokens contribute no keys or values to that layer’s attention. Keys excluded from

exact attention in Ark enter a recurrent state that later queries can read.


**Recurrent Memory Models.** Near the opposite extreme from full attention, a family of models compresses the entire

history into a recurrent state instead of caching individual tokens. Linear recurrent models such as Mamba [Gu and Dao,

2024, Dao and Gu, 2024, Lahoti et al., 2026], GLA [Yang et al., 2023], and GDN [Yang et al., 2024a] carry a _fixed-size_ state

with content-dependent updates, compressing every token into the same bounded memory.


19

A recent line relaxes the fixed-size constraint and lets the recurrent memory _grow_ : Guo et al. [2026] replace the hidden

state of linear attention with a logarithmically growing set of states organized via Fenwick tree partitioning, achieving

_𝑂_ ( _𝑇_ log _𝑇_ ) training complexity, while Behrouz et al. [2026] segment the sequence into fixed-size blocks, cache each block’s

final recurrent state, and allow queries to attend to all cached memories, or to a top- _𝑘_ subset, via gated aggregation. Their

memory units follow predetermined partitions—logarithmic buckets or fixed-size segments—although queries can select

among the resulting memories based on content. By comparison, Ark decides for each entry whether to store it explicitly

or fold it into recurrent state.


**Recurrent and KV Memory Hybrids.** Most layer-wise hybrids fix the attention-to-recurrence ratio: Jamba [Lieber

et al., 2024], Zamba [Glorioso et al., 2024], Samba [Ren et al., 2024], and Nemotron-H [NVIDIA, 2025] interleave attention

and recurrent layers. Our GLA hybrid baseline instantiates this pattern with GLA; Qwen3-Next combines attention and

GDN [Qwen Team, 2025]. Hymba [Dong et al., 2024] instead runs attention and SSM heads in parallel within each layer.

Oryx [Li et al., 2026] shares projections between attention and a linear mixer, updates both memories with every token,

and switches which mixer produces the output on a schedule fixed in training or chosen at inference. These designs fix the

memory mechanisms used by a layer or head, or update both memories; Ark learns to assign each entry to exactly one

memory, so only retained entries enter the KV cache.


HAM [Lufkin et al., 2026] is closest to Ark: a router caches selected tokens while a recurrent state absorbs every token.

Ark differs in three ways: routing is per KV group rather than shared across heads; retained entries do not also update the

recurrent state; and the router is supervised by sampled full-softmax attention, with both memories combined under one

normalization and one shared decay.


**KV-Cache Eviction.** KV-cache eviction reduces inference memory by removing past key–value entries; future queries

attend only to the entries that remain. StreamingLLM uses recency and attention sinks [Xiao et al., 2023], H2O uses

accumulated attention mass [Zhang et al., 2023], SnapKV uses observation-window scores [Li et al., 2024], and AdaKV

adapts retention budgets across heads [Feng et al., 2024]. Unlike Ark, these methods choose what to retain after training

and discard evicted entries. Another line of work uses learned eviction policies. NAtS [Deng and Lindauer, 2025] learns

how long to keep each token’s KV entry, while DuoAttention [Xiao et al., 2024] identifies which heads need every entry

and which can keep only the first and most recent entries. Ark learns the allocation during training and compresses

nonretained entries into a recurrent state that later queries can still read.


**KV-Cache Reduction.** Finally, a body of work shrinks the KV cache along dimensions orthogonal to token selection.

Multi-Query Attention (MQA; Shazeer, 2019) and Grouped-Query Attention (GQA; Ainslie et al., 2023) share key/value

projections across heads, Multi-head Latent Attention (MLA; DeepSeek-AI et al., 2024) compresses keys and values into a

low-rank latent space, and YOCO [Sun et al., 2024] reuses KV states across layers. These methods reduce or reuse the

representation stored for many tokens. These reductions are complementary to Ark: they change the representation stored

for each entry, while Ark decides which entries remain explicit.





### **9 Conclusion**


Ark replaces the hand-designed split between attention and recurrent layers with a learned, per-entry choice of kernel.

Every layer uses the same block; a router decides, for each token and KV group, whether the entry is kept in the KV cache

or folded into a recurrent state. Across 400M–2B parameters, Ark remains competitive with strong hybrids while storing

less. At 2B, it uses 45% fewer stored elements (recurrent state plus KV cache) than 1:4 hybrids at 8K context and stays

within one point of the best hybrid on zero-shot accuracy. In the controlled 2B runtime benchmark at 10% retention and

64K context, it achieves 3 _._ 8× the decoding throughput of FlashAttention-4 and 1 _._ 8× that of the GLA hybrid. Memory can

therefore be allocated at the level of individual entries, where the input needs it.


**Limitations and future directions.** Ark’s limitations follow from three design choices, each of which suggests an

extension. First, routing is decided once, at write time, before the queries that will need a token arrive; a token whose

importance only becomes apparent later can no longer be recalled exactly. Routing that can revisit earlier decisions, for


20

example by promoting entries back from the recurrent state, would remove this constraint. Second, the retention budget is

a fixed target shared by all inputs, so the KV cache still grows linearly, at roughly a tenth of the full rate; letting the budget

adapt to the input would spend memory only where retrieval demands it. Third, the linear branch uses a scalar decay,

and GDN hybrids, whose delta rule gives a richer state transition, remain strongest on the harder multi-key tasks at 8K

(Table 3); because routing is independent of the recurrence, the two can be combined.
