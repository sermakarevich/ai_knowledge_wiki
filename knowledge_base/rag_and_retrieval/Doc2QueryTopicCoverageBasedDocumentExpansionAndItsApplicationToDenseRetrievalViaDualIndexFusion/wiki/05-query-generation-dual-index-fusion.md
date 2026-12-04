[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Query Generation Batching and Dual-Index Fusion for Sparse and Dense Retrieval
**In one sentence:** Doc2Query++ generates queries in batches of 3 until reaching M for full topic coverage without post-filtering, and fuses sparse expansion (BM25 over appended text) with a Dual-Index dense strategy that scores text and expanded-query indices separately and combines them as S(d) = (1−α)St(d) + αSq(d).
## Key points
- Queries are generated in batches of size b = 3 until reaching M to balance generation efficiency with coverage control.
- Single-query generation often leads to incomplete coverage by overlooking remaining topics, while the multi-query approach consistently spans all facets.
- For sparse retrieval, each document's generated queries are concatenated to its original text, the inverted index is rebuilt over this expanded corpus (e.g., BM25), and retrieval proceeds as usual.
- Naive appending of expansions degrades dense retrieval effectiveness due to semantic noise injected by expanded queries weakening the original document embedding.
- Dual-Index Fusion decouples signals into text index It of document embeddings vd and query index Iq of query embeddings ud,i, each linked back to source document d.
- Query-side relevance is max-pooled: Sq(d) = max_{j in Qd} Sq(d,j) if Qd is non-empty, else 0, where Qd are top-nq retrieved queries originating from d.
- Final score is S(d) = (1−α)St(d) + αSq(d) with α in [0,1]; α = 0 recovers pure text-based dense retrieval and α = 1 relies solely on query-derived signals.
- Experiments use 5 BEIR subsets (NFCorpus, SCIDOCS, FiQA-2018, ArguAna, SciFact) with BM25 (k1 = 0.9, b = 0.4 via PyTerrier) and Contriever dense encoder, evaluated on nDCG@10, Recall@100, and MAP.
---
## Generation batching
**Covers:** Appendix A.3 prompt note — batch generation

> "To balance generation efficiency with coverage control, we generate queries in batches of size 𝑏 = 3 until reaching 𝑀."

> "In qualitative assessments, we observed that single-query generation often leads to incomplete coverage by overlooking remaining topics, whereas our multi-query approach consistently spans all facets, yielding a more faithful semantic representation without the overhead of post-generation filtering or classifiers."

## Sparse and Dense Retrieval with Expansion and Dual-Index Fusion
**Covers:** Section 3.4

Most prior document-expansion methods target sparse retrieval alone. For sparse retrieval, the method follows the standard document-expansion approach:

> "we concatenate each document's generated queries to its original text, rebuild the inverted index over this expanded corpus (for example, using BM25), and then perform retrieval as usual."

> "While this approach reliably boosts both recall and precision in sparse retrieval by introducing new terms and mitigating vocabulary mismatch, naively appending expansions degrades dense retrieval effectiveness [51] due to semantic noise injected by expanded queries, which weakens the original document embedding."

Dual-Index Fusion decouples expanded queries from raw text. Each document d has M expanded queries q_{d,1} ... q_{d,M} generated through a QG model. Two separate indices are constructed: (1) text index It of original document embeddings vd and (2) query index Iq of query embeddings ud,i, each linked back to its source document d.

### (1) Text retrieval
Given user query Q with embedding vQ, query It to obtain top-nt candidates:

Dt = {d1^t, ..., d_{nt}^t}

where each document d in Dt is scored by:

St(d) = sim(vQ, vd)

### (2) Query retrieval and aggregation
Query Iq to retrieve the top-nq expanded-query embeddings nearest to vQ. Let Q = {q1, q2, ..., qN} denote all generated queries from the entire corpus, each with dense embedding uj and source-document mapping doc(j). Let:

Hq = {j1, ..., j_{nq}} ⊆ {1, ..., N}

be the indices of retrieved query embeddings. For each document d, define:

Qd = {j in Hq | doc(j) = d}

For each j in Qd:

Sq(d,j) = sim(vQ, uj)

Aggregate by max-pooling:

Sq(d) = max_{j in Qd} Sq(d,j) if Qd ≠ ∅, else 0

> "i.e., if none of 𝑑's expanded queries appear in the top–𝑛𝑞 retrieved set, then 𝑆𝑞 (𝑑) = 0."

### (3) Score fusion
> "Finally, we combine text- and query-based scores into a unified relevance metric: 𝑆 (𝑑) = (1 − 𝛼) 𝑆𝑡 (𝑑) + 𝛼 𝑆𝑞 (𝑑), 𝛼 ∈ [0, 1]."

> "Here, sim(·, ·) denotes a similarity function (e.g., dot product or cosine). Setting 𝛼 = 0 recovers pure text-based dense retrieval, while 𝛼 = 1 relies solely on query-derived signals."

> "This Dual-Index Fusion strategy restores and surpasses the performance lost to naive query appending by isolating semantic noise and exploiting query expansions through principled aggregation and fusion. We demonstrate its effectiveness across dense retrieval benchmarks in Section 4.2.4."

## Experiments — datasets, metrics, and retrieval configuration
**Covers:** Section 4 Experiments (Datasets, Metrics, Retrieval)

> "To assess the generalization of DE methods across diverse domains and retrieval tasks, we evaluate on BEIR [48], a heterogeneous benchmark aggregating 18 public datasets spanning news, science, finance, social media, and more."

> "Unlike prior work focused on in-domain collections like MSMARCO [1] or TREC-CAR [16], BEIR emphasizes out-of-domain transfer, making it ideal for testing cross-domain robustness."

Five representative subsets selected for diversity in domains (biomedical, scientific literature, finance, argumentation, fact-checking), task types, and corpus sizes:

| Dataset | Queries | Corpus |
|---|---|---|
| NFCorpus [6]: biomedical retrieval, natural language queries from NutritionFacts.org matched to PubMed abstracts | 323 | 3,633 |
| SCIDOCS [10]: citation prediction framed as retrieval; paper abstracts as queries over scientific articles | 1,000 | 25,657 |
| FiQA-2018 [33]: financial QA, investor questions over news and reports passages | 648 | 57,638 |
| ArguAna [49]: counter-argument retrieval; debate arguments as queries over snippets | 1,406 | 8,674 |
| SciFact [50]: scientific claim verification, claims over abstracts | 300 | 5,183 |

Metrics: nDCG@10 (N@10), Recall@100 (R@100), and MAP, following BEIR. N@10 weights early-ranked relevant documents higher; R@100 measures proportion of relevant documents in top 100; MAP balances precision and recall across the full ranked list.

Retrieval configuration stated in chunk:

| Setting | Detail |
|---|---|
| Sparse | BM25 [43] via PyTerrier [32] with default parameters (k1 = 0.9, b = 0.4); expanded documents formed by appending generated queries to original text before indexing |
| Dense | Contriever [27], unsupervised dual-encoder pre-trained on large corpora for strong zero-shot performance on BEIR |

**Covers:** Appendix A.3 batching note; Section 3.4 Sparse and Dense Retrieval with Expansion and Dual-Index Fusion; Section 4 Experiments setup and Table 2 as present in chunk
