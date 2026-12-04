[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Label Hierarchy, Few-Shot Behavior, Errors, and Costs
**In one sentence:** Manually constructed label-hierarchy info substantially boosts zero-shot F1, five-shot demonstrations help mainly Limaye and the smaller Llama-8B model due to higher demonstration similarity, errors are long-tail with a Photograph/URL confusion limiting few-shot gains to 0.9% F1 on SOTAB V2, and self-consistency and 5-shot prompting multiply token usage and cost for little F1 improvement.
## Key points
- Adding manually constructed hierarchy information without using ground truth (denoted `-hier`) increases F1 by 3.3–16.8% in the zero-shot setting for all models, with larger increases (>10% F1) for Llama-8B and gpt-4o.
- In the few-shot case the hierarchy benefit shrinks to an additional 1.3–3.2% F1.
- In SOTAB V2 and WikiTURL, 5 demonstrations improve the smaller Llama-8B model over zero-shot, but for larger models F1 is either similar or less than zero-shot; in Limaye, 5-shot raises F1 to around 90% in all cases.
- The different few-shot behavior is attributed to demonstration similarity: average cosine similarity of test tables to the 5 selected demonstrations is 0.755 in Limaye versus 0.654 in SOTAB V2 and 0.648 in WikiTURL.
- Self-consistency prompting gives similar results to zero-shot prompting in most cases, but requires 3 runs so inference tokens are 3 times higher.
- Error analysis on SOTAB V2 for gpt-4o shows a long-tail distribution where 90% of labels have 5 or fewer errors; 10 of 50 labels have >5 errors in zero-shot, falling to 6 labels in few-shot, with 7 of 10 improved by five-shot prompting.
- The Photograph label increases from 1 to 14 errors (+13) in the five-shot scenario because embedding-based retrieval picked URL columns instead of Photograph columns, confusing URL-image columns with the URL label and leaving the final zero-shot vs few-shot gap at only 0.9% F1.
- For gpt-4o, 5-shot token usage rises by at least 1.3 times while F1 shows only small increases/decreases in two of three datasets for larger models, and self-consistency is inefficient in both cost and F1.
---
## Hierarchy prompting
**Covers:** Type hierarchy handling and manual label mapping.

> "follow a hierarchy, therefore we manually construct a label hierarchy without using the ground truth, and experiment by including this hierarchy information in the prompts. In the table, we denote with -hier the results of adding the hierarchy information in the prompt."

- Zero-shot: large increases of 3.3–16.8% in F1 score for all models; larger increases (>10% F1) for Llama-8B and gpt-4o.
- Few-shot: increase becomes smaller, with an additional 1.3–3.2% F1.

## Few-shot vs zero-shot pattern and demonstration similarity

> "A general pattern that we observe is that in SOTAB V2 and WikiTURL, including 5 demonstrations improves the performance of the smaller Llama-8B model over the zero-shot scenario."

- Larger models fed the same demonstrations: F1 score is either similar or less than the zero-shot scenario on SOTAB V2 and WikiTURL.
- Limaye: in all cases 5-shot F1 increases to around 90%.
- Explanation tested: average cosine similarity of the demonstrations included in prompts:
  - Limaye: 0.755
  - SOTAB V2: 0.654
  - WikiTURL: 0.648
- Claim: "This smaller similarity could be the reason of the smaller increases of few-shot prompting for the SOTAB V2 and WikiTURL datasets."

## Self-consistency prompting

> "Regarding self-consistency prompting, we notice that in most cases we have similar results to zero-shot prompting."

## Error analysis — SOTAB V2, gpt-4o, 0-shot vs 5-shot

Table 4: SOTAB V2 labels with more than 5 errors for 0 and 5-shot prompting for gpt-4o, and their difference (Δ0-shot).

| Label | 0-shot | 5-shot | Δ0-shot |
|---|---|---|---|
| Mass | 25 | 3 | -22 |
| Distance | 20 | 9 | -11 |
| Number | 13 | 9 | -4 |
| weight | 11 | 12 | +1 |
| ItemList | 10 | 1 | -9 |
| Time | 10 | 5 | -5 |
| Energy | 9 | 5 | -4 |
| ProductModel | 7 | 7 | 0 |
| uniText | 7 | 9 | +2 |
| QuantitativeValue | 6 | 2 | -4 |
| Photograph | 1 | 14 | +13 |

- Errors have a long-tail distribution, where 90% of the labels have 5 or less errors.
- Zero-shot: 10 labels out of 50 where gpt-4o made more than 5 errors; few-shot: this number falls to 6 labels.
- Comparing both methods: 7 labels out of 10 are improved with five-shot prompting.
- Photograph increase (1 to 14 errors) "makes the final difference between both methods only 0.9% F1."
- Mechanism: "The Photograph label which is used to annotate columns that include URLs pointing to images, are confused with the label URL. The demonstrations in the prompts did not help the LLM as the embedding based search for similar columns picked URL columns instead of Photograph columns to show as demonstrations."
- Full set of errors reported in repository.

## Costs — Table 3 (gpt-4o)

Table 3: Number of inference tokens (Inference) and costs (Infer. Cost), and annotation cost per column (Cost/Column) of baselines for gpt-4o.

| Dataset | 0-shot | self-cons. | 5-shot |
|---|---|---|---|
| SOTAB V2 Inference | 270K | 810K | 1,047K |
| SOTAB V2 Infer. Cost | $0.87 | $2.61 | $2.73 |
| SOTAB V2 Cost/Column | $0.001 | $0.004 | $0.004 |
| Limaye Inference | 33K | 99K | 90K |
| Limaye Infer. Cost | $0.09 | $0.28 | $0.23 |
| Limaye Cost/Column | $0.0008 | $0.002 | $0.002 |
| WikiTURL Inference | 476K | 1,428K | 625K |
| WikiTURL Infer. Cost | $1.29 | $3.89 | $1.63 |
| WikiTURL Cost/Column | $0.001 | $0.003 | $0.002 |

- Reported: total number of (input) tokens for annotating all test tables, total inference cost for gpt-4o-2024-08-06 where input tokens without prompt caching are priced at $2.5/1M tokens (as of January 2025), and inference cost per single annotated column.
- F1 perspective: "self-consistency and zero-shot prompting have small differences between them, but on the token perspective, as self-consistency consists of running the LLMs 3 times, the inference tokens are also 3 times higher, making this technique not efficient in both cost and F1 score."
- 5-shot: "small increases/decreases in F1 score in two out of three datasets for the larger models while the token usage increases by at least 1.3 times."

## Transition to self-refinement via knowledge generation prompting

> "Liu et al. [32] introduce the concept of generated knowledge prompting, where knowledge facts are generated for commonsense tasks to aid in the generation of the answer by the LLM."

- Chunk introduces Section 5, Self-Refinement via Knowledge Generation Prompting: augmenting prompts with generated label definitions.
- Definition given: "A label definition is one or more sentences that describe the meaning of a label in the dataset vocabulary and what values it can be used to annotate."
- Motivation: "The labels can have different, more specific meanings in different datasets influenced by the annotators' guidelines used to create the dataset. These specific meanings can be unknown to the LLMs."
- Goal stated: "Motivated by the idea that we can guide the generation of the annotation based on the specific meaning of a label in a dataset, we test augmenting our prompts with generated label definitions."

**Covers:** Type hierarchy handling and manual label mapping.
