> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# KV sharing and efficient looped decoding
**In one sentence:** Earlier looped models cut KV memory and compute by sharing, replaying, or overlapping loops but still run multiple loops per token, while MoLT-KV and U-MoLT remove same-position cross-loop dependence with embedding restart plus strict-prefix memory KV to allow single-traversal MoL decoding beyond the training loop horizon.
## Key points
- Cross-Layer Attention shares projected KV across adjacent layers, and looped models cut KV overhead by updating a shared cache, replaying selected loops, or sharing final-loop KV.
- Looped Prediction Transformer (LPT) jointly attends to a layer's first-loop KV cache plus a current-loop sliding window, but still uses residual feedback and runs all loops one after another for each token.
- Parallel Loop Transformer (PLT) lowers decoding delay by overlapping loops across token positions with shifted states, while LoopFold groups several loop depths for the same token prefix using predicted loop inputs and a corrector.
- MoLT-KV and U-MoLT restart each loop from token embeddings and only read memory KV from earlier positions (j < t), so a new token needs only one pass: read stored prefix memory KV and add its own memory KV.
- MoL-Hybrid decoding mixes parallel fixed-loop prefill for the prompt with single-traversal decoding updates, keeping prompt parallelism, lower decoding cost, and one lasting KV history for the shared stack.
- YOCO builds one shared global KV cache in a self-decoder and reuses it in a cross-decoder, and Universal YOCO loops the self-decoder that builds this cache.
- U-MoLT needs only one encoder–decoder pass per new token because its MoLT Encoder builds feedback memory with loop KV and its causal cross-only MoLT Decoder reads the normalized encoder output through separate per-layer decoder KV projections, so unused decoder passes at earlier prompt spots and middle loops can be skipped.
---
## KV sharing and efficient looped decoding
**Covers:** related work on KV sharing and efficient looped decoding

Sharing KV caches reduces memory and computation in deep and looped Transformers. The chunk lists:

- Cross-Layer Attention shares projected KV across adjacent layers [5].
- Recent looped models reduce KV overhead by "updating a shared cache, replaying selected loops, or sharing final-loop KV [12, 33, 45]".
- "Looped Prediction Transformer (LPT) jointly attends to a layer's first-loop KV cache and a current-loop sliding window, yet still relies on residual feedback and executes all loops sequentially per token [39]."
- "Parallel Loop Transformer (PLT) reduces decoding latency by overlapping loops across token positions via shifted states [61], whereas LoopFold batches multiple loop depths for the same token prefix using predicted loop inputs and a corrector [53]."
- "Rather than executing or overlapping multiple loops per token, MoLT-KV and U-MoLT eliminate same-position cross-loop dependence through embedding restart and strict-prefix memory KV, unlocking single-traversal MoL decoding beyond the training loop horizon."
- "Each new token reads cached prefix memory KV and appends its own memory KV in one traversal."
- "MoL-Hybrid decoding further combines parallel fixed-loop prefill with this single-traversal decoding update, retaining prompt parallelism alongside reduced decoding cost and a single persistent KV history for the shared stack."

## Decoder with encoder-sourced KV
**Covers:** related work on decoder with encoder-sourced KV

"Separating memory construction from prediction readout reduces both KV storage and prefill computation."

- "YOCO builds a shared global KV cache in a self-decoder and reuses it across a cross-decoder [55], and Universal YOCO loops the self-decoder that constructs this cache [56]."
- "DeepSeek-V4.1-Flash (CED) applies per-layer projections from the encoder output for global attention while retaining decoder-local sliding-window attention [14]."
- "LooM repeats decoder layers after the first over a fixed global memory [64], whereas Looped CED repeats the encoder while still evaluating all encoder rounds per token at inference [31]."
- "U-MoLT avoids both multi-loop decoding and cross-position decoder coupling. Its loop KV MoLT Encoder enables single-traversal MoL decoding with one encoder–decoder pass per generated token, while its causal, cross-only MoLT MoLT Decoder reads the normalized encoder output through independent per-layer decoder KV projections outside the encoder feedback path."
- "U-MoLT can therefore omit unused decoder traversals at earlier prompt positions and intermediate loops without changing requested predictions."

## Table 1 — Architectural comparison with related methods
**Covers:** Table 1: loop input, sequence KV, same-token depth KV, decoder design, decoding traversals per token

