> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Efficient Computation of Ark
**In one sentence:** Once routing is fixed, Ark computes Equation 4 exactly by running packed exponential attention over only retained keys and a log-space chunkwise recurrence over the full sequence with retained entries masked out, then merging the two branches through their log-masses.
## Key points
- Once routing is fixed the two branches run independently and interact only through the shared denominator of Equation 5, each returning a partial result merged in a final step; all algorithms are implemented as Triton kernels.
- Neither branch re-indexes time, so decay covers every intervening token and the split introduces no approximation: together the branches compute Equation 4 exactly.
- The exponential branch gathers retained entries into a contiguous buffer so pairwise work scales with |R| rather than T, using one prefix scan per KV group and decay as a logit offset L(t) − L(p_j), with future-only tiles skipped and online softmax accumulated in FP32.
- The linear branch handles the default c*_lin = 0.9 (≈90% of entries), so instead of packing it runs a chunked recurrence over the entire sequence with retained entries masked via φ(k_j) = (1 − r_j) φ(k_j), i.e. −∞ in log space, while keeping forget gates at every position.
- Prefill runs in three stages — local attention plus chunk summaries, sequential state scan combining log-masses and normalized means, and query readout combining decayed boundary state with local keys — storing per-feature normalized mean V̄_d = S_d / z_d and log-mass log z_d.
- Each branch returns a normalized output and log-mass (o_t^lin, log Z_t^lin) and (o_t^exp, log Z_t^exp), merged by softmax over log-masses so the result equals Equation 5 without forming raw sums; a branch with no keys has log-mass −∞ and zero weight.
- Decoding applies the Equation 7 routing threshold per token: r_t = 0 updates the recurrent state, r_t = 1 appends key/value/position/cumulative log-forget L(t) to the KV cache while the recurrent state still decays, and retained steps only write d_k log-masses when f_t > 0, skipping the d_k × d_v mean-matrix store.
- Attention work is O(T d_k d_v + T C (d_k + d_v) + T |R(T)| (d_k + d_v)), so the only quadratic term scales with T |R(T)| rather than T^2 — about one-tenth the pairwise work at ≈10% retention — and Ark uses fewer logical decode accesses than full attention beyond about 136 tokens for d_k = d_v = 128 and ρ = 0.1.
---
**Covers:** Section 4 Efficient Computation of Ark, §§4.1–4.5
## 4 Efficient Computation of Ark — exact split
This section presents the algorithms that compute Equation 5 efficiently and their costs; all are implemented as Triton kernels [Tillet et al., 2019] in the authors' code.
Once routing is fixed, the two branches can run independently: the exponential branch attends only over retained keys, and the linear branch runs a recurrence over the sequence with retained entries masked out.
The branches interact only through the shared denominator of Equation 5, so each branch returns a partial result and a final step merges them.
Neither branch re-indexes time:
- The exponential branch stores each retained entry with its original position and computes f_{j:t} from it, so decay between a query and a retained key covers every token in between, including those sent to the recurrent state.
- The linear branch likewise applies the forget gate at every position, including retained ones (Appendices C.1 and C.2).
- Splitting therefore introduces no approximation: together, the two branches compute Equation 4 exactly.
## 4.1 Exponential Branch: Packed Attention
The exponential branch gathers retained entries into a contiguous buffer, so its pairwise attention work scales with |R| rather than T.
Packing uses one prefix scan over the routing mask per KV group and produces the packed keys and values together with four pieces of metadata:
1. the original position p_j of each retained entry;
2. for each query position, the number of retained keys at or before it, which gives its causal frontier;
3. the number of retained keys in the group, used to mask padding;
4. the cumulative log-forget gate L(p_j), where L(t) = sum_{u ≤ t} log f_u, at each retained position, used for decay.
The packed-attention Triton kernel then runs over the packed buffer:
- Following FoX [Lin et al., 2025], it adds decay as a logit offset L(t) − L(p_j) = log f_{p_j:t} using the stored L(p_j), so gaps between retained keys cost nothing extra.
- Because packed keys are sorted by position, tiles entirely in the future are skipped, interior tiles are fully causal and need no per-pair comparison, and only boundary tiles need causal masking (Figure 5).
- Query heads in a KV group reuse the packed data and metadata, and online softmax [Milakov and Gimelshein, 2018, Dao et al., 2022] accumulates in FP32 (Algorithms 1 and 2).
![Causal attention before and after KV packing](images/source-p8-1.png)
Figure 5: **Causal attention before and after KV packing.** (_Left_) The router retains keys 0, 2, and 10 and folds the others into the recurrent state. (_Right_) Packing moves the retained keys into three KV slots while preserving their absolute positions p_j. A packed key is causal when p_j ≤ t; sorted position stamps let future-only tiles be skipped.
## 4.2 Linear Branch: Log-Space Chunkwise Recurrence
The linear branch takes a different approach. With the default target c*_lin = 0.9 (§5), about 90% of entries are assigned to it, so packing would save little work while requiring the same metadata for nearly every entry.
Instead, it runs a chunked recurrence over the entire sequence with no metadata, masking retained entries (r_j = 1, with r_j := r(x_j)) by suppressing their key contributions inside the Triton kernels while keeping their forget gates:
- φ(k_j) = (1 − r_j) φ(k_j).
- In log space: log φ(k_j)_d = log φ(k_j)_d if r_j = 0, −∞ if r_j = 1.
- The masked log contributions therefore produce zero weights after exponentiation (e^{−∞} = 0).
- Queries and forget gates remain on the full timeline.
Separate recurrences for the numerator S and denominator z can be numerically unstable, so the method stores per feature d the normalized value mean V̄_d = S_d / z_d and log-mass log z_d, updating masses in log space.
Prefill has three stages (Figure 6):
**1. Local attention and chunk summaries.** Let C_c denote the token positions in chunk c. Each chunk independently computes causal log-scores A_{t,j} = logsumexp_d [log φ(q_t)_d + log φ̂(k_j)_d] + Δ_{j→t}, for t,j ∈ C_c, j ≤ t, where φ̂(k_j) equals φ(k_j) for entries assigned to the linear kernel and zero otherwise, and Δ_{u→v} = sum_{t=v}^{u+1} log f_t includes forgetting at every intervening position. The chunk also summarizes its keys and values at its final position: for each feature, max-shifted key weights give a weighted value mean V̄_{c,d} and a log-mass log z_{c,d}^{loc}.
**2. State scan.** The scan first decays the incoming state by adding the chunk's log-decay to its log-mass, then merges the decayed incoming state with the local summary via logaddexp on log-masses and normalized-weight mixing of means. State propagation therefore combines log-masses and normalized means rather than raw weighted sums. The scan is sequential across chunks and parallel across state entries.
**3. Query readout.** Each query combines the preceding boundary state, decayed to its position, with causal keys in its own chunk. Query features weight the boundary state's per-feature masses and means, yielding a boundary log-mass log Z_t^{prev} and normalized value V̄_t^{prev}. The boundary history then acts as one query-dependent weighted entry alongside the local keys, with log Z_t = logsumexp(log Z_t^{prev}, {A_{t,j}}_{j ∈ C_c, j ≤ t}) and o_t combining V̄_t^{prev} weighted by exp(log Z_t^{prev} − log Z_t) plus local values v_j weighted by exp(A_{t,j} − log Z_t). The Triton kernel evaluates these contributions under a common scale and normalizes once, in parallel across queries and chunks.
Appendix C provides the full summary and boundary readout equations and reset and empty-state handling.
![Log-space chunkwise attention](images/source-p10-1.png)
Figure 6: **Log-space chunkwise attention.** Chunks compute local log-scores A_{t,j} and KV contributions in parallel, applying causal and routing masks. Local KV contributions are (V̄_c, log z_c^{loc}). The scan applies decay and logaddexp to the masses and mixes means with normalized weights, producing (V̄_c^{acc}, log z_c^{acc}). Readout jointly normalizes local and incoming-state contributions by logsumexp. Interaction map adapted from GLA [Yang et al., 2023].
## 4.3 Merging the Branches
Each branch returns, for query t, a normalized output and its log-mass (the log of that branch's denominator in Equation 5): (o_t^{lin}, log Z_t^{lin}) and (o_t^{exp}, log Z_t^{exp}), where Z_t^{lin} = φ(q_t)^⊤ z_t and Z_t^{exp} = sum_{j ∈ R(t)} exp(q_t^⊤ k_j) f_{j:t}.
This form is kept rather than the raw numerator and denominator because exponential scores and decay accumulated over long contexts can overflow or underflow when summed directly. As in online softmax, each branch tracks its scale in log space.
Each output is weighted by its branch's share of the total mass:
- (w_t^{lin}, w_t^{exp}) = softmax(log Z_t^{lin}, log Z_t^{exp})
- o_t = w_t^{lin} o_t^{lin} + w_t^{exp} o_t^{exp}.
This equals Equation 5, the sum of the two numerators divided by the combined denominator, computed without forming either raw sum. A branch with no keys has log-mass −∞ and receives zero weight.
## 4.4 Decoding
At decode time, the block applies the routing threshold from Equation 7 to each new token. For a fixed layer and KV group, write r_t := r(x_t).
- An entry with r_t = 0 updates the recurrent state; an entry with r_t = 1 appends its key, value, original position, and cumulative log-forget value L(t) to the KV cache.
- Every query reads both the recurrent state and the KV cache. The packed-attention Triton kernel uses the stored positions for causality and the stored log-forget values for decay.
- The unnormalized linear state follows Equation 6. When r_t = 1, the current key is inserted only into the KV cache, while the existing recurrent state still decays: S_t = f_t S_{t−1} and z_t = f_t z_{t−1}.
- For f_t > 0 and a feature with positive mass, this common factor cancels in the stored mean: V̄_{t,d} = S_{t,d} / z_{t,d} = f_t S_{t−1,d} / f_t z_{t−1,d} = V̄_{t−1,d}, with log z_{t,d} = log z_{t−1,d} + log f_t. Changing the log-mass alone therefore represents decay of both the numerator and denominator.
This cancellation makes retained steps cheap: when r_t = 1 and f_t > 0, the decode kernel writes only the d_k log-masses and skips the d_k × d_v mean-matrix store. The state is updated once per KV group and shared across its query heads, and the two readouts are merged as in §4.3.
## 4.5 Cost and Memory
Training and prefill are typically compute-bound, whereas decoding is often limited by memory bandwidth. The analysis therefore covers arithmetic work for training/prefill, and persistent storage and memory accesses for decoding.
**Prefill and training work.** Counting attention work only (no projections or router supervision; batch and heads suppressed), a length-T sequence with chunk size C ≤ T costs O(T d_k d_v + T C (d_k + d_v) + T |R(T)| (d_k + d_v)). The terms are the linear path's chunk summaries and boundary reads, its within-chunk contractions, and exponential attention over the retained keys; the cross-chunk scan adds only O(⌈T/C⌉ d_k d_v). The only quadratic term thus scales with T |R(T)| rather than T^2: at the default ≈10% retention, exponential attention does about a tenth of the pairwise work of full attention. The backward pass has the same asymptotic order.
**Decode memory accesses.** After decode step j, Ark stores O(d_k d_v + d_k + (d_k + d_v) sum_{i ≤ P+j} r_i) elements per request, layer, and KV group: a fixed-size recurrent state plus the retained entries, where P is the prompt length. This excludes transient storage, such as prefill's chunk summaries and boundary states, and training activations.
Each decode step reads the recurrent state, writes its mean matrix only when the new entry is assigned to the linear kernel, updates the log-masses, and reads every retained KV entry; full attention instead reads all P + j entries. If each entry is retained with probability ρ and G tokens are generated, the expected logical scalar accesses per step, averaged over generation, are (2 − ρ) d_k d_v + 2 d_k + ρ (d_k + d_v) T̄ for Ark versus (d_k + d_v) T̄ for full attention, with T̄ = P + (G + 1)/2 (Appendix C.7). This idealized count excludes reset writes, metadata, new KV writes, model weights, workspace traffic, and cache effects. For ρ < 1, Ark therefore uses fewer logical accesses than full attention once T̄ > [(2 − ρ) d_k d_v + 2 d_k] / [(1 − ρ)(d_k + d_v)], about 136 tokens for d_k = d_v = 128 (the 2B models of §5.2) and ρ = 0.1.
