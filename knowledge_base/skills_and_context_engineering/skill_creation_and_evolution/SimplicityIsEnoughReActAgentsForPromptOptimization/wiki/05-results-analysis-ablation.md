> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Results Analysis Ablation: Traces and Diagnostics vs Score-Only
**In one sentence:** Results Analysis tools (per-datapoint scores, evaluator feedback, inputs, execution traces) are critical for a weaker GPT-4.1 Mini optimizer but largely dispensable on public benchmarks for a frontier GPT-5 optimizer, yet become valuable again on unfamiliar enterprise workflows — and the skill prompt's analytical rules add further gains.
## Key points
- Macro reports each datapoint's score and evaluator feedback on failures but hides datapoint inputs and agent execution traces, sitting between Full introspection and Score-Only.
- The ablation varies only Results Analysis tools because Agent Execution and Prompt Editing are structurally essential, while other categories are auxiliary and would confound the comparison.
- Under GPT-4.1 Mini (Mopt, Msys fixed to GPT-4.1 Mini), removing Results Analysis collapses HotpotQA Full (68.5%) to Score-Only (39.3%, matching baseline) and Macro to 36.1%, with LiveBench dropping 61.6% to 59.0%.
- Under GPT-4.1 Mini without tool references in the skill prompt, GPT-4.1 Mini "repeats these calls indefinitely," so the prompt references must also be removed for a valid ablation.
- Under GPT-5, degradation largely vanishes on public benchmarks: the largest Full-vs-Macro gap is 3.4 points (HoVer), and both ablated variants stay above baseline everywhere.
- On enterprise tasks with GPT-5, Score-Only costs <1 point on familiar SQL and Product Questions but up to 35.0 points on Meeting Management, supporting the distillation hypothesis.
- Skill prompt σFull (error-analysis, attribution, noise-handling rules over up to Nw = 15 worst datapoints) beats σTrimmed (no guidance, Nw = 5) by +2.8 (LiveBench) to +7.4 (HoVer), except IFBench where intervals overlap.
---
## Ablation setup: Full vs Macro vs Score-Only
**Covers:** Results Analysis tool ablation — scope and variants

- Three levels: Full introspection (scores + feedback + inputs + execution traces), Macro (intermediate: "it reports each datapoint's score and the evaluator's feedback on failures, but hides the datapoint inputs and the agent's execution traces"), Score-Only (aggregate scores only).
- Scope restriction, verbatim rationale: "We restrict the ablation to Results Analysis: Agent Execution and Prompt Editing are structurally essential to the loop, and the remaining categories provide auxiliary functionality whose removal would confound the comparison."
- Why Results Analysis matters: it "directly mediate[s] the optimizer's capacity to diagnose failures and attribute errors across pipeline modules, constituting the core capability that distinguishes ReAPO from a purely score-chasing procedure."
- Two optimizer configs: GPT-4.1 Mini and GPT-5 as Mopt, with Msys fixed to GPT-4.1 Mini, "to disentangle tool utility from optimizer capability."

## GPT-4.1 Mini optimizer: introspection is critical
**Covers:** Results Analysis ablation under GPT-4.1 Mini (Table 6 in source)

| Condition | HotpotQA | LiveBench |
|---|---|---|
| Full | 68.5% | 61.6% |
| Score-Only | 39.3% (matching baseline) | 59.0% |
| Macro | 36.1% | (reported as degraded) |

- Procedural note: "Once they are withheld, the original skill prompt σ still directs the optimizer to call them, and GPT-4.1 Mini repeats these calls indefinitely. When removing the tool references from the skill prompt, the ablation shows degradation."
- Interpretation, verbatim: "These results indicate that introspection tools are essential when the optimizer lacks strong internalized task knowledge."

## GPT-5 optimizer on public benchmarks: gap largely vanishes
**Covers:** Same ablation under GPT-5 optimizer

- "Surprisingly, this degradation largely vanishes under the GPT-5 optimizer setup."
- "Under GPT-5 the largest public-benchmark gap is 3.4 points (HoVer, Full vs. Macro), and both ablated variants stay above the unoptimized baseline on every benchmark."
- Interpretation, verbatim: "These results suggest that a frontier-class optimizer can largely compensate for the absence of diagnostic feedback on public benchmarks, distilling its latent task knowledge into the target model's prompts without explicit error analysis."

## Enterprise distillation test (Table 7)
**Covers:** GPT-5 optimizer, GPT-4.1 Mini system model; 95% CI in brackets

