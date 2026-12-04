> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: Rank Instruction and Ablation Studies
**In one sentence:** This appendix gives the verbatim rank-stage instruction and ablation results showing the top-20 model×prompt ensemble beats single-model/single-prompt variants on PR curves and PR-AUC, with per-model, per-language, per-record-type, per-category, error-analysis, and hardware-cost breakdowns.
## Key points
- The rank-stage instruction asks for a 1–10 fit score for a text–keyword pair with no reasons, replying with only the number.
- On the dev-test set at F1-optimal calibration, top-20-ensemble reaches Precision 0.488 / Recall 0.459 / F1 0.420, ahead of one-prompt-all-models (0.492 / 0.414 / 0.407), one-model-all-prompts (0.481 / 0.407 / 0.393), and one-prompt-one-model (0.461 / 0.385 / 0.380).
- Figure 2 precision-recall curves show top-20-ensemble well above other strategies in high-precision and high-recall domains, but close at the F1-optimal point, suggesting good model/prompt selection but improvable weighting.
- Varying the LLMs adds more ensemble value than varying the prompts; Llama-3.1-70B gives highest recall across prompts, Mistral-family gives higher precision, and Teuken performs worst alone but still helps the ensemble probably due to its unique tokenizer.
- PR-AUC peaks at α = 0.2–0.3 for top20 (0.411) and favours relevance score when α < 0.5 versus ensemble score when α > 0.5, with top20 above 1M-1P, 1M-AP, and 1P-AM at every α.
- Test-set P5/R5/F15 varies by record type and language (e.g., Thesis 0.2912/0.3932/0.3346 vs Article 0.1108/0.2685/0.1569; de 0.2545/0.4787/0.3323 vs en 0.2307/0.4566/0.3065) and by subject category (Computer Science 0.531 down to History 0.322).
- Error analysis on n = 50 dev-test items and all computation on 2× Xeon Gold 6338T with 2× NVIDIA A100 80GB are reported, with per-model GPU-hours for the 27,987-document all-subjects test set.
---
## A.1.3 Instruction for rank
**Covers:** A.1.3 rank-stage instruction (verbatim)

Verbatim instruction used for the rank stage, given in German with English translation:

> Du erhälst einen Text und ein Schlagwort. Be-werte auf einer Skala von 1 bis 10, wie gut das Schlagwort zu dem Text passt. Nenne keine Be-gründungen. Gib nur die Zahl zwischen 1 und 10 zurück.
> You receive a text and a keyword. On a scale from 1 to 10, estimate how well the keyword fits to the text. Do not give reasons. Only reply with the number between 1 and 10.

## A.2 Ablation study: ensemble strategy
**Covers:** A.2 ensemble-strategy comparison, Figure 2 and Table 5

Strategies compared, complementing the top-20 set of models×prompt combinations as in Trad and Chehab (2024):

- top-20-ensemble: with varying models and prompts that generate candidates in the complete stage.
- one-model-all-prompts: all prompts are used with a single model.
- one-prompt-all-models: all models are used with a single prompt.
- one-prompt-one-model (Table 5 label).

Table 5 — Precision, recall, F1-score for F1-optimal calibration w.r.t. thresholding on confidence scores and limiting on rank, computed on dev-test set (doc-averages per Figure 2 caption):

| Ensemble Strategy | Precision | Recall | F1 |
|---|---|---|---|
| top-20-ensemble | 0.488 | 0.459 | 0.420 |
| one-model-all-prompts | 0.481 | 0.407 | 0.393 |
| one-prompt-all-models | 0.492 | 0.414 | 0.407 |
| one-prompt-one-model | 0.461 | 0.385 | 0.380 |

Figure 2 shows precision-recall curves for different model and prompt combinations, evaluated as doc-averages over the dev-test set. The text states the top-20-ensemble is well above the other strategies in the high precision as well as the high recall domain, but in the part of the curve where the F1-score is optimal the strategies are quite close so the added value of the ensemble is not as pronounced. Stated conclusions: selection of models and prompts is good (high precision and high recall in the extreme), but the weighting mechanism of the model-prompt combinations might be improved; varying the LLMs adds more value to the ensemble in contrast to varying the prompts.

## A.3 Ablation study: single model performances
**Covers:** A.3 single model×prompt results, Figure 3

Results are computed on the bare candidate sets suggested by the LLM and mapped to the vocabulary, with no ranking stage applied; Figure 3 shows the spread of precision and recall for the different model×prompt combinations on the dev-test sample. Reported observations:

- The most resource-intense model Llama-3.1-70B achieves highest recall with all prompts.
- Precision is not as high as with results from the Mistral family.
- The Teuken model performs generally worst.
- Even though a model-prompt combination may have low performance individually, it may still add value to an ensemble by providing a different suggestion set; for overall ensemble performance the Teuken model was still found useful, probably due to its unique tokenizer.

## A.4 Influence of α on PR-AUC
**Covers:** A.4 Table 6, α weighting relevance vs ensemble score

Table 6 reports PR-AUC scores on the dev-test set for different α values, where α determines if the final ranking relies more on the relevance score (α < 0.5) or the ensemble score (α > 0.5). Abbreviations: one-model-one-prompt (1M-1P), one-prompt-all-models (1M-AP sic / 1P-AM in table header), and top-20-ensemble (top20).

