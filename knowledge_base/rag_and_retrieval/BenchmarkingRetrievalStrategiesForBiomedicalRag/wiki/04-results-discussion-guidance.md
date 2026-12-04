[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Results, Discussion, and Practitioner Guidance
**In one sentence:** Cross-encoder reranking wins on precision (0.852) and composite (0.827) via query-conditioned token-level scoring over 30 dense candidates, while dense search keeps the best recall (0.887), and added complexity from multi-query expansion and fixed-weight hybrid fusion hurts rather than helps at this corpus scale.
## Key points
- Cross-encoder reranking achieves the highest contextual precision (0.852) and best-overall composite score (0.827, Figure 2) because it scores query and passage jointly with full token-level attention instead of compressing each document into a single fixed-length vector before seeing the query.
- The two-stage design retrieves 30 dense candidates then rescores only k=30 per query, so cross-encoder cost scales with k rather than corpus size and never sees passages filtered out by the initial dense pass.
- Multi-query expansion posts the lowest precision of any retrieval strategy (0.671) with recall of 0.839 versus 0.887 for Dense, because LLM paraphrases of already-specific biomedical questions add topically adjacent noise the dense retriever would have captured anyway.
- Hybrid BM25 (0.4) + Dense (0.6) with fixed untuned weights scores just below Dense on recall (0.874 vs. 0.887) and composite (0.820 vs. 0.822), since rag-mini-bioasq questions are complex synthesis queries rather than exact-match lookups.
- The precision-recall trade-off between the top two strategies is modest: Cross-Encoder gains 4.3 percentage points of precision (0.852 vs. 0.809) at a cost of 3.5 percentage points of recall (0.852 vs. 0.887).
- The no-context ablation collapses answer relevancy to 0.287 (vs. ~0.66–0.70 with retrieval) while reporting faithfulness of 0.978, proving retrieval — not GPT-4o-mini parametric knowledge — drives answer quality and that anchorless faithfulness is meaningless.
- MMR yields the lowest answer relevancy among retrieval strategies (0.658) despite prioritizing diversity, suiting exploratory scoping over precise Q&A; multi-query triples LLM API calls per query with no recall advantage (0.839 vs. 0.887).
---
## 6.1 Why cross-encoder reranking outperforms
**Covers:** Section 6–6.1

A bi-encoder "compresses the full semantic content of a document into a single fixed-length vector before the query is seen; this compression necessarily loses query-specific relevance signals," while "[a] cross-encoder, by contrast, processes the query and passage together, allowing full token-level attention across both."

In the biomedical domain "a single term (e.g., 'resistance') can refer to antibiotic resistance, drug resistance, electrical resistance, or psychological resistance," so "this query-conditioned reading matters": the cross-encoder can judge "a passage about 'fluoroquinolone resistance mechanisms in E. coli' [as] highly relevant to the query 'how do bacteria evade ciprofloxacin?' even if the overall cosine distance between their embeddings is moderate."

Two-stage cost control:

| Stage | Value |
|---|---|
| Initial dense candidates | 30 |
| Cross-encoder scoring scope | k=30 per query, not full corpus |
| Cost scaling | proportional to k, not corpus size |

The reranker "never sees irrelevant passages that did not survive the initial dense filter," which "keeps cost manageable."

## 6.2 The multi-query precision paradox
**Covers:** Section 6.2

| Metric | Multi-Query Expansion | Dense |
|---|---|---|
| Contextual precision | 0.671 | — |
| Recall | 0.839 | 0.887 |

The strategy "is meant to improve recall by covering different semantic angles of a question," yet "recall actually decreases modestly (0.839 vs. 0.887 for Dense), and precision deteriorates sharply."

Attributed cause: "corpus scale: with 45,491 chunks and queries that are already fairly specific biomedical questions, there is limited ambiguity to resolve." The "LLM-generated paraphrases explore variations that the dense retriever would have captured anyway, and the additional retrieval sweeps primarily add noise — passages that are topically adjacent but do not answer the specific question."

Stated boundary condition: "[a]t larger corpus scales, or for shorter, more ambiguous queries, Multi-Query Expansion may show greater value."

## 6.3 Hybrid search and the limits of naive fusion
**Covers:** Section 6.3

| Metric | Hybrid BM25 + Dense | Dense |
|---|---|---|
| Recall | 0.874 | 0.887 |
| Composite | 0.820 | 0.822 |

Fusion weights were "BM25 weight of 0.4 and dense weight of 0.6," which "were fixed without dataset-specific tuning; the optimal split likely depends on the lexical specificity of the queries in the evaluation sample."

Cause given: "The rag-mini-bioasq questions are predominantly complex synthesis queries rather than exact-match lookups, which may explain why the BM25 component provides less lift than expected." The chunk states "[w]eight optimization or query-adaptive fusion could change this outcome noticeably."

## 6.4 The no-context ablation as a sanity check
**Covers:** Section 6.4

| Metric | No-context condition |
|---|---|
| Answer relevancy | 0.287 |
| Faithfulness | 0.978 |

"Its near-zero answer relevancy (0.287) shows that GPT-4o-mini's parametric biomedical knowledge, while non-trivial, does not reliably produce on-target answers for BioASQ-level questions."

Caution quoted verbatim: "faithfulness without an anchor context is meaningless, and any evaluation framework that reports faithfulness without contextual precision and recall risks creating a misleading picture of system quality."

## 6.5 Practical guidance for system builders
**Covers:** Section 6.5

"No single strategy dominates across all four metrics. Practitioners should anchor their choice on the constraint that is hardest to relax in their deployment context."

| Constraint | Recommended choice | Evidence stated |
|---|---|---|
| Precision-critical (clinical decision support, evidence-based Q&A where irrelevant context actively harms generation) | Cross-Encoder Reranking | Highest contextual precision (0.852) and best composite; dense retrieval of k=30 + rescoring; per-query latency expected to be higher than single-pass approaches, though latency was not formally measured |
| Recall-critical (systematic literature review, hypothesis generation where missing passages is the primary risk) | Dense Vector Search | Highest recall (0.887) at lowest architectural complexity — single bi-encoder pass, no reranking or expansion |
| Exploratory / diversity-seeking (broad literature scoping, hypothesis generation where coverage beats precision) | MMR | "Measurably different retrieval profile — prioritizing result diversity over redundancy," but answer relevancy 0.658, lowest of the retrieval strategies |

Balancing trade-off: "Cross-Encoder gains 4.3 percentage points in precision (0.852 vs. 0.809) at a cost of 3.5 percentage points in recall (0.852 vs. 0.887)," which "[i]n most biomedical production settings ... favors Cross-Encoder unless retrieval throughput is a hard constraint."

Strategies requiring caution at this scale:

- Multi-Query Expansion: "should not be the default choice for domain-specific corpora of comparable scale" — no recall advantage (0.839 vs. 0.887), degraded precision (0.671), and "triples the number of LLM API calls per query, increasing cost proportionally"; may help in "open-domain settings with larger, more heterogeneous corpora or with shorter, more ambiguous queries."
- Hybrid BM25 + Dense: "underperformed pure Dense retrieval under fixed weights (recall 0.874 vs. 0.887, composite 0.820 vs. 0.822)"; "naive fixed-weight fusion does not reliably outperform the dense baseline on synthesis-heavy biomedical queries," requiring "[d]ataset-specific weight tuning — or query-adaptive fusion that adjusts the BM25/dense ratio based on query lexical specificity."

## 7 Limitations
**Covers:** Section 7

- Judge-generator circularity: "The same model (GPT-4o-mini) serves as both the answer generator and the DeepEval judge," which "may systematically favor the writing style or reasoning patterns of its own outputs"; proposed check is cross-judge evaluation with "a different model (e.g., GPT-4o or Claude Sonnet)."
- Dataset scope: single curated BioASQ subset; "rag-mini-bioasq corpus is relatively modest in scale (40,181 passages)"; rankings "may shift at larger corpus scales, with different question distributions, or on other biomedical tasks such as clinical note summarization or rare disease QA." Note: Section 6.2 states 45,491 chunks; both figures are reproduced as written in their respective sections.
- Fixed embedding model: all strategies share "text-embedding-3-small embeddings"; domain models "such as BioBERT [26] may change the relative ordering," particularly Hybrid where "BM25's lexical component interacts with the semantic granularity of the dense retriever."
- Lack of human evaluation: "Automatic LLM-based metrics are proxies for human judgment" not validated here against "expert biomedical assessors"; human study needed "particularly for faithfulness and answer relevancy in clinical contexts."
- Strategy hyperparameter sensitivity: single configuration each; "BM25 weight, MMR lambda, the number of Multi-Query variants, and the cross-encoder candidate pool size were set by design principle rather than dataset-specific optimization."
- Latency not reported: "did not collect controlled wall-clock latency measurements; all timing is confounded by API rate-limit pauses, network jitter, and batching overhead."
- Chunking strategy: same "fixed chunking configuration (512-token chunks with 50-token overlap)"; granularity "could interact differently with each retrieval strategy — particularly Hybrid search, where BM25 term-frequency statistics are sensitive to chunk length."

## 8 Conclusion
**Covers:** Section 8

Controlled comparison of "five retrieval strategies — Dense Vector Search, Hybrid BM25 + Dense, Cross-Encoder Reranking, Multi-Query Expansion, and Maximal Marginal Relevance — within a fully reproducible biomedical RAG pipeline evaluated on the BioASQ benchmark."

| Finding | Numbers as stated |
|---|---|
| Cross-Encoder Reranking highest overall quality and precision | composite 0.827; contextual precision 0.852 |
| Dense Vector Search formidable baseline | composite 0.822 (0.005 behind); highest recall 0.887 |
| Multi-Query lowest precision | 0.671; "query diversification without a subsequent reranking stage primarily introduces noise on specific, domain-constrained queries" |
| No-context causal anchor | answer relevancy collapses "from approximately 0.66–0.70 to 0.287" with GPT-4o-mini, so "retrieval — not parametric knowledge — is the primary mechanism delivering answer quality" |
| Grounding prompt effect | faithfulness 0.893–0.902 "across all RAG conditions," suggesting "a grounding-focused system prompt reliably suppresses hallucination regardless of the underlying retrieval strategy" |

Central thesis quoted: "increased retrieval complexity does not reliably translate into superior performance at this corpus scale."
**Covers:** Sections 6–8 (6.1 Why Cross-Encoder Reranking Outperforms through Conclusion)
