# RAG & Retrieval

Retrieval-augmented generation, chunking strategies, document segmentation, knowledge catalogs, and post-RAG paradigms (filesystems, analytical search, skill compilation).

## Subtopics
- [[chunking_segmentation/chunking_segmentation]] — Splitting documents right: chunking strategies, hierarchical and question-aware segmentation, plus the Clio how-to supplement. (11 papers)
- [[domain_specialized/domain_specialized]] — RAG beyond generic QA: libraries, tables, vision, and domain benchmarks. (7 papers)
- [[evaluation_robustness/evaluation_robustness]] — Does retrieval hold up: eval harnesses, failure analysis, sensitivity, and when to retrieve at all. (10 papers)
- [[production_systems/production_systems]] — RAG in production: pipelines, filesystems-as-RAG, catalogs, cost frontiers, and post-RAG paradigms. (9 papers)
- [[question_indexing_query_expansion/question_indexing_query_expansion]] — Closing the question-to-index gap: doc2query, HyDE/HyPE/QuOTE, atomic questions, and query expansion. (9 papers)
- [[retrieval_models/retrieval_models]] — The retriever itself: late interaction, direct-corpus search, theory of embeddings, and structured retrieval. (9 papers)

See also: [[../graph_rag/graph_rag|GraphRAG]] — graph-based RAG has its own category, including the curated top-10 materials collection.

- [[DensePassageRetrievalForOpenDomainQuestionAnswering/summary]] — Learned dense passage retrieval finds answer passages far better than word matching, lifting open-domain QA accuracy across benchmarks.
- [[ColBERTv2/summary]] — Late-interaction retrieval improved with distilled hard-negative training and residual compression, cutting index size greatly while keeping strong in-domain and zero-shot accuracy.
- [[SpladeV2SparseLexicalAndExpansionModelForInformationRetrieval/summary]] — Learned sparse retrieval that weights and expands query and document terms, adding max pooling, a document-only variant, and reranker distillation for fast accurate first-stage search.
- [[OptimalRandomizedQuadratureForWeighted/summary]] — Randomized quadrature beats fixed-point rules for weighted smooth functions on the ball, except in one borderline case where randomness adds nothing.
- [[Query2docQueryExpansionWithLargeLanguageModels/summary]] — LLM writes a short answer passage appended to the query, adding useful terms that bridge vocabulary mismatch and boost both BM25 and dense retrieval.
- [[AuctusADatasetSearchEngineForDataDiscoveryAndAugmentation/summary]] — Auctus searches inside dataset tables, not just descriptions, supporting keyword, spatial, and temporal queries plus joinable and unionable table discovery.
- [[OnEdgeGirthRegularGraphsLowerBoundsAndNewFamilies/summary]] — Studies networks where every link lies in same number of shortest loops, giving size limits and new examples from finite geometry.
- [[ShoppingQueriesDatasetALargeScaleEsciBenchmarkForImprovingProductSearch/summary]] — Large multilingual dataset of real shopping queries with ESCI relevance labels, focused on hard cases, plus three ranking and classification benchmarks.
- [[SemanticsAwareDatasetDiscoveryFromDataLakesWithContextualizedColumnBasedRepresentationLearning/summary]] — Learns column meanings from table context without labels to find combinable tables, beating prior methods in accuracy and speed at tens-of-millions scale.

## Research

- [[QuestionIndexingEmbeddingAlignmentTagMatching/index|2026-10-17]] — question-to-question indexing, retriever-side alignment, and tag/schema matching for RAG.

## Tutorials

- [[tutorials/rag/index|rag]] — RAG from zero, hands-on: open-source frameworks (LangChain/LangGraph, LlamaIndex, Haystack, DSPy), systems (LightRAG, RAGFlow, Open WebUI), vector stores and rerankers compared on one corpus and one scoreboard; chunking/hybrid/reranking/query-rewriting tricks measured; evaluation with a local judge and RAGAS; production checklist.

## Articles

- [[../../media/2026-10-17-rag/index|2026-10-17 — Why does your RAG answer wrong, and which fix pays first?]] — long-form article built on the rag tutorial's scoreboard and the papers above: chunking, question-to-chunk matching, metrics, evals, optimisation order, when RAG does not work, RAG over tags (OpenMetadata), production guards.
- [[../../media/2026-10-17-rag/research/question_chunk_matching|2026-10-17 — Matching the question to the indexed unit]] — research note beside the article: index generated questions instead of chunks (doc2query, Doc2Query--, atomic questions, QuOTE, HyPE), retrieval over tag sets (TARGET, TACO, PIPER), keeping a generated index fresh, tag filters for scoped queries (ACORN, prefix-fusion metadata), with an OpenMetadata recipe and a proposed experiment.
- [[../../media/2026-12-04-dec-priority-papers/index|December 2026 priority papers (2026-12-04)]] — 21 papers on self-improving memory, agentic RAG, lighter harnesses and cheaper training, each with its distilled wiki summary.
- [[../../media/2026-12-10-dec-priority-papers/index|December 2026 priority papers (2026-12-10)]] — 24 papers on harness cost, recursive self-improvement, multi-agent honesty, science evals, agentic RAG and training, each with its distilled wiki summary.

- [[../../media/2026-12-14-short-query-clouds/index|2026-12-14 — Short query, big cloud]] — matching 1–2 words against a tag cloud to find the right data product: six approaches (asymmetric, MaxSim, learned sparse, multi-field, dataset discovery, LLM expansion) with use-cases, strengths/weaknesses, and an ordered recipe for the marketplace search pipeline.
- [[../../media/2026-12-17-dec-priority-papers/index|December 2026 priority papers (2026-12-17)]] — 22 papers on fixed-quality search, agents building systems, memory control, multi-agent worlds, latent-context harnesses, evaluation under scrutiny and new models, each with its distilled wiki summary and a diagram where applicable.
