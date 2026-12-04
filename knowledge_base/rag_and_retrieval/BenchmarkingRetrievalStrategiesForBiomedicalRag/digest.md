> [[index|Wiki]] | [[summary|Summary]]
# Benchmarking Retrieval Strategies for Biomedical RAG — Digest

## 1. [[wiki/01-overview-controlled-comparison|Overview: Controlled Five-Strategy Biomedical RAG Comparison]]
**In one sentence:** This paper runs a controlled comparison of five retrieval strategies — Dense Vector Search, Hybrid BM25 + Dense, Cross-Encoder Reranking, Multi-Query Expansion, and MMR — in a fixed biomedical QA RAG pipeline and finds Cross-Encoder Reranking best overall while all RAG conditions vastly beat no-context generation.
## Key points
- Controlled design isolates retrieval: fixed GPT-4o-mini generator, ChromaDB vector store, and OpenAI text-embedding-3-small embeddings so differences are attributable to retrieval alone.
- Evaluation uses 250 QA pairs from the rag-mini-bioasq (BioASQ preprocessed subset) with four DeepEval metrics — contextual precision, contextual recall, faithfulness, answer relevancy — each with 95% confidence intervals over 250 samples, plus a no-context ablation as lower bound.
- Cross-Encoder Reranking achieves the best composite score (0.827) and highest contextual precision (0.852), attributed to query-document interaction.
- Dense baseline composite (0.822) falls within 0.005 points of the top strategy, making it a near-top performer.
- Multi-Query Expansion, despite recall-oriented design, produces the weakest contextual precision (0.671), suggesting naive query diversification introduces retrieval noise.
- MMR sacrifices answer relevancy for diversity, while hybrid, reranking, and expansion trade-offs are evaluated head-to-head under identical conditions.
- All RAG conditions dramatically outperform no-context ablation on answer relevancy (0.658–0.701 vs. 0.287), confirming practical value of retrieval.

## 2. [[wiki/02-pipeline-dataset-chunking|Pipeline, Dataset, Chunking, Embeddings and Vector Store]]
**In one sentence:** The study benchmarks five retrieval strategies on a controlled biomedical RAG pipeline built over the rag-mini-bioasq corpus (707 QA pairs, 40,181 passages) with fixed 512-token chunking, text-embedding-3-small vectors in ChromaDB, k=10 retrieval, GPT-4o-mini generation under a strict grounding prompt, and four DeepEval metrics plus a no-context ablation.
## Key points
- The evaluation uses the rag-mini-bioasq subset (HuggingFace: enelpol/rag-mini-bioasq) with 707 QA pairs in the evaluation split and a corpus of 40,181 PubMed-derived passages, sampled to 250 QA pairs with seed 42 for ~±0.04 95% confidence-interval width on proportions.
- Dataset integrity is verified at pipeline startup, and 99.2% of QA pairs require synthesis from multiple passages (not verbatim-extractable from any single passage), so retrieval quality directly determines generation quality for virtually all questions.
- The 40,181 passages are split with LangChain's RecursiveCharacterTextSplitter into 45,491 chunks (~1.132 per passage) using 512 tokens (cl100k_base) with 50-token (~10%) overlap and a separator hierarchy of paragraph breaks, line breaks, sentence boundaries, then word boundaries.
- All representations use OpenAI text-embedding-3-small (1,536-dimensional vectors) stored in ChromaDB v0.4.24 with cosine-similarity k-NN search; domain alternatives such as BioBERT or SciBERT are explicitly out of scope to isolate strategy effects rather than embedding-model tuning.
- All five strategies retrieve k = 10 passages per query; the defined mechanisms are dense cosine k-NN baseline, hybrid BM25 (0.4) + dense (0.6) via Reciprocal Rank Fusion, cross-encoder reranking (30 dense candidates rescored by cross-encoder/ms-marco-MiniLM-L-6-v2), multi-query expansion (3 GPT-4o-mini phrasings, ranked by cross-variant frequency with document-ID tie-break), and MMR (fetch_k = 40, λ = 0.5).
- Generation uses GPT-4o-mini (gpt-4o-mini-2024-07-18, temperature 0.1, max_tokens 500, 3 retries) with a fixed grounding prompt that forces exclusive reliance on retrieved passages, inline citations, precise terminology, a safety disclaimer, and the fallback "Insufficient evidence in provided sources".
- Evaluation scores each triple with four DeepEval v1.4.9 metrics (Contextual Precision, Contextual Recall, Faithfulness, Answer Relevancy) in [0, 1], judged by GPT-4o-mini at temperature 0.0 with per-strategy means, 95% bootstrap confidence intervals over 250 samples, an unweighted four-metric composite score, and a no-context ablation baseline.

