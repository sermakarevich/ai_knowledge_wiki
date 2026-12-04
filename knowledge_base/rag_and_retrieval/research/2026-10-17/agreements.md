# Agreements — rag_and_retrieval (2026-10-17)

Scope: only claims supported by two or more independent sources among the digests in `topics/*/digest.md` and their linked `summary.md` files. Source links below are relative to this file.

## Precomputing hypothetical questions per chunk and matching question-to-question improves first-stage recall over raw-chunk / raw-document baselines

Backed by:

- [[../../BridgingTheQuestionAnswerGapInRetrievalAugmentedGenerationHypotheticalPromptEmbeddings/summary|HyPE]]
- [[../../QuoteQuestionOrientedTextEmbeddings/summary|QuOTE]]
- [[../../QuestionBasedRetrievalUsingAtomicUnitsForEnterpriseRag/summary|Atomic-Q]]
- [[../../Doc2QueryTopicCoverageBasedDocumentExpansionAndItsApplicationToDenseRetrievalViaDualIndexFusion/summary|Doc2Query++]]
- [[../../DocTTTTTquery/summary|docTTTTTquery]]
- [[../../Doc2QueryWhenLessIsMore/summary|Doc2Query--]]

Joint strength: strongest. Six independent groups (four dense-question-index papers, two lexical-expansion paper/repo), all with controlled before/after retrieval ablations on named benchmarks. They did not measure the same metric, but all measured first-stage retrieval against an unexpanded baseline: HyPE reports ~+20pp mean context precision and ~+16pp mean claim recall over Naive RAG across six datasets with up to +42pp precision / +45pp recall; QuOTE reports SQuAD C@1 67.11% → 77.58% and MultiHop-RAG Full/Partial Match gains; Atomic-Q reports SQuAD R@1 65.5% → 76.3% and BiPaR 33.7% → ~53.8% R@1; Doc2Query++ reports FiQA-2018 nDCG@10 0.2789 → 0.2972 and leads on five BEIR subsets in both BM25 and Contriever modes; docTTTTTquery reports MS MARCO BM25 MRR@10 18.6 → 27.2; Doc2Query-- reports Dev RR@10 0.279 → 0.323 after filtering. Settings span SQuAD/NQ/MultiHop-RAG, MS MARCO passages, and five BEIR subsets with BM25, Contriever, bge-m3, mpnet and e5 embedders.

Holds under condition: in controlled retrieval tasks where indexed units are longer than short answer-centric passages and query wording diverges from expository text. It saturates or disappears on short-passage collections with high lexical overlap (MS MARCO outlier where HyPE, Naive and HyDE converge) and on article-level Title Accuracy where paragraph-level gains concentrate.

## Shifting hypothetical generation to index time keeps query latency near the naive baseline and far below query-time LLM inference or heavy reranking

Backed by:

- [[../../BridgingTheQuestionAnswerGapInRetrievalAugmentedGenerationHypotheticalPromptEmbeddings/summary|HyPE]]
- [[../../QuoteQuestionOrientedTextEmbeddings/summary|QuOTE]]
- [[../../DocTTTTTquery/summary|docTTTTTquery]]
- [[../../QuestionBasedRetrievalUsingAtomicUnitsForEnterpriseRag/summary|Atomic-Q]]

Joint strength: strong. One paper framing plus three independent implementations with latency numbers, all measuring query-time cost after a one-time index build. HyPE design requires n LLM calls once per chunk with zero per-query LLM calls and reports distance-metric invariance (Euclidean vs cosine ~0.1–0.5pp). QuOTE reports total/query cost ~130.56s / 141.46ms per query at 90.03% C@1 vs HyDE at 1176.20s / 1274.32ms at 76.60% C@1 on the same SQuAD subset, with index build ~170s vs ~10s naive. docTTTTTquery reports 27.2 MRR@10 at 64ms vs BM25+BERT 36.8 at 3500ms. Atomic-Q frames atom/question generation as one-off over a closed set with FAISS-scale search. They measured different stacks (ANN question search, BM25 on expanded index, FAISS cosine), but all measured the same contrast: indexed expansion vs per-query generation/reranking.

Holds under condition: for repeated-query serving where a higher one-time indexing cost is amortizable; it does not claim lower total build cost, only lower per-query latency.

## Uncontrolled generation is redundant and noisy: filtering, coverage control, count caps, deduplication or pruning preserve or raise effectiveness while cutting storage

Backed by:

- [[../../Doc2QueryWhenLessIsMore/summary|Doc2Query--]]
- [[../../QuoteQuestionOrientedTextEmbeddings/summary|QuOTE]]
- [[../../QuestionBasedRetrievalUsingAtomicUnitsForEnterpriseRag/summary|Atomic-Q]]
- [[../../Doc2QueryTopicCoverageBasedDocumentExpansionAndItsApplicationToDenseRetrievalViaDualIndexFusion/summary|Doc2Query++]]

