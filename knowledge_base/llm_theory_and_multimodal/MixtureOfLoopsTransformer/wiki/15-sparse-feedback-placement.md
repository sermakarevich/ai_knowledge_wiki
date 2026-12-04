[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Sparse Feedback Placement, Cross-Token Recursion, and Loop-Forcing Training
**In one sentence:** Stabilization results extend to sparse (e.g. alternating-layer) feedback placement, single-traversal decoding trades same-token looping for cross-token memory recursion with deeper prefix paths than non-looped stacks, and loop forcing plus shared-readout alignment makes 2-loop training support recursive MoL/MoL-Hybrid continuation with near-identical continuation CE.
## Key points
- Proposition 1 and Corollaries 1–2 extend to sparse feedback such as the alternating-layer MoLT-KV checkpoint: non-feedback layers read only causal current-loop sequence KV at j ≤ t plus current-loop depth KV, without preceding-loop KV.
- Under sparse feedback, position induction tracks every non-feedback layer's current-loop sequence KV cache plus normalized loop outputs zᵗᵣ, and at r ≥ t + 2 both z^{<t}_{r−1} and each non-feedback layer's current-loop sequence KV at j < t have stabilized.
- Multi-loop computation survives single traversal via cross-token recursion: from each earlier token j < t the longest causal path is (t − j + 1)L blocks in MoLT-KV or (t − j + 1)L_E + L_D blocks in U-MoLT, always at least the fixed 2-loop depth since t − j + 1 ≥ 2.
- Fixed 2-loop prefix paths already exceed a non-looped L-layer stack (at most L blocks): up to 2L blocks in MoLT-KV and 2LE + LD blocks in U-MoLT, or 3L/2 blocks at equal split LE = LD = L/2.
- Loop forcing restores sequence parallelism for loop-KV training: loop 1 computes z₁ in parallel, each later loop r ≥ 2 evaluates F_t conditioned on preceding-loop outputs z^{<t}_{r−1} instead of sequential z^{<t}_⋆, so training runs in N parallel passes instead of T sequential steps with every loop supervised by Eq. (8).
- 2-loop training never shows F_t its own outputs (memory KV comes from loop-1 outputs z^{<t}₁), yet three choices support the shift to recursive self-generated memory: shared prediction readout aligning z₁ and z₂, embedding restart anchoring each token to e(x_t), and normalization bounding activations/logits over arbitrarily long histories.
- Loop-loss weights trade loop-1 CE against loop-2 CE (Table 3): raising relative loop-2 weight lowers loop-2 CE but raises loop-1 CE; with detached gradients only loop-1 loss enters z₁, with open gradients later-loop losses also refine earlier outputs through memory KV.
---
## Extension to sparse feedback placement
**Covers:** sparse-feedback extension of Proposition 1 / Corollaries 1–2

> "The stabilization results in Proposition 1 and Corollaries 1 and 2 also extend to sparse feedback placement, such as the alternating-layer MoLT-KV checkpoint evaluated in Section 4.4."

- Each non-feedback layer reads causal current-loop sequence KV at j ≤ t and current-loop depth KV at t when enabled, without directly reading preceding-loop KV.
- Position induction therefore tracks every non-feedback layer's current-loop sequence KV cache together with normalized loop outputs zᵗᵣ.
- "At r ≥ t + 2, both z^{<t}_{r−1} and each non-feedback layer's current-loop sequence KV at j < t have stabilized."
- Layer induction at position t then determines each non-feedback layer's current-loop sequence KV at t, the raw output, and zᵗ_⋆.
- For Corollary 2, both schedules freeze and reuse the same loop-k current-loop sequence KV at every non-feedback layer over j < P, and MoL-Hybrid decoding matches every such unroll of depth s ≥ m + 2.

## Multi-loop computation over the prefix
**Covers:** stabilization bounds r ≥ t + 2 and s ≥ m + 2 as cross-token recursion

- "The stabilization bounds r ≥ t + 2 and s ≥ m + 2 reflect recursive memory propagation across tokens rather than repeated traversals of the same token."
- Non-looped L-layer Transformer: layer ℓ reads sequence KV only from layer ℓ of earlier tokens, information never feeds from deeper to shallower layers, so any causal path traverses at most L blocks.
- All-layer stacks analyzed: every shared-stack layer from layer 0 reads per-layer memory KV projected from completed normalized loop outputs at j < t.
- Fixed 2-loop path depths from earlier token x_j (j < t): up to 2L blocks in MoLT-KV and 2LE + LD blocks in U-MoLT; at LE = LD = L/2, U-MoLT reaches 3L/2 blocks, exceeding non-looped L.
- Under MoL decoding each token passes the shared stack once from e(x_t), yet each z⋆_j builds on earlier stabilized outputs; longest path from j < t is (t − j + 1)L (MoLT-KV) or (t − j + 1)LE + LD (U-MoLT), with t − j + 1 ≥ 2 so it is always at least fixed 2-loop depth.
- MoL-Hybrid continuation steps preserve the same cross-token recursion from frozen prompt outputs z^{<P}_k.
- "Because embedding restart removes same-token cross-loop dependence and strict-prefix memory excludes j = t, the current token traverses the shared stack only once along the path to its own output."
- "Loop KV therefore trades same-token looping for cross-token memory recursion."
- Within each traversal, current-loop depth attention over D_cur supplies same-position attention, and U-MoLT's cross-only decoder adds causal readout over normalized encoder outputs at j ≤ t; Table 2 measures their empirical contribution.

## B.2 Parallel training with loop forcing and cross-loop alignment
**Covers:** B.2 — loop forcing, exposure-bias analogy, three alignment mechanisms, Table 3 and Table 6 numbers

> "The preceding results identify the unroll computed by single-traversal decoding, leaving two practical questions. First, how can we train F_t without running a sequential recurrence across all T token positions? Second, how does training on 2 loops prepare the model to use recursively generated prefix memory KV, and how does this change in memory source affect continuation quality?"

Parallelizing feedback training with loop forcing:

- Under loop residual, training and fixed-loop inference execute the same N-loop computation; under loop KV, single-traversal decoding instead evaluates the token-ordered recurrence zᵗ_⋆ = F_t(x_t, z^{<t}_⋆), whose direct training needs T sequential steps.
- "Loop forcing restores sequence parallelism in the same way teacher forcing parallelizes autoregressive training."
- For each feedback loop r ≥ 2, loop forcing conditions F_t on the preceding loop's normalized outputs z^{<t}_{r−1} rather than on sequentially constructed prefix z^{<t}_⋆; loop 1 computes z₁ in parallel using current-loop sequence KV; each subsequent loop evaluates F_t in parallel across all positions.
- "The multi-loop loss in Eq. (8) supervises every loop with positive weight. Training therefore runs in N parallel passes instead of T sequential steps."
- Works with open or detached cross-loop gradients: "Open gradients let later-loop losses also refine earlier loop outputs through memory KV."

Cross-loop alignment and continuation quality:

- "The hardest extrapolation setting is N = 2, where F_t never sees its own outputs during training. Analogous to exposure bias in autoregressive decoding, 2-loop training evaluates F_t only on memory KV projected from loop-1 outputs z^{<t}₁."
- Loop-1 outputs are produced with current-loop sequence KV rather than by F_t itself; during MoL decoding F_t reads prefix memory KV from its own earlier outputs, and under MoL-Hybrid with k ∈ {1, 2} prefill loops it reads frozen prompt memory KV from z^{<P}_k plus recursively appended continuation memory.
- "Without alignment across loops, recursive extrapolation over hundreds of continuation tokens could cause representation drift."
- Mechanism 1 — shared readout: supervising next-token prediction at every loop encourages z₁ and z₂ to align; MoLT-KV maps each supervised z_r directly to logits via shared vocabulary projection; U-MoLT's shared cross-only decoder starts from X_{r,LE} and reads z_r through independent decoder KV projections across all L_D layers; both loops run the same shared stack from e(x_t). With detached gradients loop-1 loss is the only loss into z₁; with open gradients later-loop losses also reach z₁ through memory KV, and positive loop-1 weight stops z₁ being reshaped solely as internal feedback. "In Table 3, raising the relative weight on loop 2 lowers loop-2 CE but raises loop-1 CE."
- Mechanism 2 — embedding restart: each token's residual stream is anchored to e(x_t) with one shared-stack pass per token, so earlier outputs "enter only through softmax attention over prefix memory KV, competing with current-loop depth KV"; long MoL continuations "avoid compounding same-token residual drift away from e(x_t)."
- Mechanism 3 — normalization bounds: "even without a contraction assumption, normalization keeps activations and attention logits uniformly bounded across arbitrarily long recursive histories"; each layer forms a softmax convex combination before residual/FFN updates, and with norm-preserving RoPE plus per-head affine RMS QK normalization attention logits stay bounded; the same finite-layer induction bounds the L_D U-MoLT decoder layers.
- Training only supervises one feedback step z₁ → z₂, so it "does not train the recursion for extra gains over longer chains."
- Empirical result (Table 6): "MoL and MoL-Hybrid decoding achieve similar mean continuation CE to fixed 2-loop decoding on the evaluated windows. Across 8 windows totaling 7,168 teacher-forced targets, ΔCE relative to fixed 2-loop decoding stays between −0.0005 and +0.0014."

## B.3 Computation and KV storage — omitting unused decoder traversals
**Covers:** B.3 opening through Proposition 2 (decoder omission) and its inference consequence

- Single-traversal decoding and U-MoLT's cross-only decoder "remove repeated per-step traversals, unused decoder traversals, and per-loop prefix KV caches."
- "In U-MoLT, the cross-only decoder reads only encoder-sourced decoder KV and stays outside the encoder feedback path."
- Proposition 2 (Decoder omission): "Fix the encoder schedule and its outputs, and consider the deterministic cross-only decoder and prediction head in Eqs. (6) and (7). Every requested next-token distribution at position t is unchanged when all decoder work is omitted at unrequested loops. At requested loops, omitting decoder query, cross-attention, and feed-forward updates at other positions also leaves that distribution unchanged, provided decoder KV remain available at j ≤ t."
- Proof sketch given: decoder outputs are not fed back so omitting them at unrequested loops leaves later encoder loops unchanged; at requested t the decoder starts from raw encoder output at t and each layer depends only on preceding decoder state at t plus decoder KV from normalized encoder outputs at j ≤ t, so induction over decoder layers gives independence from other positions.
- Inference consequence: "For next-token inference, the decoder runs its query, cross-attention, and feed-forward updates only at the final prefill position and once per decoding step. It projects decoder KV only from the final normalized encoder outputs of prefill and of each decoding step."
- "In multi-loop prefill or decoding, all decoder work is skipped at intermediate loops."
- "Because Proposition 2 holds for any fixed encoder schedule, this omission applies to fixed-loop, MoL, and MoL-Hybrid decoding alike."
