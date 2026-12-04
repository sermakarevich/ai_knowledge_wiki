> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Main results: LongBench-v2, cross-model transfer, and primitive evolution

**In one sentence:** With Qwen2.5-3B, LongCapHarness scores 34.47 on LongBench-v2 Medium (32K–128K) and 27.85 on Long (128K–2M), transfers across models with only a 0.59-point Avg drop, and improves the HELMET reranking primitive from a 40.35 mean (V0) to 56.28 (V2 with Qwen) by jointly refining judgements and their composition.

## Key points

- Table 2 (Qwen2.5-3B, LongBench-v2): LongCapHarness scores 34.47 on Medium and 27.85 on Long, vs Base 21.50 / 20.60, NExtLong 23.70 / 26.90, EntropyLong 24.20 / 28.70, PolicyLong 27.10 / 31.50.
- Against PolicyLong, LongCapHarness leads by 7.37 points on Medium but trails by 3.65 points on Long; the chunk states these results "are consistent with the limitation discussed above."
- Gains are uneven on ICL, RAG, and LongQA: on ICL LongCapHarness exceeds RRSI by 0.40 points with Llama but falls below it by 2.63 points with Qwen; on RAG it trails RRSI by 4.93 and 0.55 points respectively.
- On LongQA, Llama improves over RRSI by 5.19 points but stays 0.46 points below NExtLong, while Qwen falls below RRSI by 1.10 points — read as continued reliance on model capabilities for mapping demonstrations and integrating evidence.
- Cross-model transfer (Section 4.2.2): replacing Llama3-8B with Qwen2.5-3B drops LongCapHarness Avg by only 0.59 points, from 79.32 to 78.73, with Recall staying at 100.00 as an example of code-based primitives following the same execution rules.
- Semantic primitives depend on the execution model: reranking improves by 16.61 points with Qwen while LongQA decreases by 10.39 points.
- Primitive evolution (Table 3, HELMET reranking, same 500 records / 100 per length 8K–128K): V0 = BM25 scoring + numeric sort; V1 = independent LLM scoring + numeric sort; V2 = relative LLM comparison + group ordering and merging.

---

## Table 2: LongBench-v2 score with Qwen2.5-3B

**Covers:** Table 2 and surrounding text (Medium/Long subsets of LongBench-v2)

Medium and Long denote input lengths of 32K–128K and 128K–2M tokens. The chunk notes: "Published baseline scores are post-training results from (Jia et al., 2026b)."

| Method | Medium | Long |
|---|---|---|
| Base | 21.50 | 20.60 |
| NExtLong | 23.70 | 26.90 |
| EntropyLong | 24.20 | 28.70 |
| PolicyLong | 27.10 | 31.50 |
| LongCapHarness | 34.47 | 27.85 |

Reported deltas in chunk:

- LongCapHarness "exceeding PolicyLong by 7.37 points on Medium but trailing it by 3.65 points on Long."
- Fragment in chunk: "also exceeds NExtLong by 8.20 points."
- "LongBench-v2. We report our Qwen2.5-3B results on the Medium and Long subsets of LongBench-v2 (Bai et al., 2025) in Table 2, with input lengths of 32K–128K and 128K–2M tokens."
- "LongCapHarness scores 34.47 on Medium and 27.85 on Long, exceeding PolicyLong by 7.37 points on Medium but trailing it by 3.65 points on Long. These results are consistent with the limitation discussed above."

Verbatim strength/limitation notes in chunk:

- "Q1 Strength: The harness combines model-based relevance judgement with code-controlled ordering, leaving semantic judgements as a limiting factor."
- "Q1 Limitation: Harnesses organize these operations but do not replace their semantic judgements."

## Uneven gains on ICL, RAG, and LongQA

**Covers:** Text preceding Section 4.2.2 (ICL / RAG / LongQA vs RRSI and NExtLong)

- "The performance gap is smaller and less consistent on ICL, RAG, and LongQA."
- "On ICL, LongCapHarness exceeds RRSI by 0.40 points with Llama and falls below it by 2.63 points with Qwen."
- "On RAG, it trails RRSI by 4.93 and 0.55 points, respectively."
- "On LongQA, Llama improves over RRSI by 5.19 points but remains 0.46 points below NExtLong, while Qwen falls below RRSI by 1.10 points."
- "These mixed gains are consistent with continued reliance on model capabilities: inferring mappings from demonstrations in ICL, and identifying and integrating evidence in RAG and LongQA."

