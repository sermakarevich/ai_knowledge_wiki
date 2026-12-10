# Not Every Token Deserves Softmax

## Not Every Token Deserves Softmax

Aviv Bick [1] _[,]_ [3†] Arshia Afzal [2] Roger Waleffe [3] Aakash Lahoti [1]


**Abstract**


Softmax and linear attention sit at opposite ends of a memory tradeoff because they compare tokens with different kernels.

The former uses an exponential kernel and caches every token, growing memory linearly with length; the latter uses a

linear kernel, which factorizes so that the past compresses into a fixed-size recurrent state, at the cost of limited recall. In

both cases the kernel is fixed, so neither adapts computation or memory to the input. We introduce **Attention Routing**
**Kernels (Ark)**, an architecture that chooses the kernel separately for each token, in every layer and KV group. A learned

router sends each token to exactly one of two memories: tokens that need the exponential kernel stay in a KV cache,

and the rest are folded into a fixed-size recurrent state. Every query reads both memories. The routing split governs

cost: training combines a linear-time recurrent pass with pairwise attention over retained keys, while inference carries a

fixed-size recurrent state plus the retained entries in the KV cache. Across 400M–2B parameters, Ark is competitive with

Transformers and with hybrids that interleave softmax- and linear-attention layers, while storing about 90% and 25–53%

