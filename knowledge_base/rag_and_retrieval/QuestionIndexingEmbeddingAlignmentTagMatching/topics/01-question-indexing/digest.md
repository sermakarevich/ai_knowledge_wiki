> [[../../index|Research]] | [[../../overview|Overview]] | [[../../digest|Digest]]

# Indexing chunks by generated questions (doc2query, HyPE, QuOTE)

**In one sentence:** Generating hypothetical questions at index time and matching user queries against them consistently improves retrieval over raw-chunk embeddings, provided generation covers diverse topics, is filtered for answerability, and is fused or deduplicated so expansion noise does not dilute the original signal.

## Key points
- Shifting hypothetical-content generation from query time to index time turns retrieval into question-to-question matching with no per-query LLM cost, yielding up to 42pp context-precision and 45pp claim-recall gains over Naive RAG and HyDE in HyPE's six-dataset evaluation ([[../../../../BridgingTheQuestionAnswerGapInRetrievalAugmentedGenerationHypotheticalPromptEmbeddings/summary|HyPE]]).
- Embedding each question together with its chunk and over-retrieving top-k × M candidates followed by deduplication to distinct chunks raises SQuAD C@1 from 67.11% to 77.58% and MultiHop-RAG Full/Partial Match substantially, with gains plateauing beyond 10–15 questions per chunk ([[../../../../QuoteQuestionOrientedTextEmbeddings/summary|QuOTE]]).
- Classic lexical document expansion by appending T5-predicted queries lifts MS MARCO first-stage BM25 from 18.6 to 27.2 MRR@10 at 64ms versus 3500ms for BM25+BERT, keeping neural inference at index time ([[../../../../DocTTTTTquery/summary|docTTTTTquery]]).
- Unfiltered generators hallucinate unanswerable queries that bloat the index, while relevance-model filtering keeping only the top 30% raises RR@10 by 16% and cuts index size 33% and mean latency 23% ([[../../../../Doc2QueryWhenLessIsMore/summary|Doc2Query--]]).
- Coverage-aware generation that infers per-document latent topics with BERTopic, fuses topic-level and KeyBERT document-level keywords, and generates queries in batches of three beats dominant-theme repetition, so 30 coverage-aware queries beat 100 naive Doc2Query queries on FiQA-2018 ([[../../../../Doc2QueryTopicCoverageBasedDocumentExpansionAndItsApplicationToDenseRetrievalViaDualIndexFusion/summary|Doc2Query++]]).
- Finer granularity helps enterprise QA: splitting chunks into sentence or LLM-generated atomic facts and matching against up to 15 synthetic questions per atom reaches 76.3% R@1 on SQuAD and ~53.8% R@1 on fictional BiPaR versus a 33.7% chunk baseline ([[../../../../QuestionBasedRetrievalUsingAtomicUnitsForEnterpriseRag/summary|Atomic-Q]]).
- Expansion must be isolated for strong encoders: naive appending injects semantic noise into dense embeddings, while Dual-Index Fusion with S(d) = (1−α)St(d) + αSq(d) and max-pooled query scores restores dense gains, and more than half of atomic questions can be pruned with no recall loss ([[../../../../Doc2QueryTopicCoverageBasedDocumentExpansionAndItsApplicationToDenseRetrievalViaDualIndexFusion/summary|Doc2Query++]], [[../../../../QuestionBasedRetrievalUsingAtomicUnitsForEnterpriseRag/summary|Atomic-Q]], [[../../../../QuoteQuestionOrientedTextEmbeddings/summary|QuOTE]]).

---
## What the sources agree on
Question wording aligns better with user queries than expository chunk text, so precomputing questions per chunk and searching in question space improves first-stage recall across lexical BM25 and dense retrievers. All sources move expensive LLM generation to a one-time index build to keep query latency near the naive baseline and far below per-query HyDE rewriting. All also find that naive generation is redundant and noisy: without filtering, coverage control, deduplication, or separate-score fusion, extra questions inflate storage and dilute the original signal.

## Where they differ
Lexical-line sources append questions to document text for BM25 and optimise filtering thresholds and counts, while dense-line sources avoid appending and instead index question embeddings separately with deduplication or Dual-Index Fusion. HyPE indexes pure question vectors, QuOTE indexes question-plus-chunk concatenations, atomic-question work indexes questions per atom rather than per chunk, and Doc2Query++ generates topic-conditioned multi-query batches rather than independent samples. Reported sweet spots differ accordingly: ~40 kept of 80 for BM25, 10–15 per chunk for QuOTE, 30 coverage-aware per document for Doc2Query++, and up to 15 per atom with 50–80% prunable for atomic indexes.

## Evidence quality
Strongest evidence is controlled retrieval ablations: HyPE reports Wilcoxon/Holm tests over six datasets with distance-metric invariance; Doc2Query-- reports significant Dev/Dev2 gains with index-size, latency, and equal-GPU-budget comparisons; QuOTE reports cross-model, cross-prompt, latency, and cheap-generator comparisons; Doc2Query++ reports five BEIR subsets with sparse and dense paradigms plus keyword, topic, quantity, and fusion-weight ablations. Weaknesses are short-passage saturation where HyPE, Naive, and HyDE converge on MS MARCO, non-significant DL 2019/2020 gains for Doc2Query--, mixed MultiHop-RAG dense-model results for QuOTE, HyDE failure on fictional BiPaR, and small-scale SQuAD/BiPaR scope with closed single-atom query assumptions for atomic-question work.

## Sources in this sub-topic
| source | kind | what it contributes |
|---|---|---|
| [[../../../../BridgingTheQuestionAnswerGapInRetrievalAugmentedGenerationHypotheticalPromptEmbeddings/summary\|HyPE]] | paper | Offline multi-question per chunk index for question-question ANN search with no query-time LLM calls |
| [[../../../../QuoteQuestionOrientedTextEmbeddings/summary\|QuOTE]] | paper | Question-plus-chunk index with over-retrieve-and-deduplicate path and question-count and prompt analysis |
| [[../../../../Doc2QueryWhenLessIsMore/summary\|Doc2Query--]] | paper | Relevance-model filtering of generated queries showing less expansion is more effective and cheaper |
| [[../../../../DocTTTTTquery/summary\|docTTTTTquery]] | repo | T5 doc2query implementation appending predicted queries for BM25 first-stage retrieval |
| src-05 | skipped | the entry did not pass verification: verify: wiki page 04-acknowledgments-angela-fan-mike-lewis-and.md looks like site chrome (acknowledgment) |
| [[../../../../QuestionBasedRetrievalUsingAtomicUnitsForEnterpriseRag/summary\|Atomic-Q]] | paper | Atomic chunk partitioning plus synthetic atomic-question index with diversity-based storage reduction |
| [[../../../../Doc2QueryTopicCoverageBasedDocumentExpansionAndItsApplicationToDenseRetrievalViaDualIndexFusion/summary\|Doc2Query++]] | paper | Topic-coverage batched generation with hybrid keywords and Dual-Index Fusion for sparse and dense retrieval |
