> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Related work
**In one sentence:** Prior ANN benchmarks mainly compare recall against exact neighbours and throughput or cost, whereas this paper fixes a share of exact-search relevance quality, selects configurations on development queries, freezes them, and tests single-query CPU latency on fresh data.
## Key points
- ANN-Benchmarks [2] and the Big-ANN competitions [34, 33] compare libraries by recall against exact neighbours and by throughput at up to $10^9$ vectors, and experimental studies of graph indexes [43, 3] compare many graph methods using the same recall metric.
- Bang for the Buck [20] compares vector search on cloud CPUs for cost and speed at fixed recall, so it shares the fixed-recall framing but not this paper's fixed share of final ranking quality.
- Iceberg [5] argues that recall against exact neighbours can mislead and follows the loss through the whole pipeline from the embedding onward, while Recall What Matters [7] argues that Recall@k forces more computation than the application needs and proposes a distance-based alternative.
- Semantic recall [21] counts only the exact neighbours that are relevant to the query, tolerant recall approximates it without relevance labels, and tuning indexes for either measure improved the cost–quality trade-off.
- VecDBLens [50] divides an ANN configuration's recall measured against relevance labels by that of flat exact search under the same embedding and compares throughput for configurations keeping at least 99% (≥0.99) of exact quality across embeddings, indexes, and query settings on CPU and GPU, so it already fixes a share of exact-search quality.
- VecDBLens does not select configurations on development queries with a confidence bound, freeze them, test the comparison on fresh data, or compare single-query CPU latency across libraries; this paper does the first three and compares 16 index families from six libraries behind one rescoring procedure and as library pipelines on five CPUs.
- The index landscape covered here includes HNSW as the base graph of the cascade and of FAISS HNSW, hnswlib, and USearch; FAISS binary, scalar-quantised, product-quantised [18], and RaBitQ [11, 10] indexes; ScaNN anisotropic quantisation [13]; SOAR spilled assignments [36]; DiskANN's Vamana graph [17]; and SVS LVQ and LeanVec compression [1, 38], while CRouting [24], Ada-ef [48], DARTH [4], and VSAG [49] improve the recall–speed curve without targeting a retrieval-quality fraction and are not tested.
- Binary codes followed by full-vector reranking are established practice — BPR [47] learns the hash, binary-then-int8 rescoring was described for general embedding models in [32], and Lucene/Elasticsearch BBQ [40], Qdrant [30], and Weaviate [44] ship binary quantisation with rescoring — and this paper's cascade follows that recipe, using the sign of the first 512 of 768 dimensions, a truncation the study does not justify from nested-dimension training.
---
## ANN benchmarks

ANN-Benchmarks [2] and the Big-ANN competitions [34, 33] compare libraries by recall against exact neighbours and by throughput, at up to $10^9$ vectors. Experimental studies of graph indexes [43, 3] compare many graph methods with the same recall metric. Bang for the Buck [20] compares vector search on cloud CPUs for cost and speed at fixed recall.

## Alternatives to neighbour recall

Iceberg [5] argues that recall against exact neighbours can mislead and follows the loss through the whole pipeline, from the embedding onward. Recall What Matters [7] argues that Recall@k forces more computation than the application needs and proposes a distance-based alternative.

Table 1 places this paper next to these studies. Its caption states verbatim:

> "Only VecDBLens also fixes a share of exact quality; none selects on dev queries and tests on fresh data."

In the table, “Relevance” means quality measured with relevance labels on the final document ranking.

| Study | Quality target | Systems and setting | Dev selection or fresh-data test |
|---|---|---|---|
| ANN-Benchmarks, Big-ANN [2, 33] | recall | many libraries, throughput, up to $10^9$ vectors | — |
| Bang for the Buck [20] | recall | libraries on cloud CPUs, cost and speed | — |
| Semantic Recall [21] | recall of relevant neighbours | indexes tuned for semantic or tolerant recall | — |
| Iceberg [5] | application quality | end-to-end evaluation of vector search, from the embedding onward | — |
| Lin [25] | relevance | HNSW and flat indexes inside Lucene, BEIR | — |
| VecDBLens [50] | relevance, ≥0.99 of exact | embeddings, indexes and query settings, CPU and GPU throughput | no dev selection or fresh-data test |
| This paper | relevance, fixed fraction of exact | 16 index families from six libraries, behind one rescoring procedure and as library pipelines; single-query latency on five CPUs | dev-only selection, hashed freeze, pre-registered replication |

Semantic recall [21] counts only the exact neighbours that are relevant to the query, so a list is not charged for missing neighbours that are not relevant; tolerant recall approximates it without relevance labels, and tuning indexes for either measure improved the cost–quality trade-off. The authors keep standard recall as a diagnostic and fix a share of the quality of the final ranking instead.

Lin [25] compares HNSW and flat indexes, with and without quantisation, inside Lucene on BEIR, and reports indexing time, query speed and quality; earlier work argued that one general engine is enough for dense retrieval [45].

VecDBLens [50] divides the recall of an ANN configuration, measured against relevance labels, by that of flat exact search under the same embedding, and compares the throughput of configurations that keep at least 99% of it, across embedding models, indexes and query settings on CPU and GPU. It therefore already fixes a share of exact-search quality. It does not select configurations on development queries with a confidence bound, freeze them, or test the comparison on fresh data, and it does not compare single-query CPU latency across libraries.

## Indexes and quantisation

HNSW [27] is the base graph of the cascade and of FAISS HNSW, hnswlib and USearch. FAISS [19, 8] provides binary, scalar-quantised, product-quantised [18] and RaBitQ [11, 10] indexes. ScaNN [13] uses anisotropic quantisation; SOAR [36] adds spilled assignments. DiskANN [17] builds the Vamana graph; SVS adds LVQ and LeanVec compression to it [1, 38]. Search-time methods such as CRouting [24], Ada-ef [48], DARTH [4] and VSAG [49] improve the recall–speed curve of graph search; none of them targets a retrieval-quality fraction, and the authors do not test them.

## Binary codes with rescoring

Binary codes followed by a full-vector rerank appear in BPR [47], which learns the hash. The binary-then-int8 rescoring recipe was described for general embedding models in [32], and binary quantisation with rescoring is standard in engines: Lucene and Elasticsearch BBQ [40], Qdrant [30] and Weaviate [44]. The cascade follows this recipe and adds no new method.

Its codes use the sign of the first 512 of 768 dimensions. That truncation suits models trained for nested dimensions, as in Matryoshka representations [22]. The model cards and papers of the three models [37, 12, 46] describe contrastive training and do not report nested-dimension training. The truncation is therefore a design choice of the product, which this study does not justify. A post hoc check compares it with 768-bit codes and with a random rotation before the sign (Section 6.3).

## Why engines are not compared

Search engines that ship binary quantisation with rescoring add a server process, a storage layer, inter-process communication and their own threading. They would add network or inter-process round trips on top of the search, so the authors compare libraries called in process. Section 8.1 discusses Lucene BBQ, the closest production relative of the cascade.

## Methodology

The authors follow the advice on reporting performance experiments [14] and on measurement bias [29], and the cloud-measurement guidance of [23, 41]: repeated rounds on several instances, A/A runs to size the number of rounds, and intervals for every ratio.

**Covers:** Section 2, "Related work" — ANN benchmarks, alternatives to neighbour recall (including Table 1), indexes and quantisation, binary codes with rescoring, why engines are not compared, and methodology.
