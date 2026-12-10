> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Method Feedback MoLA Kernel Decoder
**In one sentence:** The 32-configuration component ablation (Table 2, methods 1–32) shows residual looping improves CE (3.318 to 3.299), expanding depth KV sources further lowers CE in MoLT-R, MoLT-KV and U-MoLT, sparse vs dense placement interacts with feedback form, and independent per-layer decoder KV projections (re-proj.) consistently beat shared and self.
## Key points
- All 32 S-size configurations are trained on 3B input tokens in BF16 with Muon, seed 11, same initialization, 1:1 loop-loss weights, reporting final-loop CE, update time, and ∆Params/∆FLOPs vs the same-loop-count baseline (method 1 for 1 loop, method 2 for 2 loops).
- Residual looping (method 1 to 2) lowers CE from 3.318 to 3.299 (gain of 0.019) at unchanged 112.972M parameters, doubling logical training FLOPs and raising update time from 494 ms to 942 ms.
- In MoLT-R with dense placement, adding current-loop cross-layer sources (method 3) lowers CE by 0.006 vs method (2), and adding preceding-loop sources (method 5) improves on (2) by 0.015 to 3.284 with no added parameters; with sparse placement method (6) improves on (2) by 0.013.
- In MoLT-KV, no-depth methods (7) and (8) use strict-prefix cross-attention that cannot read KV at the current position, both perform worse than 2-loop baseline (2), and dense method (7) even performs worse than single-loop baseline (1); CE falls steadily from no depth to current-layer to cross-layer to cross-loop access.
- Placement is a joint choice with feedback form: dense is best for MoLT-R quality, while sparse gives MoLT-KV lower CE (by 0.011–0.012 vs dense in all 4 source conditions) plus faster updates and 1.770M fewer parameters.
- In U-MoLT (6+6 split), all 6 matched decoder-KV triplets follow the same CE ordering — re-proj. best, then shared, then self — with re-proj. lowering CE by 0.014–0.021 vs self at the same parameter count and <1% update-time change; shared saves 1.475M parameters but raises CE by 0.009–0.018 vs re-proj.
- Table 3 (S-size U-MoLT, sparse MoLA, full-history current-loop local KV, 3B tokens) shows loop-loss weights 1:1 → Loop1 3.306 / Loop2 3.279; 1:2 → 3.315 / 3.276; 1:4 → 3.322 / 3.272, i.e. higher loop-2 weight lowers Loop 2 CE but raises Loop 1 CE.
---
## Evaluation metrics
**Covers:** evaluation protocol preceding Section 4.2

- Downstream accuracy on 10 benchmarks: "PIQA [4], HellaSwag [66], Wino-Grande [51], OpenBookQA [37], BoolQ [10], SciQ [60], ARC-Easy (ARC-E) and ARC-Challenge (ARC-C) [11], COPA [50], and MMLU [21]" with "final-checkpoint accuracy for each task and the arithmetic mean across tasks."
- Language modeling: "we report cross-entropy (CE) and perplexity (PPL), where lower values are better."
- Scaling experiments evaluate PPL on "C4 [48], ICE [20], M2D2-S2ORC [34, 49], the Pile [18], WikiText-103 [36], and 5 Dolma domains [52]: Books, Common Crawl, peS2o, Reddit, and Stack", reporting "per-domain PPL and the arithmetic mean across these 10 domains."
- Qwen continued pretraining: "we evaluate CE on fixed validation blocks across 11 domains, adding Dolma Wiki to the 10 domains above, and report their mean."

## Component ablations setup (Table 2, methods 1–32)
**Covers:** Section 4.2 setup; Table 2 header and blocks

- Quote: "We study how feedback, depth sources, and decoder design affect model quality under a common training protocol. Table 2 compares 32 S-size configurations in four blocks: OLMo3 Baseline, MoLT-R, MoLT-KV, and U-MoLT."
- First three blocks "use complete 12-layer stacks, while U-MoLT splits the stack into a 6-layer encoder and a 6-layer decoder."
- Depth sources "progressively expand same-token local KV access: cur. layer reads the current layer, X layer adds cross-layer sources in the current loop, and X loop further adds cross-loop sources."
- "For MoLT-KV and U-MoLT, X loop is an extended ablation beyond the current-loop default in Section 3.2. Conversely, for MoLT-R, X layer ablates the preceding-loop local KV reads included in Sections 3.1 and 3.2."
- Placement: "dense placement, which applies MoLA (or strict-prefix KV feedback in no-depth controls) at every layer" vs "sparse placement, which applies it at alternating layers while retaining ordinary causal self-attention at the remaining layers."
- U-MoLT decoder KV: "self constructs decoder KV from each layer's own hidden states, while shared and re-proj. read the encoder output through shared and independent per-layer KV projections, respectively, with re-proj. and current-loop X layer corresponding to the Section 3.3 U-MoLT design."
- Table 2 values (∆Params in M vs same-loop baseline; ∆FLOPs in %; CE loss; step ms):

