[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Step-by-Step Gains Diminish vs All-at-Once: Tolerance, Statistics, Hybrid, and Reasoning Models
**In one sentence:** Allowing tolerance lets broader-context methods match step-level accuracy, dataset-level aggregation still recovers the true top failure agents, a hybrid all-at-once-then-step-by-step pipeline improves step accuracy at higher cost, and stronger reasoning models alone do not reliably help whereas prompt-integrated reasoning does.
## Key points
- Compared to all-at-once, the advantages of step-by-step diminish, but step-by-step retains better alignment with accurate predictions when high precision is required.
- Finding 5 states that allowing tolerance in failure attribution enables broader context processing methods to achieve competitive step-level accuracy.
- At dataset level (§4.6, Figure 6 on hand-crafted Who&When logs), all three methods predict the same most-error-prone agent as ground truth (agent 3), and top-two predicted failure-responsible agents match ground truth in most cases (2 out of 3).
- The hybrid method prompts all-at-once to predict the failure-responsible agent then runs step-by-step only on that agent's action steps, outperforming all methods in step-level accuracy (Table 3) by excluding other agents' steps and reducing prediction difficulty.
- The hybrid's drawback is sequential execution of two algorithms, incurring higher computational/token costs than a single-algorithm judgment.
- With strong reasoning models (Table 4, hand-crafted Who&When systems): All-at-Once GPT-4o 54.31 agent / 4.39 step, o1 41.38 / 10.34, DeepSeek R1 56.90 / 3.45; Step-by-Step GPT-4o 33.62 / 7.90, o1 36.21 / 13.79, R1 32.76 / 6.90.
- Stronger base models do not necessarily outperform standard models: DeepSeek R1 underperforms GPT-4o in three out of four cases and OpenAI o1 fails to consistently surpass GPT-4o, while integrating reasoning mechanisms into the prompt yields significant improvements across all metrics/cases (Figure 7).
---
## Tolerance and precision trade-off
**Covers:** Finding 5 tail — step-by-step vs all-at-once under tolerance

> "of step-by-step diminish. Compared to all-at-once, step-by-step demonstrates better alignment with accurate predictions when high precision is required."

> "Finding 5: Allowing tolerance in failure attribution enables broader context processing methods to achieve competitive step-level accuracy."

## A statistical viewpoint on failure attribution
**Covers:** §4.6 — single-instance to dataset-level aggregation, Figure 6

Single-data-level attribution means identifying the failure-responsible agent and the decisive error step for one data instance, mirroring human procedures and serving as a foundation for statistical-level conclusions.

For dataset-level use, the chunk aggregates failure logs of hand-crafted systems from Who&When (largest sample for one system type) into histograms of actual vs predicted failure-responsible agents for all three methods (Figure 6):

- The single agent making the most decisive errors predicted by all methods is consistent with ground truth (agent 3).
- The top two failure-responsible agents predicted by three methods are also consistent with ground truth in most cases (2 out of 3).
- Stated implication: although instance-level results are not highly (accurate — sentence truncated in chunk), dataset-level aggregation still recovers meaningful statistical results.

## Hybrid method: all-at-once for who, step-by-step for when
**Covers:** §4.7-equivalent — hybrid design, Table 3, Finding 7

Design rationale given verbatim:

> "We then investigate whether a hybrid method could leverage the advantages of both two different methods, all-at-once and step-by-step. The former excels at failure-responsible agent predictions, while the latter is better at accurately predicting the decisive error step."

Procedure:

1. Prompt all-at-once to predict the failure-responsible agent.
2. Use step-by-step to detect the mistake step in the action steps taken by the identified failure-responsible agent.
3. Evaluated on hand-crafted systems from Who&When considering token cost (results in Table 3).

Reported outcome:

- The hybrid method outperforms all methods in step-level accuracy.
- Attribution given: all-at-once narrows the range of possible failure steps by excluding action steps taken by other agents, significantly reducing prediction difficulty for step-by-step.
- Drawback: requires running two algorithms sequentially, incurring higher computational costs than a single algorithm.

> "Finding 7: Combining different failure attribution methods allows leveraging their respective strengths for better performance."

## Strong reasoning models for automated failure attribution
**Covers:** §4.8 — OpenAI o1 and DeepSeek R1, Table 4

The chunk examines whether reasoning models OpenAI o1 and DeepSeek R1 (DeepSeek-AI, 2025) enhance attribution. Method notes:

- Original prompt was flagged by OpenAI's policy as violating usage guidelines, so minor modifications preserving original intent were implemented for o1.
- For DeepSeek R1, the same prompt as other experiments was used.
- Binary search is excluded because it doesn't include reasoning mechanisms in its prompt.
- Experiments are on hand-crafted agentic systems of Who&When.

| Method | GPT-4o Agent-Level | GPT-4o Step-Level | OpenAI o1 Agent-Level | OpenAI o1 Step-Level | DeepSeek R1 Agent-Level | DeepSeek R1 Step-Level |
|---|---|---|---|---|---|---|
| All-at-Once | 54.31 | 4.39 | 41.38 | 10.34 | 56.90 | 3.45 |
| Step-by-Step | 33.62 | 7.90 | 36.21 | 13.79 | 32.76 | 6.90 |

Table 4 as printed in chunk (caption: "The performance of the automated failure attribution methods with reasoning mechanism with strong reasoning models.").

Conclusions stated in chunk:

- Stronger reasoning models do not necessarily outperform standard models; improvement if any is still far from practical usability.
- DeepSeek R1 underperforms GPT-4o in three out of four cases.
- OpenAI o1 fails to consistently surpass GPT-4o across all metrics.
- In contrast, integrating reasoning mechanisms into the prompt yields significant performance improvements across all metrics and cases (Figure 7), showing replacing the base model alone does not guarantee better outcomes.

## Related works and conclusion fragment in this chunk
**Covers:** §5–§6 opening as present in chunk

The chunk continues into Related Works (LLM Multi-Agent Systems; LLM for Judging; Reward Models) and Conclusion as truncated text, including:

- Who&When dataset: 127 multi-agent systems with extensive failure logs annotated with failure details.
- Three automated failure attribution methods developed and evaluated, underscoring difficulty and need for further research.
- Reward-model context: most RMs predict human preference rankings or evaluate reasoning step-by-step rather than only the final answer; process-level examples cited are Math-Shepherd and ProcessBench, but those target single-LLM outputs rather than complex agentic systems.
