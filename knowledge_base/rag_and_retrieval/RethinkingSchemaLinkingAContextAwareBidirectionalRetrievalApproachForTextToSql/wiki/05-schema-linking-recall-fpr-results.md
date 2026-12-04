> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Schema-Linking Recall vs False-Positive Rate Results
**In one sentence:** The bidirectional schema-linking framework achieves competitive recall (92.91% with Gemini-2.0-flash, 91.56% with DeepSeek) while drastically reducing false-positive rate (25.75% and 19.04% respectively), and its retrieved schema consistently outperforms the full-schema baseline on zero-shot execution accuracy.
## Key points
- On BIRD-Dev, Ours (G) reaches 90.60% recall at 25.29% FPR, Ours (M) 92.91% at 25.75%, Ours (D) 91.56% at 19.04%, and Ours (Q) 85.45% at 33.69%.
- Prior work shows a recurring recall–FPR trade-off: CHESS has the highest recall (97.12%) but 30.57% FPR, while RSL-SQL has 93.28% recall but 68.23% FPR.
- High-recall baselines with high FPR over-include irrelevant schema components, inflating prompt size, introducing unnecessary context, and degrading SQL accuracy by increasing hallucination likelihood.
- A lower FPR means fewer irrelevant columns and tables in the prompt, leading to improved interpretability, lower token usage, and more accurate SQL generation.
- Retrieved schema consistently outperforms full schema on zero-shot execution accuracy: GPT-4o-mini 51.11% (+5.41%), Gemini-2.0-flash 57.86% (+5.77%), DeepSeek 56.80% (+3.00%), Qwen-2.5-7B 40.16% (+3.03%).
- The gains close approximately 50% of the gap between the full-schema baseline and the oracle (perfect schema) for GPT-4o-mini and Gemini-2.0-flash, without any SQL query fixing or correction strategies.
- Qwen-2.5-7B-Instruct performs relatively lower because as a smaller model it has limited generalization and reasoning capacity, weaker schema-linking capabilities, and greater sensitivity to prompt design.
---
## Schema-linking performance on BIRD-Dev (Table 1)
**Covers:** Section 5, Table 1: Recall (Rec.) and False Positive Rate (FPR) on BIRD-Dev

In Text-to-SQL systems, high recall ensures all relevant schema elements are available for query generation, while low FPR prevents spurious tokens that can mislead LLMs. The chunk states the method achieves "an optimal balance between these two objectives across all LLM variants compared to Table-then-Column Schema Linking (TCSL), Single Column Schema Linking (SCSL), Hybrid TCSL and Hybrid SCSL."

| Method | Rec. (↑) | FPR (↓) |
|---|---|---|
| Full Schema | 100.00 | 94.62 |
| DIN-SQL (Pourreza and Rafiei, 2024a) | 63.58 | 11.11 |
| HySCSL | 90.36 | 82.08 |
| SCSL | 88.77 | 67.23 |
| HyTCSL | 83.00 | 19.84 |
| TCSL | 77.44 | 9.79 |
| TA-SQL (Qu et al., 2024) | 71.90 | 9.76 |
| RSL-SQL (Cao et al., 2024) | 93.28 | 68.23 |
| CHESS (Talaei et al., 2024) | 97.12 | 30.57 |
| Ours (G) | 90.60 | 25.29 |
| Ours (M) | 92.91 | 25.75 |
| Ours (D) | 91.56 | 19.04 |
| Ours (Q) | 85.45 | 33.69 |

Table note verbatim: "Our approach achieves a strong balance between recall and precision, significantly reducing the false positive rate." Legend: "G=GPT-4o-mini, M=Gemini-2.0-flash, D=DeepSeek, Q=Qwen-2.5-7B-Instruct." Results for other baselines are taken from Maamari et al., 2024; Cao et al., 2024; Qu et al., 2024; Talaei et al., 2024.

Verbatim claim:

