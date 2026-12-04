[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References — Pourreza / Li / Sun Segment and Spider Appendix Results
**In one sentence:** This chunk is a bibliography segment naming Pourreza, Li, Sun and related Text-to-SQL works together with Appendix A reporting bidirectional schema-linking recall, retention, and zero-shot execution accuracy on Spider dev.
## Key points
- The chunk lists CHASE-SQL as "Multi-path reasoning and preference optimized candidate selection in text-to-sql" by Pourreza et al. 2024, preprint arXiv:2410.01943.
- The chunk lists DIN-SQL (NeurIPS 36, 2024a) and DTS-SQL (EMNLP 2024 Findings, pages 8212–8220, 2024b) by Pourreza and collaborators as decomposed text-to-SQL approaches.
- On Spider dev, Bidirectional recall (SLR) ranges from 86.19% to 92.55% across models, with false-positive rates from 22.04% to 34.58% depending on variant (Table 8).
- Removing either Table-First or Column-First changes retrieval dynamics: Table-First improves coverage while Column-First fine-tunes precision via attribute-level cues, though the impact is described as modest on Spider which is less complex than BIRD.
- Schema reduction on Spider retains about 50–55% of tables and 71–81% of columns for Bidirectional variants, versus 54.57% tables and 79.93% columns for Perfect Schema (Table 9); e.g. DeepSeek Bidirectional retains 50.35% tables and 71.88% columns.
- Retrieved-schema zero-shot execution accuracy on Spider dev beats Full Schema overall for all tested LLMs: GPT-4o-mini 65.7 vs 64.5 (+1.2), Gemini-2.0-flash 70.6 vs 67.7 (+2.9), DeepSeek 67.6 vs 66.3 (+1.3), achieved without post-generation query correction (Table 10).
- Limited Spider gains are attributed to Spider queries focusing on well-defined, simpler database contexts, reducing the benefit of schema filtering; the study also notes distinct sample column values significantly boosted linking versus sample rows/values.
---
## Bibliographic references in chunk
**Covers:** bibliography segment, pp. 12–13 header through Zhu et al. 2024

| Citation as given | Venue / identifier |
|---|---|
| Pourreza et al. 2024. Chase-sql: Multi-path reasoning and preference optimized candidate selection in text-to-sql | Preprint, arXiv:2410.01943 |
| Pourreza and Rafiei. 2024a. Din-sql: Decomposed in-context learning of text-to-sql with self-correction | Advances in Neural Information Processing Systems, 36 |
| Pourreza and Rafiei. 2024b. DTS-SQL: Decomposed text-to-SQL with small large language models | Findings of EMNLP 2024, pages 8212–8220, Miami, Florida, USA |
| Qu et al. 2024. Before generation, align it! mitigating hallucinations in text-to-SQL generation | Findings of ACL 2024, pages 5456–5471, Bangkok, Thailand |
| Stoisser et al. 2025. Sparks of tabular reasoning via text2sql reinforcement learning | arXiv preprint arXiv:2505.00016 |
| Talaei et al. 2024. Chess: Contextual harnessing for efficient sql synthesis | Preprint, arXiv:2405.16755 |
| Sun Yang et al. 2024. Sql-to-schema enhances schema linking in text-to-sql | Database and Expert Systems Applications, pages 139–145, Cham, Springer Nature Switzerland |
| Yu et al. 2018. Spider: A large-scale human-labeled dataset for complex and cross-domain semantic parsing and text-to-SQL task | Proc. EMNLP 2018, pages 3911–3921, Brussels, Belgium |
| Yuan et al. 2025. Knapsack optimization-based schema linking for llm-based text-to-sql generation | arXiv preprint arXiv:2502.12911 |
| Zhai et al. 2025. Excot: Optimizing reasoning for text-to-sql with execution feedback | arXiv preprint arXiv:2503.19988 |
| Zhang et al. 2023. Reactable: enhancing react for table question answering | arXiv preprint arXiv:2310.00815 |
| Zhu et al. 2024. Large language model enhanced text-to-sql generation: A survey | arXiv preprint arXiv:2410.06011 |
| Wang et al. 2020. RAT-SQL: Relation-aware schema encoding and linking for text-to-SQL parsers | Proc. 58th Annual Meeting of ACL, pages 7567–7578, Online |
| Wang et al. 2024. Mac-sql: A (title truncated in chunk) | Chunk ends mid-citation |
| Gemini Team et al. 2024. Gemini: A family of highly capable multimodal models | Preprint, arXiv:2312.11805 |

## Appendix A — Additional Results: Results on Spider
**Covers:** Appendix A, "Results on Spider" + Table 8 (SLR/FPR) + Table 9 (retention) + Table 10 (partial)

Verbatim claims:
- "Our bidirectional schema linking approach consistently achieves high recall and strong F1 scores across all evaluated models on the Spider dataset (Table 8)."
- "This demonstrates the method's effectiveness in retrieving relevant schema elements while maintaining a favorable balance between recall and precision."
- "The results confirm that leveraging both table-first and column-first retrieval provides robust schema linking performance."
- "In the ablation studies, removing either the table-first or column-first component leads to changes in retrieval dynamics."
- "The bidirectional design thus provides complementary benefits: Table-First improves coverage of relevant entities, while Column-First fine-tunes precision by focusing on attribute-level cues."
- "While the results indicate that the impact of the Table-First and Column-First strategies is modest, this may be attributed to the nature of the Spider dataset, which is less complex than BIRD."
- "Compared to the perfect schema, our bidirectional approach achieves comparable or even better pruning effectiveness."
- "Table 10 summarizes zero-shot execution accuracy on the Spider development set across varying SQL hardness levels."
- "Notably, these improvements are achieved without any post-generation query correction, demonstrating the effectiveness and efficiency of our schema retrieval strategy."
- "This limited gain can be attributed to the nature of Spider, where many queries already focus on well-defined, simpler database contexts, reducing the potential benefits of schema filtering."
- "We found that distinct sample column values significantly boosted performance compared to using [sample rows / sample column values — sentence truncated in chunk]."

Table 8: Schema Linking Recall (SLR) and False Positive Rate (FPR) on Spider Dataset:

| Method | Rec. (↑) | FPR (↓) |
|---|---|---|
| Bidirectional (G) | 92.35 | 33.3 |
| w/o Table First (G) | 91.05 | 31.35 |
| w/o Column First (G) | 89.29 | 25.06 |
| Bidirectional (M) | 92.55 | 32.36 |
| w/o Table First (M) | 91.61 | 29.76 |
| w/o Column First (M) | 89.23 | 24.1 |
| Bidirectional (D) | 89.35 | 24.32 |
| w/o Table First (D) | 88.95 | 22.04 |
| w/o Column First (D) | 88.39 | 17.11 |
| Bidirectional (Q) | 86.19 | 34.58 |
| w/o Table First (Q) | 82.26 | 30.54 |
| w/o Column First (Q) | 80.33 | 22.26 |

Table 9: Schema reduction (Tab %↓, Col %↓ — percentage retained; lower is more pruning):

| Method | Tab (%↓) | Col (%↓) |
|---|---|---|
| Perfect Schema | 54.57 | 79.93 |
| Bidirectional (G) | 51.85 | 73.48 |
| w/o Table First (G) | 51.78 | 74.74 |
| w/o Column First (G) | 52.79 | 78.81 |
| Bidirectional (M) | 50.93 | 73.46 |
| w/o Table First (M) | 51.51 | 75.56 |
| w/o Column First (M) | 55.24 | 77.40 |
| Bidirectional (D) | 50.35 | 71.88 |
| w/o Table First (D) | 50.8 | 72.63 |
| w/o Column First (D) | 53.03 | 75.70 |
| Bidirectional (Q) | 50.53 | 72.78 |
| w/o Table First (Q) | 53.23 | 81.02 |
| w/o Column First (Q) | 53.22 | 75.85 |

> Note per Table 9 caption in chunk: "We report the percentage of tables and columns retained after applying schema linking. Lower percentages indicate more effective schema pruning."

Table 10 (as visible in chunk, truncated after DeepSeek Retrieved Schema row):

| LLM | Method | Easy | Medium | Hard | Extra | All Δ (↑↓) |
|---|---|---|---|---|---|---|
| GPT-4o-mini (G) | Full Schema | 85.0 | 70.6 | 50.0 | 38.0 | 64.5 |
| GPT-4o-mini (G) | Perfect Schema | 88.3 | 70.9 | 59.2 | 38.0 | 66.9 (↑ 2.4) |
| GPT-4o-mini (G) | Retrieved Schema | 89.3 | 71.1 | 54.6 | 33.7 | 65.7 (↑ 1.2) |
| Gemini-2.0-flash (M) | Full Schema | 82.0 | 77.4 | 55.7 | 41.2 | 67.7 |
| Gemini-2.0-flash (M) | Perfect Schema | 89.8 | 76.0 | 66.2 | 44.6 | 74.6 (↑ 6.9) |
| Gemini-2.0-flash (M) | Retrieved Schema | 88.8 | 74.4 | 64.4 | 44.0 | 70.6 (↑ 2.9) |
| DeepSeek (D) | Full Schema | 88.2 | 72.5 | 54.0 | 35.5 | 66.3 |
| DeepSeek (D) | Perfect Schema | 86.8 | 75.2 | 56.3 | 45.2 | 69.2 (↑ 2.9) |
| DeepSeek (D) | Retrieved Schema | 88.7 | 72.3 | 55.7 | 41.6 | 67.6 (↑ 1.3) |

Worked statement from chunk on pruning example: "For instance, with DeepSeek, our method retains only 50.35% of the tables and 71.88% of the columns, closely aligning with the perfect schema's retention rates of 54.57% (tables) and 79.93% (columns)."

**Covers:** bibliography segment for Pourreza/Li/Sun and related Text-to-SQL works; Appendix A Additional Results on Spider dev (Tables 8–10), pages 12–13 as present in chunk.
