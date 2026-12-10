# **C Extended Implementation Details**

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
