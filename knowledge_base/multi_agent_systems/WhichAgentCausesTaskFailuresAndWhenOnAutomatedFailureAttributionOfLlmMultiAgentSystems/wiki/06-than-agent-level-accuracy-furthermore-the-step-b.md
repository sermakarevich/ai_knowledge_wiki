> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Consistency Across LLMs, Context Length, Tolerance, and Hybrid Combination
**In one sentence:** Agent-level ranking (all-at-once > binary search > step-by-step) and step-level ranking (step-by-step > binary search > all-at-once) hold consistently across LLMs, but all methods decline with longer context with step-level accuracy more sensitive, tolerance shifts advantage toward all-at-once, and an all-at-once + step-by-step hybrid tops both metrics at the highest token cost.
## Key points
- Agent-level accuracy ranking is all-at-once, followed by binary search, then step-by-step, while step-level accuracy ranking is reversed: step-by-step, followed by binary search, then all-at-once.
- The rankings observed in Table 1 hold consistently across GPT-4o plus other LLMs including Llama series, Qwen series, and GPT series, tested only on hand-crafted agentic systems from Who&When with fewer failure logs due to computational and token costs.
- Failure logs from hand-crafted systems were split into five context-length levels (Level 1: 5–17 steps; Level 2: 19–29; Level 3: 31–49; Level 4: 51–91; Level 5: 93–130 steps), with algorithm-generated systems excluded for max step count of 10.
- All three methods decline in both agent-level and step-level performance as context length increases, step-level accuracy is more sensitive, and at maximum context all three converge to near 0% (Figure 4).
- Distance analysis (Figure 5) shows the step-by-step method outperforms the other two in accurately predicting the decisive error steps versus human-annotated decisive error steps.
- Under tolerance, step-by-step is best at tolerance 0 or 1, but as tolerance grows all-at-once gains advantage: at ±5 all-at-once reaches 43.10% versus 33.62% step-by-step and 36.21% binary search.
- A hybrid combining all-at-once and step-by-step achieves 57.02% agent-level and 12.28% step-level accuracy, the highest in both metrics, but at 149,177 tokens versus 17,106 (all-at-once), 34,659 (binary search), and 87,720 (step-by-step).
---
## Consistency of conclusions across various LLMs
**Covers:** Consistency evaluation on GPT-4o plus Llama/Qwen/GPT series; Figure 3; hand-crafted Who&When logs

In addition to GPT-4o, evaluations were conducted on other LLMs, including open-source models (e.g. Llama series and Qwen series) as well as closed-source models (e.g. GPT series). Due to significant computational and token costs, experiments were only performed on hand-crafted agentic systems from Who&When which has fewer failure logs. Results of three methods are shown in Figure 3.

> "Finding 3: The pros and cons of different failure attributions methods in this study are mostly consistent across different LLMs."

Rankings:
- Agent-level accuracy: all-at-once, followed by binary search, and then step-by-step.
- Step-level accuracy: step-by-step, followed by binary search, and then all-at-once.

## Performance across varying context lengths
**Covers:** Section 4.4; Figure 4 and Figure 5; Levels 1–5

Failure logs of hand-crafted agentic systems from Who&When were divided into five levels with progressively increasing context length:

| Level | Steps |
|---|---|
| Level 1 | 5–17 steps |
| Level 2 | 19–29 |
| Level 3 | 31–49 |
| Level 4 | 51–91 |
| Level 5 | 93–130 steps |

Both agent-level and step-level performances across the three evaluation methods are presented in Figure 4. Algorithm-generated systems were excluded due to limited maximum step count of 10, which prevents meaningful division of context length.

Findings stated in chunk:
- All three methods exhibit a decline in both metrics as context length increases.
- Step-level accuracy is more sensitive to context-length changes; performance decline is particularly pronounced compared to the other two.
- Distances between human-annotated decisive error steps and predicted steps (Figure 5) demonstrate that the step-by-step method outperforms the other two methods in accurately predicting the decisive error steps.
- As context length reaches its maximum, all three failure attribution methods converge to near 0%, as shown in Figure 4.

> "Finding 4: Failure attribution performance declines as context length increases, with step-level accuracy being more sensitive."

## Step-level accuracy under different tolerances
**Covers:** Section 4.5; Table 2; hand-crafted Who&When logs only

In practice, directly identifying the exact decisive error step is not always necessary; it is often sufficient to determine a range of steps where the mistake might occur. Algorithm-generated systems are excluded from this analysis because their maximum step count is limited to 10, and increasing tolerance would lead to artificially inflated accuracy.

Table 2. Step-level accuracy with different tolerances on the failure logs of hand-crafted agentic systems from Who&When dataset:

| Toler. | All-at-Once | Step-by-Step | Binary Search |
|---|---|---|---|
| ±1 | 12.07 | 14.66 | 13.79 |
| ±2 | 19.83 | 16.38 | 18.97 |
| ±3 | 30.17 | 18.10 | 22.41 |
| ±4 | 37.07 | 31.90 | 31.89 |
| ±5 | 43.10 | 33.62 | 36.21 |

Stated interpretation: step-by-step achieves the highest performance when tolerance is set to 0 or 1; as tolerance increases, the advantages of all-at-once become more pronounced.

## Statistical-level insight and combining methods
**Covers:** Finding 6; Section 4.7; Figure 6; Table 3

Figure 6. Histogram of the actual and predicted failure-responsible agents for all three methods. Only failure logs of hand-crafted systems in Who&When are presented to aggregate the largest number of results for one multi-agent system. Number 0, 1, 2, 3 represents Assistant, FileSurfer, Orchestrator and WebSurfer respectively.

> "Finding 6: The three baseline methods are more effective at performing failure attribution at a statistical level than at an instance level."

Chunk notes that even when positive, all three methods still yield meaningful insights from a statistical perspective, providing a more actionable basis for system refinement compared to focusing solely on single data instances.

Table 3. Comparison of the three failure attribution methods with a hybrid approach that combines all-at-once and step-by-step on the failure logs of hand-crafted systems from the Who&When dataset:

| Metrics | Cost Token Num | Agent-Level Accuracy | Step-Level Accuracy |
|---|---|---|---|
| Binary Search | 34,659 | 43.97 | 6.90 |
| △ All-at-Once | 17,106 | 57.02 | 4.39 |
| □ Step-by-Step | 87,720 | 35.96 | 7.90 |
| Hybrid Method (□&△) | 149,177 | 57.02 | 12.28 |

Stated conclusion: The hybrid method achieves the highest performance in both two metrics but incurs the highest token costs.

**Covers:** Results: agent-level accuracy and step-by-step method behaviour (Finding 3; Sec. 4.4 Levels 1–5 and Finding 4; Sec. 4.5 Table 2 tolerances ±1–±5; Finding 6 with Fig. 6 agents 0–3; Sec. 4.7 Table 3 hybrid)
