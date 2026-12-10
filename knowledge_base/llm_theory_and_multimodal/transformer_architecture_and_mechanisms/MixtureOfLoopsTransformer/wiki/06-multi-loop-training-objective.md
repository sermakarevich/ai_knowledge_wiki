[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Multi-Loop Training Objective and Mixture-of-Loops Decoding
**In one sentence:** All loops share the same next-token targets with a weighted loss (Eq. 8) under loop forcing, and three decoding schedules (fixed-loop, MoL, MoL-Hybrid) trade exact multi-loop computation for single-traversal-per-token decoding that still preserves multi-loop prefix depth.
## Key points
- All loops share the same ground-truth token sequence and next-token targets, combining per-loop cross-entropy losses as `L = sum_r alpha_r L_r` with normalized weights `alpha_r = w_r / sum_k w_k`.
- In U-MoLT each supervised loop runs the decoder and prediction head to compute its own prediction loss, so each supervised loop trains its own prediction path.
- Loop forcing means positive weight on every loop for MoLT-KV and U-MoLT, training each feedback loop in parallel across tokens from the preceding loop's strict-prefix memory KV instead of sequentially decoded prefixes, reducing training from T sequential steps to N parallel passes.
- Allowing gradients through cross-loop feedback lets later-loop losses refine the earlier computation that produces feedback sources, while per-loop supervision still works when cross-loop gradients are detached.
- After 2-loop training, single-traversal decoding achieves similar mean continuation CE to fixed 2-loop decoding on the evaluated windows, supported by shared-readout supervision, embedding restart, and output plus QK normalization.
- Three decoding schedules are supported: fixed-loop decoding (N traversals per step, exact), MoL decoding (one traversal per token from empty caches), and MoL-Hybrid decoding (fixed-loop parallel prefill plus MoL single-traversal decoding).
- Embedding restart plus strict-prefix memory reads at `j < t` remove same-position cross-loop dependence, so every feedback loop becomes a strictly triangular recurrence: position 0 stabilizes by loop 2 and each later position stabilizes one loop after its prefix, with empty-cache MoL reaching the stabilized solution matched by every unroll of depth `r >= t + 2`.
- Under MoL-Hybrid-2, equal-split U-MoLT (`LE = LD = L/2`) matches a non-looped L-layer Transformer on all four dominant inference costs (prefill block depth `2LE = L`, quadratic prefill attention, L block traversals per decoding step, single persistent prefix KV history), leaving only `LE` extra memory KV projections and small depth attention scaling as `O(LE/T)`.
---
## Multi-loop objective (Eq. 8)
**Covers:** Section 9, Eq. (8)

All loops share the same ground-truth token sequence and next-token targets. For a general loop count `N`:

> `L_r = -1/|Omega| sum_{t in Omega} log p^r_theta(x_{t+1} | x_{<=t}), L = sum_{r=1}^N alpha_r L_r, alpha_r = w_r / sum_{k=1}^N w_k`

Where:

| Symbol | Meaning from chunk |
|---|---|
| `Omega` | Valid prediction positions |
| `p^r_theta` | Model's next-token distribution at loop `r` |
| `alpha_r` | Normalized weight setting each loop's contribution |

In U-MoLT, each supervised loop runs the decoder and prediction head to compute its prediction loss. Each supervised loop trains its prediction path; loop-loss weights are compared in Section 4.2.

## Loop forcing
**Covers:** Section 9, loop-forcing paragraph

For MoLT-KV and U-MoLT, applying Eq. (8) with positive weight on every loop defines loop forcing. Verbatim mechanism:

> "Analogous to teacher forcing, each feedback loop trains in parallel across tokens from the preceding loop's strict-prefix memory KV rather than from sequentially decoded prefixes, reducing training from T sequential steps to N parallel passes."

Additional claims from chunk:
- Allowing gradients through cross-loop feedback additionally lets later-loop losses refine the earlier computation that produces the feedback sources, while per-loop supervision remains applicable when cross-loop gradients are detached.
- After 2-loop training, single-traversal decoding achieves similar mean continuation CE to fixed 2-loop decoding on the evaluated windows (Section 4.4).
- Three design choices help support this shift to recursively generated prefix memory KV (Section B.2): shared-readout supervision encourages supervised loop outputs `z1` and `z2` to align; embedding restart anchors each token's residual stream to `e(x_t)`; output and QK normalization keep activations and attention logits bounded.

## Mixture-of-Loops decoding — overview
**Covers:** Section 3.5 intro

Three decoding schedules: fixed-loop decoding, Mixture-of-Loops (MoL) decoding, and MoL-Hybrid decoding.

- All MoLT variants support fixed-loop decoding, which preserves the chosen finite-loop computation.
- MoL decoding combines current-loop local KV with cached prefix memory KV and skips the preceding loops at each new token.
- In MoLT-KV and U-MoLT, embedding restart and strict-prefix loop KV feedback remove same-position cross-loop dependencies, enabling one traversal per decoding step.
- Both MoL decoding and MoL-Hybrid decoding use this single-traversal update, differing in how they initialize prompt memory KV.
- A traversal executes the full Transformer backbone in plain MoLT or the encoder in U-MoLT once, over either the prompt or one token position, while a decoder traversal executes the MoLT Decoder once over the requested positions.
- Prefill supplies the first continuation prediction, and each decoding step consumes one token to predict the next.

## Fixed-loop decoding
**Covers:** Section 3.5, fixed-loop decoding paragraph

- Fixed-loop prefill executes N traversals of the shared network, processing prompt positions in parallel within each loop.
- Fixed 2-loop decoding sets `N = 2`.
- Each loop retains its own prefix sequence KV cache.
- During decoding, each new input token passes through all N loops, reading and extending their respective caches before computing the final-loop prediction.
- MoLT-R also passes the current token's normalized output and selected local KV from each loop to the next; these same-position sources require the token's loops to execute in order.
- This preserves the chosen finite-loop computation and requires N network traversals per decoding step.

## Mixture-of-Loops (MoL) decoding
**Covers:** Section 3.5, MoL decoding paragraph

Applied from empty caches, MoL decoding processes the prompt one token at a time:

- At each position, one traversal starts from `e(x_t)`, jointly reads completed prefix memory KV at `j < t` and current-loop local KV through MoLA, and produces a new output.
- Memory KV projected from the normalized output are appended to the cache for later tokens.
- Decoding uses the same update, so both phases require one traversal per token.

## MoL-Hybrid decoding
**Covers:** Section 3.5, MoL-Hybrid decoding paragraph

MoL-Hybrid decoding combines fixed-loop parallel prefill with the MoL decoding update.

- MoL-Hybrid-1 and MoL-Hybrid-2 use 1-loop and 2-loop prefill, respectively, initializing prompt memory KV by projecting `z1` and `z2`.
- In U-MoLT, decoder KV come from the final prefill loop.
- The prediction at the final prefill position supplies the distribution for the first continuation token.
- Each decoding step uses one traversal and extends the retained caches, including memory KV projected from each new output.
- The history therefore combines finite-loop prompt caches with KV recursively appended during decoding, trading exact equivalence to an empty-cache sweep for parallel prompt processing.

## Key properties and inference costs
**Covers:** Section 3.5, key-properties paragraph

Because embedding restart and strict-prefix memory reads at `j < t` remove same-position cross-loop dependence, every feedback loop reduces to a strictly triangular recurrence across token positions:

- Position 0 has an empty prefix and stabilizes by loop 2 from any initial state, and each subsequent position stabilizes one loop after its prefix (Section B.1).
- Empty-cache MoL decoding therefore reaches the unique stabilized solution matched by every unroll of depth `r >= t + 2`.
- After a length-P prompt, MoL-Hybrid decoding preserves the same cross-token recursion over continuation positions `m = t - P >= 0`, matching any multi-loop unroll that holds the prompt fixed and updates only the continuation for `s >= m + 2` loops.
- Although each token traverses the shared stack once during decoding, recursive prefix memory propagation, current-loop depth KV, and U-MoLT's separate decoder preserve multi-loop prefix computation rather than collapsing to single-loop depth.
- Even with an equal split `LE = LD = L/2`, U-MoLT reaches at least `3L/2` blocks of causal path depth over earlier tokens, compared with at most `L` in a non-looped L-layer Transformer.

Efficiency gap closed in two steps:

1. Even under fixed 2-loop execution, omitting unused decoder traversals lets equal-split U-MoLT match a non-looped L-layer Transformer in full-prompt prefill block depth (`2LE = L`) and quadratic prefill attention, while keeping decoding traversals and persistent KV storage at 1.5x instead of 2x.
2. Switching to MoL or MoL-Hybrid decoding lowers both an L-layer MoLT-KV stack and any U-MoLT partition with `LE + LD = L` to L block traversals per decoding step and a single persistent prefix KV history for the shared stack, matching a non-looped L-layer Transformer in total persistent KV storage.

Further exact claims:
- Under MoL-Hybrid-2, equal-split U-MoLT therefore matches a non-looped backbone across all four dominant inference costs while retaining parallel prefill.
- Remaining decoding overhead is `LE` extra memory KV projections and small depth attention, scaling as an `O(LE/T)` fraction of sequence attention under full history.
- During 2-loop prefill, it also adds the single-position decoder readout at `P - 1`, prompt decoder KV projections, and extra memory KV projections.
- Section B gives formal proofs, loop-forcing alignment analysis, and complete traversal, KV-storage, and computational cost breakdowns for the all-layer loop KV architectures; Section 4.4 evaluates these schedules empirically.

## Experiments setup (chunk trailing edge)
**Covers:** Section 4 intro and Section 4.1 start

- The all-layer MoLA architecture in Section 3 is the reference for ablations.
- Order: S-size ablations of MoLT components and training choices, then scaling to larger dense and MoE models, then inference experiments comparing teacher-forced prediction quality and execution cost across schedules, then continued-pretraining comparison of Qwen3.5-0.8B-Base with and without MoLT adaptation.
- S-size (~113M) studies use an OLMo3-style pre-norm Transformer backbone of width 768 with grouped-query attention, QK normalization, and SwiGLU, organized as either a plain 12-layer model or a 6-layer loop stack plus 6-layer decoder.
- S-size training pipeline: GPT-2 tokenization, 1,024-token context, 3B training tokens from FineWeb.
- Scaling: 700M and 1.5B dense models and 3B MoE models with 660M active parameters, 400B training tokens, OLMo3 pipeline, OLMo-mix-0625-official mixture, Dolma2 tokenization, 4,096-token contexts.
- Qwen adaptation: from Qwen3.5-0.8B-Base, continued pretraining each compared architecture on 100B input tokens with the same Qwen tokenizer and 4,096-token context.
