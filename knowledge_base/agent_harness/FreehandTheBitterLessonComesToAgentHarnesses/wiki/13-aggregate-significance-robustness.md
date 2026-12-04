> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# G.2 Cross-Benchmark Aggregate Significance and Robustness
**In one sentence:** Across all 11 frontier settings Freehand beats first-party harnesses by +5.1 pp at 49.2% lower cost (both p < 0.001), beats every third-party harness and even the adversarially chosen best baseline per setting, and the lead survives dropping any whole benchmark.
## Key points
- Vs first-party harnesses over all 11 settings: macro-averaged gain +5.1 pp (95% CI [+3.3, +7.0] pp, p < 0.001; micro-averaged +5.4 pp, p < 0.001) with 49.2% lower aggregate mean per-task cost (95% CI [41.5%, 54.9%], p < 0.001; equal-weight mean of per-setting reductions 46.4%, [40.8%, 49.7%]).
- Freehand wins in all 11 of 11 settings on both score and cost (exact two-sided binomial sign test, p = 0.00098 < 0.001).
- Vs third-party harnesses over the 10 GPT-6-astra and Claude Opus 5.5 settings: +6.4 pp at 37.5% lower mean cost vs OpenCode (p < 0.001), +3.9 pp at 28.2% lower mean cost and 13.2% shorter normalized runtime vs Pi (p < 0.001), +5.8 pp at 74.7% lower mean cost and 9.8% shorter normalized runtime vs DeepSeek Harness (p < 0.001 on score and cost; equal-weight mean per-setting cost reduction 55.9%, [51.5%, 58.4%]).
- Adversarial check (each of the 11 settings matched against whichever baseline scored highest there — Codex, DeepSeek Harness, Gemini CLI, Pi, Claude Code, Pi, DeepSeek Harness, Pi, DeepSeek Harness, Pi, and Pi): Freehand still leads by +2.7 pp (95% CI [+0.9, +4.5] pp, p < 0.001; micro-averaged +1.9 pp, p < 0.001) with 38.6% lower mean cost (p < 0.001) and faster normalized runtime (−0.9 min macro).
- Leave-one-benchmark-out (Table 10): dropping any entire benchmark leaves macro score advantage +4.80 to +5.52 pp and mean cost reduction 40.0% to 54.2% (all p < 0.001), ruling out single-benchmark dominance.
- Score significance follows task-set size: across all 42 Freehand-vs-baseline comparisons 25/42 reach unadjusted p < 0.05, 18/42 have two-level bootstrap 95% CIs strictly excluding zero, 9/42 survive strict 42-test Holm–Bonferroni (10/42 under Wilcoxon with 42-test Holm); within the 11 first-party comparisons 7/11 reach p < 0.05 and 4/11 survive 11-test Holm.
- Cost savings are broad-based, not outlier-driven: 38/42 comparisons reach unadjusted pcost < 0.05 and 33/42 survive full 42-test Holm on mean differences (including 10/11 first-party); rank-based Wilcoxon check has 41/42 surviving full 42-test Holm (pWilc < 0.0001 in all 11/11 first-party), confirming lower cost on most individual tasks.
---
## Aggregate frontier claims (Table 9)
**Covers:** G.2 Cross-Benchmark Aggregate Significance and Robustness

Stratified cross-benchmark tests across all frontier settings. Macro ∆ weights every setting equally; Micro ∆ weights settings by task count N. Cost red. is reduction in aggregate mean per-task cost. CIs from stratified two-level paired cluster bootstrap (20,000 replicates); two-sided p-values from stratified task-level sign-flip permutation (50,000 replicates). Macro ∆t uses normalized runtimes.

| Freehand vs. | Settings | Macro ∆ (pp) | 95% CI | p | Micro ∆ (p) | Cost red. | 95% CI | pcost | Macro ∆t (p) |
|---|---|---|---|---|---|---|---|---|---|
| First-party harness | 11 | +5.1 | [+3.3, +7.0] | <0.001 | +5.4 (<0.001) | 49.2% | [41.5%, 54.9%] | <0.001 | −1.2 (0.380) |
| First-party (Astra & Opus) | 10 | +4.9 | [+3.0, +6.8] | <0.001 | +5.3 (<0.001) | 51.9% | [42.8%, 58.3%] | <0.001 | −1.3 (0.302) |
| OpenCode | 10 | +6.4 | [+4.5, +8.3] | <0.001 | +5.1 (<0.001) | 37.5% | [26.9%, 45.2%] | <0.001 | −0.3 (0.840) |
| Pi | 10 | +3.9 | [+2.1, +5.8] | <0.001 | +2.5 (<0.001) | 28.2% | [17.4%, 36.0%] | <0.001 | −4.8 (<0.001) |
| DeepSeek Harness | 10 | +5.8 | [+3.7, +7.9] | <0.001 | +5.1 (<0.001) | 74.7% | [70.1%, 78.5%] | <0.001 | −3.5 cell-aligned |
| Strongest baseline per setting (adversarial) | 11 | +2.7 | [+0.9, +4.5] | <0.001 | +1.9 (<0.001) | 38.6% | [29.2%, 46.7%] | <0.001 | −0.9 cell-aligned |