## Cross-model transfer (Section 4.2.2)

**Covers:** Section 4.2.2 Cross-Model Transfer

- "Replacing Llama3-8B with Qwen2.5-3B decreases LongCapHarness's Avg by only 0.59 points, from 79.32 to 78.73."
- "The developed harnesses are reused with adaptations to the model, tokenizer, evidence budget, and serving configuration."
- "Code-based primitives follow the same execution rules across models, as illustrated by Recall remaining at 100.00."
- "Semantic primitives rely on the new model's judgements, leading to task-level differences: reranking improves by 16.61 points with Qwen, while LongQA decreases by 10.39 points."
- "Q2 Answer: Cross-model generalization is strong for the code-based components of capability harnesses, while semantic components depend on the execution model's capabilities."

## Capability primitive evolution — Table 3 RSI trajectory (Section 4.2.3)

**Covers:** Section 4.2.3 Capability Primitive Evolution, Table 3

Table 3 caption in chunk: "Table 3: RSI trajectory of HELMET reranking capability primitives. Bold indicates the highest displayed score in each column."

| Version | 8K | 16K | 32K | 64K | 128K | Mean |
|---|---|---|---|---|---|---|
| Initial code-based implementation (both models) — V0: BM25 + sort | 53.26 | 45.44 | 39.52 | 34.66 | 28.85 | 40.35 |
| Llama3-8B — V1: LLM scoring + sort | 65.51 | 51.88 | 36.50 | 22.95 | 17.89 | 38.95 |
| Llama3-8B — V2: Comparison + merge | 57.79 | 47.48 | 36.70 | 30.85 | 25.51 | 39.67 |
| Qwen2.5-3B — V1: LLM scoring + sort | 68.14 | 55.13 | 37.06 | 25.12 | 17.08 | 40.50 |
| Qwen2.5-3B — V2: Comparison + merge | 71.76 | 64.48 | 55.50 | 45.85 | 43.83 | 56.28 |

Setup and mechanism, verbatim or near-verbatim from chunk:

- "We examine the RSI trajectory of capability primitives by HELMET Reranking. The target capability remains fixed, while its relevance-judgement and ordering primitives evolve through three implementations: BM25 scoring with numeric sorting (V0), independent LLM scoring with numeric sorting (V1), and relative LLM comparison with group ordering and merging (V2)."
- "The four LLM-based runs are evaluated on the same 500 records, with 100 at each input length from 8K to 128K."
- "Each implementation is fixed before evaluation and processes the complete candidate set within the execution model's per-call context budget."
- First evolution (V0 → V1): "changes the relevance-judgement primitive from lexical matching to semantic scoring. The LLM assigns each query–passage pair a relevance grade, while the ordering primitive continues to sort the resulting scores in code."
- V0 → V1 outcome: "This change improves performance at 8K–16K for both models, while V0 retains higher scores at 32K–128K. Across all lengths, V1 achieves 38.95 with Llama and 40.50 with Qwen, compared with V0's 40.35."
- V0 → V1 read: "This step introduces semantic interpretation into the relevance primitive, with benefits concentrated at shorter input lengths."
- Second evolution (V1 → V2): "changes both the relevance output and its downstream composition. The LLM expresses relative preferences among passages, and the ordering primitive uses these preferences to order small groups and merge them into a complete ranking."
- V1 → V2 with Qwen: "this evolution improves the mean by 15.78 points to 56.28 and achieves the highest score at every input length. At 128K, the gain over V1 reaches 26.75 points."
- V1 → V2 with Llama: "the mean improves by 0.72 points to 39.67, with gains at 32K–128K; V1 retains higher scores at 8K–16K."
- "Q3 Answer: These results show that capability primitive RSI improves task performance by jointly refining local judgements and their composition, with gains depending on the execution model and input length."
- "Section 4.2.3 examines the effects of different primitive implementations."

**Covers:** Table 2 (LongBench-v2 Medium/Long with Qwen2.5-3B), ICL/RAG/LongQA mixed-gain text, Section 4.2.2 Cross-Model Transfer, Section 4.2.3 Capability Primitive Evolution with Table 3 (plan.md slug 06-6-table-2-longbench-v2-score-with → 06-main-results.md). Cost-table, conclusion, and limitation sentences also present in this chunk body belong to the 07-costs-limitations-conclusion.md page and are not detailed here.
