> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix C: Scoring Regimes, Reference Anchors, and Statistical Uncertainty
**In one sentence:** Table 9 and the paired tests in C.5 show that the modest absolute scores are not artifacts of the scoring formulas' compression, and that the leaderboard separates into three tiers — the five leading proprietary configurations beat the embedded reference anchors on 88.5%–100.0% of the 26 anchored tasks, while open-weight models do so on only 42.3%–69.2%.

## Key points
- Table 9 decomposes the 47 tasks into four scoring regimes from Table 6: 18 standalone tasks scored directly by unrescaled metrics ("Raw"), 13 piecewise milestone tasks (φa,b), 10 zero-at-reference normalized-gain tasks ("Gain"), and 6 quality-gated tasks ("Gated": the five efficiency tasks plus one relevance-gated quality task, instruction-following-embedding).
- On the 18 unrescaled Raw tasks, Claude Fable 5.2 averages 53.8 and the open-weight configurations range from 18.7 to 35.4 (mean 24.0); these closely track their 47-task averages (52.7 and 15.3–27.6), confirming that modest absolute levels are not artifacts of φa,b or normalized-gain compression.
- Across the 26 tasks whose formulas embed an explicit reference anchor (13 φa,b tasks, 10 normalized-gain tasks, rust-bm25-search, sparse-retrieval-pruning, and training-error-tracing), "matching each task's embedded anchor averages 11.7 points"; all five leading proprietary configurations exceed the anchors on 88.5%–100.0% of tasks (Claude Fable 5.2: 26/26, anchored-task mean 50.8), the eight open-weight models on 42.3%–69.2% (group mean 50.5%, score 18.5), and GPT-6 Luna averages 10.2 (10/26).
- Uncertainty is quantified at task level with 10,000 bootstrap resamples across the 47 tasks (percentile 95% CIs for overall Score@1), because each configuration completes only one formal run per task under a 1–6 hour development time budget (Section 3.2); the interval captures combined cross-task sampling and single-run observation variance without isolating Stage 1 run-to-run variance on an individual task.
- Paired comparisons over per-task differences di = sA,i − sB,i (all 91 pairs among 14 configurations, 10,000 shared bootstrap resamples and 100,000 sign-flip permutation draws) reveal three cleanly separated tiers: every top-five proprietary configuration beats every open-weight model and GPT-6 Luna at p < 0.001 on all 45 pairs (maximum p = 4.0 × 10⁻⁴, still significant under the Bonferroni threshold α/91 = 5.5 × 10⁻⁴), and each top-three open-weight model beats all six lower-ranked configurations at unadjusted p < 0.05 on all 18 pairs (maximum p = 0.032); within-tier margins of 1–4 points remain statistically indistinguishable.
- Category breakdowns (Tables 12–13) show proprietary configurations keep a wide lead across pipeline and data categories (+15.8 to +29.0 points) except Model Training (+7.2) and Code (+3.0), where weaker models are competitive — GPT-6 Luna reaches 29.1 on Model Training versus 9.4 on Core Search Pipeline.
- The +43.4-point proprietary–open-weight gap on the five quality-gated efficiency tasks (57.5 versus 14.1) is bimodal: Claude Opus 5.5 (91.9) and Claude Fable 5.2 (90.5) clear both gates reliably, GPT-6.1 Terra (62.5), GPT-6.1 Sol (52.7), and GPT-6 Astra (47.5) lose credit on partial gate failures, and GPT-6 Luna, MiMo-V2.6-Pro, and MiMo-V2.6-Flash score 0.0 on all five; all 14 configurations also score lower on baseline-improvement tasks than from-scratch tasks (proprietary mean 35.3 vs 43.2; open-weight mean 15.9 vs 22.3), while the proprietary–open-weight margin stays tightly bounded at +19.4 to +21.5 points across starting point, network policy, compute environment, and provenance.

---
## Score levels across the four scoring regimes and reference anchors (Table 9)

