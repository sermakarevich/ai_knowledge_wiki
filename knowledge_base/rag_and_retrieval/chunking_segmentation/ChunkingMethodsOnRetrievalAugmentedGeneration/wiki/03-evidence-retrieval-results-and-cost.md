> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Evidence Retrieval Results and Cost
**In one sentence:** Across 88 evidence-retrieval configurations, only Recursive Semantic, Fixed-size, Max-min, TextTiling and Sequential HAC ran robustly on all datasets, with Recursive Semantic offering the best stability-effectiveness trade-off while Fixed-size was by far the fastest and DenseX, GraphSeg and Lumberchunker failed frequently due to >48h timeouts and spaCy/memory fragility despite strong scores when they succeeded.
## Key points
- First experiment reports evidence retrieval as Accuracy@5 (Tab. 1) and Recall@10 (Tab. 2) across 88 configurations, with best per-dataset results in bold.
- Failure marker "T" means severe scalability/efficiency limits where chunking required more than 48 hours; marker "S" means spaCy errors prevented processing long documents exceeding one million characters.
- Only Recursive Semantic, Fixed-size, Max-min, Text Tiling and Sequential HAC provided sufficient robustness for full evaluation coverage, with the first two offering the best trade-off between stability and retrieval effectiveness.
- GraphSeg shows competitive retrieval quality when it succeeds but is limited by memory-related failures; Lumberchunker occasionally achieves excellent retrieval but fails on many datasets due to time constraints from its underlying LLM leading to overly conservative or inconsistent segmentation.
- DenseX exhibited lower performance across most settings, frequently failing entirely or producing low-quality outputs when execution was possible.
- Fixed-size chunking at <1s per dataset is the most computationally efficient method by far, versus DenseX slowest at 15.05h average; Recursive Semantic 4.90m, Sequential HAC 2.10m, TextTiling 1.56m, Max-min 2.44m, GraphSeg 3.09h, Lumberchunker 8.37h.
- Average Accuracy@5: Recursive semantic 89.36, Fixed-size 87.71, GraphSeg 86.85, Max-min 85.75, Lumberchunker 85.44, TextTiling 84.96, Sequential HAC 80.09, DenseX 69.10; average Recall@10: Lumberchunker 78.16, GraphSeg 61.75, Recursive semantic 53.81, Fixed-size 44.75, Max-min 41.68, TextTiling 39.85, Sequential HAC 33.85, DenseX 27.43 — with Lumberchunker/GraphSeg averages based on incomplete coverage.
---
## Evidence-retrieval results (Accuracy@5 and Recall@10)
> "Tab. 1 and 2 present the results of the first experiment – evidence retrieval, respectively: Accuracy@5 and Recall@10, across a total of 88 experimental configurations. The best-performing results for each dataset are in bold."

Tab. 1 fragment (Accuracy@5):
| Dataset | DenseX | Recursive semantic | Fixed-size | Sequential HAC | TextTiling | Max-min | GraphSeg | Lumberchunker |
|---|---|---|---|---|---|---|---|---|
| GutenQA | T | 92.42 | 87.86 | 71.45 | 82.12 | 82.72 | 88.53 | T |
| GutenQA merged | T | 89.70 | 87.49 | 65.92 | 77.66 | 78.23 | S | T |
| LiteraryQA | T | 87.59 | 85.91 | 75.73 | 82.81 | 83.40 | S | T |
| NQ | 97.33 | 99.00 | 98.00 | 99.00 | 99.00 | 99.00 | 98.67 | T |
| NovelQA | T | 91.61 | 90.10 | 82.90 | 88.07 | 88.53 | S | T |
| PoQuAD | 25.80 | 97.68 | 96.39 | 88.74 | 96.36 | 93.58 | 97.45 | 97.05 |
| PoQuAD merged | T | 93.11 | 94.67 | 88.86 | 91.74 | 93.62 | S | 97.48 |
| Qasper | 49.55 | 49.97 | 51.00 | 51.27 | 50.52 | 51.48 | 49.62 | 50.10 |
| SQuAD | 85.13 | 96.87 | 96.24 | 94.60 | 95.81 | 96.24 | 97.34 | 97.10 |
| TriviaQA | 79.50 | 91.80 | 87.30 | 78.30 | 85.10 | 86.30 | 89.50 | T |
| TriviaQA merged | 77.30 | 93.20 | 89.80 | 84.20 | 85.40 | 90.10 | S | T |
| Average | 69.10 | 89.36 | 87.71 | 80.09 | 84.96 | 85.75 | 86.85 | 85.44 |

