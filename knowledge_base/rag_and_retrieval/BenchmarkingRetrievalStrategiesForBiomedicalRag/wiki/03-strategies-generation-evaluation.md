> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Results: Per-Metric Scores, Rankings, and Tradeoffs (n = 250)

**In one sentence:** Every RAG strategy beats no-context on answer relevancy (0.658–0.701 vs. 0.287), with Cross-Encoder Reranking leading on composite score (0.827) via top contextual precision (0.852) while Dense leads recall (0.887), MMR pays a steep recall penalty for diversity, and faithfulness is uniformly high but artificially near-perfect for no-context.

## Key points
- All experiments ran locally on a MacBook Pro with Apple M4 Max; total OpenAI API cost across all five strategies plus no-context baseline was ~$11.00 USD, with ~5.5 hours end-to-end wall-clock time, mostly DeepEval metric-computation API latency.
- Every RAG strategy scores markedly higher than the no-context ablation on answer relevancy (0.658–0.701 vs. 0.287), "confirming that retrieval provides a measurable benefit in this domain."
- Composite score (unweighted mean of four metrics): Cross-Encoder Reranking 0.827, Dense Vector Search (k-NN) 0.822, Hybrid BM25 + Dense 0.820, Maximal Marginal Relevance 0.787, Multi-Query Expansion 0.772, No Context (Parametric) 0.316.
- Contextual precision leader is Cross-Encoder Reranking at 0.852 [0.818, 0.885]; Multi-Query Expansion is the outlier at 0.671 [0.630, 0.709], ~18 points below the top and outside every other strategy's confidence interval, while MMR (0.824), Hybrid (0.817), and Dense (0.809) cluster with overlapping intervals.
- Contextual recall leader is Dense Vector Search at 0.887 [0.856, 0.921], followed by Hybrid 0.874 [0.839, 0.907]; Cross-Encoder (0.852) and Multi-Query (0.839) form a middle tier, and MMR is lowest at 0.775 [0.728, 0.813].
- Precision–recall tradeoffs vs. Dense baseline (0.809 precision / 0.887 recall): Cross-Encoder gains +0.043 precision at −0.035 recall cost; MMR gains +0.015 precision at −0.112 recall cost at default lambda 0.5, described as "a poor trade."
- Faithfulness is uniformly high across RAG strategies (0.893–0.902, overlapping intervals, differences of −0.004 to +0.005 vs. Dense baseline 0.897) while no-context records 0.978, which "is a measurement artifact rather than a genuine result" because DeepEval scores absence of contradiction with provided context.
- Answer relevancy spans 0.658 (MMR [0.620, 0.692]) to 0.701 (Cross-Encoder [0.669, 0.737]) with Cross-Encoder gaining +0.006 and MMR losing −0.037 vs. Dense baseline (0.695); no-context answers are "syntactically coherent but generically biomedical" and fail to address the specific question.

---

## Experimental setup note

**Covers:** Setup fragment + Section 5 overview (Table 2, Figures 1–2)

- Temperature is requested through the framework's configuration rather than direct API calls.
- Hardware: MacBook Pro with Apple M4 Max chip, run locally.
- Cost: approximately $11.00 USD total OpenAI API cost across all five strategies and the no-context baseline.
- Time: approximately 5.5 hours end-to-end (embedding construction, retrieval, generation, evaluation), majority from API latency during DeepEval metric computation.

## Overall results (Table 2, Figures 1–2)

| Strategy | Ctx. Prec. | Ctx. Recall | Faithful. | Ans. Relev. | Composite |
| --- | --- | --- | --- | --- | --- |
| Dense Vector Search (k-NN) | 0.809 [0.766, 0.846] | 0.887 [0.856, 0.921] | 0.897 [0.875, 0.918] | 0.695 [0.661, 0.726] | 0.822 |
| Hybrid BM25 + Dense | 0.817 [0.782, 0.853] | 0.874 [0.839, 0.907] | 0.893 [0.870, 0.914] | 0.696 [0.664, 0.731] | 0.820 |
| Cross-Encoder Reranking | 0.852 [0.818, 0.885] | 0.852 [0.814, 0.889] | 0.902 [0.879, 0.922] | 0.701 [0.669, 0.737] | 0.827 |
| Multi-Query Expansion | 0.671 [0.630, 0.709] | 0.839 [0.804, 0.877] | 0.897 [0.876, 0.917] | 0.680 [0.647, 0.714] | 0.772 |
| Maximal Marginal Relevance | 0.824 [0.788, 0.859] | 0.775 [0.728, 0.813] | 0.893 [0.871, 0.913] | 0.658 [0.620, 0.692] | 0.787 |
| No Context (Parametric) | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.978 [0.965, 0.990] | 0.287 [0.246, 0.329] | 0.316 |

