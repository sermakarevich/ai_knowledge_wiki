[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Holm-Test Significance Details
**In one sentence:** Task-level paired tests plus difference-in-differences interaction tests confirm Freehand's aggregate frontier superiority and near-universal cost savings while statistically confirming a pooled +11.0 pp crutch-to-cage reversal across the 63 shared Terminal-Bench 4 tasks.
## Key points
- Pooled across both paired families on the 63 shared tasks, the net crutch-to-cage reversal is +11.0 pp (95% CI [+3.7, +18.6] pp; sign-flip p < 0.001, paired t-test p < 0.001, Wilcoxon p = 0.002).
- In the Claude family (Sonnet 5.5 → Opus 5.5; Claude Code), the reversal is +13.7 pp (95% CI [+4.1, +23.5] pp; Holm p = 0.001, paired t-test p < 0.001, Wilcoxon p = 0.001), from −6.7 lower-tier delta to +7.0 frontier delta.
- In the GPT-6 family (GPT-6 Sol → GPT-6-astra; Codex), Freehand's gap flips from −5.7 pp to +2.5 pp — a net reversal of +8.3 pp (95% CI [−1.6, +18.1] pp; sign-flip p = 0.053, paired t-test p = 0.044, Wilcoxon p = 0.055), right at the 5% boundary on 63 binary tasks.
- An independent third-family reversal echoes the result: DeepSeek Harness shows +5.1 pp crutch on DeepSeek V4.1 Flash vs. −6.0 pp on GPT-6-astra and −4.4 pp on Claude Opus 5.5 on the same benchmark, a 9.5–11.1 pp swing.
- Aggregate frontier superiority is highly significant and robust: across all 11 frontier settings Freehand beats first-party harnesses by +5.1 pp and −45.4% mean cost (both p < 0.001; 11/11 sign test p < 0.001), beats the adversarially chosen strongest baseline per setting by +2.7 pp and −36.9% mean cost (both p < 0.001), and retains p < 0.001 under leave-one-benchmark-out removal of any benchmark.
- Cost savings are nearly universal at the individual-task level: 33/42 pairwise comparisons survive full 42-test Holm correction on permutation mean differences and 41/42 survive 42-test Holm correction under Wilcoxon signed-rank, including 11/11 first-party comparisons at p Wilc < 0.0001 and 10/10 DeepSeek Harness comparisons at p Wilc ≤ 0.0007.
- Single-setting score power depends on task count: on large benchmarks (N ≥ 105: AutomationBench, OSWorld 2.1, ALE) individual pairwise score advantages are broadly significant (up to p < 0.001 even after 42-test Holm correction), while on small binary benchmarks (TB4 N = 63, TB-Science N = 70) 2–6 pp leads are underpowered individually and are best interpreted through stratified cross-benchmark tests.
---
## Controlled ablations and paired tests on GPT-6-astra (Table 13)
**Covers:** Table 13 — task-level paired significance tests for controlled ablations and registered lower-tier models on Terminal-Bench 4

Table 13 reports task-level paired significance tests for controlled ablations (GPT-6-astra) and registered lower-tier models on Terminal-Bench 4. ∆ is first-named minus second-named score (pp). The 90% bootstrap CI provides the TOST equivalence check (equivalence at a ±3 pp margin holds when the 90% CI lies inside [−3, +3]). Cost R is first-named divided by second-named mean per-task cost.

| Comparison | Bench. | ∆ (pp) | 95% CI | 90% CI (TOST) | p | Cost R | 95% CI | p cost |
|---|---|---|---|---|---|---|---|---|
| Freehand (w/o Self-Management) − Freehand | TB4 | −0.3 | [−6.0, +5.1] | [−5.1, +4.4] | 1.00 | 1.06 | [0.95, 1.16] | 0.132 |
| Freehand (w/o Self-Management) − Freehand | ALE | +0.3 | [−2.5, +3.1] | [−2.0, +2.6] | 0.820 | 1.18 | [1.07, 1.31] | < 0.001 |
| Freehand (+Codex Prompt+Tools) − Freehand | TB4 | −2.5 | [−8.9, +3.5] | [−7.9, +2.5] | 0.428 | 1.52 | [1.28, 1.86] | < 0.001 |
| Freehand (+Codex Prompt+Tools) − Freehand | ALE | −3.8 | [−7.6, −0.5] | [−6.9, −1.0] | 0.016 | 1.67 | [1.41, 1.98] | < 0.001 |
| Freehand − Codex (GPT-6 Sol) | TB4 | −5.7 | [−13.0, +1.3] | [−11.7, 0.0] | 0.057 | 0.42 | [0.30, 0.60] | < 0.001 |
| Freehand − Claude Code (Claude Sonnet 5.5) | TB4 | −6.7 | [−13.7, +0.3] | [−12.4, −1.0] | 0.024 | 0.78 | [0.63, 0.97] | 0.011 |

## Crutch-to-cage capability × harness interaction tests (Table 14)
**Covers:** Table 14 — direct crutch-to-cage difference-in-differences tests on Terminal-Bench 4 (63 paired tasks, 5 rounds per arm)

Each row tests δi = (s̄[FH] frontier,i − s̄[FP] frontier,i) − (s̄[FH] lower,i − s̄[FP] lower,i) against zero. 95% CIs are from two-level cluster bootstrap (20,000 replicates); p perm is from two-sided paired sign-flip permutation (50,000 replicates); p Holm,2 adjusts across the two individual families; pt and p Wilc give paired t-test and Wilcoxon signed-rank cross-checks.

| Model family (first-party harness) | Lower ∆ | Frontier ∆ | Reversal (DiD) | 95% CI | p perm | p Holm,2 | pt | p Wilc |
|---|---|---|---|---|---|---|---|---|
| Claude family (Sonnet 5.5 → Opus 5.5; Claude Code) | −6.7 | +7.0 | +13.7 | [+4.1, +23.5] | < 0.001 | 0.001 | < 0.001 | 0.001 |
| GPT-6 family (GPT-6 Sol → GPT-6-astra; Codex) | −5.7 | +2.5 | +8.3 | [−1.6, +18.1] | 0.052 | 0.052 | 0.044 | 0.055 |
| Pooled across both families (63 tasks × 5 rounds) | −6.2 | +4.8 | +11.0 | [+3.7, +18.6] | < 0.001 | - | < 0.001 | 0.002 |

The chunk states that "these interaction tests provide direct quantitative support for the crutch-to-cage transition."

## Summary of statistical conclusions (G.5)
**Covers:** G.5 Summary of Statistical Conclusions

> "Taken together, the task-level tests establish four clear conclusions while marking finite-sample boundaries honestly:"

1. "Aggregate frontier superiority is highly significant and robust: Across all 11 frontier settings, Freehand significantly beats first-party harnesses (+5.1 pp, −45.4% mean cost, both p < 0.001; 11/11 sign test p < 0.001), beats every third-party harness including OpenCode, Pi, and DeepSeek Harness (p < 0.001 on both score and cost), beats the adversarially chosen strongest baseline per setting (+2.7 pp, −36.9% mean cost, both p < 0.001), and retains p < 0.001 under leave-one-benchmark-out removal of any benchmark."
2. "Cost savings are nearly universal at the individual-task level: 33/42 pairwise comparisons survive full 42-test Holm correction on permutation mean differences and 41/42 survive 42-test Holm correction under Wilcoxon signed-rank (including 11/11 first-party comparisons at p Wilc < 0.0001 and 10/10 DeepSeek Harness comparisons at p Wilc ≤ 0.0007)."
3. "Single-setting score power depends on task count: On large benchmarks (N ≥ 105: AutomationBench, OSWorld 2.1, ALE), individual pairwise score advantages are broadly significant (up to p < 0.001 even after 42-test Holm correction). On small binary benchmarks (TB4 N = 63, TB-Science N = 70), 2–6 pp leads are underpowered individually and are best interpreted through the stratified cross-benchmark tests."
4. "The crutch-to-cage capability reversal is statistically confirmed: Direct DiD interaction testing on the 63 shared TB4 tasks yields a significant +13.7 pp reversal in the Claude family (p < 0.001), a borderline +8.3 pp reversal in the GPT-6 family (p perm = 0.053, pt = 0.044), and a highly significant +11.0 pp pooled reversal across both families (p < 0.001), echoed qualitatively by the independent DeepSeek V4.1 Flash reversal."
