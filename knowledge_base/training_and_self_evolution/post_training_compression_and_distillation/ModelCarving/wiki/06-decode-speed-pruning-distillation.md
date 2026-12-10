[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Fitted Minimum (BPB) and Learned Topology (Figures 5–7, Analysis 5.1–5.2)
**In one sentence:** Quadratic fits in log-parameters show carved models reach a lower compute-optimal validation BPB than full-depth models with a gap that grows with compute, and analysis shows carving keeps only costly-to-lose sublayers in diverse yet transferable topologies.
## Key points
- At each training budget from 1.2e19 to 1.2e20 FLOPs, validation BPB post-cooldown is plotted against parameters and fitted with quadratic fits in log parameters, with diamonds marking each fit's minimum.
- Panels (c, f) of Figure 5 plot those fitted minima against training FLOPs, and the carved compute-optimal loss lies below the full-depth compute-optimal loss with a gap that grows with compute.
- On symbolic tasks, carving learns a minimal per-task architecture — modular addition keeps 2/24 sublayers at 99.8% exact match, ListOps keeps 6/24 at 86.1%, S5 composition keeps 11/24 at 100% — down to an attention-only Transformer.
- The carved looped 370M model matches/beats a DenseFormer-style control (0.788 vs 0.794 bpb; 28.5 vs 27.5 on CORE-22) with 23% fewer inference FLOPs.
- In every standard Transformer, carving removes sublayers within one early segment ending at about a third of depth (e.g. 2.7B removes attention of layers 2–11 and MLP of layers 1–12), opposite to pruning literature where deeper layers are easiest to remove.
- Removal patterns transfer across scales with AUC of at least 0.97 for standard Transformers and 0.76–0.88 for looped Transformers (1.0 is perfect, 0.5 is chance).
- Knockout ablation shows removing the median kept sublayer of the carved 2.7B raises loss more than 5x as much as removing the median full-depth sublayer, a ratio growing from ~2.4x at 140M to 5.5x at 2.7B.
---
## Figure 5: fitted minima grow apart with scale
**Covers:** Figure 5 (a–f), training budgets 1.2e19–1.2e20 FLOPs

Validation BPB post-cooldown for each training budget, from 1.2 × 10^19 (light green) to 1.2 × 10^20 FLOPs (dark purple), is plotted against parameters (final size for carved models) for looped (a–c) and standard (d–f) Transformers.

| Panel | Shows |
|---|---|
| (a, d) | Full-depth models |
| (b, e) | Carved models |
| (c, f) | Fit minima against training FLOPs |

Method stated in chunk: "We use quadratic fits in log parameters at each budget, and use diamonds to show their minima."

Claim stated in chunk:

> "The carved compute-optimal loss is below the full-depth compute-optimal loss, and the gap grows with compute."

## Figure 6: symbolic tasks learn minimal architectures
**Covers:** Figure 6, symbolic tasks

> "On symbolic tasks, Model Carving learns a minimal architecture for each task, down to an attention-only Transformer!"

Each row is the carved looped Transformer of one task, unrolled into four loops; colored sublayers are kept, gray ones removed.

| Task | Kept | Exact-match accuracy |
|---|---|---|
| Modular addition | 2/24 | 99.8% |
| ListOps | 6/24 | 86.1% |
| S5 composition | 11/24 | 100% |

Chunk notes all seeds are shown in Table 19.

## Figure 7: carved topologies and connection weights
**Covers:** Figure 7 (a–d), standard 2.7B and looped 1.3B

> "Carving learns diverse topologies."

| Panel | Shows |
|---|---|
| (a, b) | Sublayers the carved standard 2.7B and looped 1.3B models keep (attention, MLP) and remove, by layer and, for the looped model, by loop |
| (c, d) | Their learned connection weights, where each row is a layer that reads and each column an earlier output it can read from |

## 5.1 Training without removal
**Covers:** Section 5.1

Model Carving changes two things relative to the full-depth model: "(1) it trains an overparameterized network, with gated sublayer writes and learned connections, and (2) it removes sublayers from the model."

For comparison, the same model is trained without gates and with only learned connections (as done by Pagliardini et al. (2024)) at standard 140M, 370M and 770M (Figure 13 in Appendix C).

> "Model Carving achieves about the same performance as the overparameterized DenseFormer control while saving inference FLOPs for free."

Example given: "the carved looped 370M model beats the DenseFormer-style model in both loss (0.788 against 0.794 bpb) and CORE-22 (28.5 against 27.5) with 23% fewer inference FLOPs."

> "Therefore, Model Carving achieves the performance of an overparameterized model at the efficiency of a smaller model."

Chunk also states: "Model Carving matches or beats the performance of DenseFormer-style models with 23% fewer inference FLOPs."

## 5.2 The learned topology
**Covers:** Section 5.2

> "Model Carving learns diverse, yet transferable topologies (Figure 7)."

- "In every standard Transformer, Model Carving removes sublayers within one early segment," e.g. "the 2.7B model removes the attention of layers 2 to 11 and the MLP of layers 1 to 12 (Figure 7a)."
- "At every scale, this early segment ends at about a third of the depth (all nine topologies in Appendix C)."
- "Interestingly, this is the opposite of what the pruning literature finds, where deeper layers are the easiest to remove (Gromov et al., 2025; Men et al., 2024)."
- Transfer test: each sublayer of a held-out size is predicted from removals in other sizes; "The AUC measures how well these predictions separate removed from kept sublayers (1.0 is perfect and 0.5 is chance), and we find this is at least 0.97 for standard Transformers and looser for looped Transformers (0.76 to 0.88)."
- "Therefore, Model Carving seems to have found a better architecture that indeed transfers across scales."
- Looped depth-profiles: "The 1.3B looped model carves sublayers in the early layers of every loop, at the end of the first three loops, and in the late layers of the last loop (Figure 7b)," so "the same sublayer can be executed in one loop while being removed in another."
- Knockout ablation (remove one sublayer at a time, keep every other weight fixed, measure rise in validation loss): "removing the median kept sublayer of the carved 2.7B model raises the loss more than five times as much as removing the median sublayer of the full-depth baseline," and "in standard Transformers this ratio grows with scale, from about 2.4 times at 140M to 5.5 times at 2.7B."

Note: the plan.md entry for this chunk slug lists the page as decode-throughput/pruning/distillation, but the chunk body supplied contains only the fitted-minima figures and Sections 5.1–5.2 above, so this page covers the supplied body.
