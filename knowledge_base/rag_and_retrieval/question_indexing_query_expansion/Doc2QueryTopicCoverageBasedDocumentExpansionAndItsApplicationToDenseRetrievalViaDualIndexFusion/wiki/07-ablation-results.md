> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Ablation Results: Keyword and Topic Guidance
**In one sentence:** Incremental ablations show monotonic sparse-retrieval gains from Few-shot (F) to F+Keyword guidance (F+K) to full Doc2Query++ (F+K with Topic Coverage Guidance), topic recall correlates positively with dense-retrieval gains but weakly/negatively with sparse gains, and LLM-synthesized hybrid keywords beat KeyBERT-only and Topic-only selections on average.
## Key points
- Three incremental sparse-retrieval configurations are evaluated: (1) Few-shot Prompting (F) with no external constraints, (2) F+Keyword Guidance (F+K) adding extracted document keywords, and (3) full Doc2Query++ extending F+K with BERTopic-derived Topic Coverage Guidance.
- Table 3 shows consistent monotonic improvement F to F+K to Doc2Query++ on all five datasets, e.g. FiQA-2018 N@10 0.2789 to 0.2854 to 0.2972 and R@100 0.5869 to 0.5888 to 0.6197; SCIDOCS N@10 0.1406 to 0.1461 to 0.1568 and R@100 0.3323 to 0.3664 to 0.3749.
- Topic recall is defined as `|Assigned Topics ∩ Gold Topics| / |Gold Topics|`, where each generated query is embedded, compared by cosine similarity to BERTopic topic centroids, and hard-assigned to its nearest centroids.
- Figure 2 analysis finds topic recall correlates strongly and positively with dense-retrieval performance gains (nDCG@10 and Recall@100 over the backbone) because novel terms integrate via vector averaging in models like Contriever, while in sparse retrieval correlations weaken or turn negative.
- The sparse shortfall is attributed to BM25's term-frequency weighting amplifying mismatches from coverage-induced novel vocabulary, diluting original document signals in the inverted index and favoring exact overlaps over broad expansions.
- Table 4 compares keyword sources appended as top-10 keywords before indexing: LLM-based synthesis of KeyBERT plus BERTopic c-TF-IDF topic keywords yields the highest averages, nDCG@10 0.35314 and Recall@100 0.61066, versus KeyBERT averages 0.35042 / 0.6028 and Topic averages 0.3448 / 0.605.
- KeyBERT generally outperforms Topic in nDCG@10 (precision) while Topic outperforms KeyBERT in Recall@100 on 4 out of 5 datasets, confirming a Precision vs. Recall trade-off that the LLM hybrid selection synthesizes.
---
## 4.2.1 Ablation Study — F vs F+K vs Doc2Query++
**Covers:** Section 4.2–4.2.1 and Table 3

Verbatim framing:

> "We perform systematic ablation studies to assess the individual contributions of each core module within our proposed method under sparse retrieval."

Configurations per chunk:

1. Few-shot Prompting (F) — basic prompt format devoid of external constraints.
2. Few-shot + Keyword Guidance (F+K) — base prompt plus extracted document keywords to lexically anchor generation.
3. Doc2Query++ — F+K plus Topic Coverage Guidance (derived via BERTopic) to encourage queries covering high-level semantic aspects.

Table 3 (nDCG@10 / Recall@100, sparse retrieval):

| Dataset | F N@10 | F R@100 | F+K N@10 | F+K R@100 | Doc2Query++ N@10 | Doc2Query++ R@100 |
|---|---|---|---|---|---|---|
| FiQA-2018 | 0.2789 | 0.5869 | 0.2854 | 0.5888 | 0.2972 | 0.6197 |
| SCIDOCS | 0.1406 | 0.3323 | 0.1461 | 0.3664 | 0.1568 | 0.3749 |
| NFCorpus | 0.3371 | 0.2531 | 0.3374 | 0.2519 | 0.3415 | 0.2639 |
| Arguana | 0.3304 | 0.9465 | 0.3488 | 0.9622 | 0.3561 | 0.9629 |
| Scifact | 0.6888 | 0.9194 | 0.6871 | 0.9211 | 0.6945 | 0.9248 |

Verbatim conclusion:

> "The results confirm the complementary value of both constraints."

> "This clear trend supports that both keyword guidance and topic guidance provide complementary and positive contributions to the effectiveness and utility of the generated queries for boosting retrieval performance."

## 4.2.2 Effectiveness of Topic Coverage — topic recall and Figure 2
**Covers:** Section 4.2.2, Equation (1), Figure 2

Method per chunk:

