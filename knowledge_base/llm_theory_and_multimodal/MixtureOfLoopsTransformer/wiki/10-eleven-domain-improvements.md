[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# MoLT improves all 11 domains over baseline
**In one sentence:** Both U-MoLT adaptations beat the matched Qwen3.5-CT baseline in all 11 validation domains after 100B tokens, with U-MoLT-CT1 reaching the baseline endpoint using 1.4x fewer input tokens on average, and the paper then uses this to recommend MoLT-R for expressivity, MoLT-KV for decoding efficiency, and U-MoLT as the default balanced choice.
## Key points
- Both U-MoLT-CT1 and U-MoLT-CT2 achieve lower cross-entropy (CE) than Qwen3.5-CT in every one of the 11 validation domains after 100B tokens.
- U-MoLT-CT1 reduces the equal-domain mean CE from 2.496 to 2.480, and U-MoLT-CT2 reaches 2.483 (Table 8).
- U-MoLT-CT1 outperforms U-MoLT-CT2 in all 11 domains, with a mean CE advantage of 0.003, so retaining decoder-state GDN writes gives the strongest adaptation.
- U-MoLT-CT1 matches Qwen3.5-CT's final domain-level CE after only 66.3–78.3B input tokens, a 1.28–1.51x input-token speedup or 1.4x on average along the full 100B-token schedule (Fig. 5).
- The adaptations add only 3.15M parameters, growing the language backbone from 752.39M to 755.54M (0.42%).
- MoLT-R reaches the highest 700M aggregate scores reported (59.2% mean 10-task accuracy, 14.84 mean 10-domain PPL) but needs fixed N-loop decoding and N sequence KV caches.
- U-MoLT beats MoLT-KV in validation CE across all matched settings in Table 2, which the paper explains by decoupling memory construction (encoder) from prediction readout (decoder).
---
## Per-domain gains over the matched baseline
**Covers:** MoLT improves all 11 domains over the matched baseline; U-MoLT-CT1 reaches the baseline endpoint with fewer input tokens

> "Both adaptations achieve lower CE than Qwen3.5-CT in every validation domain after 100B tokens."

- Equal-domain mean CE: baseline 2.496 → U-MoLT-CT1 2.480 → U-MoLT-CT2 2.483 (Table 8).
- U-MoLT-CT1 beats U-MoLT-CT2 in all 11 domains by 0.003 mean CE.
- The paper reads this as loop feedback transferring to an existing pretrained backbone "under the same input-token budget, using additional shared-weight loop computation."
- Token-efficiency: U-MoLT-CT1 matches the baseline's final domain-level CE after 66.3–78.3B input tokens (Fig. 5), i.e. 1.28–1.51x speedup, 1.4x on average.
- Parameter cost: +3.15M parameters, 752.39M → 755.54M (+0.42%).

## Discussion: choosing among MoLT-R, MoLT-KV, and U-MoLT
**Covers:** Section 5, Choosing among MoLT family architectures; Table 9

| Variant | Primary focus | Mechanism & layout | Inference profile | Best suited for |
|---|---|---|---|---|
| MoLT-R | Maximum expressivity | Plain L-layer stack, loop residual, current- & preceding-loop local KV | Fixed N-loop: N L prefill, N L decode; N x persistent KV | Expressivity-critical or deeper N-loop regimes with zero added parameters |
| MoLT-KV | Plain-stack efficiency | Plain L-layer stack, embedding restart, loop KV, current-loop local KV | MoL-Hybrid, k in {1,2}: kL prefill, L decode; 1x persistent KV | Generation-heavy workloads or plain backbones with less inductive bias |
| U-MoLT | Balanced efficiency & quality | LE+LD split, loop KV encoder, cross-only decoder with per-layer KV | MoL-Hybrid, k in {1,2}: kLE prefill, L decode; 1x persistent KV | General-purpose pure-attention LLMs needing matched prefill and decode cost |

Details from the chunk:

- MoLT-R: "keeps the residual stream across loops instead of passing earlier loops only through the normalized loop output"; MoLA "directly reads current-loop and preceding-loop local KV at the same token position" with no added parameters. In Tables 4 and 5 it reaches "the highest 700M aggregate scores, with 59.2% mean 10-task accuracy and 14.84 mean 10-domain PPL" and the lowest validation CE among plain 12-layer stacks in Table 2. Its gain over plain residual feedback grows with effective computational depth.
- MoLT-KV: "Embedding restart and strict-prefix memory KV remove same-position cross-loop dependence", so each decoding token can "skip preceding-loop traversals and run one traversal of the shared stack under MoL decoding." This "cuts per-step decoding traversals and persistent KV storage by a factor of N." At N=2, "MoL-Hybrid decoding reduces total S-size MoLT-KV latency by nearly half in Tables 6 and 7." It still runs "2L full-prompt prefill blocks" so it fits "generation-heavy workloads where decoding dominates latency."
- U-MoLT: "separates memory construction in a looped MoLT Encoder from prediction readout in a causal, cross-only MoLT Decoder." "By Proposition 2, U-MoLT omits unused decoder traversals during prefill and intermediate loops." With equal split LE = LD = L/2, "MoL-Hybrid-2 removes the 2x prefill block depth of MoLT-KV" and "matches a non-looped L-layer backbone in full-prompt prefill block depth, quadratic prefill attention, decoding traversals, and persistent KV storage." It also "lowers validation CE relative to MoLT-KV across all matched settings in Table 2" and is "therefore our default choice for general-purpose pure-attention language models."

## Representational decoupling in U-MoLT
**Covers:** Section 5, Representational decoupling in U-MoLT

The paper's explanation for why U-MoLT beats MoLT-KV "even though it loops only half the layers":

- Deep layers face two conflicting jobs: (1) for prediction, hidden states near the output "must progressively collapse toward the next-token distribution p(xt+1 | x≤t)", discarding detail; (2) for memory, self-attention KV are projected from those same hidden states, which "must therefore preserve clean historical context for future tokens."
- MoLT-KV "sharpens this conflict because its normalized loop output z^r feeds the vocabulary projection while also supplying memory KV to the next loop."
- U-MoLT isolates the jobs: the normalized encoder output z^r "sits midway through the network rather than directly beneath the prediction head" so it can "act as a high-fidelity shared memory without collapsing toward next-token logits", while decoder hidden states "never supply KV for future tokens and never feed back into the encoder" so they "can therefore specialize toward predicting xt+1 without contaminating the memory."
- Evidence: across all 6 matched U-MoLT triplets, decoder self-attention under the self setting "raises CE by 0.014–0.021 relative to independent per-layer projections under re-proj"; independent projections beat shared projections by "0.009–0.018 CE."
- Caveat on Qwen3.5: forcing decoder GDN layers to read only encoder-projected memory in U-MoLT-CT2 "lags U-MoLT-CT1 by 0.003 mean CE across the 11 domains", so on hybrid backbones "retaining decoder-state recurrence in hybrid U-MoLT adaptations or using plain MoLT stacks therefore remains an important alternative."

## Beyond two stages and scaling
**Covers:** Section 5, Beyond two stages: Encoder–Neck–Decoder architectures; Scaling to larger models

- Three-stage idea: non-looped encoder for context, looped middle neck for "iterative cross-loop refinement", cross-only decoder for readout — informally a "giraffe" network "whose recurrent depth is elongated in the middle neck." Preliminary tests looping the middle neck "achieved the strongest validation results"; systematic study left to future work.
- Scaling limit stated: experiments limited to "700M and 1.5B dense models and 3B MoE models"; how gains evolve with larger capacity and budgets "remains an open question."

## Conclusion claims in this chunk
**Covers:** Section 6, Conclusion

- MoLT "uses keys and values (KV) as memory to selectively reuse computation across depths and loops"; MoLA spans "MoLT-R under loop residual for expressivity and MoLT-KV under loop KV for plain-stack efficiency."
- "Experiments on 700M and 1.5B dense models and 3B MoE models trained with the OLMo3 recipe show consistent gains in perplexity and downstream accuracy."
- "Continued pretraining on Qwen3.5-0.8B-Base confirms effective transfer to pretrained backbones, and MoL-Hybrid decoding achieves substantial latency reductions over fixed-loop decoding."
- Planned release: "We will release the full implementation of MoLT."
