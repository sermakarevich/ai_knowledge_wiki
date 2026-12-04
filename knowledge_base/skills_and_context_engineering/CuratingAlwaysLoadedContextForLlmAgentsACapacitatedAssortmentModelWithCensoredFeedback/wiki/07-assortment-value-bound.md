> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Assortment Value Bound and Censored-Transcript Identification
**In one sentence:** Since `g(A)E(S) < 1` on every file forces positive deletion-stable values and a bounded assortment measure while the capped problem is NP-hard capacitated MNL assortment with costs, Appendix C formalizes the censored observation model (Assumptions C.1–C.4) and proves what it identifies (Theorem C.5) plus a deletion counterexample (Proposition 3) showing compliance alone cannot reveal value.
## Key points
- Since `g(A)E(S) < 1` for every file, Proposition A.7(i) gives `wi > ϕ > 0` on every deletion-stable file and Proposition A.7(ii) reads `µC(S) ≤ ϕ/(D(S) − umax)`.
- The capped problem is capacitated multinomial logit assortment with product costs (Kunnumkal and Martı́nez-de Albéniz, 2019) and is NP-hard in general (Désir et al., 2022).
- Assumption C.1 models per-session latent draws `ξi,t ∼ Bern(pi)`, `Fi,t ∼ Bern(qi(St))`, `ζi,t ∼ Bern(hi)`, `ϑi,t ∼ Bern(η)`, `γi,t ∼ Bern(δi)`, with gains `E[Xi,t | ζi,t = 0] = ri+` and `E[Xi,t | ζi,t = 1] = −ri−`, observing `ξi,t`, then `Fi,t` if relevant, then harm flag `Hi,t = ζi,t ϑi,t` if complied, and only gap flag `Γi,t = ξi,t γi,t` off-file, never `Xi,t`.
- Tied loads (Assumption C.4) sets `θi = λai`, known `λ > 0`, known continuously differentiable `g`, `ai ≤ amax`, `xs = samax`, `G(x) = xg(x)`, and `γs = min_{x∈[0,xs]} G′(x) > 0`, so `Q(S) = λG(A(S))` is injective on `[0, xs]`; e.g. for `g(x) = e^{−βx}`, `G` peaks at `1/β` and two loads on opposite sides with equal `G` give identical batch compliances but disagree on larger files.
- Theorem C.5 shows compliance data depend only on `(p, q)` so no compliance-only test of `ri > 0` vs `ri < 0` has power above size; singletons identify only `θi g(ai)` (not `θi` or `ai` separately); within one file `θi/θj` is identified; `S` vs `S ∪ {i}` identifies `g(A(S)+ai)/g(A(S))`; `ηhi` and hence ever-harms is identified with sign(`ri`) only in the typed `hi ∈ {0,1}` case; and never-played items only reveal `δi pi` unless a common `δ` plus a bridge item calibrates all sightings.
- Proposition 3 uses `q1(S) = 0.1`, `q2(S) = 0.8`, `q1({1}) = 1/2`, `q2({2}) = 8/9`, `p1 = p2 = 1/2`, `κc1 = κc2 = 0.001`, `r1 = 1`, `r2 = ±0.05`, giving `R({1}) = 0.249 > R({2}) ∈ {0.021, −0.023}`, where deleting the most-ignored or all above threshold `t0 ∈ (0.2, 0.9)` deletes instruction 1 and keeps 2 with probability → 1, while in the typed `r2 = −0.05` case deleting at the first harm flag never deletes 1 and deletes 2 within `n′` sessions with probability `1 − (1 − 0.4η)^{n′}`.
- Empirical compliance `q̂i` over each instruction's first `n` relevant sessions satisfies Hoeffding bounds `Pr(q̂i ≥ qi(S) + ϵ) ≤ e^{−2nϵ^2}` and `Pr(q̂i ≤ qi(S) − ϵ) ≤ e^{−2nϵ^2}`, with compliance draws i.i.d. `Bern(qi(S))` conditional on relevance and `n` relevant sessions reached almost surely since `pi > 0`.
---
## Value bound and capped-problem hardness
> "Since g(A)E(S) < 1 for every file, Proposition A.7(i) gives wi > ϕ > 0 on every deletion-stable file, and Proposition A.7(ii) reads µC(S) ≤ ϕ/(D(S) − umax )."

