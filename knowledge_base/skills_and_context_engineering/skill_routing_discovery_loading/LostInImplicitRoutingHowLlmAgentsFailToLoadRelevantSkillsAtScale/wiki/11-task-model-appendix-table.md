[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Task Model Appendix Table
**In one sentence:** Appendix tables give the exact values behind Figures 3 and 4, showing implicit-routing Pass@3 falls by the 1,000-skill setting while loaded-skill recall and zero-load rate deteriorate earlier and more sharply, which is why recall and zero-load are treated as first-class metrics.
## Key points
- Table 14 (implicit-routing Pass@3 by execution model at 0/10/100/1k added skills): GLM-5 goes 57.3 / 59.8 / 56.1 / 42.7, Kimi K2.5 goes 52.4 / 56.8 / 50.6 / 43.9, MiniMax M2.5 goes 45.1 / 46.3 / 41.5 / 29.3.
- Table 15 (implicit-routing loaded-skill recall % by execution model): GLM-5 goes 79.6 / 71.8 / 55.0 / 20.9, Kimi K2.5 goes 78.8 / 74.4 / 63.2 / 40.5, MiniMax M2.5 goes 62.3 / 58.2 / 41.6 / 21.5.
- Table 16 (implicit-routing zero-load rate % by execution model, lower is better): GLM-5 goes 7.8 / 9.4 / 26.0 / 64.9, Kimi K2.5 goes 7.0 / 7.9 / 16.7 / 31.3, MiniMax M2.5 goes 13.1 / 20.7 / 39.3 / 58.4.
- The masking effect: Pass@3 declines for all three execution models by 1,000 skills, but routing metrics deteriorate earlier and more sharply — e.g. GLM-5 keeps Pass@3 near its small-library value at 100 irrelevant skills while recall has already dropped substantially and zero-load rate has increased.
- Table 17 (aggregate Pass@3 % by routing strategy at 0/10/100/1k/10k): Naive 51.6 / 54.3 / 49.4 / 38.6 / –, LLM preselect 54.9 / 52.4 / 54.9 / 51.6 / –, RAG 52.4 / 48.0 / 49.6 / 46.5 / 41.5, Hybrid preselection 52.8 / 53.7 / 50.0 / 52.8 / 50.4, where "–" means omitted infeasible settings.
- Table 18 (loaded-skill recall % by routing strategy): Naive 73.6 / 68.2 / 53.3 / 27.4 / –, LLM preselect 74.0 / 73.6 / 73.0 / 62.0 / –, RAG 74.6 / 70.1 / 69.3 / 58.6 / 48.5, Hybrid preselection 74.0 / 72.9 / 70.5 / 67.1 / 55.2.
- Table 19 (zero-load rate % by routing strategy, lower is better): Naive 9.3 / 12.7 / 27.3 / 51.6 / –, LLM preselect 8.5 / 8.4 / 9.5 / 9.8 / –, RAG 8.1 / 11.7 / 12.3 / 13.2 / 18.0, Hybrid preselection 8.1 / 8.9 / 10.7 / 9.1 / 10.7.
---
## 10-task subset — Table 13
**Covers:** Appendix chunk: per-task model results table — Table 13 task list

Table 13 lists "Tasks used in the 10-task experimental subset" as:

1. adaptive-cruise-control
2. data-to-d3
3. earthquake-phase-association
4. econ-detrending-correlation
5. enterprise-information-search
6. manufacturing-equipment-maintenance
7. react-performance-debugging
8. reserves-at-risk-calc
9. simpo-code-reproduction
10. weighted-gdp-calc

## D.1 Implicit-routing scaling by execution model — Tables 14–16
**Covers:** Appendix D.1 / Figure 3 panels in tabular form

The chunk states:

> "Section 3.2 argues that implicit routing breaks down before final task success fully reflects the failure. Tables 14–16 provide the three panels of Figure 3 in tabular form. Table 14 reports end-to-end Pass@3 for the implicit-routing condition,"

> "Table 15 reports the fraction of golden skills actually loaded during execution, and Table 16 reports the share of runs that load no skill at all."

> "Appendix gives the exact values behind those curves so that the visual trends can be checked without reading points from the plots. The full model-by-strategy Pass@3 matrix is already reported in Table 3; the additional tables here focus on the plotted slices and on the skill-loading measurements that are not otherwise visible in full."

| Model | 0 | 10 | 100 | 1k |
|---|---|---|---|---|
| GLM-5 | 57.3 | 59.8 | 56.1 | 42.7 |
| Kimi K2.5 | 52.4 | 56.8 | 50.6 | 43.9 |
| MiniMax M2.5 | 45.1 | 46.3 | 41.5 | 29.3 |

Table 14: Values for Figure 3(a): implicit-routing Pass@3 (%) by execution model and number of added irrelevant skills.

| Model | 0 | 10 | 100 | 1k |
|---|---|---|---|---|
| GLM-5 | 79.6 | 71.8 | 55.0 | 20.9 |
| Kimi K2.5 | 78.8 | 74.4 | 63.2 | 40.5 |
| MiniMax M2.5 | 62.3 | 58.2 | 41.6 | 21.5 |

Table 15: Values for Figure 3(b): implicit-routing loaded-skill recall (%) by execution model.

| Model | 0 | 10 | 100 | 1k |
|---|---|---|---|---|
| GLM-5 | 7.8 | 9.4 | 26.0 | 64.9 |
| Kimi K2.5 | 7.0 | 7.9 | 16.7 | 31.3 |
| MiniMax M2.5 | 13.1 | 20.7 | 39.3 | 58.4 |

Table 16: Values for Figure 3(c): implicit-routing zero-load rate (%) by execution model. Lower is better.

Masking-effect claim, verbatim:

> "The comparison across these tables shows the masking effect discussed in the main text. Pass@3 declines for all three execution models by the 1,000-skill setting, but the routing metrics deteriorate earlier and more sharply. For example, GLM-5 keeps Pass@3 near its small-library value at 100 irrelevant skills, while its loaded-skill recall has already dropped substantially and its zero-load rate has increased. This is the empirical reason we treat loaded-skill recall and zero-load rate as first-class metrics rather than relying only on verifier success."

## D.2 Skill scaling by routing strategy — Tables 17–19
**Covers:** Appendix D.2 / Figure 4 panels in tabular form

The chunk states:

> "Section 3.3 compares implicit routing with three explicit-routing strategies. Tables 17–19 give the values behind Figure 4: aggregate Pass@3, loaded-skill recall, and zero-load rate for each routing strategy and library size. These tables are complementary to Table 3: the main-text table breaks task success down by execution model, whereas this appendix keeps the strategy-level view and adds the two skill-use metrics."

| Strategy | 0 | 10 | 100 | 1k | 10k |
|---|---|---|---|---|---|
| Naive | 51.6 | 54.3 | 49.4 | 38.6 | – |
| LLM preselect | 54.9 | 52.4 | 54.9 | 51.6 | – |
| RAG | 52.4 | 48.0 | 49.6 | 46.5 | 41.5 |
| Hybrid preselection | 52.8 | 53.7 | 50.0 | 52.8 | 50.4 |

Table 17: Values for Figure 4(a): aggregate Pass@3 (%) by routing strategy and number of added irrelevant skills. "–" indicates omitted infeasible settings.

| Strategy | 0 | 10 | 100 | 1k | 10k |
|---|---|---|---|---|---|
| Naive | 73.6 | 68.2 | 53.3 | 27.4 | – |
| LLM preselect | 74.0 | 73.6 | 73.0 | 62.0 | – |
| RAG | 74.6 | 70.1 | 69.3 | 58.6 | 48.5 |
| Hybrid preselection | 74.0 | 72.9 | 70.5 | 67.1 | 55.2 |

Table 18: Values for Figure 4(b): loaded-skill recall (%) by routing strategy.

| Strategy | 0 | 10 | 100 | 1k | 10k |
|---|---|---|---|---|---|
| Naive | 9.3 | 12.7 | 27.3 | 51.6 | – |
| LLM preselect | 8.5 | 8.4 | 9.5 | 9.8 | – |
| RAG | 8.1 | 11.7 | 12.3 | 13.2 | 18.0 |
| Hybrid preselection | 8.1 | 8.9 | 10.7 | 9.1 | 10.7 |

Table 19: Values for Figure 4(c): zero-load rate (%) by routing strategy. Lower is better.
