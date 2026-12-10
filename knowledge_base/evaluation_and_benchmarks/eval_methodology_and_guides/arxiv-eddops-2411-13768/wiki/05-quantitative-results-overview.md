[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Quantitative Results Overview
**In one sentence:** Across 134 academic and 27 grey sources, evaluation is overwhelmingly static, model- or checkpoint-only in academia while practitioner sources use more adaptive, system-level, closed-loop and hybrid evaluation, and the paper argues for system-anchored, baseline-plus-adaptive, closed-loop evaluation.
## Key points
- Model-only testing in isolation misses orchestration effects, tool behaviour, external dependencies and error propagation, so models scoring well alone can underperform in workflows.
- System-level evaluation surfaces orchestration faults such as tool-call errors, coordination mistakes and policy-enforcement gaps plus operational constraints like latency and cost.
- Integrated evaluations link model measures to system outcomes, improving traceability from prompt/model changes to workflow metrics and user impact.
- Static evaluation dominates: academic 131/134 (97.76%) static vs 3/134 (2.24%) adaptive; grey 22/27 (81.48%) static vs 5/27 (18.52%) adaptive.
- Evaluation use differs sharply: academic 39/134 (29.10%) leverage findings vs 95/134 (70.90%) checkpoint-only; grey 22/27 (81.48%) leverage vs 5/27 (18.52%) checkpoint-only.
- Evaluator type differs: academic AI-only 118/134 (88.06%), hybrid 12/134 (8.96%), human 4/134 (2.99%); grey AI-only 12/27 (44.44%), hybrid 12/27 (44.44%), human 3/27 (11.11%).
- The recommended pattern is system level as primary lens with model probes for explanation, plus a repeatable static baseline with a small number of targeted adaptive checks tied to explicit changes.
---
## Evaluation scope: model vs system vs integrated (Fig. 4)
**Covers:** Figure 4: Distribution of Model-Level vs. System-Level Evaluations

Figure labels visible in chunk include `29.63% (8/27)`, `21.64% (29/134)`, `14.81% (4/27)`, and `11.94% (16/134)` across Model-Level, System-Level and Integrated Evaluations categories.

- "Model-only focus can mask system behaviour. Testing prompts and responses in isolation does not capture orchestration effects, tool behaviour, external dependencies, or error propagation across steps, so models that score well in isolation may still underperform once embedded in workflows."
- "System-level evaluations surface orchestration faults. Examining tools, workflows, and environment interactions reveals bottlenecks such as tool call errors, coordination mistakes, and policy enforcement gaps, and it also exposes operational constraints such as latency and cost that model-level tests do not reflect."
- "Integrated evaluations align fixes with real-world outcomes. Linking model measures to system outcomes ties reasoning quality to task success and operational objectives, improving traceability from a change in prompts or models to its effect on workflow metrics and user impact."
- "These findings support using the system level as the primary lens for evaluating LLM agents, with model-level probes used to explain and refine observed system behaviour; integrated setups are most useful when they preserve that system-level anchor."

## Lack of adaptive evaluations (§4.1.4, Fig. 5)
**Covers:** §4.1.4 Lack of Adaptive Evaluations; Figure 5

> "A common pattern in current LLM agent evaluation is reliance on predefined, static benchmarks and test cases. We classify studies by evaluation mode into two mutually exclusive categories: static (fixed suites or predefined benchmarks) and adaptive (tests that adjust based on signals such as drift, incidents, uncertainty, or observed failures)."

| Sample | Static | Adaptive |
|---|---|---|
| Academic (n=134) | 131/134, 97.76% | 3/134, 2.24% |
| Grey (n=27) | 22/27, 81.48% | 5/27, 18.52% |

Interpretive takeaways from chunk:

- "Static Only Checks Miss Real World Variation. Fixed suites cover a limited slice of possible tasks and inputs, so they are less likely to surface issues that emerge with changing data, tools, or user behavior; coverage constraints increase as task diversity grows [12]."
- "Adaptive Checks Appear Where Conditions Change. The higher share of adaptive evaluations in grey sources is consistent with operational settings where inputs, tools, and policies evolve, making some signal driven adjustment useful for keeping tests relevant."
- "Balance Stable Baselines With Targeted Adaptive Probes. Because static evaluations remain the majority while a minority of grey sources employ adaptive methods, a practical pattern is to retain a repeatable static baseline for comparability and add a small number of targeted adaptive checks to increase sensitivity to emerging failures without excessive overhead."
- "In short, a balanced regimen of static baselines and targeted adaptive probes preserves comparability, improves the timeliness of failure detection, and keeps effort bounded as conditions change."

## Failure to leverage evaluation for improvement (§4.1.5, Fig. 6)
**Covers:** §4.1.5 Failure to Leverage Evaluation for Improvement; Figure 6

> "We classify sources by primary mode: leverages evaluation when a study explicitly reports changes made in response to evaluation findings, and checkpoint only when evaluation is reported at predefined milestones with no linked changes."

| Sample | Leverages evaluation (adaptation) | Checkpoint only |
|---|---|---|
| Academic (n=134) | 39/134 (29.10%) | 95/134 (70.90%) |
| Grey (n=27) | 22/27 (81.48%) | 5/27 (18.52%) |

Interpretive takeaways from chunk:

- "Open Loops Sustain Repeated Failures. When evaluation is checkpoint only, findings do not translate into updates to prompts, retrieval, tools, or workflows, so the same issues are more likely to recur in later runs or deployments."
- "Closed Loops Improve Responsiveness. When studies report changes tied to findings, evaluation functions as a feedback loop that shortens the path from detection to remedy and helps improvements generalize beyond the specific test."
- "Tracking Patterns Turns Evaluation Into a Learning Signal. Recording and revisiting recurring failure types makes it easier to prioritize fixes and to verify that changes address the underlying causes rather than isolated symptoms."
- "In short, linking evaluation findings to explicit changes helps reduce repeated failures and keeps agents responsive as conditions evolve."

## Limitations of AI-only evaluations (§4.1.6, Fig. 7)
**Covers:** §4.1.6 Limitations of AI-Only Evaluations (opening + Fig. 7 distributions)

> "We classify evaluator types into three categories by primary mode: AI evaluators (automated judging with no documented human review such as LLM-as-a-judge [56]), human evaluators (primary evaluations by humans), and hybrid evaluators (combinations of AI and human review)."

| Sample | AI-only | Hybrid human–AI | Human-led |
|---|---|---|---|
| Academic (n=134) | 118/134, 88.06% | 12/134, 8.96% | 4/134, 2.99% |
| Grey (n=27) | 12/27, 44.44% | 12/27, 44.44% | 3/27, 11.11% |

> "While academic work relies overwhelmingly on AI-only judging, practitioner materials show a stronger preference for hybrid oversight."

Note: the chunk ends mid-sentence in §4.1.6 interpretive takeaways after "These patterns suggest several implications for the reliability and governance of LLM agent evaluation:" — detailed AI-judge limitation mechanisms are in the next chunk, not here.
