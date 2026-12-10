[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Related Work on Retrievers, Rerankers, HyDE, and Asymmetric QA
**In one sentence:** RAG retrieval design hinges on trade-offs between dense and sparse retrievers, retrievers and rerankers, and exact and approximate search, with contextual augmentation, hypothetical embeddings, and asymmetry-aware techniques motivating question-based chunk representations.
## Key points
- Dense retrievers excel at semantic similarity for nuanced queries, while sparse retrievers like BM25 and TF-IDF dominate where explicit token matches such as named entities, acronyms, or abbreviations are critical, leading to hybrid RAG systems.
- A typical hybrid implementation runs keyword-based sparse retrieval first to gather an initial pool of relevant chunks, followed by dense retrieval to refine the results.
- Many RAG systems use a fast retriever to select top-k candidates plus a computationally intensive cross-encoder reranker to reorder them, but beyond a certain candidate-set size performance plateaus and may degrade due to noise.
- Approximate nearest neighbor (ANN) techniques are the de facto standard for scalable dense retrieval, while exact search offers greater precision for high-stakes QA but at higher computational cost, with ANN struggling on long-tail queries or subtle semantic distinctions.
- Contextual retrieval techniques such as Anthropic's approach of augmenting chunks with additional information before embedding, and Hypothetical Document Embeddings (HyDE) which generate synthetic query-based text and embed it alongside real documents, aim to capture query-specific nuances for more robust open-domain and QA retrieval.
- QuOTE builds on these approaches by leveraging question-based chunk representations for improved relevance.
- In asymmetric QA tasks such as customer support and enterprise search, brief user queries must match detailed structured answers, addressed via hierarchical retrieval, multi-hop reasoning, weighted retrieval pipelines, query-expansion strategies, and retrieval conditioning.
- Neural methods like ColBERT and DPR advanced dense retrieval but still struggle with hierarchical relationships, distributed information across documents, and context-dependent relevance ranking, while end-to-end RAG systems integrate prompt caching, hybrid retrieval, and adaptive reranking for efficiency, scalability, and robustness.
---
## 2.1 Dense vs Sparse Retrievers
**Covers:** Section 2.1

Dense retrievers based on vector embeddings excel at capturing semantic similarity, making them effective for nuanced queries. Sparse retrievers like BM25 and TF-IDF dominate where explicit token matches — named entities, acronyms, or abbreviations — are critical. Hybrid approaches combine both: first running keyword-based sparse retrieval to gather an initial pool, followed by dense retrieval to refine results.

## 2.2 Retrievers vs Rerankers
**Covers:** Section 2.2

Two-step pipeline: a fast retriever selects top-k candidates, and a reranker, typically a computationally intensive cross-encoder, reorders them. Rerankers generally improve quality, but recent research cautions against extending reranking to larger candidate sets: beyond a threshold, performance plateaus and may degrade, likely from noise in larger pools.

## 2.3 Exact Search vs Approximate Nearest Neighbors (ANN)
**Covers:** Section 2.3

ANN techniques are the de facto standard for scalable dense retrieval over large corpora. Exact search, while computationally demanding, offers greater precision in cases such as high-stakes QA. Trade-offs cover latency, accuracy, and robustness to query variations; ANN methods may struggle with long-tail queries or datasets with subtle semantic distinctions.

## 2.5 Real vs Hypothetical Embeddings
**Covers:** Section 2.5

> "Contextual retrieval techniques, such as Anthropic's approach to augmenting chunks with additional information before embedding, have emerged as promising ways to reduce retrieval errors."

> "Similarly, Hypothetical Document Embeddings (HyDE) [7] involve generating synthetic text based on the query and embedding it alongside real documents."

These methods aim to capture query-specific nuances for more robust retrieval in open-domain and QA contexts. QuOTE builds on them by leveraging question-based chunk representations for improved relevance.

## 2.6 Supporting Asymmetric QA Tasks
**Covers:** Section 2.6

Fundamental asymmetry: user queries are often brief while answers require detailed, structured information, especially in customer support and enterprise search. Techniques used: hierarchical retrieval, multi-hop reasoning, weighted retrieval pipelines, query-expansion strategies, and retrieval conditioning to align intent with document granularity.

## 2.7 Neural Information Retrieval
**Covers:** Section 2.7

ColBERT and DPR made strides in dense retrieval but continue to struggle with hierarchical relationships, distributed information across multiple documents, and context-dependent relevance ranking.

## 2.8 End-to-End RAG Systems
**Covers:** Section 2.8

Fully integrated end-to-end designs (e.g., from companies like Vectorize.io) are popular for seamless retrieval-generation interaction. Recent work focuses on efficiency, scalability, and robustness, often integrating prompt caching, hybrid retrieval, and adaptive reranking.
**Covers:** Related work on retrievers, rerankers, HyDE, and asymmetric QA (chunk 02-2-related-work-2-5-real-vs, Sections 2.1–2.3, 2.5–2.8)
