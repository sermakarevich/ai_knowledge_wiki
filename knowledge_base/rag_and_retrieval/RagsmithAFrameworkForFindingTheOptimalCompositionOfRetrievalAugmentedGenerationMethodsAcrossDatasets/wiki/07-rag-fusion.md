[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# RAG Fusion and Retrieval Pipeline Components
**In one sentence:** RAG Fusion improves ranking by fusing multiple query results with reciprocal rank fusion, sitting within a broader RAGSmith pipeline of query expansion, retrieval, reranking, filtering, and augmentation methods.
## Key points
- RAG Fusion issues multiple queries to broaden the candidate pool, then re-orders results via rank aggregation using reciprocal rank values so consistently highly-ranked documents receive greater weight.
- The stated benefit of RAG Fusion is reduced bias from any single retrieval method, leading to more reliable outcomes.
- Decomposition breaks large or complex queries into smaller sub-questions answered with greater precision, with results later combined into a coherent response.
- HyDE (Gao et al. 2022) prompts the LLM to generate a hypothetical answer, embeds it, and retrieves documents semantically aligned with that text to bridge surface-level keyword mismatch.
- Query rewriting uses a rewrite–retrieve–read pipeline where a small trainable rewriter, refined by reinforcement learning with LLM-reader feedback, reformulates inputs into retrieval-friendly queries.
- Graph Retrieval as query expansion first retrieves the most relevant relations from a knowledge graph, then treats those relations as expanded queries similar to Multi-Query Retrieval, described as a novel Advanced RAG technique in the pipeline.
- Complete Hybrid Retrieval fuses vector, keyword (BM25), and graph retrieval methods through convex combinations or reciprocal rank fusion to adapt to various queries and datasets.
- Hybrid Reranking cascades a cross-encoder stage for precise token-level scoring of a narrowed set with a subsequent LLM stage for broader reasoning, balancing accuracy and cost especially out-of-domain.
---
## 2. RAG Fusion
**Covers:** pp. 18–19, item 2. RAG Fusion

RAG Fusion "integrates retrieval-augmented generation with reciprocal rank fusion to improve the ranking and selection of retrieved documents." Mechanism:

- Issue multiple queries to draw on a broader set of candidate results.
- Re-order through a rank aggregation process.
- "The use of reciprocal rank values ensures that documents consistently identified as highly relevant across sources receive greater weight, minimizing the bias of any single retrieval method and leading to more reliable outcomes." [87]

## 3.–6. Other query-expansion methods
**Covers:** pp. 18–19, items 3–6

- **3. Decomposition:** tackles large or complex queries by breaking them into smaller components; each sub-question is addressed with greater precision and results are combined; improves retrieval accuracy and supports step-by-step reasoning without being overwhelmed by full complexity. [88]
- **4. Step-back Prompting:** encourages the model to "step back" from narrow details toward broader principles and underlying concepts; supports structured problem-solving, prevents distraction by irrelevant specifics, and improves accuracy, logical consistency, and contextual alignment on complex queries. [89]
- **5. Hypothetical Document Embedding (HyDE):** introduced by Gao et al. (2022); prompts the model to generate a hypothetical answer as a plausible response, embeds it, and retrieves semantically aligned documents; acts as a "semantic bridge" reducing dependence on keyword matches and capturing nuanced information. [90]
- **6. Query Rewriting:** adapts the input query rather than retriever or reader via a rewrite–retrieve–read pipeline; reformulates the original input into a clearer, more retrieval-friendly query; a small trainable LM rewriter refined through reinforcement learning with LLM-reader feedback aligns queries with downstream tasks; empirical results on open-domain and multiple-choice QA show consistent gains. [91]

## 7. Graph Retrieval as Query Expansion
**Covers:** p. 19, item 7

- Query is first sent to Graph Retrieval to obtain the most relevant relations in the knowledge graph.
- "Then these relations are considered as expanded queries and used similar to Multi-Query Retrieval."
- Described as "one of the novel Advanced RAG Techniques in our comprehensive pipeline."

## 3.2.3 Retrieval
**Covers:** pp. 19–20, section 3.2.3 items 1–5

| Method | Mechanism per chunk |
| --- | --- |
| 1. Vector Retrieval | Queries and chunks as continuous embeddings in a shared semantic space, ranked by inner product or cosine; captures latent relationships beyond token overlap; scaled with ANN structures for millions/billions of vectors. [92] |
| 2. Keyword Search (BM25) | Classical probabilistic model using term frequency, inverse document frequency, and length normalization; weights informative terms while preventing frequent terms or long documents from dominating; robust, interpretable baseline. [93] |
| 3. Hybrid Search (Keyword + Vector) | Combines BM25 lexical precision with transformer-embedding semantics to offset vocabulary mismatch and out-of-domain weakness; fuses scores via convex combinations or reciprocal rank fusion. [94] |
| 4. Graph Retrieval | Represents documents and relationships as a graph (nodes = passages/entities/concepts, edges = semantic/relational links); retrieval via text similarity plus graph traversal enables multi-hop reasoning across documents. [95] |
| 5. Complete Hybrid Retrieval | Fuses all three methods present in RAGSmith "through methods such as convex combinations or reciprocal rank fusion—to obtain a more robust retrieval for adapting various queries and datasets." |

## 3.2.4 Reranking
**Covers:** pp. 20–21, section 3.2.4 items 1–3

| Method | Mechanism per chunk |
| --- | --- |
| 1. Cross-Encoder Reranking | Jointly encodes each query–document pair with full cross-attention to score relevance; captures subtle dependencies missed by independent encodings; high precision on small sets but costly, so used as second-stage after an efficient retriever. [96] |
| 2. LLM Reranking | Uses LLMs with prompt engineering (no training/fine-tuning) for comparative judgment of contextual fit and semantic alignment; flexible across domains via LLM reasoning. [97] |
| 3. Hybrid Reranking (Cross-Encoder + LLM) | Cascades cross-encoder token-level scoring on a narrowed set with LLM reordering using broader reasoning/listwise criteria; reduces errors especially out-of-domain while avoiding full LLM cost on large sets. [98] |

## 3.2.5 Passage Filter
**Covers:** p. 21, section 3.2.5 items 1–2

- **1. Simple Threshold (Top-K):** filters the top-k relevant documents by retrieval (similarity) score.
- **2. Similarity Threshold:** does not limit count; filters documents by whether their similarity (retrieval) score exceeds a set threshold.

## 3.2.6 Passage Augmentation
**Covers:** p. 21, section 3.2.6 item 1

- Passage augmentation expands retrieved passages with additional contextually related content using metadata such as relationships between neighboring passages.[97]
- **1. Prev-Next Augmenter:** links each passage to preceding and succeeding segments during chunking, retrieving contextual neighbors that may hold supplementary information to enhance coherence and recall.
