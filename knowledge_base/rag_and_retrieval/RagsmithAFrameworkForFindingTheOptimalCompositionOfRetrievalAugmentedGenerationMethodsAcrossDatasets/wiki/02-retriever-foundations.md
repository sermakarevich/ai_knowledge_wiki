[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Retriever Foundations
**In one sentence:** The retriever maps an input query to a small set of relevant chunks via sparse, dense, or hybrid scoring over an ANN index, and because no single retrieval/indexing configuration is universally optimal, the choice of retriever, index, chunking, and fusion strategy must be tuned per domain.
## Key points
- The retriever maps the input query to a small set of relevant text chunks from a large corpus, evolving from sparse lexical methods (TF–IDF, BM25) to dense dual-encoder embeddings trained to bring matching question–passage pairs closer.
- Dense Passage Retrieval (DPR), trained with in-batch negatives and supervised question–evidence pairs, outperformed sparse retrieval on open-domain QA benchmarks while remaining efficient at scale.
- Conditioning generation on retrieved text supports factual grounding and transparency, letting the generator attribute claims to specific passages instead of relying purely on internal memorization.
- The retrieve-then-generate baseline jointly learns retriever and generator (generator marginalizes over proposed passages), enables domain adaptation by redirecting retrieval to a new corpus without full LM retraining, and scales via Fusion-in-Decoder (FiD), which encodes each passage independently so dozens or hundreds can condition the decoder.
- Two-stage retrieve-then-rerank pipelines retrieve top-k with k in [20, 100] via BM25 or DPR and re-score with a cross-encoder that jointly attends over query and passage tokens for higher precision at higher cost over only the shortlist.
- Hybrid sparse + dense retrieval (score combination or candidate interleaving before reranking) often beats either alone by combining entity-level/terminology robustness with semantic/paraphrase generalization, raising recall@k and thus generator headroom.
- Index and chunking choices gate the trade-off: ANN structures (FAISS with product quantization/IVF, HNSW graphs with logarithmic-time search) balance latency, memory, and recall; single-vector (DPR/SBERT) vs. multi-vector late-interaction (ColBERT) storage trades expressiveness for index size; and chunk windows of e.g. 200–512 tokens with overlap trade smaller-chunk precision against larger-chunk recall.
---
## Retriever: mapping queries to chunks
**Covers:** Retriever section (p. 3)

Early open-domain QA systems relied on sparse lexical retrievers such as TF–IDF or BM25, sometimes followed by a neural reader. More recent pipelines use dense retrieval, where queries and passages are embedded into a shared vector space by a dual-encoder trained to bring matching pairs closer. DPR showed dense bi-encoders with in-batch negatives and supervised pairs can outperform sparse retrieval while remaining efficient at scale.

> "The retriever maps the input query to a small set of relevant text chunks drawn from a large corpus."

Grounding claim:

> "Because the retriever surfaces concrete evidence at inference time, the downstream generator can attribute claims to specific passages rather than relying purely on internal memorization."

This external grounding matters for transparency and verifiability in knowledge-intensive tasks such as open-domain QA and fact attribution.

## Generator baseline (RAG and FiD)
**Covers:** Generator section (pp. 3–4)

Given retrieved passages, a generator (usually a sequence-to-sequence transformer) produces an answer conditioned on query plus evidence. Lewis et al. introduced the term "Retrieval-Augmented Generation" for joint retriever–generator learning with marginalization over proposed passages, grounding generation and reducing hallucination.

Two properties emphasized:

| Mechanism | Claim from chunk |
| --- | --- |
| Domain adaptation | A pretrained generator is reused across domains while retrieval is redirected to a new in-domain corpus (manuals, scientific articles, legal databases) without retraining the full LM; DPR can be adapted on task relevance signals and FiD generators scale to larger evidence sets. |
| FiD bottleneck fix | Early RAG concatenates only a small number of passages; FiD encodes each passage independently and lets the decoder attend across all encodings, conditioning on dozens or hundreds without collapsing into one flat context window. |

The chunk states this pipeline is "the de facto baseline that most modern retrieval-augmented systems inherit" and that the framework assumes it, asking instead which concrete choices (indexing strategy, retriever type, fusion strategy, number of passages) work best per dataset/domain.

## Retrieval methods and indexing strategies
**Covers:** §2.2 intro (p. 4) — no single best configuration; domains, query styles, latency, and corpus characteristics favor different choices, motivating automatic discovery/selection.

### Cross-encoder rerankers
**Covers:** §2.2 cross-encoder passage (pp. 4–5)

Fast first-stage retriever (sparse, dense, or hybrid) retrieves top-k, then an expensive cross-encoder re-scores the shortlist by taking the full query plus one passage as joint transformer input and predicting relevance. Joint attention over all tokens gives higher precision than dual-encoders, but exhaustive corpus scoring is infeasible.

Standard recipe quoted:

> "retrieve k ∈ [20, 100] candidates using BM25 or DPR, then apply a cross-encoder BERT ranker to produce the final ordering"

For RAG this raises the chance relevant passages reach the top few generator contexts, improving grounding and factual accuracy.

### Hybrid sparse + dense retrieval
**Covers:** §2.2 hybrid passage (p. 5)

Hybrid fuses lexical and dense signals by linearly combining BM25 with dense similarity or interleaving candidate sets before reranking. Intuition: sparse excels at entity-level lookup and domain terminology robustness; dense excels at semantic generalization and paraphrase. Hybrids often outperform either alone on heterogeneous corpora mixing near-exact and paraphrased answers.

RAG relevance: hybrid improves recall@k — "the probability that at least one truly answer-bearing passage is included in the retrieved set" — which directly increases downstream generator headroom.

### Index structure, chunk granularity, and memory access
**Covers:** §2.2.1 (p. 5)

Storage/access choice is as important as scoring function.

| Design axis | Claims and numbers from chunk |
| --- | --- |
| ANN indexes | Exact search over millions of vectors is prohibitively slow; FAISS popularized GPU/CPU ANN via product quantization, IVF lists, hierarchical clustering; HNSW graphs enable logarithmic-time approximate search with strong recall. Compressed product-quantized indexes save memory but may degrade fine-grained similarity; HNSW gives excellent recall at higher RAM. Deployment question: sub-50ms retrieval, minimal GPU, or max recall at any cost. |
| Single- vs. multi-vector storage | DPR/SBERT store one fixed-size embedding per passage for inner-product search; ColBERT-style late interaction stores multiple contextualized token embeddings per passage, letting the query attend to passage parts without single-vector compression, at larger index size with nontrivial memory/latency trade-off despite inverted-list/asymmetric-distance optimizations. |
| Document chunking | Systems index chunks — "typically contiguous text windows of some fixed length (e.g., 200–512 tokens) with stride and overlap" — not full documents. Smaller chunks give higher precision (focused, generator-ready); larger chunks give higher recall (answer more likely inside, plus noise). Overlap (stride < window) preserves boundary-spanning information. Dense retrievers prefer semantically coherent chunks; FiD tolerates many small chunks given enough candidates, while concatenation-style RAG may prefer longer chunks to limit segment count. |

## Implications for automated retrieval configuration
**Covers:** §2.2.2 (p. 5)

Design axes — sparse vs. dense vs. hybrid, late-interaction vs. single-vector encodings, reranking, ANN choice, single- vs. multi-vector storage, chunk sizing/overlap — jointly determine recall, precision, latency, memory, and grounding quality. They are not universally optimal: noisy short user queries over a changing KB need a different configuration than long technical queries over stable scientific PDFs. Because retrieval gates what evidence the generator ever sees, its configuration is a first-order design problem motivating automated search/rank/adaptation to the target domain rather than one hand-tuned recipe.

## Query reformulation teaser (§2.3 opening)
**Covers:** §2.3 opening lines (p. 5)

Effectiveness depends not only on retrieval/indexing but on what query hits the retriever: systems rarely send the raw question, instead applying pre-retrieval conditioning (rewriting, expansion, instruction interpretation, decomposition) to improve recall, robustness, and controllability. The chunk frames "the query that hits the retriever" as itself a tunable per-domain/task/corpus parameter.
