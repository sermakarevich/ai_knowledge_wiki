[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Detailed Label Results (Table 12): SOTAB V2 Errors, Cost Analysis, and Conclusions
**In one sentence:** Refined definitions cut errors on the worst SOTAB V2 labels to reach 91.8% F1, and cost analysis shows refined knowledge prompting is cheaper in total for small datasets while fine-tuned 0-shot is cheaper per column and wins at scale.
## Key points
- Table 12 on fine-tuned gpt-4o shows Duration errors fall from 21 to 0 (Δ −21), the largest drop among labels with more than 5 errors.
- Identifier falls from 11 to 8 (Δ −4), weight from 13 to 11 (Δ −2), and unitCode from 9 to 8 (Δ −1), while QuantitativeValue is flat at 10 to 10 (Δ 0).
- The error reductions bring a 4% increase on SOTAB V2 to 91.8% F1, with fewer false positives because refined definitions make the model predict fewer labels per column.
- On WikiTURL the same pattern yields a 2.9% increase in Hamming Score and in F1 score, and all of the top-6 most-error labels improve with refined definitions.
- Table 13 Cost/Column is $0.002 for fine-tuned 0-shot on both datasets versus $0.007 (refined) and $0.009 (comparative) on SOTAB V2, and $0.020 (refined) and $0.023 (comparative) on WikiTURL.
- Knowledge prompting with refined definitions has lower total cost than the fine-tuning scenario for SOTAB V2 and WikiTURL, but fine-tuned 0-shot becomes cheaper when a dataset exceeds 94009 columns.
- The highest F1 in the fine-tuning scenario for both datasets comes from testing fine-tuned models with error-based definitions-augmented prompts, with refined definitions the most efficient token-wise and performance-wise versus comparative definitions.
---
## Table 12: SOTAB V2 labels with more than 5 errors
**Covers:** Table 12: SOTAB V2 labels with more than 5 errors for fine-tuned models (ft-0-shot vs ft-refined on gpt-4o)

Table 12: SOTAB V2 labels with more than 5 errors for the fine-tuned models tested with 0-shot and knowledge prompting with refined definitions on gpt-4o.

| Label | ft-0-shot | ft-refined | Δft-0-shot |
|---|---|---|---|
| Duration | 21 | 0 | −21 |
| weight | 13 | 11 | −2 |
| Identifier | 11 | 8 | −4 |
| QuantitativeValue | 10 | 10 | 0 |
| unitCode | 9 | 8 | −1 |

> "Overall, these improvements in the number of errors brings the 4% increase to the SOTAB V2 dataset, bringing the F1 score to 91.8%."

> "For WikiTURL, we observe similar patterns as in the non-fine-tuning scenario. We have less false positives when we use the refined definitions as the model does not predict as many labels per column as with zero-shot prompting, which brings an increase of 2.9% in Hamming Score and in the F1 score. Out of 6 labels with most errors, all of them improve when using refined definitions."

## Costs and Table 13 token usage
**Covers:** Costs; Table 13 SOTAB V2 and WikiTURL token usage for gpt-4o fine-tuning scenario (zero-shot vs error-based definitions)

Table 13: SOTAB V2 and WikiTURL token usage analysis for the gpt-4o model for fine-tuning scenario tested with zero-shot prompting and with error-based definitions.

| Dataset |  | 0-shot | refined | comp. |
|---|---|---|---|---|
| SOTAB V2 | FT | 1,895K | 1,895K | 1,895K |
|  | Generation | − | 928K | 385K |
|  | Inference | 268K | 1,023K | 1,383K |
|  | FT Cost | $47.4 | $47.4 | $47.4 |
|  | Gener. Cost | − | $3.48 | $1.45 |
|  | Infer. Cost | $1.28 | $3.90 | $5.26 |
|  | Cost/Column | $0.002 | $0.007 | $0.009 |
|  | F1 | 87.8 | 91.8 | 90.0 |
| WikiTURL | FT | 801K | 801K | 801K |
|  | Generation | − | 2,912K | 626K |
|  | Inference | 473K | 3,799K | 4,457K |
|  | FT Cost | $20.0 | $20.0 | $20.0 |
|  | Gener. Cost | − | $10.9 | $2.35 |
|  | Infer. Cost | $1.88 | $14.3 | $16.8 |
|  | Cost/Column | $0.002 | $0.020 | $0.023 |
|  | HS | 67.4 | 70.3 | 71.0 |

> "The generation tokens include the tokens used for generating/refining the definitions as well as classifying the validation set. The inference tokens include the tokens used to classify the test set, while the fine-tuning tokens include the total tokens used in fine-tuning."

> "The cost of fine-tuning the model is $25/1M training tokens and the usage of the fine-tuned gpt-4o model is $3.75/1M tokens (as of January 2025). The Cost/Column denotes the inference cost per annotation."

## Fine-tuning or knowledge prompting without fine-tuning?
**Covers:** Comparison of previous methods from Table 8 to the 0-shot fine-tuning scenario

> "Comparing the previous methods from Table 8 to the 0-shot fine-tuning scenario, we can see that using knowledge prompting with refined definitions in a non-fine-tuning scenario has a lower total cost for SOTAB V2 and WikiTURL than the fine-tuning scenario."

> "However, the cost per column of the 0-shot fine-tuning scenario which is 0.002 for both datasets is lower than the cost per column of the refined definitions which stands at 0.007 and 0.016 for SOTAB V2 and WikiTURL respectively (from Table 8)."

> "We can conclude from this that in scenarios with small datasets such as SOTAB V2 and WikiTURL, knowledge prompting is more efficient cost-wise and performance-wise reaches a similar score to fine-tuning. In scenarios with a large amount of tables and columns, 0-shot fine-tuning becomes more efficient. For example, if the amount of columns in a dataset exceeds 94009, the fine-tuning scenario becomes the cheaper of the two options."

## Zero-shot or Knowledge Prompting when using fine-tuned models?
**Covers:** Which prompt wins on fine-tuned models; refined vs comparative definitions

> "The highest F1 scores in the fine-tuning scenario for both SOTAB V2 and WikiTURL are reached when fine-tuned models are tested using error-based definitions-augmented prompts."

> "The sets of comparative and refined definitions have a small difference in F1 score between them, however from the inference cost we can conclude that refined definitions are the most efficient token-wise and performance-wise between them."

> "The cost per annotated column is also higher for comparative definitions, which means that in applications with large amount of tables, this method is more expensive."

## Conclusion
**Covers:** Section 8 Conclusion

> "In this paper, we aim to evaluate knowledge generation and self-refining strategies for LLM-based CTA. The methods that we test include generation of label definitions with knowledge prompting, self-correction and self-refining generated label definitions."

> "We conclude that there is no best strategy and the best performing method depends on the dataset/model combination."

> "We show that generated definitions increase the F1 score of the models in 11 out of 12 cases by an average of 2.4% compared to zero-shot prompting, while using our error-based self-refinement method to enhance definitions brings an additional average increase of 3.9% in 10 out of 12 cases."

> "In our fine-tuning setup, we test integrating the label definitions into the fine-tuning process and find that this integration can bring an average increase of 2% to the Llama models."

> "We further conclude that fine-tuning the LLMs is more efficient for use cases requiring a large amount of tables to be annotated (>9000 columns) compared to using knowledge prompting with refined definitions in the non-fine-tuning scenario."

> "The ability of the LLMs for self-correction proved useful for the large gpt-4o model when paired with error-based definitions. For the other models and for zero-shot prompting the results were not consistent and the additional self-correction step mostly harmed the performance of the model."

> "Finally, using the fine-tuned models in combination with the self-refinement method, increased the F1 score of two datasets on the gpt-4o model by at least 3% compared to zero-shot prompting the fine-tuned model."
