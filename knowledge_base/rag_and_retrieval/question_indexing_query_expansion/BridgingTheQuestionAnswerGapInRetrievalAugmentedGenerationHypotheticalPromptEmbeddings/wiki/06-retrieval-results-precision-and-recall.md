> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Retrieval Results: Context Precision and Claim Recall
**In one sentence:** HyPE achieves significantly higher and more consistent Retriever Context Precision than Naive and HyDE across k = 1, 3, 5, 10, with balanced claim recall, attributed to precomputing hypothetical questions at indexing time.
## Key points
- Figure 4 compares Retriever Context Precision across k = 1, 3, 5, 10 for Naive, HyDE, and HyPE, revealing significant improvement in precision using HyPE.
- As the number of retrieved documents increases from 1 to 10, HyPE consistently demonstrates higher precision, notably superior to both Naive and HyDE methods.
- HyPE's approach of precomputing hypothetical questions during the indexing phase effectively aligns retrieved content with user queries, reducing the semantic mismatch often encountered in traditional methods.
- The narrower interquartile ranges for HyPE indicate its consistency in retrieving relevant information across varying retrieval depths.
- Claim recall (Figure 5) measures the proportion of relevant information successfully retrieved, and balanced performance in both precision and recall highlights HyPE's effectiveness in bridging the gap between user queries and relevant document content.
- For all three methods, the choice between Euclidean and Cosine distance metrics does not significantly impact their effectiveness (Figure 6 statement in chunk).
- Table 3 quantifies the gap, e.g. at RAG-12000@1 precision/recall is 55.8/34.7 (Naive), 55.1/33.3 (HyDE), 82.6/63.6 (HyPE); at WikiQA@10 it is 33.4/79.1 (Naive), 38.2/78.9 (HyDE), 81.9/90.4 (HyPE).
---
## Figure 4: Retriever Context Precision across k
**Covers:** Figure 4 comparison (k = 1, 3, 5, 10; Naive vs HyDE vs HyPE)

Box plot comparison of Retriever Context Precision across different numbers of documents retrieved (k) for three methods: Naive, HyDE, and HyPE. The plot illustrates the distribution and variability of precision scores for each method and retrieval depth.

Verbatim claims from chunk:

> "Figure 4 compares Retriever Context Precision across different numbers of documents retrieved (k) for the Naive, HyDE, and HyPE methods revealing significant improvement in precision, using HyPE."

> "As the number of retrieved documents increases from 1 to 10, HyPE consistently demonstrates higher precision. Its precision is notably superior to both Naive and HyDE methods."

> "This suggests that HyPE's approach of precomputing hypothetical questions during the indexing phase effectively aligns retrieved content with user queries, reducing the semantic mismatch often encountered in traditional methods."

> "The narrower interquartile ranges for HyPE further indicate its consistency in retrieving relevant information across varying retrieval depths."

## Figure 5: Retriever Claim Recall across k
**Covers:** Figure 5 comparison (k = 1, 3, 5, 10; Naive vs HyDE vs HyPE)

Box plot comparison of Retriever Claim Recall across different numbers of documents retrieved (k) for three methods: Naive, HyDE, and HyPE. The plot illustrates the distribution and variability of precision scores for each method and retrieval depth [caption text as present in chunk].

Verbatim claims from chunk:

> "Additionally, the figure 5 of claim recall complements these findings. Claim recall measures the proportion of relevant information successfully retrieved from the documents."

> "The balanced performance in both metrics highlights HyPE's effectiveness in bridging the gap between user queries and relevant document content."

## Distance-metric note present in chunk
**Covers:** Figure 6 statement as present in chunk

> "The comparison in Figure 6 shows that for all three methods the choice between Euclidean and Cosine distance metrics does not significantly impact their effectiveness."

## Table 3: Context precision and claim recall by dataset and k
**Covers:** Table 3 values for Dataset@k (RAG-12000, MS MARCO, MultiHop, RAGBench, Single-Topic, WikiQA at k = 1, 3, 5, 10)

Table caption in chunk: "Performance comparison of retrieval methods across datasets using context precision and claim recall metrics (bigger is better) with varying numbers of retrieved context chunks (k)."

| Dataset@k | Naive Precision | Naive Recall | HyDE Precision | HyDE Recall | HyPE Precision | HyPE Recall |
|---|---|---|---|---|---|---|
| RAG-12000@1 | 55.8 | 34.7 | 55.1 | 33.3 | 82.6 | 63.6 |
| RAG-12000@3 | 36.5 | 44.2 | 36.6 | 42.8 | 73.0 | 76.2 |
| RAG-12000@5 | 31.3 | 49.0 | 32.0 | 47.9 | 66.9 | 80.1 |
| RAG-12000@10 | 26.4 | 56.1 | 27.4 | 55.6 | 56.1 | 84.6 |
| MS MARCO@1 | 73.6 | 56.2 | 69.8 | 52.4 | 68.7 | 50.2 |
| MS MARCO@3 | 70.2 | 74.5 | 67.2 | 70.0 | 66.9 | 70.2 |
| MS MARCO@5 | 67.6 | 80.6 | 65.5 | 76.8 | 65.6 | 77.3 |
| MS MARCO@10 | 61.5 | 85.7 | 60.7 | 82.8 | 62.5 | 84.0 |
| MultiHop@1 | 36.2 | 21.9 | 35.6 | 21.9 | 43.7 | 27.2 |
| MultiHop@3 | 32.7 | 35.3 | 31.9 | 34.4 | 42.2 | 43.2 |
| MultiHop@5 | 30.3 | 39.9 | 30.3 | 39.8 | 40.1 | 50.6 |
| MultiHop@10 | 25.8 | 46.2 | 26.8 | 47.6 | 37.5 | 59.2 |
| RAGBench@1 | 65.0 | 38.7 | 58.7 | 33.9 | 65.7 | 39.5 |
| RAGBench@3 | 62.8 | 54.2 | 56.5 | 48.5 | 63.0 | 58.0 |
| RAGBench@5 | 60.0 | 60.7 | 54.3 | 55.3 | 60.7 | 65.6 |
| RAGBench@10 | 55.1 | 68.8 | 49.9 | 63.8 | 57.1 | 74.6 |
| Single-Topic@1 | 28.7 | 15.6 | 22.5 | 8.5 | 68.8 | 32.9 |
| Single-Topic@3 | 27.5 | 22.9 | 20.8 | 18.2 | 64.6 | 63.0 |
| Single-Topic@5 | 25.2 | 26.8 | 24.5 | 28.6 | 64.5 | 69.0 |
| Single-Topic@10 | 21.2 | 36.8 | 19.6 | 36.4 | 63.0 | 81.4 |
| WikiQA@1 | 51.7 | 32.5 | 53.0 | 31.7 | 86.6 | 61.1 |
| WikiQA@3 | 47.4 | 57.1 | 48.7 | 56.7 | 84.2 | 77.9 |
| WikiQA@5 | 40.1 | 65.0 | 43.8 | 67.6 | 84.7 | 85.6 |
| WikiQA@10 | 33.4 | 79.1 | 38.2 | 78.9 | 81.9 | 90.4 |

**Covers:** Retrieval results: context precision and claim recall across k = 1, 3, 5, 10 (Figures 4-5)
