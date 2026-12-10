# Question Indexing and Query Expansion

Part of [[../rag_and_retrieval|rag_and_retrieval]] — Closing the question-to-index gap: doc2query, HyDE/HyPE/QuOTE, atomic questions, and query expansion.

## Papers

- [[BridgingTheQuestionAnswerGapInRetrievalAugmentedGenerationHypotheticalPromptEmbeddings/summary]] — Pre-generating hypothetical questions per document offline and matching user queries to those questions improves retrieval precision without slowing search.
- [[Doc2QueryTopicCoverageBasedDocumentExpansionAndItsApplicationToDenseRetrievalViaDualIndexFusion/summary]] — Generates topic-covering questions per document from discovered themes and keywords, fusing separate text and query scores for dense retrieval.
- [[Doc2QueryWhenLessIsMore/summary]] — Filtering out poorly fitting generated questions improves search results while cutting storage and latency.
- [[DocTTTTTquery/summary]] — T5 generates likely queries per document and appends them before BM25 indexing, lifting MRR@10 to 27.2 at near-BM25 latency.
- [[PreciseZeroShotDenseRetrievalWithoutRelevanceLabels/summary]] — Generates a hypothetical answer with an instruction-following LLM, then retrieves real documents matching its embedding — zero-shot retrieval without relevance labels.
- [[QuestionBasedRetrievalUsingAtomicUnitsForEnterpriseRag/summary]] — Split chunks into atomic facts, pre-generate matching questions per fact, and retrieve via question similarity for higher recall.
- [[QuoteQuestionOrientedTextEmbeddings/summary]] — Pre-generate likely questions per chunk and match queries to those questions, improving retrieval accuracy while keeping search fast.
- [[TexttronHyde/summary]] — Generate hypothetical documents with LLM, average their Contriever embeddings with query for zero-shot dense retrieval without relevance labels.

- [[DocumentExpansionByQueryPrediction/summary]] — Trains a transformer to predict queries per document and appends sampled queries before indexing, reaching strong results on TREC CAR with reranking.
