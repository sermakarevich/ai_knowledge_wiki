# RAG & Retrieval

Retrieval-augmented generation, chunking strategies, document segmentation, knowledge catalogs, and post-RAG paradigms (filesystems, analytical search, skill compilation).

## Papers

- [[AAFLOWScalableAgenticWorkflows/summary]] — Distributed runtime models RAG pipelines as five composable operators over a zero-copy Arrow/Cylon data plane, hitting 4.64x ingestion and 1.88x end-to-end speedup over Dask/LangChain baselines.
- [[ASinglePassCapturesTheGainOfDocumentAssessmentInRetrievalAugmentedGeneration/summary]] — One usefulness score per retrieved document and top-k filtering captures nearly all the gain of document assessment; repeated judging adds cost, not quality.
- [[MachineLearningDrivenRAGSystemDesign/summary]] — A cheap predictive model scores hundreds of RAG configurations without running them, transfers to new topics with little extra testing; some popular advice fails to hold.
- [[MoshiRag/summary]] — Async front-end/back-end RAG grounds full-duplex Moshi speech model without interrupting audio.
- [[RetrievalAugmentedGenerationInTheAgenticEra/summary]] — Survey of RAG organized by pipeline stage — indexing, retrieval, generation — extended to agentic retrieval; the reference map of the field.
- [[Semeval2025Task5Llms4subjectsLlmBasedAutomatedSubject/summary]] — Fourteen teams built bilingual systems labeling library records with GND subjects from titles and abstracts. Combined retrieval-plus-LLM pipelines ranked best, with small efficient systems rivaling very large ones.
- [[EvaluatingChunkingStrategiesForRetrievalAugmentedGenerationOnAcademicTexts/summary]] — Compared three ways to split long theses for RAG; complex meaning-based grouping gave no consistent gain over simpler fixed or structural splits.
- [[BeyondSemanticSimilarityRethinkingRetrievalForAgenticSearchViaDirectCorpusInteraction/summary]] — Agentic search via direct grep/read over raw corpus beats top-k retrieval pipelines, improving accuracy on hard questions while lowering cost.
- [[HiChunkEvaluatingAndEnhancingRetrievalAugmentedGenerationWithHierarchicalChunking/summary]] — New evidence-dense benchmark and section-aware hierarchical chunker preserve document structure for better RAG recall and answers.
- [[ARealityCheckOnContextUtilisationForRetrievalAugmentedGeneration/summary]] — Real search pages often unclear; synthetic tests mislead. Authors collect real claim-evidence pairs showing half insufficient and synthetic lessons fail to transfer.
- [[WhenRetrievalSucceedsAndFailsRethinkingRetrievalAugmentedGenerationForLlms/summary]] — Retrieval fixes frozen models on new topics but extra documents add confusing clutter. Paper explains when lookup helps versus hurts and argues for selective triggering.
- [[EvaluatingKnowledgeGenerationAndSelfRefinementStrategiesForLlmBasedColumnTypeAnnotation/summary]] — Label explanations help LLMs annotate table columns. Mistake-driven refined definitions perform best, especially with fine-tuning.
- [[LlmInstructUzh2026/summary]] — Vietnamese system narrows topic labels before LLM selection to map UN paragraphs, winning first place; limiting choices improves accuracy and reliability.
- [[ASystemsLevelAnalysisOfSensitivityRobustnessAndStabilityInRetrievalAugmentedGeneration/summary]] — More retrieved passages improve lookup hit rate but often worsen final answers due to context overload; evaluate lookup, packing, and generation separately.
- [[ChunkingMethodsOnRetrievalAugmentedGeneration/summary]] — Simple fixed-size splitting matches slower complex chunkers on RAG retrieval, while heavy methods often fail or take hours. Prefer fast, robust chunking.
- [[RagsmithAFrameworkForFindingTheOptimalCompositionOfRetrievalAugmentedGenerationMethodsAcrossDatasets/summary]] — System automatically tries many RAG pipeline mixes and keeps the best per topic, beating simple setup across six domains.
- [[BenchmarkingRetrievalStrategiesForBiomedicalRag/summary]] — Compared five retrieval methods for biomedical QA on 250 questions; joint question-paper reranking was most precise, and any retrieval beat memory-only answering.
- [[DnbAiProjectAtSemeval2025Task5AnLlmEnsembleApproach/summary]] — Ensemble of open LLMs suggests keywords then maps them to GND subjects, ranking best with experts despite fourth automatic rank; combining models beats any single one.