> "In contrast, our bidirectional schema linking framework demonstrates that it is possible to achieve competitive recall, for instance 92.91% with Gemini (M) and 91.56% with DeepSeek (D) while drastically reducing false positive rates to 19.04% and 25.75%, respectively."

Verbatim benefit:

> "A lower FPR directly translates to fewer irrelevant columns and tables in the prompt, leading to improved interpretability, lower token usage, and more accurate SQL generation."

Trade-off and cost details verbatim from chunk:
- "CHESS (Talaei et al., 2024) achieves the highest recall (97.12%) but at the cost of an elevated false positive rate (30.57%)."
- "CHESS requires an average of 78 LLM calls and processes approximately 339,965 tokens per request on the BIRD dev set (Chung et al., 2025), posing significant challenges for inference efficiency and scalability."
- "RSL-SQL (Cao et al., 2024) reports strong recall (93.28%) yet suffers from a high FPR (68.23%), indicating over-inclusion of irrelevant schema components."

## Impact on Text-to-SQL performance (Table 2)
**Covers:** Section 5.2, Table 2: zero-shot execution accuracy by hardness (Simple, Moderate, Challenging, Total, ∆)

Table 2 reports zero-shot execution accuracy across Full Schema, Perfect Schema, and Retrieved Schema on the BIRD development set, categorized by SQL hardness levels.

| LLM | Method | Simple | Moderate | Challenging | Total | ∆ (↑↓) |
|---|---|---|---|---|---|---|
| GPT-4o-mini (G) | Full Schema | 54.27 | 34.56 | 26.90 | 45.70 | — |
| GPT-4o-mini (G) | Perfect Schema | 67.46 | 42.55 | 35.17 | 56.84 | +11.14 |
| GPT-4o-mini (G) | Retrieved Schema | 58.70 | 36.72 | 33.79 | 51.11 | +5.41 ↑ |
| Gemini-2.0-flash (M) | Full Schema | 59.03 | 42.67 | 37.93 | 52.09 | — |
| Gemini-2.0-flash (M) | Perfect Schema | 68.65 | 49.57 | 45.52 | 60.69 | +8.60 |
| Gemini-2.0-flash (M) | Retrieved Schema | 63.46 | 44.92 | 43.45 | 57.86 | +5.77 ↑ |
| DeepSeek (D) | Full Schema | 61.43 | 38.61 | 41.18 | 53.80 | — |
| DeepSeek (D) | Perfect Schema | 71.46 | 52.59 | 51.03 | 63.82 | +10.02 |
| DeepSeek (D) | Retrieved Schema | 62.35 | 45.17 | 49.41 | 56.80 | +3.00 ↑ |
| Qwen-2.5-7B (Q) | Full Schema | 43.14 | 27.59 | 25.52 | 37.13 | — |
| Qwen-2.5-7B (Q) | Perfect Schema | 56.86 | 35.78 | 35.17 | 48.44 | +11.31 |
| Qwen-2.5-7B (Q) | Retrieved Schema | 47.35 | 29.96 | 26.90 | 40.16 | +3.03 ↑ |

Table note verbatim: 'The "∆ (↑↓)" column reports improvement in total execution accuracy over the Full Schema baseline.'

Verbatim findings:
- "Across all evaluated LLMs, our retrieved schema consistently outperforms the full schema baseline."
- "effectively reducing the performance gap between the full schema baseline and the oracle (perfect schema) by approximately 50%"
- "these substantial improvements of 5.41% and 5.77% over the full schema are achieved without employing any SQL query fixing or correction strategies."
- "filtering out irrelevant tables and columns via our bidirectional schema linking mechanism reduces prompt noise and enhances the model's ability to generate correct SQL queries."

Qwen note verbatim: smaller-model sensitivity — "As a smaller model, it may have limited generalization and reasoning capacity on complex benchmarks" and "Smaller models such as Qwen-2.5-7B-Instruct tend to be more sensitive to prompt design and often require more careful engineering to achieve optimal results."
