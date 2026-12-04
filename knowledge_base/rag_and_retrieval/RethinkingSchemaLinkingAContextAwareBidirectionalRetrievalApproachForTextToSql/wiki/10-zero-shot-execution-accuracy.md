> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Zero-Shot Execution Accuracy Breakdown (Table 10 and Surrounding Appendix Tables)
**In one sentence:** This chunk's Table 10 caption promises a Spider-Dev zero-shot execution-accuracy breakdown by hardness (Easy/Medium/Hard/Extra Hard) for full vs. oracle vs. retrieved schema with a delta-over-Full-Schema column, but its body rows are missing/garbled and the readable text instead gives Table 11 zero-shot baselines, Table 12 value-sampling results, Table 13 bidirectional table-retrieval ablations, Table 14 error distribution, implementation details, and Table 15 augmentation quality.
## Key points
- Table 10 is defined only by its caption in the chunk: Spider-Dev zero-shot execution accuracy split by Easy, Medium, Hard, Extra Hard, comparing full schema vs. perfect (oracle) schema vs. retrieved schema, with a "∆ (↑↓)" column for total-accuracy improvement over Full Schema — no Table 10 numeric rows are legible.
- Table 11 reports Spider-dev zero-shot EX (%): GPT-4 baseline (Pourreza and Rafiei, 2024a, GPT-4) 64.9, ChatGPT (GPT-3.5-turbo) 60.1, Ours(G) (GPT-4o-mini) 65.7, Ours(M) (Gemini-2.0-flash) 70.6, Ours(D) (DeepSeek-chat) 67.6.
- Table 12 shows distinct sample column values achieve the best schema-linking recall on BIRD at SLR 90.60% with FPR 25.29%, versus sample column values 86.67% / 22.89% and sample rows 82.34% / 30.12%.
- The chunk argues sample rows hurt because "the linear representation of rows makes it difficult for the large language model (LLM) to correctly identify column values," while plain sample column values "may also include redundant values," and distinct values "help reduce redundancy and improve schema linking accuracy."
- Table 13 shows the full bidirectional strategy achieves the highest recall on both datasets across all models (e.g., Bidirectional (G) 97.56 BIRD / 95.29 Spider; (M) 97.22 / 95.87; (D) 96.82 / 99.66; (Q) 94.88 / 91.67), with ablating table-first or column-first causing drops, particularly on BIRD (e.g., Qwen w/o Table First falls to 88.15 BIRD).
- Table 14 error distribution on BIRD retrieval failures is: Missed Explicit Column 37%, Name Mismatch 33%, Partial Match Missed 23%, Missed Implicit Table Context 3%, Missed Implicit Column Context 2%, Ambiguous Numerical Reference 2%.
- Implementation uses four LLMs — gpt-4o-mini, DeepSeek-chat, Qwen-2.5-7B-Instruct, gemini-2.0-flash — via APIs at temperature 0.3 "to ensure output consistency and minimize randomness," and manual evaluation of 100 BIRD augmentation examples finds ~82% useful subquestions and 81% schema-aligned keywords (14% redundant/vague, 4% unhelpful; 14% generic keywords, 5% hallucinated).
---
## Table 10 caption as given
**Covers:** Table 10 caption (Spider-Dev hardness breakdown definition)

> "Table 10: Zero-shot execution accuracy on the Spider-Dev set across different SQL hardness levels: Easy, Medium, Hard and Extra Hard. We compare performance using the full schema, perfect (oracle) schema, and our retrieved schema. The " ∆ (↑↓)" column reports improvement in total execution accuracy over the Full Schema baseline."

No Table 10 data rows are present in legible form in this chunk.

## Table 11 — Zero-shot execution accuracy vs. baselines
**Covers:** Table 11 (Spider development set zero-shot EX)

| Method | Model | EX (%↑) |
|---|---|---|
| GPT-4 (Pourreza and Rafiei, 2024a) | GPT-4 | 64.9 |
| ChatGPT | GPT-3.5-turbo | 60.1 |
| Ours(G) | GPT-4o-mini | 65.7 |
| Ours(M) | Gemini-2.0-flash | 70.6 |
| Ours(D) | DeepSeek-chat | 67.6 |

> "Table 11: Zero-shot execution accuracy on the Spider development set compared to various baselines."

## Table 12 — Column value sampling strategies
**Covers:** Table 12 (BIRD schema-linking SLR/FPR by sampling method) + rationale quotes

| Column Value Selection Method | SLR (%↑) | FPR (%↓) |
|---|---|---|
| Sample Rows | 82.34 | 30.12 |
| Sample Column Values | 86.67 | 22.89 |
| Distinct Sample Column Values | 90.60 | 25.29 |

> "Table 12: Schema linking performance using different column value sampling strategies on BIRD dataset. SLR denotes schema linking recall, and FPR represents false positive rate."

