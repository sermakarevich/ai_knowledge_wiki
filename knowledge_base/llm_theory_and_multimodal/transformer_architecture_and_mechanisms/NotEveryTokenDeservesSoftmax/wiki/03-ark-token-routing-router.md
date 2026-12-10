> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Attention Routing Kernels (Ark)
**In one sentence:** Ark chooses the attention kernel separately for each entry — one token within one KV group of one layer — keeping exponential-kernel entries in the KV cache and folding linear-kernel entries into a recurrent state, with both branches sharing one temporal decay and one denominator and a per-layer-per-group router trained to retain what the linear kernel would represent poorly subject to a compression floor.
## Key points
- Ark routes per entry (one token within one KV group of one layer): `r(x_j) = 1` selects `sim_exp`, `r(x_j) = 0` selects `sim_lin`, so an exponential entry stays in the KV cache and a linear entry is folded into the recurrent state, with both kernels sharing the temporal decay of Section 2.1.
- The routing decision depends only on `x_j`, is made when token `j` is written before any future query is seen, which keeps routing causal and lets decoding commit each entry to one memory immediately; the decision is shared by all query heads in the group.
- The causal output splits decayed attention by routing into retained set `R(t) = {j : r(x_j) = 1, j ≤ t}` plus the rest, combines a cheap recurrent part with an expressive pairwise part over `R(t)` under one shared denominator, and partitions the columns of the score matrix so every later query in that KV group reads an entry through its assigned kernel.
- The router is parameterized per layer `l` and KV group `g` as `r_tilde_{l,g}(x_t) = sigma(W_R^{(l,g)} x_t)`, `r_{l,g}(x_t) = 1_{r_tilde_{l,g}(x_t) > tau}` with `tau in (0,1)`; equality with `tau` selects the linear kernel, so the compression indicator is `1[r_tilde_{l,g}(x_t) ≤ tau]`.
- Router training uses `L_router = lambda_approx L_approx + lambda_budget L_budget` with fixed `lambda_approx` and adaptive `lambda_budget` (Eq. 9), where `L_approx` is a KL against the full decayed softmax teacher on `|Q| = 10` sampled queries and `L_budget` is a one-sided squared shortfall penalty enforcing at least fraction `c*_lin = 1 - c*_KV` of entries to the recurrent state.
- Approximation and budget losses update only the router (token representations, branch scores, and decay factors are detached; backbone trained solely by language-modeling loss), while the router receives no language-modeling gradient because the forward pass uses hard routing decisions with a straight-through surrogate `1 - r_tilde`.
- Each layer pairs an Ark mixer with a gated MLP: the mixer projects to values, router scores, decay gates and per-branch queries/keys, routes, reads both memories under a shared normalizer, then RMS-normalizes, applies a swish output gate, and projects back, using QK LoRA adapters on the linear branch only plus per-branch QK RMSNorm and no short convolutions.
---
**Covers:** Section 3 Attention Routing Kernels (Ark), §§3.1–3.3: per-entry routing, router approximation/budget training, and block design
## 3.0 Setup: uniform kernels to per-entry choice
**Covers:** Section 3 intro
> "Softmax attention keeps every token in the KV cache; linear attention folds every token into a fixed-size recurrent state."

- In both cases "the kernel dictates the memory (Section 2.1), and the choice is applied uniformly to every token."
- Motivation: "retrieval in Transformers relies on a sparse, nonuniformly placed set of heads [Bick et al., 2025c, 2026], motivating KV-cache allocation that can vary across layers and KV groups."
- Rule: "An entry assigned to the exponential kernel stays in the KV cache; one assigned to the linear kernel is folded into the recurrent state."
- "Both kernels share the temporal decay of Section 2.1."
- Roadmap: "We describe the routed output (§3.1), how the router is trained (§3.2), and the full block (§3.3)."
## 3.1 Token-Level Routing
**Covers:** §3.1, Eqs. (4)–(6); Figure 2
> "Ark chooses the kernel separately for each _entry_, meaning one token within one KV group of one layer."

For clarity the chunk fixes "a layer, a query head, and its associated KV group" and suppresses indices, with the routing decision "shared by all query heads in the group":

- Router: learned `r : X → {0,1}` with "`r(x_j) = 1` selects `sim_exp(·,·)`, and `r(x_j) = 0` selects `sim_lin(·,·)`."
- Causality: "Because `r` depends only on `x_j`, the decision is made when token `j` is written, before any future query is seen. This keeps routing causal and lets decoding commit each entry to one memory immediately."
- Retained set: "`R(t) = {j : r(x_j) = 1, j ≤ t}`."
- Output: "Splitting the decayed attention of Equation 3 by routing decision gives the causal output at position `t`" as Eq. (4) — a retained-branch sum over `j in R(t)` with `sim_exp` plus a linear-branch sum over `j in [t] \\ R(t)` with `sim_lin`, each term weighted by decay `f_{j:t}` and jointly normalized.
- Shared weighting: "Both branches share the decay `f_{j:t}`, so an entry's positional weighting is the same whichever memory stores it; routing changes how its content is compared."
- Substitution: "Substituting the two kernels from Section 2.1 (as in Figure 2) gives" Eq. (5), "where the linear branch is represented by recurrent states as in Equation 2, now accumulating only the entries assigned to the linear kernel:"