| α | 1M-1P | 1M-AP | 1P-AM | top20 |
|---|---|---|---|---|
| 0 | 0.239 | 0.285 | 0.297 | 0.301 |
| 0.1 | 0.235 | 0.344 | 0.373 | 0.402 |
| 0.2 | 0.235 | 0.345 | 0.377 | 0.411 |
| 0.3 | 0.235 | 0.344 | 0.375 | 0.411 |
| 0.4 | 0.234 | 0.340 | 0.369 | 0.408 |
| 0.5 | 0.232 | 0.335 | 0.366 | 0.405 |
| 0.6 | 0.232 | 0.333 | 0.363 | 0.402 |
| 0.7 | 0.231 | 0.330 | 0.359 | 0.397 |
| 0.8 | 0.230 | 0.327 | 0.355 | 0.394 |
| 0.9 | 0.229 | 0.324 | 0.350 | 0.391 |
| 1.0 | 0.170 | 0.312 | 0.328 | 0.384 |

## A.5 Comparing precision-recall balance among top five teams
**Covers:** A.5 Figure 4

Figure 4 shows the PR curves for the top five teams on the all-subjects task, plotting precision@k and recall@k along increasing k as reported in the shared task leaderboard.

## A.6 Results by language and record type
**Covers:** A.6 Table 7, test-set P5/R5/F15

Table 7: Metrics precision@5, recall@5 and F1@5 on the test set grouped by record type and language.

| Record Type | P5 | R5 | F15 |
|---|---|---|---|
| Article | 0.1108 | 0.2685 | 0.1569 |
| Book | 0.2396 | 0.4898 | 0.3218 |
| Conference | 0.2603 | 0.4561 | 0.3314 |
| Report | 0.2385 | 0.4784 | 0.3183 |
| Thesis | 0.2912 | 0.3932 | 0.3346 |

| Language | P5 | R5 | F15 |
|---|---|---|---|
| de | 0.2545 | 0.4787 | 0.3323 |
| en | 0.2307 | 0.4566 | 0.3065 |

The chunk also includes an Article-type example headed Chapter 29 Agriculture and economic development with a chapter abstract on agriculture, growth, linkages, rural education/nutrition evidence, and poverty alleviation, labelled Keywords: Landwirtschaftliche Betriebslehre (Agricultural economics), Agrarpolitik (Agricultural policy), Landwirtschaft (Agriculture), Wirtschaftstheorie (Economic theory).

## A.7 Qualitative ratings by subject category
**Covers:** A.7 Table 8, F1@5 by category

Table 8 shows the F1@5-score in the qualitative rating for each individual subject category:

| Subject Category | F1@5 |
|---|---|
| Architecture | 0.502 |
| Chemistry | 0.428 |
| Electrical Engineering | 0.389 |
| Material Science | 0.435 |
| History | 0.322 |
| Computer Science | 0.531 |
| Linguistics | 0.421 |
| Literature Studies | 0.356 |
| Mathematics | 0.343 |
| Economics | 0.486 |
| Physics | 0.357 |
| Social Sciences | 0.409 |
| Engineering | 0.352 |
| Traffic Engineering | 0.343 |

## A.8 Ablation study: error analysis
**Covers:** A.8 Table 9, n = 50 dev-test sample

In addition to quantitative results, n = 50 random items from the dev-test split were examined; results are in Table 9. As printed in the chunk:

| Gold | Found | Close | Not found Distant | Difficult |
|---|---|---|---|---|
| 140 | 86 (61.4%) | 20 (14.3%) | 34 (24.3%) | 44 (31.4%) |
| 26 | 10 (38.5%) | 6 (23.1%) | 10 (38.5%) | 17 (64.4%) |

## A.9 Hardware and resources
**Covers:** A.9 hardware and Table 10 GPU costs

All computations were run on internal hardware consisting of 2 x Intel(R) Xeon(R) Gold 6338T CPU @ 2.10GHz processors with two NVIDIA A100 GPUs (each 80GB RAM) attached. Table 10 shows GPU-hours consumed by generating suggestions for the all-subjects test set of 27,987 documents.

| Model Name | Size | GPUh | it/s |
|---|---|---|---|
| Llama-3.2-3B-Instruct | 3B | 2× 02:44 h | 2.84 |
| Llama-3.1-70B-Instruct | 70B | 2× 17:36 h | 0.44 |
| Mistral-7B-v0.1 | 7B | 2× 04:16 h | 1.82 |
| Mistral-7B-Instruct-v0.3 | 7B | 2× 03:50 h | 2.03 |
| Mixtral-8x7B-Instruct-v0.1 | 56B | 2× 06:28 h | 1.20 |
| OpenHermes-2.5-Mistral-7B | 7B | 2× 03:36 h | 2.16 |
| Teuken-7B-instruct-research-v0.4 | 7B | 2× 02:59 h | 2.61 |

Table 10 caption: number of model parameters, GPU hours and iterations per second for different models generating keywords in the complete stage; times measured for generating suggestions for all-subjects test set.

**Covers:** Appendix A.1.3–A.9 as present in chunk 06-a-1-3-instruction-for-rank-this-is.md (rank instruction; ensemble-strategy ablation with Table 5/Figure 2; single-model ablation with Figure 3; α/PR-AUC Table 6; top-five PR comparison Figure 4; language/record-type Table 7; category Table 8; error-analysis Table 9; hardware Table 10).
