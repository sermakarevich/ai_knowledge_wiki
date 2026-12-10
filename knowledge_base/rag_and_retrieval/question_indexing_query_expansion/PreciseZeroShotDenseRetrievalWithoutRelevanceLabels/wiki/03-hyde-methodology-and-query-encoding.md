> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# HyDE Methodology and Query Encoding
**In one sentence:** HyDE retrieves by inner-product between a hypothetical-query vector and all corpus document vectors from lossy encoder `f`, and implemented with InstructGPT plus Contriever it substantially improves zero-shot retrieval over Contriever/BM25 and rivals supervised fine-tuned models.
## Key points
- Retrieval computes inner product between `v̂qij` and the set of all document vectors `{f(d)|d ∈ Di}`, returning the most similar documents.
- The encoder function `f` serves as a lossy compressor outputting dense vectors where extra details are filtered and left out from the vector.
- This step grounds the hypothetical vector to the actual corpus and the real documents; the full HyDE system is illustrated in Figure 1.
- Implementation uses InstructGPT, a GPT-3 model from the instruct series (`text-davinci-003`; Ouyang et al. (2022)) and Contriever models (Izacard et al., 2021).
- Transfer baselines ContrieverFT and mContrieverFT are Contriever/mContriever fine-tuned on MS-MARCO via second-stage retrieval-specific pre-training (Lee et al., 2019) and rounds of fine-tuning (Qu et al., 2021), and should be considered empirical upper bounds.
- On web search (Table 1), HyDE reaches DL19 map 41.8 / nDCG@10 61.3 / recall@1k 88.0 and DL20 38.2 / 57.9 / 84.4, versus Contriever 24.0 / 44.5 / 74.6 and 24.0 / 42.1 / 75.4.
- On BEIR low-resource tasks (Table 2), HyDE improves Contriever across the board and loses to BM25 on only one dataset, TREC-Covid, by a tiny 0.2 margin, while underlying Contriever underperforms by more than 50% there.
- On Mr.Tydi MRR@100 (Table 3), HyDE scores Swahili 41.7 / Korean 30.6 / Japanese 30.7 / Bengali 41.3, best without relevance judgments except Bengali where BM25 scores 41.8.
---
## Retrieval by inner product and grounding
**Covers:** Section 3 tail–Figure 1

Inner product is computed between `v̂qij` and the set of all document vectors `{f (d)|d ∈ Di }`. The most similar documents are retrieved.

Verbatim claims:

> "encoder function f serves as a lossy compressor that outputs dense vectors, where the extra details are filtered and left out from the vector."

> "It further grounds the hypothetical vector to the actual corpus and the real documents."

> "The full HyDE system is illustrated in Figure 1."

## Experiments — setup and implementation
**Covers:** Section 4–4.1 Setup

Implementation:

> "We implement HyDE using InstructGPT, a GPT-3 model from the instruct series (text-davinci-003; Ouyang et al. (2022)) and Contriever models (Izacard et al., 2021)."

Baselines named in chunk:

- For multilingual, the mDPR model from Mr.Tydi paper and MS-MARCO fine-tuned mBERT and XLM-R from the Contriever paper.
- State-of-the-art transfer learning models: Contriever and mContriever fine-tuned on MS-MARCO, denoted ContrieverFT and mContrieverFT.
- Verbatim: "These models have run through the state-of-the-art retrieval model training pipeline that involves second-stage retrieval-specific pre-training (Lee et al., 2019) and a few rounds of fine-tuning (Qu et al., 2021); they should be considered empirical upper bounds."

## Web search
**Covers:** Section 4.2, Table 1

> "In Table 1, we show retrieval results on TREC DL19 and TREC DL20. We see HyDE bring sizable improvements to Contriever across the board for both precision-oriented and recall metrics."

> "While unsupervised Contriever can underperform the classical BM25 approach, HyDE outperforms BM25 by large margins."

Table 1: Results for web search on DL19/20. Best performing w/o relevance and overall system(s) are marked bold. DPR, ANCE and ContrieverFT are in-domain supervised models that are finetuned on MS MARCO training data.

|  | DL19 map | DL19 nDCG@10 | DL19 recall@1k | DL20 map | DL20 nDCG@10 | DL20 recall@1k |
|---|---|---|---|---|---|---|
| w/o relevance judgement |  |  |  |  |  |  |
| BM25 | 30.1 | 50.6 | 75.0 | 28.6 | 48.0 | 78.6 |
| Contriever | 24.0 | 44.5 | 74.6 | 24.0 | 42.1 | 75.4 |
| HyDE | 41.8 | 61.3 | 88.0 | 38.2 | 57.9 | 84.4 |
| w/ relevance judgement |  |  |  |  |  |  |
| DPR | 36.5 | 62.2 | 76.9 | 41.8 | 65.3 | 81.4 |
| ANCE | 37.1 | 64.5 | 75.5 | 40.8 | 64.6 | 77.6 |
| ContrieverFT | 41.7 | 62.1 | 83.6 | 43.6 | 63.2 | 85.8 |

Comparison to fine-tuned models in chunk:

> "HyDE remains competitive even when compared to fine-tuned models. Note that TREC DL19/20 are search tasks defined on MS-MARCO and there, all the fine-tuned models are richly supervised."

