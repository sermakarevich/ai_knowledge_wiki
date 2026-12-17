> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# G Statistical Significance Analysis
**In one sentence:** Using task-level paired tests with a two-level hierarchical bootstrap on the identical verified per-task records, the appendix shows Freehand's score gains and cost reductions across all 42 comparisons and cross-benchmark aggregates are statistically significant and robust to multiplicity, aggregation choice, and leaving any benchmark out.
## Key points
- Covers all 42 Freehand-versus-baseline comparisons in Table 2 (175 main-table evaluation rounds including all 10 DeepSeek Harness frontier settings), plus Table 7 ablations (16 rounds) and Table 8 lower-tier / crutch-to-cage comparisons, with no round added, dropped, or re-scored.
- Unit of analysis is the task (N = 63, 70, 105, 108, and 600 tasks on Terminal-Bench 4, TB-Science, Agents' Last Exam, OSWorld 2.1, and AutomationBench), paired by task across harnesses; rounds are not paired and N x K trials are not pooled as independent observations.
- Effect is the grand mean paired task-level difference, which coincides exactly with the Table 2 difference of means, with mean cost ratio R < 1 indicating Freehand is cheaper; 95% CIs come from a two-level paired cluster bootstrap (B = 20,000, seed `20261201`).
- Primary p-values are two-sided task-level paired sign-flip permutation tests (50,000 assignments), with Holm-Bonferroni FWER control at alpha = 0.05 across all 42 comparisons and across the 11 first-party comparisons, plus Wilcoxon signed-rank and paired t-test sensitivity checks.
- Cross-benchmark frontier aggregate vs first-party harnesses: macro +5.1 pp (95% CI [+3.3, +7.0], p < 0.001; micro +5.4 pp) with 45.4% aggregate mean per-task cost reduction (95% CI [36.1%, 52.0%], p < 0.001), winning 11 of 11 settings on both score and cost (binomial p = 0.00098).
- Even against the adversarial strongest baseline per setting Freehand leads by +2.7 pp (95% CI [+0.9, +4.5], p < 0.001; micro +1.9 pp) with 36.9% lower mean cost, and leave-one-benchmark-out keeps the macro gain at +4.80 to +5.52 pp and cost reduction at 38.3% to 50.4% (all p < 0.001).
- Per-setting sweep: Freehand has higher mean score in 42 of 42 comparisons (+1.0 to +15.7 pp) and lower mean cost in 42 of 42 comparisons (R = 0.14 to 0.95); incomplete baseline cost logs make cost-reduction tests conservative.
---
## G.0 Scope and guarantee
**Covers:** Appendix G intro, pp. 24-25

Every aggregate in Section 4 averages over 2-5 independent rounds per benchmark, so cross-round standard deviations alone cannot separate genuine harness differences from task difficulty variation and run-to-run stochasticity.

This appendix provides task-level analysis of:

- all 42 Freehand-versus-baseline comparisons in Table 2 (covering all 175 main-table evaluation rounds, including all 10 DeepSeek Harness frontier settings)
- all controlled ablations in Table 7 (16 rounds)
- the lower-tier and _crutch-to-cage_ capability-reversal comparisons in Table 8

> "No round is added, dropped, or re-scored; every test operates directly on the identical verified per-task records underlying the main tables."

## G.1 Statistical methodology
**Covers:** Appendix G.1

**Unit of analysis and task-level pairing.** Within each model-benchmark setting, every harness is evaluated on the exact same task set (N = 63, 70, 105, 108, and 600 tasks on Terminal-Bench 4, TB-Science, Agents' Last Exam, OSWorld 2.1, and AutomationBench, respectively). The task — never the individual task x round trial — is the independent statistical unit:

- Pooling N x K repeated trials as independent observations would severely inflate effective sample size and produce anti-conservative p-values because repeated runs on the same task share task difficulty.
- Pairing by task removes the dominant between-task variance that obscures round-level summaries.
- Because rounds are independent repetitions per harness rather than paired seeds, rounds are _not_ paired across harnesses.

**Effect sizes and hierarchical confidence intervals.** The grand mean paired task-level difference coincides exactly with the difference of means in Table 2. For strongly right-skewed per-task costs, the mean cost ratio R = c-bar[F] / c-bar[B] is additionally reported (R < 1 indicates Freehand is cheaper). To capture _both_ finite-task sampling uncertainty and LLM run-to-run stochasticity, 95% percentile confidence intervals use a two-level (hierarchical) paired cluster bootstrap (B = 20,000 replicates; fixed seed `20261201`):

1. resample N tasks with replacement, shared across both harnesses;
2. within every drawn task, independently resample each harness's rounds with replacement.

**Hypothesis tests, multiplicity control, and robustness checks.** Primary two-sided p-values come from a task-level paired sign-flip permutation test with 50,000 random sign assignments. Under the null that the two harnesses are exchangeable on each task, the test is distribution-free and accommodates binary scores (Terminal-Bench 4, TB-Science, AutomationBench), continuous partial-credit scores (Agents' Last Exam, OSWorld 2.1), and heavy-tailed costs and runtimes in one unified framework. Family-wise error rate is controlled at alpha = 0.05 with Holm-Bonferroni at two granularities:

- (i) across all 42 Freehand-versus-baseline comparisons in Table 2 (p Holm, separately for score and cost);
- (ii) across the primary family of 11 first-party comparisons (p Holm,11).

Rank-based and parametric sensitivity checks add the two-sided Wilcoxon signed-rank test (p Wilc) — for verifying heavy-tailed cost reductions hold broadly rather than via isolated outliers — and the paired t-test (p t).

**Stratified cross-benchmark aggregation and sensitivity.** Multi-setting claims in Section 4.2 use a stratified version: permutation signs flipped independently within each setting and combined; two-level bootstrap replicates drawn independently per setting and combined. Both are reported:

- macro-averaged aggregates (equal weight per setting, matching the +5.1 pp and 45% mean per-task cost reduction in Section 4.2);
- micro-averaged aggregates (weighted by task count N, giving higher weight to larger suites).

For cost, both the reduction in aggregate mean per-task cost (matching Section 4.2) and the equal-weight mean of per-setting percentage reductions are reported. Sensitivity adds leave-one-benchmark-out analysis plus exact two-sided binomial sign tests on win counts.

**Equivalence and capability-reversal interaction tests.** Where Section 5.2 notes unchanged accuracy upon removing context self-management, 90% bootstrap intervals corresponding to two one-sided tests (TOST) at alpha = 0.05 against a +/- 3 pp equivalence margin (comparable to Freehand's cross-round SD) are reported. The central _crutch-to-cage_ reversal is tested directly via paired difference-in-differences (DiD) interaction on the identical 63 Terminal-Bench 4 tasks, testing H0: E[delta_i] = 0 via task-level sign-flip permutation, two-level cluster bootstrap, paired t-test, and Wilcoxon signed-rank test.

**Accounting note on baseline cost records.** All Freehand trials have complete token and cost logs, whereas a subset of baseline trials (notably Gemini CLI on Terminal-Bench 4 and 6-10 Codex/Claude Code trials per round on ALE) have incomplete harness-reported usage that represents a lower bound on true cost. Because omitted baseline tokens can only understate baseline cost, all reported cost-reduction tests in Freehand's favor are conservative.

## G.2 Cross-benchmark aggregate significance and robustness
**Covers:** Appendix G.2, Tables 10-11

Relative to first-party harnesses across all 11 settings, Freehand delivers a macro-averaged gain of +5.1 pp (95% CI [+3.3, +7.0] pp, p < 0.001; micro-averaged +5.4 pp, p < 0.001) while cutting aggregate mean per-task cost by 45.4% (95% CI [36.1%, 52.0%], p < 0.001; equal-weight mean of per-setting reductions 42.9%, [36.5%, 46.6%]). Freehand outperforms the first-party harness in all 11 of 11 settings on both score and cost (exact two-sided binomial sign test, p = 0.00098 < 0.001).

Across the 10 GPT-6-astra and Claude Opus 5.5 settings:

- vs OpenCode: +6.4 pp at 32.7% lower mean cost (p < 0.001);
- vs Pi: +3.9 pp at 25.9% lower mean cost and 13.0% shorter normalized runtime (p < 0.001);
- vs DeepSeek Harness: +5.8 pp at 74.4% lower mean cost and 9.8% shorter normalized runtime (p < 0.001 on score and cost, p = 0.010 on runtime; equal-weight mean per-setting cost reduction 55.4%, [51.0%, 57.8%]).

Most stringently, matching each of the 11 settings adversarially against whichever baseline achieved the highest score in that setting (Codex, DeepSeek Harness, Gemini CLI, Pi, Claude Code, Pi, DeepSeek Harness, Pi, DeepSeek Harness, Pi, and Pi), Freehand maintains +2.7 pp (95% CI [+0.9, +4.5] pp, p < 0.001; micro-averaged +1.9 pp, p < 0.001) alongside 36.9% reduction in mean cost (p < 0.001) and faster normalized runtime (-0.9 min macro).

Table 10 — Stratified cross-benchmark significance tests (macro weights every setting equally; micro weights by task count N):

| Freehand vs. | Settings | Macro delta (pp) | 95% CI | p | Micro delta (p) | Cost red. | 95% CI | p cost | Macro delta_t (p) |
|---|---|---:|---:|---|---:|---:|---|---:|---|
| First-party harness | 11 | +5.1 | [+3.3, +7.0] | < 0.001 | +5.4 (< 0.001) | 45.4% | [36.1%, 52.0%] | < 0.001 | -1.2 (0.380) |
| First-party (Astra & Opus) | 10 | +4.9 | [+3.0, +6.8] | < 0.001 | +5.3 (< 0.001) | 47.4% | [36.3%, 55.0%] | < 0.001 | -1.3 (0.299) |
| OpenCode | 10 | +6.4 | [+4.5, +8.3] | < 0.001 | +5.1 (< 0.001) | 32.7% | [19.8%, 41.5%] | < 0.001 | -0.3 (0.839) |
| Pi | 10 | +3.9 | [+2.1, +5.8] | < 0.001 | +2.5 (< 0.001) | 25.9% | [13.1%, 34.4%] | < 0.001 | -4.8 (< 0.001) |
| DeepSeek Harness | 10 | +5.8 | [+3.7, +7.9] | < 0.001 | +5.1 (< 0.001) | 74.4% | [69.3%, 78.4%] | < 0.001 | -3.5 (0.010) |
| Strongest baseline per setting [*] | 11 | +2.7 | [+0.9, +4.5] | < 0.001 | +1.9 (< 0.001) | 36.9% | [26.4%, 45.5%] | < 0.001 | -0.9 |
| | | | | | | | | | |

Equal-weight averages of per-setting 1 - R are 42.9%, 43.6%, 29.4%, 21.5%, 55.4%, and 31.5%, respectively, all p < 0.001. [*] Adversarially selects the highest-scoring baseline in each setting.

Table 11 — Leave-one-benchmark-out sensitivity for Freehand vs. first-party harnesses (macro-averaged over remaining settings):

| Sensitivity subset | Settings | Macro delta (pp) | 95% CI | p | Mean cost red. | 95% CI | Avg-setting red. | p cost |
|---|---:|---:|---|---:|---:|---|---:|---|
| Excluding Terminal-Bench 4 | 8 | +4.91 | [+2.93, +6.90] | < 0.001 | 49.1% | [35.8%, 57.8%] | 44.9% | < 0.001 |
| Excluding TB-Science | 9 | +5.52 | [+3.74, +7.37] | < 0.001 | 50.4% | [45.0%, 55.1%] | 44.6% | < 0.001 |
| Excluding Agents' Last Exam | 9 | +5.36 | [+3.15, +7.57] | < 0.001 | 44.7% | [34.5%, 51.9%] | 41.0% | < 0.001 |
| Excluding OSWorld 2.1 | 9 | +4.80 | [+2.63, +6.95] | < 0.001 | 38.3% | [26.1%, 46.6%] | 38.7% | < 0.001 |
| Excluding AutomationBench | 9 | +5.02 | [+2.78, +7.29] | < 0.001 | 45.6% | [36.2%, 52.3%] | 45.6% | < 0.001 |

Dropping any entire benchmark leaves the macro score advantage between +4.80 and +5.52 pp and the mean cost reduction between 38.3% and 50.4% (all p < 0.001), ruling out single-benchmark dominance.

## G.3 Complete per-setting pairwise comparisons
**Covers:** Appendix G.3, Table 12 (header in chunk)

Table 12 reports task-level paired tests for all 42 Freehand-versus-baseline comparisons in Table 2. Freehand achieves a higher mean score in 42 of 42 comparisons (+1.0 to +15.7 pp) and a lower mean cost in 42 of 42 comparisons (R = 0.14 to 0.95).
