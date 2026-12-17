> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# SpreadRAG Corpus Exact Scoring and Cross-Model Robustness

**In one sentence:** Scoring the full SpreadRAG corpus exactly shows Recall@20 and nDCG@20 fall sharply from low to high (model-specific) evidence spread for all eight encoders, while the documented generation and two-sided label-validation pipeline explains how the benchmark's coherent queries and gold evidence sets were built and cleaned.

## Key points
- Every query is scored against the full SpreadRAG corpus (the chunk gives 31,089 queries), so differences across panels reflect the encoder and its geometry rather than approximate-index error.
- Evidence spread is computed separately in each encoder's embedding space, and raw angular degrees are not compared across models: each low/high comparison uses that model's own bottom and top two spread deciles.
- In Table 3, Recall@20 drops by .497 to .733 from low to high spread and nDCG@20 drops by .383 to .602 across the eight encoders; Nemotron-3-Embed-1B retains the most high-spread Recall@20 (.456, drop .497), so the decline is not specific to the default Qwen3-Embedding-4B encoder.
- Figure 9 correlates every pair of encoders' pairwise spread orderings after controlling for evidence count *m*, and the consistently high off-diagonal correlations show the spread signal is shared across model geometries rather than defined by one encoder.
- Figure 10 is a coverage diagnostic, not a performance plot: SpreadRAG has substantial support in the high-spread region for every encoder, whereas FanOutQA, HotpotQA, MuSiQue, and MultiHopRAG often have few or no examples there.
- Figures 11–16 fix one metric and cutoff per eight-panel figure and show SpreadRAG with the external benchmarks per encoder; across metrics and cutoffs, retrieval quality declines as required evidence becomes more dispersed, and the within-dataset high-spread deterioration is the relevant comparison.
- Benchmark construction used Qwen3.5-27B for query generation and Qwen3.6-27B for two-sided evidence-label validation, with evidence-set selection, query generation, corpus canonicalization, and label validation as separate stages.
- Two-sided validation discards rather than repairs affected queries: a confirmed valid-but-unlabeled alternative (false negative) removes the query, and a query is removed if any labeled passage is irrelevant/unsupported (*P*(useful | *q*, *p*) < 0.05) or explicitly conflicts on instance, year, edition, or scope.

---
## Exact Scoring of the SpreadRAG Corpus

The chunk opens with the exact-scoring setup: the full SpreadRAG corpus passages are scored for each of the 31,089 queries. Because scoring is exact rather than approximate, differences across panels reflect the encoder and its geometry rather than approximate-index error.

## Cross-Model Robustness and Spread Agreement

Evidence spread is computed separately in each encoder's embedding space. Consequently, raw angular degrees are not compared across models: each low/high comparison uses that model's own bottom/top two spread deciles.

Table 3 gives the compact test of the main claim. Every encoder shows a substantial decline in Recall@20 and nDCG@20 from low to high spread; Nemotron-3-Embed-1B retains the most high-spread Recall@20 (.456), but still drops .497 from its low-spread level. The finding is therefore not specific to the default Qwen3-Embedding-4B encoder.

| Model | Recall@20 low | Recall@20 high | Recall@20 drop | nDCG@20 low | nDCG@20 high | nDCG@20 drop |
|---|---|---|---|---|---|---|
| Arctic-Embed-L | .888 | .155 | .733 | .748 | .146 | .602 |
| E5-Mistral-7B | .583 | .067 | .516 | .443 | .060 | .383 |
| EmbeddingGemma-300M | .920 | .240 | .680 | .790 | .227 | .563 |
| LFM2.5-350M | .865 | .238 | .627 | .697 | .225 | .472 |
| Nemotron-3-Embed-1B | .953 | .456 | .497 | .844 | .436 | .407 |
| Qwen3-Embedding-0.6B | .904 | .172 | .732 | .756 | .170 | .586 |
| Qwen3-Embedding-4B | .938 | .236 | .702 | .803 | .222 | .581 |
| Qwen3-Embedding-8B | .932 | .235 | .697 | .797 | .235 | .562 |

Table 3: **High-spread degradation across native embedding models on SpreadRAG.** Low and high denote the model-specific bottom and top two evidence-spread deciles. Drop is low minus high. The pattern is present for every evaluated encoder, while its magnitude varies by encoder.

