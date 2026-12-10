# Plan — Not Every Token Deserves Softmax

Source: https://arxiv.org/pdf/2612.06276 (pdf, Paper)
Run dir: /Users/sergii_makarevych/.local/share/agentic_factory/distill/dec-distill-04-1796920565

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-not-every-token-deserves-softmax | 01-overview-ark-routing.md | Paper framing: per-token kernel routing, two memories, and headline memory/speed claims |
| 02-2-background | 02-background-softmax-vs-linear.md | Background: softmax vs linear kernels, shared temporal decay, and compute/memory costs |
| 03-3-attention-routing-kernels-ark | 03-ark-token-routing-router.md | Ark core: per-entry routing, router approximation/budget training, and block design |
| 04-4-efficient-computation-of-ark | 04-efficient-computation-packed-linear.md | Efficient compute: packed exponential attention, log-space chunkwise recurrence, branch merging |
| 05-5-empirical-validation | 05-empirical-validation-results.md | Experiments: 400M–2B language modeling/recall vs Transformers and hybrids, memory and decoding speed |
| 06-6-design-ablations | 06-design-ablations.md | Ablations: linear-branch adapters/norms/feature maps and router sampling/compression choices |
| 07-8-related-work | 07-related-work.md | Related work: efficient attention, recurrence/SSMs, hybrids, and KV-cache eviction |
| 08-references | 08-references.md | Bibliography entries backing the paper (reference list, minimal synthesis) |
| 09-a-experimental-details | 09-appendix-experimental-details.md | Appendix A: training/evaluation setup and experimental details |
| 10-b-additional-evaluation-ablation-tables | 10-appendix-evaluation-tables.md | Appendix B: extra evaluation numbers and ablation tables |
| 11-c-extended-implementation-details | 11-appendix-implementation-details.md | Appendix C: extended implementation details for the Ark kernels |
| 12-require-keys-values | 12-appendix-algorithms-pseudocode.md | Appendix algorithms: kernel pseudocode listings (parsed titles fragmented) |
| 13-log | 13-appendix-log-derivations.md | Appendix tail: log-space derivation fragment (parsed title fragmented) |
