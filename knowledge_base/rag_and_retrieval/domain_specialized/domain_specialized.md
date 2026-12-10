# Domain-Specialized RAG

Part of [[../rag_and_retrieval|rag_and_retrieval]] — RAG beyond generic QA: libraries, tables, vision, and domain benchmarks.

## Papers

- [[AnExtremeMultiLabelTextClassificationXmtcLibraryDatasetWhatIfWeTookUseOfPracticalAiInDigitalLibrariesSeriously/summary]] — Expert-labelled bilingual collection of 136,569 library records with 200,000+ controlled topics benchmarks tools that suggest labels supporting librarians.
- [[BERAGBayesianEnsembleRAG/summary]] — Replaces concatenative RAG with per-document Bayesian ensemble inference; posterior weights updated token-by-token eliminate lost-in-the-middle bias; BEFT fine-tuning sets new KB-VQA state-of-the-art with 4.6× faster decoding at K=50.
- [[DnbAiProjectAtSemeval2025Task5AnLlmEnsembleApproach/summary]] — Ensemble of open LLMs suggests keywords then maps them to GND subjects, ranking best with experts despite fourth automatic rank; combining models beats any single one.
- [[EvaluatingKnowledgeGenerationAndSelfRefinementStrategiesForLlmBasedColumnTypeAnnotation/summary]] — Label explanations help LLMs annotate table columns. Mistake-driven refined definitions perform best, especially with fine-tuning.
- [[LlmInstructUzh2026/summary]] — Vietnamese system narrows topic labels before LLM selection to map UN paragraphs, winning first place; limiting choices improves accuracy and reliability.
- [[RAGVisionSurvey/summary]] — Survey of RAG applied to computer vision across visual understanding, generation, and embodied AI; proposes unified taxonomy and identifies limitations (retrieval latency, modality misalignment) with future directions.
- [[Semeval2025Task5Llms4subjectsLlmBasedAutomatedSubject/summary]] — Fourteen teams built bilingual systems labeling library records with GND subjects from titles and abstracts. Combined retrieval-plus-LLM pipelines ranked best, with small efficient systems rivaling very large ones.
