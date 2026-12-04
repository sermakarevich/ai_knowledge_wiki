> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Model Comparison across SOTAB V2 and WikiTURL (Llama-8B/70B, GPT-mini)
**In one sentence:** Fine-tuning brings large F1 gains on SOTAB V2 and WikiTURL (up to +32.3%), multi-task sets add ~2% for Llama models, and error-based comparative/refined definitions further lift the large gpt-4o model by at least 3% while mostly not helping smaller already fine-tuned models.
## Key points
- Fine-tuning all models and testing with zero-shot prompting raises F1 by +6.3% to +32.3% across both datasets, with the largest gains (>20%) on the Llama-8B model on both datasets.
- On WikiTURL with gpt-4o, fine-tuning improves F1 by only +1.1%, attributed in the chunk to the multi-label problem where training-set label combinations differ from the test set.
- For Llama models, multi-task fine-tuning adds on average ~2% F1 over simple fine-tuning on both datasets (e.g., SOTAB V2 Ll-70B 86.4 → 87.8; WikiTURL Ll-70B 64.3 → 66.4).
- Using definitions as explanations in the fine-tuning-with-definitions set hurts performance versus simple fine-tuning (e.g., SOTAB V2 Ll-8B 77.9 → 71.4; Ll-70B 86.4 → 85.4).
- Fine-tuning gpt-mini on the multi-task set does not improve and can harm performance, as seen on WikiTURL, so only simple fine-tuning is run with the large gpt-4o model.
- Knowledge prompting on the best fine-tuned model helps the large gpt-4o model by at least 3% F1 on both datasets with error-based comparative and refined definitions (SOTAB V2 87.8 → 90.0/91.8; WikiTURL 71.1 → 74.1/74.0).
- The same additional definitions mostly do not change smaller fine-tuned models, interpreted as the models having already gained vocabulary knowledge from fine-tuning — except small fine-tuned 8B on WikiTURL with comparative definitions (62.5 → 70.1 F1), matching simple fine-tuned gpt-4o performance.
---
## Fine-tuning results — Table 11 (zero-shot test)
**Covers:** SOTAB V2 / WikiTURL results for Ll-8B, Ll-70B, gpt-mini, gpt-4o

| Setup | SOTAB V2 Ll-8B F1 | SOTAB V2 Ll-70B F1 | SOTAB V2 gpt-mini F1 | SOTAB V2 gpt-4o F1 | WikiTURL Ll-8B F1 / HS | WikiTURL Ll-70B F1 / HS | WikiTURL gpt-mini F1 / HS | WikiTURL gpt-4o F1 / HS |
|---|---|---|---|---|---|---|---|---|
| simple fine-tuning | 77.9 | 86.4 | 87.0 | 87.8 | 62.5 / 57.8 | 64.3 / 61.1 | 67.3 / 64.1 | 71.1 / 67.4 |
| fine-tuning-with-definitions | 71.4 | 85.4 | - | - | 60.0 / 57.4 | 64.0 / 61.1 | - / - | - / - |
| multi-task fine-tuning | 77.3 | 87.8 | 87.0 | - | 64.1 / 60.0 | 66.4 / 63.0 | 64.4 / 61.2 | - / - |
| multi-task-with-demonstrations | 80.7 | 86.9 | - | - | 63.1 / 59.2 | 60.2 / 57.3 | - / - | - / - |
| Δ 0-shot (not fine-tuned) | +24.7 | +20.4 | +17.6 | +6.9 | +32.3 / +34.5 | +9.1 / +10.5 | +6.3 / +12.9 | +1.1 / +4.2 |
| fine-tuned + comparative defs | 80.8 | 85.8 | 89.1 | 90.0 | 70.1 / 66.1 | 65.6 / 62.7 | 65.4 / 62.0 | 74.1 / 71.0 |
| fine-tuned + demonstration defs | 80.3 | 85.6 | 87.0 | 89.1 | 65.0 / 60.8 | 65.0 / 62.1 | 66.4 / 63.1 | 72.3 / 68.7 |
| fine-tuned + refined defs | 81.3 | 86.1 | 87.2 | 91.8 | 65.1 / 61.0 | 64.4 / 61.4 | 63.3 / 60.2 | 74.0 / 70.3 |
| Δ 0-shot fine-tuned | +0.6 | -1.7 | +2.1 | +4.0 | +6.0 / +6.1 | -0.8 / -0.3 | -0.9 / -1 | +3.0 / +3.6 |

Verbatim goal statement for knowledge prompting:

> "By testing knowledge prompting, the goal would be to investigate whether augmenting prompts with generated definitions can help further adapt the fine-tuned models to the dataset vocabularies, or if the knowledge is already gained through the fine-tuning process."

## Fine-tuning details
**Covers:** Open-source hyperparameters and OpenAI fine-tuning setup

- Open-source: learning rate 1e-4; batch size 16 for Llama-8B and 8 for Llama-70B; 10 epochs; maximum input length 5020.
- QLoRA for fine-tuning; tested three LoRA ranks and alphas [8, 16, 32] and LoRA dropouts [0, 0.05, 0.1]; rank and alpha of 32 with dropout 0.1 achieves highest performance for both datasets and both Llama models.
- OpenAI models use default parameters for 3 epochs and batch size 1.
- Definition generation: "we use the methods described in Section 5.1 to generate demonstration, comparative and refined definitions" and "for each dataset, we use the corresponding gpt-4o model fine-tuned on the best performing set to generate the definitions."
- Cost note: the demonstration-heavy set "is also the most expensive token-wise, as the label definitions are repeated as many times as the number of examples in the training set"; for OpenAI models "due to limited resources for fine-tuning the models, we test on gpt-mini only the multi-task set that brought a small increase to the Llama models."

## Knowledge prompting on fine-tuned models
**Covers:** Second part of Table 11 — comparative / demonstration / refined definitions on best fine-tuned model

- "In the second part of Table 11, we report the results of using knowledge prompting on the highest performing fine-tuned model for each model and dataset."
- "From the results, we notice that we have a positive impact on the large gpt-4o model: for both datasets we have an increase of at least 3% in F1 when we use the error-based definitions: comparative and refined definitions."
- "Using these definitions on the smaller fine-tuned models, does not impact the performance of the models, and we conclude that the models have already gained some knowledge about the vocabulary from fine-tuning and the additional definitions do not impact the annotation."
- Exception verbatim: "There is one exception for the small fine-tuned 8B model on the WikiTURL dataset, when paired with comparative definitions the model reaches the same performance as fine-tuning the large gpt-4o model with the simple fine-tuning set."

## Error-analysis note (Table 12 pointer)
**Covers:** Fine-tuning-scenario errors for gpt-4o zero-shot vs refined definitions on SOTAB V2

- "In Table 12, we report for the fine-tuning scenario the labels with more than 5 errors of gpt-4o for zero-shot and knowledge prompting with refined definitions on the SOTAB V2 dataset."
- "The number of errors is less than in the previous non-fine-tuning scenarios, amounting to 5 labels."
- "From the table we can observe that using the refined definitions, we have decreases in 4 out of 5 labels, with labels such as weight, QuantitativeValue and unitCode still having more than 5 errors and recurring from previous sections."
- Long tail: "in the zero-shot scenario we have 21 labels with no errors, and this number improves to 30 labels when refined definitions are used."
