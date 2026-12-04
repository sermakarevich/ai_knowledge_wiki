[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Pairwise Comparison Confidence Intervals
**In one sentence:** Pairwise tables with 95% CIs show Freehand ablations are near-zero, Codex prompt+tools costs more and scores lower, Freehand trails first-party harnesses on lower-tier models, while DiD tests confirm a crutch-to-cage reversal and lockstep reruns confirm Freehand is fastest.
## Key points
- Removing self-management changes score by −0.3 pp on TB4 [−6.0, +5.1] and +0.3 pp on ALE [−2.5, +3.1], with cost ratios 1.07 and 1.19.
- Adding Codex prompt+tools lowers score by −2.5 pp on TB4 [−8.9, +3.5] and −3.8 pp on ALE [−7.6, −0.5], with cost ratios 1.54 and 1.68 (both pcost < 0.001).
- On lower-tier models, Freehand trails Codex (GPT-6 Sol) by −5.7 pp [−13.0, +1.3] and Claude Code (Claude Sonnet 5.5) by −6.7 pp [−13.7, +0.3] on TB4.
- Direct difference-in-differences on 63 shared TB4 tasks gives a +13.7 pp reversal in the Claude family [+4.1, +23.5] (pperm < 0.001) and +11.0 pp pooled [+3.7, +18.6] (p < 0.001).
- GPT-6 family reversal is +8.3 pp [−1.6, +18.1], borderline with pperm = 0.052 and paired t-test pt = 0.044.
- Normalized runtime accounting splits net duration into model-wait Tllm and local execution Texec, then rescales by API multiplier ρapi and host×concurrency multiplier ρexec.
- Controlled 5-way lockstep over 44 common tasks (440 trials) finds Freehand fastest at 6.25 min (1.00×) with highest mean score 69.1%, vs OpenCode slowest at 8.70 min (1.62×).
---
## Pairwise comparison table with 95% CIs
**Covers:** Comparison Bench. ∆ (pp) 95% CI table rows

| Comparison | Bench. | ∆ (pp) | 95% CI | 90% CI (TOST) | p | Cost R | 95% CI | pcost |
|---|---|---|---|---|---|---|---|---|
| Freehand (w/o Self-Management) − Freehand | TB4 | −0.3 | [−6.0, +5.1] | [−5.1, +4.4] | 1.00 | 1.07 | [0.97, 1.18] | 0.058 |
| Freehand (w/o Self-Management) − Freehand | ALE | +0.3 | [−2.5, +3.1] | [−2.0, +2.6] | 0.820 | 1.19 | [1.08, 1.31] | <0.001 |
| Freehand (+Codex Prompt+Tools) − Freehand | TB4 | −2.5 | [−8.9, +3.5] | [−7.9, +2.5] | 0.428 | 1.54 | [1.29, 1.88] | <0.001 |
| Freehand (+Codex Prompt+Tools) − Freehand | ALE | −3.8 | [−7.6, −0.5] | [−6.9, −1.0] | 0.016 | 1.68 | [1.43, 2.00] | <0.001 |
| Freehand − Codex (GPT-6 Sol) | TB4 | −5.7 | [−13.0, +1.3] | [−11.7, 0.0] | 0.057 | 0.40 | [0.29, 0.57] | <0.001 |
| Freehand − Claude Code (Claude Sonnet 5.5) | TB4 | −6.7 | [−13.7, +0.3] | [−12.4, −1.0] | 0.023 | 1.03 | [0.80, 1.32] | 0.804 |

## G.5 Summary of statistical conclusions
**Covers:** Appendix G.5, four conclusions

Taken together, the task-level tests establish four clear conclusions:
1. Aggregate frontier superiority is highly significant and robust: across all 11 frontier settings, Freehand significantly beats first-party harnesses (+5.1 pp, −49.2% mean cost, both p < 0.001; 11/11 sign test p < 0.001), beats every third-party harness including OpenCode, Pi, and DeepSeek Harness (p < 0.001 on both score and cost), beats the adversarially chosen strongest baseline per setting (+2.7 pp, −38.6% mean cost, both p < 0.001), and retains p < 0.001 under leave-one-benchmark-out removal of any benchmark.
2. Cost savings are nearly universal at the individual-task level: 33/42 pairwise comparisons survive full 42-test Holm correction on permutation mean differences and 41/42 survive 42-test Holm correction under Wilcoxon signed-rank (including 11/11 first-party comparisons at pWilc < 0.0001 and 10/10 DeepSeek Harness comparisons at pWilc ≤ 0.0007).
3. Single-setting score power depends on task count: on large benchmarks (N ≥ 105: AutomationBench, OSWorld 2.1, ALE), individual pairwise score advantages are broadly significant (up to p < 0.001 even after 42-test Holm correction); on small binary benchmarks (TB4 N = 63, TB-Science N = 70), 2–6 pp leads are underpowered individually and are best interpreted through the stratified cross-benchmark tests.
4. The crutch-to-cage capability reversal is statistically confirmed: direct DiD interaction testing on the 63 shared TB4 tasks yields a significant +13.7 pp reversal in the Claude family (p < 0.001), a borderline +8.3 pp reversal in the GPT-6 family (pperm = 0.053, pt = 0.044), and a highly significant +11.0 pp pooled reversal across both families (p < 0.001), echoed qualitatively by the independent DeepSeek V4.1 Flash reversal.

## Table 13: Direct crutch-to-cage DiD tests
**Covers:** Table 13, Terminal-Bench 4 (63 paired tasks, 5 rounds per arm)

Each row tests δi = (frontier difference) − (lower difference) against zero. 95% CIs from two-level cluster bootstrap (20,000 replicates); pperm from two-sided paired sign-flip permutation (50,000 replicates); pHolm,2 adjusts across the two individual families; pt and pWilc give paired t-test and Wilcoxon signed-rank cross-checks.

| Model family (first-party harness) | Lower ∆ | Frontier ∆ | Reversal (DiD) | 95% CI | pperm | pHolm,2 | pt | pWilc |
|---|---|---|---|---|---|---|---|---|
| Claude family (Sonnet 5.5 → Opus 5.5; Claude Code) | −6.7 | +7.0 | +13.7 | [+4.1, +23.5] | <0.001 | 0.001 | <0.001 | 0.001 |
| GPT-6 family (GPT-6 Sol → GPT-6-astra; Codex) | −5.7 | +2.5 | +8.3 | [−1.6, +18.1] | 0.052 | 0.052 | 0.044 | 0.055 |
| Pooled across both families (63 tasks × 5 rounds) | −6.2 | +4.8 | +11.0 | [+3.7, +18.6] | <0.001 | — | <0.001 | 0.002 |

## H: Normalized runtime accounting and controlled lockstep validation
**Covers:** Appendix H intro

Because the full 191-round evaluation spans multiple dates, host hardware generations, concurrency levels, and API endpoints, comparing raw wall-clock durations directly conflates harness speed with external infrastructure noise. This appendix describes (i) how historical trial runtimes are normalized onto a shared environment scale for Table 2 and Figure 3, and (ii) a fresh controlled same-machine, same-API, 5-way lockstep rerun that independently verifies Freehand's speed advantage without any post-hoc adjustment.

## H.1 Normalized runtime accounting
**Covers:** Appendix H.1, decomposition and calibration

Auditing telemetry reveals four main external confounders: transient API queueing spikes, cross-date/cross-route API throughput drift (e.g., newer direct GPT-6-astra endpoints serving ∼35% faster than earlier proxy routes, while mid-November Claude Opus 5.5 throughput slowed by ∼25%), host CPU/IO generational gaps (64-core Zen 4/Zen 5/Granite Rapids nodes executing 1.3–2.6× faster locally than 32-core Zen 3 hosts), and host concurrency contention.

To isolate external infrastructure variance while strictly preserving every harness design choice — including token volume, turn count, local command complexity, and concurrent sub-agent API calls — each trial is normalized in two steps:
1. Model-wait vs. local-execution decomposition: using request-level timestamps, each trial's net duration Tnet (wall-clock minus upstream HTTP 429/5xx backoff) is partitioned into wall-clock model wait time Tllm and local execution time Texec = Tnet − Tllm. For overlapping concurrent API calls (such as DeepSeek Harness sub-agents), Tllm takes the union of request timestamp intervals rather than their sum.
2. Empirical dual-factor calibration and rescaling: clean single-stream API latency and decode speed per model via controlled probes (linear fit R2 = 0.89–0.996) and local CPU, compilation, and disk slowdown curves across all 8 host hardware tiers and concurrency levels via standardized microbenchmarks anchored to a reference 32-core Zen 3 host at concurrency C = 4. For each historical trial, contemporaneous API speed multiplier ρapi (hierarchical 15-minute, hourly, 3-hour, and daily windows against the clean probe baseline) and host×concurrency multiplier ρexec rescale both components onto the shared reference host, anchored back to each model's historical median API speed ρ̄api(m):

```text
Taligned = Tllm / ρapi · ρ̄api(m) + Texec / ρexec
```

Consistency verification: for identical harness versions evaluated one month apart on AutomationBench, cross-round mean runtime gaps shrink from 25%–56% before normalization to 0.6%–5.2% afterward, while comparisons already executed concurrently on matched hosts (e.g., Gemini 4 Carbon, Claude Sonnet 5.5, and GPT-6 Sol on Terminal-Bench 4) shift in relative ratio by less than 1%.

## H.2 Controlled 5-way lockstep validation
**Covers:** Appendix H.2, fresh rerun design and result

Design:
- Same machine, same API, same time window: for every task, all five harnesses (Freehand, Codex / Claude Code, Pi, OpenCode, and DeepSeek Harness, using the identical pinned versions and configurations from Table 4) launch simultaneously in 5-way lockstep on identical or homogeneous host hardware, sharing the same API endpoint and time window.
- Representative subset and pure agent runtime: on each benchmark, representative non-long-tail tasks covering multiple domains are drawn and pure net agent execution time is measured (excluding container image build, environment setup, and post-run grading).
- Common completed tasks: results are reported over the common task set completed normally across both models and all five harnesses: 20 AutomationBench, 9 Agents' Last Exam, 9 OSWorld 2.1, 4 Terminal-Bench 4, and 2 Terminal-Bench Science tasks (44 common tasks, 440 trials total).

Model pair: GPT-6-astra and Claude Opus 5.5 (high reasoning effort).

Result: across equal-weight macro averages of all 10 benchmark–model cells, Freehand is the fastest harness overall (6.25 min, 1.00×) while simultaneously achieving the highest average score (69.1%), ahead of Pi (7.24 min, 1.17×), first-party Codex/Claude Code (7.18 min, 1.22×), DeepSeek Harness (6.89 min, 1.28×), and OpenCode (8.70 min, 1.62×).

## Tables 14 and 15: Lockstep summary
**Covers:** Tables 14–15, 44 common tasks, 440 trials

Table 14 (equal-weight macro averages across all 10 benchmark–model cells):

| Harness | Mean Time (min) ↓ | Mean Rel. Time ↓ | Mean Score (%) ↑ |
|---|---|---|---|
| Freehand (Ours) | 6.25 | 1.00× | 69.1 |
| Pi | 7.24 | 1.17× | 59.3 |
| Codex / Claude Code | 7.18 | 1.22× | 59.3 |
| DeepSeek Harness | 6.89 | 1.28× | 61.2 |
| OpenCode | 8.70 | 1.62× | 68.6 |

Table 15 reports per-setting controlled 5-way lockstep runtimes on the strict common-task subset: entries are mean net agent execution time in minutes and relative ratio vs. Freehand in parentheses, with bold denoting the fastest harness per row. Across all 10 cells, Freehand achieves the lowest macro-average runtime and relative ratio, closely matching the normalized main-paper hierarchy.