Table 9 reports Score@1 (%) per scoring regime, plus performance against the formula-embedded reference anchors across the 26 anchored tasks. The anchor row gives the score obtained by matching each embedded anchor: 18.1 on φa,b, 0.0 on Gain, and 11.7 across all 26 anchored tasks; "Beat Ref." counts trials strictly exceeding each task's anchor score. Bold marks the highest score among the 14 configurations in each column.

| Model | All (47) | Raw (18) | φa,b (13) | Gain (10) | Gated (6) | Ref. Mean (26) | Beat Ref. (/26) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Formula Reference Anchor | — | — | 18.1 | 0.0 | — | 11.7 | 0/26 (0.0%) |
| **Proprietary Models (6)** | | | | | | | |
| Claude Fable 5.2 | **52.7** | **53.8** | **50.7** | **39.9** | 75.4 | **50.8** | **26/26 (100.0%)** |
| Claude Opus 5.5 | 48.4 | 46.8 | 42.5 | 32.0 | **93.3** | 43.8 | 25/26 (96.2%) |
| GPT-6.1 Sol | 46.4 | 52.1 | 45.0 | 39.6 | 43.9 | 41.4 | 25/26 (96.2%) |
| GPT-6 Astra | 45.9 | 48.8 | 45.6 | 38.4 | 50.7 | 40.9 | 23/26 (88.5%) |
| GPT-6.1 Terra | 42.5 | 47.0 | 35.3 | 38.1 | 52.1 | 38.6 | 24/26 (92.3%) |
| GPT-6 Luna | 13.1 | 13.9 | 14.4 | 7.8 | 16.7 | 10.2 | 10/26 (38.5%) |
| Proprietary Mean | 41.5 | 43.7 | 38.9 | 32.6 | 55.3 | 37.6 | 22.2/26 (85.3%) |
| **Open-Weight Models (8)** | | | | | | | |
| DeepSeek V4.1 Flash 1017 | 27.6 | 35.4 | 20.0 | 21.6 | 30.6 | 23.3 | 15/26 (57.7%) |
| Kimi K3.1 Pro | 26.6 | 30.3 | 28.5 | 18.9 | 24.2 | 24.0 | 14/26 (53.8%) |
| Kimi K3 | 25.4 | 23.4 | 23.4 | 23.1 | 39.5 | 25.5 | 18/26 (69.2%) |
| Step 5 Preview | 19.5 | 19.2 | 17.0 | 20.3 | 24.3 | 17.9 | 12/26 (46.2%) |
| MiMo-V2.6-Pro | 18.6 | 25.3 | 17.7 | 13.9 | 8.5 | 14.2 | 12/26 (46.2%) |
| GLM 5.3 | 18.4 | 19.4 | 12.7 | 21.1 | 23.1 | 14.5 | 11/26 (42.3%) |
| GLM 5.3 Flash | 16.4 | 18.7 | 14.9 | 15.4 | 14.2 | 14.8 | 12/26 (46.2%) |
| MiMo-V2.6-Flash | 15.3 | 20.1 | 14.9 | 16.2 | 0.0 | 13.7 | 11/26 (42.3%) |
| Open-Weight Mean | 21.0 | 24.0 | 18.6 | 18.8 | 20.5 | 18.5 | 13.1/26 (50.5%) |

## C.5 Statistical Uncertainty and Paired Significance Testing

Because each configuration completes one formal run per task under a 1–6 hour development time budget (Section 3.2), leaderboard uncertainty is quantified at the task level following paired evaluation practice (Miller, 2024): for each configuration's overall Score@1 in Table 1, 10,000 bootstrap resamples with replacement are drawn across the 47 tasks and the percentile 95% confidence interval is reported. Unpaired intervals overlap substantially because task difficulty varies widely across the 47 workloads, so paired comparisons over per-task score differences di = sA,i − sB,i are used to remove shared task-difficulty variance. For all 91 model pairs among the 14 configurations, paired bootstrap 95% confidence intervals (10,000 shared task resamples) and unadjusted two-sided paired sign-flip permutation p-values (100,000 draws) are computed. Table 10 presents the full pairwise matrix and Table 11 details key within-tier and cross-tier boundary comparisons.

