# **4 Efficient Computation of Ark**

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
