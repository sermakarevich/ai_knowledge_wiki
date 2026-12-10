> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Background: Softmax vs Linear Kernels
**In one sentence:** Ark routes between two causal-attention kernels — softmax (exponential kernel, exact but needs a linearly growing KV cache) and linear (factorizable kernel, fixed-size recurrent state) — joined by one shared temporal-decay mechanism, paying softmax cost only on retained keys and linear cost on all tokens.
## Key points
- Softmax attention uses the strictly positive exponential dot-product kernel `sim_exp(q_t, k_j) = exp(q_t^T k_j)` (with `1/sqrt(d_k)` absorbed into queries) and must store all past keys and values in a KV cache that grows linearly with context length and dominates long-context inference memory.
- Linear attention uses a factorizable kernel `sim_lin(q_t, k_j) := phi(q_t)^T phi(k_j)` with an elementwise non-negative feature map `phi`, plus `1/sqrt(d_k)` scaling absorbed into `phi(q_t)`, and a strictly positive map (or small positive constant) to keep the denominator nonzero.
- Because the linear kernel factorizes, the full history is summarized by fixed-size recurrent states `S_t` (dimension `d_k x d_v`) and `z_t` (dimension `d_k`), updated incrementally as `S_t = S_{t-1} + phi(k_t) v_t^T` and `z_t = z_{t-1} + phi(k_t)` before decay is added.
- Ark keeps the normalized linear form with denominator `phi(q_t)^T z_t`, whereas many recent linear-attention models drop that denominator.
- The exponential kernel has no exact finite-dimensional feature map over unrestricted real inputs, so it cannot be summarized into a fixed-size recurrent state the way linear attention can.
- Both kernels run over `h` query heads with grouped-query attention sharing `h_kv <= h` key–value heads: each KV group holds one key/value set read by `h / h_kv` query heads, hence one KV cache (softmax), one recurrent state (linear), or one of each in Ark, with memory counted per KV group.
- Temporal decay multiplies each similarity score by a cumulative forget factor from data-dependent gates `f_u in (0, 1]`, applies equally to both kernels as their shared positional mechanism, and preserves the linear recurrent form as `S_t = f_t S_{t-1} + phi(k_t) v_t^T, z_t = f_t z_{t-1} + phi(k_t)`; RoPE is rejected for the linear branch because rotating non-negative features can produce negative scores and break the positive-denominator guarantee.
- Compute/memory split: softmax costs `O(T_q T_k (d_k + d_v))` operations with tiled storage `O(T_q (d_k + d_v) + T_k (d_k + d_v))` plus an `O(T_k (d_k + d_v))` per-KV-group KV cache in decoding, while chunkwise linear (block size `C`) costs `O(T (C (d_k + d_v) + d_k d_v))` and keeps only `O(d_k d_v + d_k)` recurrent state at inference; Ark pays both but on different sets — chunkwise linear over all `T` tokens, exponential attention only over the `T_k` retained keys.
---
**Covers:** Section 2 Background (chunk pp. 3–4): softmax vs linear kernels, shared temporal decay, compute/memory costs
## 2.1 Causal Attention: two kernels
**Covers:** Section 2.1, causal attention setup and kernel families
> "We review the two kernels that Ark routes between, the decay mechanism they share, and the cost of computing each."

Setup: `X in R^{T x d}` is a sequence of `T` token embeddings; queries `Q in R^{T x d_k}`, keys `K in R^{T x d_k}`, values `V in R^{T x d_v}` are learned projections of `X`, with `q_t, k_t, v_t` their `t`-th rows. Causal attention outputs at position `t` a similarity-weighted average over positions `j <= t`. The chunk assumes throughout that similarity scores are non-negative and the denominator is nonzero.

| Kernel | Similarity `sim(q_t, k_j)` | State / memory | Exact chunk wording |
|---|---|---|---|
| Softmax | `exp(q_t^T k_j)` (exponential dot-product, `1/sqrt(d_k)` absorbed into queries) | KV cache of all past keys and values; cache "grows linearly with context length and dominates long-context inference memory" | "Softmax Attention uses the strictly positive exponential dot-product kernel" |
| Linear | `phi(q_t)^T phi(k_j)` with elementwise non-negative `phi: R^{d_k} -> R^{d_k}` ("linear kernel, since it is an inner product in feature space"); `1/sqrt(d_k)` scaling absorbed into `phi(q_t)` | Fixed-size recurrent states `S_t` and `z_t`; "the entire history is summarized by the fixed-size recurrent states S_t and z_t, which are updated incrementally" | "Linear attention avoids a growing KV cache by using a kernel that factorizes through a feature map" |