> "On TREC DL19, HyDE shows comparable map and ndcg@10 to ContrieverFT and best recall@1k."

> "On DL20, HyDE gets around 10% lower map and ndcg@10 than ContrieverFT and similar recall@1k."

> "The ANCE model shows better ndcg@10 numbers than HyDE but lower recall, suggesting it may be biased to a subset of queries and/or relevant documents."

## Low-resource retrieval
**Covers:** Section 4.3, Table 2

> "In Table 2, we show retrieval results on low-resource tasks from BEIR. Similar to web search, HyDE again brings sizable improvements to Contriever across the board in terms of both ndcg and recall."

Table 2: Low resource tasks from BEIR. Best performing w/o relevance and overall system(s) are marked bold.

nDCG@10:

|  | Scifact | Arguana | Trec-Covid | FiQA | DBPedia | TREC-NEWS |
|---|---|---|---|---|---|---|
| w/o relevance judgement |  |  |  |  |  |  |
| BM25 | 67.9 | 39.7 | 59.5 | 23.6 | 31.8 | 39.5 |
| Contriever | 64.9 | 37.9 | 27.3 | 24.5 | 29.2 | 34.8 |
| HyDE | 69.1 | 46.6 | 59.3 | 27.3 | 36.8 | 44.0 |
| w/ relevance judgement |  |  |  |  |  |  |
| DPR | 31.8 | 17.5 | 33.2 | 29.5 | 26.3 | 16.1 |
| ANCE | 50.7 | 41.5 | 65.4 | 30.0 | 28.1 | 38.2 |
| ContrieverFT | 67.7 | 44.6 | 59.6 | 32.9 | 41.3 | 42.8 |

Recall@100:

|  | Scifact | Arguana | Trec-Covid | FiQA | DBPedia | TREC-NEWS |
|---|---|---|---|---|---|---|
| w/o relevance judgement |  |  |  |  |  |  |
| BM25 | 92.5 | 93.2 | 49.8 | 54.0 | 46.8 | 44.7 |
| Contriever | 92.6 | 90.1 | 17.2 | 56.2 | 45.3 | 42.3 |
| HyDE | 96.4 | 97.9 | 41.4 | 62.1 | 47.2 | 50.9 |
| w/ relevance judgement |  |  |  |  |  |  |
| DPR | 72.7 | 75.1 | 21.2 | 34.2 | 34.9 | 21.5 |
| ANCE | 81.6 | 93.7 | 45.7 | 58.1 | 31.9 | 39.8 |
| ContrieverFT | 94.7 | 97.7 | 40.7 | 65.6 | 54.1 | 49.2 |

Verbatim analysis:

> "HyDE is only outperformed by BM25 on one dataset, TREC-Covid but with a tiny 0.2 margin; in comparison, the underlying Contriever underperforms by more than 50%."

> "We also observe HyDE demonstrates strong performance compared to fine-tuned models. HyDE generally shows better performance than ANCE and DPR, even though the two are fine-tuned on MS-MARCO and ANCE also involves some sophisticated hard negative techniques."

> "ContrieverFT shows performance advantages on FiQA and DBPedia. These involve retrieval of financial posts or entities respectively. We believe the performance difference can be attributed to the"

## Multilingual and generator/encoder variation (as present in chunk)
**Covers:** Table 3 and adjacent nDCG@10 table fragment

Table 3: MRR@100 on Mr.Tydi. Best performing w/o relevance and overall system(s) are marked bold.

|  | Swahili | Korean | Japanese | Bengali |
|---|---|---|---|---|
| w/o relevance judgement |  |  |  |  |
| BM25 | 38.9 | 28.5 | 21.2 | 41.8 |
| mContriever | 38.3 | 22.3 | 19.5 | 35.3 |
| HyDE | 41.7 | 30.6 | 30.7 | 41.3 |
| w/ relevance judgement |  |  |  |  |
| mDPR | 7.3 | 21.9 | 18.1 | 25.8 |
| mBERT | 37.4 | 28.1 | 27.1 | 35.1 |
| XLM-R | 35.1 | 32.2 | 24.8 | 41.7 |
| mContrieverFT | 51.2 | 34.2 | 32.4 | 42.3 |

Co-occurring nDCG@10 fragment on DL19/DL20 by generator and encoder (columns DL19, DL20):

| Model | DL19 | DL20 |
|---|---|---|
| Contriever | 44.5 | 42.1 |
| ContrieverFT | 62.1 | 63.2 |
| HyDE w/ Contriever w/ Flan-T5 (11b) | 48.9 | 52.9 |
| HyDE w/ Contriever w/ Cohere (52b) | 53.8 | 53.8 |
| HyDE w/ Contriever w/ GPT (175b) | 61.3 | 57.9 |
| HyDE w/ ContrieverFT w/ Flan-T5 (11b) | 60.2 | 62.1 |
| HyDE w/ ContrieverFT w/ Cohere (52b) | 61.4 | 63.1 |
| HyDE w/ ContrieverFT w/ GPT (175b) | 67.4 | 63.5 |

**Covers:** HyDE methodology tail through Experiments Sections 4–4.3, Tables 1–3 and adjacent generator/encoder table fragment as present in chunk 03-inner-product-is-computed-between-v-qij
