# Plan — From RAG to Memory: Non-Parametric Continual Learning for Large Language Models (HippoRAG 2)

Source: https://arxiv.org/abs/2502.14802 (kind pdf, via pdftotext).
Run dir: /Users/sergii/.local/share/agentic_factory/distill/distill-graphrag-hipporag2-2026-10-17
Chunk → wiki page mapping for later workers.

| # | Chunk slug | Planned wiki page | Covers |
|---|------------|-------------------|--------|
| 1 | 01-from-rag-to-memory-non-parametric-continual | 01-overview-from-rag-to-memory.md | Paper thesis: RAG limits, sense-making vs associativity gaps, HippoRAG 2 claim and 7% gain. |
| 2 | 02-pagerank-algorithm-haveliwala-2002-and-an | 02-related-work-and-hipporag-foundations.md | Continual-learning background, structure-augmented RAG baselines, HippoRAG PPR overview. |
| 3 | 03-offline-indexing-phrase-node-passage-node | 03-offline-indexing-openie-graph.md | Offline indexing: OpenIE triples, synonym edges, phrase/passage nodes and context edges. |
| 4 | 04-representation-conversely-sparse-coding-relies-o | 04-online-retrieval-triple-filtering.md | Dense-sparse integration, query-to-triple linking, recognition-memory filtering, PPR retrieval. |
| 5 | 05-4-2-datasets-corpus-collection-we-segment | 05-datasets-and-experimental-setup.md | Benchmark setup: simple QA, multi-hop QA, NarrativeQA discourse tasks and recall/F1 metrics. |
| 6 | 06-qa-performance-table-2-presents-the | 06-qa-and-retrieval-results.md | Main QA (Table 2) and retrieval (Table 3) results: HippoRAG 2 vs NV-Embed-v2 and prior methods. |
| 7 | 07-montebello-during-the-query-to-triple-step-which | 07-ablations-and-continual-learning.md | Ablations (linking, passage nodes, filtering), reset-probability weights, continual-learning test. |
| 8 | 08-ai-meta-llama-3-model-card-2024 | 08-references-a-m.md | Bibliography slice A–M: Llama, embedding models, RAPTOR/GraphRAG/LightRAG citations. |
| 9 | 09-h-and-bethard-s-eds-proceedings | 09-references-n-z-proceedings.md | Bibliography slice N–Z: proceedings, QA datasets, continual-learning and editing works. |
| 10 | 10-tional-acm-sigir-conference-on-research-and | 10-references-sigir-and-retrieval-methods.md | Bibliography tail: SIGIR/retrieval venues, BM25/Contriever/GTR and remaining retriever refs. |
| 11 | 11-question-do-both-films-gloria-1980 | 11-appendix-worked-multihop-example.md | Appendix worked example: Gloria-films multi-hop trace through triples, filtering, and PPR. |
| 12 | 12-simple-multi-hop-nq-popqa-musique-2wiki | 12-appendix-kg-stats-and-extra-results.md | Appendix stats: per-dataset KG sizes plus extended QA/retrieval and cost breakdowns. |
| 13 | 13-g-2-comparison-methods-we-use-pytorch | 13-appendix-implementation-details.md | Appendix implementation: PyTorch setup, hyperparameters, prompts, and baseline configs. |