Verbatim mechanism claims:

> "because when using sample rows, the linear representation of rows makes it difficult for the large language model (LLM) to correctly identify column values."

> "while sample column values can be useful, they may also include redundant values that do not provide additional meaningful information for the LLM."

> "demonstrate that distinct sample values help reduce redundancy and improve schema linking accuracy, leading to a more effective schema retrieval process."

## Table 13 — Table retrieval and bidirectional ablations
**Covers:** Table 13 (BIRD and Spider table-retrieval performance)

| Method | BIRD | Spider |
|---|---|---|
| Bidirectional (G) | 97.56 | 95.29 |
| w/o Table First (G) | 96.62 | 95.29 |
| w/o Column First (G) | 96.95 | 95.20 |
| Bidirectional (M) | 97.22 | 95.87 |
| w/o Table First (M) | 96.37 | 95.87 |
| w/o Column First (M) | 96.75 | 95.87 |
| Bidirectional (D) | 96.82 | 99.66 |
| w/o Table First (D) | 95.89 | 99.66 |
| w/o Column First (D) | 96.47 | 98.70 |
| Bidirectional (Q) | 94.88 | 91.67 |
| w/o Table First (Q) | 88.15 | 90.72 |
| w/o Column First (Q) | 90.46 | 91.67 |

> "Table 13: Table Retrieval Performance on BIRD and Spider datasets."

> "Across all evaluated models, the full bidirectional strategy consistently achieves the highest recall on both datasets."

> "Ablating either the table-first or column-first component leads to a noticeable drop in performance, particularly on the BIRD dataset, highlighting the complementary strengths of combining both retrieval directions."

## Error analysis — Table 14 distribution
**Covers:** Appendix B error analysis + Table 14 category percentages

| Type | Description | (%) |
|---|---|---|
| Missed Explicit Column | Column name is directly referred to in the question is not linked due to model oversight or prioritization issues. | 37 |
| Name Mismatch | The retrieved schema fails to include required columns due to variations in naming, formatting, abbreviations, or mismatched casing. | 33 |
| Partial Match Missed | Column partially matches tokens in the question but is missed due to insufficient lexical or semantic matching. | 23 |
| Missed Implicit Table Context | Table needed to answer the question is not explicitly mentioned or hinted at in the question text, leading to linking failure. | 3 |
| Missed Implicit Column Context | Column is semantically relevant but not explicitly mentioned, requiring inference that the model fails to perform. | 2 |
| Ambiguous Numerical Reference | Numbers mentioned in the question (e.g., years, percentages, counts) match multiple possible fields in the schema, creating confusion. | 2 |

> "Table 14: Distribution of detailed schema linking error categories. Percentages reflect the proportion of total observed errors attributed to each specific type."

Supporting verbatim points: most prevalent is "Missed Explicit Column, occurs when the question explicitly refers to a column, yet the model fails to link it"; "Schema Name Mismatch, where column names are missed due to inconsistencies in formatting, abbreviation, or casing"; partial-match cases suggest "opportunities for improved fuzzy matching or contextual embedding strategies"; implicit-context failures highlight "limitations in performing multi-hop reasoning or leveraging database-specific priors"; numeric ambiguity means "Without additional disambiguation, the model often retrieves incorrect fields or conditions."

## Implementation details and augmentation quality — Table 15
**Covers:** Appendix C implementation details + manual evaluation of 100 BIRD augmentation examples

Implementation verbatim facts:

> "we experiment with four large language models: gpt-4o-mini, DeepSeek-chat, Qwen-2.5-7B-Instruct and gemini-2.0-flash."

> "We interact with the models via their respective APIs and employ a temperature setting of 0.3 during inference to ensure output consistency and minimize randomness."

> "This controlled decoding setting is crucial for tasks like schema linking, where precision and determinism are important."

| Aspect Evaluated | Notes | % of Samples |
|---|---|---|
| Subquestion usefulness | Logically decomposed and semantically accurate | 82% |
| Subquestion redundancy or vagueness | Repetition or generic rewording | 14% |
| Unhelpful subquestions | No useful decomposition provided | 4% |
| Keyword relevance | Schema-aligned and discriminative | 81% |
| Generic or noisy keywords | Common verbs or non-informative terms | 14% |
| Hallucinated/irrelevant keywords | Terms not present in schema | 5% |

> "Table 15: Manual evaluation of subquestion and keyword quality (100 examples)."

> "approximately 82% of subquestions were logically decomposed and semantically accurate, while 81% of the keywords were aligned with schema elements."
**Covers:** Table 10 caption (hardness-level zero-shot breakdown definition); Tables 11–15 appendix content interleaved in this chunk (baselines, value sampling, table retrieval, error types, implementation/augmentation quality)