| Method | Loops | Feedback | Depth source | Placement | Decoder KV | ∆Params (M) | ∆FLOPs (%) | CE loss | Step (ms) |
|---|---|---|---|---|---|---|---|---|---|
| (1) OLMo3 Baseline | 1 | × | × | × | × | 0.000 | 0.00 | 3.318 | 494 |
| (2) OLMo3 Baseline | 2 | Residual | × | × | × | 0.000 | 0.00 | 3.299 | 942 |
| (3) MoLT-R | 2 | Residual | X layer | dense | × | 0.000 | +0.08 | 3.293 | 984 |
| (4) MoLT-R | 2 | Residual | X layer | sparse | × | 0.000 | +0.03 | 3.295 | 965 |
| (5) MoLT-R | 2 | Residual | X loop | dense | × | 0.000 | +0.16 | 3.284 | 1,029 |
| (6) MoLT-R | 2 | Residual | X loop | sparse | × | 0.000 | +0.08 | 3.286 | 984 |
| (7) MoLT-KV | 2 | KV | × | dense | × | +3.540 | 0.00 | 3.322 | 968 |
| (8) MoLT-KV | 2 | KV | × | sparse | × | +1.770 | 0.00 | 3.310 | 954 |
| (9) MoLT-KV | 2 | KV | cur. layer | dense | × | +3.540 | +1.36 | 3.308 | 998 |
| (10) MoLT-KV | 2 | KV | cur. layer | sparse | × | +1.770 | +0.68 | 3.296 | 973 |
| (11) MoLT-KV | 2 | KV | X layer | dense | × | +3.540 | +1.43 | 3.302 | 1,051 |
| (12) MoLT-KV | 2 | KV | X layer | sparse | × | +1.770 | +0.71 | 3.291 | 997 |
| (13) MoLT-KV | 2 | KV | X loop | dense | × | +3.540 | +1.52 | 3.297 | 1,101 |
| (14) MoLT-KV | 2 | KV | X loop | sparse | × | +1.770 | +0.75 | 3.286 | 1,018 |
| (15) U-MoLT (6+6) | 2 | KV | cur. layer | dense | self | +1.771 | +0.68 | 3.300 | 969 |
| (16) U-MoLT (6+6) | 2 | KV | cur. layer | dense | shared | +0.296 | −0.44 | 3.297 | 951 |
| (17) U-MoLT (6+6) | 2 | KV | cur. layer | dense | re-proj. | +1.771 | +0.68 | 3.282 | 968 |
| (18) U-MoLT (6+6) | 2 | KV | cur. layer | sparse | self | +0.886 | +0.34 | 3.298 | 956 |
| (19) U-MoLT (6+6) | 2 | KV | cur. layer | sparse | shared | −0.589 | −0.78 | 3.293 | 935 |
| (20) U-MoLT (6+6) | 2 | KV | cur. layer | sparse | re-proj. | +0.886 | +0.34 | 3.282 | 964 |
| (21) U-MoLT (6+6) | 2 | KV | X layer | dense | self | +1.771 | +0.70 | 3.293 | 986 |
| (22) U-MoLT (6+6) | 2 | KV | X layer | dense | shared | +0.296 | −0.42 | 3.291 | 959 |
| (23) U-MoLT (6+6) | 2 | KV | X layer | dense | re-proj. | +1.771 | +0.70 | 3.279 | 982 |
| (24) U-MoLT (6+6) | 2 | KV | X layer | sparse | self | +0.886 | +0.35 | 3.296 | 969 |
| (25) U-MoLT (6+6) | 2 | KV | X layer | sparse | shared | −0.589 | −0.77 | 3.289 | 940 |
| (26) U-MoLT (6+6) | 2 | KV | X layer | sparse | re-proj. | +0.886 | +0.35 | 3.279 | 965 |
| (27) U-MoLT (6+6) | 2 | KV | X loop | dense | self | +1.771 | +0.72 | 3.294 | 995 |
| (28) U-MoLT (6+6) | 2 | KV | X loop | dense | shared | +0.296 | −0.40 | 3.291 | 976 |
| (29) U-MoLT (6+6) | 2 | KV | X loop | dense | re-proj. | +1.771 | +0.72 | 3.273 | 1,001 |
| (30) U-MoLT (6+6) | 2 | KV | X loop | sparse | self | +0.886 | +0.36 | 3.294 | 967 |
| (31) U-MoLT (6+6) | 2 | KV | X loop | sparse | shared | −0.589 | −0.76 | 3.285 | 947 |
| (32) U-MoLT (6+6) | 2 | KV | X loop | sparse | re-proj. | +0.886 | +0.36 | 3.276 | 968 |