- Table 2 reports mean metric scores with 95% confidence intervals (n = 250); composite is the unweighted mean of all four metrics (RAG strategies only).
- Table note: "No-context faithfulness is high by construction: DeepEval scores faithfulness against retrieved context; with no context provided, there is no material for the model to contradict."
- Figure 1 (Strategy Performance Matrix): each cell shows mean score and within-column rank (#1 = best); colour encodes delta vs. Dense baseline (red = above, blue = below). Cross-Encoder ranks #1 in contextual precision (0.852) and answer relevancy (0.701); Dense ranks #1 in contextual recall (0.887); No-Context ranks #1 in faithfulness by construction (0.978) but last on all retrieval-dependent metrics.
- Figure 2 (metric contributions to composite, each 1/4 weight): Cross-Encoder 0.827, Dense 0.822 (dotted vertical baseline), Hybrid 0.820, MMR 0.787, Multi-Query 0.772, No Context 0.316; segments are Contextual Precision (blue), Contextual Recall (orange), Faithfulness (green), Answer Relevancy (purple).

## 5.1 Contextual Precision

- Cross-Encoder Reranking highest at 0.852 [0.818, 0.885]; Multi-Query outlier at 0.671 [0.630, 0.709]; MMR 0.824, Hybrid 0.817, Dense 0.809 with overlapping intervals, so "prevents any strong ordering claim beyond the Cross-Encoder's superiority."
- Hypothesis for Multi-Query failure: "the three LLM-generated paraphrases often retrieve thematically adjacent but query-specific irrelevant passages, which then enter the merged context without a reranking step to filter them"; cross-variant frequency ranking for deduplication "does not distinguish between truly relevant passages and passages that are generically popular across semantically broad paraphrases."

## 5.2 Contextual Recall

- Dense 0.887 [0.856, 0.921] leads; Hybrid 0.874 [0.839, 0.907] close behind; Cross-Encoder 0.852 [0.814, 0.889] and Multi-Query 0.839 [0.804, 0.877] middle tier; MMR 0.775 [0.728, 0.813] steepest penalty, "a direct consequence of its diversity objective: by actively suppressing semantically similar passages, it occasionally excludes passages that contain complementary evidence for the same question."
- Figure 3 deltas vs. Dense baseline: precision baseline 0.809 (Cross-Encoder +0.043; Multi-Query −0.138); recall baseline 0.887 (all decline; MMR −0.112); faithfulness baseline 0.897 (range −0.004 to +0.005); answer relevancy baseline 0.695 (Cross-Encoder +0.006; MMR −0.037).

## 5.3 Faithfulness

- RAG range 0.893–0.902 with no statistically distinguishable differences; Cross-Encoder highest mean 0.902 [0.879, 0.922]; Multi-Query statistically indistinguishable from Dense (both 0.897).
- No-context 0.978 is an artifact: "DeepEval evaluates faithfulness as the absence of claims that contradict the provided context; with no context, there is nothing to contradict, and the score defaults to near-perfect." Hence "faithfulness alone is an unreliable quality signal for RAG systems—it must be read alongside answer relevancy."
- Practical finding: "a well-designed grounding prompt can maintain faithfulness even when retrieved context quality varies," because the generation prompt "explicitly instructs the model to use only retrieved passages and to flag insufficient evidence" and is "effective at suppressing hallucination regardless of which retrieval strategy supplies the context."

## 5.4 Answer Relevancy

- Widest spread: 0.658 (MMR) to 0.701 (Cross-Encoder); all RAG dramatically above no-context 0.287, so "the primary driver of answer relevancy is retrieval quality rather than the model's parametric knowledge."
- MMR 0.658 [0.620, 0.692] reflects "diversity-first design: by pulling in passages that cover different aspects of a topic, it sometimes introduces context about adjacent concepts that shifts the generated answer away from the specific question"; Figure 4 radar chart shows this asymmetry, with Cross-Encoder largest total area (precision advantage 0.852), Multi-Query most asymmetric (weakest precision 0.671), MMR lowest recall (0.775) and relevancy (0.658), and No-Context near-zero on precision and recall.
- "Whether this diversity is a feature or a bug depends on the use case—for exploratory biomedical queries it may be desirable, while for precision-critical clinical questions it is a liability."

**Covers:** Chunk 03 source pp. 7–9, Sections 5–5.4 (Table 2, Figures 1–4, setup cost/time/hardware fragment)
