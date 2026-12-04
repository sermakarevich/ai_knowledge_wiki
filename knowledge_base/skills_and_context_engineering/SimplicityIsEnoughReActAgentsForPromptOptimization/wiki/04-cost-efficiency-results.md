[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Cost Efficiency Results: Rollouts, Tokens, API Cost and Wall-Time vs GEPA
**In one sentence:** ReAPO matches GEPA's test scores on six public benchmarks while using far fewer rollouts, tokens, dollars, and hours because its rollout cost is fixed a priori by the round budget.
## Key points
- ReAPO consumes at most (R+1)×|Dtrain| agent-on-datapoint evaluations for R rounds, with R = 5 by default and R = 6 on IFBench, independent of the optimizer model.
- ReAPO requires 2.5× (LiveBench) to 7.8× (HoVer) fewer rollouts than GEPA, with the largest absolute savings on the two multi-hop reasoning benchmarks.
- With GPT-4.1 Mini as optimizer and system model, GEPA consumes 1.3–5.7× more tokens and incurs 1.7–6.8× higher API cost than ReAPO, totaling $64.5 versus $17.4.
- With GPT-5 as optimizer, GEPA optimization takes 2.3–9.4× longer than ReAPO, totaling 20.5 versus 5.3 hours.
- API costs are recomputed from logged input/output tokens at October 2026 GPT-4.1 Mini list prices, excluding cached-input discounts, superseding GEPA's released dollar costs.
- GEPA consumes a fixed number of rollouts over training and validation sets, identical to MIPROv2, and its extra resources rarely translate into higher test scores, with GEPA meaningfully ahead only on PUPA under GPT-4.1 Mini.
- Verbatim conclusion: "In our experiments, ReAPO thus reaches this level of performance at roughly a quarter of GEPA's optimization cost and time."
---
## Figure 3: Optimization cost across six public benchmarks
**Covers:** chunk 04-cost-wall-time-min-2-3-22, Figure 3 caption and bar values

Rollouts, tokens, and API cost with GPT-4.1 Mini, and wall-time to the selected prompt with GPT-5. Bar labels report values, with bold GEPA/ReAPO ratios.

| Benchmark | Cost ($) ReAPO | Cost ($) GEPA (ratio) | Wall-time (min) ReAPO | Wall-time (min) GEPA (ratio) |
|---|---|---|---|---|
| HotpotQA | 2.3 | 13.9 (6.1×) | 22 | 172 (7.9×) |
| HoVer | 3.9 | 16.2 (4.1×) | 83 | 189 (2.3×) |
| AIME | 2.6 | 17.7 (6.8×) | 46 | 436 (9.4×) |
| LiveBench | 2.5 | 5.2 (1.7×) | 36 | 81 (2.3×) |
| IFBench | 3.1 | 5.7 (2.3×) | 98 | 85 (2.4×) |
| PUPA | — | 5.8 (1.9×) | — | 266 (2.7×) |

Note: PUPA ReAPO bar values are not legible in this chunk extraction; GEPA values and ratios are as listed.

## Rollout and cost efficiency
**Covers:** chunk 04-cost-wall-time-min-2-3-22, "Rollout and cost efficiency" paragraph

- By design ReAPO rollout cost is deterministic and tied to the round budget: at most (R+1)×|Dtrain| evaluations for R rounds; R = 5 default, R = 6 on IFBench.
- GEPA consumes a fixed number of rollouts over training and validation sets, identical to MIPROv2 [Agrawal et al., 2026].
- Rollout counts do not reflect optimizer-issued calls, so Figure 3 also reports token usage and API cost with GPT-4.1 Mini as both optimizer and system model, plus wall-clock time with GPT-5 as optimizer.
- Totals: $64.5 (GEPA) versus $17.4 (ReAPO); 20.5 versus 5.3 hours (Appendix E).
- Performance context: the two methods perform comparably on six public benchmarks, with GEPA meaningfully ahead only on PUPA under GPT-4.1 Mini (Tables 1 and 2).

## Cross-model prompt transfer (Table 4)
**Covers:** chunk 04-cost-wall-time-min-2-3-22, Table 4 and transfer paragraph

Prompts optimized on GPT-4.1 Mini applied zero-shot to Qwen3.5-9B. Mean (%) over 5 runs (10 for AIME), 95% CI in brackets. Best per benchmark in bold.

| Method | HotpotQA | HoVer | AIME | LiveBench | IFBench | PUPA |
|---|---|---|---|---|---|---|
| Baseline | 60.2 [59.1, 61.0] | 36.9 [35.3, 38.2] | 63.0 [59.7, 66.3] | 63.2 [62.1, 64.0] | 61.1 [60.0, 62.1] | 83.7 [82.9, 84.7] |
| GEPA | 67.9 [66.8, 69.3] | 49.9 [47.5, 51.7] | 63.0 [58.3, 68.0] | 70.5 [69.5, 71.1] | 63.6 [61.9, 65.6] | 90.5 [90.1, 90.8] |
| ReAPO | 68.9 [68.4, 69.6] | 53.5 [52.5, 54.3] | 65.0 [61.7, 68.0] | 71.4 [70.7, 72.3] | 63.7 [61.2, 66.1] | 95.9 [95.3, 96.7] |

- Both methods retain gains on Qwen3.5-9B; largest absolute gain is on HoVer where the baseline is weakest.
- Overlapping CIs on four of six benchmarks; ReAPO leads HoVer by +3.6 with non-overlapping CIs; ReAPO leads PUPA 95.9% vs 90.5%, reversing the same-model result where GEPA led 93.0% vs 91.4%.
- Mechanism given: ReAPO prompt separates PUPA's two objectives with a strict privacy boundary on the external-model request while preserving intent/utility; GEPA entangles anonymization with task-fidelity, leaving the trade-off to the system model.
- On GPT-4.1 Mini GEPA wins via higher external-request privacy (93.9% vs 88.9%) despite lower answer quality (92.0% vs 93.8%); on Qwen3.5-9B ReAPO wins both privacy (96.1% vs 86.9%) and quality (95.8% vs 94.0%).
- After transfer ReAPO remains competitive despite 2.5–7.8× fewer rollouts during optimization.

## Agent benchmark results (Table 5)
**Covers:** chunk 04-cost-wall-time-min-2-3-22, agent benchmark paragraph and Table 5

GPT-5 as optimizer and evaluation model, approximately matched rollout budgets. Test scores (%), mean over 5 trials, 95% CI in brackets.

| Method | Claim History | Customer Support | Meeting Management | Product Qs | SQL |
|---|---|---|---|---|---|
| Baseline | 57.3 [55.3, 59.5] | 75.5 [74.8, 76.4] | 44.0 [39.2, 48.3] | 83.7 [80.0, 86.7] | 69.8 [67.8, 71.4] |
| GEPA | 90.3 [86.1, 94.4] | 75.5 [74.8, 76.4] | 70.0 [65.6, 74.3] | 73.3 [65.9, 78.5] | 80.8 [78.0, 83.6] |
| ReAPO | 80.2 [76.5, 82.9] | 75.5 [74.8, 76.4] | 85.9 [81.0, 88.5] | 92.6 [90.4, 94.8] | 84.9 [84.1, 85.5] |

- On Customer Support Triage neither method replaced the baseline (~75.5%) because prompt changes destabilized the multi-agent router tool-calling loop; both returned the unchanged baseline prompt.
- Of four tasks where the baseline was modified, ReAPO outperforms GEPA with non-overlapping CIs on three: Product Questions (+19.3), Meeting Management (+15.9), SQL (+4.1).
- Product Questions: ReAPO +8.9 over baseline while GEPA regresses −10.4 below baseline.
- Claim History: GEPA outperforms ReAPO (−10.1 from ReAPO's view), though ReAPO still improves +22.9 over baseline; gap traces to an early revision emitting plain text instead of the runtime submission tool, which ReAPO's single lineage inherits while population search can recover from another candidate.

## Tool ablation intro (Table 6 header)
**Covers:** chunk 04-cost-wall-time-min-2-3-22, "Tool ablation" opening lines and Table 6 header

- Full provides the complete tool suite from Section 3; Score-Only strips all Results Analysis tools, leaving only the aggregate score after each round with no per-datapoint access.
- Table 6 reports test scores (%) on GPT-4.1 Mini for Full, Score-Only, and Macro (per-datapoint scores with failure feedback), mean of 5 runs; on HotpotQA and LiveBench, GPT-4.1 Mini Score-Only retained the unoptimized prompt. Full Table 6 cell values are in chunk 05, not here.
