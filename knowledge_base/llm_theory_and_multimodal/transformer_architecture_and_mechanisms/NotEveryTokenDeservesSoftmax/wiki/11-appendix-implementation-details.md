[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# C Extended Implementation Details
**In one sentence:** Once routing is fixed, Equation 5 splits into exponential-branch and linear-branch numerator/denominator terms computed by packed causal attention and log-space chunkwise recurrence and merged by log-mass weighting, with full prefill/decode algorithms and a decode memory-access model.
## Key points
- Once routing is fixed, Equation 5 separates into four terms: the numerator and denominator of the exponential branch and the numerator and denominator of the linear branch.
- Notation uses query `q_t` in R^[d][k] at position `t` and key/value `(k_j, v_j)` at position `j`, with forget gates `f_u` from Equation 3 parameterized to lie in `(0, 1)` so all log-gates are finite.
- The exponential branch stores only retained entries packed in original-position order into one-based slots `n = 1, ..., |R(T)|`, where slot `n` holds `(p_n, k_{p_n}, v_{p_n})`; without routing (`r ≡ 1`), `p_n = n` and this reduces to contiguous forgetting attention [Lin et al., 2025].
- Packing uses one prefix scan over the routing mask per KV group and produces four metadata items shared by query heads in the group: original positions `p_n`, per-query retained counts `|R(t)|` defining the causal frontier, total retained count `|R(T)|` for padding masking, and cumulative log-forget `L(p_n)` as the decay offset.
- The linear branch computes `S_t^T phi(q_t)` and `phi(q_t)^T z_t` with default `phi = 1 + elu`, stores per-feature recurrent state as normalized value mean `V-bar_{t,d} = S_{t,d} / z_{t,d}` plus log-mass `log z_{t,d}`, and excludes retained entries by setting their key log-features to `-∞` while keeping forget gates on the full timeline.
- Branch outputs are merged via Equation 12 as a log-mass-weighted average with `c_t = max(log Z_t^[lin], log Z_t^[exp])` subtracted to keep exponents non-positive and no denominator floor added; an empty branch has log-mass `-∞` and zero weight, and with the default `1 + elu` both branches cannot have zero mass.
- The chunk covers Appendices C.1–C.3 in full and begins C.4 packed softmax prefill (Algorithms 1–2) but truncates at the Algorithm 1 header, so full prefill/decode algorithms and the C.7 decode memory-access model are not present in this chunk text.
---
## C.1 Exponential Branch: Packed Causal Attention
**Covers:** Appendix C.1

The branch computes the numerator and denominator of the exponential branch in Equation 5, with normalized output given as Equation 10:

> Mathematical formulation with `q_t^T k_{p_n} + L(t) - L(p_n)` logit offset, summed over `n : p_n ≤ t`.

Quoted implementation points:

> "The forward and backward passes follow Lin et al. [2025], which implements forgetting attention with the same `L(t) − L(p_n)` logit offset and differentiates through the cumulative sum `L` to obtain gradients for log `f`."

> "Our Triton kernel differs in one respect: FoX assumes contiguous keys (slot `n` holds position `n`), whereas here only retained entries are stored, so slot `n` may hold any original position `p_n`."

Packing metadata (per KV group, as in Section 4.1):

| # | Metadata | Use |
|---|---|---|
| (i) | original position `p_n` of each slot | position comparison / decay offset |
| (ii) | per-query retained count `\|R(t)\|` | causal frontier: slot `n` causal for query `t` iff `n ≤ \|R(t)\|` |
| (iii) | total retained count `\|R(T)\|` | mask padding slots |
| (iv) | cumulative log-forget `L(p_n)` of each slot | decay offset, stored at packing time |

Additional details:

- Query heads in a KV group share these metadata.
- In training, the forward Triton kernel reuses the same counts but gathers `L(p_n)` from the cumulative log-forget timeline rather than storing it at packing time; the backward one compares positions directly (`p_n ≤ t`).
- Because slots are sorted by position, key tiles entirely beyond a query tile's causal frontier are skipped, interior tiles are fully causal and need no per-pair comparison, and only boundary tiles are masked (Figure 5).
- Cumulative log-forget is defined as `L(t)` with `L(0) ≜ 0`, always evaluated at original positions, so that `f_{j:t} = exp(L(t) − L(j))` as in Equation 3.
- Forgetting-matrix example: for `T = 5` with routing `r = [1, 0, 1, 0, 0]`, the exponential branch stores only retained keys `k_1` and `k_3` (`p_1 = 1`, `p_2 = 3`); each decay term covers the full distance from the key's original position to the query, including forget gates of positions assigned to the linear kernel (Figure 8).

## C.2 Linear Branch: Log-Space Chunkwise Recurrence
**Covers:** Appendix C.2

The branch computes `S_t^T phi(q_t)` and `phi(q_t)^T z_t`, the numerator and denominator of the linear branch in Equation 5. Let `R-bar(t) = [t] \ R(t)` denote entries up to `t` assigned to the linear kernel.

Mathematical formulation mirrors Equation 10 with exponential kernel replaced by linear kernel `phi(q)^T phi(k)` (Item 2; default `phi = 1 + elu`), given as Equation 11:

> `o_t^[lin] = [sum over j in R-bar(t)] / [sum over j in R-bar(t)] = S_t^T phi(q_t) / phi(q_t)^T z_t`.

State and return values:

- Recurrent state is stored per feature `d` as normalized value mean `V-bar_{t,d} = S_{t,d} / z_{t,d}` and log-mass `log z_{t,d}`.
- For each query, the branch returns `o_t^[lin]` and its log-mass `log Z_t^[lin] = log phi(q_t)^T z_t`.
- The three prefill stages are shown in Figure 6 and given in full in Appendix C.5.

No-metadata and masking implementation:

> "Unlike the exponential branch, the linear branch uses no packing metadata: its inputs are queries, keys, values, forget gates, and the routing mask."

- Retained entries are excluded by setting their key log-features to `−∞` in the Triton kernels, so their weights vanish after exponentiation; values are unchanged.
- This is equivalent to masked key features `phi(k_j) = (1 − r_j) phi(k_j)` of Section 4; the feature–value update vanishes without modifying `v_j`.
- The mask is shared by all query heads in a KV group.
- Forget gates remain on the full timeline, so a retained entry still contributes its gate to decay between entries assigned to the linear kernel.
- Queries remain dense because every position reads the linear history; the linear branch is therefore a standard gated linear-attention recurrence over the contiguous sequence, with no gap-aware indexing.

Forgetting-matrix example for the same `T = 5, r = [1, 0, 1, 0, 0]`: the linear branch reads keys `k_2, k_4, k_5` through the recurrent state; each decay term runs from the key's position to the query and includes forget gates of retained positions (Figure 8). The linear-branch algorithms additionally handle `f_u = 0` defensively, which resets history.

## C.3 Branch Combination
**Covers:** Appendix C.3

For query `t`, each branch returns its normalized output and log-mass, `(o_t^[exp], log Z_t^[exp])` and `(o_t^[lin], log Z_t^[lin])`, where `Z_t^[exp]` and `Z_t^[lin]` are the two branch denominators in Equation 5. The branch-normalized outputs in Equations 10 and 11 are therefore intermediate quantities.

Final merge (Section 4.3), given as Equation 12:

> `o_t = w_t^[lin] o_t^[lin] + w_t^[exp] o_t^[exp]`, with weights from `exp(log Z_t^[beta] − c_t)` normalization over `beta ∈ {lin, exp}` and `c_t = max(log Z_t^[lin], log Z_t^[exp])`.

Quoted properties:

> "This equals the sum of the two numerators divided by the combined denominator."

> "Subtracting `c_t` keeps both exponents non-positive, and no denominator floor is added."

Empty-branch handling:

- A branch with no contributing keys has log-mass `−∞` and receives zero weight, so when only one branch has positive mass, its normalized output is returned directly.
- Both branches can have zero mass only with feature maps that are not strictly positive, never with the default `1 + elu`.
- In that case the output and its gradients through the merge are defined to be zero.

## C.4 Packed Softmax Prefill Algorithms (truncated)
**Covers:** Appendix C.4 (header/introduction only in this chunk)

Algorithms 1 and 2 give packing and tiled attention for the exponential branch during prefill. Stated conventions:

- Batch indices are suppressed; `h` indexes query heads and `kappa(h)` is the corresponding KV group.
- Router decision `r_{j,kappa} = 1` marks a retained entry, and `L_kappa(t)` denotes cumulative log-forget (group index suppressed).
- Prefix differences assume finite log-gates, guaranteed by gate parameterization (`f_t ∈ (0, 1)`); the exponential branch therefore needs no reset handling.
- Positions and packed slots are one-based, and `t_0` is the original position of the first query (`t_0 = 1` for full-sequence prefill).
- Query tiles `I` contain up to `B_Q` consecutive query rows; key tiles `J` contain up to `B_K` consecutive packed slots.
- Packing preserves original-position order, so slot `n` is causal for query position `t` iff `n ≤ c_kappa(t)`, the number of retained keys at or before `t`.
- Query heads reuse packing metadata of their KV group; the Triton kernel processes fully causal and boundary tiles in separate loops.
- Exponentials are written in natural-log form; the Triton kernel uses the equivalent base-two form.
- The chunk text ends at the heading "**Algorithm 1** Packed attention prefill: packing and metadata (per KV group)"; the algorithm bodies, full prefill/decode algorithms, and C.7 memory-access model are absent from the provided chunk.
