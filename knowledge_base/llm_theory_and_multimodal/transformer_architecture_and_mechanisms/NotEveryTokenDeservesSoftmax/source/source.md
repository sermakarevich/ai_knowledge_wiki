# Not Every Token Deserves Softmax
Source: https://arxiv.org/pdf/2612.06276
Kind: pdf
Fetched: 2026-12-10T16:36:25.981022+00:00
Tool: pdfparse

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

### **2 Background**

We review the two kernels that Ark routes between, the decay mechanism they share, and the cost of computing each.


**2.1** **Causal Attention**


Let _𝑋_ ∈ R _[𝑇]_ [×] _[𝑑]_ be a sequence of _𝑇_ token embeddings. Queries _𝑄_ ∈ R _[𝑇]_ [×] _[𝑑][𝑘]_, keys _𝐾_ ∈ R _[𝑇]_ [×] _[𝑑][𝑘]_, and values _𝑉_ ∈ R _[𝑇]_ [×] _[𝑑][𝑣]_ are

learned projections of _𝑋_, with _𝑞𝑡,𝑘𝑡, 𝑣𝑡_ denoting their _𝑡_ -th rows, written as column vectors. Causal attention computes the

output at position _𝑡_ as



_._ (1)




_𝑜𝑡_ =




- _𝑡_
_𝑗_ =1 [sim] [�] _[𝑞][𝑡][,𝑘]_ _[𝑗]_



_𝑡𝑗_ =1 [sim] [�] _[𝑞][𝑡][,𝑘]_ _[𝑗]_ - _𝑣_ _𝑗_

- _𝑡_ _𝑗_ =1 [sim][ �] _[𝑞][𝑡][,𝑘]_ _[𝑗]_



We assume throughout that similarity scores are non-negative and that the denominator is nonzero. The choice of kernel

sim (· _,_ ·) gives rise to two broad families:



1. **Softmax Attention [Vaswani et al., 2023].** Softmax Attention uses the strictly positive exponential dot-product

kernel





_,_



_._



sim


exp




 - _𝑞𝑡,𝑘_ _𝑗_ - := exp� _𝑞_ ~~√~~ _𝑡_ ⊤ _[𝑘]_ _[𝑗]_
_𝑑𝑘_



which gives




          - _𝐾_ 1: _𝑡𝑞𝑡_

_𝑜𝑡_ = _𝑉_ 1: [⊤] _𝑡_ [softmax] ~~√~~

_𝑑𝑘_



From here on, we absorb 1/ [√] _𝑑𝑘_ into the queries used by the exponential kernel and write simexp - _𝑞𝑡,𝑘_ _𝑗_ - = exp( _𝑞𝑡_ ⊤ _[𝑘]_ _[𝑗]_ [)][. To]

evaluate this sum at every step, softmax attention stores the keys and values of all past tokens in a **KV cache** . The cache

grows linearly with context length and dominates long-context inference memory.


2. **Linear Attention [Katharopoulos et al., 2020].** Linear attention avoids a growing KV cache by using a kernel that

factorizes through a feature map:



sim


lin




- _𝑞𝑡,𝑘_ _𝑗_ - := _𝜙_ ( _𝑞𝑡_ )⊤ _𝜙_ ( _𝑘_ _𝑗_ ) _,_



where _𝜙_ : R _[𝑑][𝑘]_ → R _[𝑑][𝑘]_ is an elementwise non-negative feature map. We call this the _linear kernel_, since it is an inner product
in feature space. In Ark, linear-kernel scores are likewise scaled by 1/ [√] _𝑑𝑘_ ; we absorb this factor into _𝜙_ ( _𝑞𝑡_ ). We use a

strictly positive map (or add a small positive constant) to keep the denominator nonzero. The normalized output is



_𝜙_ ( _𝑘_ _𝑗_ )� _𝑣_ _𝑗_ _𝑡_

