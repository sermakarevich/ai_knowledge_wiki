# _𝑡,ℎ_ _[,]_ [ log] _[𝑍]_ _𝑡,ℎ_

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