Table 2 (Recall@10 for evidence retrieval):
| Dataset | DenseX | Recursive semantic | Fixed-size | Sequential HAC | TextTiling | Max-min | GraphSeg | Lumberchunker |
|---|---|---|---|---|---|---|---|---|
| GutenQA | T | 67.62 | 39.65 | 11.31 | 23.48 | 26.58 | 47.74 | T |
| GutenQA merged | T | 53.72 | 36.57 | 10.92 | 20.34 | 25.50 | S | T |
| LiteraryQA | T | 7.18 | 4.53 | 0.62 | 2.02 | 1.81 | S | T |
| NQ | 4.28 | 30.18 | 16.69 | 5.11 | 13.08 | 10.34 | 18.02 | T |
| NovelQA | T | 0.92 | 0.44 | 0.07 | 0.19 | 0.22 | S | T |
| PoQuAD | 24.01 | 98.31 | 96.26 | 89.86 | 96.95 | 94.69 | 98.01 | 97.66 |
| PoQuAD merged | T | 82.85 | 82.81 | 79.25 | 82.02 | 83.55 | S | 87.05 |
| Qasper | 11.71 | 46.14 | 34.37 | 18.25 | 26.98 | 35.66 | 48.95 | 40.81 |
| SQuAD | 66.28 | 85.81 | 81.81 | 79.84 | 81.79 | 84.24 | 85.98 | 87.14 |
| TriviaQA | 38.42 | 78.66 | 64.90 | 49.95 | 61.23 | 62.05 | 71.78 | T |
| TriviaQA merged | 19.90 | 40.52 | 34.18 | 27.19 | 30.27 | 33.82 | S | T |
| Average | 27.43 | 53.81 | 44.75 | 33.85 | 39.85 | 41.68 | 61.75 | 78.16 |

## Failure and robustness analysis (T / S markers)
> "Across experiments, a substantial number of configurations did not produce usable outputs. We identified them as practical and methodological issues."
> "With the exception of TextTiling and HAC Semantic Chunker, our experiments utilized the original implementations provided by the authors of the respective chunking methods. Consequently, any issues related to code optimization, execution bottlenecks, or structural failures reflect the current state of these specific implementations."
> "When an error or failure occurred, the corresponding configuration was excluded from further downstream evaluation, as resolving third-party implementation inefficiencies falls outside the scope of this comparative study."
> "The marker “T” indicates severe scalability and efficiency limitations; in many cases, the chunking process required more than 48 hours to complete."
> "The marker ”S” further reveals implementation fragility, where spaCy-related errors prevented the processing of long documents exceeding one million characters."
> "GraphSeg performs well when execution succeeds, showing competitive retrieval quality across both metrics, but its applicability is limited by memory-related failures in the underlying implementation."
> "Lumberchunker is highly inconsistent, occasionally achieving excellent retrieval performance, but failing on many datasets due to time constraints, which significantly reduces its overall robustness."
> "These limitations are largely attributable to its reliance on an underlying LLM, whose behavior can lead to overly conservative or inconsistent segmentation decisions."
> "DenseX exhibited lower performance across most experimental settings, frequently failing entirely or producing low-quality outputs when execution was possible."
> "Overall, only Recursive Semantic, Fixed-size, Max-min, Text Tiling and Sequential HAC consistently provide sufficient robustness for full evaluation coverage, with the first two offering the best trade-off between stability and retrieval effectiveness."

## Chunking-time cost (Table 3)
> "Table 3 details the chunking execution times across the experiments. The results clearly establish Fixed-size chunking as the most computationally efficient method, significantly outperforming all other approaches."
> "Conversely, DenseX emerged as the slowest method by a substantial margin."
> "The remaining techniques fall within an intermediate range: Sequential HAC, Max-min, Text Tiling, and Recursive Semantic exhibited comparable, moderate runtimes."
> "GraphSeg and Lumberchunker, however, required the longest execution times after DenseX, indicating considerably higher computational overhead."

Table 3 (Chunking time per dataset and method):
| Dataset | DenseX | Recursive semantic | Fixed-size | Sequential HAC | TextTiling | Max-min | GraphSeg | Lumberchunker |
|---|---|---|---|---|---|---|---|---|
| GutenQA | - | 10.99m | <1s | 8.72m | 2.22m | 9.18m | 1.13h | - |
| GutenQA merged | - | 11.89m | <1s | 3.27m | 6.37m | 4.09m | - | - |
| LiteraryQA | - | 9.91m | <1s | 3.19m | 2.69m | 4.16m | - | - |
| NQ | 30.79h | 2.98m | <1s | 2.58m | 36s | 2.84m | 11.68h | - |
| NovelQA | - | 11.02m | <1s | 3.18m | 2.66m | 4.03m | - | - |
| PoQuAD | 3.05h | 43s | <1s | 17s | 23s | 17s | 47s | 9.94h |
| PoQuAD merged | - | 22s | <1s | 4s | 24s | 5s | - | 4.27h |
| Qasper | 34.34m | 15s | <1s | 5s | 7s | 4s | 17s | 1.90h |
| SQuAD | 5.47h | 39s | <1s | 7s | 16s | 9s | 32.55m | 17.36h |
| TriviaQA | 25.39h | 2.60m | <1s | 54s | 38s | 1.10m | 5.17h | - |
| TriviaQA merged | 25.03h | 2.51m | <1s | 39s | 48s | 50s | - | - |
| Average | 15.05h | 4.90m | <1s | 2.10m | 1.56m | 2.44m | 3.09h | 8.37h |

**Covers:** Evidence-retrieval results (Accuracy@5, Recall@10), failure/timeout analysis and chunking-time costs per method