**Table 10** — Paired Score@1 differences (row minus column, percentage points) across all 14 configurations on the 47 tasks. Stars denote unadjusted two-sided paired sign-flip permutation tests over 100,000 draws (∗ p < 0.05, ∗∗ p < 0.01, ∗∗∗ p < 0.001); blank cells are not significant at p < 0.05. Column numbers are the ranked model IDs on the left.

| # | Model | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Claude Fable 5.2 | 4.3 | 6.3∗ | 6.8 | 10.2∗∗∗ | 25.1∗∗∗ | 26.1∗∗∗ | 27.4∗∗∗ | 33.3∗∗∗ | 34.1∗∗∗ | 34.4∗∗∗ | 36.4∗∗∗ | 37.5∗∗∗ | 39.6∗∗∗ |
| 2 | Claude Opus 5.5 | — | 2.0 | 2.5 | 5.9 | 20.8∗∗∗ | 21.8∗∗∗ | 23.0∗∗∗ | 28.9∗∗∗ | 29.8∗∗∗ | 30.1∗∗∗ | 32.1∗∗∗ | 33.1∗∗∗ | 35.3∗∗∗ |
| 3 | GPT-6.1 Sol | — | — | 0.5 | 3.9 | 18.8∗∗∗ | 19.8∗∗∗ | 21.1∗∗∗ | 27.0∗∗∗ | 27.8∗∗∗ | 28.1∗∗∗ | 30.1∗∗∗ | 31.2∗∗∗ | 33.3∗∗∗ |
| 4 | GPT-6 Astra | — | — | — | 3.4 | 18.3∗∗∗ | 19.3∗∗∗ | 20.6∗∗∗ | 26.5∗∗∗ | 27.3∗∗∗ | 27.6∗∗∗ | 29.6∗∗∗ | 30.7∗∗∗ | 32.8∗∗∗ |
| 5 | GPT-6.1 Terra | — | — | — | — | 14.9∗∗∗ | 15.9∗∗∗ | 17.2∗∗∗ | 23.1∗∗∗ | 23.9∗∗∗ | 24.2∗∗∗ | 26.2∗∗∗ | 27.3∗∗∗ | 29.4∗∗∗ |
| 6 | DeepSeek V4.1 Flash 1017 | — | — | — | — | — | 1.0 | 2.2 | 8.1∗ | 9.0∗ | 9.2∗ | 11.2∗∗ | 12.3∗∗∗ | 14.5∗∗∗ |
| 7 | Kimi K3.1 Pro | — | — | — | — | — | — | 1.2 | 7.1∗∗ | 8.0∗∗ | 8.2∗ | 10.2∗∗∗ | 11.3∗∗∗ | 13.5∗∗∗ |
| 8 | Kimi K3 | — | — | — | — | — | — | — | 5.9∗ | 6.7∗ | 7.0∗ | 9.0∗∗∗ | 10.1∗∗ | 12.3∗∗∗ |
| 9 | Step 5 Preview | — | — | — | — | — | — | — | — | 0.8 | 1.1 | 3.1 | 4.2 | 6.4∗ |
| 10 | MiMo-V2.6-Pro | — | — | — | — | — | — | — | — | — | 0.3 | 2.3 | 3.4 | 5.5 |
| 11 | GLM 5.3 | — | — | — | — | — | — | — | — | — | — | 2.0 | 3.1 | 5.3 |
| 12 | GLM 5.3 Flash | — | — | — | — | — | — | — | — | — | — | — | 1.1 | 3.3 |
| 13 | MiMo-V2.6-Flash | — | — | — | — | — | — | — | — | — | — | — | — | 2.2 |
| 14 | GPT-6 Luna | — | — | — | — | — | — | — | — | — | — | — | — | — |