> "The capped problem is capacitated multinomial logit assortment with product costs (Kunnumkal and Martı́nez-de Albéniz, 2019), NP-hard in general (Désir et al., 2022)."

**Covers:** bound condition + capped-problem classification (chunk lines 3–6)

## Appendix C roadmap for Section 4
Section C.1 states the latent-variable model behind Assumption 4 and the tied-loads condition. Section C.2 states and proves Theorem C.5. Section C.3 proves Proposition 3 and gives the result on magnitude feedback. Section C.4 proves Theorem 1. Section C.5 gives the estimator of ETC-m, its error bound, the full regret bound with its tuned form, and the proofs of Theorems 2 and 3.

**Covers:** Appendix C overview (chunk lines 8–12)

## C.1 Formal assumptions
Assumption C.1 (Observations) with parameters `ϖ = (p, q, h, r+, r−, η, δ)`:
- relevance `pi ∈ [0,1]`; compliance function `q` on pairs `(S,i)`, `i ∈ S`, values in `[0,1]`; harm probability `hi ∈ [0,1]`; gain `ri+ ≥ 0`, loss `ri− ≥ 0`, so `ri = (1 − hi)ri+ − hi ri−`; harm-flag rate `η ∈ (0,1]`; gap-detection rates `δi ∈ (0,1]`.
- Design is fixed sequence `(St)t≥1`; latent draws per `(i,t)` as above, independent across items and sessions; gains independent across items/sessions and identically distributed given `ζi,t`.
- Expected per-session gain of a loaded item is `pi qi(S) ri = wi qi(S)`, as in (1); under (2) `qi(S) = θi g(A(S))` with parameters `(θ, a)`; typed case is `hi ∈ {0,1}` with `ri± > 0`.

Assumption C.2 (Sightings): sighting indicators `Yt ∈ {0,1}` i.i.d. `Bern(π)` with `π = ε` for spurious candidate and `π = δj pj` for real one.

Assumption C.3 (Magnitude feedback): in addition to C.1, for `i ∈ St` with `ξi,t Fi,t = 1` curator observes `Xi,t ∈ [−1,1]`, so `|wi| ≤ 1`; `pi ≥ pmin > 0`; curator has exact measurable oracle for capped problem with estimated parameters (maximization in ETC-m).

Assumption C.4 (Tied loads): `θi = λai` for known `λ > 0`, `g` known and continuously differentiable, `ai ≤ amax`; with ETC-m batch size `s`, `xs = samax`, `G(x) = xg(x)`, `γs = min_{x∈[0,xs]} G′(x) > 0`. Assumption 4 is C.1 (C.3 with magnitude feedback). Under tied loads `Q(S) = λA(S)g(A(S)) = λG(A(S))`, and `γs > 0` makes `G` injective on `[0,xs]`:

> "This is an identification condition, not a regularity condition: for g(x) = e−βx, G peaks at 1/β, and if xs > 1/β two loads A1 < 1/β < A2 with G(A1) = G(A2) give a batch the same compliances under a(1) and under ai = ai(1)A2/A1, while the two instances disagree on larger files."

Observable rates: for `i ∈ St`, `Oi,t` takes `ξ = 0`, `(1,0)`, `(1,1,0)`, `(1,1,1)` with probabilities `1 − pi`, `pi(1 − qi(St))`, `pi qi(St)(1 − ηhi)`, `pi qi(St) ηhi`; for `i ∉ St`, `Oi,t = Γi,t ∼ Bern(δi pi)`. Two parameters give same law iff they agree on `pi`, `pi qi(St)`, `pi qi(St)ηhi` on played pairs and `δi pi` off-file. These rates do not involve `(r+, r−)` and involve `q` only through played pairs.

**Covers:** Appendix C.1 (chunk lines 14–64)

## C.2 Identification — Theorem C.5
> "A parameter is identified under a design if any two parameter vectors with the same law of the observations agree on it."

