[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overall F1 Scores and Results Table — Naive / HyDE / HyPE (Figure 8, Table 5, Conclusion)
**In one sentence:** Figure 8 compares Naive vs HyDE vs HyPE F1 across six datasets and k = 1, 3, 5, 10, Table 5 reports Holm-adjusted Wilcoxon p-values and Cliff's |δ| for HyPE versus each baseline, and the conclusion frames HyPE as an offline prompt-to-prompt, stand-alone yet combinable drop-in retriever upgrade.
## Key points
- Figure 8 is a bar-chart comparison of F1 scores across six datasets for Naive, HyDE, and HyPE, with each subplot one dataset and bars for retrieved-chunk counts k = 1, 3, 5, 10.
- Table 5 reports Wilcoxon signed-rank tests for HyPE vs each baseline as "adjusted p / |δ|", with Holm-adjusted p-values below 0.065 and Cliff's |δ| ≥ 0.56 bolded.
- Against Naive, HyPE shows Overall F1 0.063 / 0.56, retriever claim recall 0.063 / 0.61, retriever context precision 0.094 / 0.67, and faithfulness 0.063 / 0.67.
- Against HyDE, HyPE shows Overall F1 0.063 / 0.61, Overall precision 0.063 / 0.72, retriever context precision 0.063 / 0.72, and faithfulness 0.063 / 0.72.
- The only non-significant rows in Table 5 are hallucination vs HyDE (0.156 / 0.28) and noise sensitivity (irrelevant) vs both baselines (1.000 / 0.03 and 1.000 / 0.11).
- Although evaluated as a stand-alone retriever, HyPE is described as orthogonal to and combinable with query decomposition, query expansion/rewriting (Doc2Query, RePlug), re-ranking, and multi-vector fusion (BM25, ColBERT).
- The conclusion claims HyPE surpasses Naive RAG and HyDE on multiple datasets/metrics with notable precision/recall gains by replacing query-time synthetic-answer generation with offline strategically generated questions.
---
## Figure 8: F1 bar comparison
**Covers:** Results table and overall retriever/generator F1 comparison (Figure 8) across datasets

> "FIGURE 8: Bar chart comparison of F1 scores across six different datasets for three retrieval methods. Each subplot represents a dataset and shows the F1 scores for varying numbers of retrieved chunks (k = 1, 3, 5, 10)."

- Methods compared: Naive, HyDE, HyPE.
- Scope: six different datasets; one subplot per dataset.
- Retrieval depths: k = 1, 3, 5, 10.

## Table 5: Wilcoxon signed-rank tests (HyPE vs each baseline)
**Covers:** Results table and overall retriever/generator F1 comparison (Figure 8) across datasets

> "TABLE 5: Wilcoxon signed-rank tests (HyPE vs. each baseline). Holm-adjusted p-values below 0.065 and Cliff's |δ| ≥ 0.56 are bold."
> "Numbers are "adjusted p / |δ|"."

| Metric | HyPE vs Naive | HyPE vs HyDE |
|---|---|---|
| Overall precision | 0.094 / 0.56 | 0.063 / 0.72 |
| Overall recall | 0.086 / 0.44 | 0.086 / 0.58 |
| Overall F1 | 0.063 / 0.56 | 0.063 / 0.61 |
| Retriever claim recall | 0.063 / 0.61 | 0.063 / 0.67 |
| Retriever context precision | 0.094 / 0.67 | 0.063 / 0.72 |
| Generator context utilisation | 0.063 / 0.67 | 0.063 / 0.61 |
| Noise sens. (relevant) | 0.063 / 0.61 | 0.063 / 0.67 |
| Self-knowledge | 0.086 / 0.64 | 0.086 / 0.64 |
| Hallucination | 0.086 / 0.42 | 0.156 / 0.28 |
| Noise sens. (irrelevant) | 1.000 / 0.03 | 1.000 / 0.11 |
| Faithfulness | 0.063 / 0.67 | 0.063 / 0.72 |

## HyPE as orthogonal, combinable retriever
**Covers:** Results table and overall retriever/generator F1 comparison (Figure 8) across datasets

> "Although HyPE is evaluated here as a stand-alone retriever, its design is orthogonal to other retrieval-side optimization approaches and therefore combinable with them."

- Pre-computed question vectors can feed into query-decomposition modules "which break multi-hop questions into simpler sub-queries", query-expansion or rewriting steps "such as Doc2Query or RePlug", and re-ranking or multi-vector fusion frameworks "like BM25 or ColBERT".
- In composite pipelines "HyPE simply replaces the original passage vectors while leaving the higher-level orchestration intact, making it a drop-in upgrade rather than a competing subsystem."

## Conclusion (Section VI)
**Covers:** Results table and overall retriever/generator F1 comparison (Figure 8) across datasets

> "The paper presents Hypothetical Prompt Embeddings (HyPE), a framework that pre-computes hypothetical prompts at indexing time to reshape retrieval in RAG pipelines into a prompt-to-prompt matching process."
> "Our experimental findings show that HyPE surpasses both Naive RAG and HyDE on multiple datasets and metrics, with notable gains in precision and recall."
> "By eliminating the need for query-time synthetic answer generation and instead relying on strategically generated questions offline, HyPE improves efficiency and provides stronger alignment between user queries and relevant content."

- Caveat: "Although HyPE may not outperform every specialized RAG variant in all domains, it offers a flexible and modular upgrade to existing pipelines."
- Compatibility claimed with "advances in chunking, re-ranking, multi-vector retrieval, and fine-tuning large language models" and with "agent-based systems, where prompt-level alignment can help specialized retrieval sub-agents handle distinct query types more effectively."
- Future direction 1: "combining HyPE with GraphRAG, which maps information from documents or chunks as graph nodes, may further enhance multi-hop reasoning and retrieval accuracy in complex scenarios" and "could be especially valuable for building robust RAG systems."
- Future direction 2: "investigating the chunking tradeoff in the context of expanding LLM" [sentence truncated in chunk].