**Table 11** — Representative paired comparisons across within-tier and cross-tier boundaries on all 47 tasks. ∆ is the mean per-task difference (A − B), Paired SE is the standard error of per-task differences, Paired 95% CI uses 10,000 bootstrap resamples, and p is from an unadjusted two-sided paired sign-flip permutation test (100,000 draws).

| Comparison (A vs. B) | ∆ (pts) | Paired SE | Paired 95% CI | p-value |
|---|---:|---:|---|---:|
| Claude Fable 5.2 vs. Claude Opus 5.5 | +4.3 | 3.16 | [−2.3, +10.0] | 0.187 |
| Claude Fable 5.2 vs. GPT-6.1 Sol | +6.3 | 3.08 | [+0.6, +12.5] | 0.042 |
| Claude Fable 5.2 vs. GPT-6 Astra | +6.8 | 3.63 | [−0.1, +14.1] | 0.067 |
| Claude Fable 5.2 vs. GPT-6.1 Terra | +10.2 | 2.36 | [+5.8, +14.9] | < 0.001 |
| GPT-6.1 Sol vs. GPT-6 Astra | +0.5 | 2.65 | [−4.8, +5.6] | 0.855 |
| GPT-6.1 Terra vs. DeepSeek V4.1 Flash 1017 | +14.9 | 3.42 | [+8.4, +21.7] | < 0.001 |
| DeepSeek V4.1 Flash 1017 vs. Kimi K3.1 Pro | +1.0 | 3.10 | [−4.8, +7.1] | 0.754 |
| DeepSeek V4.1 Flash 1017 vs. Kimi K3 | +2.2 | 4.16 | [−5.7, +10.4] | 0.602 |
| Kimi K3 vs. Step 5 Preview | +5.9 | 2.52 | [+1.0, +10.7] | 0.022 |
| Step 5 Preview vs. GPT-6 Luna | +6.4 | 3.08 | [+0.7, +12.6] | 0.039 |

## C.6 Category-Level Breakdowns

Complementing Section 4.2, Tables 12 and 13 report complete 14-model Score@1 breakdowns across all taxonomy dimensions, design axes, and provenance splits. Three quantitative patterns stand out:

1. **Proprietary lead is wide except on Model Training and Code.** Proprietary configurations maintain a wide lead across pipeline and data categories (+15.8 to +29.0 points) except on Model Training (+7.2) and Code (+3.0), where even weaker models achieve competitive scores — GPT-6 Luna reaches 29.1 on Model Training versus 9.4 on Core Search Pipeline — although GPT-6 Luna (13.1 overall) lowers the proprietary group mean.
2. **Quality-gated efficiency outcomes are bimodal.** The +43.4-point group gap on quality-gated efficiency tasks (57.5 versus 14.1): Claude Opus 5.5 (91.9) and Claude Fable 5.2 (90.5) clear both gates reliably; GPT-6.1 Terra (62.5), GPT-6.1 Sol (52.7), and GPT-6 Astra (47.5) lose credit on partial gate failures; GPT-6 Luna, MiMo-V2.6-Pro, and MiMo-V2.6-Flash score 0.0 across all five tasks.
3. **Baseline-improvement tasks are harder, but the group margin is stable.** All 14 configurations score lower on baseline-improvement tasks than on from-scratch tasks (proprietary mean 35.3 versus 43.2; open-weight mean 15.9 versus 22.3), yet the proprietary–open-weight margin remains tightly bounded between +19.4 and +21.5 points across starting point, network policy, compute environment, and task provenance.

**Table 12** — Full 14-model Score@1 (%) breakdown across the three search-stack stages and six primary data types (all 23 GPU tasks run on an identical single NVIDIA A100-SXM4 40GB GPU). Bold marks the highest score in each column.