Normalized linear output (Eq. 2 in chunk, reconstructed from garbled parse; per-token terms only as stated in chunk):

- Numerator state: `S_t = sum_{j=1..t} phi(k_j) v_j^T in R^{d_k x d_v}` (chunk parse renders the product dimension ambiguously; state is described as fixed-size recurrent).
- Normalizer state: `z_t = sum_{j=1..t} phi(k_j) in R^{d_k}`.
- Output: `o_t = S_t^T phi(q_t) / (phi(q_t)^T z_t)`.
- Incremental form (before decay): `S_t = S_{t-1} + phi(k_t) v_t^T` and `z_t = z_{t-1} + phi(k_t)`.

Two explicit contrasts the chunk draws:

- "We keep this normalized form; many recent linear-attention models drop the denominator `phi(q_t)^T z_t`."
- "This is the property softmax attention lacks: the exponential kernel has no exact finite-dimensional feature map over unrestricted real inputs, so it cannot be summarized this way; the resulting recall limitations are discussed in Section 8."
## Heads and KV groups
**Covers:** Section 2.1, "Heads and KV groups" paragraph
> "Both kernels run in parallel over `h` query heads."

With grouped-query attention, the `h` query heads share `h_kv <= h` key–value heads: each KV group holds one set of keys and values read by all its `h / h_kv` query heads, "and hence one KV cache (softmax attention), one recurrent state (linear attention), or, in Ark, one of each." The equations describe a single query head and its KV group, and memory is counted per KV group.
## Temporal decay: the shared positional mechanism
**Covers:** Section 2.1, "Temporal Decay" through Eq. (3)
> "A causal mask restricts a query to past keys but does not encode their distance."

- RoPE rotates queries and keys before their dot product, but "RoPE does not combine cleanly with normalized linear attention: rotating the non-negative features `phi(q), phi(k)` can produce negative scores, so the denominator is no longer guaranteed positive."
- Instead, temporal decay "multiplies each similarity score by a cumulative forget factor" and "[b]ecause it applies equally to both kernels, it gives the two branches of Ark one shared positional mechanism (Section 3)."
- Gates `f_u in (0, 1]` are data-dependent, computed from each token; the decayed output (Eq. 3) weights each `sim(q_t, k_j) v_j` term by `f_{j:t}` (cumulative product over `u = j+1..t`), with the empty product giving `f_{t:t} = 1`.
- With a constant gate, `f_{j:t}` depends only on distance `t - j`; with varying gates, on the intervening positions. The chunk notes: "This product notation follows Dao and Gu [2024]."
- Kernel identities: "With the exponential kernel, Equation 3 is Forgetting Attention [Lin et al., 2025]; with the linear kernel, it is linear attention with a scalar data-dependent gate, as in Mamba-2."
- Decay preserves the linear recurrent form: `S_t = f_t S_{t-1} + phi(k_t) v_t^T, z_t = f_t z_{t-1} + phi(k_t)`, with `S_0 = z_0 = 0`.
## 2.2 Computing causal attention
**Covers:** Section 2.2, compute and memory costs
Let `T_q` and `T_k` be numbers of query and key positions. In standard self-attention `T_q = T_k = T`, kept separate because "in Ark the exponential branch attends only to the retained keys, so `T_k` can be much smaller than `T`."

| Branch | Operations | Storage / memory (per KV group) |
|---|---|---|
| Softmax | `O(T_q T_k (d_k + d_v))` for query–key scores applied to values; "highly parallelizable"; naive materializes an `O(T_q T_k)` attention matrix while "tiled implementations avoid this matrix" | Tiled: `O(T_q (d_k + d_v) + T_k (d_k + d_v))` for queries, keys, values, outputs, "up to hardware-dependent workspace"; decoding KV cache: `O(T_k (d_k + d_v))` |
| Linear | Naive recurrence is sequential, "which limits parallelism in training and prefill"; chunkwise (block size `C`) splits the sequence into blocks, processing within a block in parallel and passing state between blocks; for `T_q = T_k = T`, cost `O(T (C (d_k + d_v) + d_k d_v))`, "interpolating between the recurrent form (`C = 1`) and the fully parallel form (`C = T`)" | Inference keeps only fixed-size recurrent states: `O(d_k d_v + d_k)` |

Closing allocation rule (verbatim): "Ark pays both costs, but on different sets: the chunkwise linear pass runs over all `T` tokens, while exponential attention runs only over the `T_k` retained keys (Section 4)."
