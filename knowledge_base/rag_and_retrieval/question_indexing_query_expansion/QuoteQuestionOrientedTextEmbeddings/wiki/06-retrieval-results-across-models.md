> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Retrieval Results Across Datasets, Embedding Models, and Question Counts
**In one sentence:** QuOTE raises Top-1 context accuracy and Full/Partial Match over naive retrieval on SQuAD, NQ, and MultiHop-RAG with gains plateauing beyond 10–15 questions per chunk and index-time question generation avoiding HyDE's per-query LLM latency.
## Key points
- On SQuAD, 10 questions reach 77.58% C@1 and 95.03% C@5 vs 67.11% C@1 and 90.06% C@5 naive, while 20 questions plateau at 76.66% Top-1 context accuracy vs 74.91% with 10 questions.
- On NQ, gains are modest (61% to 65% Top-1 Context Accuracy), with 15–20 questions pushing Top-1 Context Accuracy past 64% and Title Accuracy to ~79%+ at Top-1 (e.g., 38.31% C@1 and 99.69% T@1 with 15 questions).
- On MultiHop-RAG, naive Full Match is only ~10% at k=5 and 37% at k=20 (chunk text: 6.50% Full@5 / 25.50% Full@20 to 8.00% / 21.50% depending on table), while 5–10 generated questions raise k=5 Full Match to 15–16% and k=10 from 19% to 24–25%, with best-case Full Match 30–35% at k=15–20.
- Partial Match on MultiHop-RAG rises from 35–45% naive to above 50–60% at k=15 or k=20 with 5–20 questions (e.g., 38.2% Part@5 / 62.2% Part@20 with 10 questions); letting the LLM decide yields 18% Full@5 and 35% Full@20 with 41.9% Part@5 / 62.7% Part@20.
- Across five embedding models (Table 4), QuOTE improves SQuAD C@1 in all cases (e.g., 59.94% to 77.16% for gte-base-en-v1.5; 69.49% to 80.64% for UAE-Large-V1) and NQ C@1 modestly, with mixed Full@20 on MultiHop-RAG (e.g., text-embedding-3-small drops 32.50% to 27.50%).
- The sweet spot is around 10–15 questions balancing coverage with redundancy, though letting the LLM decide question count is strong in certain cases (77.65% SQuAD C@1, 38.00% NQ C@1, 18.00% MultiHop-RAG Full@5).
- Versus HyDE, QuOTE often equals or surpasses naive retrieval accuracy with only modest query-time overhead because work is done at indexing, while HyDE adds +1–2 seconds per query from per-query LLM calls despite sometimes boosting accuracy.
---
## SQuAD: diminishing returns
**Covers:** Retrieval results across datasets, embedding models, and question counts — SQuAD portion

> "Beyond 10–15 questions, the gains in Top-1 Context Accuracy plateau around 74–76%. For instance, 20 questions achieve 76.66%, comparable to 10 questions at 74.91%."

| Method | C@1 | C@5 | T@1 | T@5 |
|---|---|---|---|---|
| Naive | 32.92% | 89.23% | 99.85% | 100.00% |
| Basic | 34.77% | 92.46% | 99.85% | 100.00% |
| Complex | 38.00% | 92.15% | 99.69% | 100.00% |

Note: header row in chunk lists `Natural Questions (NQ) SQuAD MultiHop-RAG Method` with columns `C@1 C@5 T@1 T@5 C@1 C@5 T@1 T@5 Full@5 Full@20 Part@5 Part@20`; rows above are the first three rows as printed (Naive / Basic / Complex fragment). Full Table 5 values for SQuAD/NQ/MultiHop-RAG are given below.

Title Accuracy climbs above 79% at Top-1 with 15–20 questions, indicating question generation helps find the right article even when paragraph-level retrieval remains challenging. At Top-10 or Top-20 nearly all approaches exceed 98–99% Context Accuracy.

## Natural Questions (NQ): similar pattern, moderate gains
**Covers:** Retrieval results across datasets, embedding models, and question counts — NQ portion

> "We observe a similar pattern in Natural Questions (Table 5). The naive approach (and letting the LLM decide automatically) both hover around 61–64% Top-1 Context Accuracy."

