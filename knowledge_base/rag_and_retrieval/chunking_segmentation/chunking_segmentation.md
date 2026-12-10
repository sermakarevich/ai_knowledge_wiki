# Chunking and Segmentation

Part of [[../rag_and_retrieval|rag_and_retrieval]] — Splitting documents right: chunking strategies, hierarchical and question-aware segmentation, plus the Clio how-to supplement.

## Papers

- [[ChopRagMultiDoc/summary]] — CHOP prefixes each chunk with (Category, Nouns, Model) signature; Top-1 Hit Rate 81%→91%.
- [[ChunkingMethodsOnRetrievalAugmentedGeneration/summary]] — Simple fixed-size splitting matches slower complex chunkers on RAG retrieval, while heavy methods often fail or take hours. Prefer fast, robust chunking.
- [[ClioApproachForDocumentSegmentation/summary]] — Practical pipeline: split→embed→cluster→hierarchy→visualize for large-scale document segmentation.
- [[ContextualRagImplementation/summary]] — Open-source implementation of Contextual Retrieval with Qwen3.5, BM25S, RRF, and reranking.
- [[ContextualRetrieval/summary]] — Prepending LLM-generated 50-100 token context to chunks; retrieval failure rate reduced 67%.
- [[EvaluatingChunkingStrategiesForRetrievalAugmentedGenerationOnAcademicTexts/summary]] — Compared three ways to split long theses for RAG; complex meaning-based grouping gave no consistent gain over simpler fixed or structural splits.
- [[HiChunkEvaluatingAndEnhancingRetrievalAugmentedGenerationWithHierarchicalChunking/summary]] — New evidence-dense benchmark and section-aware hierarchical chunker preserve document structure for better RAG recall and answers.
- [[QChunkerLearningQuestionAwareTextChunkingForDomainRagViaMultiAgentDebate/summary]] / [[QChunker/summary]] — 4-agent debate framework for RAG chunking; distilled 3B models beat 14B baselines.
- [[UnsupervisedTextSegmentationViaKernelChangePointDetectionOnSentenceEmbeddings/summary]] — Training-free text segmentation via kernel change-point detection; matches supervised methods.
- [[clio-guide]] — Implementation guide files (preprocessing, embedding, clustering) for a CLIO-style segmentation pipeline.

- [[QChunker/summary]] — Distills multi-agent debate into small chunkers producing self-contained chunks, outperforming far larger baselines with strong evaluator correlation.
