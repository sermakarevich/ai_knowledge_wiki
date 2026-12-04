---
type: Research
title: rag_and_retrieval — 2026-10-17
description: How index-time question generation, retriever-side alignment, and schema-subset retrieval close the question-to-indexed-unit gap in RAG.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-17T08:41:21Z
focus: "How to improve the match between a user question and the indexed unit in retrieval-augmented generation, for an ML engineer building RAG over a small corpus and over OpenMetadata-style tag sets. Three threads: (1) indexing LLM-generated questions per chunk and matching question to question (doc2query, docTTTTTquery, Doc2Query-- filtering, QuOTE, HyPE, hypothetical questions in LangChain and LlamaIndex), with measured gains, costs and failure modes; (2) closing the question-versus-passage gap inside the retriever: asymmetric query and passage instructions, fine-tuning embedders on synthetic question-chunk pairs, late interaction such as ColBERT, learned sparse such as SPLADE, HyDE and query2doc, hybrid and reranking, with numbers; (3) retrieval when the indexed unit is not prose but a set of tags, labels or metadata fields (a table or column with its tags and description), including verbalising tags into sentences or questions, label embedding and extreme multi-label retrieval, dataset and table discovery, schema and column matching, and how to evaluate it. Prefer primary research with measured results over opinion; ignore vendor marketing and pure vector-database comparisons."
topics:
  - question-indexing
  - embedding-alignment
  - tag-and-metadata-matching
lenses:
  - tech
  - ai
sources:
  processed: 11
  in_kb: 1
  unreachable: 1
runs:
  - at: 2026-10-17
    added: 11
tags:
  - rag
  - retrieval
  - question-indexing
  - schema-linking
---

## How to work through this

- [[overview]] — start here for the TL;DR and what is established, contested, and open.
- [[digest]] — then read the combined per-source digest across all three threads.
- [[agreements]] — then read what two or more independent sources jointly establish.
- [[disagreements]] — then read where the sources contradict each other and why.
- [[open_questions]] — finish with what remains unanswered for small corpora and tag sets.

## Cross-cutting

- Precomputing hypothetical questions per chunk and matching question-to-question lifts first-stage recall over raw-chunk baselines across lexical and dense retrievers, saturating only on short high-overlap passages — see [[topics/01-question-indexing/digest|Indexing chunks by generated questions]].
- Moving generation to a one-time index build keeps query latency near the naive baseline and far below per-query LLM rewriting or heavy reranking — see [[topics/01-question-indexing/digest|Indexing chunks by generated questions]].
- Unfiltered generation is redundant and noisy, so relevance filtering, coverage-aware batching, count caps, deduplication, and dual-index fusion are what preserve gains while cutting storage and latency — see [[topics/01-question-indexing/digest|Indexing chunks by generated questions]].
- HyDE-style hypothetical documents and ColBERT-style late interaction close the same question-passage gap from the retriever side, trading per-query LLM cost against training and per-token index cost — see [[topics/02-embedding-alignment/digest|Aligning query and document embeddings]].
- When the indexed unit is a table, column, or tag set rather than prose, retrieving a small high-recall subset via multiple probes or bidirectional paths beats single-vector lookup and full-schema prompting and carries into downstream SQL accuracy — see [[topics/03-tag-and-metadata-matching/digest|Matching questions to tags, schemas and metadata]].

## Lenses

| lens | for |
|---|---|
| [[lenses/tech\|tech]] | Engineers building or running RAG and search pipelines who need to know how each matching technique works, what it costs at index and query time, and when to use it |
| [[lenses/ai\|ai]] | AI/ML practitioners and researchers who want to know the modelling ideas, the measured gains and their limits, and the open questions in question-to-chunk matching |

## Sub-topics

| sub-topic | in one sentence | sources |
|---|---|---|
| [[topics/01-question-indexing/digest\|Indexing chunks by generated questions (doc2query, HyPE, QuOTE)]] | Generating hypothetical questions at index time and matching user queries against them consistently improves retrieval over raw-chunk embeddings, provided generation covers diverse topics, is filtered for answerability, and is fused or deduplicated so expansion noise does not dilute the original signal. | 6 |
| [[topics/02-embedding-alignment/digest\|Aligning query and document embeddings (HyDE, late interaction)]] | The sources jointly establish two training-free ways to close the query-document gap: HyDE shifts alignment into generation by embedding LLM-written hypothetical documents, while ColBERT preserves fine-grained alignment at retrieval time via late interaction over separately encoded token embeddings. | 3 |
| [[topics/03-tag-and-metadata-matching/digest\|Matching questions to tags, schemas and metadata]] | Both sources show that matching a question to schema via collective or bidirectional retrieval of a small high-recall subset beats single-vector lookup and full-schema prompting, lifting downstream SQL accuracy. | 2 |

## Sources

| source | kind | folder |
|---|---|---|
| [Bridging the Question-Answer Gap in Retrieval-Augmented Generation: Hypothetical Prompt Embeddings](https://arxiv.org/abs/2607.29402) | primary-research | [[../../BridgingTheQuestionAnswerGapInRetrievalAugmentedGenerationHypotheticalPromptEmbeddings/summary]] |
| [QuOTE: Question-Oriented Text Embeddings](https://arxiv.org/abs/2502.10976) | primary-research | [[../../QuoteQuestionOrientedTextEmbeddings/summary]] |
| [Doc2Query--: When Less is More](https://arxiv.org/abs/2301.03266) | primary-research | [[../../Doc2QueryWhenLessIsMore/summary]] |
| [docTTTTTquery document expansion model](https://github.com/castorini/docTTTTTquery) | primary-research | [[../../DocTTTTTquery/summary]] |
| [HyDE: Precise Zero-Shot Dense Retrieval without Relevance Labels](https://github.com/texttron/hyde) | primary-research | [[../../TexttronHyde/summary]] |
| [CRUSH4SQL: Collective Retrieval Using Schema Hallucination For Text2SQL](https://arxiv.org/abs/2311.01173) | primary-research | [[../../Crush4sqlCollectiveRetrievalUsingSchemaHallucinationForText2sql/summary]] |
| [Question-Based Retrieval using Atomic Units for Enterprise RAG](https://arxiv.org/abs/2405.12363) | primary-research | [[../../QuestionBasedRetrievalUsingAtomicUnitsForEnterpriseRag/summary]] |
| [Precise Zero-Shot Dense Retrieval without Relevance Labels](https://arxiv.org/abs/2212.10496) | primary-research | [[../../PreciseZeroShotDenseRetrievalWithoutRelevanceLabels/summary]] |
| [Rethinking Schema Linking: A Context-Aware Bidirectional Retrieval Approach for Text-to-SQL](https://arxiv.org/abs/2510.14296) | primary-research | [[../../RethinkingSchemaLinkingAContextAwareBidirectionalRetrievalApproachForTextToSql/summary]] |
| [Doc2Query++: Topic-Coverage based Document Expansion and its Application to Dense Retrieval via Dual-Index Fusion](https://arxiv.org/abs/2510.09557) | primary-research | [[../../Doc2QueryTopicCoverageBasedDocumentExpansionAndItsApplicationToDenseRetrievalViaDualIndexFusion/summary]] |
| [ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction over BERT](https://arxiv.org/abs/2004.12832) | primary-research | [[../../ColbertEfficientAndEffectivePassageSearchViaContextualizedLateInteractionOverBert/summary]] |
| [Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval) | article | [[knowledge/research_topics/skills_and_context_engineering/ContextualRetrieval/summary]] |
