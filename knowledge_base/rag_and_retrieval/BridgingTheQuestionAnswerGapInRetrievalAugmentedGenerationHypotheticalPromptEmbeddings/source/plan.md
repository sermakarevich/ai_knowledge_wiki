# Wiki plan — Bridging the Question-Answer Gap in Retrieval-Augmented Generation: Hypothetical Prompt Embeddings

Source: https://arxiv.org/abs/2607.29402
Entry: `BridgingTheQuestionAnswerGapInRetrievalAugmentedGenerationHypotheticalPromptEmbeddings` (Paper)

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-vake-et-al-bridging-the-question-answer | 01-paper-header-abstract-and-introduction.md | Paper header, abstract (HyPE claim: +42pp precision, +45pp recall) and RAG question-answer gap motivation |
| 02-dings-hype-a-new-approach-that | 02-hype-concept-and-contributions.md | HyPE concept (index-time hypothetical questions, question-question matching) and paper contributions |
| 03-how-does-retrieval-augmented-generation | 03-hype-framework-illustration.md | HyPE framework illustration (Figure 1: per-chunk hypothetical questions and their embeddings) |
| 04-ditioning-the-llm-on-that-knowledge | 04-methodology-indexing-and-retrieval.md | Methodology: offline indexing and online retrieval algorithms, related work (Doc2Query, HyDE, reranking) |
| 05-pipelines-for-consistency-in-our-experiments | 05-experiment-setup-datasets-and-metrics.md | Experiment setup: Naive vs HyDE vs HyPE pipelines, six datasets, chunking, RAGChecker metrics |
| 06-retriever-context-precision-naive-80-hyde | 06-retrieval-results-precision-and-recall.md | Retrieval results: context precision and claim recall across k = 1, 3, 5, 10 (Figures 4-5) |
| 07-naive-54-1-euclidean-53-6-cosine-method | 07-generator-metrics-and-distance-comparison.md | Generator metrics (faithfulness, hallucination, noise sensitivity) and cosine vs Euclidean comparison |
| 08-naive-hyde-hype-figure-8-bar | 08-overall-f1-scores-and-results-table.md | Results table and overall retriever/generator F1 comparison (Figure 8) across datasets |
| 09-context-windows-as-language-models-evolve | 09-discussion-conclusion-and-future-work.md | Discussion, conclusion, limitations and future work (prompt scoring, domain-specific generation) |
