# **3 Attention Routing Kernels (Ark)**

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