> "We compute the correlation between topic recall and retrieval performance gain, measured as nDCG@10 and Recall@100 improvements over the backbone retriever."

> "We measure topic recall by computing the overlap between a document's gold topics and the topics inferred from its generated queries."

> "Each query is embedded and compared to topic centroids (from BERTopic) using cosine similarity. We hard-assign each query to its nearest centroids, and define recall as:"

Equation (1) verbatim:

```text
             |Assigned Topics ∩ Gold Topics|
Topic Recall =                              (1)
                      |Gold Topics|
```

Findings per chunk:

> "As shown in Figure 2, across BEIR subsets, topic recall correlates strongly and positively with performance gains in dense retrieval, as topic coverage enriches embeddings with diverse semantic signals—novel terms from underrepresented facets integrate smoothly via vector averaging in models like Contriever, enhancing latent matches without precision loss."

> "In sparse retrieval, however, correlations weaken or turn negative."

Attribution verbatim:

> "We attribute this to BM25's term-frequency weighting amplifying mismatches from coverage-induced novel vocabulary, diluting original document signals in the inverted index and favoring exact overlaps over broad expansions—a shortfall prior methods exacerbate through uncontrolled generation."

Mitigation note verbatim:

> "Nonetheless, topic recall underscores Doc2Query++'s value in delivering complete expansions, with our Dual-Index Fusion mitigating sparse noise by isolating query contributions, yielding balanced gains across paradigms."

## 4.2.3 Effectiveness of LLM Keyword Selection — KeyBERT vs Topic vs LLM
**Covers:** Section 4.2.3 and Table 4

Setup per chunk: three keyword sources across BEIR subsets — KeyBERT (document-level extraction), Topic (aggregated keywords from BERTopic's c-TF-IDF per topic), and LLM-based method synthesizing both sources; top-10 selected keywords appended to the original document before indexing; BM25 sparse retrieval measured with nDCG@10 (precision-oriented) and Recall@100 (coverage-oriented).

Table 4 (sparse retrieval):

| Dataset | KeyBERT N@10 | KeyBERT R@100 | Topic N@10 | Topic R@100 | LLM N@10 | LLM R@100 |
|---|---|---|---|---|---|---|
| FiQA-2018 | 0.2663 | 0.5623 | 0.2558 | 0.5690 | 0.2619 | 0.5692 |
| SCIDOCS | 0.1433 | 0.3449 | 0.1323 | 0.3475 | 0.1437 | 0.3569 |
| NFCorpus | 0.3172 | 0.2427 | 0.3141 | 0.2485 | 0.3253 | 0.2464 |
| Arguana | 0.3462 | 0.9450 | 0.3550 | 0.9493 | 0.3554 | 0.9557 |
| Scifact | 0.6791 | 0.9192 | 0.6667 | 0.9107 | 0.6818 | 0.9223 |
| Avg. | 0.35042 | 0.6028 | 0.3448 | 0.605 | 0.35314 | 0.61066 |

Verbatim result:

> "As shown in Table 4, our LLM-based selection yields the highest average scores in both nDCG@10 (0.35314) and Recall@100 (0.61066), outperforming the next best average scores in both precision and recall metrics."

Verbatim trade-off interpretation:

> "KeyBERT generally outperforms Topic in nDCG@10 (precision), as document-grounded terms reinforce existing signal. Conversely, Topic-based selection outperforms KeyBERT in Recall@100 on most datasets (4 out of 5), demonstrating that topic-level terms introduce necessary diversity and broader vocabulary to boost coverage."

## Chunk-tail fragment (Table 5 / query-count figure, garbled in extraction)
**Covers:** chunk lines 65–88 (table/figure text interleaved in source extraction)

The chunk tail contains a partially interleaved Table 5 ("Performance comparison between No-Expansion, Append, and Dual-Index strategies across five datasets. Gain is computed as values of Dual-Index - Second Best)/Second Best in percentage.") with rows for NFCorpus, SCIDOCS, FiQA-2018, Arguana, and Scifact, plus figure text mentioning "Ours (30 q): nDCG@10=0.2972, Recall@100=0.6197" and an x-axis "Number of Generated Queries per Document" (0–600). Column alignment is garbled in the extraction, so values are not restated here beyond what is legible in the chunk.

**Covers:** chunk 07-f-f-k-doc2query-dataset-n-10-r-100.md lines 1–88: Table 3 (F / F+K / Doc2Query++ N@10, R@100), Sec. 4.2.1–4.2.3, Equation (1) topic recall, Figure 2 correlation, Table 4 keyword-source comparison, and Table 5 / query-count figure tail fragment.
