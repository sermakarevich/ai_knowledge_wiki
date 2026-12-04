> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Schema Merging and Experimental Setup: Minimizing Inclusion of Irrelevant Fields
**In one sentence:** Hybrid merging produces a compact, semantically rich, query-grounded schema subset validated through two independent reasoning paths, evaluated with Recall/FPR and execution accuracy on BIRD and Spider under Full, Perfect, and Retrieved schema settings.
## Key points
- Hybrid merging excludes irrelevant fields while minimizing inclusion of them, yielding a context-aware, task-specific schema view that is both compact and semantically rich.
- The merged schema balances exhaustive full-schema coverage against gold/oracle minimalism, described as an effective middle ground that significantly improves SQL generation quality.
- Only schema elements grounded in query semantics and validated through two independent reasoning paths are preserved, enhancing robustness and interpretability.
- Operating on the tailored schema subset aligned with user intent reduces computational overhead during SQL generation.
- Schema retrieval is evaluated with Recall and False Positive Rate (FPR), using the sqlglot library to extract referenced tables and columns from ground-truth SQL as gold elements.
- SQL generation is assessed under three settings — Full Schema (entire database schema, no filtering), Perfect Schema (only gold elements, oracle upper bound), and Retrieved Schema (bidirectional framework subset) — reporting Execution Accuracy (EX) with only a single response per LLM call.
- Datasets are BIRD development set (1,534 text-to-SQL pairs across 11 databases; full dataset 95 real-world databases from 37 domains, testing execution correctness and implicit reasoning) and Spider development set (1,034 examples spanning 20 complex databases; full dataset 10K questions across 200 databases, emphasizing compositional generalization).
- Implementation uses four LLMs — GPT-4o-mini (G), DeepSeek-Chat (D), Qwen-2.5-7B-Instruct (Q), and Gemini-2.0-Flash (M) — with schema linking and SQL generation in two stages using structured instructions and augmented query context, code at https://github.com/mahadi-nahid/BiSchemaLink.
---
## Hybrid merging result
> "This hybrid merging yields a context-aware, task-specific schema view that is both compact and semantically rich. It strikes a balance between the exhaustive coverage of full-schema approaches and the minimalism of gold or oracle schemas—offering an effective middle ground that significantly improves SQL generation quality."
> "Moreover, by preserving only the schema elements grounded in query semantics and validated through two independent reasoning paths, the merged schema enhances robustness and interpretability. It also leads to reduced computational overhead during SQL generation, as the model operates on a tailored schema subset aligned with the user intent."

**Covers:** schema merging: table union and column aggregation while minimizing irrelevant fields.

## Experimental setup
Datasets and baselines, evaluation strategy, and implementation details for the bidirectional schema linking framework.

**Covers:** Sections 4–4.3

### Datasets and Baselines
- BIRD (Li et al., 2023): "includes 95 real-world databases from 37 domains, designed to test execution correctness and implicit reasoning"; development set used in the paper "comprises 1,534 text-to-SQL pairs across 11 databases."
- Spider (Yu et al., 2018): "contains 10K questions across 200 databases, emphasizing compositional generalization"; development set "contains 1,034 examples spanning 20 complex databases across multiple domains."
- Baselines compared:
  - Decomposed in-context learning: "DIN-SQL (Pourreza and Rafiei, 2024a), C3SQL (Dong et al., 2023)"
  - Robust schema linking: "RSL-SQL (Cao et al., 2024), TA-SQL (Qu et al., 2024), Solid-SQL (Liu et al., 2025)"
  - Direct linking with question enrichment: "E-SQL (Caferoğlu and Özgür Ulusoy, 2025)"
  - Multi-agent or multi-path models: "CHESS (Talaei et al., 2024), MAC-SQL (Wang et al., 2024) and MCS-SQL (Lee et al., 2025)"

### Evaluation Strategy
- Schema retrieval metrics: "Recall, and False Positive Rate (FPR) (Maamari et al., 2024; Cao et al., 2024; Qu et al., 2024)."
- Gold schema elements: "we utilize the sqlglot library (Mao, 2021) to extract the referenced tables and columns from the ground-truth SQL queries."
- Three SQL generation schema settings:
  | Setting | Definition in chunk |
  |---|---|
  | Full Schema | "the model is provided with the entire database schema, representing a baseline with no filtering" |
  | Perfect Schema | "uses only the gold schema elements parsed from the reference SQL, representing an oracle upper bound" |
  | Retrieved Schema | "the model generates SQL queries based on the subset of schema elements selected by our proposed bidirectional schema linking framework" |
- SQL metric: "We report SQL Execution Accuracy (EX) as the percentage of generated SQL queries that produce results matching the reference answers."
- "For both the schema linking and SQL generation tasks, we consider only a single response for each LLM call."

### Implementation Details
- "We use four LLMs for evaluation: GPT-4o-mini(G) (OpenAI et al., 2024), DeepSeek-Chat(D) (DeepSeek-AI et al., 2025), Qwen-2.5-7B-Instruct(Q) (Hui et al., 2024), and Gemini-2.0-Flash(M) (Team et al., 2024)."
- "Prompting strategies are adapted from prior work (Talaei et al., 2024; Maamari et al., 2024)."
- "Schema linking and SQL generation are performed in two stages using structured instructions and augmented query context."
- "Further implementation details and prompt templates are available in Appendix C and G."
- "The implementation of our framework is publicly available at https://github.com/mahadi-nahid/BiSchemaLink."

## Results and Discussion opening
> "In this section, we present a comprehensive evaluation of our proposed bidirectional schema linking framework. Our experiments are designed to assess the effectiveness of schema retrieval and its downstream impact on SQL generation."

### Schema Linking Performance opening
- Chunk states: "Table 1 presents the schema linking performance of various approaches on the BIRD development" — table body is not in this chunk.

**Covers:** Sections 5–5.1 opening
