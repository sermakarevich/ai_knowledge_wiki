# Plan: Evaluating Vector Search at Fixed Retrieval Quality

- Source: https://arxiv.org/pdf/2612.14076
- Kind: pdf
- Type: Paper
- Research dir: /Users/sergii_makarevych/ai/knowledge/research/EvaluatingVectorSearchAtFixedRetrievalQuality
- Slug: EvaluatingVectorSearchAtFixedRetrievalQuality

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-evaluating-vector-search-at-fixed-retrieval-qual | 01-introduction-and-fixed-quality-claim.md | Title, abstract and introduction framing the fixed-retrieval-quality benchmark question. |
| 02-2-related-work | 02-related-work.md | Related work on ANN benchmarks, indexes, quantisation and binary codes with rescoring. |
| 03-3-fixed-quality-protocol-and-systems | 03-fixed-quality-protocol-and-systems.md | Fixed-quality protocol, sweet-ANN cascade, libraries, datasets and machines compared. |
| 04-4-recall-misjudges-retrieval-quality | 04-recall-misjudges-retrieval-quality.md | Evidence and argument that recall gates can misjudge final retrieval quality in both directions. |
| 05-5-pre-registered-replication-at-0-5m-to-1m-vecto | 05-pre-registered-replication-0-5m-to-1m-vectors.md | Pre-registered replication design and latency/quality results at 0.5M to 1M vectors. |
| 06-6-why-the-binary-walk-is-faster | 06-why-the-binary-walk-is-faster.md | Post hoc analysis of the binary HNSW walk speed, queues and hardware counters. |
| 07-7-scale-regimes-7k-to-1m-vectors-and-costs | 07-scale-regimes-7k-to-1m-vectors-and-costs.md | How results vary across scale regimes from 7k to 1M vectors, and associated costs. |
| 08-8-limitations-conclusion-and-availability | 08-limitations-conclusion-and-availability.md | Limitations, conclusion and availability of the harness and records. |
| 09-references | 09-references.md | Bibliography cited by the paper. |
| 10-a-deviations-from-the-plan | 10-deviations-from-the-plan.md | Appendix A: deviations from the pre-registered plan. |
| 11-b-protocol-details | 11-protocol-details.md | Appendix B: detailed protocol, freeze, timing and measurement specifics. |
| 12-stage-1-uses-a-512-bit-sign | 12-stage-1-512-bit-sign-code.md | Stage-1 candidate generation using the 512-bit sign code. |
| 13-c-power-of-the-primary-comparisons | 13-power-of-the-primary-comparisons.md | Appendix C: statistical power of the primary comparisons. |
| 14-d-pipeline-comparison-per-cell | 14-pipeline-comparison-per-cell.md | Appendix D: per-cell pipeline comparison results. |
| 15-e-generator-comparison-per-cpu | 15-generator-comparison-per-cpu.md | Appendix E: generator comparison broken down per CPU. |
| 16-f-post-freeze-rerun-on-quora-and-gcsn-1m-and-the | 16-post-freeze-rerun-quora-and-gcsn-1m.md | Appendix F: post-freeze reruns on Quora and GCSN-1M and the slow rounds. |
| 17-i-memory-and-cold-start | 17-memory-and-cold-start.md | Appendix I: memory use and cold-start behaviour. |
| 18-j-tuning-budget-and-build-cost | 18-tuning-budget-and-build-cost.md | Appendix J: tuning budget and index build cost. |
