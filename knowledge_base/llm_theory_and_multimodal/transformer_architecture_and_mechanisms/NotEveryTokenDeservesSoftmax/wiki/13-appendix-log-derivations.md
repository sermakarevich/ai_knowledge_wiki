[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Log-Space Derivation Fragment and Decode Memory-Access Model (Appendix Tail)
**In one sentence:** This garbled appendix-tail fragment gives pieces of the log-space recurrence setup and implementation notes plus the full C.7 idealized decode memory-access model comparing Ark's expected per-step accesses against full attention.
## Key points
- An empty KV cache supplies (0, −∞), and a reset removes the old recurrent history while the current entry can still initialize a new state.
- The current entry contributes directly to exactly one branch, while both histories decay.
- The Triton kernel tiles the feature–value contractions, merges scan partials in the same kernel, and does not write the linear-branch output to memory separately.
- Skipping the mean store when 𝑟ₜ = 1 is valid when 𝑓ₜ > 0 and the feature has positive mass (Section 4.4).
- C.7 models one request, layer, and KV group with key dimension 𝑑ₖ and value dimension 𝑑ᵥ, indexing 𝑃 prompt tokens and 𝐺 generated tokens by 𝑖 = 1, …, 𝑃 + 𝐺 with 𝑟ᵢ := 𝑟(𝑥ᵢ) as in Section 4.4.
- At decode step 𝑗 the retained KV count and attention reads are 𝑃 + 𝑗 positions under no KV eviction, with one value-mean matrix read every step, a value-mean write when 𝑟_{𝑃+𝑗} = 0, one read of each retained key and value, and 2𝑑ₖ log-mass state accesses per step regardless of routing.
- Under retention probability 𝜌 (E[𝑟ᵢ] = 𝜌), expected total Ark accesses are E[𝑁_Ark] = 𝐺(2 − 𝜌)𝑑ₖ𝑑ᵥ + 2𝐺𝑑ₖ + 𝜌(𝑑ₖ + 𝑑ᵥ)(𝐺𝑃 + 𝐺(𝐺+1)/2), versus full-attention generation-average 𝑁_FA/𝐺 = (𝑑ₖ + 𝑑ᵥ)(𝑃 + (𝐺+1)/2).
- The counts are idealized logical scalar accesses, not bytes or measured GPU traffic: Triton kernels may reread elements, cache hits can keep logical reads from reaching HBM, and reset writes, metadata, new KV writes, model weights, and workspace traffic are omitted.
---
## Log-space recurrence fragment
**Covers:** Appendix tail, pp. 36–37 (parsed title fragmented as "_𝑡,ℎ_ _[,]_ [log] _[𝑍]_ _𝑡,ℎ_")

The parse is garbled; only these statements are legible:

> "_𝑡,ℎ_ _[,]_ [log] _[𝑍]_ _𝑡,ℎ_ [exp]"
>
> "An empty KV cache supplies (0 _,_ −∞)."
>
> "The current entry contributes directly to exactly one branch, while both histories decay."

No complete derivation survives in this chunk beyond those lines.

## Implementation notes in this fragment
**Covers:** Appendix tail, p. 36 (Triton kernel / mean-store notes)

Verbatim claims from the chunk:

> "This is mathematical pseudocode: the Triton kernel tiles the feature–value contractions, merges scan partials in the same kernel, and does not write the linear-branch output to memory separately."
>
> "A reset removes the old recurrent history; the current entry can still initialize a new state."
>
> "Skipping the mean store when _𝑟𝑡_ = 1 is valid when _𝑓𝑡_ _>_ 0 and the feature has positive mass (Section 4.4)."

## C.7 Decode Memory-Access Model
**Covers:** Appendix C.7, pp. 36–37

Setup (verbatim, lightly re-laid-out):

> "Consider one request, layer and KV group with key dimension _𝑑𝑘_ and value dimension _𝑑𝑣_. We model the single recurrent state of this KV group, whose query heads share the reads counted below. Index the _𝑃_ prompt tokens and _𝐺_ generated tokens by _𝑖_ = 1 _, . . ., 𝑃_ + _𝐺_, with _𝑟𝑖_ := _𝑟_(_𝑥𝑖_) as in Section 4.4. Assume no KV eviction and attention reads after the current token's routing-dependent state update or KV append."

Per-step accounting at decode step 𝑗 (retained KV count and reads):

- Retained KV count and attention reads: 𝑃 + 𝑗 positions (garbled in parse as "[�] _𝑖_ _[𝑃]_ = [+] 1 _[𝑗]_ _[𝑟][𝑖]_ [,]" for the count expression).
- "In an idealized logical-access model, count one value-mean matrix read every step, a value-mean matrix write when _𝑟𝑃_ + _𝑗_ = 0, and one read of each retained key and value."
- "We also count one read and one write of the recurrent state's _𝑑𝑘_ log-masses at every step, contributing 2 _𝑑𝑘_ accesses regardless of routing."
- "These are persistent state entries; the exponential branch's log-mass is computed during the scan and is not stored."

Total scalar accesses (as parsed):

> "_𝑁_ Ark = Σⱼ₌₁^𝐺 (2 − _𝑟𝑃_ + _𝑗_) _𝑑𝑘𝑑𝑣_ + 2 _𝑑𝑘_ + (_𝑑𝑘_ + _𝑑𝑣_) Σᵢ₌₁^{𝑃+𝑗} _𝑟𝑖_"

Closed form under uniform retention: "assume every prompt and generated entry is retained in the KV cache with probability _𝜌_, so E[_𝑟𝑖_] = _𝜌_ for all _𝑖_", with "[I]ndependence between routing decisions is unnecessary":

| Quantity | Formula in chunk |
|---|---|
| Expected total Ark accesses | E[_𝑁_ Ark] = _𝐺_(2 − _𝜌_)_𝑑𝑘𝑑𝑣_ + 2_𝐺𝑑𝑘_ + _𝜌_(_𝑑𝑘_ + _𝑑𝑣_)(_𝐺𝑃_ + _𝐺_(_𝐺_ + 1)/2) |
| Expected accesses per decode step | E[_𝑁_ Ark]/_𝐺_ = (2 − _𝜌_)_𝑑𝑘𝑑𝑣_ + 2_𝑑𝑘_ + _𝜌_(_𝑑𝑘_ + _𝑑ᵥ_)(_𝑃_ + (_𝐺_ + 1)/2) |
| Full-attention generation average | _𝑁_ FA/_𝐺_ = (_𝑑𝑘_ + _𝑑ᵥ_)(_𝑃_ + (_𝐺_ + 1)/2) |

Quoted qualifications:

> "The expectation is over the routing decisions _𝑟𝑖_, with _𝑃_ and _𝐺_ fixed."
>
> "The assumption E[_𝑟𝑖_] = _𝜌_ at every position matters because an entry retained early is read on more decode steps."
>
> "These equations count idealized logical scalar accesses, not bytes or measured GPU traffic: Triton kernels may reread elements, and cache hits can keep logical reads from reaching HBM."
>
> "Estimating bytes moved requires weighting the counts by the element sizes of the recurrent state and the KV cache when their dtypes differ."
>
> "As in Section 4.5, reset writes, metadata, new KV writes, model weights, and workspace traffic are omitted."
>
> "Final-cache counts cannot replace generation-average KV reads without adjustment."