Verbatim header note from chunk: "Each row lists the loop input, sequence KV, same-token depth KV, decoder design, and decoding traversals per generated token. A dash indicates an absent component or a non-looped architecture."

Key rules quoted: "In MoLT-KV and U-MoLT, loop 1 reads current-loop sequence KV at j < t. Subsequent feedback loops read memory KV projected per layer from the preceding loop's output at j < t, whereas MoL decoding reads cached prefix memory KV projected from earlier tokens' outputs at j < t. Here enc. and dec. abbreviate encoder and decoder traversals, including self-decoder and cross-decoder stacks."

| Method | Loop input | Sequence KV | Depth KV (at t) | Decoder | Decode traversals |
|---|---|---|---|---|---|
| MoDA [70] | – | Current layer (j ≤ t) | Earlier layers | – | 1 |
| Feedback Transformer [17] | – | Layer-mixture memory (j < t) | – | – | 1 |
| LCKV [62] | – | Shared top-layer KV (j < t) | – | – | 1 |
| Recurrent Transformer [41] | – | Layer-output KV (j < t) | Own input (shared proj.) | – | 1 |
| LPT [39] | Residual state | First-loop + window (j ≤ t) | – | – | N |
| PLT [61] | Shifted residual | First-loop + gated window | – | – | N (overlapped) |
| Universal YOCO [56] | Residual state | Self-decoder (j ≤ t) | – | Cross-only (shared KV) | N enc. + 1 dec. |
| DeepSeek CED [14] | – | Encoder (j ≤ t) | – | Per-layer KV + local attn. | 1 enc. + 1 dec. |
| MoLT-R | Residual state | Current-loop (j ≤ t) | Current-loop & preceding-loop local KV | – | N |
| MoLT-KV | Embedding restart | Loop-output memory KV | Current-loop local KV (incl. own) | – | 1 (MoL) |
| U-MoLT | Embedding restart | Loop-output memory KV | Current-loop local KV (incl. own) | Cross-only (per-layer KV) | 1 enc. + 1 dec. (MoL) |

## Mixture-of-Loops Transformer — loop and feedback setup
**Covers:** Section 3 intro and Figure 3 visible attention relationships

- Given tokens "x0, ..., xT−1", a looped Transformer repeatedly applies a shared network to predict xt+1 from x≤t. "Each pass through the shared network is called a loop."
- "Passing computation from one loop into the next is referred to as cross-loop feedback, and we call subsequent loops after the first feedback loops."
- "In the residual-feedback Loop Model, each loop passes its final state to the next. Its intermediate representations are not retained for direct reads in later loops, and each token remains dependent on its own preceding-loop state."
- MoLT "uses KV as memory for selective reuse across depths and loops through Mixture-of-Loops Attention (MoLA)".
- "MoLT-R carries the preceding residual state forward and exposes retained local KV, while MoLT-KV restarts from embeddings and receives earlier-loop context through strict-prefix memory KV."
- "Both are plain MoLT models: their shared loop stack has MoLA at every layer and feeds directly into the prediction head."
- "U-shaped MoLT (U-MoLT) separates memory construction from prediction readout. Its MoLT Encoder uses loop KV to build feedback memory across loops, while its separate MoLT Decoder reads the encoder output to predict the next token."
- "MoLT-R prioritizes expressivity, MoLT-KV brings single-traversal decoding to a plain stack, and U-MoLT balances efficiency and quality through an encoder–decoder split."

Figure 3 setup: highlighted query Q is "at layer ℓ = 2 and token t = 3 in loop r > 2, with full-history local KV shown":

- (a) Loop Model: "reads current-loop sequence KV at j ≤ t", no direct cross-loop KV reads.
- (b) MoLT-R: "additionally reads earlier current-loop local KV and all preceding-loop local KV at token t".
- (c) MoLT-KV: "reads memory KV projected from z^{r−1} only at j < t, with the cross marking the excluded diagonal, together with current-loop local KV including the layer's own KV at t". Input is "ej = e(xj)".
- (d) U-MoLT: "keeps this visibility in the MoLT Encoder and adds a decoder query QD, whose stack starts from the raw encoder output X^{r,LE} and reads decoder KV projected from z^r at j ≤ t".