- Generating 15 or 20 questions per chunk can push Top-1 Context Accuracy slightly higher, surpassing 64%.
- Title Accuracy improves more noticeably, approaching or exceeding 79% at Top-1 when 15+ questions are used.
- Moderate Gains: unlike SQuAD, gains from adding more questions in NQ are more modest (e.g., from 61% to 65% in Top-1 Context Accuracy).

## MultiHop-RAG: Full Match and Partial Match
**Covers:** Retrieval results across datasets, embedding models, and question counts — MultiHop-RAG portion

> "Because MultiHop-RAG tasks require retrieving all relevant documents, we track both Full Match Accuracy and Partial Match Statistics."

- Full Match Accuracy: baseline naive retrieval (LLM Naive) achieves only about 10% at k=5 and 37% at k=20. Using question generation with 5 or 10 questions can improve the k=5 Full Match from 10–12% to 15–16%, and from 19% to 24–25% at k=10. Even at higher k values (15 or 20), best-case Full Match remains in the 30–35% range.
- Letting the LLM decide (without specifying a question count) yields 18% at k=5 and 35% at k=20.
- Partial Match: average percentage of required evidence retrieved. Generating around 5–20 questions consistently pushes partial match rates above 50–60% at k=15 or k=20, compared to 35–45% with naive retrieval.
- In multi-hop scenarios, partial match is also improved by question generation, indicating the system at least retrieves some relevant documents more reliably.
- Overall: most datasets show a sweet spot around 10–15 questions; optimal question count depends on domain complexity and QA task specifics.

## Across five embedding models (Table 4)
**Covers:** Retrieval results across datasets, embedding models, and question counts — Table 4

Table 4: Performance of Naive vs. QuOTE modes on SQuAD, NQ, and MultiHop-RAG, across five embedding models. Per-row bolded entries denote the better value for that metric.

| Embedding Model | Approach | SQuAD C@1 | SQuAD C@20 | NQ C@1 | NQ C@20 | MultiHop Full@5 | MultiHop Full@20 | Part@5 | Part@20 |
|---|---|---|---|---|---|---|---|---|---|
| Alibaba-NLP/gte-base-en-v1.5 | Naive | 59.94 | 96.35 | 54.25 | 91.59 | 6.50 | 25.50 | 29.2 | 55.7 |
| Alibaba-NLP/gte-base-en-v1.5 | QuOTE | 77.16 | 97.68 | 57.18 | 92.72 | 9.00 | 27.50 | 32.0 | 56.9 |
| text-embedding-3-small | Naive | 68.59 | 97.58 | 51.15 | 92.59 | 7.00 | 32.50 | 33.6 | 62.0 |
| text-embedding-3-small | QuOTE | 79.07 | 96.69 | 51.57 | 90.16 | 7.00 | 27.50 | 33.7 | 56.0 |
| WhereIsAI/UAE-Large-V1 | Naive | 69.49 | 96.98 | 56.84 | 94.14 | 4.00 | 23.00 | 31.8 | 57.9 |
| WhereIsAI/UAE-Large-V1 | QuOTE | 80.64 | 97.51 | 58.35 | 94.31 | 9.00 | 27.00 | 31.4 | 54.9 |
| jinaai/jina-embeddings-v3 | Naive | 65.45 | 94.45 | 53.87 | 93.76 | 4.50 | 25.00 | 26.0 | 53.0 |
| jinaai/jina-embeddings-v3 | QuOTE | 76.97 | 96.94 | 55.17 | 93.72 | 6.50 | 24.00 | 29.9 | 51.6 |
| sentence-transformers/all-MiniLM-L6-v2 | Naive | 65.53 | 95.03 | 50.77 | 87.23 | 5.00 | 20.50 | 26.8 | 51.2 |
| sentence-transformers/all-MiniLM-L6-v2 | QuOTE | 72.35 | 97.75 | 51.19 | 88.57 | 5.50 | 20.00 | 26.9 | 47.0 |

## Across question counts (Table 5)
**Covers:** Retrieval results across datasets, embedding models, and question counts — Table 5

Table 5: Performance comparison across different numbers of generated questions on SQuAD, NQ, and MultiHop-RAG datasets. Results show Context and Title Accuracy at different k values for SQuAD and NQ, and Full/Partial Match for MultiHop-RAG. Bolded entries denote the best performance per metric.