## 3. [[wiki/03-strategies-generation-evaluation|Results: Per-Metric Scores, Rankings, and Tradeoffs (n = 250)]]
**In one sentence:** Every RAG strategy beats no-context on answer relevancy (0.658–0.701 vs. 0.287), with Cross-Encoder Reranking leading on composite score (0.827) via top contextual precision (0.852) while Dense leads recall (0.887), MMR pays a steep recall penalty for diversity, and faithfulness is uniformly high but artificially near-perfect for no-context.
## Key points
- All experiments ran locally on a MacBook Pro with Apple M4 Max; total OpenAI API cost across all five strategies plus no-context baseline was ~$11.00 USD, with ~5.5 hours end-to-end wall-clock time, mostly DeepEval metric-computation API latency.
- Every RAG strategy scores markedly higher than the no-context ablation on answer relevancy (0.658–0.701 vs. 0.287), "confirming that retrieval provides a measurable benefit in this domain."
- Composite score (unweighted mean of four metrics): Cross-Encoder Reranking 0.827, Dense Vector Search (k-NN) 0.822, Hybrid BM25 + Dense 0.820, Maximal Marginal Relevance 0.787, Multi-Query Expansion 0.772, No Context (Parametric) 0.316.
- Contextual precision leader is Cross-Encoder Reranking at 0.852 [0.818, 0.885]; Multi-Query Expansion is the outlier at 0.671 [0.630, 0.709], ~18 points below the top and outside every other strategy's confidence interval, while MMR (0.824), Hybrid (0.817), and Dense (0.809) cluster with overlapping intervals.
- Contextual recall leader is Dense Vector Search at 0.887 [0.856, 0.921], followed by Hybrid 0.874 [0.839, 0.907]; Cross-Encoder (0.852) and Multi-Query (0.839) form a middle tier, and MMR is lowest at 0.775 [0.728, 0.813].
- Precision–recall tradeoffs vs. Dense baseline (0.809 precision / 0.887 recall): Cross-Encoder gains +0.043 precision at −0.035 recall cost; MMR gains +0.015 precision at −0.112 recall cost at default lambda 0.5, described as "a poor trade."
- Faithfulness is uniformly high across RAG strategies (0.893–0.902, overlapping intervals, differences of −0.004 to +0.005 vs. Dense baseline 0.897) while no-context records 0.978, which "is a measurement artifact rather than a genuine result" because DeepEval scores absence of contradiction with provided context.
- Answer relevancy spans 0.658 (MMR [0.620, 0.692]) to 0.701 (Cross-Encoder [0.669, 0.737]) with Cross-Encoder gaining +0.006 and MMR losing −0.037 vs. Dense baseline (0.695); no-context answers are "syntactically coherent but generically biomedical" and fail to address the specific question.

