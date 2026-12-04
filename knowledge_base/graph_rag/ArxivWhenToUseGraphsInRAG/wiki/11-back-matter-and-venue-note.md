> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Back Matter and Additional Experiments (Appendix G)
**In one sentence:** This chunk defines the combined answer-correctness, faithfulness, and evidence-coverage metrics and reports appendix experiments showing lightweight GraphRAG stays competitive on Qwen2.5-14B, varies widely in indexing cost, gains more from larger LLMs than RAG, and stays stable as corpus size grows while standard RAG degrades.
## Key points
- Answer correctness is defined as `AC = α · FC + (1 − α) · SS` with `α = 0.75` by default, where FC is factual correctness (F1 over TP/FP/FN) and SS is cosine semantic similarity.
- Faithfulness is defined as `FS = |{c ∈ A | S(c, C)}| / |A|`, the share of answer claims supported by retrieved context, targeting hallucination risk.
- Evidence coverage is defined as `Cov = |{e ∈ E | M(e, G)}| / |E|`, the share of reference evidences appearing in the generated answer, for completeness of complex answers.
- On open-source Qwen2.5-14B, Fast-GraphRAG leads fact retrieval (ACC 60.08%, ROUGE-L 41.31%) and scores 47.60% ACC in creative generation on Novel, while LightRAG leads Contextual Summarize (ACC 69.37%) and creative generation (FS 70.84%) on Medical and HippoRAG2 leads ROUGE-L for fact retrieval (33.92%) and complex reasoning (33.02%).
- Graph construction on one ~56k-token Novel book varies widely: KGP is most efficient (32.01 s, 89,215 total tokens) versus LightRAG (710.32 s) and MS-GraphRAG (654,673 total tokens), with HippoRAG/HippoRAG2 also low-cost.
- GraphRAG (HippoRAG2) on Medical is more sensitive to LLM size than standard RAG: GraphRAG average ACC grows 57.08 to 63.91 from 3B to 14B versus RAG 56.13 to 59.10, with an inflection at 7B described as a practical minimum size for leveraging graph context.
- Scaling Novel corpus from Small (~56k) to Large (~1132k) leaves HippoRAG2 fact retrieval steady at ~60% (60.14% / 59.99% / 59.19%) while standard RAG complex reasoning falls from 58.64% to 43.20%, attributed to vector retrieval noise versus graph structural constraints.
---
## Metric definitions
**Covers:** Equations (5)–(8), ICLR 2026 back-matter tail

> "This combined approach ensures answers are both contextually appropriate and factually accurate."

- `AC = α · FC + (1 − α) · SS  (5)` where `α` is the weight parameter, set to `0.75` by default.
- `FC = 2 · TP / (TP + FP + FN)  (6)`; `SS = cos(fi, cj)`.
- Faithfulness: `FS = |{c ∈ A \| S(c, C)}| / |A|  (7)` where `FS` is faithfulness score, `A` is set of claims in response, `C` is retrieved context, `S(c, C)` indicates whether claim `c` is supported by `C`.
- Evidence coverage: `Cov = |{e ∈ E \| M(e, G)}| / |E|  (8)` where `Cov` is coverage score, `E` is set of reference evidences, `G` is generated answer, `M(e, G)` indicates whether evidence `e` appears in `G`.

## G.1 Experiments on more GraphRAG frameworks
**Covers:** Appendix G.1

> "We evaluated a total of 11 GraphRAG frameworks in our study. Due to space constraints in the main paper, only a subset of the results is presented there. This appendix provides the complete and detailed results for all frameworks, which are shown in Table 9 and Table 10."

## G.2 Experiments on open-source model
**Covers:** Appendix G.2 (GPT-4o-mini default; Qwen2.5-14B subset)

Main experiments use GPT-4o-mini as default generation backbone; a representative subset was tested on Qwen2.5-14B due to time/resource constraints. Reported observations:

- Fast-GraphRAG: highest fact-retrieval accuracy (60.08%) and ROUGE-L (41.31%), plus strong creative generation (ACC 47.60%) on Novel.
- Medical: LightRAG leads Contextual Summarize (ACC 69.37%) and creative generation (FS 70.84%); HippoRAG2 has best ROUGE-L for fact retrieval (33.92%) and complex reasoning (33.02%).
- Claim: even under open-source settings, resource-efficient GraphRAG frameworks can effectively leverage graph-structured context.

## G.3 Experiments on graph construction efficiency
**Covers:** Appendix G.3, Table 15 (Novel, one book ~56k tokens)

