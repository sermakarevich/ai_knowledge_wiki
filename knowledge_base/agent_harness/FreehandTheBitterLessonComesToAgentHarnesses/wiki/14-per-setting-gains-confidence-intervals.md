[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Per-Setting Gains with Confidence Intervals
**In one sentence:** Per-setting paired tests show Freehand's score gains over baseline harnesses with 95% intervals across five benchmarks, plus ablation and crutch-to-cage interaction tests confirming the reversal is statistically significant.
## Key points
- The table reports Freehand-minus-baseline score gaps in percentage points (∆ pp) with 95% CIs, p-values, Holm-adjusted p-values, win/tie/loss counts, cost ratios, and time deltas per benchmark-model-baseline setting.
- On Terminal-Bench 4 (N = 63), the largest gain is +13.0 pp over OpenCode on Claude Opus 5.5 (95% CI [+4.8, +21.9], p = 0.001, Holm p = 0.047).
- On TB-Science (N = 70), the largest gain is +15.7 pp over OpenCode on Claude Opus 5.5 (95% CI [+6.2, +25.2], p < 0.001, Holm p = 0.010).
- On OSWorld 2.1 (N = 108), Freehand gains +9.4 pp over DeepSeek Harness on GPT-6-astra (95% CI [+3.0, +15.8], p = 0.003) and +9.2 pp over OpenCode on Claude Opus 5.5 (p < 0.001, Holm p = 0.002).
- On AutomationBench (N = 600), gains are smaller but highly significant, e.g. +5.7 pp over DeepSeek Harness on GPT-6-astra (95% CI [+3.2, +8.2], p < 0.001, Holm p < 0.001).
- Removing context self-management gives near-zero score change (−0.3 pp on TB4, p = 1.00; +0.3 pp on ALE, p = 0.820), with equivalence formally confirmed on ALE (90% interval [−2.0, +2.6] pp inside ±3 pp) but not on TB4 ([−5.1, +4.4] pp wider than ±3 pp).
- Restoring Codex's prompt and tools raises cost sharply (1.54× on TB4 and 1.68× on ALE, both p < 0.001) and lowers accuracy on ALE (−3.8 pp, 95% CI [−7.6, −0.5], p = 0.016).
- The paired capability × harness interaction confirms the crutch-to-cage reversal: pooled net reversal +11.0 pp (95% CI [+3.7, +18.6] pp; sign-flip p < 0.001), with +13.7 pp in the Claude family and +8.3 pp in the GPT-6 family.
---
## Per-setting Freehand-minus-baseline table (∆ pp, 95% CI, cost, time)
**Covers:** chunk lines 1–60 (Benchmark / Model / Baseline / ∆ (pp) / 95% CI / p / pHolm / W/T/L / Cost R / 95% CI / pcost / pWilc / ∆t table)

| Benchmark | Model | Baseline | ∆ (pp) 95% CI | p / pHolm | W/T/L | Cost R 95% CI | ∆t (p) |
|---|---|---|---|---|---|---|---|
| Terminal-Bench 4 (N=63) | GPT-6-astra | Codex† | +2.5 [−3.8, +8.9] | 0.414 / 1.00 | 13/45/5 | 0.53 [0.39, 0.67] | −0.3 (0.818) |
| Terminal-Bench 4 (N=63) | GPT-6-astra | OpenCode | +2.9 [−3.5, +9.5] | 0.390 / 1.00 | 12/44/7 | 0.58 [0.51, 0.67] | −2.4 (0.009) |
| Terminal-Bench 4 (N=63) | GPT-6-astra | mini-swe-agent | +3.5 [−3.5, +10.5] | 0.312 / 1.00 | 14/40/9 | 0.74 [0.52, 0.98] | −0.4 (0.730) |
| Terminal-Bench 4 (N=63) | GPT-6-astra | Pi | +6.0 [−1.6, +14.0] | 0.113 / 1.00 | 15/41/7 | 0.80 [0.71, 0.91] | −0.6 (0.568) |
| Terminal-Bench 4 (N=63) | GPT-6-astra | DeepSeek Harness | +6.0 [0.0, +12.7] | 0.042 / 0.834 | 16/40/7 | 0.19 [0.16, 0.23] | −14.5 (<0.001) |
| Terminal-Bench 4 (N=63) | Claude Opus 5.5 | Claude Code† | +7.0 [−1.0, +14.9] | 0.060 / 1.00 | 20/34/9 | 0.69 [0.61, 0.78] | −4.3 (0.036) |
| Terminal-Bench 4 (N=63) | Claude Opus 5.5 | OpenCode | +13.0 [+4.8, +21.9] | 0.001 / 0.047 | 21/36/6 | 0.77 [0.62, 0.97] | −3.8 (0.473) |
| Terminal-Bench 4 (N=63) | Claude Opus 5.5 | Pi | +4.8 [−1.9, +11.7] | 0.100 / 1.00 | 17/37/9 | 0.65 [0.53, 0.79] | −7.8 (0.037) |
| Terminal-Bench 4 (N=63) | Claude Opus 5.5 | DeepSeek Harness | +4.4 [−3.2, +12.1] | 0.205 / 1.00 | 20/34/9 | 0.82 [0.71, 0.97] | +4.2 (0.135) |
| Terminal-Bench 4 (N=63) | Gemini 4 Carbon | Gemini CLI | +7.6 [−0.6, +16.2] | 0.047 / 0.856 | 22/28/13 | — | +0.7 (0.905) |
| TB-Science (N=70) | GPT-6-astra | Codex† | +5.7 [−2.9, +14.3] | 0.142 / 1.00 | 20/41/9 | 0.59 [0.35, 1.08] | +23.5 (<0.001) |
| TB-Science (N=70) | GPT-6-astra | OpenCode | +2.9 [−5.2, +11.0] | 0.446 / 1.00 | 15/45/10 | 0.77 [0.49, 1.31] | +11.2 (0.038) |
| TB-Science (N=70) | GPT-6-astra | Pi | +1.0 [−7.1, +9.0] | 0.883 / 1.00 | 15/42/13 | 0.86 [0.58, 1.34] | +11.5 (0.015) |
| TB-Science (N=70) | GPT-6-astra | DeepSeek Harness | +11.0 [0.0, +21.9] | 0.034 / 0.737 | 24/36/10 | 0.14 [0.09, 0.22] | −9.5 (0.297) |
| TB-Science (N=70) | Claude Opus 5.5 | Claude Code† | +1.0 [−8.1, +10.0] | 0.891 / 1.00 | 15/40/15 | 0.63 [0.52, 0.77] | −3.2 (0.681) |
| TB-Science (N=70) | Claude Opus 5.5 | OpenCode | +15.7 [+6.2, +25.2] | <0.001 / 0.010 | 28/35/7 | 0.87 [0.69, 1.15] | +14.3 (0.105) |
| TB-Science (N=70) | Claude Opus 5.5 | Pi | +8.1 [−0.5, +16.7] | 0.018 / 0.450 | 21/43/6 | 0.74 [0.62, 0.89] | −34.2 (<0.001) |
| TB-Science (N=70) | Claude Opus 5.5 | DeepSeek Harness | +5.7 [−3.8, +15.2] | 0.170 / 1.00 | 21/35/14 | 0.67 [0.54, 0.84] | +19.3 (0.010) |
| Agents' Last Exam (N=105) | GPT-6-astra | Codex† | +3.9 [−0.0, +8.2] | 0.045 / 0.856 | 32/58/15 | 0.43 [0.33, 0.57] | +1.0 (0.306) |
| Agents' Last Exam (N=105) | GPT-6-astra | OpenCode | +3.9 [+0.5, +7.7] | 0.016 / 0.421 | 29/57/19 | 0.51 [0.43, 0.61] | −3.6 (<0.001) |
| Agents' Last Exam (N=105) | GPT-6-astra | Pi | +1.0 [−1.7, +3.9] | 0.469 / 1.00 | 23/64/18 | 0.73 [0.65, 0.84] | −0.5 (0.625) |
| Agents' Last Exam (N=105) | GPT-6-astra | DeepSeek Harness | +7.2 [+3.0, +12.0] | <0.001 / 0.004 | 32/57/16 | 0.24 [0.21, 0.28] | −3.3 (0.020) |
| Agents' Last Exam (N=105) | Claude Opus 5.5 | Claude Code† | +4.2 [+0.5, +8.2] | 0.007 / 0.200 | 34/53/18 | 0.51 [0.43, 0.63] | −5.5 (<0.001) |
| Agents' Last Exam (N=105) | Claude Opus 5.5 | OpenCode | +2.7 [−0.7, +6.4] | 0.039 / 0.827 | 30/55/20 | 0.44 [0.29, 0.64] | −2.4 (0.182) |
| Agents' Last Exam (N=105) | Claude Opus 5.5 | Pi | +4.4 [+0.7, +8.2] | 0.002 / 0.077 | 38/52/15 | 0.79 [0.68, 0.92] | −1.5 (0.326) |
| Agents' Last Exam (N=105) | Claude Opus 5.5 | DeepSeek Harness | +2.6 [−2.0, +7.3] | 0.233 / 1.00 | 30/54/21 | 0.51 [0.40, 0.64] | −2.8 (0.150) |
| OSWorld 2.1 (N=108) | GPT-6-astra | Codex† | +8.0 [+2.8, +13.5] | 0.001 / 0.039 | 40/35/33 | 0.26 [0.19, 0.37] | −11.3 (<0.001) |
| OSWorld 2.1 (N=108) | GPT-6-astra | OpenCode | +5.4 [+0.4, +10.7] | 0.022 / 0.531 | 39/33/36 | 0.32 [0.25, 0.42] | −13.4 (<0.001) |
| OSWorld 2.1 (N=108) | GPT-6-astra | Pi | +4.3 [−0.3, +9.0] | 0.032 / 0.727 | 44/32/32 | 0.48 [0.38, 0.62] | −8.1 (<0.001) |
| OSWorld 2.1 (N=108) | GPT-6-astra | DeepSeek Harness | +9.4 [+3.0, +15.8] | 0.003 / 0.089 | 47/34/27 | 0.20 [0.16, 0.25] | −15.4‡ |
| OSWorld 2.1 (N=108) | Claude Opus 5.5 | Claude Code† | +5.2 [+1.1, +9.7] | 0.003 / 0.095 | 42/38/28 | 0.28 [0.23, 0.33] | −12.7 (<0.001) |
| OSWorld 2.1 (N=108) | Claude Opus 5.5 | OpenCode | +9.2 [+4.2, +14.5] | <0.001 / 0.002 | 48/39/21 | 0.77 [0.59, 1.05] | −1.7 (0.394) |
| OSWorld 2.1 (N=108) | Claude Opus 5.5 | Pi | +7.2 [+1.9, +12.9] | 0.006 / 0.166 | 45/34/29 | 0.75 [0.57, 1.03] | −6.2 (0.152) |
| OSWorld 2.1 (N=108) | Claude Opus 5.5 | DeepSeek Harness | +2.4 [−2.1, +7.1] | 0.261 / 1.00 | 31/47/30 | 0.28 [0.16, 0.59] | −10.5‡ |
| AutomationBench (N=600) | GPT-6-astra | Codex† | +4.8 [+2.2, +7.2] | <0.001 / 0.003 | 71/498/31 | 0.63 [0.61, 0.64] | −0.2 (<0.001) |
| AutomationBench (N=600) | GPT-6-astra | OpenCode | +5.0 [+2.6, +7.4] | <0.001 / 0.002 | 75/496/29 | 0.62 [0.61, 0.64] | −0.6 (<0.001) |
| AutomationBench (N=600) | GPT-6-astra | Pi | +1.7 [−0.5, +3.8] | 0.087 / 1.00 | 54/509/37 | 0.95 [0.93, 0.97] | 0.0 (0.952) |
| AutomationBench (N=600) | GPT-6-astra | DeepSeek Harness | +5.7 [+3.2, +8.2] | <0.001 / <0.001 | 81/488/31 | 0.56 [0.55, 0.58] | −1.6 (<0.001) |
| AutomationBench (N=600) | Claude Opus 5.5 | Claude Code† | +6.5 [+3.8, +9.3] | <0.001 / <0.001 | 95/465/40 | 0.70 [0.69, 0.71] | −0.1 (<0.001) |
| AutomationBench (N=600) | Claude Opus 5.5 | OpenCode | +3.4 [+0.9, +5.9] | 0.003 / 0.081 | 71/486/43 | 0.83 [0.82, 0.84] | −0.2 (<0.001) |
| AutomationBench (N=600) | Claude Opus 5.5 | Pi | +1.1 [−1.3, +3.6] | 0.364 / 1.00 | 60/495/45 | 0.93 [0.91, 0.94] | −0.1 (<0.001) |
| AutomationBench (N=600) | Claude Opus 5.5 | DeepSeek Harness | +3.7 [+1.1, +6.2] | 0.002 / 0.062 | 70/491/39 | 0.79 [0.78, 0.80] | −0.4 (<0.001) |

Cost R is first-named divided by second-named mean per-task cost; pcost / pWilc are cost significance tests (mostly <0.001).

## G.4 Controlled ablations and the crutch-to-cage interaction test
**Covers:** chunk lines 62–105 (Section G.4; Tables 12 and 13 described; Table 6 and Table 7 referenced)

Tables 12 and 13 extend the same paired framework to the controlled factor ablations (Table 6) and the cross-scale crutch-to-cage comparisons (Table 7).

Controlled ablations: (1) Removing context self-management (w/o Self-Management) gives near-zero score differences (−0.3 pp on TB4, p = 1.00; +0.3 pp on ALE, p = 0.820). On ALE (N = 105), the 90% TOST bootstrap interval [−2.0, +2.6] pp lies entirely within the ±3 pp equivalence margin, confirming score equivalence; on TB4 (N = 63), the 90% interval [−5.1, +4.4] pp is wider than ±3 pp, so no detectable difference without formally certifying equivalence. Replacing self-management with 90% fixed compaction increases per-task cost on ALE (1.19×, p < 0.001) and gives a borderline increase on TB4 (1.07×, p = 0.058). (2) Restoring Codex's prompt and tools (+Codex Prompt+Tools) jumps cost on both benchmarks (1.54× on TB4 and 1.68× on ALE, both p < 0.001), drops accuracy on ALE (−3.8 pp, 95% CI [−7.6, −0.5], p = 0.016; Holm-adjusted over the 4 ablation score tests p = 0.064), and trends the same way on TB4 (−2.5 pp, p = 0.428, underpowered at N = 63).

Lower-tier models: on Terminal-Bench 4 (N = 63, 5 rounds), first-party harnesses outscore Freehand on every lower-tier model — Claude Code leads by +6.7 pp on Claude Sonnet 5.5 (Freehand −6.7 pp, p = 0.024; Holm-adjusted over the two registered lower-tier pairs p = 0.047), Codex leads by +5.7 pp on GPT-6 Sol (Freehand −5.7 pp, p = 0.057, paired t-test p = 0.043, while Freehand remains 60% cheaper at R = 0.40, p < 0.001), and DeepSeek Harness leads by +5.1 pp on self-hosted DeepSeek V4.1 Flash (28.9% vs. 23.8% across 5 rounds, Table 7).

Crutch-to-cage interaction (paired capability × harness DiD on the identical 63 Terminal-Bench 4 tasks):

- Claude family (Sonnet 5.5 → Opus 5.5, Claude Code): Freehand's gap flips from −6.7 pp to +7.0 pp — net reversal +13.7 pp (95% CI [+4.1, +23.5] pp; sign-flip p < 0.001, two-family Holm p = 0.001, paired t-test p < 0.001, Wilcoxon p = 0.001).
- GPT-6 family (GPT-6 Sol → GPT-6-astra, Codex): Freehand's gap flips from −5.7 pp to +2.5 pp — net reversal +8.3 pp (95% CI [−1.6, +18.1] pp; sign-flip p = 0.053, paired t-test p = 0.044, Wilcoxon p = 0.055).
- Pooled across both families: mean net reversal +11.0 pp (95% CI [+3.7, +18.6] pp; sign-flip p < 0.001, paired t-test p < 0.001, Wilcoxon p = 0.002), plus an independent third-family reversal of DeepSeek Harness (+5.1 pp crutch on DeepSeek V4.1 Flash vs. −6.0 pp on GPT-6-astra and −4.4 pp on Claude Opus 5.5, a 9.5–11.1 pp swing).

Note on Table 12 convention: ∆ is first-named minus second-named score (pp); the 90% bootstrap CI is the TOST equivalence check (equivalence at ±3 pp holds when the 90% CI lies inside [−3, +3]); Cost R is first-named divided by second-named mean per-task cost.

**Covers:** chunk 14-benchmark-model-baseline-pp-95.md lines 1–105; plan.md slug 14-benchmark-model-baseline-pp-95 → page 14-per-setting-gains-confidence-intervals.md