Equal-weight averages of per-setting cost reductions are 46.4%, 47.4%, 35.0%, 23.1%, 55.9%, and 32.9%, respectively, all p < 0.001.

## Leave-one-benchmark-out sensitivity (Table 10)
**Covers:** G.2 leave-one-benchmark-out analysis

Macro-averaged over remaining settings; both gains (+4.80 to +5.52 pp) and cost reductions (40.0%–54.2% mean cost; 44.3%–48.5% avg-setting) remain highly significant (p < 0.001) whichever benchmark is excluded.

| Sensitivity subset | Settings | Macro ∆ (pp) | 95% CI | p | Mean cost red. | 95% CI | Avg-setting red. | pcost |
|---|---|---|---|---|---|---|---|---|
| Excluding Terminal-Bench 4 | 8 | +4.91 | [+2.93, +6.90] | <0.001 | 54.2% | [43.5%, 61.5%] | 49.5% | <0.001 |
| Excluding TB-Science | 9 | +5.52 | [+3.74, +7.37] | <0.001 | 54.2% | [49.5%, 58.4%] | 48.2% | <0.001 |
| Excluding Agents' Last Exam | 9 | +5.36 | [+3.15, +7.57] | <0.001 | 48.7% | [40.4%, 54.9%] | 44.9% | <0.001 |
| Excluding OSWorld 2.1 | 9 | +4.80 | [+2.63, +6.95] | <0.001 | 40.0% | [29.5%, 47.6%] | 40.6% | <0.001 |
| Excluding AutomationBench | 9 | +5.02 | [+2.78, +7.29] | <0.001 | 49.4% | [41.6%, 55.1%] | 49.3% | <0.001 |

## Statistical power tracks task count
**Covers:** G.2 score-significance scaling paragraph

Within the primary family of 11 first-party comparisons, 7/11 reach unadjusted p < 0.05 and 4/11 survive 11-test Holm correction (OSWorld 2.1 Astra pHolm,11 = 0.010 and Opus 0.026; AutomationBench Astra 0.001 and Opus < 0.001, with ALE Opus at 0.052). Mean half-width of the score 95% CI shrinks from 9.1 pp on TB-Science (N = 70) and 7.3 pp on Terminal-Bench 4 (N = 63) to 5.1 pp on OSWorld 2.1 (N = 108), 3.9 pp on ALE (N = 105), and 2.5 pp on AutomationBench (N = 600). Verbatim: on the three larger benchmarks (N ≥ 105), "Freehand's score lead over heavy first-party and open-source harnesses (Codex, Claude Code, OpenCode, DeepSeek Harness) is individually significant in nearly every setting, whereas 63–70 binary tasks over 3–5 rounds lack power to resolve 2–6 pp differences individually."

## DeepSeek Harness pairwise results
**Covers:** G.2 DeepSeek Harness paragraph

Across its 10 frontier settings, Freehand outscores DeepSeek Harness in all 10/10 (+2.4 to +11.0 pp), with 6/10 individually significant at p < 0.05: Terminal-Bench 4 Astra (+6.0 pp, p = 0.042), TB-Science Astra (+11.0 pp, p = 0.034), ALE Astra (+7.2 pp, p < 0.001, pHolm = 0.004), OSWorld 2.1 Astra (+9.4 pp, p = 0.003), AutomationBench Astra (+5.7 pp, p < 0.001, pHolm < 0.001), and AutomationBench Opus (+3.7 pp, p = 0.002). Cost savings over DeepSeek Harness are decisive in every setting: all 10/10 reach pcost ≤ 0.011 (9/10 surviving full 42-test Holm at pHolm ≤ 0.005, and 10/10 passing Wilcoxon at pWilc ≤ 0.0007), cutting per-task cost by 76%–86% on the four long-horizon GPT-6-astra benchmarks (R = 0.14–0.24) and 72% on OSWorld 2.1 Opus (R = 0.28).

## Broad-based cost savings and runtime profile
**Covers:** G.2 cost/runtime paragraph; G.3 Table 11 header

Because a handful of ultra-long scientific tasks inflate mean-cost variance on TB-Science GPT-6-astra (permutation mean tests give pcost = 0.083 vs Codex), the rank-based Wilcoxon signed-rank test is the check: 41 of 42 comparisons survive full 42-test Holm under Wilcoxon (pWilc < 0.0001 in all 11/11 first-party). Normalized runtime is fastest on average for Freehand (31.7 min across the 10 Astra/Opus settings, 13.2% faster than Pi at p < 0.001 and 9.8% faster than DeepSeek Harness), with large speedups on OSWorld 2.1, Terminal-Bench 4, ALE, and AutomationBench, while running longer than Codex on TB-Science GPT-6-astra (+23.5 min, p < 0.001), where "Codex frequently terminates earlier with lower pass rates." G.3 context: Table 11 reports task-level paired tests for all 42 Freehand-versus-baseline comparisons — Freehand has higher mean score in 42/42 (+1.0 to +15.7 pp) and lower mean cost in 42/42 (R = 0.14 to 0.95).
**Covers:** Appendix G.2 (chunk 13/16), Tables 9–10 plus G.3 Table 11 header