less memory, respectively. Ark’s smaller memory thus speeds up long-context decoding: at 64K, the 2B model is 1 _._ 8× faster
than a GLA hybrid and 3 _._ [8× faster than FlashAttention-4. Code is available at https://github.com/goombalab/ark.](https://github.com/goombalab/ark)





### **1 Introduction**


Autoregressive language models differ in how the current token reads past context, and that choice is set by the similarity

kernel. Transformers [Vaswani et al., 2023] compare each query to every past key through an exponential (softmax) kernel;

because this kernel does not factorize, they must cache the entire history and pay quadratic training cost. Linear-attention

and state-space models (SSMs) [Katharopoulos et al., 2020, Gu and Dao, 2024] use interactions that factorize, so the past

folds into a fixed-size recurrent state that is cheap to carry but cannot recover any single token exactly. Hybrids [Kimi

Team et al., 2025, Blakeman et al., 2025] interleave the two, but the split is coarse: each layer is fixed in advance as attention

or recurrent, and every attention layer still caches every token, so memory still grows with sequence length.


This coarseness is at odds with how Transformers actually retrieve. Bick et al. [2025c] show that although retrieval depends

on exact attention, it runs through only a handful of heads, and within those heads only a few tokens are recalled. The

capability that separates attention from recurrence is therefore concentrated in a few heads and, within them, a small set

of tokens, rather than spread across whole layers as a per-layer split assumes. The choice between the KV cache and the

recurrent state should thus be made per token, not per layer.


We introduce **Attention Routing Kernels (Ark)**, which replaces the per-layer split with a learned per-token router. For

each token and KV group in each layer, the router decides how future queries will read that token: either it is kept in the

KV cache and read through the exponential kernel, or it is folded into a recurrent state and read through the linear kernel

(Figure 1). Every query reads both memories. The router sees only the token’s own representation, before any future query

arrives, so it must predict which entries will need exact recall. We train it to preserve the full decayed softmax attention

distribution while meeting a compression target.


†This work was partly done during internship at NVIDIA.


1



![](../images/source-p1-1.png)

exp [�] _𝑞_ 1 [⊤]

exp [�] _𝑞_ 2 [⊤]

exp [�] _𝑞_ 3 [⊤]

exp [�] _𝑞_ 4 [⊤]

exp [�] _𝑞_ 5 [⊤]



���������




1 [⊤] _[𝑘]_ [1] - 0 0 0 0

2 [⊤] _[𝑘]_ [1] - _𝜙_ ( _𝑞_ 2)⊤ _𝜙_ ( _𝑘_ 2) 0 0 0

3 [⊤] _[𝑘]_ [1] - _𝜙_ ( _𝑞_ 3)⊤ _𝜙_ ( _𝑘_ 2) exp � _𝑞_ 3⊤ _[𝑘]_ [3] - 0 0

4 [⊤] _[𝑘]_ [1] - _𝜙_ ( _𝑞_ 4)⊤ _𝜙_ ( _𝑘_ 2) exp � _𝑞_ 4⊤ _[𝑘]_ [3] - _𝜙_ ( _𝑞_ 4)⊤ _𝜙_ ( _𝑘_ 4) 0



exp [�] _𝑞_ 2 [⊤] _[𝑘]_ [1] - _𝜙_ ( _𝑞_ 2)⊤ _𝜙_ ( _𝑘_ 2) 0 0 0 _𝑣_ 2 [⊤]

exp [�] _𝑞_ 3 [⊤] _[𝑘]_ [1] - _𝜙_ ( _𝑞_ 3)⊤ _𝜙_ ( _𝑘_ 2) exp � _𝑞_ 3⊤ _[𝑘]_ [3] - 0 0 - _𝑣_ 3 [⊤]

exp [�] _𝑞_ 4 [⊤] _[𝑘]_ [1] - _𝜙_ ( _𝑞_ 4)⊤ _𝜙_ ( _𝑘_ 2) exp � _𝑞_ 4⊤ _[𝑘]_ [3] - _𝜙_ ( _𝑞_ 4)⊤ _𝜙_ ( _𝑘_ 4) 0 _𝑣_ 4 [⊤]

�����������exp **������������������������������������������������������������������������������������������������** [�] _𝑞_ 5 [⊤] _[𝑘]_ [1] - _𝜙_ ( _𝑞_ 5)⊤ _𝜙_ ( _𝑘_ 2) exp � _𝑞_ 5⊤ _[𝑘]_ �� [3] - **������������������������������������������������������������������������������������������������** _𝜙_ ( _𝑞_ 5)⊤ _𝜙_ ( _𝑘_ 4) _𝜙_ ( _𝑞_ 5)⊤ _𝜙_ ( _𝑘_ 5)���������� ���������� _𝑣_ 5 [⊤] �����������
Full QKV















���������




_𝑣_ 1 [⊤]

_𝑣_ 2 [⊤]

_𝑣_ 3 [⊤]

_𝑣_ 4 [⊤]

_𝑣_ [⊤]




|𝑣1|𝑣2|
|---|---|
|_𝑘_1<br>|_𝑘_2|


|𝑣1|𝑣2|
|---|---|
|_𝑘_1<br>|_𝑘_2|


|𝑣1|𝑣2|
|---|---|
|_𝑘_1|_𝑘_2|





















5 [⊤] _[𝑘]_ [1] - _𝜙_ ( _𝑞_ 5)⊤ _𝜙_ ( _𝑘_ 2) exp � _𝑞_ 5⊤ _[𝑘]_ [3] - _𝜙_ ( _𝑞_ 5)⊤ _𝜙_ ( _𝑘_ 4) _𝜙_ ( _𝑞_ 5)⊤ _𝜙_ ( _𝑘_ 5)



���������






5







|Col1|Col2|
|---|---|
|_𝑜_1 = Read(_𝑆_1_,𝑞_1_,_ R1)|_𝑜_1 = Read(_𝑆_1_,𝑞_1_,_ R1)|
|_𝑣_1<br>_𝑘_1<br>KV cache (R)<br>_𝑆_1<br>State (_𝑆_)<br>_𝑟_1<br>Tokens|_𝑣_1<br>_𝑘_1<br>KV cache (R)<br>_𝑆_1<br>State (_𝑆_)<br>_𝑟_1<br>Tokens|


|Col1|Col2|
|---|---|
|_𝑜_2 = Read(_𝑆_2_,𝑞_2_,_ R2)|_𝑜_2 = Read(_𝑆_2_,𝑞_2_,_ R2)|
|_𝑣_1<br>_𝑘_1<br>KV cache (R)<br>_𝑆_2<br>State (_𝑆_)<br>_𝑟_2<br>are|_𝑣_1<br>_𝑘_1<br>KV cache (R)<br>_𝑆_2<br>State (_𝑆_)<br>_𝑟_2<br>are|


|Col1|Col2|
|---|---|
|_𝑜_3 = Read(_𝑆_3_,𝑞_3_,_ R3)|_𝑜_3 = Read(_𝑆_3_,𝑞_3_,_ R3)|
|_𝑣_1<br>_𝑘_1<br>_𝑣_2<br>_𝑘_2<br>KV cache (R)<br>_𝑆_3<br>State (_𝑆_)<br>_𝑟_3<br>cached|_𝑣_1<br>_𝑘_1<br>_𝑣_2<br>_𝑘_2<br>KV cache (R)<br>_𝑆_3<br>State (_𝑆_)<br>_𝑟_3<br>cached|


|Col1|Col2|
|---|---|
|_𝑜_4 = Read(_𝑆_4_,𝑞_4_,_ R4)|_𝑜_4 = Read(_𝑆_4_,𝑞_4_,_ R4)|
|_𝑣_1<br>_𝑘_1<br>_𝑣_2<br>_𝑘_2<br>KV cache (R)<br>_𝑆_4<br>State (_𝑆_)<br>_𝑟_4<br>or|_𝑣_1<br>_𝑘_1<br>_𝑣_2<br>_𝑘_2<br>KV cache (R)<br>_𝑆_4<br>State (_𝑆_)<br>_𝑟_4<br>or|


**(a)** Routed readout **(b)** Routing over time








|Col1|Col2|
|---|---|
|_𝑜_5 = Read(_𝑆_5_,𝑞_5_,_ R5)|_𝑜_5 = Read(_𝑆_5_,𝑞_5_,_ R5)|
|_𝑣_1<br>_𝑘_1<br>_𝑣_2<br>_𝑘_2<br>KV cache (R)<br>_𝑆_5<br>State (_𝑆_)<br>_𝑟_5<br>compressed|_𝑣_1<br>_𝑘_1<br>_𝑣_2<br>_𝑘_2<br>KV cache (R)<br>_𝑆_5<br>State (_𝑆_)<br>_𝑟_5<br>compressed|



Figure 1: **Ark** **routes** **each** **token** **to** **one** **of** **two** **memories.** **(a)** The routed readout for five tokens with routing
_𝑟_ = [1 _,_ 0 _,_ 1 _,_ 0 _,_ 0]: retained keys are scored with the exponential kernel (blue), compressed keys with the linear kernel
(orange); decay and normalization are suppressed. **(b)** The same five tokens over time: the router _𝑟𝑡_ retains a token in the
KV cache R (blue) or compresses it into the recurrent state _𝑆_ (orange). Every output _𝑜𝑡_ reads both memories.


Because the router sets the allocation, Ark needs no hand-tuned layer ratio. Every layer is the same Ark block, and the

amount of KV-cache memory can vary across layers, KV groups, and inputs. The router learns to retain the entries whose

exact recall the linear kernel cannot provide, so KV-cache memory concentrates where retrieval needs it. Training and

inference costs then scale with the number of retained entries: exponential attention runs only over them, and decoding

stores a fixed-size recurrent state plus those entries.


Across 400M–2B parameters, Ark is competitive with strong Gated Linear Attention (GLA) and Gated DeltaNet (GDN)

hybrids [Yang et al., 2023, 2024a] while storing 25–53% fewer elements and decoding faster at long context: at 64K, the 2B

model is 1 _._ 8× faster than a GLA hybrid and 3 _._ 8× faster than FlashAttention-4 [Zadouri et al., 2026]. These results support

learned per-entry allocation as a way to preserve the accuracy of Transformers and hybrids while reducing memory and

accelerating long-context decoding.


**Contributions.** We make the following contributions.


**Per-entry kernel routing (§3).** We introduce Ark, whose block chooses the exponential or linear kernel separately for

each token in each KV group of each layer. Because the router sets the allocation, a single homogeneous block replaces

hand-tuned layer ratios, and KV-cache memory can vary across layers, KV groups, and inputs. We train the router to distill

the full decayed softmax distribution from a few sampled queries, with a per-sequence compression target pooled across

layers and KV groups.


**Efficient computation (§4).** Once routing is fixed, the two branches run independently: exponential attention over

packed retained entries, and a log-space chunkwise linear pass with retained entries masked out. Training and inference

costs then scale with the number of retained entries, and decoding carries a fixed-size recurrent state plus those entries.


**Empirical validation (§5).** Across 400M–2B parameters, Ark is competitive with Transformers and hybrids on language

modeling and recall, and outperforms training-free KV eviction at equal memory. It stores about a tenth of a Transformer’s

memory and 25–53% less than hybrids, and thus decodes substantially faster: at 64K context, it is 1 _._ 8× faster than a GLA
hybrid and 3 _._ 8× faster than FlashAttention-4.


**Ablations and analysis (§6–§7).** Ablations identify how to design the linear branch to complement the exponential

branch (query–key LoRA adapters, normalizations, feature maps, and convolutions). They also show that a single sampled

query per sequence suffices to train the router, which recalls better than allocations that ignore content, even when they

get up to 4 _._ 6× more KV memory. Analysis of the trained model shows that Ark handles commonsense tasks with its

recurrent state alone but retrieves through a few entries in the KV cache: moving only the answer tokens to the recurrent

state cuts the 400M model’s mean recall accuracy about sixfold.


2