= _[𝑆]_ [⊤]
_𝑗_ =1 _[𝜙]_ [(] _[𝑘]_ _[𝑗]_ [)] _𝜙_ (




_[𝑆]_ _𝑡_ _[𝜙]_ [(] _[𝑞][𝑡]_ [)]

_𝜙_ ( _𝑞𝑡_ ) [⊤] _𝑧𝑡_



_𝑜𝑡_ =




- _𝑡_
_𝑗_ =1



_𝑡𝑗_ =1  - _𝜙_ ( _𝑞𝑡_ )⊤ _𝜙_ ( _𝑘_ _𝑗_ )� _𝑣_ _𝑗_

_𝜙_ ( _𝑞𝑡_ ) [⊤] [�] _[𝑡]_ _[𝜙]_ [(] _[𝑘]_ _[𝑗]_ [)]



_,_ (2)



_𝑗_ =1 _[𝜙]_ [(] _[𝑘]_ _[𝑗]_ [)] _[𝑣]_ [⊤] _𝑗_



where _𝑆𝑡_ = _𝑗_

[�] _[𝑡]_




[⊤] _𝑗_ [∈] [R] _[𝑑][𝑘]_ [×] _[𝑑][𝑣]_ [and] _[ 𝑧][𝑡]_ [=][ �] _[𝑡]_ _𝑗_



where _𝑆𝑡_ = [�] _[𝑡]_ _𝑗_ =1 _[𝜙]_ [(] _[𝑘]_ _[𝑗]_ [)] _[𝑣]_ _𝑗_ [∈] [R] _[𝑑][𝑘]_ _[𝑑][𝑣]_ [and] _[ 𝑧][𝑡]_ [=][ �] _[𝑡]_ _𝑗_ =1 _[𝜙]_ [(] _[𝑘]_ _[𝑗]_ [)] [∈] [R] _[𝑑][𝑘]_ [are] **[ recurrent states]** [. We keep this normalized form; many]

recent linear-attention models drop the denominator _𝜙_ ( _𝑞𝑡_ ) [⊤] _𝑧𝑡_ [Yang et al., 2023, Dao and Gu, 2024]. Because the kernel

factorizes, the entire history is summarized by the fixed-size recurrent states _𝑆𝑡_ and _𝑧𝑡_, which are updated incrementally:
_𝑆𝑡_ = _𝑆𝑡_ −1 + _𝜙_ ( _𝑘𝑡_ ) _𝑣𝑡_ [⊤] [and] _[ 𝑧][𝑡]_ [=] _[ 𝑧][𝑡]_ [−][1][ +] _[𝜙]_ [(] _[𝑘][𝑡]_ [)][. This is the property softmax attention lacks: the exponential kernel has no exact]



_𝑆𝑡_ = _𝑆𝑡_ −1 + _𝜙_ ( _𝑘𝑡_ ) _𝑣𝑡_ [and] _[ 𝑧][𝑡]_ [=] _[ 𝑧][𝑡]_ [−][1][ +] _[𝜙]_ [(] _[𝑘][𝑡]_ [)][. This is the property softmax attention lacks: the exponential kernel has no exact]


finite-dimensional feature map over unrestricted real inputs, so it cannot be summarized this way; the resulting recall

limitations are discussed in Section 8.



**Heads and KV groups.** Both kernels run in parallel over _ℎ_ query heads. With grouped-query attention [Ainslie et al.,
2023], these heads share _ℎ_ kv ≤ _ℎ_ key–value heads: each _KV group_ holds one set of keys and values, which its _ℎ_ / _ℎ_ kv query

heads all read, and hence one KV cache (softmax attention), one recurrent state (linear attention), or, in Ark, one of each.

The equations in this section describe a single query head and its KV group, and memory is counted per KV group.


3

**Temporal** **Decay.** A causal mask restricts a query to past keys but does not encode their distance. Transformers

commonly encode position with RoPE [Su et al., 2021], which rotates queries and keys before their dot product. However,

RoPE does not combine cleanly with normalized linear attention: rotating the non-negative features _𝜙_ ( _𝑞_ ) _,𝜙_ ( _𝑘_ ) can produce

negative scores, so the denominator is no longer guaranteed positive. Temporal decay instead multiplies each similarity

score by a cumulative forget factor. Because it applies equally to both kernels, it gives the two branches of Ark one shared

positional mechanism (Section 3).


For forget gates _𝑓𝑢_ ∈(0 _,_ 1], decayed causal attention is



_,_ _𝑓𝑗_ : _𝑡_ =

- _𝑓𝑗_ : _𝑡_



_𝑓𝑢_ _._ (3)



_𝑜𝑡_ =




- _𝑡_
_𝑗_ =1 [sim] [�] _[𝑞][𝑡][,𝑘]_ _[𝑗]_



_𝑡𝑗_ =1 [sim] [�] _[𝑞][𝑡][,𝑘]_ _[𝑗]_  - _𝑓𝑗_ : _𝑡_ _𝑣_ _𝑗_

- _𝑡𝑗_ =1 [sim][ �] _[𝑞][𝑡][,𝑘]_ _[𝑗]_ - _𝑓𝑗_ : _𝑡_



_𝑡_



_𝑢_ = _𝑗_ +1



This product notation follows Dao and Gu [2024]; the empty product gives _𝑓𝑡_ : _𝑡_ = 1. With a constant gate, _𝑓𝑗_ : _𝑡_ depends only
on the distance _𝑡_ - _𝑗_ ; with varying gates, it depends on the intervening positions. The gates are data-dependent, computed

from each token. With the exponential kernel, Equation 3 is Forgetting Attention [Lin et al., 2025]; with the linear kernel, it

is linear attention with a scalar data-dependent gate, as in Mamba-2. For linear attention, this decay preserves the recurrent

form:

_𝑆𝑡_ = _𝑓𝑡𝑆𝑡_ −1 + _𝜙_ ( _𝑘𝑡_ ) _𝑣𝑡_ [⊤] _[,]_ _𝑧𝑡_ = _𝑓𝑡𝑧𝑡_ −1 + _𝜙_ ( _𝑘𝑡_ ) _,_


with _𝑆_ 0 = _𝑧_ 0 = 0.


**2.2** **Computing Causal Attention**


The two kernels also differ in how they are computed. Let _𝑇𝑞_ and _𝑇𝑘_ denote the numbers of query and key positions. In
standard self-attention _𝑇𝑞_ = _𝑇𝑘_ = _𝑇_, but we keep them separate because in Ark the exponential branch attends only to the

retained keys, so _𝑇𝑘_ can be much smaller than _𝑇_ .


**Softmax** **attention.** Computing the query–key scores and applying them to the values requires _𝑂_ [�] _𝑇𝑞𝑇𝑘_ ( _𝑑𝑘_ + _𝑑𝑣_ ) [�]


operations. This pairwise computation is highly parallelizable. A naive implementation additionally materializes an
_𝑂_ ( _𝑇𝑞𝑇𝑘_ ) attention matrix; tiled implementations avoid this matrix and use _𝑂_ [�] _𝑇𝑞_ ( _𝑑𝑘_ + _𝑑𝑣_ ) + _𝑇𝑘_ ( _𝑑𝑘_ + _𝑑𝑣_ ) [�] storage for queries,

keys, values, and outputs, up to hardware-dependent workspace [Dao et al., 2022]. During autoregressive decoding,

however, softmax attention keeps a KV cache of _𝑇𝑘_ keys and values, requiring _𝑂_ ( _𝑇𝑘_ ( _𝑑𝑘_ + _𝑑𝑣_ )) memory per KV group.


**Linear** **attention.** Evaluated naively, the recurrence is sequential, which limits parallelism in training and prefill.

Chunkwise algorithms [Yang et al., 2023, Dao and Gu, 2024] split the sequence into blocks of size _𝐶_, processing tokens within

a block in parallel and passing the recurrent state between blocks. For _𝑇𝑞_ = _𝑇𝑘_ = _𝑇_, this costs _𝑂_ ( _𝑇_ [ _𝐶_ ( _𝑑𝑘_ + _𝑑𝑣_ ) + _𝑑𝑘𝑑𝑣_ ])
operations, interpolating between the recurrent form ( _𝐶_ = 1) and the fully parallel form ( _𝐶_ = _𝑇_ ). At inference, only the
fixed-size recurrent states are kept, requiring _𝑂_ ( _𝑑𝑘𝑑𝑣_ + _𝑑𝑘_ ) memory.


Ark pays both costs, but on different sets: the chunkwise linear pass runs over all _𝑇_ tokens, while exponential attention

runs only over the _𝑇𝑘_ retained keys (Section 4).


4

### **3 Attention Routing Kernels (Ark)**

Softmax attention keeps every token in the KV cache; linear attention folds every token into a fixed-size recurrent state. In

both cases the kernel dictates the memory (Section 2.1), and the choice is applied uniformly to every token. Yet retrieval in

Transformers relies on a sparse, nonuniformly placed set of heads [Bick et al., 2025c, 2026], motivating KV-cache allocation

that can vary across layers and KV groups.


Ark chooses the kernel separately for each _entry_, meaning one token within one KV group of one layer. An entry assigned

to the exponential kernel stays in the KV cache; one assigned to the linear kernel is folded into the recurrent state. Both

kernels share the temporal decay of Section 2.1. We describe the routed output (§3.1), how the router is trained (§3.2), and

the full block (§3.3).


**3.1** **Token-Level Routing**


For clarity, we fix a layer, a query head, and its associated KV group, and suppress these indices. The routing decision is

shared by all query heads in the group. Let _𝑥_ 1 _, . . .,𝑥𝑇_ ∈X be the token representations. We formalize the kernel choice for
each entry with a learned _router 𝑟_ : X →{0 _,_ 1}: _𝑟_ ( _𝑥_ _𝑗_ ) = 1 selects simexp (· _,_ ·), and _𝑟_ ( _𝑥_ _𝑗_ ) = 0 selects simlin (· _,_ ·). Because _𝑟_

depends only on _𝑥_ _𝑗_, the decision is made when token _𝑗_ is written, before any future query is seen. This keeps routing

causal and lets decoding commit each entry to one memory immediately.


Define the _retained set 𝑅_ ( _𝑡_ ) = { _𝑗_ : _𝑟_ ( _𝑥_ _𝑗_ ) = 1 _,_ _𝑗_ ≤ _𝑡_ }. Splitting the decayed attention of Equation 3 by routing decision gives

the causal output at position _𝑡_ :



=

- _𝑓𝑗_ : _𝑡_




- _𝑞𝑡,𝑘_ _𝑗_ - _𝑓𝑗_ : _𝑡_ _𝑣_ _𝑗_ + - _𝑗_ ∈[ _𝑡_ ]\ _𝑅_ ( _𝑡_ ) [sim] lin




- _𝑗_ ∈ _𝑅_ ( _𝑡_ ) [sim] exp



∈ _𝑅_ ( _𝑡_ ) [sim] exp - _𝑞𝑡,𝑘_ _𝑗_ - _𝑓𝑗_ : _𝑡_ _𝑣_ _𝑗_ + - _𝑗_ ∈[ _𝑡_ ]\ _𝑅_ ( _𝑡_ ) [sim] lin - _𝑞𝑡,𝑘_ _𝑗_ - _𝑓𝑗_ : _𝑡_ _𝑣_ _𝑗_

- _𝑗_ ∈ _𝑅_ ( _𝑡_ ) [sim] exp - _𝑞𝑡,𝑘_ _𝑗_ - _𝑓𝑗_ : _𝑡_ + _𝑗_ ∈[ _𝑡_ ]\ _𝑅_ ( _𝑡_ ) [sim] lin - _𝑞𝑡,𝑘_ _𝑗_ - _𝑓𝑗_ : _𝑡_




- _𝑞𝑡,𝑘_ _𝑗_ - _𝑓𝑗_ : _𝑡_ + � _𝑗_ ∈[ _𝑡_ ]\ _𝑅_ ( _𝑡_ ) [sim] lin



_𝑜𝑡_ =




- _𝑡_
_𝑗_ =1 [sim] [�] _[𝑞][𝑡][,𝑘]_ _[𝑗]_



_𝑡𝑗_ =1 [sim] [�] _[𝑞][𝑡][,𝑘]_ _[𝑗]_  - _𝑓𝑗_ : _𝑡_ _𝑣_ _𝑗_

- _𝑡𝑗_ =1 [sim][ �] _[𝑞][𝑡][,𝑘]_ _[𝑗]_ - _𝑓𝑗_ : _𝑡_



_._ (4)

- _𝑞𝑡,𝑘_ _𝑗_ - _𝑓𝑗_ : _𝑡_



Both branches share the decay _𝑓𝑗_ : _𝑡_, so an entry’s positional weighting is the same whichever memory stores it; routing

changes how its content is compared. Substituting the two kernels from Section 2.1 (as in Figure 2) gives:



_𝑆_ [⊤]



_𝑗_ ∈ _𝑅_ ( _𝑡_ ) [exp][(] _[𝑞]_ _𝑡_ [⊤]



_𝑜𝑡_ =



_𝑡_ [⊤] _[𝜙]_ [(] _[𝑞][𝑡]_ [) +] [�]



_𝑡_ _[𝜙]_ [(] _[𝑞][𝑡]_ [) +] [�] _𝑗_ ∈ _𝑅_ ( _𝑡_ ) [exp][(] _[𝑞]_ _𝑡_ _[𝑘]_ _[𝑗]_ [)] _[ 𝑓][𝑗]_ [:] _[𝑡]_ _[𝑣]_ _[𝑗]_

_𝜙_ ( _𝑞𝑡_ ) [⊤] _𝑧𝑡_ + [�] _𝑗_ ∈ _𝑅_ ( _𝑡_ ) [exp][(] _[𝑞]_ _𝑡_ [⊤] _[𝑘]_ _[𝑗]_ [)] _[ 𝑓][𝑗]_ [:] _[𝑡]_



_𝑗_ ∈ _𝑅_ ( _𝑡_ ) [exp][(] _[𝑞]_ _𝑡_ [⊤]



_𝑡_ _[𝑘]_ _[𝑗]_ [)] _[ 𝑓][𝑗]_ [:] _[𝑡]_



_,_ (5)



where the linear branch is represented by recurrent states as in Equation 2, now accumulating only the entries assigned to

the linear kernel:

_𝑆𝑡_ = _𝑓𝑡𝑆𝑡_ −1 + (1 − _𝑟_ ( _𝑥𝑡_ )) _𝜙_ ( _𝑘𝑡_ ) _𝑣𝑡_ [⊤] _[,]_ _𝑧𝑡_ = _𝑓𝑡𝑧𝑡_ −1 + (1 − _𝑟_ ( _𝑥𝑡_ )) _𝜙_ ( _𝑘𝑡_ ) _._ (6)


The output thus combines a cheap recurrent part with an expressive pairwise part over the retained set _𝑅_ ( _𝑡_ ). The two parts
share one denominator, which is why the linear branch keeps the normalizer _𝜙_ ( _𝑞𝑡_ ) [⊤] _𝑧𝑡_ of Equation 2. Each KV group keeps

the recurrent states _𝑆𝑡,𝑧𝑡_ . For clarity, these equations use the same _𝑞,𝑘_ notation in both branches; the branch-specific
projections are described in §3.3. Figure 2 illustrates the resulting readout. Routing partitions the _columns_ of the score

matrix: once an entry is assigned a kernel, every later query associated with that KV group reads it through that kernel.


**3.2** **Router Training Objective**


Since the router must decide before future queries are seen, it needs a signal for which entries the linear kernel would

represent poorly. We obtain one by treating the full decayed softmax distribution as a teacher: an entry should stay in the

KV cache when scoring it with the linear kernel would make the routed distribution deviate noticeably from the teacher.


We parameterize the router separately for each layer _ℓ_ and KV group _𝑔_ as



_𝑟_ ˜ _ℓ𝑔_ ( _𝑥𝑡_ ) = _𝜎_ ( _𝑊𝑅_ [(] _[ℓ,𝑔]_ [)] _𝑥𝑡_ ) _,_ _𝑟ℓ𝑔_ ( _𝑥𝑡_ ) = 1� _𝑟_ ˜ _ℓ𝑔_ ( _𝑥𝑡_ ) _> 𝜏_




- _,_ (7)



where _𝑟_ ˜ _ℓ𝑔_ ∈(0 _,_ 1) is the router score, _𝑔_ ∈{1 _, . . .,ℎ_ kv} indexes the KV groups, _𝑊𝑅_ [(] _[ℓ,𝑔]_ [)] ∈ R [1][×] _[𝑑]_ is learned, and _𝜏_ ∈(0 _,_ 1) is the

routing threshold. Equality with _𝜏_ selects the linear kernel, so the compression indicator is 1[ _𝑟_ ˜ _ℓ𝑔_ ( _𝑥𝑡_ ) ≤ _𝜏_ ].


5

exp [�] _𝑞_ 1 [⊤]

exp [�] _𝑞_ 2 [⊤]

exp [�] _𝑞_ 3 [⊤]

exp [�] _𝑞_ 4 [⊤]

exp [�] _𝑞_ 5 [⊤]



exp [�] _𝑞_ 4 [⊤] _[𝑘]_ [1] - exp � _𝑞_ 4⊤ _[𝑘]_ [3] 


����������




0 0 0



����������




_𝑣_ 1 [⊤]

_𝑣_ 2 [⊤]

_𝑣_ 3 [⊤]

_𝑣_ 4 [⊤]


_𝑣_ [⊤]



exp [�] _𝑞_ 2 [⊤] _[𝑘]_ [1] - _𝜙_ ( _𝑞_ 2)⊤ _𝜙_ ( _𝑘_ 2) 0 0 0 _𝑣_ 2 [⊤]

exp [�] _𝑞_ 3 [⊤] _[𝑘]_ [1] - _𝜙_ ( _𝑞_ 3)⊤ _𝜙_ ( _𝑘_ 2) exp � _𝑞_ 3⊤ _[𝑘]_ [3] - 0 0 _𝑣_ 3 [⊤]

exp [�] _𝑞_ 4 [⊤] _[𝑘]_ [1] - _𝜙_ ( _𝑞_ 4)⊤ _𝜙_ ( _𝑘_ 2) exp � _𝑞_ 4⊤ _[𝑘]_ [3] - _𝜙_ ( _𝑞_ 4)⊤ _𝜙_ ( _𝑘_ 4) 0 _𝑣_ 4 [⊤]

����������exp [�] _𝑞_ 5 [⊤] _[𝑘]_ [1] - _𝜙_ ( _𝑞_ 5)⊤ _𝜙_ ( _𝑘_ 2) exp � _𝑞_ 5⊤ _[𝑘]_ [3] - _𝜙_ ( _𝑞_ 5)⊤ _𝜙_ ( _𝑘_ 4) _𝜙_ ( _𝑞_ 5)⊤ _𝜙_ ( _𝑘_ 5)���������� ���������� _𝑣_ 5 [⊤] ����������

- **�������������������������������������������������������������������������������������������������** **�������������������������������������������������������������������������������������������������** - - 
- �� Full QKV




 - **����������������������������������** **����������������������������������** 
 - �� Packed QKV



1 [⊤] _[𝑘]_ [1] - 0

2 [⊤] _[𝑘]_ [1] - 0



����������




1 [⊤] _[𝑘]_ [1] - 0 0 0 0

2 [⊤] _[𝑘]_ [1] - _𝜙_ ( _𝑞_ 2)⊤ _𝜙_ ( _𝑘_ 2) 0 0 0

3 [⊤] _[𝑘]_ [1] - _𝜙_ ( _𝑞_ 3)⊤ _𝜙_ ( _𝑘_ 2) exp � _𝑞_ 3⊤ _[𝑘]_ [3] - 0 0

4 [⊤] _[𝑘]_ [1] - _𝜙_ ( _𝑞_ 4)⊤ _𝜙_ ( _𝑘_ 2) exp � _𝑞_ 4⊤ _[𝑘]_ [3] - _𝜙_ ( _𝑞_ 4)⊤ _𝜙_ ( _𝑘_ 4) 0



5



�� _𝑣_

 


_𝑣_ 1 [⊤]


_𝑣_ [⊤]



����������




_𝜙_ ( _𝑞_ 2) [⊤] _𝜙_ ( _𝑘_ 2) 0 0


_𝜙_ ( _𝑞_ 3) [⊤] _𝜙_ ( _𝑘_ 2) 0 0


_𝜙_ ( _𝑞_ 4) [⊤] _𝜙_ ( _𝑘_ 2) _𝜙_ ( _𝑞_ 4) [⊤] _𝜙_ ( _𝑘_ 4) 0



_𝑣_ 2 [⊤]

_𝑣_ 4 [⊤]


_𝑣_ [⊤]



=



����������

 


exp [�] _𝑞_ 1 [⊤]

exp [�] _𝑞_ 2 [⊤]

exp [�] _𝑞_ 3 [⊤]



3 [⊤] _[𝑘]_ [1] - exp � _𝑞_ 3⊤ _[𝑘]_ [3] 


��




+



3



����




5 [⊤] _[𝑘]_ [1] - _𝜙_ ( _𝑞_ 5)⊤ _𝜙_ ( _𝑘_ 2) exp � _𝑞_ 5⊤ _[𝑘]_ [3] - _𝜙_ ( _𝑞_ 5)⊤ _𝜙_ ( _𝑘_ 4) _𝜙_ ( _𝑞_ 5)⊤ _𝜙_ ( _𝑘_ 5)



����������




����������




����




_𝜙_ ( _𝑞_ 5) [⊤] _𝜙_ ( _𝑘_ 2) _𝜙_ ( _𝑞_ 5) [⊤] _𝜙_ ( _𝑘_ 4) _𝜙_ ( _𝑞_ 5) [⊤] _𝜙_ ( _𝑘_ 5)



5



exp [�] _𝑞_ 4 [⊤]

exp [�] _𝑞_ 5 [⊤]



5 [⊤] _[𝑘]_ [1] - exp � _𝑞_ 5⊤ _[𝑘]_ [3] 



- **��������������������������������������������������������������** **��������������������������������������������������������������** 
- �� Recurrent QKV



Figure 2: **Conceptual** **routed** **value** **readout.** For one layer and KV group in a length-5 sequence with routing
_𝑟_ = [1 _,_ 0 _,_ 1 _,_ 0 _,_ 0], the left side shows the routed score–value readout. The equality splits entries by column: blue entries are

read from the KV cache through the exponential kernel, while orange entries are accumulated in the recurrent state and

read through the linear kernel. Decay and the shared normalization are suppressed.


The router must balance two goals: match the softmax distribution where the linear kernel would not, and meet a

per-sequence compression target. We encode these goals with


Lrouter = _𝜆_ approx Lapprox + _𝜆_ budget Lbudget _,_


where _𝜆_ approx is a fixed weight and _𝜆_ budget is an adaptive penalty weight updated online by Equation 9.


1. **Approximation loss.** The approximation loss teaches the router which entries the linear kernel approximates poorly.
Since the hard decision _𝑟_ in Equation 7 is not differentiable, we use the score _𝑟_ ˜ _𝑗_ := _𝑟_ ˜ _ℓ𝑔_ ( _𝑥_ _𝑗_ ) (indices suppressed). We form a

relaxed routed distribution by mixing the two branch-normalized distributions with weights _𝑟_ ˜ _𝑗_ and renormalizing:



_𝑡𝑗_ [exp] = simexp



_𝑃_ [exp]



simexp  - _𝑞𝑡,𝑘_ _𝑗_  - _𝑓𝑗_ : _𝑡_


- _𝑢_ ≤ _𝑡_ [sim] exp [(] _[𝑞]_ _𝑡_ _[,𝑘]_ _𝑢_ [)] _[ 𝑓]_ _𝑢_ : _𝑡_



_,_ _𝑃_ [lin]



_𝑡𝑗_ [lin] [=] simlin



simlin  - _𝑞𝑡,𝑘_ _𝑗_  - _𝑓𝑗_ : _𝑡_

- _𝑢_ ≤ _𝑡_ [sim] lin [(] _[𝑞]_ _𝑡_ _[,𝑘]_ _𝑢_ [)] _[ 𝑓]_ _𝑢_ : _𝑡_



_,_



_𝑟_ ˜ _𝑗_ _𝑃𝑡𝑗_ [exp]
_𝑃_ - _𝑡𝑗_ =



_𝑡𝑢_ [lin][]]



_𝑡𝑗_ + (1 − _𝑟_ ˜ _𝑗_ ) _𝑃𝑡𝑗_ [lin]



_𝑡𝑗_ _𝑡𝑗_

- _𝑢_ ≤ _𝑡_ [[] _[𝑟]_ [˜] _𝑢_ _[𝑃]_ _𝑡𝑢_ [exp] [+ (][1][ −] _[𝑟]_ [˜] _[𝑢]_ [)]



_._



_𝑡𝑢_ [+ (][1][ −] _[𝑟]_ [˜] _[𝑢]_ [)] _[𝑃]_ _𝑡𝑢_ [lin]



We compare _𝑃_ [�] _𝑡_ to the teacher _𝑃𝑡_ [exp], which uses the query scaling defined in Section 2.1. Averaging over all _𝑇_ query positions

would cost _𝑂_ ( _𝑇_ [2] ) per query head, so we instead sample a multiset Q of query positions uniformly with replacement in

each sequence and evaluate each sampled query against all its causal keys:




_,_ (8)



Lapprox = [1]

|Q|



∑︁


_𝑡_ ∈Q




_𝑃𝑡_ [exp] ∥ _𝑃_ [�] _𝑡_




_𝑃_ [exp]



KL



where the loss is averaged over batch elements, layers, and heads (omitted from notation). Because queries are sampled
uniformly, EQ [Lapprox] = _𝑇_ [1] - _𝑇𝑡_ =1 [KL][(] _[𝑃]_ _𝑡_ [exp] ∥ _𝑃_ [�] _𝑡_ ): the sampled loss is an unbiased estimate of the full average over query



uniformly, EQ [Lapprox] = _𝑇_ [1] - _𝑇𝑡_ =1 [KL][(] _[𝑃]_ _𝑡_ ∥ _𝑃_ [�] _𝑡_ ): the sampled loss is an unbiased estimate of the full average over query

positions. Sampling reduces the auxiliary pairwise work to _𝑂_ (|Q| _𝑇_ ) per query head; we use |Q| = 10, independent of

sequence length, and Table 10 shows that larger samples bring only mild gains.



_𝑇_




- _𝑇_
_𝑡_ =1 [KL][(] _[𝑃]_ _𝑡_ [exp]



The auxiliary loss updates only the router: its token representations, branch scores, and decay factors are detached,

so the backbone is trained solely by the language-modeling loss. Conversely, the router receives no gradient from the

language-modeling loss: the forward pass uses hard routing decisions, so the router is trained only by the approximation

and budget losses. Figure 3 illustrates this objective.



2. **Budget loss.** The relaxed approximation loss is minimized trivially by assigning every entry to the exponential kernel
( _𝑟_ ˜ _𝑗_ = 1 gives _𝑃_ [�] _𝑡_ = _𝑃𝑡_ [exp] ). We therefore add a one-sided penalty that enforces a minimum compression rate. Let _𝑐_ KV [∗] [be the]



_𝑡_ [exp] ). We therefore add a one-sided penalty that enforces a minimum compression rate. Let _𝑐_ [∗]



( _𝑟_ ˜ _𝑗_ 1 gives _𝑃_ [�] _𝑡_ _𝑃𝑡_ ). We therefore add a one-sided penalty that enforces a minimum compression rate. Let _𝑐_ KV [be the]

target fraction of entries kept in the KV cache, and _𝑐_ [∗]

lin [=][ 1][ −] _[𝑐]_ KV [∗] [the target fraction assigned to the linear kernel. For each]

sequence _𝑏_ in a batch of size _𝐵_, we measure the realized linear fraction over all of its entries U _𝑏_ = {( _ℓ,𝑔,𝑡_ )} (layer _ℓ_, KV

group _𝑔_, position _𝑡_ ), pooled together, and penalize any shortfall. In words, the target is for each sequence to send at least a
fraction _𝑐_ [∗]

[of its entries to the recurrent state, counted over all layers and KV groups at once:]




[∗]

lin [=][ 1][ −] _[𝑐]_ [∗]



lin [of its entries to the recurrent state, counted over all layers and KV groups at once:]



1
_𝑐_ ¯lin _,𝑏_ =
|U _𝑏_ |



∑︁


( _ℓ,𝑔,𝑡_ )∈U _𝑏_



_𝐵_
∑︁


_𝑏_ =1



1[ _𝑟_ ˜ _ℓ𝑔_ ( _𝑥𝑏𝑡_ ) ≤ _𝜏_ ] _,_ Lbudget = [1]

_𝐵_


6



max [�] _𝑐_ [∗]

lin [−] _[𝑐]_ [¯][lin] _[,𝑏][,]_ [ 0][�] [2] _[.]_



max [�] _𝑐_ [∗]

Softmax teacher _𝑃_ [exp] Routed attention _𝑃_ [�] (Ark)





![](../images/source-p7-1.png)

![](../images/source-p7-2.png)

route


keys


retained keys: read through the exponential kernel (blue)

all other keys: read through the linear kernel


sampled queries Q used in the KL loss



Recurrent state


KV cache


N RMSNorm


_𝜎_ Nonlinearity


Linear projection


Linear-branch

LoRA





keys


|Col1|Col2|
|---|---|
|LoRA<br>_𝜎_<br>_𝜎_<br>N<br>N<br>N<br>N<br>˜_𝑟_<br>_𝑓_<br>_𝑣_<br>_𝑞_<br>_𝑘_<br>˜_𝑞_<br>˜_𝑘_<br>Ark mixer<br>Readout<br>Memory update<br>N<br>×<br>_𝜎_|LoRA<br>_𝜎_<br>_𝜎_<br>N<br>N<br>N<br>N<br>˜_𝑟_<br>_𝑓_<br>_𝑣_<br>_𝑞_<br>_𝑘_<br>˜_𝑞_<br>˜_𝑘_<br>Ark mixer<br>Readout<br>Memory update<br>N<br>×<br>_𝜎_|
|||



Figure 3: **Router approximation loss.** The softmax teacher _𝑃_ [exp]

_**(left)**_ concentrates on a few keys. In the routed attention _𝑃_ _**(right)**_,

[�]

retained keys (red outlines) are read through the exponential kernel

and all other keys through the linear kernel. The router is trained

to retain the keys the linear kernel cannot represent, by minimizing
KL( _𝑃𝑡_ [exp] ∥ _𝑃_ [�] _𝑡_ ) on sampled queries Q (dashed rows).



Figure 4: **Ark mixer.** Each kernel has its own normalized queries and keys ( _𝑞,𝑘_ exponential; _𝑞,_ ˜ _𝑘_ [˜] linear,

with LoRA dashed). Retained entries are appended to

the KV cache (blue) and the rest update the recurrent

state (orange). Both are read under a shared normal
izer, then normalized, gated, and projected.



The forward pass uses the hard indicator; gradients flow through the smooth surrogate 1 − _𝑟_ ˜ via a straight-through
estimator [Bengio et al., 2013]. Trained with this penalty alone, the router compresses nearly every entry (Table 10, |Q| = 0);

the approximation loss is what keeps entries in the KV cache.


Two design choices shape this loss. First, pooling all of a sequence’s entries, rather than imposing a quota per layer or KV

group, sets only how much the sequence compresses, not where: the router can keep many entries in some layers and KV

groups and almost none in others. Second, the penalty is one-sided: beyond the floor, only the approximation loss keeps

entries in the KV cache.


The penalty weight _𝜆_ budget ≥ 0 is not fixed: it grows while the batch compresses too little on average and shrinks once it
compresses enough. Concretely, let _𝑐_ ¯lin = _𝐵_ [−][1][ �] _𝑏_ _[𝑐]_ [¯] lin _,𝑏_ [be the batch’s average linear fraction; after each step we update]



_𝜆_ budget ← clip [�] _𝜆_ budget + _𝜂_ - EMA




- _𝑐_ [∗]

lin [−] _[𝑐]_ [¯][lin]




- _,_ 0 _, 𝜆_ max




- _,_ (9)



where the shortfall _𝑐_ [∗]

lin [−] _[𝑐]_ [¯][lin][ is smoothed by an exponential moving average (EMA). The budget is thus a soft training-time]
constraint: individual sequences may miss the target, without a hard cache cap at inference.


**3.3** **Block Design**


Each layer pairs an Ark mixer (Figure 4) with a gated MLP [Shazeer, 2020]. The mixer (1) projects the input into values _𝑣_,

router scores _𝑟_ ˜ _𝑡_, decay gates _𝑓𝑡_, and per-branch queries and keys; (2) routes each entry (Section 3.1); (3) reads out both

memories under a shared normalizer; and (4) RMS-normalizes the output, applies a swish output gate [Yang et al., 2024a],

and projects it back to the model dimension. Equation (5) used the same _𝑞,𝑘_ in both branches, but they differ in two ways.


**Branch-specific query and key adapters.** The same queries and keys feed two substantially different operations: exact

retrieval over a few retained entries, and compression of all others into a fixed-size state. One set of projections is therefore

unlikely to serve both [Zhang et al., 2025]. We add low-rank adapters (QK LoRA) [Hu et al., 2022] to the shared projections

for the linear branch only, before normalization ( ˜ _𝑞,_ _𝑘_ [˜] in Figure 4); the exponential branch uses the base projections.


**Per-branch** **query–key** **normalization.** Each branch normalizes its own queries and keys with RMSNorm (QK
RMSNorm; Henry et al., 2020), keeping their scales comparable under the shared normalizer. Short convolutions reduce

recall here, so the block omits them; §6 ablates all three choices.


7

### **4 Efficient Computation of Ark**

This section presents the algorithms that compute Equation 5 efficiently and their costs; all are implemented as Triton

kernels [Tillet et al., 2019] in our code. Once routing is fixed, the two branches can run independently: the exponential

branch attends only over retained keys, and the linear branch runs a recurrence over the sequence with retained entries

masked out. The branches interact only through the shared denominator of Equation 5, so each branch returns a partial

result and a final step merges them.


Neither branch re-indexes time. The exponential branch stores each retained entry with its original position and computes

_𝑓𝑗_ : _𝑡_ from it, so the decay between a query and a retained key covers every token in between, including those sent to the

recurrent state. The linear branch likewise applies the forget gate at every position, including retained ones (Appendices C.1

and C.2). Splitting therefore introduces no approximation: together, the two branches compute Equation 4 exactly.


**4.1** **Exponential Branch: Packed Attention**


The exponential branch gathers retained entries into a contiguous buffer, so its pairwise attention work scales with | _𝑅_ |

rather than _𝑇_ . Packing uses one prefix scan over the routing mask per KV group and produces the packed keys and values

together with four pieces of metadata: (i) the original position _𝑝_ _𝑗_ of each retained entry; (ii) for each query position, the

number of retained keys at or before it, which gives its causal frontier; (iii) the number of retained keys in the group, used
to mask padding; and (iv) the cumulative log-forget gate _𝐿_ ( _𝑝_ _𝑗_ ), where _𝐿_ ( _𝑡_ ) = [�] _𝑢_ ≤ _𝑡_ [log] _[ 𝑓]_ _𝑢_ [, at each retained position, used]

for decay.


The packed-attention Triton kernel then runs over the packed buffer. Following FoX [Lin et al., 2025], it adds decay as

a logit offset _𝐿_ ( _𝑡_ ) − _𝐿_ ( _𝑝_ _𝑗_ ) = log _𝑓𝑝_ _𝑗_ : _𝑡_ using the stored _𝐿_ ( _𝑝_ _𝑗_ ), so gaps between retained keys cost nothing extra. Because

packed keys are sorted by position, tiles entirely in the future are skipped, interior tiles are fully causal and need no per-pair

comparison, and only boundary tiles need causal masking (Figure 5). Query heads in a KV group reuse the packed data and

metadata, and online softmax [Milakov and Gimelshein, 2018, Dao et al., 2022] accumulates in FP32 (Algorithms 1 and 2).


**4.2** **Linear Branch: Log-Space Chunkwise Recurrence**


The linear branch takes a different approach. With the default target _𝑐_ [∗]

lin [=][ 0] _[.]_ [9 (§][5][), about 90% of entries are assigned to it,]
so packing would save little work while requiring the same metadata for nearly every entry. Instead, we run a chunked

recurrence over the entire sequence with no metadata, masking retained entries ( _𝑟_ _𝑗_ = 1, with _𝑟_ _𝑗_ := _𝑟_ ( _𝑥_ _𝑗_ )) by suppressing



route


0


1


2


3


4


5


6


7


8


9


10


11



**Causal grid before packing**


0 1 2 3 4 5 6 7 8 9 10 11


key position _𝑗_



pack

retained keys


KV cache


recurrent


future



**Position-aware packed tiles**


retained keys enter the packed KV cache


_𝑝𝑗_ = 0 2 10


0


2



3


4


5


6


7


8


9


10


11





causality


follows
_𝑝_ _𝑗_ ≤ _𝑡_,
not _𝑗_ ≤ _𝑡_


|Col1|Col2|Col3|
|---|---|---|
|||~~×~~|
||||
||||
||||
|||~~×~~|
||||
||||
||||
||||
||||
||||



![](../images/source-p8-1.png)

packed key positions _𝑝_ _𝑗_


Figure 5: **Causal attention before and after KV packing.** ( _**Left**_ ) The router retains keys 0, 2, and 10 and folds the others
into the recurrent state. ( _**Right**_ ) Packing moves the retained keys into three KV slots while preserving their absolute
positions _𝑝_ _𝑗_ . A packed key is causal when _𝑝_ _𝑗_ ≤ _𝑡_ ; sorted position stamps let future-only tiles be skipped.


8

their key contributions inside the Triton kernels while keeping their forget gates: _𝜙_ ( _𝑘_ _𝑗_ ) = (1 − _𝑟_ _𝑗_ ) _𝜙_ ( _𝑘_ _𝑗_ ). In log space, this

[�]
mask is applied as




     log _𝜙_ ( _𝑘_ _𝑗_ ) _𝑑,_ _𝑟_ _𝑗_ = 0 _,_

log _𝜙_ ( _𝑘_ _𝑗_ ) _𝑑_ =

[�] −∞ _,_ _𝑟_ _𝑗_ = 1 _._



The masked log contributions therefore produce zero weights after exponentiation ( _𝑒_ [−∞] = 0). Queries and forget gates

remain on the full timeline.


Separate recurrences for the numerator _𝑆_ and denominator _𝑧_ can be numerically unstable, so we store per feature _𝑑_ the

normalized value mean _𝑉_ [¯] _𝑑_ = _𝑆𝑑_ / _𝑧𝑑_ and log-mass log _𝑧𝑑_, updating masses in log space. Prefill has three stages (Figure 6).


**1. Local attention and chunk summaries.** Let C _𝑐_ denote the token positions in chunk _𝑐_ . Each chunk independently

computes causal log-scores




+ Δ _𝑗_ → _𝑡,_ _𝑡, 𝑗_ ∈C _𝑐,_ _𝑗_ ≤ _𝑡,_



_𝐴𝑡𝑗_ = logsumexp _𝑑_




log _𝜙_ ( _𝑞𝑡_ ) _𝑑_ + log _𝜙_ [�] ( _𝑘_ _𝑗_ ) _𝑑_



where _𝜙_ [�] ( _𝑘_ _𝑗_ ) equals _𝜙_ ( _𝑘_ _𝑗_ ) for entries assigned to the linear kernel and zero otherwise, and Δ _𝑢_ → _𝑣_ = [�] _𝑡_ _[𝑣]_ = _𝑢_ +1 [log] _[ 𝑓][𝑡]_ [includes]

forgetting at every intervening position.



The chunk also summarizes its keys and values at its final position: for each feature, max-shifted key weights give a
weighted value mean _𝑉_ [¯] _𝑐,𝑑_ and a log-mass log _𝑧𝑐,𝑑_ [loc][.]


**2. State scan.** The scan first decays the incoming state by adding the chunk’s log-decay to its log-mass:



log _𝑧_ [prev]




[acc]

_𝑐_ −1 _,𝑑_ [+][ Δ][(] _[𝑐]_ [−][1][)] _[𝐶]_ [→][min][(] _[𝑐𝐶,𝑇]_ [)] _[.]_



_𝑐,𝑑_ = log _𝑧𝑐_ [acc] 


It then merges the decayed incoming state with the local summary:




_,_



log _𝑧_ [acc]

_𝑐,𝑑_ [=][ logaddexp]




log _𝑧_ [prev]



_𝑐,𝑑_ _[,]_ [ log] _[𝑧]_ _𝑐,𝑑_ [loc]



_𝑐,𝑑_




- _𝑉_ ¯ [acc]

_𝑐_ −1 _,𝑑_ [+][ exp]




- _𝑉_ ¯ [acc]




 log _𝑧_ [loc]




[loc]

_𝑐,𝑑_ [−] [log] _[𝑧]_ _𝑐,𝑑_ [acc]



_𝑉_ ¯ [acc]

_𝑐,𝑑_ [=][ exp]




log _𝑧_ [prev]



_𝑐,𝑑_ [−] [log] _[𝑧]_ _𝑐,𝑑_ [acc]



_𝑐,𝑑_



_𝑐,𝑑_




- _𝑉_ ¯ _𝑐,𝑑_ _._



State propagation therefore combines log-masses and normalized means rather than raw weighted sums. The scan is

sequential across chunks and parallel across state entries.



**3. Query readout.** Each query combines the preceding boundary state, decayed to its position, with causal keys in its

own chunk. Query features weight the boundary state’s per-feature masses and means, yielding a boundary log-mass
log _𝑍𝑡_ [prev] and normalized value _𝑉_ [¯] _𝑡_ [prev] . The boundary history then acts as one query-dependent weighted entry alongside


the local keys:



log _𝑍𝑡_ = logsumexp log _𝑍𝑡_ [prev] _,_ { _𝐴𝑡𝑗_ } _𝑗_ ∈C _𝑐, 𝑗_ ≤ _𝑡_

[�]




- _,_



_𝑜𝑡_ = exp log _𝑍𝑡_ [prev] - log _𝑍𝑡_

[�]



_𝑜𝑡_ = exp log _𝑍𝑡_ [prev]

[�]




 - _𝑉_ ¯ _𝑡_ prev +



∑︁

exp _𝐴𝑡𝑗_   - log _𝑍𝑡_

[�]

_𝑗_ ∈C _𝑐_

_𝑗_ ≤ _𝑡_




- _𝑣_ _𝑗_ _._



The Triton kernel evaluates these contributions under a common scale and normalizes once, in parallel across queries and

chunks.


Appendix C provides the full summary and boundary readout equations and reset and empty-state handling.


**4.3** **Merging the Branches**



Each branch returns, for query _𝑡_, a normalized output and its log-mass (the log of that branch’s denominator in Equation 5):
( _𝑜𝑡_ [lin] _[,]_ [ log] _[𝑍]_ _𝑡_ [lin][)][ and][ (] _[𝑜]_ _𝑡_ [exp] _,_ log _𝑍𝑡_ [exp] ), where _𝑍𝑡_ [lin] = _𝜙_ ( _𝑞𝑡_ ) [⊤] _𝑧𝑡_ and _𝑍𝑡_ [exp] = [�] _𝑗_ ∈ _𝑅_ ( _𝑡_ ) [exp][(] _[𝑞]_ _𝑡_ [⊤] _[𝑘]_ _[𝑗]_ [)] _[ 𝑓][𝑗]_ [:] _[𝑡]_ [. We keep this form rather than]

the raw numerator and denominator because exponential scores and decay accumulated over long contexts can overflow or



_𝑗_ ∈ _𝑅_ ( _𝑡_ ) [exp][(] _[𝑞]_ _𝑡_ [⊤]



_𝑡_ [lin][)][ and][ (] _[𝑜]_ _𝑡_ [exp]



_𝑡_ ), where _𝑍𝑡_ [lin]



_𝑡_ [lin] = _𝜙_ ( _𝑞𝑡_ ) [⊤] _𝑧𝑡_ and _𝑍𝑡_ [exp]



_𝑡_ =

[�]



_𝑡_ [lin] _[,]_ [ log] _[𝑍]_ _𝑡_ [lin]



_𝑡_ [exp] _,_ log _𝑍𝑡_ [exp]



9

**Chunk 2**


log score _𝐴𝑡𝑗_ s ( _𝑉,_ [¯] log _𝑧_ [loc] )



**Chunk 3**


log score _𝐴𝑡𝑗_ s ( _𝑉,_ [¯] log _𝑧_ [loc] )



**Chunk 1**


log score _𝐴𝑡𝑗_ s ( _𝑉,_ [¯] log _𝑧_ [loc] )


|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|
|---|---|---|---|---|---|---|---|---|---|---|---|
|||||||||||||
|||||||||||||
|||||||||||||
|||||||||||||
|||||||||||||
|||||||~~2~~||||||
|||||||||||||
|||||||||||||
|||||||||||||
|||||||||||||
|||||||||||||



![](../images/source-p10-1.png)

( _𝑜𝑡_ _,_ log _𝑍𝑡_ ) _𝑡_ ∈C1





**Chunks**


keys









state





**1.** **Local**
**computation**

**(parallel)**


**2.** **State** **scan**


**3.** **Readout**
**(parallel)**



( _𝑜𝑡_ _,_ log _𝑍𝑡_ ) _𝑡_ ∈C2







( _𝑜𝑡_ _,_ log _𝑍𝑡_ ) _𝑡_ ∈C3



Figure 6: **Log-space chunkwise attention.** Chunks compute local log-scores _𝐴𝑡𝑗_ = log [�] _𝜙_ ( _𝑞𝑡_ ) [⊤] _𝜙_ ( _𝑘_ _𝑗_ ) [�] + Δ _𝑗_ → _𝑡_ and KV
contributions in parallel, applying causal and routing masks. Local KV contributions are ( _𝑉_ [¯] _𝑐,_ log _𝑧𝑐_ [loc][)][. The scan applies]

decay and logaddexp to the masses and mixes means with normalized weights, producing ( _𝑉_ [¯] _𝑐_ [acc] _,_ log _𝑧𝑐_ [acc][)][. Readout jointly]


normalizes local and incoming-state contributions by logsumexp. Interaction map adapted from GLA [Yang et al., 2023].



_𝑐_ [acc] _,_ log _𝑧𝑐_ [acc]



underflow when summed directly. As in online softmax, each branch tracks its scale in log space. We weight each output

by its branch’s share of the total mass:



_𝑡_ [lin] + _𝑤𝑡_ [exp]



_𝑡_



_𝑡_ _._




- _𝑤𝑡_ lin _[,𝑤]_ _𝑡_ [exp]




       
- = softmax log _𝑍_ [lin]



_𝑡_ [lin] _[,]_ [ log] _[𝑍]_ _𝑡_ [exp]



_𝑡_ [exp] _𝑜𝑡_ [exp] _._




_,_ _𝑜𝑡_ = _𝑤_ [lin]



_𝑡_ [lin] _[𝑜]_ _𝑡_ [lin]



This equals Equation 5, the sum of the two numerators divided by the combined denominator, computed without forming

either raw sum. A branch with no keys has log-mass −∞ and receives zero weight.


**4.4** **Decoding**


At decode time, the block applies the routing threshold from Equation 7 to each new token. For a fixed layer and KV group,

write _𝑟𝑡_ := _𝑟_ ( _𝑥𝑡_ ). An entry with _𝑟𝑡_ = 0 updates the recurrent state; an entry with _𝑟𝑡_ = 1 appends its key, value, original
position, and cumulative log-forget value _𝐿_ ( _𝑡_ ) to the KV cache. Every query reads both the recurrent state and the KV

cache. The packed-attention Triton kernel uses the stored positions for causality and the stored log-forget values for decay.


The unnormalized linear state follows Equation 6. When _𝑟𝑡_ = 1, the current key is inserted only into the KV cache, while
the existing recurrent state still decays: _𝑆𝑡_ = _𝑓𝑡𝑆𝑡_ −1 and _𝑧𝑡_ = _𝑓𝑡𝑧𝑡_ −1. For _𝑓𝑡_ _>_ 0 and a feature with positive mass, this

common factor cancels in the stored mean:



_𝑉_ ¯ _𝑡,𝑑_ = _[𝑆][𝑡,𝑑]_

_𝑧𝑡,𝑑_



= _[𝑓][𝑡][𝑆][𝑡]_ [−][1] _[,𝑑]_

_𝑓𝑡𝑧𝑡_ −1 _,𝑑_



= _𝑉_ [¯] _𝑡_ −1 _,𝑑,_ log _𝑧𝑡,𝑑_ = log _𝑧𝑡_ −1 _,𝑑_ + log _𝑓𝑡_ _._



Changing the log-mass alone therefore represents decay of both the numerator and denominator.


This cancellation makes retained steps cheap: when _𝑟𝑡_ = 1 and _𝑓𝑡_ _>_ 0, the decode kernel writes only the _𝑑𝑘_ log-masses and
skips the _𝑑𝑘_ × _𝑑𝑣_ mean-matrix store. The state is updated once per KV group and shared across its query heads, and the

two readouts are merged as in §4.3.


**4.5** **Cost and Memory**


Training and prefill are typically compute-bound, whereas decoding is often limited by memory bandwidth. We therefore

analyze arithmetic work for these, and persistent storage and memory accesses for decoding.


10

**Prefill** **and** **training** **work.** Counting attention work only (no projections or router supervision; batch and heads
suppressed), a length- _𝑇_ sequence with chunk size _𝐶_ ≤ _𝑇_ costs


_𝑂_ ( _𝑇𝑑𝑘𝑑𝑣_ + _𝑇𝐶_ ( _𝑑𝑘_ + _𝑑𝑣_ ) + _𝑇_ | _𝑅_ ( _𝑇_ )|( _𝑑𝑘_ + _𝑑𝑣_ )) _._


The terms are the linear path’s chunk summaries and boundary reads, its within-chunk contractions, and exponential

attention over the retained keys; the cross-chunk scan adds only _𝑂_ (⌈ _𝑇_ / _𝐶_ ⌉ _𝑑𝑘𝑑𝑣_ ). The only quadratic term thus scales with
_𝑇_ | _𝑅_ ( _𝑇_ )| rather than _𝑇_ [2] : at the default ≈ 10% retention, exponential attention does about a tenth of the pairwise work of


full attention. The backward pass has the same asymptotic order.


**Decode memory accesses.** After decode step _𝑗_, Ark stores _𝑂_ ( _𝑑𝑘𝑑𝑣_ + _𝑑𝑘_ + ( _𝑑𝑘_ + _𝑑𝑣_ ) [�] _𝑖_ ≤ _𝑃_ + _𝑗_ _[𝑟]_ _𝑖_ [)] [elements per request,]

layer, and KV group: a fixed-size recurrent state plus the retained entries, where _𝑃_ is the prompt length. This excludes

transient storage, such as prefill’s chunk summaries and boundary states, and training activations.


Each decode step reads the recurrent state, writes its mean matrix only when the new entry is assigned to the linear kernel,

updates the log-masses, and reads every retained KV entry; full attention instead reads all _𝑃_ + _𝑗_ entries. If each entry

is retained with probability _𝜌_ and _𝐺_ tokens are generated, the expected logical scalar accesses per step, averaged over

generation, are (2 − _𝜌_ ) _𝑑𝑘𝑑𝑣_ + 2 _𝑑𝑘_ + _𝜌_ ( _𝑑𝑘_ + _𝑑𝑣_ ) _𝑇_ [¯] for Ark versus ( _𝑑𝑘_ + _𝑑𝑣_ ) _𝑇_ [¯], with _𝑇_ [¯] = _𝑃_ + ( _𝐺_ + 1)/2 (Appendix C.7). This

idealized count excludes reset writes, metadata, new KV writes, model weights, workspace traffic, and cache effects. For

_𝜌_ _<_ 1, Ark therefore uses fewer logical accesses than full attention once


_𝑇_ ¯ _>_ [(][2][ −] _[𝜌]_ [)] _[𝑑][𝑘][𝑑][𝑣]_ [+][ 2] _[𝑑][𝑘]_

(1 − _𝜌_ )( _𝑑𝑘_ + _𝑑𝑣_ ) _[,]_


about 136 tokens for _𝑑𝑘_ = _𝑑𝑣_ = 128 (the 2B models of §5.2) and _𝜌_ = 0 _._ 1.


11

### **5 Empirical Validation**

Ark stores a fraction of entries in the KV cache, so the central question is whether this saving costs quality, and whether it

speeds up inference. We show that Ark is competitive with Transformers and hybrids on recall and language modeling and

outperforms KV eviction at equal memory (§5.1), and that its smaller footprint makes it faster at long context (§5.2).


**Setup.** All models are trained from scratch on SlimPajama [Soboleva et al., 2023]: ∼400M and ∼800M models (24 layers)
on 15B and 32B tokens, following the recipe of Yang et al. [2024b], and ∼2B models (28 layers) on 200B tokens (Appendix A).

Hybrid baselines use 1:4 and 1:6 attention-to-recurrent ratios, within the range of the latest hybrids [Kimi Team et al.,

2025, Yang et al., 2025], and we report each model’s memory rather than equalizing it. Unless noted, Ark uses the same
grouped-query layout as the Transformer at each scale and targets 10% KV retention ( _𝑐_ [∗]

KV [=][ 0] _[.]_ [1). Ark also uses the] _[ simplest]_
_decay among the compared models_ : a single scalar data-dependent gate, whereas GLA uses a per-channel decay and GDN a

delta-rule update. Since decay also encodes position (§2.1), Ark competes with less memory and a simpler decay.


**Table conventions.** Scores are accuracy (%), with _contains_ matching for extraction, QA, and retrieval; memory columns

count millions of stored elements (recurrent state plus KV cache) at 8K context (Appendix A.4). Bold and underlining mark

the best and second-best values per column.


**5.1** **Quality–Memory Trade-off**


**Recall across scales (Table 1).** Ark is competitive with the 1:6 hybrids on recall while storing 25–42% fewer elements.

Its main gap is on the hardest needles at long context, where GDN 1:6 leads. We hypothesize that this gap stems from

GDN’s richer decay rather than from Ark’s memory budget, and that pairing routing with richer decays would close it.


**Type** **Model** **# Params** **State** **KV Cache** **Total** **Recall tasks** **NIAH-1** **NIAH-2** **NIAH-3**
(M) **numel (M)** SWDE FDA SQuAD 2k 4k 8k 2k 4k 8k 2k 4k 8k


∼ _**400M / 15B tokens**_







![](../images/source-p12-1.png)

∼ _**800M / 32B tokens**_







![](../images/source-p12-2.png)

∼ _**2B / 200B tokens**_







![](../images/source-p12-3.png)

Table 1: **Retrieval accuracy and cache size across architectures.** Baselines include MLA [DeepSeek-AI et al., 2024],

FoX [Lin et al., 2025], and NoPE [Kazemnejad et al., 2023]. Fully recurrent baselines appear in Table 18. Model configurations

and memory accounting are in Appendix A.4, and task details are in Appendix A.2.


12

**Synthetic long-context tasks (Tables 2 and 3).** The extended 2B suite, from RULER and BABILong, adds harder

retrieval (multi-key, multi-value, and multi-query needles), multi-hop tracing, aggregation, and QA at 2K–8K context. With

the smallest footprint of any model, Ark is the best model on several aggregation and QA tasks, but GDN 1:4 leads on

several multi-item NIAH tasks.


**Model** **# Params** **State** **KV Cache** **Total** **VT** **CWE** **FWE** **QA-Sq** **QA-Hp** **BABILong**
(M) **numel (M)** 2k 4k 8k 2k 4k 8k 2k 4k 8k 2k 4k 8k 2k 4k 8k 2k 4k 8k


∼ _**2B / 200B tokens**_
_**Transformer**_
_w. RoPE_ 2091 0 234.9 234.9 **79.0** 3.1 11.0 27.5 46.7 12.2 58.3 22.7 3.2 36.0 34.2 28.4 32.6 30.6 30.8 29.2 21.6 7.1
_w. NoPE_ 2091 0 234.9 234.9 60.2 55.4 **53.6** 38.6 37.0 16.9 55.5 49.3 49.7 33.7 30.7 26.7 30.8 27.2 27.6 31.9 23.0 15.4
_w. Gate (FoX)_ 2092 0 239.5 239.5 56.6 47.7 25.2 27.3 46.3 23.5 29.2 3.1 0.0 32.3 35.4 25.8 30.6 32.4 28.4 34.2 27.1 20.6


_**Hybrid**_
GLA 1:4 2344 3.8 41.9 45.7 19.5 3.0 4.6 **40.1** 34.5 8.7 46.9 44.5 41.0 31.9 29.5 21.0 28.8 25.2 22.4 25.8 13.1 3.7

GDN 1:4 2335 3.8 41.9 45.7 47.3 36.2 17.1 30.2 53.9 28.6 32.1 20.5 19.3 38.0 36.6 29.1 33.0 31.6 28.2 34.8 28.0 19.1

GLA 1:6 2344 3.9 33.6 37.5 3.5 1.2 0.0 32.1 27.9 3.4 36.3 16.0 6.9 34.7 34.8 23.5 28.4 28.0 25.4 22.4 14.5 4.0
GDN 1:6 2345 3.9 33.6 37.5 18.6 22.9 24.8 38.9 **60.0** **35.9** 51.3 41.3 44.7 30.8 31.9 26.6 28.6 27.8 **31.6** 34.4 25.7 18.0
Ark 2275 **1.8** **23.5** **25.3** 59.2 **62.4** 45.4 29.1 50.7 27.9 **59.3** **59.4** **60.3** **42.6** **38.6** **30.3** **35.4** **34.8** 30.4 **35.7** **30.9** **23.8**


Table 2: **RULER tracking, aggregation, and QA, and BABILong, for** ∼ **2B models.** VT: variable tracking; CWE/FWE:

common/frequent-word extraction; QA-Sq/QA-Hp: SQuAD/HotpotQA-based QA. Task details are in Appendix A.2.


**Model** **# Params** **State** **KV Cache** **Total** **NIAH-MK1** **NIAH-MK2** **NIAH-MK3** **NIAH-MV** **NIAH-MQ**
(M) **numel (M)** 2k 4k 8k 2k 4k 8k 2k 4k 8k 2k 4k 8k 2k 4k 8k


∼ _**2B / 200B tokens**_
_**Transformer**_
_w. RoPE_ 2091 0 234.9 234.9 91.2 88.6 66.0 65.4 35.6 14.6 21.2 17.0 7.2 86.0 56.2 31.6 84.9 68.2 43.3
_w. NoPE_ 2091 0 234.9 234.9 **99.8** **95.4** **95.4** 86.6 68.6 46.2 52.8 45.0 34.4 77.0 63.2 47.8 73.9 63.3 57.9
_w. Gate (FoX)_ 2092 0 239.5 239.5 87.0 80.4 66.6 80.8 59.0 26.4 44.2 46.6 30.8 72.3 76.3 60.5 62.2 75.2 68.3


_**Hybrid**_

GLA 1:4 2344 3.8 41.9 45.7 66.6 73.0 50.8 44.4 34.4 12.6 32.0 29.2 11.0 78.4 38.8 26.8 84.5 57.2 32.5
GDN 1:4 2335 3.8 41.9 45.7 93.0 92.8 81.0 **97.8** **93.8** **84.4** 49.2 50.4 **36.6** **96.0** 86.4 **75.8** **96.4** **92.0** **83.9**

GLA 1:6 2344 3.9 33.6 37.5 87.6 80.2 60.4 51.8 28.4 10.2 14.4 10.8 0.8 36.6 23.1 20.7 59.5 34.8 23.2

GDN 1:6 2345 3.9 33.6 37.5 95.6 92.4 74.0 72.0 48.2 22.8 57.4 55.4 33.8 91.4 85.0 54.8 89.2 80.7 56.7
Ark 2275 **1.8** **23.5** **25.3** 98.0 94.2 87.6 50.2 33.0 15.6 **58.0** **55.5** 27.8 92.9 **88.2** 41.5 87.1 81.2 75.0


Table 3: **RULER NIAH accuracy for** ∼ **2B models.** MK, MV, and MQ denote multi-key, multi-value, and multi-query

needles. Ark uses the simplest decay among these models, a single scalar gate, whereas GLA uses a per-channel decay and

GDN a delta-rule update. We hypothesize that GDN’s lead on the harder needles stems from this richer decay rather than

from Ark’s memory budget. Task details are in Appendix A.2.


**Document** **QA** **(Table** **4).** We test QA over real documents: TriviaQA, DROP and Natural Questions truncated to

512–2048 tokens. The answer is in the provided document, so these tasks test reading comprehension rather than search

through distractors. Ark averages within 1.4 points of the best model (39.5 vs. 40.9 for GDN 1:6) and ahead of both GLA

hybrids and the NoPE and FoX Transformers, with the smallest footprint.


**Model** **# Params** **State** **KV Cache** **Total** **Open-book QA**
(M) **numel (M)** **TriviaQA** **DROP** **NQ@512** **NQ@1024** **NQ@2048** **Avg.**


∼ _**2B / 200B tokens**_
_**Transformer**_
_w. RoPE_ 2091 0 234.9 234.9 64.5 25.3 33.2 31.9 29.5 40.4
_w. NoPE_ 2091 0 234.9 234.9 59.2 21.5 29.1 27.3 27.9 36.3
_w. Gate (FoX)_ 2092 0 239.5 239.5 63.8 20.9 31.7 32.3 31.7 38.9


_**Hybrid**_

GLA 1:4 2344 3.8 41.9 45.7 60.1 21.1 28.8 28.2 25.8 36.3
GDN 1:4 2335 3.8 41.9 45.7 **64.9** **25.4** 32.0 31.2 31.6 40.6

GLA 1:6 2344 3.9 33.6 37.5 60.8 22.9 29.6 28.0 25.4 37.1
GDN 1:6 2345 3.9 33.6 37.5 63.4 24.8 **35.6** **33.5** **34.1** **40.9**
Ark 2275 **1.8** **23.5** **25.3** 63.4 23.5 32.2 31.7 31.3 39.5


Table 4: **Open-book QA accuracy for** ∼ **2B models.** NQ@ _𝑛_ truncates the Natural Questions document to _𝑛_ tokens. Avg.

is the mean over TriviaQA, DROP, and NQ, with NQ first averaged over the three lengths. Task details are in Appendix A.2.


13

**Language modeling (Table 5).** Ark preserves language-modeling quality with about a tenth of a Transformer’s KV

cache: its zero-shot average is within one point of the best model at every scale (Table 17), and at 2B it exceeds the RoPE

Transformer. Against hybrids at 2B, it outperforms both GLA hybrids and stays within one point of GDN 1:4 while storing

45% fewer elements. These commonsense tasks depend little on retrieval and can be solved by a small recurrent state [Bick

et al., 2026], whose quality then depends mainly on its decay [Yang et al., 2024a]. Consistent with this, forcing every entry

into Ark’s recurrent state retains 94–101% of its accuracy on them (§7.1).


**Model** **# Params** **State** **KV Cache** **Total** **LMB.** **PIQA** **Hella.** **Wino.** **ARC-e** **ARC-c** **Avg.**
(M) **numel (M)** ppl↓ acc↑ acc↑ acc↑ acc↑ acc↑ acc↑ acc↑


∼ _**2B / 200B tokens**_
_**Transformer**_
_w. RoPE_ 2091 0 234.9 234.9 **9.4** **54.5** 73.3 45.1 59.0 60.8 25.4 52.7
_w. NoPE_ 2091 0 234.9 234.9 16.6 45.1 70.1 42.2 54.1 55.8 26.2 49.7
_w. Gate (FoX)_ 2092 0 239.5 239.5 10.2 53.0 **74.0** 45.6 59.6 62.2 28.0 53.9


Table 5: **Zero-shot language modeling at 2B after 200B training tokens.** Avg. is the mean of the five commonsense

tasks. Ark stays within one point of GDN 1:4 while storing 45% fewer elements. Table 17 covers 400M and 800M. Task

details are in Appendix A.2.


**Learned routing vs. inference-time eviction (Table 6).** Another way to shrink the cache is to train a full Trans
former and evict entries at inference time. We test four training-free policies applied to full-cache Transformers:

StreamingLLM [Xiao et al., 2023] keeps attention sinks plus a recent window, H2O [Zhang et al., 2023] keeps the tokens

with the most accumulated attention, SnapKV [Li et al., 2024] scores tokens by the attention they receive from a recent

observation window, and AdaKV [Feng et al., 2024] adapts the budget per head (Appendix A.5). At equal memory, Ark

outperforms even the _per-task best policy_ on nearly every task, often by a wide margin: at 800M, it nearly doubles FDA

accuracy (81.3 vs. 41.9). Eviction discards entries chosen by a model trained with a full cache; Ark instead learns during

training which entries to retain and compresses the rest into the recurrent state.



![](../images/source-p14-1.png)

**Memory**
**Scale** **Method**
**(M elems.)**



**Contains** **NIAH-1** **NIAH-2** **NIAH-3**


SWDE FDA 2K 4K 2K 4K 2K 4K



Best eviction 10.5 50.4 31.6 97 23 90 24 46 8
400M
Ark 10.5 **53.8** **71.9** **100** **100** **100** **89.9** **70.1** **81.8**


800M Best eviction 15.7 59.5 41.9 **100** 98 94 46 50 25
Ark 15.7 **65.1** **81.3** **100** **100** **100** **100** **99.8** **99.6**


2B Best eviction 25.3 **78.8** 71.1 **100** **100** **100** 96 **100** 37
Ark 25.3 78.0 **79.5** **100** **100** **100** **100** 92.2 **88.4**


Table 6: **Learned routing vs. training-free KV eviction at equal memory.** Best eviction reports the _per-task best_
_policy_ : the highest score per column among StreamingLLM, H2O, SnapKV, and AdaKV applied to RoPE, NoPE, and FoX

Transformers, an upper bound no single policy attains. Baselines receive at least Ark’s memory. Per-policy results appear

in Table 15.


**5.2** **Throughput Comparison**


A smaller memory footprint matters only if it translates into speed. We therefore measure prefill and decode throughput of

2B models on one H100, comparing Ark with full attention using FlashAttention-4 [Zadouri et al., 2026] and the GLA 1:4

hybrid, the faster of our two hybrid families and thus the stronger speed baseline (Figure 7).


Decoding benefits from reducing memory traffic. Each decode step is bound by memory traffic, and Ark reads only its

retained entries plus a fixed-size recurrent state (Section 4.5). As a result, it decodes faster than both baselines at every

measured prompt length, reaching 3 _._ 8× over full attention and 1 _._ 8× over the GLA hybrid at 64K (batch size 8, 256 generated

tokens, BF16; full protocol in Appendix A.7).


14

Prefill also benefits as prompts lengthen. On short prompts, attention is a small share of the cost, and full attention benefits

from FlashAttention-4’s highly optimized kernels, so it is fastest, and the GLA hybrid also trails it. As prompts grow, the

quadratic attention cost dominates and Ark’s reduced pairwise work takes over. In the batch-8 sweep, Ark first outpaces

full attention at 8K and reaches 1 _._ 98× its throughput at 64K. Ark also outpaces the GLA hybrid at every measured prompt
length, reaching 1 _._ 20× its throughput at 64K.


Ark 2B: measured decode throughput



3,000

2,500

2,000

1,500

1,000

500


150,000


100,000


50,000


0



![](../images/source-p15-1.png)

Varying batch size (prompt=16K)


1 2 4 8 16
Batch size



10 [2] 10 [3] 10 [4]

Input context length (tokens)



150,000


100,000


50,000


0



3,000

2,500

2,000

1,500

1,000

500



10 [0] 10 [1] 10 [2] 10 [3] 10 [4] 10 [5]

Decode length (generated tokens)



![](../images/source-p15-2.png)

Ark 2B: measured prefill throughput



Varying prompt length (batch=8)


64 256 1K 2K 4K 8K 16K 32K 64K
Prompt length (tokens)



![](../images/source-p15-3.png)

![](../images/source-p15-4.png)

Figure 7: **2B** **decode** **and** **prefill** **throughput.** Top: decode throughput as prompt length varies (left; batch 8, 256

generated tokens) and as generation length varies (right; batch 8, 4K prompt). Bottom: prefill throughput as batch size

varies (left; 16K prompt) and as prompt length varies (right; batch 8). Rates are generated tokens/s above and prompt

tokens/s below, measured over the whole batch. We compare Ark-2B at 10% target retention with full attention using

FlashAttention-4 and Hybrid GLA 1:4 (width-4 short convolutions in its recurrent layers) on one H100. The two prefill

panels use separate sweeps, both with FlashAttention-4 in the hybrid’s attention layers.


15

### **6 Design Ablations**

We isolate the design choices behind Ark by varying one component at a time while keeping the rest of the model and

training fixed. Unless noted, ablations use the ∼400M setting of §5 and report perplexity and SWDE, FDA, and SQuAD

recall.


**Linear feature map (Table 7).** The feature map _𝜙_ determines what the recurrent state captures, and hence which

entries the router must keep in the KV cache (§3.2). With the exponential kernel fixed, we compare three non-negative

maps, _𝜙_ exp( _𝑥_ ) = exp( _𝑥_ ), _𝜙_ elu ( _𝑥_ ) = 1 + elu( _𝑥_ ) [Katharopoulos et al., 2020], and _𝜙_ relu( _𝑥_ ) = ReLU( _𝑥_ ) + _𝜖_ with a small _𝜖_ _>_ 0,

across query-group sizes (GQA, the number of query heads per KV group; smaller groups mean more KV groups, each

with its own recurrent state and KV cache). exp is the weakest map: it gives the lowest FDA accuracy at every group size
and is usually lowest on SWDE and SQuAD. 1+elu is the strongest map: it beats relu on SWDE at every group size and

on FDA at three of four, so we use it by default.


**Projections, normalization, and convolution (Table 8).** The two branches share base query and key projections

but use different similarity functions. QK-RMSNorm improves all three recall scores (panel a), so we normalize each

branch’s queries and keys separately. Linear-branch adapters before normalization give the best SWDE and FDA accuracy

in panel b, at a small SQuAD cost; adapting both branches after normalization gives the best SQuAD accuracy. We use

linear-only adapters before normalization for extraction (Section 3.3). Neither convolution placement improves recall over

the convolution-free default (panel c), so we omit it.



Table 7: **GQA and feature-map ablations.** GQA

is the number of query heads per KV group; smaller

values mean more KV groups.



**Variant** **Placement** **SWDE** **FDA** **SQuAD**


**(a) LoRA target projection**

(no Conv, Linear only LoRA Before norm)


**(b) LoRA placement & scope**

(no Conv, with QK-RMSNorm)


**(c) Convolution placement & scope**

(Linear only LoRA Before, with QK-RMSNorm)


Table 8: **Architecture ablation results.** All variants use 1+elu and target 10%

KV retention. Bold marks the best results within the normalization and adapter

panels. The default uses linear-branch adapters before QK-RMSNorm.



![](../images/source-p16-1.png)

**Positional information (Table 9).** Ark applies decay in every layer, so an entry’s position is weighted identically

whichever memory holds it (§3.1); RoPE is not an option for the linear kernel (§2.1). This is a design choice, not a

requirement of routing. Hybrids instead pair decayed recurrent layers with NoPE attention layers, which aids length

generalization [Lieber et al., 2024]. We test the same idea by disabling decay in both kernels in a subset of layers; models

train at length 2048, so the 4K and 8K columns measure length generalization. Sparse NoPE trades gains for losses: NoPE

in every sixth layer gives the best loss and FDA accuracy and improves 4K NIAH-1 and NIAH-3, but cuts 4K NIAH-2 from

78.4 to 33.0, and NoPE in half the layers degrades quality throughout. Since no configuration improves every task, we keep

decay in every layer.


16

![](../images/source-p17-1.png)

Table 9: **Ark positional-encoding sweep.** The first column lists the layers (of 24) that use NoPE, meaning no decay in

either branch; all other layers keep decay. Models train at length 2048, so the 4K and 8K columns test length generalization.

Loss is averaged over the last steps of training.



**Sampled-query supervision (Table 10).** Router supervision costs _𝑂_ (|Q| _𝑇_ ) per head (§3.2), so we sweep
|Q| from 0 to 200. With |Q| = 0, the budget is the only

training signal, and the router collapses to compressing

nearly every entry, which hurts both perplexity and

recall. A single sampled query per sequence prevents

this collapse. Larger samples help only mildly, mainly

on SQuAD (from 29.8 to 32–34), so we use |Q| = 10,

which keeps supervision cheap.



| Q| 0 1 5 10 20 60 200


Realized comp. 99.76 89.42 89.57 89.66 89.34 89.25 89.55

Val PPL↓ 13.86 12.64 12.63 12.65 12.65 12.63 12.65


SWDE 11.2 51.6 50.9 53.8 49.0 53.9 50.9

FDA 2.0 68.8 66.6 71.9 69.9 63.2 63.5

SQuAD 19.3 29.8 32.1 30.5 33.6 34.0 31.9


Table 10: **Router query sampling.** |Q|: teacher queries per sequence

(0 = no approximation loss). Realized comp.: % of entries routed to the

linear kernel. |Q| = 1 beats 0; more adds only mild gains.



**Learned vs. content-agnostic routing (Table 11).** Does the router’s choice of which entries to keep matter, or only
the size of the KV cache? We compare the learned router with two allocations that ignore content: _random_, which retains
each entry independently with the target probability, and _periodic_, which retains an evenly spaced fraction of entries. At a
matched ≈ 10% budget (top), the learned router improves extraction accuracy 1 _._ 8–4 _._ 7× and is the only policy that does

well on the UUID needle (NIAH-3), reaching 70–75% where random and periodic placement stay below 7%. Larger budgets

(bottom) narrow the gap but do not close it: even with 4 _._ 6× as many KV entries, random routing recovers the easier needles

but trails the learned router on the UUID needle and extraction. Which entries are kept matters more than how many.


KV Extraction NIAH-1 NIAH-2 NIAH-3


Routing budget SWDE FDA SQuAD 1K 2K 1K 2K 1K 2K


Table 11: **Learned vs. content-agnostic routing.** All runs use ∼400M models trained for 15B tokens at length 2048 with identical

architecture and training; only the allocation differs. Bold marks the best value among the matched-budget runs.


17



![](../images/source-p17-2.png)

### **7 How Ark Uses Its Two Memories**

Ark is trained to keep retrieval-intensive entries in the KV cache and compress the rest, but does the trained model actually

rely on them? We test this with two interventions that override the routing decisions of a trained 400M model. First, we

force every entry into a single memory, either all into the KV cache or all into the recurrent state, to see which memory

retrieval relies on (§7.1). Second, we move only the _answer tokens_ (every occurrence of the answer in the context) from the

KV cache to the recurrent state while keeping all other decisions fixed, to test whether retrieval depends on those specific

entries (§7.2).


**7.1** **Retrieval Needs the Exponential Kernel**


We evaluate each trained Ark model under three routing policies without changing its weights: its learned router; _all-_
_recurrent_ ( _𝑟ℓ𝑔𝑡_ = 0 everywhere), which compresses every entry into the recurrent state; and _all-KV_ ( _𝑟ℓ𝑔𝑡_ = 1 everywhere),

which keeps every entry in the KV cache.


We use the default decay-based configuration, which retains about 10% of entries under learned routing. Because each model

was trained with mixed routing, these interventions test its dependence on both memories, rather than the performance of

a model trained with either forced policy. Section 5.1 compares Ark with separately trained Transformers. Table 12 reports

accuracy under the three policies and the fraction of learned-routing accuracy retained by each forced policy.


**Retrieval needs the exponential kernel, but only for a few entries.** The few entries in the KV cache, about 10%

under learned routing, carry nearly all of the model’s retrieval ability. All-recurrent routing leaves the model with fixed-size

memory: it retains 94–101% of learned-routing accuracy on commonsense tasks, which therefore need no KV cache, but

nearly eliminates retrieval and long-range prediction, down to 0% on FDA (Table 12). This matches Bick et al. [2025c], who

find that retrieval runs through exact attention on only a few positions: exponential interactions are needed for retrieval,

but not for every entry.


**Ark relies on both memories.** The trained model depends on the KV cache for retained entries and on the recurrent

state for the rest; the recurrent state is not merely a lossy fallback. Keeping every entry in the KV cache (all-KV routing)

does not restore retrieval: it roughly halves FDA and SWDE accuracy.


**7.2** **Retrieval Needs the Answer Tokens in the KV Cache**


Rerouting every entry to one memory shows that retrieval needs the exponential kernel, but does not identify which

cached entries matter. We therefore reroute only the answer tokens. We locate every occurrence of the answer in the

context by string matching (for SWDE and FDA, together with its field name; Appendix A.6). We generate twice: once

with the learned router, and once with the answer tokens forced to the linear kernel in every layer and KV group. All other



Accuracy (%) Accuracy retained (%)


Task Learned All-KV All-recurrent All-KV/Learned All-rec./Learned


_Retrieval and long-range prediction_

SWDE 53.8 27.8 5.9 52% 11%

FDA 71.9 35.7 0.0 50% 0%

SQuAD 30.5 30.2 4.5 99% 15%

LAMBADA 31.5 26.6 0.6 84% 2%


_Commonsense tasks_

PIQA 63.5 63.0 61.9 99% 97%

WinoGrande 52.5 51.0 53.0 97% 101%

ARC-e 44.1 41.9 41.5 95% 94%


Table 12: **Forcing all entries into one memory.** Learned uses the 400M

model’s router; All-KV and All-recurrent force every entry into the KV

cache ( _𝑟_ ≡ 1) or the recurrent state ( _𝑟_ ≡ 0), respectively. All-KV/Learned and

All-rec./Learned report accuracy relative to Learned.


18



Accuracy (%)


Task Learned Answer → linear Drop


SWDE 53.8 16.2 37.6

FDA 71.9 4.8 67.1

SQuAD 30.5 4.2 26.3


Mean 52.1 8.4 43.7


Table 13: **Rerouting answer tokens to the recurrent**
**state.** Accuracy (%) of the 400M model before and after

rerouting answer tokens in every layer and KV group;

other routing is unchanged. Drop is in points.

tokens keep the routing decisions from the normal run, so the answer tokens are the only entries whose memory changes.

The recurrent update and decay rules, decoding, and task-level stopping rules are unchanged.


Table 13 shows that retrieval depends on the answer tokens being in the KV cache. Rerouting them to the recurrent state

removes most of the model’s retrieval accuracy on all three tasks (on average across tasks, from 52.1% to 8.4%).


Together, these interventions show that the trained models rely on both memories and need the answer tokens in the KV

cache for retrieval. This mirrors the training-time result of Table 11: allocations that ignore content perform worse at a

similar KV budget.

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

### **References**


Arshia Afzal, Aviv Bick, Eric P. Xing, Volkan Cevher, and Albert Gu. Raven: High-recall sequence modeling with sparse


memory routing, 2026. [URL https://arxiv.org/abs/2607.25357.](https://arxiv.org/abs/2607.25357)


Joshua Ainslie, James Lee-Thorp, Michiel de Jong, Yury Zemlyanskiy, Federico Lebrón, and Sumit Sanghai. Gqa: Training


generalized multi-query transformer models from multi-head checkpoints, 2023. [URL https://arxiv.org/abs/2305.](https://arxiv.org/abs/2305.13245)
[13245.](https://arxiv.org/abs/2305.13245)


Simran Arora, Sabri Eyuboglu, Aman Timalsina, Isys Johnson, Michael Poli, James Zou, Atri Rudra, and Christopher Ré.


Zoology: Measuring and improving recall in efficient language models, 2023a. [URL https://arxiv.org/abs/2312.](https://arxiv.org/abs/2312.04927)
[04927.](https://arxiv.org/abs/2312.04927)


Simran Arora, Brandon Yang, Sabri Eyuboglu, Avanika Narayan, Andrew Hojel, Immanuel Trummer, and Christopher Ré.


Language models enable simple systems for generating structured views of heterogeneous data lakes. _arXiv preprint_
_arXiv:2304.09433_, 2023b.


Simran Arora, Sabri Eyuboglu, Michael Zhang, Aman Timalsina, Silas Alberti, Dylan Zinsley, James Zou, Atri Rudra,


and Christopher Ré. Simple linear attention language models balance the recall-throughput tradeoff. _arXiv preprint_
_arXiv:2402.18668_, 2024.


Ali Behrouz, Zeman Li, Yuan Deng, Peilin Zhong, Meisam Razaviyayn, and Vahab Mirrokni. Memory caching: Rnns with


growing memory, 2026. [URL https://arxiv.org/abs/2602.24281.](https://arxiv.org/abs/2602.24281)


Iz Beltagy, Matthew E Peters, and Arman Cohan. Longformer: The long-document transformer. _arXiv_ _preprint_
_arXiv:2004.05150_, 2020.


Yoshua Bengio, Nicholas Léonard, and Aaron Courville. Estimating or propagating gradients through stochastic neurons


for conditional computation, 2013.


Aviv Bick, Tobias Katsch, Nimit Sohoni, Arjun Desai, and Albert Gu. Llamba: Scaling distilled recurrent models for efficient


language processing, 2025a. [URL https://arxiv.org/abs/2502.14458.](https://arxiv.org/abs/2502.14458)


Aviv Bick, Kevin Y. Li, Eric P. Xing, J. Zico Kolter, and Albert Gu. Transformers to ssms: Distilling quadratic knowledge to


subquadratic models, 2025b. [URL https://arxiv.org/abs/2408.10189.](https://arxiv.org/abs/2408.10189)


Aviv Bick, Eric Xing, and Albert Gu. Understanding the skill gap in recurrent language models: The role of the gather-and

aggregate mechanism, 2025c. [URL https://arxiv.org/abs/2504.18574.](https://arxiv.org/abs/2504.18574)


Aviv Bick, Eric P. Xing, and Albert Gu. Retrieval-aware distillation for transformer-ssm hybrids, 2026. URL [https:](https://arxiv.org/abs/2602.11374)

[//arxiv.org/abs/2602.11374.](https://arxiv.org/abs/2602.11374)


Yonatan Bisk, Rowan Zellers, Jianfeng Gao, Yejin Choi, et al. PIQA: Reasoning about physical commonsense in natural


language. In _Proceedings of the AAAI conference on Artificial Intelligence_, volume 34, pages 7432–7439, 2020.


Aaron Blakeman, Aaron Grattafiori, Aarti Basant, Abhibha Gupta, Abhinav Khattar, Adi Renduchintala, Aditya Vavre,


Akanksha Shukla, Akhiad Bercovich, Aleksander Ficek, et al. Nvidia nemotron 3: Efficient and open intelligence. _arXiv_
_preprint arXiv:2512.20856_, 2025.


Krzysztof Marcin Choromanski, Valerii Likhosherstov, David Dohan, Xingyou Song, Andreea Gane, Tamas Sarlos, Peter


Hawkins, Jared Quincy Davis, Afroz Mohiuddin, Lukasz Kaiser, David Benjamin Belanger, Lucy J Colwell, and Adrian

Weller. Rethinking attention with performers. In _International Conference on Learning Representations_, 2021.


21

Peter Clark, Isaac Cowhey, Oren Etzioni, Tushar Khot, Ashish Sabharwal, Carissa Schoenick, and Oyvind Tafjord. Think


you have solved question answering? try ARC, the AI2 reasoning challenge. _arXiv preprint arXiv:1803.05457_, 2018.


Tri Dao and Albert Gu. Transformers are SSMs: Generalized models and efficient algorithms through structured state


space duality. In _International Conference on Machine Learning (ICML)_, 2024.


Tri Dao, Daniel Y. Fu, Stefano Ermon, Atri Rudra, and Christopher Ré. Flashattention: Fast and memory-efficient exact


attention with io-awareness, 2022.


DeepSeek-AI. Deepseek-v3.2: Pushing the frontier of open large language models, 2025. [URL https://arxiv.org/abs/](https://arxiv.org/abs/2512.02556)

[2512.02556.](https://arxiv.org/abs/2512.02556)


DeepSeek-AI, Aixin Liu, Bei Feng, Bin Wang, et al. Deepseek-v2: A strong, economical, and efficient mixture-of-experts


language model, 2024. [URL https://arxiv.org/abs/2405.04434.](https://arxiv.org/abs/2405.04434)


Difan Deng and Marius Lindauer. Neural attention search, 2025. [URL https://arxiv.org/abs/2502.13251.](https://arxiv.org/abs/2502.13251)


Xin Dong, Yonggan Fu, Shizhe Diao, Wonmin Byeon, Zijia Chen, Ameya Sunil Mahabaleshwarkar, Shih-Yang Liu,


Matthijs Van Keirsbilck, Min-Hung Chen, Yoshi Suhara, Yingyan Lin, Jan Kautz, and Pavlo Molchanov. Hymba:

A hybrid-head architecture for small language models, 2024. [URL https://arxiv.org/abs/2411.13676.](https://arxiv.org/abs/2411.13676)


Dheeru Dua, Yizhong Wang, Pradeep Dasigi, Gabriel Stanovsky, Sameer Singh, and Matt Gardner. DROP: A reading


comprehension benchmark requiring discrete reasoning over paragraphs. In _Proceedings of NAACL-HLT_, 2019.


Abhimanyu Dubey, Abhinav Jauhri, Abhinav Pandey, Abhishek Kadian, Ahmad Al-Dahle, Aiesha Letman, Akhil Mathur,


Alan Schelten, Amy Yang, Angela Fan, et al. The llama 3 herd of models. _arXiv preprint arXiv:2407.21783_, 2024.


Yuan Feng, Junlin Lv, Yukun Cao, Xike Xie, and S. Kevin Zhou. Ada-kv: Optimizing kv cache eviction by adaptive budget


allocation for efficient llm inference, 2024. [URL https://arxiv.org/abs/2407.11550.](https://arxiv.org/abs/2407.11550)


Leo Gao, Jonathan Tow, Baber Abbasi, Stella Biderman, Sid Black, Anthony DiPofi, Charles Foster, Laurence Golding,


Jeffrey Hsu, Alain Le Noac’h, Haonan Li, Kyle McDonell, Niklas Muennighoff, Chris Ociepa, Jason Phang, Laria Reynolds,

Hailey Schoelkopf, Aviya Skowron, Lintang Sutawika, Eric Tang, Anish Thite, Ben Wang, Kevin Wang, and Andy Zou.

A framework for few-shot language model evaluation, 07 2024. [URL https://zenodo.org/records/12608602.](https://zenodo.org/records/12608602)


Paolo Glorioso, Quentin Anthony, Yury Tokpanov, James Whittington, Jonathan Pilault, Adam Ibrahim, and Beren Millidge.


Zamba: A compact 7b ssm hybrid model, 2024. [URL https://arxiv.org/abs/2405.16712.](https://arxiv.org/abs/2405.16712)


Albert Gu and Tri Dao. Mamba: Linear-time sequence modeling with selective state spaces. In _Conference on Learning and_

_Modeling (COLM 2024)_, 2024.


Han Guo, Songlin Yang, Tarushii Goel, Eric P. Xing, Tri Dao, and Yoon Kim. Log-linear attention, 2026. [URL https:](https://arxiv.org/abs/2506.04761)

[//arxiv.org/abs/2506.04761.](https://arxiv.org/abs/2506.04761)


Alex Henry, Prudhvi Raj Dachapally, Shubham Pawar, and Yuxuan Chen. Query-key normalization for transformers. _arXiv_

_preprint arXiv:2010.04245_, 2020.


Cheng-Ping Hsieh, Simeng Sun, Samuel Kriman, Shantanu Acharya, Dima Rekesh, Fei Jia, Yang Zhang, and Boris Ginsburg.


Ruler: What’s the real context size of your long-context language models?, 2024. [URL https://arxiv.org/abs/2404.](https://arxiv.org/abs/2404.06654)
[06654.](https://arxiv.org/abs/2404.06654)


Edward J. Hu, Yelong Shen, Phillip Wallis, Zeyuan Allen-Zhu, Yuanzhi Li, Shean Wang, Lu Wang, and Weizhu Chen. LoRA:


Low-rank adaptation of large language models. In _International Conference on Learning Representations_, 2022.


Samy Jelassi, David Brandfonbrener, Sham M. Kakade, and Eran Malach. Repeat after me: Transformers are better than


state space models at copying, 2024. [URL https://arxiv.org/abs/2402.01032.](https://arxiv.org/abs/2402.01032)


Y. Jiang, H. Wang, L. Xie, H. Zhao, C. Zhang, H. Qian, and J. C. Lui. D-LLM: A token adaptive computing resource allocation


strategy for large language models. In _Advances in Neural Information Processing Systems_, 2024.


22

Mandar Joshi, Eunsol Choi, Daniel S. Weld, and Luke Zettlemoyer. TriviaQA: A large scale distantly supervised challenge


dataset for reading comprehension. In _Proceedings of the 55th Annual Meeting of the Association for Computational_
_Linguistics_, 2017.


Angelos Katharopoulos, Apoorv Vyas, Nikolaos Pappas, and François Fleuret. Transformers are rnns: Fast autoregressive


transformers with linear attention. In _International Conference on Machine Learning_, pages 5156–5165. PMLR, 2020.


Amirhossein Kazemnejad, Inkit Padhi, Karthikeyan Natesan Ramamurthy, Payel Das, and Siva Reddy. The impact of


positional encoding on length generalization in transformers. _Advances in Neural Information Processing Systems_, 36:

24892–24928, 2023.


Kimi Team, Yu Zhang, Zongyu Lin, Xingcheng Yao, Jiaxi Hu, Fanqing Meng, Chengyin Liu, Xin Men, Songlin Yang, Zhiyuan


Li, et al. Kimi linear: An expressive, efficient attention architecture. _arXiv preprint arXiv:2510.26692_, 2025.


Diederik P Kingma and Jimmy Ba. Adam: A method for stochastic optimization. In _The International Conference on Learning_

_Representations (ICLR)_, 2015.


Yuri Kuratov, Aydar Bulatov, Petr Anokhin, Ivan Rodkin, Dmitry Sorokin, Artyom Sorokin, and Mikhail Burtsev. Babilong:


Testing the limits of llms with long context reasoning-in-a-haystack. In _Advances in Neural Information Processing_
_Systems_, volume 37, pages 106519–106554, 2024. [URL https://arxiv.org/abs/2406.10149.](https://arxiv.org/abs/2406.10149)


Tom Kwiatkowski, Jennimaria Palomaki, Olivia Redfield, Michael Collins, Ankur Parikh, Chris Alberti, Danielle Epstein,


Illia Polosukhin, Jacob Devlin, Kenton Lee, et al. Natural questions: A benchmark for question answering research.

_Transactions of the Association for Computational Linguistics_, 7:453–466, 2019.


Aakash Sunil Lahoti, Kevin Li, Berlin Chen, Caitlin Wang, Aviv Bick, Zico Kolter, Tri Dao, and Albert Gu. Mamba-3:


Improved sequence modeling using state space principles. In _International Conference on Learning Representations (ICLR)_,
2026. [URL https://arxiv.org/abs/2603.15569.](https://arxiv.org/abs/2603.15569)


Kevin Y. Li, Asher Trockman, Ananda Theertha Suresh, and Ziteng Sun. Multi-mixer models: Flexible sequence modeling


with shared representations, 2026. [URL https://arxiv.org/abs/2605.28769.](https://arxiv.org/abs/2605.28769)


Yuhong Li, Yingbing Huang, Bowen Yang, Bharat Venkitesh, Acyr Locatelli, Hanchen Ye, Tianle Cai, Patrick Lewis, and


Deming Chen. Snapkv: Llm knows what you are looking for before generation, 2024. [URL https://arxiv.org/abs/](https://arxiv.org/abs/2404.14469)
[2404.14469.](https://arxiv.org/abs/2404.14469)


Opher Lieber, Barak Lenz, Hofit Bata, Gal Cohen, Jhonathan Osin, Itay Dalmedigos, Erez Safahi, Shaked Meirom, Yonatan Be

linkov, Shai Shalev-Shwartz, et al. Jamba: A hybrid transformer-mamba language model. _arXiv preprint arXiv:2403.19887_,

2024.


Zhixuan Lin, Evgenii Nikishin, Xu Owen He, and Aaron Courville. Forgetting transformer: Softmax attention with a forget


gate. _arXiv preprint arXiv:2503.02130_, 2025.


Enzhe Lu, Zhejun Jiang, Jingyuan Liu, Yulun Du, et al. Moba: Mixture of block attention for long-context LLMs, 2025. URL


[https://arxiv.org/abs/2502.13189.](https://arxiv.org/abs/2502.13189)


Leon Lufkin, Tomás Figliolia, Beren Millidge, and Kamesh Krishnamurthy. Hybrid associative memories, 2026. URL


[https://arxiv.org/abs/2603.22325.](https://arxiv.org/abs/2603.22325)


Maxim Milakov and Natalia Gimelshein. Online normalizer calculation for softmax, 2018.


NVIDIA. Nemotron-h: A family of accurate and efficient hybrid mamba-transformer models, 2025. [URL https://arxiv.](https://arxiv.org/abs/2504.03624)

[org/abs/2504.03624.](https://arxiv.org/abs/2504.03624)


Daniele Paliotta, Junxiong Wang, Matteo Pagliardini, Kevin Y. Li, Aviv Bick, J. Zico Kolter, Albert Gu, François Fleuret, and


Tri Dao. Thinking slow, fast: Scaling inference compute with distilled reasoners, 2025. [URL https://arxiv.org/abs/](https://arxiv.org/abs/2502.20339)
[2502.20339.](https://arxiv.org/abs/2502.20339)


23

Denis Paperno, Germán Kruszewski, Angeliki Lazaridou, Ngoc-Quan Pham, Raffaella Bernardi, Sandro Pezzelle, Marco


Baroni, Gemma Boleda, and Raquel Fernández. The LAMBADA dataset: Word prediction requiring a broad discourse

context. In _Proceedings of the 54th Annual Meeting of the Association for Computational Linguistics_, pages 1525–1534,

2016.


Qwen Team. Qwen3-next. [https://qwen.ai/blog?id=qwen3-next,](https://qwen.ai/blog?id=qwen3-next) 2025. URL [https://qwen.ai/blog?id=](https://qwen.ai/blog?id=qwen3-next)
[qwen3-next.](https://qwen.ai/blog?id=qwen3-next)


Ali Rahimi and Benjamin Recht. Random features for large-scale kernel machines. _Advances in neural information processing_

_systems_, 20, 2007.


Pranav Rajpurkar, Robin Jia, and Percy Liang. Know what you don’t know: Unanswerable questions for squad. _arXiv_

_preprint arXiv:1806.03822_, 2018.


David Raposo, Samuel Ritter, Blake Richards, Timothy Lillicrap, Peter Conway Humphreys, and Adam Santoro. Mixture

of-depths: Dynamically allocating compute in transformer-based language models, 2024.


Liliang Ren, Yang Liu, Yadong Lu, Yelong Shen, Chen Liang, and Weizhu Chen. Samba: Simple hybrid state space models


for efficient unlimited context language modeling, 2024. _URL https://arxiv.org/abs/2406.07522_, 2406:07522, 2024.


Keisuke Sakaguchi, Ronan Le Bras, Chandra Bhagavatula, and Yejin Choi. Winogrande: An adversarial Winograd schema


challenge at scale. _Communications of the ACM_, 64(9):99–106, 2021.


Aman Sharma, Saeed Najafi, Parsa Farinneya, Benyamin Jamialahmadi, Marzieh S. Tahaei, Yuhe Fan, Mehdi Rezagholizadeh,


Boxing Chen, and Aref Jafari. DTRNet: Dynamic token routing network to reduce quadratic costs in transformers, 2025.


Noam Shazeer. Fast transformer decoding: One write-head is all you need, 2019. [URL https://arxiv.org/abs/1911.](https://arxiv.org/abs/1911.02150)

[02150.](https://arxiv.org/abs/1911.02150)


Noam Shazeer. Glu variants improve transformer. _arXiv preprint arXiv:2002.05202_, 2020.


Daria Soboleva, Faisal Al-Khateeb, Robert Myers, Jacob R Steeves, Joel Hestness, and Nolan Dey. SlimPajama: A 627B token


cleaned and deduplicated version of RedPajama, June 2023. URL [https://huggingface.co/datasets/cerebras/](https://huggingface.co/datasets/cerebras/SlimPajama-627B)
[SlimPajama-627B.](https://huggingface.co/datasets/cerebras/SlimPajama-627B)


Jianlin Su, Yu Lu, Shengfeng Pan, Ahmed Murtadha, Bo Wen, and Yunfeng Liu. Roformer: Enhanced transformer with


rotary position embedding. _arXiv preprint arXiv:2104.09864_, 2021.


Yutao Sun, Li Dong, Yi Zhu, Shaohan Huang, Wenhui Wang, Shuming Ma, Quanlu Zhang, Jianyong Wang, and Furu Wei. You


[only cache once: Decoder-decoder architectures for language models, 2024. URL https://arxiv.org/abs/2405.05254.](https://arxiv.org/abs/2405.05254)


Philippe Tillet, Hsiang-Tsung Kung, and David Cox. Triton: an intermediate language and compiler for tiled neural network


computations. In _Proceedings of the 3rd ACM SIGPLAN International Workshop on Machine Learning and Programming_
_Languages_, pages 10–19, 2019.


Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Lukasz Kaiser, and Illia


Polosukhin. Attention is all you need, 2023. [URL https://arxiv.org/abs/1706.03762.](https://arxiv.org/abs/1706.03762)


Junxiong Wang, Daniele Paliotta, Avner May, Alexander M. Rush, and Tri Dao. The mamba in the llama: Distilling and


accelerating hybrid models, 2024. [URL https://arxiv.org/abs/2408.15237.](https://arxiv.org/abs/2408.15237)


Guangxuan Xiao, Yuandong Tian, Beidi Chen, Song Han, and Mike Lewis. Efficient streaming language models with


attention sinks, 2023.


Guangxuan Xiao, Jiaming Tang, Jingwei Zuo, Junxian Guo, Shang Yang, Haotian Tang, Yao Fu, and Song Han. Duoattention:


Efficient long-context LLM inference with retrieval and streaming heads, 2024.


An Yang, Anfeng Li, Baosong Yang, Beichen Zhang, Binyuan Hui, Bo Zheng, Bowen Yu, Chang Gao, Chengen Huang,


Chenxu Lv, et al. Qwen3 technical report. _arXiv preprint arXiv:2505.09388_, 2025.


24

Songlin Yang, Bailin Wang, Yikang Shen, Rameswar Panda, and Yoon Kim. Gated linear attention transformers with


hardware-efficient training. _arXiv preprint arXiv:2312.06635_, 2023.


Songlin Yang, Jan Kautz, and Ali Hatamizadeh. Gated delta networks: Improving mamba2 with delta rule. _arXiv preprint_

_arXiv:2412.06464_, 2024a.


Songlin Yang, Bailin Wang, Yu Zhang, Yikang Shen, and Yoon Kim. Parallelizing linear transformers with the delta rule


over sequence length. _arXiv preprint arXiv:2406.06484_, 2024b.


Zhilin Yang, Peng Qi, Saizheng Zhang, Yoshua Bengio, William W. Cohen, Ruslan Salakhutdinov, and Christopher D.


Manning. HotpotQA: A dataset for diverse, explainable multi-hop question answering. In _Proceedings of EMNLP_, 2018.


Jing Yuan et al. Native sparse attention: Hardware-aligned and natively trainable sparse attention, 2025.


Ted Zadouri, Markus Hoehnerbach, Jay Shah, Timmy Liu, Vijay Thakkar, and Tri Dao. FlashAttention-4: Algorithm and


kernel pipelining co-design for asymmetric hardware scaling, 2026. [URL https://arxiv.org/abs/2603.05451.](https://arxiv.org/abs/2603.05451)


Rowan Zellers, Ari Holtzman, Yonatan Bisk, Ali Farhadi, and Yejin Choi. HellaSwag: Can a machine really finish your


sentence? In _Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics_, 2019.


Michael Zhang, Kush Bhatia, Hermann Kumbong, and Christopher Ré. The hedgehog & the porcupine: Expressive linear


attentions with softmax mimicry, 2024. [URL https://arxiv.org/abs/2402.04347.](https://arxiv.org/abs/2402.04347)


Michael Zhang, Simran Arora, Rahul Chalamala, Alan Wu, Benjamin Spector, Aaryan Singhal, Krithik Ramesh, and


Christopher Ré. Lolcats: On low-rank linearizing of large language models, 2025. [URL https://arxiv.org/abs/2410.](https://arxiv.org/abs/2410.10254)
[10254.](https://arxiv.org/abs/2410.10254)


Zhenyu Zhang, Ying Sheng, Tianyi Zhou, Tianlong Chen, Lianmin Zheng, Ruisi Cai, Zhao Song, Yuandong Tian, Christopher


Ré, Clark Barrett, Zhangyang Wang, and Beidi Chen. H2o: Heavy-hitter oracle for efficient generative inference of large
language models, 2023. [URL https://arxiv.org/abs/2306.14048.](https://arxiv.org/abs/2306.14048)


25

### **A Experimental Details**

**A.1** **Training Recipe**


Our controlled training and ablation runs follow the standard pipeline in the literature [Yang et al., 2023, 2024a, Dao and Gu,

2024], specifically that of Yang et al. [2024b], at ∼400M and ∼800M parameters. The main comparison tables additionally
report ∼2B checkpoints trained on 200B tokens; unless stated otherwise, the recipe details below describe the 400M and

800M runs. All models are trained on SlimPajama-627B [Soboleva et al., 2023] with a global batch size of 256 sequences.
We use the Adam optimizer [Kingma and Ba, 2015] with a learning rate of 4 × 10 [−][4] [Yang et al., 2024a]. The 400M models

use a sequence length of 2048 and a training budget of 15B tokens; the 800M models use a sequence length of 4096 and

a training budget of 32B tokens; and the 2B models use a sequence length of 8192 and a training budget of 200B tokens.

The learning rate follows a cosine scheduler with 1,024 warmup steps (≈0.5B tokens for the 400M runs). We utilize the
flash-linear-attention [1] repository for baselines as well as our codebase.


**A.2** **Evaluation Protocol**


We evaluate with a v0.4.3-based lm-evaluation-harness fork [Gao et al., 2024], using its RULER port. Recall tasks use

full validation splits of the Based suite [Arora et al., 2024] (SWDE and FDA [Arora et al., 2023b], SQuAD [Rajpurkar et al.,

2018]); NIAH uses 1K/2K/4K/8K contexts, and other RULER tasks and BABILong [Kuratov et al., 2024] use 2K/4K/8K.

Contexts use each checkpoint’s tokenizer and RULER seed 42. BABILong uses the 1k-sample release, two demonstrations,

and mean accuracy over QA1–QA5. Generation is greedy with no chat template. We allow 48 tokens with a newline

stop for SWDE/FDA; other tasks have no stop string, with limits of 32 for SQuAD-Completion and RULER QA, 128 for

NIAH/MK/MV/MQ, 30/120/50 for VT/CWE/FWE, and 16 for BABILong. Based and BABILong use case-insensitive string

matching; RULER scoring is defined below.


**RULER variants.** We use the RULER implementations and prompts of Hsieh et al. [2024]. NIAH-1 inserts a word-to
number needle into a repeated-sentence haystack; NIAH-2 uses the same word-to-number needle in a Paul Graham essay

haystack; and NIAH-3 replaces the number with a UUID.


In the extended RULER tables, MK1 places four word-to-number keys in an essay, MK2 retrieves a word-to-number record

among distractor records, and MK3 retrieves a UUID value using a UUID key. MV asks for four values associated with one

key, whereas MQ queries four keys. VT is variable tracking, CWE is common-word extraction, FWE is frequent-word

extraction, QA-Sq uses answerable SQuAD-v2 questions, and QA-Hp uses HotpotQA [Yang et al., 2018]. Synthetic-task

scores are the mean fraction of required answer strings found case-insensitively in the continuation; QA reports the fraction

of accepted reference-answer strings found.


**Language-modeling** **and** **open-book** **QA** **tasks.** Language-modeling tasks are LAMBADA [Paperno et al., 2016],

PIQA [Bisk et al., 2020], HellaSwag [Zellers et al., 2019], WinoGrande [Sakaguchi et al., 2021], and ARC [Clark et al., 2018];

open-book QA tasks are TriviaQA [Joshi et al., 2017], DROP [Dua et al., 2019], and Natural Questions (NQ) [Kwiatkowski

et al., 2019]. LAMBADA, PIQA, WinoGrande, and ARC-e report zero-shot acc; HellaSwag and ARC-c report acc_norm,

following the GLA/GDN evaluation convention. NQ@ _𝑛_ denotes Natural Questions with the document truncated to _𝑛_

tokens and scored by case-insensitive substring match ( _contains_ ), following the Based evaluation suite.


**A.3** **Model Configurations**


Our baselines include the recurrent models GLA, Mamba-2, and GDN; GLA/GDN hybrids; and the attention variant

MLA. We follow their original configurations at all three scales. Since single-state SSMs such as GLA and GDN employ

only a single recurrence in their original configurations [Yang et al., 2024a], we expand their value dimension to make

recurrent-state footprints comparable within each scale. Table 1 reports the resulting state, KV-cache, and total memory

rather than assuming equal total memory across model classes.


[1https://github.com/fla-org/flash-linear-attention](https://github.com/fla-org/flash-linear-attention)


26

All 400M and 800M models use 24 layers and all 2B models use 28 layers, except for Mamba-2, which uses 48 layers as it

does not rely on a channel mixer. For GLA, we include the short-range convolution, as it has been shown to significantly

improve performance [Yang et al., 2024b]; therefore, all our GLA baselines use short-range convolution. We also use the

specialized Triton kernels provided by the flash-linear-attention repository for each model.


Transformer baselines use 16 query / 4 KV heads at 400M, 24 query / 6 KV heads at 800M, and 20 query / 4 KV heads

at 2B, following the LLaMA architecture [Dubey et al., 2024]. We include three different positional encoding schemes,

RoPE [Su et al., 2021], NoPE [Kazemnejad et al., 2023], and the Forgetting Transformer (FoX) [Lin et al., 2025], to ensure

comprehensive evaluation.


**A.4** **Memory-Size Calculation Details**


All memory columns report the number of stored scalars (numel) at context length _𝑇_ = 8192. An attention layer with _ℎ_ kv
KV heads of dimension _𝑑ℎ_ stores 2 _𝑇ℎ_ kv _𝑑ℎ_ scalars (keys and values), and a linear-recurrent head stores a _𝑑ℎ_ × _𝑑ℎ_ state. The
400M models use hidden size _𝑑_ = 1024, _ℎ_ = 16 heads, _𝑑ℎ_ = _𝑑_ / _ℎ_ = 64, _ℎ_ kv = 4, and 24 layers, so one attention layer stores
2 · 8192 · 4 · 64 = 4 _,_ 194 _,_ 304 scalars and one recurrent layer with 16 heads stores 16 · 64 [2] = 65 _,_ 536. The 800M models (24
layers, _ℎ_ kv = 6, _𝑑ℎ_ = 64) and 2B models (28 layers, _ℎ_ kv = 4, _𝑑ℎ_ = 128) store 18 _,_ 432 and 28 _,_ 672 KV scalars per token, versus

12 _,_ 288 at 400M. Table 14 applies these quantities to each model.


Model Recurrent state KV cache Total


Transformer      - 24 · 4 _,_ 194 _,_ 304 = 100 _._ 7M 100.7M


FoX     - 24 · (4 _,_ 194 _,_ 304 + _𝑇ℎ_ ) = 24 · 4 _,_ 325 _,_ 376 = 103 _._ 8M 103.8M


Hybrid 1:6 (4 attn. + 20 rec.) 20 · 65 _,_ 536 = 1 _._ 3M 4 · 4 _,_ 194 _,_ 304 = 16 _._ 8M 18.1M

Ark ( _𝑐_ KV [∗] [=][ 10%)] 24 · 4 · 64 [2] = 0 _._ 4M 0 _._ 1 · 100 _._ 7M = 10 _._ 1M 10.5M


Ark, 2B 1.8M 0 _._ 1 · 234 _._ 9M = 23 _._ 5M 25.3M


Table 14: **Carried memory at** _𝑇_ = 8192 **.** Rows above the rule are 400M models. FoX additionally stores one decay term
per head and token ( _𝑇ℎ_ = 8192 · 16 = 131 _,_ 072 per layer). Ark keeps one recurrent state per KV group; its KV column uses

the nominal target retention, while measured retention is slightly higher (e.g., 10 _._ 6% in Table 11). For clarity, the hybrid’s

recurrent state omits its short-convolution caches, which understates the hybrid’s memory.


**Hybrid models.** The label 1: _𝑥_ names the nominal attention-to-recurrent ratio; the realized attention-layer counts are 4

of 24 at 400M (1:6), 3 of 24 at 800M (1:6), 5 of 28 at 2B (1:4), and 4 of 28 at 2B (1:6). Attention layers use the same KV heads

as the Transformer at each scale. All hybrids use short convolutions in their recurrent layers.


**Fully recurrent baselines.** We use the expanded configurations from Raven [Afzal et al., 2026], which match recurrent
memory budgets across model families by expanding the value dimensions of GLA and GDN; these differ from the smaller

recurrent states in our hybrids. Following Raven’s Table 2, the State column counts both recurrent and convolution caches:

12.5M + 0.4M = 12.9M for GLA, GDN, and Mamba-2 at 400M; 16.5M + 0.4M = 16.9M for GLA and GDN at 800M; and 16.5M

+ 0.6M = 17.1M for Mamba-2 at 800M. At 400M this is about 12 _._ 5/24 ≈ 0 _._ 52M recurrent elements per layer for GLA and


GDN; Mamba-2 spreads the same total over 48 layers.


**A.5** **Training-Free KV Eviction Baselines**


A simpler alternative to learning the routing is to keep the full Transformer and _evict_ tokens from the KV cache at decode
time. We evaluate four training-free policies—StreamingLLM (attention sinks + recent window; Xiao et al., 2023), H2O

(accumulated attention mass; Zhang et al., 2023), SnapKV (observation-window scoring; Li et al., 2024), and AdaKV (per
head adaptive budgets; Feng et al., 2024)—applied post-hoc to our Transformer (RoPE, NoPE) and Forgetting-Transformer

baselines at 400M (16 query / 4 KV heads), 800M (24 query / 6 KV heads), and 2B (20 query / 4 KV heads). At each scale, we

bound the baseline cache near Ark’s total carried-memory footprint (Section 5): a budget of _𝐵_ retained tokens gives 10 _._ 5M


27

**Memory**
**Model** **Policy**
**(M elems.)**



**Contains** **NIAH-1** **NIAH-2** **NIAH-3**


SWDE FDA 2K 4K 2K 4K 2K 4K



_**400M / 15B tokens (16 query / 4 KV heads)**_ Baselines at 10.5M elements ( _𝐵_ =855)







Ark 10.5 **53.8** **71.9** **100** **100** **100** **89.9** **70.1** **81.8**


_**800M / 32B tokens (24 query / 6 KV heads)**_ Baselines at 15.7M elements ( _𝐵_ =852)







Ark 15.7 **65.1** **81.3** **100** **100** **100** **100** **99.8** **99.6**


_**2B (20 query / 4 KV heads)**_ Baselines at 25.3M elements ( _𝐵_ =883)







Ark 25.3 78.0 **79.5** **100** **100** **100** **100** 92.2 **88.4**


Table 15: **Bounded-memory comparison with training-free KV eviction.** Memory is millions of carried elements:

KV-cache elements for the baselines, and recurrent state plus KV-cache elements for Ark. At each scale, bounded baselines

receive at least Ark’s memory; _𝐵_ is the retained-token budget. At 2B, all models are 200B-token checkpoints. FoX omits

AdaKV because per-head retained sets are incompatible with its GPU decoding kernel.


elements with _𝐵_ =855 at 400M, 15 _._ 7M with _𝐵_ =852 at 800M, and 25 _._ 3M with _𝐵_ =883 at 2B. SWDE and FDA report _contains_

accuracy, and NIAH reports the fraction of reference strings found, at 2K and 4K context (Appendix A.2).


Table 15 shows that training-free eviction is a poor substitute for learned allocation at matched memory. SnapKV most

consistently recovers the word-to-number needles (NIAH-1/2), especially on FoX, but loses most UUID (NIAH-3) recall.

NoPE is particularly brittle: at 800M, StreamingLLM falls to zero on every NIAH setting; at 2B, AdaKV’s 96–100% NIAH

accuracy at 2K falls to 0% on NIAH-1 and 31% on NIAH-3 at 4K, while Ark retains 88.4–100% at 4K. Ark gives the best

bounded-memory recall in every column at 400M and 800M; at 2B, NoPE with AdaKV is higher on SWDE (78 _._ 8 vs. 78 _._ 0)

and on NIAH-3 at 2K (100 vs. 92 _._ 2).


**A.6** **Details for Answer-Token Rerouting**


We evaluate the 400M model on SWDE, FDA, and SQuAD. We locate answer tokens by string matching: for SWDE and

FDA, we match the requested field name followed by its value; for SQuAD, we match the answer span in the context;


28

otherwise, we match the exact answer value. We override the router’s decision with _𝑟𝑡_ = 0 for the answer tokens in every

layer and KV group; all other tokens keep their normal routing. Generation, stopping, and scoring follow Appendix A.2.


**A.7** **Throughput Benchmark**


We measure prefill and decode throughput of 2B models on one H100 (Table 16), comparing Ark at 10% target retention

with full attention using FlashAttention-4 and the GLA 1:4 hybrid. The prefill panels in Figure 7 vary batch size at a

16K-token prompt and vary prompt length at batch size 8. Retention is the fraction of entries (one token in one KV group

of one layer) stored in the KV cache; the remaining entries are folded into the recurrent state.


Field Setting


Models 400M: 24 layers, width 1024, 16 query heads, 4 KV groups, head dim. 64. 2B: 28 layers, width 2560, 20 query

heads, 4 KV groups, head dim. 128

Parameter counts 400M: Ark 374M, FA 340M, Hybrid GLA 396M. 2B: Ark 2275M, FA 2091M, Hybrid GLA 2344M

Baselines FlashAttention-4 (full attention, NoPE); Hybrid GLA 1:4 (NoPE attention layers, GLA recurrent layers)

Ark target retention 10%

Hardware One NVIDIA H100 80GB HBM3

Software PyTorch 2.11 (CUDA 12.6), Triton 3.8, FlashAttention-4 (CuTeDSL), Python 3.13

Precision BF16 weights, activations, and KV cache; FP32 Ark recurrent state

CUDA graphs Decode: enabled. Prefill: graph replay

Warm-up One prefill and two decode steps, then graph capture; the prompt cache is restored afterwards

Timed region Prefill: cache construction, forward pass, last-token selection. Decode: _𝐺_ single-token forward passes with

LM head and greedy sampling; prefill excluded

Timing statistic Prefill: median of three fresh-cache runs. Decode: median of six full-generation timings over three input

seeds


Table 16: **Systems benchmark configuration.** Hybrid GLA places attention at layers 4, 9, 14, _. . ._ : 4 attention and 20

recurrent layers at 400M, and 5 attention and 23 recurrent layers at 2B.


29

### **B Additional Evaluation & Ablation Tables**

**B.1** **Additional Evaluation Tables**


Tables follow the conventions of §5. Table 17 reports zero-shot language-modeling results at every scale. Table 18 compares

Ark with fully recurrent baselines on the recall tasks of Table 1.


**Model** **# Params** **State** **KV Cache** **Total** **LMB.** **PIQA** **Hella.** **Wino.** **ARC-e** **ARC-c** **Avg.**
(M) **numel (M)** ppl↓ acc↑ acc↑ acc↑ acc↑ acc↑ acc↑ acc↑


∼ _**400M / 15B tokens**_
_**Transformer**_
_w. RoPE_ 340 0 100.7 100.7 42.0 31.0 64.4 30.2 51.0 44.3 18.7 41.7
_w. Gate (FoX)_ 376 0 103.8 103.8 48.1 30.6 64.9 30.7 51.1 44.7 18.9 42.1


_**SSM**_
GLA 475 12.9 0 12.9 42.1 30.7 64.4 30.1 **52.7** 43.8 19.6 42.1
Mamba-2 382 12.9 0 12.9 43.0 29.9 65.0 31.5 51.2 **47.5** 20.5 43.1
GDN 475 12.9 0 12.9 40.1 31.6 **65.6** 31.4 50.2 45.7 19.3 42.4


∼ _**800M / 32B tokens**_
_**Transformer**_
_w. RoPE_ 693 0 151.0 151.0 **18.6** 41.4 66.3 34.3 52.2 49.9 21.9 44.9
_w. Gate (FoX)_ 694 0 155.7 155.7 25.3 **42.1** **68.4** **35.6** **53.1** 51.2 **22.6** **46.2**


_**SSM**_

GLA 892 16.9 0 16.9 23.6 38.3 67.0 33.4 52.4 48.5 21.3 44.5

Mamba-2 711 17.1 0 17.1 24.6 36.0 68.1 35.4 52.6 52.3 22.3 46.1
GDN 892 16.9 0 16.9 21.3 39.4 68.1 35.2 53.0 **52.5** 22.1 **46.2**


∼ _**2B / 200B tokens**_
_**Transformer**_
_w. RoPE_ 2091 0 234.9 234.9 **9.4** **54.5** 73.3 45.1 59.0 60.8 25.4 52.7
_w. NoPE_ 2091 0 234.9 234.9 16.6 45.1 70.1 42.2 54.1 55.8 26.2 49.7
_w. Gate (FoX)_ 2092 0 239.5 239.5 10.2 53.0 **74.0** 45.6 59.6 62.2 28.0 53.9


Table 17: **Zero-shot results for** ∼ **400M (15B tokens),** ∼ **800M (32B tokens), and** ∼ **2B (200B tokens) models.** Avg. is

the mean over the five commonsense tasks. For fully recurrent baselines, State includes recurrent and convolution caches.

Task details are in Appendix A.2.


**Model** **# Params** **State** **KV Cache** **Total** **Recall tasks** **NIAH-1** **NIAH-2** **NIAH-3**
(M) **numel (M)** SWDE FDA SQuAD 2k 4k 8k 2k 4k 8k 2k 4k 8k


∼ _**400M / 15B tokens**_


∼ _**800M / 32B tokens**_


Table 18: **Retrieval accuracy of fully recurrent baselines.** Same tasks and memory accounting as Table 1, whose Ark

rows are repeated for reference. The GLA and GDN baselines use the expanded configurations of Raven (Appendix A);

State includes their convolution caches.


30



![](../images/source-p30-1.png)

**B.2** **Additional Ablation Details**


**Number of sampled query positions.** Table 10 varies |Q|, the number of query positions drawn with replacement
per sequence for the approximation loss. For |Q| ≥ 1, realized compression (89.25–89.66%) and PPL (12.63–12.65) barely
change, while recall varies without a monotone trend (e.g., FDA 63.2–71.9). With |Q| = 0, the router compresses 99 _._ 76% of
entries and retrieval collapses. We therefore use |Q| = 10, which keeps the approximation loss cheap.


**Block** **architecture.** Table 8 compares which projections receive LoRA, where convolution is applied, and LoRA’s

placement and branch scope, as discussed in Section 6.


31

### **C Extended Implementation Details**

Once routing is fixed, Equation 5 separates into four terms: the numerator and denominator of the exponential branch,

and the numerator and denominator of the linear branch. This section details how each branch computes its two terms

(Appendices C.1 and C.2), how the branches are merged (Appendix C.3), the full prefill and decode algorithms, and the

decode memory-access model (Appendix C.7).


Throughout this section, _𝑞𝑡_ ∈ R _[𝑑][𝑘]_ denotes the query at position _𝑡_ and ( _𝑘_ _𝑗, 𝑣_ _𝑗_ ) ∈ R _[𝑑][𝑘]_ × R _[𝑑][𝑣]_ the key and value at position _𝑗_,
for positions _𝑡, 𝑗_ ∈{1 _, . . .,𝑇_ }. The forget gates _𝑓𝑢_ are those of Equation 3; our parameterization gives _𝑓𝑢_ ∈(0 _,_ 1), so all
log-gates are finite. The linear-branch algorithms additionally handle _𝑓𝑢_ = 0 defensively, which resets the history; the
exponential branch assumes finite log-gates. For finite log-gates, the cumulative log-forget is _𝐿_ ( _𝑡_ ) ≜ [�] _𝑢_ _[𝑡]_ =1 [log] _[ 𝑓][𝑢]_ [with]

_𝐿_ (0) ≜ 0, always evaluated at original positions, so that



_𝑓𝑗_ : _𝑡_ = exp [�] _𝐿_ ( _𝑡_ ) − _𝐿_ ( _𝑗_ ) [�] =


as in Equation 3.


**C.1** **Exponential Branch: Packed Causal Attention**



_𝑡_



_𝑢_ = _𝑗_ +1



_𝑓𝑢,_



We describe the computation of [�]



_𝑗_ ∈ _𝑅_ ( _𝑡_ ) [exp][(] _[𝑞]_ _𝑡_ [⊤]



_𝑡_ [⊤] _[𝑘]_ _[𝑗]_ [)] _[ 𝑓][𝑗]_ [:] _[𝑡]_ _[𝑣]_ _[𝑗]_ [and][ �]



_𝑗_ ∈ _𝑅_ ( _𝑡_ ) [exp][(] _[𝑞]_ _𝑡_ [⊤]



We describe the computation of [�] _𝑗_ ∈ _𝑅_ ( _𝑡_ ) [exp][(] _[𝑞]_ _𝑡_ _[𝑘]_ _[𝑗]_ [)] _[ 𝑓][𝑗]_ [:] _[𝑡]_ _[𝑣]_ _[𝑗]_ [and][ �] _𝑗_ ∈ _𝑅_ ( _𝑡_ ) [exp][(] _[𝑞]_ _𝑡_ _[𝑘]_ _[𝑗]_ [)] _[ 𝑓][𝑗]_ [:] _[𝑡]_ [, the numerator and denominator of]

the exponential branch in Equation 5.


The exponential branch stores only retained entries, packed in original-position order into one-based slots _𝑛_ = 1 _, . . .,_ | _𝑅_ ( _𝑇_ )|.
Slot _𝑛_ holds ( _𝑝𝑛,𝑘𝑝𝑛, 𝑣𝑝𝑛_ ), where _𝑝𝑛_ is the original position of the _𝑛_ -th retained entry; slots beyond | _𝑅_ ( _𝑇_ )| are padding. As
in Section 3.1, _𝑅_ ( _𝑡_ ) = { _𝑗_ : _𝑟_ ( _𝑥_ _𝑗_ ) = 1 _,_ _𝑗_ ≤ _𝑡_ } denotes the retained set. Without routing ( _𝑟_ ≡ 1), _𝑝𝑛_ = _𝑛_ and this reduces to

contiguous forgetting attention [Lin et al., 2025].


**Mathematical formulation.** The exponential branch’s normalized output is




_𝑞_ [⊤]



_𝑜𝑡_ [exp] =




_𝑛_ : _𝑝𝑛_ ≤ _𝑡_ [exp]




      -       
_𝑛_ : _𝑝𝑛_ ≤ _𝑡_ [exp] _𝑞𝑡_ [⊤] _[𝑘][𝑝]_ _𝑛_ [+] _[𝐿]_ [(] _[𝑡]_ [) −] _[𝐿]_ [(] _[𝑝][𝑛]_ [)] _𝑣𝑝𝑛_


       -        
- _𝑛_ : _𝑝𝑛_ ≤ _𝑡_ [exp] _𝑞𝑡_ [⊤] _[𝑘][𝑝]_ _𝑛_ [+] _[𝐿]_ [(] _[𝑡]_ [) −] _[𝐿]_ [(] _[𝑝][𝑛]_ [)]



_𝑡_ _[𝑘][𝑝]_ _𝑛_ [+] _[𝐿]_ [(] _[𝑡]_ [) −] _[𝐿]_ [(] _[𝑝][𝑛]_ [)]




_𝑞_ [⊤]



_𝑡_ _[𝑘][𝑝]_ _𝑛_ [+] _[𝐿]_ [(] _[𝑡]_ [) −] _[𝐿]_ [(] _[𝑝][𝑛]_ [)]



_._ (10)




**Implementation.** The forward and backward passes follow Lin et al. [2025], which implements forgetting attention
with the same _𝐿_ ( _𝑡_ ) − _𝐿_ ( _𝑝𝑛_ ) logit offset and differentiates through the cumulative sum _𝐿_ to obtain gradients for log _𝑓_ . Our

Triton kernel differs in one respect: FoX assumes contiguous keys (slot _𝑛_ holds position _𝑛_ ), whereas here only retained

entries are stored, so slot _𝑛_ may hold any original position _𝑝𝑛_ . Packing (Algorithm 1) uses one prefix scan over the routing

mask per KV group and produces four pieces of metadata, as in Section 4.1:


(i) the original position _𝑝𝑛_ of each slot;


(ii) for each query position _𝑡_, the number of retained keys at or before it, | _𝑅_ ( _𝑡_ )|, which gives its causal frontier: slot _𝑛_ is

causal for query _𝑡_ if and only if _𝑛_ ≤| _𝑅_ ( _𝑡_ )|;


(iii) the number of retained keys | _𝑅_ ( _𝑇_ )| in the KV group, used to mask padding slots;


(iv) the cumulative log-forget _𝐿_ ( _𝑝𝑛_ ) of each slot, stored at packing time and reused as the decay offset.


Query heads in a KV group share these metadata. In training, the forward Triton kernel reuses the same counts but gathers

_𝐿_ ( _𝑝𝑛_ ) from the cumulative log-forget timeline rather than storing it at packing time; the backward one compares positions
directly ( _𝑝𝑛_ ≤ _𝑡_ ). Because slots are sorted by position, key tiles entirely beyond a query tile’s causal frontier are skipped,

interior tiles are fully causal and need no per-pair comparison, and only boundary tiles are masked (Figure 5).


32

**(a) Exponential branch**



�������




_𝑞_ 1

_𝑞_ 2

_𝑞_ 3

_𝑞_ 4

_𝑞_ 5



_𝑞_ 1

_𝑞_ 2

_𝑞_ 3

_𝑞_ 4

_𝑞_ 5



�������




exp [�] _𝑞_ 1 [⊤]



exp [�] _𝑞_ 4 [⊤]

exp [�] _𝑞_ 5 [⊤]



3 [⊤] _[𝑘]_ [1] - exp [�] _𝑞_ 3 [⊤]

4 [⊤] _[𝑘]_ [1] - exp [�] _𝑞_ 4 [⊤]

5 [⊤] _[𝑘]_ [1] - exp [�] _𝑞_ 5 [⊤]



3 [⊤] _[𝑘]_ [3] 
4 [⊤] _[𝑘]_ [3] 
5 [⊤] _[𝑘]_ [3] 


⊙



**(b) Linear branch**


0 0 0
_𝜙_ ( _𝑞_ 2) [⊤] _𝜙_ ( _𝑘_ 2) 0 0
_𝜙_ ( _𝑞_ 3) [⊤] _𝜙_ ( _𝑘_ 2) 0 0
_𝜙_ ( _𝑞_ 4) [⊤] _𝜙_ ( _𝑘_ 2) _𝜙_ ( _𝑞_ 4) [⊤] _𝜙_ ( _𝑘_ 4) 0

�������

_𝜙_ ( _𝑞_ 5) [⊤] _𝜙_ ( _𝑘_ 2) _𝜙_ ( _𝑞_ 5) [⊤] _𝜙_ ( _𝑘_ 4) _𝜙_ ( _𝑞_ 5) [⊤] _𝜙_ ( _𝑘_ 5)�


_𝑘_ 2 _𝑘_ 4 _𝑘_ 5



0 0 0

1 0 0

_𝑓_ 2:3 0 0

_𝑓_ 2:4 1 0

�������

_𝑓_ 2:5 _𝑓_ 4:5 1 

_𝑘_ 2 _𝑘_ 4 _𝑘_ 5



exp [�] _𝑞_ 1 [⊤] _[𝑘]_ [1] - 0

exp [�] _𝑞_ 2 [⊤] _[𝑘]_ [1] - 0



exp [�] _𝑞_ 2 [⊤] _[𝑘]_ [1] - 0

exp [�] _𝑞_ 3 [⊤] _[𝑘]_ [1] - exp [�] _𝑞_




[�] _𝑞_ 2 _[𝑘]_ [1] - 0

[�] _𝑞_ 3 [⊤] _[𝑘]_ [1] - exp [�] _𝑞_ 3 [⊤] _[𝑘]_ [3] 
[�] _𝑞_ 4 [⊤] _[𝑘]_ [1] - exp [�] _𝑞_ 4 [⊤] _[𝑘]_ [3] - �������

[�] _𝑞_ 5 [⊤] _[𝑘]_ [1] - exp [�] _𝑞_ 5 [⊤] _[𝑘]_ [3] - 

_𝑘_ 1 _𝑘_ 3



1 0

_𝑓_ 1:2 0

_𝑓_ 1:3 1

_𝑓_ 1:4 _𝑓_ 3:4

�������

_𝑓_ 1:5 _𝑓_ 3:5 

_𝑘_ 1 _𝑘_ 3



�������




�������




⊙



Figure 8: **The two memory branches for** _𝑇_ = 5 **and** _𝑟_ = [1 _,_ 0 _,_ 1 _,_ 0 _,_ 0] **. (a)** The exponential branch reads retained keys _𝑘_ 1
and _𝑘_ 3. **(b)** The linear branch summarizes _𝑘_ 2, _𝑘_ 4, and _𝑘_ 5. Both use decay products evaluated at the original positions. Here
_𝑓𝑖_ : _𝑗_ = [�] _𝑢_ _[𝑗]_ = _𝑖_ +1 _[𝑓][𝑢]_ [, as in Equation][ 3][.]


**Forgetting matrix.** For _𝑇_ = 5 with routing _𝑟_ = [1 _,_ 0 _,_ 1 _,_ 0 _,_ 0] (Figure 2), the exponential branch stores only the retained
keys _𝑘_ 1 and _𝑘_ 3 ( _𝑝_ 1 = 1, _𝑝_ 2 = 3). Each decay term covers the full distance from the key’s original position to the query,

including the forget gates of positions assigned to the linear kernel (Figure 8).


**C.2** **Linear Branch: Log-Space Chunkwise Recurrence**


We describe the computation of _𝑆𝑡_ [⊤] _[𝜙]_ [(] _[𝑞][𝑡]_ [)] [and] _[ 𝜙]_ [(] _[𝑞][𝑡]_ [)][⊤] _[𝑧][𝑡]_ [, the numerator and denominator of the linear branch in Equation][ 5][.]

Let _𝑅_ [¯] ( _𝑡_ ) = [ _𝑡_ ] \ _𝑅_ ( _𝑡_ ) denote the entries up to _𝑡_ assigned to the linear kernel.


**Mathematical formulation.** The formulation mirrors Equation 10, with the exponential kernel replaced by the linear
kernel _𝜙_ ( _𝑞_ ) [⊤] _𝜙_ ( _𝑘_ ) (Item 2; default _𝜙_ = 1 + elu):



_𝑜𝑡_ [lin] =




_𝑗_ ∈ _𝑅_ [¯] ( _𝑡_ ) _[𝜙]_ [(] _[𝑞][𝑡]_ [)][⊤] _[𝜙]_ [(] _[𝑘]_ _[𝑗]_ [)] _[ 𝑓][𝑗]_ [:] _[𝑡]_ _[𝑣]_ _[𝑗]_

 _𝑗_ ∈ _𝑅_ [¯] ( _𝑡_ ) _[𝜙]_ [(] _[𝑞][𝑡]_ [)][⊤] _[𝜙]_ [(] _[𝑘]_ _[𝑗]_ [)] _[ 𝑓][𝑗]_ [:] _[𝑡]_



= _[𝑆]_ _𝑡_ [⊤] _[𝜙]_ [(] _[𝑞][𝑡]_ [)]

_𝜙_ ( _𝑞𝑡_ ) [⊤] _𝑧𝑡_



_._ (11)



As in Section 4, the recurrent state is stored per feature _𝑑_ as the normalized value mean _𝑉_ [¯] _𝑡,𝑑_ = _𝑆𝑡,𝑑_ / _𝑧𝑡,𝑑_ and the log-mass
log _𝑧𝑡,𝑑_ . For each query, the branch returns _𝑜𝑡_ [lin] and its log-mass log _𝑍𝑡_ [lin] = log [�] _𝜙_ ( _𝑞𝑡_ ) [⊤] _𝑧𝑡_ �. The three prefill stages are shown


in Figure 6 and given in full in Appendix C.5.



_𝑡_ [lin] = log [�] _𝜙_ ( _𝑞𝑡_ ) [⊤] _𝑧𝑡_



_𝑡_ [lin] and its log-mass log _𝑍𝑡_ [lin]



**No metadata.** Unlike the exponential branch, the linear branch uses no packing metadata: its inputs are queries, keys,
values, forget gates, and the routing mask. Retained entries are excluded by setting their key log-features to −∞ in the

Triton kernels, so their weights vanish after exponentiation; values are unchanged.


**Forgetting** **matrix.** For the same example ( _𝑇_ = 5, _𝑟_ = [1 _,_ 0 _,_ 1 _,_ 0 _,_ 0]), the linear branch reads the keys _𝑘_ 2, _𝑘_ 4, and _𝑘_ 5

assigned to the linear kernel through the recurrent state. Each decay term runs from the key’s position to the query and

includes the forget gates of retained positions (Figure 8).


**Implementation.** The Triton kernels receive the routing mask separately and set the key log-features of retained entries
to −∞. This is equivalent to the masked key features _𝜙_ ( _𝑘_ _𝑗_ ) = (1 − _𝑟_ _𝑗_ ) _𝜙_ ( _𝑘_ _𝑗_ ) of Section 4. Because the masked key factor is

[�]
zero, the feature–value update _𝜙_ [�] ( _𝑘_ _𝑗_ ) _𝑣_ [⊤] _𝑗_ [also vanishes without modifying] _[ 𝑣]_ _[𝑗]_ [. The mask is shared by all query heads in a KV]

group. The forget gates remain on the full timeline, so a retained entry still contributes its gate to the decay between entries

assigned to the linear kernel. Queries remain dense because every position reads the linear history. The linear branch is

therefore a standard gated linear-attention recurrence over the contiguous sequence, with no gap-aware indexing.


**C.3** **Branch Combination**



For query _𝑡_, each branch returns its normalized output and log-mass, ( _𝑜_ [exp]



_𝑡_ [exp] _,_ log _𝑍𝑡_ [exp]



_𝑡_ ) and ( _𝑜𝑡_ [lin]



_𝑡_ [lin] _[,]_ [ log] _[𝑍]_ _𝑡_ [lin]



_𝑡_ [lin][)][, where] _[ 𝑍]_ _𝑡_ [exp]



For query _𝑡_, each branch returns its normalized output and log-mass, _𝑜𝑡_ _,_ log _𝑍𝑡_ and _𝑜𝑡_ _[,]_ [ log] _[𝑍]_ _𝑡_ [, where] _[ 𝑍]_ _𝑡_ and

_𝑍_ [lin] are the two branch denominators in Equation 5. The branch-normalized outputs in Equation 10 and Equation 11 are



_𝑡_ are the two branch denominators in Equation 5. The branch-normalized outputs in Equation 10 and Equation 11 are



33

therefore intermediate quantities. The final output is the merge of Section 4.3,



_𝑡_ [exp] - _𝑐𝑡_ _[,]_ _𝑐𝑡_ = max [�] log _𝑍𝑡_ [lin]



_𝑡_



_𝑡_ [exp] _,_ _𝑤𝑡_ _[𝛽]_



_𝑒_ [log] _[𝑍]_ _𝑡_ _[𝛽]_
_𝑡_ _[𝛽]_ [=]

[lin]



_𝑒_ [log] _[𝑍]_ _𝑡_ [lin]



_𝑡_ [lin] [−] _[𝑐][𝑡]_ + _𝑒_ [log] _[𝑍]_ _𝑡_ [exp]



_𝑡_ [−] _[𝑐][𝑡]_



_𝑜𝑡_ = _𝑤_ [lin]



_𝑡_ [lin] _[𝑜]_ _𝑡_ [lin]



_𝑡_ [lin] + _𝑤𝑡_ [exp]



_𝑡_ [exp] _𝑜𝑡_ [exp] _,_



_𝑡_ [lin] _[,]_ [ log] _[𝑍]_ _𝑡_ [exp]




- _,_ (12)



for _𝛽_ ∈{lin _,_ exp}. This equals the sum of the two numerators divided by the combined denominator. Subtracting _𝑐𝑡_ keeps

both exponents non-positive, and no denominator floor is added.


Empty branches are handled explicitly: a branch with no contributing keys has log-mass −∞ and receives zero weight, so

when only one branch has positive mass, its normalized output is returned directly. Both branches can have zero mass only

with feature maps that are not strictly positive, never with the default 1 + elu. In that case the output and its gradients

through the merge are defined to be zero.


**C.4** **Packed Softmax Prefill Algorithms**


Algorithms 1 and 2 give packing and tiled attention for the exponential branch during prefill. Batch indices are suppressed; _ℎ_

indexes query heads and _𝜅_ ( _ℎ_ ) is the corresponding KV group. The router decision _𝑟_ _𝑗,𝜅_ = 1 marks a retained entry, and _𝐿𝜅_ ( _𝑡_ )

denotes the cumulative log-forget; the algorithms suppress _𝜅_ . The prefix differences below assume finite log-gates, which

our gate parameterization guarantees ( _𝑓𝑡_ ∈(0 _,_ 1)); the exponential branch therefore needs no reset handling. Positions and
packed slots are one-based, and _𝑡_ 0 is the original position of the first query ( _𝑡_ 0 = 1 for full-sequence prefill). Query tiles I
contain up to _𝐵𝑄_ consecutive query rows, and key tiles J contain up to _𝐵𝐾_ consecutive packed slots.


Packing preserves original-position order, so slot _𝑛_ is causal for query position _𝑡_ if and only if _𝑛_ ≤ _𝑐𝜅_ ( _𝑡_ ), the number of

retained keys at or before _𝑡_ . Query heads reuse the packing metadata of their KV group. The Triton kernel processes fully

causal and boundary tiles in separate loops; the conditional in Algorithm 2 expresses this division compactly. Exponentials

are written in natural-log form; the Triton kernel uses the equivalent base-two form.


**Algorithm 1** Packed attention prefill: packing and metadata (per KV group)

**Require:** Keys _𝑘_ _𝑗_, values _𝑣_ _𝑗_, router decisions _𝑟_ _𝑗_, cumulative log-forget _𝐿_ ( _𝑗_ ), _𝑗_ = 1 _, . . .,𝑇_
**Ensure:** Packed _𝐾_ [pack] _,𝑉_ [pack] ; metadata _𝑝𝑛_, _𝑐_ ( _𝑡_ ), _𝑁_, _𝐿𝑛_ [pack]

1: _𝑐_ ( _𝑡_ ) ← [�] _𝑗_ ≤ _𝑡_ _[𝑟]_ _𝑗_ [for] _[ 𝑡]_ [=][ 1] _[, . . .,𝑇]_ [;] _[𝑁]_ [←] _[𝑐]_ [(] _[𝑇]_ [)] _⊲_ Prefix scan: causal frontiers and padding mask
2: **for all** _𝑗_ with _𝑟_ _𝑗_ = 1 **in parallel do**



3: _𝑛_ ← _𝑐_ ( _𝑗_ ); ( _𝐾𝑛_ [pack]



_𝑛_ [pack] _,𝑉𝑛_ [pack]



_𝑛_ [pack] _, 𝑝𝑛, 𝐿𝑛_ [pack]



3: _𝑛_ ← _𝑐_ ( _𝑗_ ); ( _𝐾𝑛_ _,𝑉𝑛_ _, 𝑝𝑛, 𝐿𝑛_ ) ←( _𝑘_ _𝑗, 𝑣_ _𝑗, 𝑗, 𝐿_ ( _𝑗_ )) _⊲_ Original order is preserved

4: **end for**



**Algorithm 2** Packed attention prefill: tiled attention with forgetting



**Require:** Queries _𝑞𝑖,ℎ_ at positions _𝑡𝑖_ = _𝑡_ 0 + _𝑖_ - 1 (1/ ~~[√]~~ _𝑑𝑘_ absorbed) and their log-forget _𝐿_ ( _𝑡𝑖_ ); output of Algorithm 1 for the KV group of _ℎ_
**Ensure:** Exponential-branch outputs _𝑜_ [exp] [and log-masses log] _[𝑍]_ [exp]




[exp]

_𝑖,ℎ_ [and log-masses log] _[𝑍]_ _𝑖,ℎ_ [exp]



_𝑖,ℎ_ _𝑖,ℎ_

1: **for all** query heads _ℎ_ and query tiles I **in parallel do**
2: _𝑛𝑖_ ← _𝑐_ ( _𝑡𝑖_ ) for _𝑖_ ∈I (0 for padded rows); _𝑚𝑖_ ←−∞; _𝑍𝑖_ ← 0; _𝑈𝑖_ ← 0
3: **for** key tiles J ⊆{1 _, . . ., 𝑁_ } with min J ≤ max _𝑖_ _𝑛𝑖_, in order **do** _⊲_ Skip future tiles



4: _𝐴𝑖𝑛_ ← _𝑞_ [⊤]



_𝑛_ [pack] + _𝐿_ ( _𝑡𝑖_ ) − _𝐿𝑛_ [pack]



_𝑖,ℎ_ [⊤] _[𝐾]_ _𝑛_ [pack]



4: _𝐴𝑖𝑛_ ← _𝑞𝑖,ℎ_ _[𝐾]_ _𝑛_ + _𝐿_ ( _𝑡𝑖_ ) − _𝐿𝑛_ for _𝑖_ ∈I, _𝑛_ ∈J

5: **if** max J _>_ min _𝑖_ _𝑛𝑖_ **then** _𝐴𝑖𝑛_ ←−∞ where _𝑛_ _> 𝑛𝑖_ _⊲_ Mask boundary tiles only
6: _𝑚_ ˜ _𝑖_ ← max _𝑛_ _𝐴𝑖𝑛_ ; _𝑝𝑖𝑛_ ← exp( _𝐴𝑖𝑛_ - _𝑚_ ˜ _𝑖_ ) _⊲_ Rows with _𝑚_ ˜ _𝑖_ = −∞ are skipped
7: _𝑚_ [′] [←] [max][(] _[𝑚]_ _[,]_ _[𝑚]_ [˜] [)][;] _[𝛼]_ [←] [exp][(] _[𝑚]_ [−] _[𝑚]_ [′][)][;] _[𝛽]_ [←] [exp][(] _[𝑚]_ [˜] [−] _[𝑚]_ [′][)]



_𝑖_ [′] [←] [max][(] _[𝑚][𝑖][,]_ _[𝑚]_ [˜] _[𝑖]_ [)][;] _[𝛼][𝑖]_ [←] [exp][(] _[𝑚][𝑖]_ [−] _[𝑚]_ _𝑖_ [′]



_𝑖_ [′][)][;] _[𝛽][𝑖]_ [←] [exp][(] _[𝑚]_ [˜] _[𝑖]_ [−] _[𝑚]_ _𝑖_ [′]



_𝑖_ [)]



8: _𝑈𝑖_ ← _𝛼𝑖𝑈𝑖_ + _𝛽𝑖_



8: _𝑈𝑖_ ← _𝛼𝑖𝑈𝑖_ + _𝛽𝑖_ - _𝑛_ _[𝑝]_ _𝑖𝑛_ _[𝑉]_ _𝑛_ _⊲_ _𝑝_ cast to dtype( _𝑉_ ); FP32 accumulation

9: _𝑍𝑖_ ← _𝛼𝑖𝑍𝑖_ + _𝛽𝑖_ - _[𝑝]_ _𝑖𝑛_ [;] _[𝑚]_ _𝑖_ [←] _[𝑚]_ [′]




- _𝑛_ _[𝑝]_ _𝑖𝑛_ _[𝑉]_ _𝑛_ [pack]




- _𝑛_ _[𝑝]_ _𝑖𝑛_ [;] _[𝑚]_ _𝑖_ [←] _[𝑚]_ [′]



_𝑖_
10: **end for**
11: ( _𝑜_ [exp] _[,]_ [ log] _[𝑍]_ [exp][)] [←(] _[𝑈][𝑖]_ [/] _[𝑍][𝑖][,]_ _[𝑚][𝑖]_ [+][ log]




[exp]

_𝑖,ℎ_ _[,]_ [ log] _[𝑍]_ _𝑖,ℎ_ [exp]



11: ( _𝑜𝑖,ℎ_ _[,]_ [ log] _[𝑍]_ _𝑖,ℎ_ [)] [←(] _[𝑈][𝑖]_ [/] _[𝑍][𝑖][,]_ _[𝑚][𝑖]_ [+][ log] _[𝑍][𝑖]_ [)][, or] [(][0] _[,]_ [ −∞)][ if] _[ 𝑍][𝑖]_ [=][ 0]

12: **end for**



34

**C.5** **Log-Space Linear Prefill Algorithms**


Algorithms 4 to 6 give the linear branch’s forward pass. Batch and head indices are suppressed: summaries and states are

per KV group, and scores and outputs are per query head. The router decision _𝑟𝑖_ = 1 marks a retained entry, whose key
is masked out of the linear branch. Prefixes Λ _𝑐,𝑖_ and reset counts _𝐸𝑐,𝑖_ are stored separately for each chunk, including its
starting boundary. For positions _𝑗_ ≤ _𝑖_ in chunk _𝑐_ (including that boundary), write Δ [(] _𝑗_ _[𝑐]_ → [)] _𝑖_ [for the reset-safe analogue of][ Δ] _[𝑗]_ [→] _[𝑖]_

(Section 4). Reset handling is defensive: the gate parameterization always gives _𝑓𝑡_ ∈(0 _,_ 1). Local scores are shown for

clarity; the Triton kernels never materialize them. All three stages combine normalized values and log-masses with the

stable merge of Algorithm 3, which also serves decode (Appendix C.6).


**Algorithm 3** Stable merge of normalized values and log-masses



1: **function** Merge({( _𝑥_ _𝑗,𝑎_ _𝑗_ )} _𝑗_ ) _⊲_ Values _𝑥_ _𝑗_ with log-masses _𝑎_ _𝑗_
2: **if** _𝑎_ _𝑗_ = −∞ for all _𝑗_ **then return** (0 _,_ −∞) _⊲_ Empty contribution
3: _𝑚_ ← max _𝑗_ _𝑎_ _𝑗_ ; _𝑤_ _𝑗_ ← exp( _𝑎_ _𝑗_ - _𝑚_ ); _𝑍_ ← [�] _[𝑤]_ _𝑗_



3: _𝑚_ max _𝑗_ _𝑎_ _𝑗_ ; _𝑤_ _𝑗_ exp _𝑎_ _𝑗_ _𝑚_ ; _𝑍_ _𝑗_ _[𝑤]_ _𝑗_

4: **return** [��] _𝑗_ [(] _[𝑤]_ _𝑗_ [/] _[𝑍]_ [)] _[ 𝑥]_ _𝑗_ _[,]_ _[𝑚]_ [+][ log] _[𝑍]_ [�]



4: **return** [��] _𝑗_ [(] _[𝑤]_ _𝑗_ [/] _[𝑍]_ [)] _[ 𝑥]_ _𝑗_ _[,]_ _[𝑚]_ [+][ log] _[𝑍]_ [�] _⊲_ Convex combination; never forms _𝑥𝑖_ - _𝑥_ _𝑗_

5: **end function**
LSE _𝑗_ _𝑎_ _𝑗_ denotes the second output, _𝑚_ + log _𝑍_ (or −∞).



**Algorithm 4** Log-space linear prefill: local scores and chunk summaries

**Require:** Log-features log _𝜙_ ( _𝑞𝑖_ ), log _𝜙_ ( _𝑘𝑖_ ); values _𝑣𝑖_ ; router decisions _𝑟𝑖_ ; log-gates _𝑔𝑖_ ; chunks C _𝑐_ = { _𝑢_ + 1 _, . . ., 𝑣_ }
**Ensure:** Local log-scores _𝐴𝑡𝑗_ ; decay Δ [(] _[𝑐]_ [)] ; local states ( _𝑉_ [¯] _𝑐,_ log _𝑧𝑐_ [loc][)]



1: log _𝜙_ [˜] ( _𝑘𝑖_ ) ← log _𝜙_ ( _𝑘𝑖_ ) if _𝑟𝑖_ = 0, else −∞ _⊲_ Mask keys, not gates
2: **for all** chunks _𝑐_ **in parallel do**
3: _𝐸𝑐,𝑖_ ← #{ _𝑗_ ∈( _𝑢,𝑖_ ] : _𝑔𝑗_ = −∞}; Λ _𝑐,𝑖_ ← [�] _𝑗_ ∈( _𝑢,𝑖_ ] _,𝑔𝑗_ _>_ −∞ _[𝑔]_ _𝑗_ _⊲_ Compensated prefix sum



4: Δ _𝑠_ [(] _[𝑐]_ → [)] _𝑡_ [←] [Λ] _[𝑐,𝑡]_ [−] [Λ] _[𝑐,𝑠]_ [if] _[ 𝑠]_ [≤] _[𝑡]_ [and] _[ 𝐸][𝑐,𝑠]_ [=] _[ 𝐸][𝑐,𝑡]_ [, else][ −∞]



5: _𝐴𝑡𝑗_ ← LSE _𝑑_



�log _𝜙_ ( _𝑞𝑡_ ) _𝑑_ + log _𝜙_ ˜( _𝑘_ _𝑗_ ) _𝑑_ - + Δ( _𝑗𝑐_ →) _𝑡_ [for] _[ 𝑡, 𝑗]_ [∈C] _[𝑐]_



_𝑐,𝑑_ [loc][)] [←] [Merge][({(] _[𝑣]_ _[𝑗][,]_ [log] _[𝜙]_ [˜][(] _[𝑘]_ _[𝑗]_ [)] _[𝑑]_ [+][ Δ][(] _𝑗_ _[𝑐]_ [)]



6: ( _𝑉_ [¯] _𝑐,𝑑,_ log _𝑧𝑐,𝑑_ [loc][)] [←] [Merge][({(] _[𝑣]_ _[𝑗][,]_ [log] _[𝜙]_ [˜][(] _[𝑘]_ _[𝑗]_ [)] _[𝑑]_ [+][ Δ] _𝑗_ → _𝑣_ [)}] _[𝑗]_ [∈C] _𝑐_ [)][ for each feature] _[ 𝑑]_

7: **end for**



6: ( _𝑉_ [¯] _𝑐,𝑑,_ log _𝑧_ [loc]



**Algorithm 5** Log-space linear prefill: cross-chunk state scan



**Require:** Local states and Δ [(] _[𝑐]_ [)] from Algorithm 4; chunks C _𝑐_ = { _𝑢_ + 1 _, . . ., 𝑣_ }; initial state ( _𝑉_ [¯] [acc]



**Require:** Local states and Δ _[𝑐]_ from Algorithm 4; chunks C _𝑐_ = { _𝑢_ + 1 _, . . ., 𝑣_ }; initial state ( _𝑉_ [¯] 0 [acc] _,_ log _𝑧_ 0 [acc][)][, or][ (][0] _[,]_ [ −∞)][ if empty]

**Ensure:** Incoming boundary state of every chunk; final state ( _𝑉_ [¯] [acc] _[,]_ [ log] _[𝑧]_ [acc][)]



0 [acc] _,_ log _𝑧_ 0 [acc]



**Ensure:** Incoming boundary state of every chunk; final state ( _𝑉_ [¯] _𝑁_ [acc] _[,]_ [ log] _[𝑧]_ _𝑁_ [acc][)]

1: **for all** features _𝑑_ **in parallel do**
2: **for** _𝑐_ = 1 _, . . ., 𝑁_ **do** _⊲_ Sequential across chunks
3: Save ( _𝑉_ [¯] [acc] _[,]_ [ log] _[𝑧]_ [acc] [)] [as the incoming state of chunk] _[ 𝑐]_




[acc]

_𝑁_ _[,]_ [ log] _[𝑧]_ _𝑁_ [acc]




[acc] [as the incoming state of chunk] _[ 𝑐]_

_𝑐_ −1 _,𝑑_ [)]




[acc]

_𝑐_ −1 _,𝑑_ _[,]_ [ log] _[𝑧]_ _𝑐_ [acc] 


4: ( _𝑉_ [¯] _𝑐,𝑑_ [acc] _[,]_ [ log] _[𝑧]_ _𝑐,𝑑_ [acc][)] [←] [Merge][((] _[𝑉]_ [ ¯] _𝑐_ [acc] −1 _,𝑑_ _[,]_ [log] _[𝑧]_ _𝑐_ [acc] −1 _,𝑑_ [+][ Δ] _𝑢_ → _𝑣_ [)] _[,]_ [(] _[𝑉]_ [ ¯] _𝑐,𝑑_ _[,]_ [log] _[𝑧]_ _𝑐,𝑑_ [loc][))]

5: **end for**
6: **end for**



4: ( _𝑉_ [¯] [acc]



_𝑐,𝑑_ [acc][)] [←] [Merge][((] _[𝑉]_ [ ¯] _𝑐_ [acc] −1



_𝑐_ [acc] −1 _,𝑑_ [+][ Δ] _𝑢_ [(] _[𝑐]_ [)]




[acc]

_𝑐,𝑑_ _[,]_ [ log] _[𝑧]_ _𝑐,𝑑_ [acc]




[acc] [log] _[𝑧]_ [acc]

_𝑐_ −1 _,𝑑_ _[,]_ _𝑐_ 


_𝑢_ → _𝑣_ [)] _[,]_ [(] _[𝑉]_ [ ¯] _𝑐,𝑑_ _[,]_ [log] _[𝑧]_ [loc]



**Algorithm 6** Log-space linear prefill: fused query readout



**Require:** Local log-scores _𝐴𝑡𝑗_ and Δ [(] _[𝑐]_ [)] ; chunks C _𝑐_ = { _𝑢_ + 1 _, . . ., 𝑣_ }; incoming boundary states; query log-features; values _𝑣_ _𝑗_ ; _𝑠_ linear =



_𝑡𝑗_

1/ ~~[√]~~ _𝑑𝑘_
**Ensure:** Linear-branch outputs _𝑜𝑡_ [lin]



_𝑡_ [lin] and log-masses log _𝑍𝑡_ [lin]



_𝑡_ _𝑡_

1: **for all** chunks _𝑐_ and queries _𝑡_ ∈C _𝑐_ **in parallel do**



_𝑐_ [acc] −1 _,𝑑_ [+][ Δ] _𝑢_ [(] _[𝑐]_ [)]



2: _𝜂𝑡,𝑑_ ← log _𝜙_ ( _𝑞𝑡_ ) _𝑑_ + log _𝑧_ [acc]



_𝑢_ → _𝑡_ [for each feature] _[ 𝑑]_ _⊲_ Boundary state



3: ( _𝑜_ [lin]



_𝑡_ [lin][)] [←] [Merge][({(] _[𝑉]_ [ ¯] [acc]



_𝑡_ [lin] _[,]_ [ log] _[𝑍]_ _𝑡_ [lin]




[acc] _⊲_ One shared scale

_𝑐_ −1 _,𝑑_ _[,𝜂][𝑡,𝑑]_ [)}] _[𝑑]_ [∪{(] _[𝑣]_ _[𝑗][,𝐴][𝑡𝑗]_ [)}] _[𝑗]_ [∈C] _[𝑐]_ [)]



4: log _𝑍𝑡_ [lin] ← log _𝑍𝑡_ [lin] + log _𝑠_ linear

5: **end for**



_𝑡_ [lin] ← log _𝑍𝑡_ [lin]



4: log _𝑍_ [lin]



35

**C.6** **Log-Space Decode Algorithms**


These algorithms implement the decode step of Section 4.4: an entry with _𝑟𝑡_ = 0 updates the recurrent state, an entry with
_𝑟𝑡_ = 1 is appended to the KV cache, and every query reads both memories. For the linear branch, decode replaces the

local-summary and cross-chunk stages of Appendix C.5 with one state update per token, which every query head in the

KV group reads immediately. Batch and KV-group indices are suppressed; _ℎ_ indexes the query heads of the KV group. For

each feature _𝑑_, the recurrent state stores a normalized value mean _𝑉_ [¯] _𝑡,𝑑_ and a scalar log-mass log _𝑧𝑡,𝑑_ . The stable merge of

Algorithm 3 is used for the state update, the query readout in Algorithm 7, and the final merge of the two branches.



**Algorithm 7** Log-space linear decode: fused state update and readout



**Require:** State ( _𝑉_ [¯] _𝑑,_ log _𝑧𝑑_ ), or (0 _,_ −∞) if empty; log _𝜙_ ( _𝑞𝑡,ℎ_ ), log _𝜙_ ( _𝑘𝑡_ ), _𝑣𝑡_ ; _𝑟𝑡_ ; _𝑔𝑡_ = log _𝑓𝑡_ ; _𝑠_ linear = 1/ ~~[√]~~ _𝑑𝑘_
**Ensure:** Updated state; outputs _𝑜_ [lin] [and log-masses log] _[𝑍]_ [lin]




[lin]

_𝑡,ℎ_ [and log-masses log] _[𝑍]_ _𝑡,ℎ_ [lin]



_𝑡,ℎ_ _𝑡,ℎ_

1: **for all** features _𝑑_ **in parallel do**
2: _𝑏𝑑_ ← log _𝜙_ ( _𝑘𝑡_ ) _𝑑_ if _𝑟𝑡_ = 0, else −∞ _⊲_ Insert only entries routed to the linear kernel
3: ( _𝑉_ [¯] _𝑑,_ log _𝑧𝑑_ ) ← Merge(( _𝑉_ [¯] _𝑑,_ log _𝑧𝑑_ + _𝑔𝑡_ ) _,_ ( _𝑣𝑡,𝑏𝑑_ )) _⊲_ In place; skip the store of _𝑉_ [¯] _𝑑_ if unchanged
4: **end for**
5: **for all** query heads _ℎ_ of the KV group **in parallel do**
6: ( _𝑜_ [lin] _[,]_ [ log] _[𝑍]_ [lin][)] [←] [Merge][({(] _[𝑉]_ [ ¯] _[𝑑][,]_ [log] _[𝜙]_ [(] _[𝑞][𝑡,ℎ]_ [)] _[𝑑]_ [+][ log] _[𝑧][𝑑]_ [)}] _[𝑑]_ [)]



_𝑡,ℎ_ [lin][)] [←] [Merge][({(] _[𝑉]_ [ ¯] _[𝑑][,]_ [log] _[𝜙]_ [(] _[𝑞][𝑡,ℎ]_ [)] _[𝑑]_ [+][ log] _[𝑧][𝑑]_ [)}] _[𝑑]_ [)]




[lin]

_𝑡,ℎ_ _[,]_ [ log] _[𝑍]_ _𝑡,ℎ_ [lin]



7: log _𝑍_ [lin]

_𝑡,ℎ_ [←] [log] _[𝑍]_ _𝑡,ℎ_ [lin] [+][ log] _[𝑠]_ [linear]

8: **end for**




[lin]

_𝑡,ℎ_ [←] [log] _[𝑍]_ _𝑡,ℎ_ [lin]



7: log _𝑍_ [lin]



**KV-cache append and exponential-branch attention.** Algorithm 8 advances the decay metadata on every token,
appends the current entry to the KV cache when _𝑟𝑡_ = 1, and scans the retained keys using online softmax. Appending

before the scan gives the current entry zero log-decay. Each retained entry stores its key, value, original position _𝑝_ _𝑗_, and
cumulative log-forget _𝐿_ ( _𝑝_ _𝑗_ ). For an empty cache, initialize R = ∅ and _𝐿_ = 0. The cumulative log-forget advances by a

plain FP32 sum; there are no reset epochs or compensated summation in the KV cache. Both branches use the same finite

log-gate _𝑔𝑡_ = log _𝑓𝑡_ .



**Algorithm 8** Decode: KV-cache append and exponential-branch attention



**Require:** Queries _𝑞𝑡,ℎ_ (1/ ~~[√]~~ _𝑑𝑘_ absorbed); _𝑘𝑡_, _𝑣𝑡_ ; _𝑟𝑡_ ; _𝑔𝑡_ = log _𝑓𝑡_ ; KV cache R of ( _𝑘_ _𝑗, 𝑣_ _𝑗, 𝑝_ _𝑗, 𝐿_ ( _𝑝_ _𝑗_ )); _𝐿_ = _𝐿_ ( _𝑡_ - 1)
**Ensure:** Updated R and _𝐿_ = _𝐿_ ( _𝑡_ ); outputs _𝑜_ [exp] [and log-masses log] _[𝑍]_ [exp]




[exp]

_𝑡,ℎ_ [and log-masses log] _[𝑍]_ _𝑡,ℎ_ [exp]



_𝑡,ℎ_ _𝑡,ℎ_

1: _𝐿_ ← _𝐿_ + _𝑔𝑡_ _⊲_ Every token, regardless of routing
2: **if** _𝑟𝑡_ = 1 **then** append ( _𝑘𝑡, 𝑣𝑡,𝑡, 𝐿_ ) to R _⊲_ Once per KV group
3: **for all** query heads _ℎ_ of the KV group **in parallel do**
4: ( _𝑜𝑡,ℎ_ [exp] _[,]_ [ log] _[𝑍]_ _𝑡,ℎ_ [exp][)] [←] [Merge][({(] _[𝑣]_ _[𝑗][,]_ _[𝑞]_ _𝑡,ℎ_ [⊤] _[𝑘]_ _[𝑗]_ [+] _[ 𝐿]_ [−] _[𝐿]_ [(] _[𝑝]_ _[𝑗]_ [))}] _[𝑗]_ [∈R][)] _⊲_ Online softmax over cache blocks

5: **end for**



_𝑡,ℎ_ [exp][)] [←] [Merge][({(] _[𝑣]_ _[𝑗][,]_ _[𝑞]_ [⊤]




[exp]

_𝑡,ℎ_ _[,]_ [ log] _[𝑍]_ _𝑡,ℎ_ [exp]



**Merging the branches.** Algorithm 8 returns the exponential branch’s normalized output _𝑜_ [exp]




[exp]

_𝑡,ℎ_ [and log-mass][ log] _[𝑍]_ _𝑡,ℎ_ [exp][,]



Algorithm 8 returns the exponential branch’s normalized output _𝑜_

_𝑡,ℎ_ [and log-mass][ log] _[𝑍]_ _𝑡,ℎ_ [,]

including the current entry when _𝑟𝑡_ = 1. The final output uses the same merge, which implements Equation 12:




[lin]

_𝑡,ℎ_ [)] _[,]_ [ (] _[𝑜]_ _𝑡,ℎ_ [exp]



_𝑡,ℎ_ [))]



1: ( _𝑜𝑡,ℎ,_ - ) ← Merge(( _𝑜𝑡,ℎ_ [lin] _[,]_ [ log] _[𝑍]_ _𝑡,ℎ_ [lin]




[exp]

_𝑡,ℎ_ _[,]_ [ log] _[𝑍]_ _𝑡,ℎ_ [exp]



An empty KV cache supplies (0 _,_ −∞).


The current entry contributes directly to exactly one branch, while both histories decay.


This is mathematical pseudocode: the Triton kernel tiles the feature–value contractions, merges scan partials in the same

kernel, and does not write the linear-branch output to memory separately. A reset removes the old recurrent history; the

current entry can still initialize a new state. Skipping the mean store when _𝑟𝑡_ = 1 is valid when _𝑓𝑡_ _>_ 0 and the feature has

positive mass (Section 4.4).


**C.7** **Decode Memory-Access Model**


Consider one request, layer and KV group with key dimension _𝑑𝑘_ and value dimension _𝑑𝑣_ . We model the single recurrent

state of this KV group, whose query heads share the reads counted below. Index the _𝑃_ prompt tokens and _𝐺_ generated


36

tokens by _𝑖_ = 1 _, . . ., 𝑃_ + _𝐺_, with _𝑟𝑖_ := _𝑟_ ( _𝑥𝑖_ ) as in Section 4.4. Assume no KV eviction and attention reads after the current

token’s routing-dependent state update or KV append. At decode step _𝑗_, the retained KV count is [while] [full]

[�] _𝑖_ _[𝑃]_ = [+] 1 _[𝑗]_ _[𝑟][𝑖]_ [,]

attention reads _𝑃_ + _𝑗_ positions. In an idealized logical-access model, count one value-mean matrix read every step, a
value-mean matrix write when _𝑟𝑃_ + _𝑗_ = 0, and one read of each retained key and value. We also count one read and one write

of the recurrent state’s _𝑑𝑘_ log-masses at every step, contributing 2 _𝑑𝑘_ accesses regardless of routing. These are persistent

state entries; the exponential branch’s log-mass is computed during the scan and is not stored. The total scalar accesses are











_𝑃_ + _𝑗_
∑︁


_𝑖_ =1



_𝑁_ Ark =



_𝐺_
∑︁


_𝑗_ =1



(2 − _𝑟𝑃_ + _𝑗_ ) _𝑑𝑘𝑑𝑣_ + 2 _𝑑𝑘_ + ( _𝑑𝑘_ + _𝑑𝑣_ )



_𝑟𝑖_



_._



For a simple closed form, assume every prompt and generated entry is retained in the KV cache with probability _𝜌_,
so E[ _𝑟𝑖_ ] = _𝜌_ for all _𝑖_ and E[ [�] _𝑖_ _[𝑃]_ = [+] 1 _[𝑗]_ _[𝑟][𝑖]_ []] [=] _[𝜌]_ [(] _[𝑃]_ [+] _[𝑗]_ [)][.] [Independence between routing decisions is unnecessary.] [Taking the]


expectation of the total gives





_._



E[ _𝑁_ Ark] = _𝐺_ (2 − _𝜌_ ) _𝑑𝑘𝑑𝑣_ + 2 _𝐺𝑑𝑘_ + _𝜌_ ( _𝑑𝑘_ + _𝑑𝑣_ )




 _𝐺𝑃_ + _[𝐺]_ [(] _[𝐺]_ [+][ 1][)]

2



The expectation is over the routing decisions _𝑟𝑖_, with _𝑃_ and _𝐺_ fixed. Dividing this expected total by _𝐺_ gives the expected

accesses per decode step:




_𝑃_ + _[𝐺]_ [+][ 1]

2





_._




= (2 − _𝜌_ ) _𝑑𝑘𝑑𝑣_ + 2 _𝑑𝑘_ + _𝜌_ ( _𝑑𝑘_ + _𝑑𝑣_ )



E




- _𝑁_ Ark

_𝐺_



For reference, full attention reads all _𝑃_ + _𝑗_ key/value pairs at step _𝑗_, giving the deterministic generation-average access

count





_._



_𝑁_ FA

= ( _𝑑𝑘_ + _𝑑𝑣_ )
_𝐺_




_𝑃_ + _[𝐺]_ [+][ 1]

2



The assumption E[ _𝑟𝑖_ ] = _𝜌_ at every position matters because an entry retained early is read on more decode steps.


These equations count idealized logical scalar accesses, not bytes or measured GPU traffic: Triton kernels may reread

elements, and cache hits can keep logical reads from reaching HBM. Estimating bytes moved requires weighting the

counts by the element sizes of the recurrent state and the KV cache when their dtypes differ. As in Section 4.5, reset

writes, metadata, new KV writes, model weights, and workspace traffic are omitted. Final-cache counts cannot replace

generation-average KV reads without adjustment.


37