Joint strength: strong. Four independent papers with explicit redundancy/noise ablations on different axes. Doc2Query-- shows ELECTRA filtering to top 30% raises RR@10 by 16% while cutting index 33% (1.41GB → 0.95GB) and mean latency 23% (30ms → 23ms), and filtered beats unfiltered at matched GPU budgets. QuOTE shows gains plateau beyond 10–15 questions per chunk with 20–30 flat or declining, requiring top-k×M over-retrieval plus dedup to distinct chunks. Atomic-Q shows >50% of atomic questions prunable with no R@1/R@2/R@5 loss (20% retained with only marginal loss) via diversity thresholding. Doc2Query++ shows 30 coverage-aware queries beat 100 naive Doc2Query queries on FiQA-2018 and topic/keyword ablations (few-shot → +keywords → +topics: 0.2789 → 0.2854 → 0.2972 nDCG@10). All measured the same pattern (more naive expansion ≠ better; selection/diversity restores signal) in sparse BM25 and/or dense Contriever/mpnet settings.

Holds under condition: in controlled tasks with fixed generator and retriever where expansion volume is swept and evaluated on Dev/BEIR/SQuAD-style recall; exact sweet spots are setup-specific (~40 kept of 80 for BM25, 10–15 per chunk for QuOTE, 30 coverage-aware per document, up to 15 per atom with 50–80% prunable).

## Retrieving a compact high-recall schema subset improves downstream Text-to-SQL accuracy over prompting with the full schema

Backed by:

- [[../../Crush4sqlCollectiveRetrievalUsingSchemaHallucinationForText2sql/summary|CRUSH4SQL]]
- [[../../RethinkingSchemaLinkingAContextAwareBidirectionalRetrievalApproachForTextToSql/summary|BiSchemaLink]]

Joint strength: strong for a two-source claim. Two independent paper groups, different retrieval methods, same evaluation logic: compact subset vs full schema vs oracle/perfect schema on Spider/BIRD-family benchmarks with 1k+ questions plus downstream SQL execution accuracy without fixing SQL afterward. CRUSH4SQL reports gains carrying into RESDSQL Exact/Execution Match up to about budget 30 on SpiderUnion/BirdUnion/SocialDB. BiSchemaLink reports zero-shot execution accuracy beating full schema on BIRD by 3–6 points (e.g. GPT-4o-mini +5.41pp to 51.11%, Gemini-2.0-Flash +5.77pp to 57.86%) and on Spider by 1.2–2.9 points, closing ~50% of the full-to-oracle gap. Both attribute full-schema loss to token overhead and distracting elements.

Holds under condition: in union-scale / large-schema Text-to-SQL where full schemas exceed prompt/cost limits or distract the generator, at low-to-medium budgets (~10–30 elements); beyond ~budget 30 CRUSH4SQL accuracy falls again as irrelevant schema re-accumulates.

## Covering the whole question with multiple probes or complementary retrieval directions beats single-vector question-to-schema lookup

Backed by:

- [[../../Crush4sqlCollectiveRetrievalUsingSchemaHallucinationForText2sql/summary|CRUSH4SQL]]
- [[../../RethinkingSchemaLinkingAContextAwareBidirectionalRetrievalApproachForTextToSql/summary|BiSchemaLink]]

Joint strength: moderate-strong. Two independent methods converging on the same failure diagnosis (single question embedding is skewed to part of the gold set and to generic names) with head-to-head wins over single-vector baselines, but measured with different metrics. CRUSH4SQL uses per-hallucinated-element nearest-neighbor probes plus entropy-discounted collective coverage and connectivity, recalling at budget 10 83% vs ≤77% (SpiderUnion), 71% vs 56% (BirdUnion), 58% vs 49% tables (SocialDB) against Single DPR (SGPT/OpenAI) and token-level ColBERT. BiSchemaLink uses table-first-to-columns plus column-first-to-tables merged by union/aggregation, reaching ~91–93% recall at ~19–26% FPR on BIRD and beating over-inclusive CHESS (97.12% recall but 30.57% FPR) and RSL-SQL (93.28% recall but 68.23% FPR) on the recall/FPR trade-off, with ablations showing each direction contributes. Settings differ (recall@fixed-budget vs recall-vs-FPR), so magnitude is not directly comparable, but direction agrees.

Holds under condition: in Text-to-SQL schema linking over union/large schemas with multi-element gold sets and generic or lexically distant names (e.g. Cameroon → Country), where every question facet must be explained; evaluated on SpiderUnion/BirdUnion/SocialDB and BIRD/Spider dev.