| Quantity | Chunk statement (Eq. 6) |
|---|---|
| Matrix state | `S_t = f_t S_{t-1} + (1 − r(x_t)) phi(k_t) v_t^T` |
| Normalizer state | `z_t = f_t z_{t-1} + (1 − r(x_t)) phi(k_t)` |

- Readout: "The output thus combines a cheap recurrent part with an expressive pairwise part over the retained set `R(t)`."
- Denominator: "The two parts share one denominator, which is why the linear branch keeps the normalizer `phi(q_t)^T z_t` of Equation 2."
- State ownership: "Each KV group keeps the recurrent states `S_t, z_t`."
- Notation: "For clarity, these equations use the same `q,k` notation in both branches; the branch-specific projections are described in §3.3."
- Access pattern: "Figure 2 illustrates the resulting readout. Routing partitions the _columns_ of the score matrix: once an entry is assigned a kernel, every later query associated with that KV group reads it through that kernel."

> "Figure 2: **Conceptual routed value readout.** For one layer and KV group in a length-5 sequence with routing `r = [1, 0, 1, 0, 0]`, the left side shows the routed score–value readout. The equality splits entries by column: blue entries are read from the KV cache through the exponential kernel, while orange entries are accumulated in the recurrent state and read through the linear kernel. Decay and the shared normalization are suppressed."
## 3.2 Router Training Objective
**Covers:** §3.2, Eqs. (7)–(9); Figures 3–4
> "Since the router must decide before future queries are seen, it needs a signal for which entries the linear kernel would represent poorly."

- Teacher: "We obtain one by treating the full decayed softmax distribution as a teacher: an entry should stay in the KV cache when scoring it with the linear kernel would make the routed distribution deviate noticeably from the teacher."
- Parameterization (Eq. 7): "`r_tilde_{l,g}(x_t) = sigma(W_R^{(l,g)} x_t)`, `r_{l,g}(x_t) = 1_{r_tilde_{l,g}(x_t) > tau}`," where "`r_tilde_{l,g} in (0,1)` is the router score, `g in {1,…,h_kv}` indexes the KV groups, `W_R^{(l,g)} in R^{1×d}` is learned, and `tau in (0,1)` is the routing threshold."
- Threshold tie-break: "Equality with `tau` selects the linear kernel, so the compression indicator is `1[r_tilde_{l,g}(x_t) ≤ tau]`."
- Combined loss: "`L_router = lambda_approx L_approx + lambda_budget L_budget`, where `lambda_approx` is a fixed weight and `lambda_budget` is an adaptive penalty weight updated online by Equation 9."
- Goal statement: "The router must balance two goals: match the softmax distribution where the linear kernel would not, and meet a per-sequence compression target."

![Router approximation loss and Ark mixer diagrams](images/source-p7-1.png)

### Approximation loss
**Covers:** §3.2 point 1, Eq. (8)