## 4. [[wiki/04-results-discussion-guidance|Results, Discussion, and Practitioner Guidance]]
**In one sentence:** Cross-encoder reranking wins on precision (0.852) and composite (0.827) via query-conditioned token-level scoring over 30 dense candidates, while dense search keeps the best recall (0.887), and added complexity from multi-query expansion and fixed-weight hybrid fusion hurts rather than helps at this corpus scale.
## Key points
- Cross-encoder reranking achieves the highest contextual precision (0.852) and best-overall composite score (0.827, Figure 2) because it scores query and passage jointly with full token-level attention instead of compressing each document into a single fixed-length vector before seeing the query.
- The two-stage design retrieves 30 dense candidates then rescores only k=30 per query, so cross-encoder cost scales with k rather than corpus size and never sees passages filtered out by the initial dense pass.
- Multi-query expansion posts the lowest precision of any retrieval strategy (0.671) with recall of 0.839 versus 0.887 for Dense, because LLM paraphrases of already-specific biomedical questions add topically adjacent noise the dense retriever would have captured anyway.
- Hybrid BM25 (0.4) + Dense (0.6) with fixed untuned weights scores just below Dense on recall (0.874 vs. 0.887) and composite (0.820 vs. 0.822), since rag-mini-bioasq questions are complex synthesis queries rather than exact-match lookups.
- The precision-recall trade-off between the top two strategies is modest: Cross-Encoder gains 4.3 percentage points of precision (0.852 vs. 0.809) at a cost of 3.5 percentage points of recall (0.852 vs. 0.887).
- The no-context ablation collapses answer relevancy to 0.287 (vs. ~0.66–0.70 with retrieval) while reporting faithfulness of 0.978, proving retrieval — not GPT-4o-mini parametric knowledge — drives answer quality and that anchorless faithfulness is meaningless.
- MMR yields the lowest answer relevancy among retrieval strategies (0.658) despite prioritizing diversity, suiting exploratory scoping over precise Q&A; multi-query triples LLM API calls per query with no recall advantage (0.839 vs. 0.887).

## 5. [[wiki/05-limitations-conclusion|Limitations, Future Work and Reproducibility]]
**In one sentence:** The authors list five follow-on investigations — domain-adapted encoders, per-dataset tuning, cross-judge evaluation, chunking variation, and larger-corpus extension — and release the full pipeline, configs, outputs, and visualization scripts for reproducibility.
## Key points
- Replacing text-embedding-3-small with domain-adapted biomedical encoders could alter the relative ordering of strategies, particularly for Hybrid and Cross-Encoder approaches.
- Dataset-specific tuning of the BM25 weight, MMR diversity parameter, and cross-encoder candidate pool size may narrow performance gaps that fixed-configuration evaluation cannot resolve.
- Cross-judge evaluation using a model distinct from the answer generator would establish whether the precision advantage of Cross-Encoder Reranking persists under independent assessment.
- Varying the chunking configuration (chunk size and overlap) would clarify how ingestion granularity interacts with each retrieval strategy.
- Extending the benchmark to larger corpora and additional biomedical task types would test the generalizability of the strategy rankings reported here.
- The complete pipeline code, all hyperparameter configurations, raw evaluation outputs, and visualization scripts are publicly available at https://github.com/deviprasadbal/RAGHealthcareRetrievalStrategies.
- Portions of the software implementation were developed with AI-based programming tools, while experimental design, methodology, results interpretation, and all scientific conclusions are solely the work of the authors; the BioASQ subset is available under its original license via HuggingFace and computing costs were covered by the authors' OpenAI API credits.

## The argument in five moves
1. Biomedical QA demands grounded retrieval because frozen, hallucination-prone LLMs face patient-safety stakes, so the paper fixes generator, embeddings, store, chunking, and sample to isolate retrieval as the sole variable.
2. On 250 multi-hop rag-mini-bioasq QA pairs scored with four DeepEval metrics plus CIs and a no-context ablation, every RAG condition proves its value by lifting answer relevancy from 0.287 to ~0.66–0.70.
3. Cross-encoder reranking wins overall (composite 0.827, precision 0.852) through joint query–passage attention over 30 dense candidates, trading a small recall loss for the largest precision gain, while simple dense search remains a formidable recall leader (0.887).
4. Added complexity backfires at this scale: multi-query paraphrases add noise without recall benefit, fixed-weight hybrid fusion trails pure dense, and MMR buys diversity at a steep recall and relevancy cost.
5. Because faithfulness without context is meaningless, judge-generator circularity, single-corpus scope, and untuned hyperparameters remain, the guidance is conditional — cross-encoder for precision, dense for recall, MMR for exploration — pending encoder swaps, tuning, independent judges, and larger-corpus tests.
