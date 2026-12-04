[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Additional Experimental Results (Appendix C)
**In one sentence:** Appendix C provides fine-grained uncertainty intervals, topology- and path-level breakdowns, and a UniDoc-Bench extension showing that retrieval coverage alone does not determine answer quality and that visual/tabular and comparison/contradiction patterns remain hardest.
## Key points
- 95% CIs (mean ± 1.96 SE over non-missing per-question scores) preserve main ranking: RAG-Anything leads answer accuracy at 0.530 [0.515, 0.545] and MegaRAG at 0.535 [0.521, 0.549], with step coverage 0.701 [0.685, 0.717] and 0.733 [0.718, 0.748].
- MegaRAG reaches faithfulness 0.993 [0.991, 0.995]; step-coverage CIs use only 1,722 non-single-hop (bridge-chain + synthesis) questions.
- By topology, RAG-Anything has strongest retrieval on bridge-chain (0.881 precision / 0.793 recall) and synthesis (0.691 / 0.580), while MegaRAG is strongest on single-hop (0.911 / 0.906).
- Ordered bridge paths are uneven: figure→text (e.g., RAG-Anything 71.0% accuracy, 91.1% step coverage) and table→text are easier than figure→table and table→figure where both hops need non-textual grounding or cross-modal alignment.
- Hardest bridge paths by accuracy are table→figure (LightRAG 7.5%, HippoRAG 2.5%, MS GraphRAG 1.7%) and figure→table (12.0%, 2.8%, 8.8%), versus text→text (57.6%, 49.5%, 40.1%).
- Synthesis accuracy varies by relation type: comparison (e.g., RAG-Anything 39.2%, MegaRAG 34.8%) and contradiction are often challenging versus trend (50.7%, 48.6%) and causal (54.0%, 54.0%).
- UniDoc-Bench extension (60 financial/legal docs → 5,134 atomic + 2,137 bridge-chain candidates → retained 473: 72 single-hop, 236 bridge-chain, 165 synthesis) replicates ranking: RAG-Anything 0.5842 accuracy / 0.7632 step coverage beats LightRAG (0.5356 / 0.5716) and VisRAG (0.3800 / 0.5021).
---
## Overall Metric Uncertainty
**Covers:** C.1, Table 9

> "Table 9 reports approximate 95% confidence intervals for the overall metrics in Table 2. Intervals are computed as mean ± 1.96 standard errors over non-missing per-question scores."

> "Step coverage is defined for bridge-chain and synthesis questions; the single-hop subset is excluded from this metric, so the overall step-coverage intervals use the 1,722 non-single-hop questions."

| System | Context Precision | Context Recall | Answer Accuracy | Faithfulness | Response Relevancy | Step Coverage |
|---|---|---|---|---|---|---|
| LightRAG | 0.695 [0.675, 0.715] | 0.635 [0.619, 0.652] | 0.405 [0.389, 0.420] | 0.732 [0.720, 0.744] | 0.727 [0.715, 0.739] | 0.603 [0.585, 0.621] |
| HippoRAG | 0.383 [0.362, 0.405] | 0.435 [0.419, 0.452] | 0.339 [0.322, 0.356] | 0.652 [0.637, 0.666] | 0.592 [0.576, 0.609] | 0.395 [0.377, 0.413] |
| Microsoft GraphRAG | 0.602 [0.580, 0.623] | 0.584 [0.567, 0.601] | 0.311 [0.298, 0.324] | 0.680 [0.669, 0.691] | 0.675 [0.662, 0.689] | 0.540 [0.522, 0.558] |
| VisRAG | – | – | 0.346 [0.330, 0.362] | – | 0.769 [0.759, 0.779] | 0.434 [0.416, 0.451] |
| RAG-Anything | 0.809 [0.792, 0.826] | 0.722 [0.707, 0.736] | 0.530 [0.515, 0.545] | 0.835 [0.826, 0.843] | 0.781 [0.772, 0.790] | 0.701 [0.685, 0.717] |
| MegaRAG | 0.713 [0.693, 0.732] | 0.663 [0.647, 0.679] | 0.535 [0.521, 0.549] | 0.993 [0.991, 0.995] | 0.817 [0.811, 0.823] | 0.733 [0.718, 0.748] |

Table 9: Approximate 95% confidence intervals for the overall metrics in Table 2. Step coverage is computed over bridge-chain and synthesis questions only.

## Retrieval Performance by Reasoning Topology
**Covers:** C.2, Table 10

> "RAG-Anything obtains the strongest retrieval scores on bridge-chain and synthesis questions, while MegaRAG is strongest on single-hop questions."

> "The contrast with the generation results in Table 2 suggests that retrieval coverage alone does not determine final answer quality; systems must also compose the retrieved evidence according to the intended topology."

| System | Single-hop Prec. | Single-hop Rec. | Bridge-chain Prec. | Bridge-chain Rec. | Synthesis Prec. | Synthesis Rec. |
|---|---|---|---|---|---|---|
| LightRAG | 0.765 | 0.724 | 0.749 | 0.700 | 0.589 | 0.505 |
| HippoRAG | 0.702 | 0.711 | 0.449 | 0.500 | 0.154 | 0.226 |
| Microsoft GraphRAG | 0.729 | 0.707 | 0.618 | 0.617 | 0.524 | 0.484 |
| RAG-Anything | 0.848 | 0.814 | 0.881 | 0.793 | 0.691 | 0.580 |
| MegaRAG | 0.911 | 0.906 | 0.740 | 0.768 | 0.589 | 0.410 |

Table 10: Retrieval performance by reasoning topology. VisRAG is omitted because its retrieved context is page-level visual input rather than textual or structured evidence strings.

## Complete Bridge-Path Results
**Covers:** C.3, Tables 11–12

> "The full breakdown shows that visual and tabular paths are not uniformly difficult: paths such as figure→text and table→text are easier than figure→table or table→figure, where both hops require non-textual grounding or cross-modal alignment."

> "Compared with final-answer accuracy, step coverage more directly reflects whether the model recovers both bridge and target evidence roles."

Answer accuracy (%) on bridge-chain questions by ordered evidence path (Table 11):

| Bridge Path | Number | LightRAG | HippoRAG | Microsoft GraphRAG | VisRAG | RAG-Anything | MegaRAG |
|---|---|---|---|---|---|---|---|
| text→text | 337 | 57.6 | 49.5 | 40.1 | 39.0 | 63.3 | 55.8 |
| text→figure | 204 | 30.9 | 17.5 | 17.9 | 27.5 | 42.3 | 51.5 |
| text→table | 119 | 37.2 | 21.9 | 25.4 | 16.0 | 27.1 | 39.5 |
| figure→text | 62 | 49.6 | 39.9 | 30.2 | 38.3 | 71.0 | 60.1 |
| figure→figure | 99 | 25.5 | 10.1 | 16.4 | 32.9 | 58.3 | 63.4 |
| figure→table | 54 | 12.0 | 2.8 | 8.8 | 9.3 | 51.8 | 51.8 |
| table→text | 45 | 43.3 | 32.2 | 30.6 | 37.2 | 61.7 | 61.1 |
| table→figure | 30 | 7.5 | 2.5 | 1.7 | 18.3 | 50.0 | 65.0 |
| table→table | 64 | 18.0 | 9.4 | 12.5 | 26.6 | 50.4 | 50.8 |

Step coverage (%) on bridge-chain questions by ordered evidence path (Table 12):

| Bridge Path | Number | LightRAG | HippoRAG | Microsoft GraphRAG | VisRAG | RAG-Anything | MegaRAG |
|---|---|---|---|---|---|---|---|
| text→text | 337 | 84.6 | 65.4 | 75.2 | 59.8 | 87.8 | 85.2 |
| text→figure | 204 | 62.5 | 40.0 | 53.4 | 50.5 | 68.4 | 80.6 |
| text→table | 119 | 62.6 | 44.5 | 58.4 | 40.8 | 64.7 | 71.4 |
| figure→text | 62 | 71.0 | 54.8 | 64.5 | 58.1 | 91.1 | 88.7 |
| figure→figure | 99 | 51.0 | 25.2 | 40.4 | 60.1 | 76.8 | 87.9 |
| figure→table | 54 | 35.2 | 10.2 | 35.2 | 29.6 | 68.5 | 80.6 |
| table→text | 45 | 75.6 | 51.1 | 61.1 | 58.9 | 86.7 | 86.7 |
| table→figure | 30 | 43.3 | 26.7 | 35.0 | 48.3 | 73.3 | 83.3 |
| table→table | 64 | 44.5 | 32.0 | 46.1 | 50.0 | 67.2 | 77.3 |

## Synthesis Pattern Breakdown
**Covers:** C.4, Table 13

> "The results show that synthesis difficulty varies not only by evidence modality, but also by the type of relation that must be preserved across sources."

> "Comparison and contradiction-style questions are often challenging because they require the model to maintain distinctions among multiple evidence points, whereas trend and causal questions can be easier when the relevant pattern is stated more explicitly in the evidence."

| Pattern | Number | LightRAG | HippoRAG | Microsoft GraphRAG | VisRAG | RAG-Anything | MegaRAG |
|---|---|---|---|---|---|---|---|
| Panorama | 354 | 37.6 | 29.1 | 36.7 | 29.7 | 48.5 | 49.6 |
| Comparison | 130 | 28.7 | 19.8 | 27.5 | 18.3 | 39.2 | 34.8 |
| Contradiction | 88 | 34.7 | 34.7 | 29.8 | 28.1 | 45.2 | 40.3 |
| Trend | 73 | 44.5 | 38.7 | 41.4 | 32.2 | 50.7 | 48.6 |
| Causal | 63 | 37.7 | 43.7 | 41.3 | 34.9 | 54.0 | 54.0 |

Table 13: Answer accuracy (%) on synthesis questions by synthesis pattern.

## Cross-Corpus Generalization
**Covers:** C.5, Tables 14–15

> "To assess whether our construction methodology and main empirical findings extend beyond MMDocIR, we construct an additional evaluation set from UniDoc-Bench [17]. This extension is evaluated separately from the 2,024-question main benchmark."

Extension construction: same pipeline, prompts, acceptance thresholds, and validation stages applied to 60 financial and legal documents from UniDoc-Bench, without corpus-specific modifications; filename and content-hash checks identify no overlap with MMDocIR; pipeline produces 5,134 atomic questions and 2,137 bridge-chain candidates; after validation and curation to match topology distribution, 473 retained: 72 single-hop, 236 bridge-chain, 165 synthesis.

| Topology | Total | Breakdown | Count |
|---|---|---|---|
| Single-hop | 72 | Text | 35 |
| Single-hop | 72 | Figure | 37 |
| Bridge-chain | 236 | Text → text | 82 |
| Bridge-chain | 236 | Text → figure | 68 |
| Bridge-chain | 236 | Other paths | 86 |
| Synthesis | 165 | 3 evidence points | 92 |
| Synthesis | 165 | 4 evidence points | 64 |
| Synthesis | 165 | Other | 9 |
| Total | 473 | | |

Table 14: Topology distribution of the 473-question extension. T: text; F: figure; pts: evidence points.

Evaluation setup: one representative per retrieval paradigm — LightRAG for text-only GraphRAG, VisRAG for page-level visual retrieval, RAG-Anything for multimodal GraphRAG; same configurations and evaluation protocol as main benchmark (Appendices A and B); all 473 questions; step coverage over 401 bridge-chain + synthesis questions only.

| System | Context Precision | Context Recall | Answer Accuracy | Faithfulness | Response Relevancy | Step Coverage |
|---|---|---|---|---|---|---|
| LightRAG | 0.7324 | 0.6518 | 0.5356 | 0.7871 | 0.6942 | 0.5716 |
| VisRAG | – | – | 0.3800 | – | 0.7133 | 0.5021 |
| RAG-Anything | 0.8473 | 0.7259 | 0.5842 | 0.8847 | 0.8159 | 0.7632 |

Table 15: Performance on the UniDoc-Bench extension. Step coverage over bridge-chain and synthesis only. Text-based context precision, recall, and faithfulness not reported for VisRAG (page-image contexts). Bold values (source) indicate highest among the three systems.
