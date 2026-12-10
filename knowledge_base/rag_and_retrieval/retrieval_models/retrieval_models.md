# Retrieval Models

Part of [[../rag_and_retrieval|rag_and_retrieval]] — The retriever itself: late interaction, direct-corpus search, theory of embeddings, and structured retrieval.

## Papers

- [[BenchmarkingRetrievalStrategiesForBiomedicalRag/summary]] — Compared five retrieval methods for biomedical QA on 250 questions; joint question-paper reranking was most precise, and any retrieval beat memory-only answering.
- [[BeyondSemanticSimilarityRethinkingRetrievalForAgenticSearchViaDirectCorpusInteraction/summary]] — Agentic search via direct grep/read over raw corpus beats top-k retrieval pipelines, improving accuracy on hard questions while lowering cost.
- [[ColbertEfficientAndEffectivePassageSearchViaContextualizedLateInteractionOverBert/summary]] — Separate query and passage encoding with fast late-interaction scoring matches BERT accuracy at much lower latency, enabling direct full-collection search.
- [[Crush4sqlCollectiveRetrievalUsingSchemaHallucinationForText2sql/summary]] — LLM first guesses a minimal schema for the question, then maps guesses to real tables covering all question parts for accurate Text-to-SQL.
- [[GraphER/summary]] — Graph-based RAG reranking via structural, conceptual, and contextual proximity edges; GCS improved Perfect Recall@10 in all 18 tested configs at ~0.5s latency, no persistent KG required.
- [[IsGrepAllYouNeed/summary]] — Agent harness (how results are returned, how the model is prompted) matters more than grep vs. semantic search; the gap between the two closes from 86.2/62.9 to 76.7/75.0 once the harness is strong.
- [[OnTheoreticalLimitationsOfEmbeddingBasedRetrieval/summary]] — Proves single-vector embeddings have fundamental sign-rank capacity limits; introduces LIMIT benchmark (50k docs, dense qrel) where BM25 scores 93.6% but top dense retrievers collapse below 20% recall@100.
- [[RethinkingSchemaLinkingAContextAwareBidirectionalRetrievalApproachForTextToSql/summary]] — Bidirectional schema linking enriches the question then retrieves tables-to-columns and columns-to-tables, keeping needed schema while cutting clutter for better Text-to-SQL.
- [[UltRAG/summary]] — ULTRAG pairs an LLM query generator with a neural graph executor for zero-shot KG-RAG, achieving SOTA on KGQA benchmarks with 19–167x lower latency and scaling to Wikidata (116M entities).
