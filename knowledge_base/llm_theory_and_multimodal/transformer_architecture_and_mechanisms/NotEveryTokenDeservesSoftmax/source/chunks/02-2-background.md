# **2 Background**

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