- Non-differentiability: "Since the hard decision `r` in Equation 7 is not differentiable, we use the score `r_tilde_j := r_tilde_{l,g}(x_j)` (indices suppressed)."
- Relaxation: "We form a relaxed routed distribution by mixing the two branch-normalized distributions with weights `r_tilde_j` and renormalizing," from branch distributions `P^{exp}_{tj}` and `P^{lin}_{tj}` (each branch's similarities normalized over `u ≤ t` with decay `f_{u:t}`) into `P^~_{tj}` proportional to `r_tilde_j P^{exp}_{tj}` plus `(1 − r_tilde_j) P^{lin}_{tj}` with renormalization over `u ≤ t`.
- Teacher scaling: "We compare `P^~_t` to the teacher `P^{exp}_t`, which uses the query scaling defined in Section 2.1."
- Sampling: "Averaging over all `T` query positions would cost `O(T^2)` per query head, so we instead sample a multiset Q of query positions uniformly with replacement in each sequence and evaluate each sampled query against all its causal keys:"
- Loss (Eq. 8): "`L_approx = (1/|Q|) Σ_{t in Q} KL(P^{exp}_t ∥ P^~_t)`," where "the loss is averaged over batch elements, layers, and heads (omitted from notation)."
- Unbiased estimate: "Because queries are sampled uniformly, `E_Q[L_approx] = (1/T) Σ_{t=1}^T KL(P^{exp}_t ∥ P^~_t)`: the sampled loss is an unbiased estimate of the full average over query positions."
- Cost and setting: "Sampling reduces the auxiliary pairwise work to `O(|Q| T)` per query head; we use `|Q| = 10`, independent of sequence length, and Table 10 shows that larger samples bring only mild gains."
- Gradient isolation: "The auxiliary loss updates only the router: its token representations, branch scores, and decay factors are detached, so the backbone is trained solely by the language-modeling loss. Conversely, the router receives no gradient from the language-modeling loss: the forward pass uses hard routing decisions, so the router is trained only by the approximation and budget losses."
- Pointer: "Figure 3 illustrates this objective."

> "Figure 3: **Router approximation loss.** The softmax teacher `P^{exp}` **(left)** concentrates on a few keys. In the routed attention `P^~` **(right)**, retained keys (red outlines) are read through the exponential kernel and all other keys through the linear kernel. The router is trained to retain the keys the linear kernel cannot represent, by minimizing `KL(P^{exp}_t ∥ P^~_t)` on sampled queries Q (dashed rows)."

Route/readout legend preserved from chunk: "retained keys: read through the exponential kernel (blue)"; "all other keys: read through the linear kernel"; "sampled queries Q used in the KL loss"; memories labeled "Recurrent state" and "KV cache".

### Budget loss
**Covers:** §3.2 point 2, Eq. (9)

- Why needed: "The relaxed approximation loss is minimized trivially by assigning every entry to the exponential kernel (`r_tilde_j = 1` gives `P^~_t = P^{exp}_t`). We therefore add a one-sided penalty that enforces a minimum compression rate."
- Targets: "Let `c*_KV` [be the] target fraction of entries kept in the KV cache, and `c*_lin = 1 − c*_KV` the target fraction assigned to the linear kernel."
- Pooling: "For each sequence `b` in a batch of size `B`, we measure the realized linear fraction over all of its entries `U_b = {(l,g,t)}` (layer `l`, KV group `g`, position `t`), pooled together, and penalize any shortfall. In words, the target is for each sequence to send at least a fraction `c*_lin` of its entries to the recurrent state, counted over all layers and KV groups at once:"

| Quantity | Chunk definition |
|---|---|
| Realized linear fraction | `c_bar_{lin,b} = (1/\|U_b\|) Σ_{(l,g,t) in U_b} 1[r_tilde_{l,g}(x_{bt}) ≤ tau]` |
| Budget loss | `L_budget = (1/B) Σ_{b=1}^B max(c*_lin − c_bar_{lin,b}, 0)^2` |

- Straight-through: "The forward pass uses the hard indicator; gradients flow through the smooth surrogate `1 − r_tilde` via a straight-through estimator [Bengio et al., 2013]."
- Ablation note: "Trained with this penalty alone, the router compresses nearly every entry (Table 10, `|Q| = 0`); the approximation loss is what keeps entries in the KV cache."
- Pooling choice: "pooling all of a sequence's entries, rather than imposing a quota per layer or KV group, sets only how much the sequence compresses, not where: the router can keep many entries in some layers and KV groups and almost none in others."
- One-sidedness: "the penalty is one-sided: beyond the floor, only the approximation loss keeps entries in the KV cache."
- Adaptive weight: "The penalty weight `lambda_budget ≥ 0` is not fixed: it grows while the batch compresses too little on average and shrinks once it compresses enough."
- Update (Eq. 9): with batch average "`c_bar_{lin} = B^{−1} Σ_b c_bar_{lin,b}`," "`lambda_budget ← clip(lambda_budget + eta · EMA(c*_lin − c_bar_{lin}), 0, lambda_max)`," "where the shortfall `c*_lin − c_bar_{lin}` is smoothed by an exponential moving average (EMA)."
- Soft constraint: "The budget is thus a soft training-time constraint: individual sequences may miss the target, without a hard cache cap at inference."
## 3.3 Block Design
**Covers:** §3.3; Figure 4

- Layer: "Each layer pairs an Ark mixer (Figure 4) with a gated MLP [Shazeer, 2020]."
- Mixer steps: "The mixer (1) projects the input into values `v`, router scores `r_tilde_t`, decay gates `f_t`, and per-branch queries and keys; (2) routes each entry (Section 3.1); (3) reads out both memories under a shared normalizer; and (4) RMS-normalizes the output, applies a swish output gate [Yang et al., 2024a], and projects it back to the model dimension."
- Same-notation caveat: "Equation (5) used the same `q,k` in both branches, but they differ in two ways."

![Ark mixer block diagram](images/source-p7-2.png)

> "Figure 4: **Ark mixer.** Each kernel has its own normalized queries and keys (`q,k` exponential; `q_tilde,k_tilde` linear, with LoRA dashed). Retained entries are appended to the KV cache (blue) and the rest update the recurrent state (orange). Both are read under a shared normalizer, then normalized, gated, and projected."

- **Branch-specific query and key adapters.** "The same queries and keys feed two substantially different operations: exact retrieval over a few retained entries, and compression of all others into a fixed-size state. One set of projections is therefore unlikely to serve both [Zhang et al., 2025]. We add low-rank adapters (QK LoRA) [Hu et al., 2022] to the shared projections for the linear branch only, before normalization (`q_tilde,k_tilde` in Figure 4); the exponential branch uses the base projections."
- **Per-branch query–key normalization.** "Each branch normalizes its own queries and keys with RMSNorm (QK RMSNorm; Henry et al., 2020), keeping their scales comparable under the shared normalizer."
- Convolutions: "Short convolutions reduce recall here, so the block omits them; §6 ablates all three choices."
