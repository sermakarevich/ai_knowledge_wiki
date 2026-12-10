# Plan — CompoundingKernel: Self-Improving from Zero to First

Source: https://arxiv.org/abs/2611.19230 (pdf → Paper)
Run dir: /Users/sergii/.local/share/agentic_factory/distill/novmem-12-compkernel
Research dir: /Users/sergii/ai/knowledge/media/2026-11-29-nov-priority-papers/12-compoundingkernel
Note: chunk titles are raw pdftotext fragments; topics/covers below are inferred from
the chunk index titles only (chunk bodies not read). Later workers may rename pages
if bodies disagree.

| chunk slug | planned wiki page | covers |
|---|---|---|
| 01-compoundingkernel-self-improving-from-zero-to-fi | 01-overview-self-improving-from-zero-to-first.md | Paper claim: self-improving kernel-writing search from zero, #1 SOL-ExecBench (B200 L1/L2/Quant). |
| 02-ch-per-problem-ear-es | 02-per-problem-search-setup.md | Per-problem search setup/parallel attempts (title fragment; confirm against body). |
| 03-2-the-controller-may-expand-any | 03-controller-expansion-policy.md | LLM controller policy: how it picks a parent archive node or a new design direction. |
| 04-as-of-2026-11-11-we-rank-1 | 04-benchmark-results-sol-execbench.md | Main results: #1 ranks, 235/235 correct, 4.40× over reference on 209 public problems. |
| 05-3-6-71-the-restart-bundled-several | 05-restarts-and-efficiency-ablation.md | Restart bundling ablation (≈3.6× / −71% fragment; confirm numbers against body). |
| 06-figure-9-a-third-of-final-best | 06-lineage-where-best-kernels-come-from.md | Lineage analysis (Fig. 9): share of final-best kernels by origin/generation. |
| 07-limitations-the-evidence-comes-from-one | 07-limitations.md | Stated limitations: single-benchmark/hardware evidence and scope caveats. |
| 08-36-laura-wang-et-al-kernelfalcon | 08-related-work-and-baselines.md | Related work/baselines incl. KernelFalcon citation context. |
| 09-robustness-passing-the-shipped-workloads-is | 09-robustness-shipped-workloads.md | Robustness: passing shipped workloads beyond benchmark scores. |
| 10-where-spd-is-node-s-measured | 10-scoring-and-speed-measurement.md | Scoring method: per-node measured speed spd(n) and correctness checks. |
| 11-question-does-an-added-instruction-to | 11-ablation-added-instruction.md | Ablation question: effect of an added instruction on agent output (confirm body). |
| 12-quant-030-local-root-6-254-0-7-quant-030 | 12-quantization-case-study.md | Quantization board case study (Quant/030 lineage fragment; confirm body). |
| 13-figure-15-from-one-scored-kernel | 13-single-kernel-evolution.md | Single scored-kernel evolution trace (Fig. 15 lineage walk). |
| 14-ai-cuda-engineer-no-translate-then | 14-baseline-comparison-ai-cuda-engineer.md | Baseline comparison vs AI CUDA Engineer pipeline variant. |
| 15-figure-16-progress-view-a-snapshot | 15-progress-view-snapshot.md | Progress-view snapshot figure (Fig. 16): search progress visualization. |
