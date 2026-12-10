[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Loc_acc Score — Evaluation of Performance
**In one sentence:** The full causal framework outperforms All-at-Once, Step-by-Step and Binary Search baselines on Who&When and TRAIL step-level attribution, and its causal diagnoses lift closed-loop repair success from 15.4% to 37.8%, with ablations confirming every component is necessary.
## Key points
- On Who&When, Ours reaches Agent Acc. 48.5 / 56.8 and Step Acc. 36.2 / 18.2 (Algo/Hand), outperforming all baselines across all metrics and subsets.
- On the challenging Hand-Crafted long-trajectory subset, Step-Level Accuracy is 18.2% versus the best baseline 7.02% from Step-by-Step, a relative improvement of over 159%, significant at p < 0.05.
- Baselines misattribute failure to downstream "symptoms" (e.g. the final agent that produced an error), while performance causal inversion traces it back to the upstream "pathogen."
- On TRAIL, step-level accuracy is 44.6% on GAIA and 14.3% on SWE Bench, versus average baseline performances of 24.8% and 10.5% respectively.
- Closed-loop Causal Repair on 50 failed Who&When trajectories (diagnose with root-cause report, repair with GPT-4o optimizer, validate by re-execution) raises overall success from 15.4% to 37.8% (+22.4 percentage points), far above Random Repair at 18.3%.
- Ablation on Who&When Algo-Generated shows the largest Step Acc. drop from removing Context Conditioning (-13.9 pts to 22.3), then Shapley Value (-11.7 pts to 24.5), Causal Inversion (-8.1 pts to 28.1), and Counterfactual Reasoning (-5.8 pts to 30.4).
- Removing Causal Inversion drops Agent Acc. by 7.8 pts (48.5 to 40.7), confirming its role in reversing data-flow dependencies to avoid misjudging downstream symptoms as root causes.
---
## Performance comparison on Who&When (Table 1)
**Covers:** Evaluation protocol, Loc_acc metric, and performance results

> "We evaluated the performance of our full framework against the baselines on both datasets."

Table 1: Performance comparison on the Who&When benchmark (Algo/Hand subsets). Best performance is in bold.

| Method | Agent Acc. (%) (Algo/Hand) | Step Acc. (%) (Algo/Hand) |
|---|---|---|
| Random | 29.10 / 12.00 | 19.06 / 4.16 |
| All-at-Once | 54.33 / 55.17 | 12.50 / 5.26 |
| Step-by-Step | 35.20 / 34.48 | 25.51 / 7.02 |
| Binary Search | 44.13 / 51.72 | 23.98 / 6.90 |
| Ours | 48.5 / 56.8 | 36.2 / 18.2 |

> "As shown in Table 1, our framework consistently outperforms all baselines across all metrics and subsets."
> "The improvement is particularly pronounced on the more challenging Hand-Crafted subset (long trajectories), where our Step-Level Accuracy reaches 18.2%, achieving a relative improvement of over 159% compared to the best baseline (7.02% from Step-by-Step)."
> "This demonstrates the superiority of causal reasoning in distinguishing root causes from superficial correlations, especially when dealing with complex, long-range dependencies."
> "Qualitative analysis reveals that baselines often misattribute the failure to downstream 'symptoms' (e.g., the final agent that produced an error), whereas our method, through performance causal inversion, successfully traces the issue back to its upstream 'pathogen.'"
> "All key improvements are statistically significant at the p < 0.05 level."

## TRAIL benchmark (Figure 3)

> "On the TRAIL benchmark, our framework achieves a step-level accuracy of 44.6% on GAIA and 14.3% on SWE Bench, substantially outperforming the average baseline performances of 24.8% and 10.5% respectively."

Figure 3: Step-level attribution accuracy on the TRAIL benchmark.

> "As illustrated in Figure 3, the Causal-MAS bars clearly exceed those of all competing models across both subsets, highlighting the effectiveness of our causal reasoning framework in identifying failure-critical steps in complex multi-agent workflows."

## Operability: Closed-Loop Optimization

> "To move beyond accuracy metrics and assess the practical utility of our framework, we designed and executed a closed-loop optimization experiment."
> "This test verifies whether our causal diagnoses can effectively guide automated repairs to improve final task success rates, demonstrating a shift from passive analysis to active problem-solving."

The experimental process for Causal Repair unfolds in three stages:

- Diagnosis: "We selected 50 failed trajectories from the Who&When dataset. For each failure, our framework generated a precise root cause report, such as: 'The Web-Surfer agent failed at step 3 because its API call instruction was ambiguous.'"
- Repair: "An optimization agent, powered by GPT-4o, then used this targeted diagnosis to automatically generate a revised solution. For instance, following the diagnosis above, it would refine the vague instruction 'search for Oscar-winning films' into the specific 'search for 2023 Oscar-winning films,' directly addressing the identified problem."
- Validation: "Finally, the multi-agent task was re-executed from the newly repaired step, and the new overall task success rate was measured to quantify the repair's effectiveness."

Controls: "the original, uncorrected success rate (Base SR) and a Random Repair (Rand. SR), where a random, non-targeted modification is applied to simulate a blind, trial-and-error debugging attempt."

Table 2: Success rates (SR) after closed-loop optimization. All values are percentages (%).

| Task Type | Base SR | Rand. SR | Causal SR |
|---|---|---|---|
| Prompt Fails | 12.5 | 15.2 | 35.4 |
| Tool Fails | 18.2 | 21.3 | 40.2 |
| Overall | 15.4 | 18.3 | 37.8 |

> "The results in Table 2 confirm our method's significant practical value. Repairs guided by our causal analysis boosted the overall task success rate from 15.4% to 37.8% — an absolute improvement of 22.4 percentage points."
> "This result far surpasses the Random Repair control, which only reached an 18.3% success rate."
> "The stark contrast proves that the performance gain stems from our framework's accurate, targeted guidance, not merely the act of intervention."
> "This experiment successfully closes the 'diagnose–validate–optimize' loop and validates our method's tangible benefits for automated debugging."

## Ablation Study

> "We conducted an ablation study to isolate and verify the contributions of each key component in our framework. We systematically removed one module at a time and evaluated the performance degradation on the Algo-Generated subset of the Who&When dataset."

Table 3: Ablation study results on the Who&When (Algo-Generated) dataset. Performance drops confirm the necessity of each component.

| Variant | Agent Acc. (Drop) | Step Acc. (Drop) |
|---|---|---|
| Full Model | 48.5 | 36.2 |
| w/o Causal Inversion | 40.7 (-7.8) | 28.1 (-8.1) |
| w/o Shapley Value | 42.1 (-6.4) | 24.5 (-11.7) |
| w/o Context Conditioning | 40.7 (-7.8) | 22.3 (-13.9) |
| w/o Counterfactual Reasoning | 45.6 (-2.9) | 30.4 (-5.8) |

> "As Table 3 shows, every component is critical to the framework's overall performance:"
> "Removing Causal Inversion causes a significant drop in Agent-Level Accuracy (-7.8 pts), confirming its core role in reversing data flow dependencies to correctly trace performance causality and avoid misjudging downstream symptoms as root causes."
> "Removing Shapley Values leads to the second-largest drop in Step-Level Accuracy (-11.7 pts), highlighting the necessity of quantifying marginal contributions to assess each agent's true influence in complex collaborations."
> "Removing Context Conditioning results in the most severe drop in Step-Level Accuracy (-13.9 pts), validating its critical contribution to handling non-stationary data and confounding factors in complex systems."
> "Removing Counterfactual Reasoning also leads to a notable performance decline, demonstrating the practical utility of 'what-if' simulations for validating and refining attribution rankings."
> "These results clearly demonstrate that the framework's components work synergistically, and their integration is essential for achieving accurate and robust fault attribution."

## Related Work and Conclusion as present in chunk

Related Work in the chunk covers Multi-Agent Systems (40-60% failure rates, MAST taxonomy, AgentBench lacking causal diagnostics) and LLM-as-Judge for Failure Attribution (Who&When and TRAIL baselines All-at-Once, Step-by-Step, Binary Search with low accuracies due to correlation-based limitations; advance via Shapley values and performance causal inversion).

Conclusion in the chunk states:

> "Existing MAS failure attribution methods suffer from critical limitations: manual analysis is unscalable, while correlation-based approaches achieve less than 20% accuracy by confusing symptoms with root causes."
> "Evaluations show up to 36.2% step-level accuracy, significantly outperforming baselines."
> "Our closed-loop experiments demonstrate actionability, with targeted optimizations boosting task success rates by 22.4%."

**Covers:** Evaluation protocol, Loc_acc metric, and performance results (chunk 05-loc-acc-score-we-evaluated-the-performance)