| Method | Time (s) | Input Tokens | Completion Tokens | Total Tokens |
|---|---|---|---|---|
| MS-GraphRAG | 292.45 | 535832 | 118841 | 654673 |
| LightRAG | 710.32 | 403401 | 70771 | 474172 |
| Fast-GraphRAG | 281.74 | 187765 | 64052 | 251817 |
| HippoRAG | 77.42 | 154990 | 22971 | 177961 |
| HippoRAG2 | 96.71 | 283498 | 46495 | 329993 |
| KGP | 32.01 | 68540 | 20675 | 89215 |
| RAPTOR | 135.21 | 113641 | 1900 | 115541 |
| KET-RAG | 350.43 | 433191 | 84360 | 517551 |
| LAZY-GraphRAG | 253.59 | 519394 | 71756 | 591150 |

> "Notably, KGP demonstrates the highest efficiency, completing the construction process in just 32.01 seconds with the lowest total token usage (89,215)."
> "In contrast, LightRAG and the MS-GraphRAG incur much higher resource consumption. LightRAG requires over 710 seconds to index, while MS-GraphRAG consumes nearly 655,000 tokens."

## G.4 Experiments on the impact of LLM size
**Covers:** Appendix G.4, Table 16 (Qwen2.5 3B/7B/14B on Medical; HippoRAG2 vs RAG; shared GPT-4o-mini-built index)

| Model | Fact Retrieval | Complex Reasoning | Contextual Summarize | Creative Generation | Avg |
|---|---|---|---|---|---|
| GraphRAG (HippoRAG2) Qwen2.5-3b | 60.19 | 58.11 | 58.69 | 51.34 | 57.08 |
| GraphRAG (HippoRAG2) Qwen2.5-7b | 65.65 | 64.25 | 64.26 | 51.85 | 61.50 |
| GraphRAG (HippoRAG2) Qwen2.5-14b | 65.98 | 62.62 | 64.95 | 62.09 | 63.91 |
| RAG Qwen2.5-3b | 58.66 | 52.25 | 58.71 | 54.89 | 56.13 |
| RAG Qwen2.5-7b | 57.45 | 53.53 | 60.52 | 55.65 | 56.79 |
| RAG Qwen2.5-14b | 57.56 | 56.01 | 61.95 | 60.91 | 59.10 |

> "GraphRAG exhibits a higher sensitivity to model capacity than Standard RAG. While RAG's performance remains relatively flat across scales (from Avg 56.13 to 59.10), GraphRAG demonstrates substantial growth (from Avg 57.08 to 63.91), indicating a greater reliance on the model's reasoning ability to synthesize structural information."
> "Notably, we observe a distinct performance inflection point at the 7B parameter scale (Avg increasing from 57.59 to 61.50), suggesting that 7B serves as a practical 'minimum size' threshold where the model acquires sufficient reasoning power to effectively leverage graph-based context."

## G.5 Experiments on scalability with corpus size
**Covers:** Appendix G.5, Table 17 (Novel; Small ~56k, Medium ~603k, Large ~1132k; HippoRAG2 vs RAG)

| Corpus | Size | Fact Retrieval | Complex Reasoning | Contextual Summarize | Creative Generation |
|---|---|---|---|---|---|
| GraphRAG Small | 56k | 60.14 | 53.38 | 64.10 | 48.28 |
| GraphRAG Medium | 603k | 59.99 | 56.67 | 65.77 | 50.06 |
| GraphRAG Large | 1132k | 59.19 | 54.29 | 62.63 | 51.18 |
| RAG Small | 56k | 64.73 | 58.64 | 65.75 | 60.61 |
| RAG Medium | 603k | 58.43 | 41.33 | 62.06 | 52.54 |
| RAG Large | 1132k | 58.04 | 43.20 | 62.43 | 47.19 |

> "Standard RAG suffers significant performance degradation as the corpus size increases. Notably, its accuracy in Complex Reasoning drops heavily from 58.64% (Small) to 43.20% (Large)."
> "In contrast, GraphRAG (HippoRAG2) exhibits remarkable stability, maintaining consistent performance across all scales (e.g., Fact Retrieval remains steady at ~60%). This confirms that the performance stability is driven by the structural constraints of the graph (i.e., explicit entity and triple matching), which effectively filter out the retrieval noise that tends to accumulate with increasing corpus size."

**Covers:** pp. 26–27, equations (5)–(8), Appendix G.1–G.5 with Tables 15–17; Section H begins but body is not in this chunk.