Figure 9 asks a related robustness question: do models agree on *which* evidence sets are more spread out? For every pair of encoders, it correlates their pairwise spread orderings after controlling for evidence count *m*. The consistently high off-diagonal correlations show that the spread signal is shared across model geometries, rather than arising from an idiosyncratic spread definition.

![Figure 9: Cross-model agreement of evidence-spread orderings](images/source-p12-1.png)

Figure 9: **Cross-model agreement of evidence-spread orderings.** Each cell is the Spearman correlation between pairwise spread orderings induced by the row model and the column model after controlling for evidence count *m*. The high off-diagonal agreement shows that the observed relationship is not an artifact of using one particular encoder to define spread.

## Benchmark Coverage

Figure 10 is a coverage diagnostic, not a performance plot: it counts the queries from SpreadRAG, FanOutQA, HotpotQA, MuSiQue, and MultiHopRAG at each model-specific spread range. It explains why SpreadRAG is used for the controlled high-spread analysis: it has substantial support in the high-spread region for every encoder, whereas the external benchmarks often have few or no examples there. Their overlapping ranges nevertheless provide an independent check that the within-benchmark trend is not confined to the constructed dataset.

## Metric-Level Retrieval Results

Figures 11–16 show the metric-level curves underlying Table 3. Each eight-panel figure fixes one retrieval metric and cutoff, while each panel shows SpreadRAG together with the external multi-hop benchmarks for one encoder. Recall measures recovery of all required evidence passages; nDCG and MRR additionally weight their rank positions. Across cutoffs and metrics, the recurring result is a decline in dense retrieval quality as the required evidence becomes more dispersed. The absolute levels differ by dataset and encoder, but the within-dataset high-spread deterioration is the relevant comparison.

## Benchmark Construction Details

This section documents the LLM systems used in the benchmark-construction stages described in the main paper. Prompt variables are shown in square brackets. In the production query-generation prompt, the symbol *N* corresponds to the evidence count *m* used throughout the paper. The construction pipeline used Qwen3.5-27B for query generation and Qwen3.6-27B for the two-sided evidence-label validation. Evidence-set selection, query generation, corpus canonicalization, and evidence-label validation remained separate stages.

### Multi-Hop Query Generation

The generator received the title and summary of each selected evidence passage, together with a relation-type hint and, when sampled, a surface-style direction. Its system instruction began as follows:

**System.** “You are writing realistic RAG benchmark queries. You are given *N* evidence facets, each summarized from a Wikipedia paragraph. Write ONE natural user query whose answer requires ALL listed facets, then briefly explain how each facet is needed.”

The remainder of the system prompt required one coherent information need, such as a comparison, explanation, timeline, decision-support request, fact-check, thematic brief, or compact synthesis. Each facet had to function as an answer constraint or subclaim rather than as an independent checklist item. For loosely related facets, the model was instructed to construct a plausible unifying scenario without concatenating unrelated trivia. It was also instructed to use entity names naturally, vary the surface form, avoid verbatim copying, and not mention benchmark-internal terms such as *evidence*, *facet*, *paragraph*, or *source title*.

The user message had the following normalized form:

**User.** Evidence facets ([*m*] total). Relation-type hint: [RELATION]. Optional style direction: [STYLE]. For each numbered facet: source title [TITLE] and facet summary [SUMMARY]. Write the query now and return the JSON object.

The required output was a JSON object containing a single query and an `evidence_usage_rationale` array with exactly one sentence per facet in input order. The rationale was retained for automatic validation, whereas the released benchmark exposes the query rather than this construction trace. The validator rejected malformed outputs, flat enumerations, concatenated independent questions, missing per-facet rationales, and rationales that described a facet as forced, tangential, or otherwise weakly connected. These checks implement the main-paper requirement that the fixed passage set be expressed as one coherent information need, rather than as mechanically concatenated facts or independent subquestions.

### Evidence-Label False-Negative Judge

An evidence-label false negative is a valid answer passage that is present in the canonical corpus but omitted from the provisional gold set. As described in the main paper's two-sided validation stage, the false-negative judge searched for valid but unlabeled alternatives, with particular attention to sibling passages from the same article. Candidate query–passage pairs were first screened with a deliberately conservative binary judge:

**System.** “Answer with exactly YES or NO.”

**User.** [QUESTION] [PASSAGE] “To answer the question above, is the information in this passage genuinely needed? Be conservative: answer YES only if the passage provides accurate information that answering the question requires. Answer with exactly YES or NO.”

