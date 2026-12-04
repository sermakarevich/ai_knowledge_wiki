# Plan — Model Carving: Training Transformers That Optimize Their Own Topology (arXiv:2611.27962)

Source: https://arxiv.org/abs/2611.27962 (kind pdf → Paper).
PDF pinned in source/source.md (2430238 bytes > 2 MB copy limit, not copied).

Note: covers below are inferred from the chunk index titles/slugs only; chunk bodies were not read per task rules.

| # | Chunk slug | Planned wiki page | Covers |
|---|------------|-------------------|--------|
| 1 | 01-model-carving-training-transformers-that | 01-introduction-and-motivation.md | Title/abstract, introduction: brain plasticity motivation, fixed-topology convention, Model Carving thesis. |
| 2 | 02-r-loops-attn-gate-closes-if | 02-gated-overparameterized-transformer.md | Overparameterized gated Transformer, scalar gates, learned inter-layer connections, Figure 1 (carving schematic). |
| 3 | 03-the-pressure-as-a-penalty-on | 03-training-objective-and-pressure.md | Training objective with per-sublayer pressure, value-of-compute formula, online rate-of-learning estimation. |
| 4 | 04-7-table-1-model-carving-outperforms | 04-gate-penalty-and-experimental-setup.md | Log-penalty on gates, Adam update rule, graph recompilation; experimental setup: model scales and baselines. |
| 5 | 05-a-looped-inference-cost-b-looped | 05-main-results-quality-efficiency-frontier.md | Main results: isoFLOP/isoToken gains, Table 1, validation bpb and CORE-22 vs inference/training cost figures. |
| 6 | 06-fitted-minimum-bpb-carving-0-90-validation | 06-decode-speed-pruning-distillation.md | Decode throughput and KV-cache savings; comparison vs Sheared-LLaMA/Minitron/ShortGPT pruning and distillation. |
| 7 | 07-we-also-evaluate-a-second-seed | 07-ablations-symbolic-tasks-downstream.md | Seeds/robustness checks, symbolic tasks (S5/ListOps/modular addition), downstream generative-task evaluation. |
| 8 | 08-scaling-laws-lastly-compute-optimal-training-pic | 08-scaling-laws-and-compute-multipliers.md | Scaling analysis: compute-optimal frontiers, compute multipliers k and k*, instruct-tuning results. |
| 9 | 09-jonas-geiping-sean-mcleish-neel-jain | 09-acknowledgements-and-references-a.md | Acknowledgements plus first part of references. |
| 10 | 10-21-ian-magnusson-nguyen-tai-ben | 10-references-b.md | Remaining references. |
| 11 | 11-we-list-the-shape-of-every | 11-appendix-model-shapes-and-hyperparameters.md | Appendix A: per-scale model shapes, optimizer settings, data/recipe, hardware. |
| 12 | 12-a-third-of-its-starting-value | 12-appendix-gating-and-rate-estimation.md | Appendix B: gate initialization, connection bound, learning-rate reading and power-law forecast details. |
| 13 | 13-0-50-0-1-0-1-0-25-0-0-0-2 | 13-appendix-sweeps-and-figures-a.md | Appendix figure/table fragments: sweep values and diagnostic plots (part 1). |
| 14 | 14-lead-of-carving-bpb-0-02-770m | 14-appendix-additional-results.md | Appendix additional results: per-scale carving lead figures. |
| 15 | 15-model-tokens-training-flops-gflops-per | 15-appendix-full-results-tables.md | Appendix full results tables: tokens, training FLOPs, GFLOPs/token per model. |
| 16 | 16-full-depth-model-carving-family-budget-flops | 16-appendix-scaling-details.md | Appendix scaling details: family/budget tables and remaining supplementary material. |
