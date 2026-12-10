[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Deduplication Cost and Cheaper Generator Models
**In one sentence:** QuOTE must deduplicate because each chunk is indexed once per generated question, fetching e.g. k×5 candidates and deduplicating by original chunk text, which adds only small overhead so QuOTE stays much faster than HyDE while beating Naive on accuracy, and even small cheap LLMs generate effective indexing questions.
## Key points
- Deduplication is essential in QuOTE because each chunk is indexed multiple times — once per generated question — causing redundant matches at query time.
- When k = 1 deduplication is unnecessary since only one chunk is retrieved; when k ∈ {5, 10, 20} QuOTE fetches more than k results (e.g. k × 5) then deduplicates by original chunk text.
- On a SQuAD subset (923 queries, Table 7): Naive Query 99.97s / 108.31 ms/q / 79.31% C@1 / 96.64% T@1; HyDE Query 1176.20s / 1274.32 ms/q / 76.60% C@1 / 94.58% T@1; QuOTE Index 170.32s vs ~10s, Query 130.56s / 141.46 ms/q / 90.03% C@1 / 98.37% T@1.
- Cross-task timing/accuracy (Table 6, 923 SQuAD queries subset for Table 7; full Table 6): SQuAD QuOTE 90.03% C@1 / 98.48% C@5 vs Naive 79.31% / 95.88% vs HyDE 76.60% / 92.63%; NQ QuOTE 38.00% C@1 / 92.15% C@5 vs Naive 32.92% / 89.23% vs HyDE 33.23% / 90.46%; MultiHop-RAG QuOTE Full@5 8.00% / Full@20 29.00% vs Naive 7.00% / 23.00% vs HyDE 6.00% / 23.50%; chunk text summarizes NQ as "HyDE slightly outperforms the others in accuracy."
- Even llama3.2-3b achieves 70.86% C@1 / 94.90% C@5, only a few points behind gpt-4o-mini (76.73% C@1) and gpt-4o (76.38% C@1), with Top-1 Title Accuracy around or above 98% for nearly all models.
- SQuAD has dense contexts (442 titles, mean 42.74, median 36, range 5–149) while NQ is sparse (48,525 titles, mean 1.52, median 1), and QuOTE's Top-1 gain grows with context count — ~8% small to ~16% moderate to >20% large in SQuAD (20.7% at size 100), ~6% to ~18.3% in NQ.
- QuOTE pays a one-time higher index-time cost to improve responsiveness where repeated queries are common, with only small extra query overhead over Naive relative to HyDE's per-query LLM generation cost.
---
## 5.5 Effect of Deduplication
**Covers:** Section 5.5 + Table 6 + Table 7

> "Deduplication is essential in QuOTE because each chunk can be indexed multiple times—once per generated question—leading to redundant matches at query time."

- Mechanism: for k ∈ {5, 10, 20}, fetch more than k results from the vector index (e.g. k × 5) and then deduplicate by original chunk text.
- When k = 1, deduplication is unnecessary, as only one chunk is retrieved.
- Claim: "This extra step introduces a small overhead, but we find that QuOTE remains much faster than HyDE (which invokes an LLM at each query) and substantially outperforms Naive in Top-1 Context Accuracy."
- Claim: "The added overhead incurred by QuOTE over Naive [is] small relative to the cost of per-query generation in HyDE."
- Claim: "QuOTE obtains both superior accuracy and faster query times than HyDE, while incurring a one-time cost for indexing."

Table 7: Comparison of retrieval approaches. Index=time to build database (seconds), Query=time to process all queries (seconds), ms/q=milliseconds per query, C@1=Context accuracy, T@1=Title accuracy. Bold indicates best per column.

| App | Index | Query | ms/q | C@1 | T@1 |
|---|---|---|---|---|---|
| Naive | 10.36 | 99.97 | 108.31 | 79.31% | 96.64% |
| HyDE | 10.14 | 1176.20 | 1274.32 | 76.60% | 94.58% |
| QuOTE | 170.32 | 130.56 | 141.46 | 90.03% | 98.37% |

Table 6: Comparison of Naive, HyDE, and QuOTE across three QA tasks. The fastest (lowest time) and most accurate (highest accuracy) entries in each column are bolded.

| Approach | SQuAD Time(s) | ms/q | C@1 | C@5 | NQ Time(s) | ms/q | C@1 | C@5 | MultiHop Time(s) | ms/q | Full@5 | Full@20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Naive | 99.97 | 108.31 | 79.31% | 95.88% | 198.96 | 187.34 | 32.92% | 89.23% | 3.10 | 15.14 | 7.00% | 23.00% |
| HyDE | 1176.20 | 1274.32 | 76.60% | 92.63% | 2707.56 | 2549.49 | 33.23% | 90.46% | 1155.80 | 4157.83 | 6.00% | 23.50% |
| QuOTE | 130.56 | 141.46 | 90.03% | 98.48% | 388.38 | 365.71 | 38.00% | 92.15% | 926.41 | 100.75 | 8.00% | 29.00% |

Note: chunk text states "for NQ, Naive runs fastest while HyDE slightly outperforms the others in accuracy" alongside the Table 6 numbers above as printed in the chunk.

## 5.6 Can We Use a Cheaper LLM for Question Generation?
**Covers:** Section 5.6 + Table 8

- Question: whether cheaper, smaller models can generate effective questions for indexing, or if premium large-scale LLMs (e.g. GPT-4) are necessary.
- Tested local models (e.g. gemma2-9b, llama3-8b, qwen2.5-7b) plus gpt-4o-mini, gpt-4o, and Naive baseline relying solely on chunk text; all runs on a SQuAD-based subset.
- Finding: "even smaller models such as llama3.2-3b achieve over 70% Top-1 Context Accuracy—only a few percentage points behind the more capable gpt-4o-mini or gpt-4o models."
- Finding: "For nearly all models, Top-1 Title Accuracy remains around or above 98%, indicating that the question generation step—regardless" [of model] keeps title accuracy high.

Table 8: Comparison of different models on a SQuAD subset. Context Accuracy (C@k) and Title Accuracy (T@k) at k=1 and k=5.

| Model | C@1 | C@5 | T@1 | T@5 |
|---|---|---|---|---|
| Naive | 66.60 | 92.80 | 98.32 | 99.44 |
| QuOTE gemma2-9b | 74.49 | 96.93 | 99.09 | 99.72 |
| QuOTE gpt-4o-mini | 76.73 | 97.20 | 98.81 | 99.30 |
| QuOTE gpt-4o | 76.38 | 96.72 | 99.09 | 99.58 |
| QuOTE llama3-8b | 73.58 | 95.95 | 99.09 | 99.79 |
| QuOTE llama3.1-8b | 71.42 | 96.09 | 99.09 | 99.72 |
| QuOTE llama3.2-3b | 70.86 | 94.90 | 98.81 | 99.65 |
| QuOTE phi4 | 74.07 | 95.95 | 98.81 | 99.30 |
| QuOTE qwen2.5-7b | 72.05 | 96.23 | 99.02 | 99.72 |

## Dataset Density and Selective Superiority (Figures 2–4)
**Covers:** Figures 2–4 + Discussion excerpt in chunk

- Figure 2: Distribution of contexts per title in SQuAD (N=442 titles). Mean 42.74 contexts per title, median 36, maximum 149, range 5–149; high context density creates confusion potential for naive retrieval with similar passages in the same document.
- Figure 3: Distribution of contexts per title in Natural Questions (N=48,525 titles). Mean 1.52 contexts per title, median 1; predominantly singular contexts.
- Figure 4: Percentage increase in Top-1 retrieval accuracy with QuOTE vs naive across number of contexts: SQuAD steady increase from ~8% (small) to ~16% (moderate) to >20% (large, 20.7% at size 100); NQ constrained but positive from ~6% to peaks ~18.3% (chunk also states "approximately 18% for a moderate number of contexts").
- Interpretation in chunk: SQuAD gains grow with disambiguation challenge in longer documents; NQ gains consistent but variable; "dataset characteristics fundamentally influence QuOTE's effectiveness."
- Discussion quote: "The need for deduplication introduced by our approach does not incur a significant overhead and can instead improve retrieval quality across a range of benchmarks."
- Setting tradeoff: "In settings where repeated queries are common, paying a higher index-time cost can significantly improve responsiveness and end-user experience."