This screen targeted plausible same-article alternatives rather than arbitrary corpus passages. A positive screen was then checked by a specific-fact judge whose system instruction was:

**System.** “You decide whether a passage is a genuine UNLABELED POSITIVE for a multi-hop query: whether it actually supplies the specific fact one of the query's subquestions asks for. Reply with one JSON object only.”

The judge identified the matching subquestion, named the requested fact and its qualifier (e.g., date, ordinal, edition, person, place, or event), and quoted supporting text when present. It returned UNLABELED_POSITIVE only when the passage supplied that fact with the matching qualifier; entity or topical overlap alone was explicitly insufficient. The alternative verdict was NOT_A_POSITIVE. This operationalizes the main-paper criterion that an alternative must support the specific fact requested from the corresponding gold passage, including its relevant entities, relations, and qualifiers; topical similarity alone is insufficient. Screened candidates were cleared only when the specific-fact judgment found no such support. Any query with a confirmed valid but unlabeled alternative was discarded rather than repaired.

### Evidence-Label False-Positive Judge

An evidence-label false positive is a labeled passage that does not support the generated query. As described in the main paper, the false-positive judge examined every labeled passage for relevance, support for the requested fact, and agreement with the named entity instance, year, edition, and scope. Every labeled pair was first evaluated with the same binary system instruction and the following support prompt:

**System.** “Answer with exactly YES or NO.”

**User.** [QUESTION] [PASSAGE] “To answer the question above, does this passage provide any information that is at all useful or relevant? Answer YES if it contributes even slightly. Answer NO only if it is entirely irrelevant and provides nothing helpful. Answer with exactly YES or NO.”

A query was removed if any labeled passage received *P*(useful | *q*, *p*) < 0.05. The subsequent wrong-instance check distinguished unsupported labels from thin but valid evidence. Its system instruction was:

**System.** “You verify whether a labeled gold-evidence passage points at the SAME specific instance that a sub-question of a multi-hop query names. You answer only with a single JSON object.”

The judge extracted the subquestion's named year or date, ordinal, edition or volume, person, place, and scope, then compared those qualifiers with values explicitly stated in the passage. It returned DROP only for an explicit conflict and KEEP when the passage was generic, thin, silent on a qualifier, or merely incomplete. The support screen and this wrong-instance check jointly implement the main-paper rejection criterion: a query is rejected when any labeled passage is irrelevant, fails to support the requested fact, or refers to an incorrect entity instance, year, edition, or scope. Qualifier-silent evidence was not treated as contradictory. As in false-negative validation, affected query rows were discarded rather than repaired.

### Qualitative Benchmark Examples

Tables 4–7 show four examples from the released benchmark with *m* ∈ {2, 3}. The examples concerning artificial intelligence and computing were selected to make the multi-evidence information needs readily interpretable to an ML audience; they are qualitative illustrations rather than a separate evaluation subset. Queries are shown in full, while each gold passage is represented by the relevant excerpt. Ellipses mark omitted intervening text. Public query and passage identifiers refer to the released data.

## Answer Generation and Claim-Coverage Details

### Answer-Generation Setup

The answer-generation experiment used Qwen3.6-27B and Gemma-4-31B-it under the same condition-specific instructions. The Retrieved condition supplied the top-10 passages from Nemotron-3, Qwen3-Embedding, or EmbeddingGemma; Gold Context supplied all annotated gold passages in randomized order; and Closed Book supplied no passages.

For retrieved contexts, the system and user instructions were:

**System.** “You answer questions strictly and only from the provided passages.”

**User.** [PASSAGES] [QUESTION] Answer using only information stated in the passages. Do not use outside or background knowledge. If required information is absent, say that the passages do not contain it; do not guess or fill it from memory. Give one organized answer.

For Gold Context, the chunk begins the system instruction (“You answer …”) and ends mid-sentence there.

**Covers:** Appendix additional retrieval results — exact scoring of the SpreadRAG corpus, cross-model robustness and spread agreement across encoders (Table 3, Figure 9), benchmark coverage (Figure 10), metric-level retrieval results (Figures 11–16), benchmark construction details (multi-hop query generation, evidence-label false-negative and false-positive judges, Tables 4–7 qualitative examples), and the start of Answer Generation and Claim-Coverage Details (Answer-Generation Setup, truncated in this chunk at the Gold Context instruction).