| Questions | SQuAD C@1 | SQuAD C@5 | SQuAD T@1 | SQuAD T@5 | NQ C@1 | NQ C@5 | NQ T@1 | NQ T@5 | Full@5 | Full@20 | Part@5 | Part@20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Naive | 67.11 | 90.06 | 96.45 | 98.34 | 32.92 | 89.23 | 99.85 | 100.00 | 8.00 | 22.50 | 29.8 | 50.7 |
| 1 Question | 66.02 | 90.12 | 96.07 | 98.58 | 32.46 | 91.85 | 100.00 | 100.00 | 15.00 | 30.00 | 37.0 | 61.2 |
| 5 Questions | 77.05 | 94.90 | 97.81 | 99.24 | 35.85 | 92.46 | 99.69 | 100.00 | 12.00 | 33.00 | 37.9 | 61.6 |
| 10 Questions | 77.58 | 95.03 | 97.39 | 98.41 | 35.85 | 92.46 | 99.54 | 100.00 | 16.00 | 35.00 | 38.2 | 62.2 |
| 15 Questions | 77.22 | 94.05 | 96.49 | 97.47 | 38.31 | 90.92 | 99.69 | 100.00 | 14.00 | 34.00 | 32.1 | 60.3 |
| 20 Questions | 76.24 | 93.07 | 95.73 | 96.45 | 35.85 | 92.31 | 99.69 | 100.00 | 14.00 | 35.00 | 34.9 | 63.8 |
| 30 Questions | 76.05 | 92.18 | 95.05 | 95.73 | 34.00 | 90.15 | 99.54 | 99.69 | 11.00 | 30.00 | 31.5 | 58.5 |
| LLM Decides | 77.65 | 93.97 | 96.30 | 97.13 | 38.00 | 92.15 | 99.69 | 100.00 | 18.00 | 35.00 | 41.9 | 62.7 |

Summary claims from chunk:
- Generating more questions typically improves retrieval performance, but returns diminish beyond about 10–15 questions per chunk.
- Even a moderate number of questions (5–10) can outperform naive retrieval by a wide margin in both single-hop (NQ, SQuAD) and multi-hop (RAG) settings.
- While multi-hop queries remain significantly harder, carefully chosen question sets (i.e., 10–20 questions) yield noticeable improvements over naive.
- Although letting the LLM fully decide the number of questions can yield strong results in certain cases (e.g., SQuAD), performance varies by dataset.

## Comparison with HyDE (Section 5.4)
**Covers:** Retrieval results across datasets, embedding models, and question counts — HyDE comparison

For SQuAD and NQ Top-1 Context Accuracy and for MultiHop-RAG Full Match at k=20 are showcased; Table 6 shows HyDE sometimes boosts accuracy vs naive but per-query LLM calls lead to drastic rise in average retrieval time (+1–2 seconds per query). QuOTE often equals or surpasses naive retrieval accuracy with only modest query-time overhead, as most work is done in indexing.

> "Although HyDE can improve coverage, it requires an LLM call for each incoming query, introducing significant latency. In contrast, QuOTE moves question generation to index time, incurring a one-time cost but speeding up the overall querying process."

> "HyDE can be viewed as primarily a test-time compute innovation. QuOTE offers significant advantages: higher retrieval accuracy than Naive in most cases, a one-time, amortized cost for question generation, and dramatic query latency improvements over HyDE."

## Effect of number of contexts (Section 5.7 fragment)
**Covers:** Retrieval results across datasets, embedding models, and question counts — context-count analysis fragment

Analysis of impact of number of contexts reveals distinct patterns between SQuAD and NQ, reflecting fundamentally different dataset characteristics. Question augmentation significantly reduces misalignment with relevant passages. Trade-off: gpt-4o and gpt-4o-mini exhibit slightly higher Top-1 Context Accuracy (up to ~76%) compared to cheaper models (70–74%); however local LLMs still offer near-parity in mid- to high-k settings with notably lower inference cost.

**Covers:** Retrieval results across datasets, embedding models, and question counts (plan.md row 06-natural-questions-nq-squad-multihop-rag-method)