- [[AnExtremeMultiLabelTextClassificationXmtcLibraryDatasetWhatIfWeTookUseOfPracticalAiInDigitalLibrariesSeriously/summary]] — Expert-labelled bilingual collection of 136,569 library records with 200,000+ controlled topics benchmarks tools that suggest labels supporting librarians.
- [[IsGrepAllYouNeed/summary]] — Agent harness (how results are returned, how the model is prompted) matters more than grep vs. semantic search; the gap between the two closes from 86.2/62.9 to 76.7/75.0 once the harness is strong.
- [[EfficiencyFrontier/summary]] — Decision framework for full context vs. retrieval vs. memory compression by cost-quality trade-off and reuse count; the right choice flips by situation and can cut cost 25–50% at equal quality.
- [[HaystackIntro/summary]] — Haystack documentation intro: components snapped into pipelines (read, search, generate) plus tool-calling agents.
- [[Doc2QueryWhenLessIsMore/summary]] — Filtering out poorly fitting generated questions improves search results while cutting storage and latency.
- [[BridgingTheQuestionAnswerGapInRetrievalAugmentedGenerationHypotheticalPromptEmbeddings/summary]] — Pre-generating hypothetical questions per document offline and matching user queries to those questions improves retrieval precision without slowing search.
- [[QuoteQuestionOrientedTextEmbeddings/summary]] — Pre-generate likely questions per chunk and match queries to those questions, improving retrieval accuracy while keeping search fast.
- [[TexttronHyde/summary]] — Generate hypothetical documents with LLM, average their Contriever embeddings with query for zero-shot dense retrieval without relevance labels.
- [[DocTTTTTquery/summary]] — T5 generates likely queries per document and appends them before BM25 indexing, lifting MRR@10 to 27.2 at near-BM25 latency.
- [[Crush4sqlCollectiveRetrievalUsingSchemaHallucinationForText2sql/summary]] — LLM first guesses a minimal schema for the question, then maps guesses to real tables covering all question parts for accurate Text-to-SQL.
- [[PreciseZeroShotDenseRetrievalWithoutRelevanceLabels/summary]] — Generates a hypothetical answer with an instruction-following LLM, then retrieves real documents matching its embedding — zero-shot retrieval without relevance labels.
- [[QuestionBasedRetrievalUsingAtomicUnitsForEnterpriseRag/summary]] — Split chunks into atomic facts, pre-generate matching questions per fact, and retrieve via question similarity for higher recall.
- [[RethinkingSchemaLinkingAContextAwareBidirectionalRetrievalApproachForTextToSql/summary]] — Bidirectional schema linking enriches the question then retrieves tables-to-columns and columns-to-tables, keeping needed schema while cutting clutter for better Text-to-SQL.
- [[ColbertEfficientAndEffectivePassageSearchViaContextualizedLateInteractionOverBert/summary]] — Separate query and passage encoding with fast late-interaction scoring matches BERT accuracy at much lower latency, enabling direct full-collection search.
- [[Doc2QueryTopicCoverageBasedDocumentExpansionAndItsApplicationToDenseRetrievalViaDualIndexFusion/summary]] — Generates topic-covering questions per document from discovered themes and keywords, fusing separate text and query scores for dense retrieval.

See also: [[../graph_rag/graph_rag|GraphRAG]] — graph-based RAG has its own category, including the curated top-10 materials collection.

## Research

- [[research/2026-10-17/index|2026-10-17]] — question-to-question indexing, retriever-side alignment, and tag/schema matching for RAG.

## Tutorials

- [[tutorials/rag/index|rag]] — RAG from zero, hands-on: open-source frameworks (LangChain/LangGraph, LlamaIndex, Haystack, DSPy), systems (LightRAG, RAGFlow, Open WebUI), vector stores and rerankers compared on one corpus and one scoreboard; chunking/hybrid/reranking/query-rewriting tricks measured; evaluation with a local judge and RAGAS; production checklist.

## Articles

- [[../../media/2026-10-17-rag/index|2026-10-17 — Why does your RAG answer wrong, and which fix pays first?]] — long-form article built on the rag tutorial's scoreboard and the papers above: chunking, question-to-chunk matching, metrics, evals, optimisation order, when RAG does not work, RAG over tags (OpenMetadata), production guards.
- [[../../media/2026-10-17-rag/research/question_chunk_matching|2026-10-17 — Matching the question to the indexed unit]] — research note beside the article: index generated questions instead of chunks (doc2query, Doc2Query--, atomic questions, QuOTE, HyPE), retrieval over tag sets (TARGET, TACO, PIPER), keeping a generated index fresh, tag filters for scoped queries (ACORN, prefix-fusion metadata), with an OpenMetadata recipe and a proposed experiment.
- [[../../media/2026-12-04-dec-priority-papers/index|December 2026 priority papers (2026-12-04)]] — 21 papers on self-improving memory, agentic RAG, lighter harnesses and cheaper training, each with its distilled wiki summary.
