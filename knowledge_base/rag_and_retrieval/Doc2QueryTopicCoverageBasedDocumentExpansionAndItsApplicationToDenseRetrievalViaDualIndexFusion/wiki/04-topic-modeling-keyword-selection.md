> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Topic Modeling and Keyword Selection
**In one sentence:** Doc2Query++ infers sentence-level topics with BERTopic, refines topic words with c-TF-IDF, and fuses topic-level keywords with KeyBERT document-level keywords via LLM selection to guide query generation.
## Key points
- The framework infers latent topics via BERTopic and uses BERTopic's default settings (M = 10, L = 3), reported to yield robust and coherent results.
- Figure 1 shows the pipeline: infer latent topics, extract topic- and document-level keywords, guide LLM-based query generation, append queries for sparse retrieval, and fuse through Dual-Index Fusion for dense retrieval.
- Directly using the top-10 c-TF-IDF keywords from each document's inferred topic set introduced substantial noise because corpus-level cluster keywords were often irrelevant to individual documents.
- The chunk's failure example: a document on simple moving-average crossover strategies for equity trading grouped under a crypto-focused topic yields extraneous keywords such as "blockchain", "bitcoin", "mining", and "smart contract", steering the LLM away from moving averages and stock markets.
- To complement topic-level keywords, documents are encoded with KeyBERT (SBERT representations); candidate n-grams (n = 1–3) are ranked by cosine similarity to the document embedding to produce top-20 n-grams per document, diversified with Maximal Marginal Relevance (MMR, λ = 0.7).
- Topic-level keywords provide "new-term" signals for broader thematic novelty while document-level keywords emphasize salient in-text n-grams, unified as K_d = K_d^topic ∪ K_d^doc, then reduced by an LLM to a final subset \hat{K}_d ⊂ K_d with |\hat{K}_d| = 10 chosen to best align with the document's core theme.
- Section 4.2.3 is cited as an ablation verifying that topic-only, document-only, and hybrid keyword sources each contribute uniquely and that LLM-guided fusion outperforms either source in isolation.
---
## Figure 1: Doc2Query++ overview
> "Figure 1: Overview of the Doc2Query++ framework. The model infers latent topics via BERTopic, extracts topic- and document-level keywords, and uses them to guide LLM-based query generation. Generated queries are appended for sparse retrieval and fused through Dual-Index Fusion for dense retrieval."

Figure elements in the chunk include Sentence Chunking, Topic Modeling, Retrieval, Indexing, Concatenate, expanded queries, Sparse / Dense indexes, Doc Text, Topics, Final Keywords, Few-shot and Multi-Query Generation, and example queries such as "(1) What protections exist for passengers using Uber or cabs?" and "(2) How might driverless ride-sharing apps like Uber impact fares?"

Topic-level keyword examples visible in the figure include "taxicabs, fare, uber, rideshare, driverless, smell", "taxicabs, industry, fare, passengers", and "…, uber, lyft, rideshare, driverless, …".

## Keyword extraction and selection (§3.2)
> "Our initial method directly employed the top-10 c-TF–IDF keywords from each document's inferred topic set to guide query generation."

> "we adopt BERTopic's default settings (M = 10, L = 3), which yield robust and coherent results."

Noise mechanism stated in the chunk: cluster-level keywords salient at corpus level were irrelevant to individual documents; the moving-average vs. cryptocurrency example shares generic financial terms like "market", "trend", and "volatility", causing unsupervised clustering to group it under a crypto-focused topic.

Document-level extraction details:

| Step | Setting from chunk |
|---|---|
| Encoder | KeyBERT with SBERT representations |
| Candidates | n-grams with n = 1–3 |
| Ranking | Cosine similarity to document embedding |
| Output | Top-20 n-grams per document |
| Diversification | Maximal Marginal Relevance (MMR, λ = 0.7) yielding K_d^doc |

Fusion and selection:

| Symbol | Meaning in chunk |
|---|---|
| K_d^topic | Topic-level keywords for document d ("new-term" signals for broader thematic novelty) |
| K_d^doc | Document-level keywords for document d (salient in-text n-grams reflecting specific content) |
| K_d = K_d^topic ∪ K_d^doc | Unified candidate keyword pool |
| \hat{K}_d ⊂ K_d, \|\hat{K}_d\| = 10 | Final subset selected by LLM as best aligned with the document's core theme (prompt in Appendix A.2) |

> "Inspired by Lin et al.'s Doc2Query analysis showing gains from both new and copied terms [31], we first form a unified candidate keyword pool"

> "To verify that topic-only, document-only, and hybrid keyword sources each contribute uniquely to retrieval effectiveness, we conduct an ablation study in Section 4.2.3, demonstrating that our LLM-guided fusion outperforms either source used in isolation."

## Topic-coverage based query generation — setup (§3.3, beginning only)
Given document d with inferred topic set T_d and keyword list \hat{K}_d, the stated goal is to generate a set of M queries that collectively cover all topics in T_d and incorporate relevant keywords to enhance lexical diversity and relevance. The chunk contrasts this with prior LLM-based QG methods that produce one query at a time without explicit topic coverage, and with CCQGen which uses iterative classification to enforce coverage but can be computationally intensive; Doc2Query++ instead leverages the LLM's autoregressive capabilities and contextual understanding to generate queries in batches. The prompt uses the document text, T_d, and \hat{K}_d with a few-shot template including n exemplar document-topic-keyword-multi-query tuples demonstrating how to distribute queries across topics while weaving in keywords.

**Covers:** BERTopic sentence-level topic modeling, c-TF-IDF refinement, hybrid keyword selection (§3.2 + Figure 1 + §3.3 setup)
