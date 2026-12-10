# **Require:** Keys _𝑘_ _𝑗_, values _𝑣_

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
