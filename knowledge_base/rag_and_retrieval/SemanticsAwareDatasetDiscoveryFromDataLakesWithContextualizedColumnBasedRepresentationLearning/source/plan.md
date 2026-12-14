# Wiki Plan — Semantics-aware Dataset Discovery from Data Lakes with Contextualized Column-based Representation Learning

Source: https://arxiv.org/abs/2210.01922
Type: Paper
Research dir: /Users/sergii_makarevych/ai/knowledge/research_topics/rag_and_retrieval/SemanticsAwareDatasetDiscoveryFromDataLakesWithContextualizedColumnBasedRepresentationLearning

| Chunk slug | Wiki page | Covers |
|---|---|---|
| 01-semantics-aware-dataset-discovery-from-data-lake | 01-starmie-overview-and-introduction.md | Covers paper abstract, Starmie framework claim, and table union search introduction. |
| 02-example-1-1-figure-1-shows-an | 02-motivation-example-and-challenges.md | Covers motivating union-search example (Fig. 1) and why single-column scores fail without table context. |
| 03-of-in-the-figure-and | 03-contrastive-learning-and-multi-column-encoder.md | Covers SimCLR contrastive framework, multi-column table encoder, and augmentation/preprocessing. |
| 04-example-4-1-we-show-an-example | 04-table-unionability-and-query-processing.md | Covers bipartite table-unionability score and filter-and-verification query processing (LSH/HNSW, LB/UB pruning). |
| 05-5-1-3-metrics-for-effectiveness-we-perform | 05-experiment-setup-benchmarks-and-metrics.md | Covers experiment setup: benchmarks, MAP/Precision/Recall metrics, and baselines. |
| 06-of-negative-classes | 06-effectiveness-results-and-analysis.md | Covers effectiveness results and analysis (MAP/recall gains, ablations including negatives). |
| 07-throughout-all-these-experiments-we-see | 07-efficiency-scalability-and-indexing.md | Covers efficiency and scalability results, HNSW vs LSH vs linear scan query-time gains. |
| 08-type-detection-has-traditionally-been-solved | 08-case-studies-and-generalization.md | Covers case studies beyond union search (joinable search, column clustering) and related work. |
| 09-duction-to-information-retrieval-cambridge | 09-references.md | Covers cited references and background sources. |
| 10-for-the-scalability-experiments-in-section | 10-appendix-scalability-details.md | Covers appendix scalability experiment details. |
| 11-starmie-sato-sherlock-br-1-0-1-0-1-0-br-0-9-0-9 | 11-appendix-effectiveness-figures.md | Covers appendix effectiveness figures comparing Starmie vs SATO/Sherlock. |
| 12-de-duplicate-table-t-on-column-t-j | 12-appendix-preprocessing-and-augmentation.md | Covers appendix table preprocessing and augmentation operator details. |