| Method | Claim History | Customer Support | Meeting Management | Product Qs | SQL |
|---|---|---|---|---|---|
| Baseline | 66.6 [58.9, 71.8] | 79.8 [78.3, 81.3] | 51.4 [49.4, 53.3] | 73.0 [66.3, 76.7] | 70.7 [68.4, 72.9] |
| Score-Only | 90.2 [87.4, 92.6] | 72.3 [72.0, 72.7] | 36.1 [34.1, 38.7] | 76.7 [76.7, 76.7] | 76.5 [75.5, 77.5] |
| Full | 97.8 [97.6, 97.9] | 76.3 [73.4, 79.0] | 71.1 [68.0, 75.3] | 77.5 [76.7, 78.2] | 77.1 [73.8, 80.1] |

- "We test our distillation hypothesis by extending the ablation to the enterprise agentic tasks (Table 7)."
- "On SQL and Product Questions, two common task types that are likely well represented in pretraining data, restricting the GPT-5 optimizer to aggregate scores costs less than one point, comparable to the differences on the public benchmarks."
- "On the more specialized and proprietary workflows, the same ablation leads to larger losses, of up to 35.0 points on Meeting Management."
- "This pattern is consistent with our hypothesis: when the optimizer can draw on prior knowledge of a problem, aggregate scores largely suffice to guide the optimization. On less familiar tasks, however, the per-datapoint feedback and execution traces provided by the Results Analysis tools become considerably more valuable."

## Skill prompt ablation: σFull vs σTrimmed (Table 8)
**Covers:** Analytical-rules ablation; GPT-5 Mopt, GPT-4.1 Mini Msys

- σFull "contains the error-analysis, attribution, and noise-handling guidance of Section 3, applied to up to Nw = 15 worst-scoring datapoints."
- σTrimmed "removes this guidance and narrows the window to Nw = 5, which steers the optimizer toward instance-specific patches rather than patterns that generalize across the data distribution."

| Method | HotpotQA | HoVer | AIME | LiveBench | IFBench |
|---|---|---|---|---|---|
| σTrimmed | 63.6 [62.4, 64.9] | 51.7 [50.9, 52.5] | 50.0 [50.0, 50.0] | 59.0 [56.7, 61.2] | 52.2 [50.8, 53.7] |
| σFull | 68.2 [66.9, 69.3] | 59.1 [57.9, 60.3] | 54.0 [51.3, 56.7] | 61.8 [60.1, 63.4] | 52.0 [50.8, 53.3] |

- "Skill prompt σFull outperforms σTrimmed on almost every benchmark, with gains ranging from +2.8 (LiveBench) to +7.4 (HoVer)."
- "The only exception is IFBench, where the overlapping confidence intervals leave the two variants indistinguishable."
- "The general direction of these gaps indicates that the protocol components contribute additively across reasoning, mathematical, and instruction-following tasks."
- "On AIME, the gold-solution-comparison component directs the optimizer to extract generalizable problem-solving patterns (recurring formulas, structural approaches) from provided solutions rather than copying specific answers."
- "A complementary signal emerges from the tools ablation: on HotpotQA and HoVer, σTrimmed scores below Score-Only, suggesting that narrow failure analysis without the pipeline-awareness rule can hurt multi-hop performance."

## Limitations and conclusion (as present in chunk)
**Covers:** Limitations §5 and Conclusion §6 as included in this chunk body

- Protocol adherence: "The protocol is a natural-language specification whose execution is delegated to the optimizer model. Adherence is not enforced, and weaker models might deviate from the prescribed steps or stop before the round budget is exhausted."
- Budget is fixed in advance rather than adapted; "A protocol that monitors its own progress and stops once the training score plateaus is a natural direction for future work."
- Single lineage: "ReAPO trades exploration breadth for sample efficiency. A revision accepted early propagates to every later round, and checkpointing can roll back but cannot recombine complementary candidates as a population does."
- Resource measurements: wall-clock from a single orchestration machine depends on provider latency; costs from logged tokens at list prices without cache discounts; "The rollout counts ... remain the most durable measure of efficiency."
- Conclusion claims in chunk: "Across six public benchmarks, ReAPO matches or surpasses GEPA and MIPROv2 with 2–7× fewer evaluation rollouts and lower optimization cost, and it outperforms GEPA on three of five enterprise tasks."
- "The tool ablation shows that introspection is indispensable on enterprise tasks outside the optimizer's pretraining corpus."

**Covers:** Results-Analysis ablation (Full / Macro / Score-Only) + skill-prompt ablation σFull vs σTrimmed (Tables 7–8) + Limitations §5 + Conclusion §6 as present in chunk 05
