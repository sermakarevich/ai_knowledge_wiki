[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Pipeline, Dataset, Chunking, Embeddings and Vector Store
**In one sentence:** The study benchmarks five retrieval strategies on a controlled biomedical RAG pipeline built over the rag-mini-bioasq corpus (707 QA pairs, 40,181 passages) with fixed 512-token chunking, text-embedding-3-small vectors in ChromaDB, k=10 retrieval, GPT-4o-mini generation under a strict grounding prompt, and four DeepEval metrics plus a no-context ablation.
## Key points
- The evaluation uses the rag-mini-bioasq subset (HuggingFace: enelpol/rag-mini-bioasq) with 707 QA pairs in the evaluation split and a corpus of 40,181 PubMed-derived passages, sampled to 250 QA pairs with seed 42 for ~±0.04 95% confidence-interval width on proportions.
- Dataset integrity is verified at pipeline startup, and 99.2% of QA pairs require synthesis from multiple passages (not verbatim-extractable from any single passage), so retrieval quality directly determines generation quality for virtually all questions.
- The 40,181 passages are split with LangChain's RecursiveCharacterTextSplitter into 45,491 chunks (~1.132 per passage) using 512 tokens (cl100k_base) with 50-token (~10%) overlap and a separator hierarchy of paragraph breaks, line breaks, sentence boundaries, then word boundaries.
- All representations use OpenAI text-embedding-3-small (1,536-dimensional vectors) stored in ChromaDB v0.4.24 with cosine-similarity k-NN search; domain alternatives such as BioBERT or SciBERT are explicitly out of scope to isolate strategy effects rather than embedding-model tuning.
- All five strategies retrieve k = 10 passages per query; the defined mechanisms are dense cosine k-NN baseline, hybrid BM25 (0.4) + dense (0.6) via Reciprocal Rank Fusion, cross-encoder reranking (30 dense candidates rescored by cross-encoder/ms-marco-MiniLM-L-6-v2), multi-query expansion (3 GPT-4o-mini phrasings, ranked by cross-variant frequency with document-ID tie-break), and MMR (fetch_k = 40, λ = 0.5).
- Generation uses GPT-4o-mini (gpt-4o-mini-2024-07-18, temperature 0.1, max_tokens 500, 3 retries) with a fixed grounding prompt that forces exclusive reliance on retrieved passages, inline citations, precise terminology, a safety disclaimer, and the fallback "Insufficient evidence in provided sources".
- Evaluation scores each triple with four DeepEval v1.4.9 metrics (Contextual Precision, Contextual Recall, Faithfulness, Answer Relevancy) in [0, 1], judged by GPT-4o-mini at temperature 0.0 with per-strategy means, 95% bootstrap confidence intervals over 250 samples, an unweighted four-metric composite score, and a no-context ablation baseline.
---
## Dataset
**Covers:** Section 3, rag-mini-bioasq dataset description

- Source: `rag-mini-bioasq` dataset (HuggingFace: `enelpol/rag-mini-bioasq`), described as "a curated RAG-ready subset of the BioASQ challenge corpus."
- Scale: "707 question-answer pairs in the evaluation split, paired with a corpus of 40,181 PubMed-derived passages."
- Integrity check: "Dataset integrity is verified at pipeline startup: all passages referenced by QA pairs must exist in the corpus."
- Multi-hop character: "99.2% of QA pairs require synthesis of information from multiple passages (i.e., answers are not verbatim-extractable from any single passage), confirming that retrieval quality directly determines generation quality for virtually all questions in this dataset."
- Evaluation sample: "We randomly sample 250 QA pairs (seed = 42) for evaluation; this sample size provides 95% confidence intervals of approximately ±0.04 width on proportions, sufficient to detect meaningful between-strategy differences."
- License: "distributed under the Creative Commons Attribution 2.5 (CC BY 2.5) license; our use of this dataset is in full compliance with its terms."

## Text Chunking
**Covers:** Section 3.3

- Splitter: "LangChain's RecursiveCharacterTextSplitter with a chunk size of 512 tokens (cl100k_base encoding) and an overlap of 50 tokens (~10%)."
- Separator hierarchy (priority-ordered): "paragraph breaks, line breaks, sentence boundaries, then word boundaries, preserving semantically coherent units wherever possible."
- Output: "The resulting index contains 45,491 chunks—an average of roughly 1.132 chunks per source passage."
- Overlap rationale: "The 10% overlap mitigates boundary artifacts where a relevant sentence straddles two consecutive chunks."
- Size rationale: "consistent with findings from Wang et al. [24], who demonstrated a precision-recall optimum near 512 tokens for biomedical retrieval."

## Embedding Model and Vector Store
**Covers:** Section 3.4

- Model: "OpenAI's text-embedding-3-small model [25], which produces 1,536-dimensional vectors."
- Choice rationale: "strong performance on semantic similarity benchmarks and its practical cost advantage over larger embedding models—an important consideration given that the full corpus must be embedded once and QA-pair embeddings must be generated at evaluation time for each of the five strategies."
- Scope note: "Domain-specific alternatives such as BioBERT or SciBERT embeddings [26, 27] represent a natural extension but are out of scope for the present controlled comparison, whose goal is strategy isolation rather than embedding-model tuning."
- Store: "ChromaDB v0.4.24 [28], an open-source, embedded vector database that requires no separate server process."
- Capabilities: "supports cosine-similarity k-NN search and integrates natively with LangChain."
- Provenance: "Index provenance metadata (embedding model name, chunk size) is verified at load time to prevent accidental cross-contamination between experimental configurations."

## Retrieval Strategies
**Covers:** Section 3.5 (all strategies retrieve k = 10)

- Constant: "All strategies retrieve k = 10 passages per query. This value is held constant across all conditions."
- Dense Vector Search (Baseline): "Cosine-similarity k-nearest-neighbor search over the ChromaDB index. The query is embedded with text-embedding-3-small and the 10 chunks with the highest cosine similarity are returned," described as "the canonical RAG retriever" and "our experimental baseline [7]."
- Hybrid BM25 + Dense: "LangChain's EnsembleRetriever combines BM25 [9] (weight 0.4) and dense retrieval (weight 0.6) through Reciprocal Rank Fusion," where "BM25 operates on a full-corpus inverted index built from the same 40,181 passages," motivated because "biomedical queries frequently contain exact clinical terms—drug names, gene identifiers, anatomical abbreviations—where lexical matching complements semantic search [10]."
- Cross-Encoder Reranking: "first retrieves 30 candidates via dense search (initial_k = 3k = 30), then re-scores every (query, passage) pair using the cross-encoder/ms-marco-MiniLM-L-6-v2 model [11]"; "Unlike bi-encoders, the cross-encoder attends jointly over query and passage tokens," and "The top 10 passages by cross-encoder score are returned," with the asymmetry that "the expensive cross-encoder operates on a small candidate pool, while cheap dense search pre-filters the full corpus."
- Multi-Query Expansion: "GPT-4o-mini generates three alternative phrasings of the original query. Dense retrieval runs independently for each phrasing, and results are merged with deduplication," ranked "by the number of query variants that retrieved them (cross-variant frequency), with document ID as a deterministic tie-breaker [23] (an approach conceptually related to RAG-Fusion [12])," motivated by "query ambiguity common in clinical language (e.g., "MI" for myocardial infarction vs. mitral insufficiency) by triangulating from multiple semantic angles."
- Maximal Marginal Relevance (MMR): "ChromaDB's native MMR implementation fetches fetch_k = 40 candidates (fetch_k_multiplier = 4) and then iteratively selects passages that balance relevance to the query against similarity to already-selected passages, controlled by a balance parameter λ = 0.5 (following LangChain's convention where λ = 0 maximises relevance and λ = 1 maximises diversity, which is the inverse of the original formulation in [13])," aimed at "reduc[ing] semantic redundancy common in biomedical literature, where multiple passages from the same publication often cover the same ground."

## Generation
**Covers:** Section 3.6

- Model and decoding: "Answer generation uses GPT-4o-mini (gpt-4o-mini-2024-07-18) [29] (temperature 0.1, max_tokens 500, 3 retries)," where "The low temperature reflects the domain requirement for factual consistency rather than creative elaboration."
- Fixed system prompt requirements: "(1) base its answer exclusively on the retrieved passages, (2) include inline citations referencing the numbered passages, (3) use precise biomedical terminology, and (4) append a safety disclaimer noting that responses are informational and not medical advice."
- Grounding instruction (verbatim): "If the documents don't contain enough information, say 'Insufficient evidence in provided sources'" — described as "critical for faithfulness; it prevents the model from supplementing retrieved context with parametric knowledge."
- Complete system prompt (verbatim quote from chunk):

> You are a biomedical research assistant. Your task is to answer questions based
> ONLY on the provided document excerpts.
> CRITICAL INSTRUCTIONS:
> 1. GROUNDING: Base your answer entirely on the retrieved documents below. If
> the documents don't contain enough information, say "Insufficient evidence in
> provided sources."
> 2. CITATIONS: Cite each claim using [1], [2], etc., referencing the numbered
> documents. Example: "ACE inhibitors reduce blood pressure [1][3]."
> 3. CLARITY: Use precise biomedical terminology but explain for educated lay
> audiences.
> 4. SAFETY: This is for informational purposes only. DO NOT provide medical
> advice. Include disclaimer: "Not medical advice. Consult healthcare
> professionals."
> 5. HALLUCINATION: Do not add information not present in the documents. Do not
> speculate.
> Retrieved Documents:
> {context}
> Question: {question}
> Answer with citations and safety disclaimer

## Evaluation Framework
**Covers:** Section 3.7

- Triple evaluated: "each (question, retrieved_context, generated_answer) triple using four DeepEval v1.4.9 [15] metrics":
  - "Contextual Precision: the fraction of retrieved chunks that are relevant to the query (signal-to-noise ratio in the context window)."
  - "Contextual Recall: whether the retrieved context contains all information needed to answer the question (coverage of necessary evidence)."
  - "Faithfulness: whether every claim in the generated answer is supported by the provided context (factual grounding)."
  - "Answer Relevancy: how directly the generated answer addresses the original question (response utility)."
- Judge: "All four metrics are computed by GPT-4o-mini (gpt-4o-mini-2024-07-18) acting as an LLM judge with temperature 0.0," where "The judge model is separate in configuration from the generation model—in practice both resolve to the same model identifier, a circularity we acknowledge as a limitation (Section 7)."
- Scoring and aggregation: "Scores are bounded in [0, 1]. We report per-strategy means and 95% bootstrap confidence intervals computed over the 250 evaluation samples," and "Strategy-level scores are also aggregated into a composite score (unweighted mean of the four metrics) to enable single-number ranking."
- Ablation: "A no-context condition—where the pipeline runs without any retrieved passages—serves as an ablation baseline."

## Experimental Setup
**Covers:** Section 4 (partial in this chunk)

- Run identity: "executed under run ID 2026-03-29_21-17," with "corpus vector index was pre-built in a prior indexing run and loaded from cache for all strategy evaluations."
- Seeding: "The global random seed is set to 42 across Python's random module, NumPy, and the evaluation sampler, ensuring the 250 QA pairs drawn are identical across all six strategy conditions."

| Parameter | Value |
| --- | --- |
| Embedding model | text-embedding-3-small (1536-dim) |
| Vector store | ChromaDB (cosine similarity) |
| Chunking | 512 tokens, 50-token overlap |
| Generator | gpt-4o-mini-2024-07-18 (T=0.1, max_tokens=500) |
| Judge model | gpt-4o-mini-2024-07-18 (T=0.0) |
| Top-k retrieved (k) | 10 |
| Reranker initial pool | 30 (cross-encoder strategy only) |
| BM25 weight | 0.4 (hybrid strategy only) |
| MMR lambda | 0.5 (MMR strategy only) |
| Multi-query variants | 3 (multi-query strategy only) |
| Evaluation sample size | 250 QA pairs per strategy |
| Random seed | 42 |

Table 1. Experimental hyperparameters (as given in chunk).

- Batching: "context retrieval is batched first across all 250 questions, then generation and metric computation run in batches of 50 with a 20-second inter-batch pause to respect API rate limits."
- Checkpointing: "Intermediate results are checkpointed every 50 QA pairs to allow resumption in case of API interruption."