## Looping and depth reuse improve prediction
**Covers:** Section 4.2 findings paragraphs 1–2

- "Residual looping improves prediction with unchanged parameter count. Moving from the single-loop method (1) to the 2-loop method (2) lowers CE from 3.318 to 3.299, a gain of 0.019 at the same input-token budget. Both models have 112.972M parameters."
- "Direct depth access further strengthens residual feedback. With dense placement, method (3) adds current-loop cross-layer sources to method (2) and lowers CE by 0.006. Method (5) further adds preceding-loop sources and improves on method (2) by 0.015."
- "The preceding-loop gain also holds with sparse placement, where method (6) improves on method (2) by 0.013. Adding depth KV therefore lowers the best MoLT-R CE to 3.284 without adding parameters."
- MoLT-KV mechanism: "Adding own KV provides a direct same-position attention path alongside strict-prefix memory KV, complementing the residual and FFN paths. Reading earlier layers and the preceding loop brings further gains without adding parameters."
- FLOP note: "no-depth methods (7) and (8) show 0.00% ∆FLOPs because loop 2 projects only memory KV in place of local KV, whereas adding own KV computes both projections in loop 2 (+1.36% dense, +0.68% sparse) and expanding further to X layer or X loop reuses those local KV with negligible extra attention FLOPs."

## Placement depends on the feedback form
**Covers:** Section 4.2 placement paragraph

- Verbatim: "Dense placement gives the best MoLT-R quality, while sparse placement gives MoLT-KV both lower CE and faster updates in all 4 source conditions."
- "For MoLT-KV, sparse placement reduces CE by 0.011–0.012 relative to dense placement and saves 1.770M parameters."
- "Comparing the two feedback forms, MoLT-R outperforms MoLT-KV with dense cross-loop sources, while MoLT-KV outperforms MoLT-R with sparse cross-layer sources."
- "These results make feedback form and placement a joint design choice, with sparse KV feedback retaining ordinary self-attention between feedback layers."

## Independent decoder KV projections improve U-MoLT
**Covers:** Section 4.2 U-MoLT paragraph; best CE 3.273 (29) / 3.276 (32)

- "With ordinary decoder self-attention, moving from full-stack MoLT-KV to a 6+6 split improves all 3 dense source conditions but raises CE in their sparse counterparts. This split changes the feedback boundary from layer 11 to layer 5 and assigns the remaining 6 layers to prediction."
- "All 6 matched triplets of decoder KV configurations follow the same CE ordering: re-proj. is best, followed by shared and then self."
- "Relative to self, re-proj. lowers CE by 0.014–0.021 with the same parameter count and less than 1% change in update time."
- "Sharing the projections saves 1.475M parameters but increases CE by 0.009–0.018 relative to re-proj. Because shared computes one decoder KV projection instead of 6 per loop, it also yields negative ∆FLOPs relative to the 2-loop baseline."
- "The consistent ordering supports separating encoder memory construction from decoder updates, with each decoder layer projecting the normalized encoder output independently."
- Best U-MoLT CEs in chunk: method (29) dense X-loop re-proj. 3.273 and method (32) sparse X-loop re-proj. 3.276.

## Loop-loss weights (Table 3)
**Covers:** Table 3 caption and values

- Caption: "Effect of loop-loss weights on per-loop validation CE. All runs use S-size U-MoLT with sparse MoLA placement, full-history current-loop local KV, and 3B training tokens. Loss weight gives the ratio of loop 1 to loop 2 loss weights. Bold marks the lowest CE for each loop."
- Values:

| Loss weight | 1:1 Loop 1 | 1:1 Loop 2 | 1:2 Loop 1 | 1:2 Loop 2 | 1:4 Loop 1 | 1:4 Loop 2 |
|---|---|---|---|---|---|---|
| CE loss ↓ | 3.306 | 3.279 | 3.315 | 3.276 | 3.322 | 3.272 |
