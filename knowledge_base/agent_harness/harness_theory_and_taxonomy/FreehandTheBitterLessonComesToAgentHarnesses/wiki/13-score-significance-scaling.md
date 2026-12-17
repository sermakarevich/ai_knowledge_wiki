[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Score Significance Scales Predictably with Task-Set
**In one sentence:** Freehand's score leads become individually significant as task-set size grows because CI width shrinks from ~9 pp at N=63–70 to 2.5 pp at N=600, while its cost savings are significant in nearly every comparison regardless of size.
## Key points
- Across the full 42-comparison family, 25/42 reach unadjusted p < 0.05, 18/42 have two-level bootstrap 95% CIs strictly excluding zero, and 9/42 survive strict 42-test Holm–Bonferroni correction (10/42 under Wilcoxon signed-rank with 42-test Holm).
- Within the primary family of 11 first-party comparisons, 7/11 reach unadjusted p < 0.05 and 4/11 survive 11-test Holm correction: OSWorld 2.1 Astra p Holm,11 = 0.010 and Opus 0.026, AutomationBench Astra 0.001 and Opus < 0.001, with ALE Opus at 0.052.
- Statistical power tracks task count closely: mean half-width of the score 95% CI shrinks from 9.1 pp on TB-Science (N = 70) and 7.3 pp on Terminal-Bench 4 (N = 63) to 5.1 pp on OSWorld 2.1 (N = 108), 3.9 pp on ALE (N = 105), and 2.5 pp on AutomationBench (N = 600).
- Consequently, on the three larger benchmarks (N ≥ 105) Freehand's score lead over heavy first-party and open-source harnesses (Codex, Claude Code, OpenCode, DeepSeek Harness) is individually significant in nearly every setting, whereas 63–70 binary tasks over 3–5 rounds lack power to resolve 2–6 pp differences individually.
- Against DeepSeek Harness across 10 frontier settings, Freehand outscores it in all 10/10 (+2.4 to +11.0 pp) with 6/10 individually significant at p < 0.05, and cuts per-task cost decisively in all 10/10 at p cost ≤ 0.011 (9/10 surviving full 42-test Holm at p Holm ≤ 0.005; 10/10 passing Wilcoxon at p Wilc ≤ 0.0007), by 75%–86% on the four long-horizon GPT-6-astra benchmarks (R = 0.14–0.25) and 72% on OSWorld 2.1 Opus (R = 0.28).
- Cost reductions are overwhelming across the entire table — 38/42 reach unadjusted p cost < 0.05 and 33/42 survive full 42-test Holm on mean differences (including 10/11 first-party) — and the rank-based Wilcoxon check confirms 41/42 survive full 42-test Holm (p Wilc < 0.0001 in all 11/11 first-party), with the TB-Science GPT-6-astra vs Codex exception (permutation mean p cost = 0.197 vs Wilcoxon p < 0.001) attributed to a handful of ultra-long scientific tasks inflating mean-cost variance.
- Normalized runtime is fastest on average for Freehand (31.7 min across the 10 Astra/Opus settings, 13.0% faster than Pi at p < 0.001 and 9.8% faster than DeepSeek Harness), with large speedups on OSWorld 2.1, Terminal-Bench 4, ALE, and AutomationBench, while running longer than Codex on TB-Science GPT-6-astra (+23.5 min, p < 0.001), where Codex frequently terminates earlier with lower pass rates.
- Controlled ablations show removing context self-management gives near-zero score differences (−0.3 pp on TB4, p = 1.00; +0.3 pp on ALE, p = 0.820) with formal ±3 pp equivalence confirmed on ALE (90% TOST interval [−2.0, +2.6] pp) but not certifiable on TB4 ([−5.1, +4.4] pp), while restoring Codex's prompt and tools jumps cost highly significantly (1.52× on TB4 and 1.67× on ALE, both p < 0.001) and drops accuracy on ALE (−3.8 pp, 95% CI [−7.6, −0.5], p = 0.016; Holm over 4 ablation score tests p = 0.064); the chunk then begins lower-tier and DiD interaction results but truncates mid-sentence at "two-family".
---
## Score significance scales with task-set size
**Covers:** Score significance scales predictably with task-set size — 42-comparison family and power vs N

> "Score significance scales predictably with task-set size."

> "Across the full 42-comparison family, 25/42 comparisons reach unadjusted p < 0.05, 18/42 have two-level bootstrap 95% CIs strictly excluding zero, and 9/42 survive strict 42-test Holm–Bonferroni correction (10/42 under Wilcoxon signed-rank with 42-test Holm)."

> "Within the primary family of 11 first-party comparisons, 7/11 reach unadjusted p < 0.05 and 4/11 survive 11-test Holm correction (OSWorld 2.1 Astra p Holm,11 = 0.010 and Opus 0.026; AutomationBench Astra 0.001 and Opus < 0.001, with ALE Opus at 0.052)."

> "Statistical power tracks task count closely: the mean half-width of the score 95% CI shrinks from 9.1 pp on TB-Science (N = 70) and 7.3 pp on Terminal-Bench 4 (N = 63) to 5.1 pp on OSWorld 2.1 (N = 108), 3.9 pp on ALE (N = 105), and 2.5 pp on AutomationBench (N = 600)."

> "Consequently, on the three larger benchmarks (N ≥ 105), Freehand's score lead over heavy first-party and open-source harnesses (Codex, Claude Code, OpenCode, DeepSeek Harness) is individually significant in nearly every setting, whereas 63–70 binary tasks over 3–5 rounds lack power to resolve 2–6 pp differences individually."

## DeepSeek Harness pairwise results
**Covers:** DeepSeek Harness pairwise results — 10 frontier settings, score and cost

> "Across its 10 frontier settings, Freehand outscores DeepSeek Harness in all 10/10 (+2.4 to +11.0 pp), with 6/10 individually significant at p < 0.05"

Individually significant 6/10, as listed in the chunk:

| Setting | ∆ (pp) | p | p Holm where given |
|---|---|---|---|
| Terminal-Bench 4 Astra | +6.0 | 0.042 | — |
| TB-Science Astra | +11.0 | 0.034 | — |
| ALE Astra | +7.2 | < 0.001 | 0.004 |
| OSWorld 2.1 Astra | +9.4 | 0.003 | — |
| AutomationBench Astra | +5.7 | < 0.001 | < 0.001 |
| AutomationBench Opus | +3.7 | 0.002 | — |

> "Cost savings over DeepSeek Harness are decisive in every setting: all 10/10 reach p cost ≤ 0.011 (9/10 surviving full 42-test Holm at p Holm ≤ 0.005, and 10/10 passing Wilcoxon at p Wilc ≤ 0.0007), cutting per-task cost by 75%–86% on the four long-horizon GPT-6-astra benchmarks (R = 0.14–0.25) and 72% on OSWorld 2.1 Opus (R = 0.28)."

## Broad-based cost savings and runtime profile
**Covers:** Broad-based cost savings and runtime profile — 42 comparisons, Wilcoxon check, normalized runtime

> "Cost reductions are overwhelming across the entire table: 38/42 comparisons reach unadjusted p cost < 0.05 and 33/42 survive full 42-test Holm correction on mean differences (including 10/11 first-party comparisons)."

> "Because a handful of ultra-long scientific tasks inflate mean-cost variance on TB-Science GPT-6-astra (where permutation mean tests yield p cost = 0.197 vs. Codex), the rank-based Wilcoxon signed-rank test provides an essential check: 41 of 42 comparisons survive full 42-test Holm correction under Wilcoxon (p Wilc < 0.0001 in all 11/11 first-party comparisons), confirming that Freehand lowers cost on the vast majority of individual tasks rather than merely on outliers."

> "Normalized runtime is fastest on average for Freehand (31.7 min across the 10 Astra/Opus settings, 13.0% faster than Pi at p < 0.001 and 9.8% faster than DeepSeek Harness), with large speedups on OSWorld 2.1, Terminal-Bench 4, ALE, and AutomationBench, while running longer than Codex on TB-Science GPT-6-astra (+23.5 min, p < 0.001), where Codex frequently terminates earlier with lower pass rates."

## Table 12 — complete task-level paired significance tests for all 42 comparisons
**Covers:** Table 12 (Table 2 companions) — ∆, 95% CI, p, p Holm, W/T/L, Cost R, p cost / p Wilc, ∆t

Table legend (verbatim):

> "Table 12 Complete task-level paired significance tests for all 42 Freehand-versus-baseline comparisons in Table 2. [†] First-party harness. ∆: Freehand minus baseline score (pp); 95% CI via two-level cluster bootstrap (20,000 replicates); p: two-sided paired sign-flip permutation (50,000 replicates); p Holm: Holm–Bonferroni adjusted over all 42 score comparisons (bold indicates p Holm < 0.05). W/T/L: tasks where Freehand's round-averaged score is higher/equal/lower. Cost R = c̄[F]/c̄[B] (< 1: Freehand cheaper; bold indicates Holm-adjusted p cost < 0.05 over all 42 cost tests); p cost /p Wilc reports sign-flip permutation and Wilcoxon signed-rank p-values on task cost differences. ∆t: normalized net runtime difference in minutes (Appendix H; bold indicates Freehand faster with p < 0.05; [‡] cell-level aligned difference, raw task-level p < 0.001)."

Terminal-Bench 4 (N = 63), GPT-6-astra:

| Baseline | ∆ (pp) | 95% CI | p | p Holm | W/T/L | Cost R | 95% CI | p cost / p Wilc | ∆t (p) |
|---|---|---|---|---|---|---|---|---|---|
| Codex [†] | +2.5 | [−3.8, +8.9] | 0.414 | 1.00 | 13/45/5 | 0.54 | [0.41, 0.68] | < 0.001 / < 0.001 | −0.2 (0.822) |
| OpenCode | +2.9 | [−3.5, +9.5] | 0.390 | 1.00 | 12/44/7 | 0.63 | [0.55, 0.71] | < 0.001 / < 0.001 | −2.4 (0.009) |
| mini-swe-agent | +3.5 | [−3.5, +10.5] | 0.312 | 1.00 | 14/40/9 | 0.77 | [0.56, 1.00] | 0.046 / < 0.001 | −0.4 (0.730) |
| Pi | +6.0 | [−1.6, +14.0] | 0.113 | 1.00 | 15/41/7 | 0.82 | [0.73, 0.94] | < 0.001 / < 0.001 | −0.6 (0.561) |
| DeepSeek Harness | +6.0 | [0.0, +12.7] | 0.042 | 0.834 | 16/40/7 | 0.20 | [0.17, 0.23] | < 0.001 / < 0.001 | −14.5 (< 0.001) |

Terminal-Bench 4 (N = 63), Claude Opus 5.5:

| Baseline | ∆ (pp) | 95% CI | p | p Holm | W/T/L | Cost R | 95% CI | p cost / p Wilc | ∆t (p) |
|---|---|---|---|---|---|---|---|---|---|
| Claude Code [†] | +7.0 | [−1.0, +14.9] | 0.060 | 1.00 | 20/34/9 | 0.69 | [0.61, 0.78] | < 0.001 / < 0.001 | −4.3 (0.037) |
| OpenCode | +13.0 | [+4.8, +21.9] | 0.001 | 0.047 | 21/36/6 | 0.77 | [0.62, 0.97] | 0.030 / 0.014 | −3.8 (0.479) |
| Pi | +4.8 | [−1.9, +11.7] | 0.100 | 1.00 | 17/37/9 | 0.65 | [0.53, 0.79] | < 0.001 / < 0.001 | −7.8 (0.037) |
| DeepSeek Harness | +4.4 | [−3.2, +12.1] | 0.205 | 1.00 | 20/34/9 | 0.82 | [0.71, 0.97] | 0.011 / 0.001 | +4.2 (0.133) |
| Gemini 4 Carbon [Gemini] [CLI] [†] | +7.6 | [−0.6, +16.2] | 0.047 | 0.856 | 22/28/13 | 0.64 | [0.56, 0.75] | < 0.001 / < 0.001 | +0.7 (0.905) |

TB-Science (N = 70), GPT-6-astra:

| Baseline | ∆ (pp) | 95% CI | p | p Holm | W/T/L | Cost R | 95% CI | p cost / p Wilc | ∆t (p) |
|---|---|---|---|---|---|---|---|---|---|
| Codex [†] | +5.7 | [−2.9, +14.3] | 0.142 | 1.00 | 20/41/9 | 0.66 | [0.38, 1.25] | 0.197 / < 0.001 | +23.5 (< 0.001) |
| OpenCode | +2.9 | [−5.2, +11.0] | 0.446 | 1.00 | 15/45/10 | 0.86 | [0.52, 1.51] | 0.731 / < 0.001 | +11.1 (0.039) |
| Pi | +1.0 | [−7.1, +9.0] | 0.883 | 1.00 | 15/42/13 | 0.92 | [0.60, 1.48] | 0.888 / < 0.001 | +11.5 (0.016) |
| DeepSeek Harness | +11.0 | [0.0, +21.9] | 0.034 | 0.737 | 24/36/10 | 0.14 | [0.09, 0.24] | < 0.001 / < 0.001 | −9.4 (0.300) |

TB-Science (N = 70), Claude Opus 5.5:

| Baseline | ∆ (pp) | 95% CI | p | p Holm | W/T/L | Cost R | 95% CI | p cost / p Wilc | ∆t (p) |
|---|---|---|---|---|---|---|---|---|---|
| Claude Code [†] | +1.0 | [−8.1, +10.0] | 0.891 | 1.00 | 15/40/15 | 0.63 | [0.52, 0.77] | < 0.001 / < 0.001 | −3.2 (0.681) |
| OpenCode | +15.7 | [+6.2, +25.2] | < 0.001 | 0.010 | 28/35/7 | 0.86 | [0.68, 1.14] | 0.258 / 0.075 | +14.3 (0.105) |
| Pi | +8.1 | [−0.5, +16.7] | 0.018 | 0.450 | 21/43/6 | 0.74 | [0.62, 0.89] | < 0.001 / < 0.001 | −34.2 (0.001) |
| DeepSeek Harness | +5.7 | [−3.8, +15.2] | 0.170 | 1.00 | 21/35/14 | 0.67 | [0.54, 0.84] | < 0.001 / < 0.001 | +19.3 (0.010) |

Agents' Last Exam (N = 105), GPT-6-astra:

| Baseline | ∆ (pp) | 95% CI | p | p Holm | W/T/L | Cost R | 95% CI | p cost / p Wilc | ∆t (p) |
|---|---|---|---|---|---|---|---|---|---|
| Codex [†] | +3.9 | [0.0, +8.2] | 0.045 | 0.856 | 32/58/15 | 0.44 | [0.34, 0.58] | < 0.001 / < 0.001 | +1.0 (0.307) |
| OpenCode | +3.9 | [+0.5, +7.7] | 0.016 | 0.421 | 29/57/19 | 0.55 | [0.47, 0.66] | < 0.001 / < 0.001 | −3.6 (< 0.001) |
| Pi | +1.0 | [−1.7, +3.9] | 0.469 | 1.00 | 23/64/18 | 0.75 | [0.66, 0.86] | < 0.001 / < 0.001 | −0.5 (0.623) |
| DeepSeek Harness | +7.2 | [+3.0, +12.0] | < 0.001 | 0.004 | 32/57/16 | 0.25 | [0.22, 0.29] | < 0.001 / < 0.001 | −3.3 (0.021) |

Agents' Last Exam (N = 105), Claude Opus 5.5:

| Baseline | ∆ (pp) | 95% CI | p | p Holm | W/T/L | Cost R | 95% CI | p cost / p Wilc | ∆t (p) |
|---|---|---|---|---|---|---|---|---|---|
| Claude Code [†] | +4.2 | [+0.5, +8.2] | 0.007 | 0.200 | 34/53/18 | 0.52 | [0.44, 0.67] | < 0.001 / < 0.001 | −5.5 (< 0.001) |
| OpenCode | +2.7 | [−0.7, +6.4] | 0.039 | 0.827 | 30/55/20 | 0.75 | [0.61, 0.89] | < 0.001 / < 0.001 | −2.4 (0.176) |
| Pi | +4.4 | [+0.7, +8.2] | 0.002 | 0.077 | 38/52/15 | 0.82 | [0.69, 0.95] | < 0.001 / < 0.001 | −1.5 (0.321) |
| DeepSeek Harness | +2.6 | [−2.0, +7.3] | 0.233 | 1.00 | 30/54/21 | 0.53 | [0.42, 0.66] | < 0.001 / < 0.001 | −2.8 (0.149) |

OSWorld 2.1 (N = 108), GPT-6-astra:

| Baseline | ∆ (pp) | 95% CI | p | p Holm | W/T/L | Cost R | 95% CI | p cost / p Wilc | ∆t (p) |
|---|---|---|---|---|---|---|---|---|---|
| Codex [†] | +8.0 | [+2.8, +13.5] | 0.001 | 0.039 | 40/35/33 | 0.29 | [0.21, 0.42] | < 0.001 / < 0.001 | −11.3 (< 0.001) |
| OpenCode | +5.4 | [+0.4, +10.7] | 0.022 | 0.531 | 39/33/36 | 0.37 | [0.28, 0.48] | < 0.001 / < 0.001 | −13.3 (< 0.001) |
| Pi | +4.3 | [−0.3, +9.0] | 0.032 | 0.727 | 44/32/32 | 0.53 | [0.41, 0.68] | < 0.001 / < 0.001 | −8.1 (< 0.001) |
| DeepSeek Harness | +9.4 | [+3.0, +15.8] | 0.003 | 0.089 | 47/34/27 | 0.22 | [0.17, 0.27] | < 0.001 / < 0.001 | −15.4 (< 0.001) |

OSWorld 2.1 (N = 108), Claude Opus 5.5:

| Baseline | ∆ (pp) | 95% CI | p | p Holm | W/T/L | Cost R | 95% CI | p cost / p Wilc | ∆t (p) |
|---|---|---|---|---|---|---|---|---|---|
| Claude Code [†] | +5.2 | [+1.1, +9.7] | 0.003 | 0.095 | 42/38/28 | 0.47 | [0.39, 0.56] | < 0.001 / < 0.001 | −12.7 (< 0.001) |
| OpenCode | +9.2 | [+4.2, +14.5] | < 0.001 | 0.002 | 48/39/21 | 0.77 | [0.59, 1.05] | 0.050 / < 0.001 | −1.7 (0.391) |
| Pi | +7.2 | [+1.9, +12.9] | 0.006 | 0.166 | 45/34/29 | 0.75 | [0.57, 1.03] | 0.033 / < 0.001 | −6.2 (0.151) |
| DeepSeek Harness | +2.4 | [−2.1, +7.1] | 0.261 | 1.00 | 31/47/30 | 0.28 | [0.16, 0.59] | < 0.001 / < 0.001 | −10.5 (0.003) |

AutomationBench (N = 600), GPT-6-astra:

| Baseline | ∆ (pp) | 95% CI | p | p Holm | W/T/L | Cost R | 95% CI | p cost / p Wilc | ∆t (p) |
|---|---|---|---|---|---|---|---|---|---|
| Codex [†] | +4.8 | [+2.2, +7.2] | < 0.001 | 0.003 | 71/498/31 | 0.69 | [0.67, 0.70] | < 0.001 / < 0.001 | −0.2 (< 0.001) |
| OpenCode | +5.0 | [+2.6, +7.4] | < 0.001 | 0.002 | 75/496/29 | 0.68 | [0.66, 0.69] | < 0.001 / < 0.001 | −0.6 (< 0.001) |
| Pi | +1.7 | [−0.5, +3.8] | 0.087 | 1.00 | 54/509/37 | 0.95 | [0.94, 0.97] | < 0.001 / < 0.001 | 0.0 (0.950) |
| DeepSeek Harness | +5.7 | [+3.2, +8.2] | < 0.001 | 0.001 | 81/488/31 | 0.57 | [0.55, 0.58] | < 0.001 / < 0.001 | −1.6 (< 0.001) |

AutomationBench (N = 600), Claude Opus 5.5:

| Baseline | ∆ (pp) | 95% CI | p | p Holm | W/T/L | Cost R | 95% CI | p cost / p Wilc | ∆t (p) |
|---|---|---|---|---|---|---|---|---|---|
| Claude Code [†] | +6.5 | [+3.8, +9.3] | < 0.001 | 0.001 | 95/465/40 | 0.70 | [0.69, 0.71] | < 0.001 / < 0.001 | −0.1 (< 0.001) |
| OpenCode | +3.4 | [+0.9, +5.9] | 0.003 | 0.081 | 71/486/43 | 0.83 | [0.82, 0.84] | < 0.001 / < 0.001 | −0.2 (< 0.001) |
| Pi | +1.1 | [−1.3, +3.6] | 0.364 | 1.00 | 60/495/45 | 0.93 | [0.91, 0.94] | < 0.001 / < 0.001 | −0.1 (< 0.001) |
| DeepSeek Harness | +3.7 | [+1.1, +6.2] | 0.002 | 0.062 | 70/491/39 | 0.79 | [0.78, 0.80] | < 0.001 / < 0.001 | −0.4 (< 0.001) |

No figures are referenced in this chunk, so none are embedded.

## Controlled ablations and the crutch-to-cage interaction test (G.4, opening)
**Covers:** G.4 Controlled Ablations and the Crutch-to-Cage Interaction Test — Tables 13 and 14 framing, controlled ablations, lower-tier models and DiD start (chunk truncates mid-sentence)

> "Tables 13 and 14 extend the same paired framework to the controlled factor ablations (Table 7) and the cross-scale crutch-to-cage comparisons (Table 8)."

Controlled ablations (Table 13):

> "(1) Removing context self-management (w/o Self-Management): Score differences are near zero on both benchmarks (−0.3 pp on TB4, p = 1.00; +0.3 pp on ALE, p = 0.820). On ALE (N = 105), the 90% TOST bootstrap interval [−2.0, +2.6] pp lies entirely within the ±3 pp equivalence margin, formally confirming score equivalence; on TB4 (N = 63), the 90% interval [−5.1, +4.4] pp is wider than ±3 pp, so the data show no detectable difference without formally certifying equivalence at ±3 pp."

> "Meanwhile, replacing self-management with 90% fixed compaction significantly increases per-task cost on ALE (1.18×, p < 0.001) and yields a modest increase on TB4 (1.06×, p = 0.132)."

> "(2) Restoring Codex's prompt and tools (+Codex Prompt+Tools): Cost jumps highly significantly on both benchmarks (1.52× on TB4 and 1.67× on ALE, both p < 0.001). Accuracy drops significantly on ALE (−3.8 pp, 95% CI [−7.6, −0.5], p = 0.016; Holm-adjusted over the 4 ablation score tests p = 0.064) and trends in the same direction on TB4 (−2.5 pp, p = 0.428, underpowered at N = 63)."

Lower-tier models and direct crutch-to-cage interaction tests (Table 14):

> "On TerminalBench 4 (N = 63, 5 rounds), first-party harnesses outscore Freehand on every lower-tier model: Claude Code leads by +6.7 pp on Claude Sonnet 5.5 (Freehand −6.7 pp, p = 0.024; Holm-adjusted over the two registered lower-tier pairs p = 0.047), Codex leads by +5.7 pp on GPT-6 Sol (Freehand −5.7 pp, p = 0.057, paired t-test p = 0.043, while Freehand remains 58% cheaper at R = 0.42, p < 0.001), and on self-hosted DeepSeek V4.1 Flash DeepSeek Harness leads by +5.1 pp across 5 rounds (28.9% vs. 23.8%, Table 8)."

> "Crucially, testing the crutch-to-cage hypothesis directly via the paired capability × harness DiD interaction on the identical 63 Terminal-Bench 4 tasks (Table 14) confirms that the reversal is statistically significant rather than a chance fluctuation:"

> "Claude family (Sonnet 5.5 → Opus 5.5, Claude Code): Freehand's gap flips from −6.7 pp to +7.0 pp—a net reversal of +13.7 pp (95% CI [+4.1, +23.5] pp; sign-flip p < 0.001, two-family"

Note: the source chunk ends mid-sentence at "two-family" here, so the remainder of the DiD sentence and any following Table 13/14 rows are not present in this chunk.
