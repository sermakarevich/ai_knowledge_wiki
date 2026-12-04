[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Comparison with Other Models (Table 3)
**In one sentence:** Our single-response bidirectional schema-linking approach matches strong zero-shot baselines on BIRD execution accuracy without any query fixing, refinement, or self-consistency, and its retrieved schema works as a drop-in module that improves DIN-SQL and MCS-SQL.
## Key points
- On the BIRD development set, zero-shot execution accuracy (EX) for our variants is 51.1% with GPT-4o-mini (G), 57.8% with Gemini-2.0-flash (M), 56.8% with DeepSeek-chat (D), and 40.1% with Qwen-2.5-7B (Q).
- This is described as on par with strong baselines such as E-SQL (56.6% with GPT-4o-mini) and Solid-SQL (58.9% with GPT-4o-mini).
- The critical difference claimed is that our framework does not incorporate any SQL query fixing, refinement, or self-consistency techniques during SQL generation.
- Most existing methods are said to depend on post-generation correction pipelines to boost execution accuracy, with starred (*) baselines in Table 3 employing query refinement, fixing, or self-consistency.
- In contrast, our approach evaluates a single response from the LLM without multi-response selection, self-correction, or query-fixing strategies.
- Plug-in experiments replace each model's default schema-linking component with our retrieved schema while keeping all other components unchanged.
- As a drop-in module, our schema improves DIN-SQL from 50.6% to 55.4% and MCS-SQL from 52.8% to 54.7% execution accuracy on BIRD.
---
## Zero-shot comparison on BIRD development set (Table 3)
**Covers:** Comparison with other Models. Table 3 — zero-shot SQL execution accuracy on BIRD dev

Table 3 presents a comparison of zero-shot SQL execution accuracy on the BIRD development set between our approach and several baseline methods.

| Method | Model | EX (%↑) |
|---|---|---|
| GPT-4 | GPT-4 | 46.2 |
| C3SQL * | GPT-3.5 | 50.2 |
| DIN-SQL * | GPT-4 | 50.6 |
| DAIL-SQL * | GPT-4 | 54.8 |
| o1-mini | o1-mini | 52.4 |
| o3-mini | o3-mini | 53.7 |
| Solid-SQL * | GPT-4o-mini | 58.9 |
| E-SQL * | GPT-4o-mini | 56.6 |
| RSL-SQL | GPT-4o | 48.7 |
| RSL-SQL | DeepSeek | 42.9 |
| MAC-SQL * | GPT-4o-mini | 50.6 |
| MCS-SQL * | GPT-4 | 50.7 |
| TA-SQL * | GPT-4-turbo | 52.4 |
| Ours (G) | GPT-4o-mini | 51.1 |
| Ours (M) | Gemini-2.0-flash | 57.8 |
| Ours (D) | DeepSeek-chat | 56.8 |
| Ours (Q) | Qwen-2.5-7B | 40.1 |

Table caption / note in source:

> "Table 3: Zero-shot execution accuracy on the BIRD development set compared to various baselines. Notably, some baselines employ query refinement, fixing, or self-consistency techniques in their zero-shot experiments (*). In contrast, our approach evaluates a single response from the LLM without utilizing multi-response selection, self-correction, or query fixing strategies."

## No fixing, refinement, or self-consistency distinction
**Covers:** Comparison with other Models — methodological difference paragraph

Verbatim claims from chunk:

> "Our approach achieves performance on par with strong baselines such as E-SQL and Solid-SQL."

> "it is important to highlight a critical difference: unlike these methods, our framework does not incorporate any SQL query fixing, refinement, or self-consistency techniques during SQL generation."

> "In contrast, most existing methods depend on post-generation correction pipelines to boost execution accuracy (Talaei et al., 2024; Pourreza and Rafiei, 2024a; Gao et al., 2024; Lee et al., 2025; Caferoğlu and Özgür Ulusoy, 2025; Wang et al., 2024)."

## Plug-in with other models (Table 4)
**Covers:** Plug-in with other Models — DIN-SQL and MCS-SQL with retrieved schema on BIRD

To assess utility and portability of the retrieved schema, plug-in experiments were conducted on BIRD using two representative Text-to-SQL models: DIN-SQL (Pourreza and Rafiei, 2024a) and MCS-SQL (Lee et al., 2025).

Method: replaced each model's default schema linking component with our retrieved schema, keeping all other components unchanged.

| Model | Acc (%) | W/ Our Schema (%) |
|---|---|---|
| DIN-SQL | 50.6 | 55.4 |
| MCS-SQL | 52.8 | 54.7 |

Source caption:

> "Table 4: Plug-in results on the BIRD dataset: Execution accuracy with and without our retrieved schema."

Claimed interpretation:

> "The results demonstrate notable improvements in execution accuracy."

> "These gains confirm the effectiveness of our method as a drop-in schema retrieval module, enhancing downstream performance across different architectures."