Theorem C.5 (What censored transcripts identify), Assumption 4 with compliance (2) under design `(St)`:
- (a) For `i ∈ St` with `pi > 0`, `qi(St)` identified, nothing else about compliance; compliance-data law depends only on `(p,q)`, so no compliance-only test of `ri > 0` vs `ri < 0` has power above size.
- (b) If `{i}` played and `pi > 0`, `θi g(ai)` identified; singleton-only design identifies neither `θi` nor `ai`; within one played file, `θi/θj` identified when `pi,pj > 0`.
- (c) If `S` and `S ∪ {i}` played, `i ∉ S`, some `k ∈ S` with `pk > 0`, then `g(A(S)+ai)/g(A(S))` identified, `ai` identified once `A(S)` is if `x ↦ g(A(S)+x)` injective on allowed interval; `A(S)` identified when `θj = λaj` on `S` with known `λ` and `x ↦ xg(x)` injective on known interval containing `A(S)`.
- (d) For `i ∈ St` with `pi qi(St) > 0`, `ηhi` identified, hence whether `i` ever harms; typed case identifies sign(`ri`); general case neither sign nor `|ri|`.
- (e) Never-played `i` only yields `Bern(δi pi)` sightings, inseparable `δi` vs `pi`; with common `δ` and bridge `j0` played in one session and out in another, `δ` and every `pi` identified.

Key interpretation verbatim:

> "Part (a) is the key fact: compliance carries no information about value, however many sessions are observed. Testing an instruction alone measures θi g(ai), but not what the instruction takes from the others. Separating the load ai from θi needs two files that differ in i and a known load for the smaller one; the tied-loads condition supplies that load. Harm flags, unlike compliance, carry the sign of value in the typed case (d). One instruction played both in and out of the file calibrates the sightings of all the others (e)."

Proof sketches given: (a) `qi(St) = pi qi(St)/pi`; constructed `ϖ′` with `ri′ = 1 > 0 > −1 = rj′` (and swapped `ϖ′′`) shares compliance law, so power equals size; (b) any `a′ > 0` with `(θi g(ai)/g(a′), a′)` preserves `θ′g(a′) = θi g(ai) < 1`; within-file ratio `qi(S)/qj(S) = θi/θj`; (c) ratio of `qk(S)`, `qk(S ∪ {i})`, and `Q(S) = Σ_{j∈S} λaj g(A(S)) = λG(A(S))` with unique preimage; (d) `ηhi` gives `1{hi > 0}` since `η > 0`, typed `hi ∈ {0,1}` read off with sign `+1` if `hi = 0`, `−1` if `hi = 1`, general `ri = ri+(1 − hi(1+λi))`, `λi = ri−/ri+`, both signs attainable for `hi ∈ (0,1)`; `|ri|` never identified; (e) scaling `δi` by `c`, `pi` by `1/c` preserves law, bridge gives `δ = δpj0/pj0`.

**Covers:** Appendix C.2 through proof of Theorem C.5 (chunk lines 66–117)

## C.3 Deletion and the need for magnitudes (partial — chunk truncated)
Proposition 3 instance: `q1(S) = 0.1`, `q2(S) = 0.8`, `q1({1}) = 1/2`, `q2({2}) = 8/9`, `p1 = p2 = 1/2`, `κc1 = κc2 = 0.001`, `r1 = 1`, `r2 = ±0.05`, so `R({1}) = 0.249 > R({2}) ∈ {0.021, −0.023}`; deleting the most-ignored or every instruction above threshold `t0 ∈ (0.2, 0.9)` deletes 1 and keeps 2 with probability → 1 as `n → ∞`; with `r2 = −0.05` leaves a file worth less than empty; typed `r2 = −0.05` first-harm-flag policy never deletes 1 and deletes 2 within `n′` sessions with probability `1 − (1 − 0.4η)^{n′}`.

Consistency check: satisfies (2) with `g(x) = 1/(1+x)`, `θ = a = (1,8)`, `q1({1}) = 1/2`, `q2({2}) = 8/9`, `q1(S) = 1/10`, `q2(S) = 8/10`, `θ2 g(a2) = 8/9 < 1`; `R({1,2}) = 0.05 ± 0.02 − 0.002`, `R({1}) = 0.5·0.5 − 0.001 = 0.249`, `R({2}) = ±0.05·0.5·8/9 − 0.001 ∈ {0.021, −0.023}`. By Theorem C.5(a) compliance data share law across `(p,q)`-matched vectors. Conditional on relevance, first-`n` relevant compliance draws i.i.d. `Bern(qi(S))` (reached a.s. since `pi > 0`) with the Hoeffding bounds above; argmax policy keeps item 1 only if `q̂1 ≥ q̂2`, which requires — [chunk ends mid-sentence here].

**Covers:** Appendix C.3 opening through mid-proof of Proposition 3 (chunk lines 119–141, truncated)
