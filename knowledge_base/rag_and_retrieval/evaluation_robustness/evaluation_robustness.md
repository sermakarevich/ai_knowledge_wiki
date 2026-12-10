# Evaluation and Robustness

Part of [[../rag_and_retrieval|rag_and_retrieval]] — Does retrieval hold up: eval harnesses, failure analysis, sensitivity, and when to retrieve at all.

## Papers

- [[ARealityCheckOnContextUtilisationForRetrievalAugmentedGeneration/summary]] — Real search pages often unclear; synthetic tests mislead. Authors collect real claim-evidence pairs showing half insufficient and synthetic lessons fail to transfer.
- [[ASinglePassCapturesTheGainOfDocumentAssessmentInRetrievalAugmentedGeneration/summary]] — One usefulness score per retrieved document and top-k filtering captures nearly all the gain of document assessment; repeated judging adds cost, not quality.
- [[ASystemsLevelAnalysisOfSensitivityRobustnessAndStabilityInRetrievalAugmentedGeneration/summary]] — More retrieved passages improve lookup hit rate but often worsen final answers due to context overload; evaluate lookup, packing, and generation separately.
- [[MachineLearningDrivenRAGSystemDesign/summary]] — A cheap predictive model scores hundreds of RAG configurations without running them, transfers to new topics with little extra testing; some popular advice fails to hold.
- [[RAGEvaluationTesting/summary]] — Production-ready RAG evaluation: component-wise metrics, offline/online alignment, LLM-judge calibration, regression testing, canary deployment, drift detection.
- [[RagsmithAFrameworkForFindingTheOptimalCompositionOfRetrievalAugmentedGenerationMethodsAcrossDatasets/summary]] — System automatically tries many RAG pipeline mixes and keeps the best per topic, beating simple setup across six domains.
- [[RetrievalAugmentedGenerationInTheAgenticEra/summary]] — Survey of RAG organized by pipeline stage — indexing, retrieval, generation — extended to agentic retrieval; the reference map of the field.
- [[SkillRAG/summary]] — Detects retrieval failure via hidden-state probing; routes to typed corrective skills (rewrite, decompose, focus, exit).
- [[WhenRetrievalSucceedsAndFailsRethinkingRetrievalAugmentedGenerationForLlms/summary]] — Retrieval fixes frozen models on new topics but extra documents add confusing clutter. Paper explains when lookup helps versus hurts and argues for selective triggering.
- [[WhenToRetrieveDuringReasoning/summary]] — Adaptive retrieval framework for chain-of-thought reasoning models; uncertainty detector + RL policy cuts retrieval calls ~50% while improving answer F1 by 10.1 pp.
