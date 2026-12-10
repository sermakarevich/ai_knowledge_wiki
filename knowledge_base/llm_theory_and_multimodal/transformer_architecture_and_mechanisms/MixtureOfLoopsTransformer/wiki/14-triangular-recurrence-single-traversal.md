[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# B.1 Strictly Triangular Recurrence and Single-Traversal Decoding
**In one sentence:** Because each feedback loop only reads strictly earlier token positions plus an embedding restart, multi-loop unrolling reduces to a strictly triangular map that stabilizes in finite steps, so empty-cache MoL decoding needs one traversal per token and MoL-Hybrid prefill needs one traversal per continuation token.
## Key points
- Under loop residual, token `t` in loop `r > 1` depends on its own preceding-loop output `z_{t}^{r-1}`, and in MoLT-R also on preceding-loop local KV `D_{prev}` at position `t`, forcing all `N` loops to run sequentially before final output.
- Under loop KV, embedding restart fixes layer-0 input at `X_{t}^{r,0} = e(x_{t})`, strict-prefix memory reads restrict `S_{mem}` to `z_{<t}^{r-1}`, and current-loop depth KV `D_{cur}` come only from layers `k <= l` at position `t`, so no cross-loop dependence comes from depth KV.
- For fixed inputs and deterministic evaluation every feedback loop reduces to the strictly triangular map `z_{t}^{r} = F_{t}(x_{t}, z_{<t}^{r-1}), r >= 2` (Eq. 9), with `F_{t}` identical for all `r >= 2` because parameters and depth-source selection are shared without loop-index dependence.
- At `t = 0` strict-prefix sequence KV are empty, so including own KV keeps every layer's KV set nonempty; loop 1 depends only on `x_{<=t}`, and induction over loops and token positions keeps all raw and normalized outputs dependent only on `x_{<=t}` for fixed-loop, MoL, and MoL-Hybrid-after-prefill decoding.
- Proposition 1 (finite-prefix stabilization): with shared deterministic maps in Eq. (9) and own KV in `D_{cur}`, there is a unique stabilized solution `z_{t}^{*} = F_{t}(x_{t}, z_{<t}^{*})`, and starting from any first-loop state, position `t` equals `z_{t}^{*}` for every `r >= t + 2` with no contraction assumption needed.
- Corollary 1 (token-ordered recurrence): processing a fixed length-`T` sequence from empty caches by evaluating `F_{0}, F_{1}, ..., F_{T-1}` once in token order yields `z^{*}`; raw outputs and next-token distributions match every unroll of depth `r >= t + 2` at position `t` and every unroll of depth `r >= T + 1` across the sequence.
- Corollary 2 (prompt-conditioned stabilization): MoL-Hybrid initializes length-`P` prompt memory KV from parallel `k`-loop outputs `z_{<P}^{k}` with `k in {1,2}`, then applies `z_{t}^{hyb} = F_{t}(x_{t}, [z_{<P}^{k}, z_{P:t-1}^{hyb}]), t >= P` (Eq. 10) once per continuation token, matching every fixed-prompt continuation unroll of depth `s >= m + 2` where `m = t - P`.
- MoL-Hybrid-1 minimizes prefill latency with prompt memory KV from `z_{<P}^{1}` (matching the memory source seen during 2-loop training) but stays at single-loop prompt depth with first continuation prediction at `P - 1` at loop-1 quality, while MoL-Hybrid-2 matches fixed 2-loop prediction at `P - 1` and retains 2-loop prompt depth from `z_{<P}^{2}`.
---
## Strictly triangular recurrence
**Covers:** B.1 Strictly Triangular Recurrence and Single-Traversal Decoding — triangular map derivation

| Item | Claim from chunk |
|---|---|
| Loop-residual dependence | Token `t` in feedback loop `r > 1` depends on its own preceding-loop output `z_{t}^{r-1}`; in MoLT-R it also reads preceding-loop local KV `D_{prev}` at position `t`, forcing all `N` loops sequentially before final output. |
| Loop-KV restart and memory restriction | Embedding restart fixes layer-0 input at `X_{t}^{r,0} = e(x_{t})`; strict-prefix memory reads restrict `S_{mem}` to `z_{<t}^{r-1}`. |
| Depth KV and position-wise ops | Current-loop depth KV `D_{cur}` come only from layers `k <= l` at position `t`; layer projections, RoPE, normalization, and feed-forward updates are also position-wise. |
| Triangular map (Eq. 9) | `z_{t}^{r} = F_{t}(x_{t}, z_{<t}^{r-1}), r >= 2`. Index `t` records RoPE position and prefix length; `F_{t}` identical for all `r >= 2`; each evaluation runs one traversal of the shared stack with MoLA from `e(x_{t})`, followed by output normalization. |
| Causality | Loop 1 reads current-loop sequence KV at `j < t` and current-loop depth KV at `k <= l` of position `t`, so raw and normalized outputs depend only on `x_{<=t}`; with position-wise head and U-MoLT causal cross-only decoder over `j <= t`, fixed-loop, MoL, and MoL-Hybrid-after-prefill schedules preserve autoregressive causality. |

## Finite-prefix stabilization and empty-cache MoL decoding
**Covers:** B.1 — Proposition 1 and Corollary 1

> "Proposition 1 (Finite-prefix stabilization). For fixed inputs and shared deterministic maps in Eq. (9) with own KV included in Dcur, there is a unique stabilized solution zt* = Ft(xt, z<t*). Starting from any first-loop states z1, position t equals zt* for every r >= t + 2."

> "Because Eq. (9) has no diagonal dependence across loops, a sufficiently long unroll stabilizes from earlier positions to later ones."

Proof sketch from chunk: constructed uniquely in token order; at `t = 0`, `F_{0}` has no memory argument so `z_{0}^{r} = F_{0}(x_{0}) = z_{0}^{*}` for all `r >= 2`; if claim holds for `j < t` then for `r >= t + 2`, `r - 1 >= j + 2` for every `j < t`, hence `z_{<t}^{r-1} = z_{<t}^{*}` and substitution into Eq. (9) gives `z_{t}^{r} = z_{t}^{*}`; LCKV proves finite-iteration equivalence for top-layer feedback under similar triangular dependency [62], extended here to per-layer memory KV projections, current-loop depth KV, distinct first-loop initialization, U-MoLT decoder readout, and MoL-Hybrid parallel prefill.

> "Corollary 1 (Token-ordered recurrence). Assume the conditions of Proposition 1, together with the deterministic shared stack and readouts in Eqs. (2), (6) and (7). Processing a fixed input sequence from empty caches by evaluating F0, F1, ..., FT-1 once in token order produces the stabilized solution z*. At every position t, the raw outputs and next-token distributions match every unroll of depth r >= t + 2. Across the length-T sequence, they match every unroll of depth r >= T + 1."

Agreement mechanism from chunk: both executions enter the shared stack at `t` with same embedding `e(x_{t})` and normalized prefix `z_{<t}^{*}`; induction over layers preserves current-loop depth KV and raw output `X_{t}^{r,L}` or `X_{t}^{r,LE}`; MoLT-KV head receives same raw output; in U-MoLT every `j <= t` satisfies `r >= j + 2` so `z_{<=t}^{r} = z_{<=t}^{*}` with same decoder KV; token-by-token induction extends equivalence to autoregressive generation under greedy decoding or matched sampling draws.

## Parallel prefill and conditional stabilization under MoL-Hybrid decoding
**Covers:** B.1 — Corollary 2 and MoL-Hybrid-1 vs MoL-Hybrid-2

> "Corollary 2 (Prompt-conditioned stabilization). Fix a length-P prompt x<P with frozen prompt outputs z<Pk from parallel k-loop prefill, and consider fixed continuation inputs xP, ..., xT-1 indexed by m = t - P >= 0."

MoL-Hybrid rule (Eq. 10):

`z_{t}^{hyb} = F_{t}(x_{t}, [z_{<P}^{k}, z_{P:t-1}^{hyb}]), t >= P`

where prompt memory KV are initialized from parallel `k`-loop outputs `z_{<P}^{k}` with `k in {1,2}` (in U-MoLT prompt decoder KV also projected from `z_{<P}^{k}`), and after predicting first continuation token `x_{P}` at position `P - 1`, `F_{t}` is applied once per continuation token `t = P + m`.

| Item | Claim from chunk |
|---|---|
| Why only conditional guarantee | Prompt states stay fixed at `z_{<P}^{k}` instead of stabilizing to `z_{<P}^{*}`, so Corollary 1 full-sequence guarantee applies only to empty-cache MoL decoding; Eq. (10) preserves strictly triangular structure over continuation indices `m >= 0`, so parallel prefill does not cap continuation depth at `k` loops. |
| Comparison unroll | Fixed-prompt continuation unroll for `s >= 2`: `z~_{t}^{s} = F_{t}(x_{t}, [z_{<P}^{k}, z~_{P:t-1}^{s-1}])` from arbitrary initial continuation states with `z_{<P}^{k}` frozen; shifted maps `F~_{m}^{e}(x_{P+m}, u_{<m}) = F_{P+m}(x_{P+m}, [z_{<P}^{k}, u_{<m}])` have same triangular form, giving unique stabilized continuation and `z~_{t}^{s} = z_{t}^{hyb}` for all `s >= m + 2`. |
| MoL-Hybrid-1 | Minimizes prefill latency, projects prompt memory KV from `z_{<P}^{1}` matching memory source seen during 2-loop training; prompt states stay at single-loop depth and first continuation prediction at `P - 1` remains at loop-1 quality; in U-MoLT prompt decoder KV also from `z_{<P}^{1}` throughout. |
| MoL-Hybrid-2 | Matches fixed 2-loop prediction at `P - 1` and retains 2-loop prompt depth through `z_{<P}^{2}`; projects prompt memory KV, and prompt decoder KV in U-MoLT, from `z_{<P}^{2}` for all continuation tokens. |

**Covers:** Appendix B.1 Strictly Triangular Recurrence and Single-Traversal Decoding (Eqs. 9–10, Proposition 1, Corollaries 1–2)