| Model | All (47) | Pipe. (31) | Train (8) | RAG (8) | Text (19) | LDoc (8) | Vec (6) | MM (6) | Struct (5) | Code (3) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Proprietary Models (6)** | | | | | | | | | | |
| Claude Fable 5.2 | **52.7** | **56.0** | 39.0 | **53.9** | **57.0** | 52.4 | 52.4 | **53.5** | 45.6 | **37.9** |
| Claude Opus 5.5 | 48.4 | 49.2 | **43.0** | 50.8 | 55.3 | **53.2** | 51.5 | 47.8 | 21.9 | 31.2 |
| GPT-6.1 Sol | 46.4 | 50.2 | 33.2 | 44.8 | 47.3 | 40.4 | **55.6** | 49.6 | **46.0** | 33.1 |
| GPT-6 Astra | 45.9 | 46.2 | 37.6 | 53.2 | 49.4 | 49.5 | 53.8 | 47.4 | 25.7 | 29.7 |
| GPT-6.1 Terra | 42.5 | 44.1 | 33.9 | 45.2 | 42.6 | 45.5 | 53.9 | 40.9 | 33.3 | 30.0 |
| GPT-6 Luna | 13.1 | 9.4 | 29.1 | 11.4 | 12.9 | 16.6 | 6.8 | 14.5 | 15.5 | 11.2 |
| Proprietary Mean | 41.5 | 42.5 | 36.0 | 43.2 | 44.1 | 42.9 | 45.7 | 42.3 | 31.3 | 28.8 |
| **Open-Weight Models (8)** | | | | | | | | | | |
| DeepSeek V4.1 Flash 1017 | 27.6 | 27.0 | 24.9 | 32.5 | 26.3 | 34.5 | 30.6 | 22.4 | 22.4 | 30.2 |
| Kimi K3.1 Pro | 26.6 | 22.4 | 33.4 | 35.9 | 28.2 | 31.4 | 19.4 | 33.7 | 13.3 | 26.4 |
| Kimi K3 | 25.4 | 20.4 | 41.9 | 28.2 | 28.4 | 30.8 | 16.0 | 23.2 | 16.2 | 30.2 |
| Step 5 Preview | 19.5 | 16.6 | 30.9 | 19.1 | 21.7 | 20.4 | 23.4 | 17.5 | 5.6 | 22.2 |
| MiMo-V2.6-Pro | 18.6 | 17.5 | 24.7 | 16.9 | 18.1 | 21.4 | 6.2 | 21.3 | 22.8 | 27.0 |
| GLM 5.3 | 18.4 | 14.8 | 28.1 | 22.4 | 21.7 | 20.6 | 20.1 | 4.0 | 18.0 | 17.3 |
| GLM 5.3 Flash | 16.4 | 13.2 | 30.0 | 15.0 | 18.6 | 17.2 | 8.9 | 14.5 | 10.7 | 27.7 |
| MiMo-V2.6-Flash | 15.3 | 13.2 | 16.7 | 22.0 | 11.8 | 25.0 | 9.2 | 14.7 | 14.7 | 25.8 |
| Open-Weight Mean | 21.0 | 18.1 | 28.8 | 24.0 | 21.9 | 25.2 | 16.7 | 18.9 | 15.5 | 25.8 |
| Gap (∆, Prop. − Open) | +20.5 | +24.4 | +7.2 | +19.2 | +22.2 | +17.7 | +29.0 | +23.4 | +15.8 | +3.0 |

**Table 13** — Full 14-model Score@1 (%) breakdown across starting point, optimization objective, network policy, compute environment, and task provenance (bold marks the highest score in each column). The chunk ends within this table's header, so only the column structure is present in the source chunk:

| Model | Scratch (37) | Base. (10) | Qual. (42) | Eff. (5) | API (26) | Off. (21) | CPU (24) | GPU (23) | Res. (32) | Exp. (15) |
|---|---|---|---|---|---|---|---|---|---|---|

**Covers:** Appendix C continued — contextualizing absolute score levels across the four scoring regimes and formula-embedded reference anchors (Table 9, source pp. 31–32); C.5 Statistical Uncertainty and Paired Significance Testing (Tables 10–11, source p. 32); C.6 Category-Level Breakdowns (Tables 12–13, source p. 33; Table 13 appears in the chunk only up to its header row).
