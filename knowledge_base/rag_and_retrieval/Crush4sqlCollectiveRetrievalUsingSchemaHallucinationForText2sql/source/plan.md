# Plan — CRUSH4SQL: Collective Retrieval Using Schema Hallucination For Text2SQL

Source: https://arxiv.org/abs/2311.01173 (kind pdf → Paper)
Research dir: /Users/sergii/.ai/knowledge/research_topics/rag_and_retrieval/Crush4sqlCollectiveRetrievalUsingSchemaHallucinationForText2sql

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-crush4sql-collective-retrieval-using-schema-hall | 01-crush4sql-overview.md | Covers paper overview: collective retrieval via schema hallucination for Text2SQL. |
| 02-arxiv-2311-01173v1-cs-cl-2-nov-2023-text | 02-motivation-and-problem-setting.md | Covers motivation and problem setting: large-schema subsetting and notation. |
| 03-hallucinate-the-minimal-schema-of-a | 03-schema-hallucination-prompting.md | Covers LLM step that hallucinates a minimal schema to answer the question. |
| 04-1-the-size-of-d-is | 04-collective-retrieval-objective.md | Covers candidate retrieval and the collective subset-selection objective. |
| 05-5-experiments-question-in-the-test | 05-experiments-and-benchmarks.md | Covers experiments: SpiderUnion/BirdUnion/SocialDB benchmarks and recall results. |
| 06-sql-using-the-schema-subset-selected | 06-text2sql-generation-accuracy.md | Covers downstream Text-to-SQL accuracy (EM/EX) on retrieved schema subsets. |
| 07-the-low-standard-deviation-across-recall | 07-robustness-and-ablations.md | Covers robustness and ablations: prompt types, shot counts, order variations. |
| 08-b-prompts-for-socialdb-and-birdunion | 08-appendix-prompts-socialdb-birdunion.md | Covers appendix prompts for the SocialDB and BirdUnion datasets. |
