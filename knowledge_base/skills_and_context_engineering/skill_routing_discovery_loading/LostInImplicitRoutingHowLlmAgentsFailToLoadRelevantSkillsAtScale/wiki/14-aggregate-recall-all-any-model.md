[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Aggregate Recall (All/Any) by Model and Preselection Trade-offs
**In one sentence:** Hybrid candidate quality, non-golden loading, fixed-coverage trade-offs, and routing latency show that preselection retains fewer golden skills and adds delay as distractors grow, and that aggregate coverage alone does not determine task success.
## Key points
- At budget 100, hybrid candidate quality (Table 27) falls as distractors grow: e.g. Mean Agg./Rec./All/Any drops from 93.9/89.7/97.7 at s=1000 to 88.7/78.2/95.4 at s=10000.
- Each preselection method retains fewer golden skills as distractors grow, and reduced coverage limits task success because omitted skills are unavailable during execution.
- RAG can retain more golden skills than LLM preselection yet yield lower task success, so aggregate coverage alone does not determine whether the most consequential skills survive selection.
- Non-golden skill loading (Table 28) rises with s: non-golden load rate is 0.00% at s=0, 0.26% at s=10, 1.83% at s=100, and 7.19% at s=1000, with >0.8 alternative rate 3.79% only at s=1000.
- Fixed preselection (Table 30) trades reduced interference for missed golden-skill coverage: average golden exposed falls from 2.52 (all golden, no preselection) to 1.78–1.97 at 1000 distractors.
- Routing-stage median delay increases from 8 to 19 seconds for LLM preselection and from 33 to 41 seconds for Hybrid as distractors grow from 10 to 1,000; Hybrid makes two LLM calls versus one for LLM preselection.
- The latency numbers are not a controlled comparison because the two methods were run at different times and reflect API serving conditions of each period; routing latency for RAG is not reported.
---
## Hybrid candidate quality (Table 27)
**Covers:** Appendix chunk: aggregate recall (all/any) by model — Table 27

Table 27: Hybrid candidate quality (%) at budget 100.

| s | Agg. | Rec | All | Any |
|---|---|---|---|---|
| 1000 Max | 97.9 | 95.4 | 100.0 | — |
| 1000 Mean | 93.9 | 89.7 | 97.7 | — |
| 1000 Quota | 96.3 | 92.0 | 98.9 | — |
| 10000 Max | 88.7 | 80.5 | 95.4 | — |
| 10000 Mean | 88.7 | 78.2 | 95.4 | — |
| 10000 Quota | 91.8 | 86.2 | 97.7 | — |

> "Task success uses the main-study Pass@3 values. Each preselection method retains fewer golden skills as distractors grow. Reduced coverage limits task success because omitted skills are unavailable during execution, although success also depends on which skills are missed and the quality of the remaining set. For example, RAG can retain more golden skills than LLM preselection yet yield lower task success; aggregate coverage alone does not determine whether the most consequential skills survive selection."

## Non-golden skill loading (Table 28)
**Covers:** Appendix chunk: aggregate recall (all/any) by model — Table 28

Table 28: Non-golden skill loading (%). Non-golden load rate measures whether any non-golden skill is loaded; alternative rate additionally requires similarity above 0.8 to a missed golden skill in the same evaluation.

| s | Non-golden load rate | > 0.8 alternative rate |
|---|---|---|
| 0 | 0.00 | 0.00 |
| 10 | 0.26 | 0.00 |
| 100 | 1.83 | 0.00 |
| 1000 | 7.19 | 3.79 |

> "Exact duplicates. Distractors are sampled so that none shares its identifier with a golden skill of the task; exact duplicates of golden skills therefore never appear as distractors. Differently named near-duplicates can remain and are covered by the similarity analysis above."

## Above-threshold skill pairs (Table 29)
**Covers:** Appendix chunk: aggregate recall (all/any) by model — Table 29, s = 1000

Table 29: All above-threshold skill-pair groups for the three open-weight models, all at s = 1000. Runs lists which of the three repeated runs contain the pair. Similarities use full name-and-description embeddings; the same skill name can have task-specific descriptions.

| Task | Model | Runs | Loaded non-golden → missed golden | Cosine |
|---|---|---|---|---|
| court-form-filling | Kimi K2.5 | 2 | pdf-generator → pdf | 0.922 |
| financial-modeling-qa | Kimi K2.5 | 1, 2, 3 | pdf-reader → pdf | 0.903 |
| financial-modeling-qa | MiniMax M2.5 | 1, 2 | pdf-reader → pdf | 0.903 |
| invoice-fraud-detection | MiniMax M2.5 | 1, 3 | pdf-reader → pdf | 0.903 |
| latex-formula-extraction | GLM-5 | 3 | pdf-reader → pdf | 0.903 |
| latex-formula-extraction | MiniMax M2.5 | 1 | pdf-reader → marker | 0.826 |
| latex-formula-extraction | MiniMax M2.5 | 1 | pdf-reader → pdf | 0.903 |
| pdf-excel-diff | GLM-5 | 1 | pdf-reader → pdf | 0.903 |
| pdf-excel-diff | Kimi K2.5 | 2 | pdf-reader → pdf | 0.903 |
| pdf-excel-diff | MiniMax M2.5 | 2 | pdf-reader → pdf | 0.903 |
| pg-essay-to-audiobook | GLM-5 | 2, 3 | tts → gtts | 0.811 |
| protein-expression-analysis | Kimi K2.5 | 1 | excel → xlsx | 0.906 |
| reserves-at-risk-calc | Kimi K2.5 | 1 | excel → xlsx | 0.906 |
| sales-pivot-analysis | Kimi K2.5 | 2 | excel → xlsx | 0.887 |
| sales-pivot-analysis | Kimi K2.5 | 3 | pdf-reader → pdf | 0.888 |
| sales-pivot-analysis | MiniMax M2.5 | 3 | excel → xlsx | 0.887 |
| shock-analysis-demand | Kimi K2.5 | 1 | excel → xlsx | 0.906 |
| shock-analysis-demand | MiniMax M2.5 | 2, 3 | excel → xlsx | 0.906 |
| shock-analysis-supply | Kimi K2.5 | 2 | excel → xlsx | 0.906 |
| shock-analysis-supply | MiniMax M2.5 | 2 | excel → xlsx | 0.906 |
| video-tutorial-indexer | GLM-5 | 1 | transcribee → speech-to-text | 0.843 |
| weighted-gdp-calc | Kimi K2.5 | 1, 2, 3 | excel → xlsx | 0.906 |

## Fixed preselection coverage trade-off (Table 30, Appendix J)
**Covers:** Appendix chunk: aggregate recall (all/any) by model — Appendix J, Table 30

> "Fixed coverage. Preselection reduces the executor's visible library but can remove a skill that becomes relevant later. Table 30 reports the average number of golden skills exposed to the executor, computed from the intersection of the selected set with task golden skills and averaged over task–"

Table 30: Fixed preselection trades reduced interference for missed golden-skill coverage. Method suffixes denote the number of added irrelevant skills.

| Setting | Avg. golden exposed | Pass@3 (%) |
|---|---|---|
| All golden, no preselection | 2.52 | 51.6 |
| Naive-10 | 2.52 | 54.3 |
| RAG-10 | 2.38 | 48.0 |
| LLM-10 | 2.21 | 52.4 |
| Hybrid-10 | 2.21 | 53.7 |
| RAG-100 | 2.21 | 49.6 |
| LLM-100 | 2.11 | 54.9 |
| Hybrid-100 | 2.10 | 50.0 |
| RAG-1000 | 1.85 | 46.5 |
| LLM-1000 | 1.78 | 51.6 |
| Hybrid-1000 | 1.97 | 52.8 |

## Routing-stage latency (Table 31)
**Covers:** Appendix chunk: aggregate recall (all/any) by model — routing-stage latency, Table 31

> "Routing-stage latency. We measure routing-stage latency on the adopted main-study tasks with the three open-weight models across all three runs. Routing-stage latency is the time from the start of preselection until the selected metadata is passed to the executor. For hybrid preselection, it covers query generation, query embedding and retrieval, and final LLM selection, but not the one-time construction of the skill embedding index. Environment setup, task execution, and verification are excluded."

> "The median delay increases from 8 to 19 seconds for LLM preselection and from 33 to 41 seconds for Hybrid as distractors grow from 10 to 1,000. Hybrid preselection makes two LLM calls (query generation and final selection), whereas LLM preselection makes one. Because the two methods were run at different times, these numbers reflect the API serving conditions of each period and are not a controlled latency comparison."

> "We do not report routing latency for RAG. It makes no generative selector call, and we embedded all skill metadata and task instructions in a single batch before running the experiments, so RAG preselection at run time reduces to a similarity lookup over precomputed vectors. Embedding calls are typically fast relative to LLM generation, but in a deployment that embeds each new task online, this step would add a small cost that our setup does not capture. Likewise, token savings need not translate into shorter end-to-end wall time, which also depends on task behavior, API latency, and environment operations. Practical deployments should weigh coverage and task success against the added routing delay, especially for interactive tasks."

Table 31: Observed routing-stage latency before task execution. P90 is the 90th percentile. The two methods were measured in separate experiment periods, so differences also reflect serving conditions.

| Method | s | Mean (s) | Median (s) | P90 (s) |
|---|---|---|---|---|
| LLM | 10 | 11.7 | 8.0 | 26 |
| LLM | 100 | 18.0 | 9.5 | 45 |
| LLM | 1000 | 35.4 | 19.0 | 73 |
| Hybrid | 10 | 38.9 | 33.0 | 75 |
| Hybrid | 100 | 43.7 | 37.0 | 89 |
| Hybrid | 1000 | 48.3 | 41.0 | 93 |

## Execution and routing algorithms (Appendix K)
**Covers:** Appendix chunk: aggregate recall (all/any) by model — Appendix K

> "The main text summarizes the execution protocol; this appendix spells out the steps. Algorithm 1 receives a task, a skill set, a preselector, and an execution model. Line 1 applies the preselector to decide which skills are exposed. Line 2 formats the exposed skill metadata, and Line 3 builds the initial model context. Lines 4–7 repeat model tool calls and append tool outputs to the context. Lines 8–9 run the verifier and return its result."

> "Algorithm 2 gives the hybrid preselection procedure. Line 1 generates multiple search queries from the task instruction. Line 2 embeds the skill metadata, and Line 3 initializes an empty candidate set. Lines 4–8 retrieve top unseen candidates for each generated query and merge them into one candidate pool. Lines 9–10 ask the final selector to choose from that candidate pool and return the selected skills."
