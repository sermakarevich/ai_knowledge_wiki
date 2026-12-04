> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Continued References and Appendix: Algorithms, Reasoning Ablation, Who&When Details
**In one sentence:** This chunk continues the reference list (Xie/OSWorld, Yao/ReAct, Zhang/reward-models survey, Zhuge/Agent-as-a-judge) and then gives Appendix A–C details: formal notations and pseudocode for Step-by-Step and Binary Search attribution, a reasoning-prompt ablation showing 7.4% and 4.4% drops, and Who&When benchmark counts and ranges totalling 184 failure-annotation tasks.
## Key points
- Continued references list four entries present in the chunk: Xie et al. OSWorld (arXiv:2404.07972, 2024), Yao et al. ReAct (ICLR, 2022), Zhang et al. reward-models survey (arXiv:2504.12328, 2025), and Zhuge et al. Agent-as-a-judge (arXiv:2410.10934, 2024).
- Appendix A.1 defines notations: Q is the query, L = {l1, l2, ..., ln} is the failure log with n entries where li is the action at step i, and A*, s* denote the responsible agent and decisive error step.
- Appendix A.2 Step-by-Step (Algorithm 1) iterates i = 1..n, provides Q and {l1, ..., li} to the LLM, and on the first step the LLM flags as error sets s* ← i, identifies A* in li, and returns A*, s*.
- Appendix A.3 Binary Search (Algorithm 2) initializes low ← 1, high ← n, repeatedly sets mid, extracts segment L' = {l_low, ..., l_mid}, asks the LLM whether the error is in L', and narrows to high ← mid or low ← mid+1, finally setting s* ← low and identifying A* in l_s*.
- Appendix B reasoning-prompt ablation removes the explicit requirement to give reasons in all-at-once and step-by-step (binary search excluded because it is kept as a simple classification task), and reports a significant drop in both metrics.
- Quantified ablation drops stated in text: in algorithm-generated systems, agent-level accuracy decreased by 7.4% for all-at-once, and step-level performance drops 4.4% for step-by-step, supporting the claim that explicit reasoning boosts attribution performance.
- Appendix C Who&When comprises 184 failure-annotation tasks from hand-crafted and algorithm-generated systems, with Table 5 totals: Algorithm-Generated GAIA 98 / AssistantBench 28 and Hand-Crafted GAIA 30 / AssistantBench 28, plus agent-count and log-length ranges.
---
## Continued references
**Covers:** Reference list fragment headed "Xie, T., Zhang, D., Chen, J.,"

| Cited work | Details as printed in chunk |
|---|---|
| Xie et al. | "Os-world: Benchmarking multimodal agents for open-ended tasks in real computer environments. arXiv preprint arXiv:2404.07972, 2024." |
| Yao et al. | "React: Synergizing reasoning and acting in language models. ICLR, 2022." |
| Zhang et al. | "A comprehensive survey of reward models: Taxonomy, applications, challenges, and future. arXiv preprint arXiv:2504.12328, 2025." |
| Zhuge et al. | "Agent-as-a-judge: Evaluate agents with agents. arXiv preprint arXiv:2410.10934, 2024." |

## Appendix A. Algorithm Details — Notations
**Covers:** Appendix A / A.1

Verbatim: "We then provide more details on the Step-by-Step and Binary Search failure attribution methods."

- "We employ Q to denote the query provided to the system."
- "L = {l1, l2, ..., ln} denotes the failure log consisting of n entries where each entry li specifies the action taken at time step i by one agent."
- "A*, s* denotes the agent responsible for the task failure and the decisive error step respectively."

## Appendix A.2. Details of Step-by-Step
**Covers:** Appendix A.2, Algorithm 1

| Step | Action as printed |
|---|---|
| Require | Query Q, failure log L = {l1, l2, ..., ln} |
| Ensure | Responsible agent A*, error step s* |
| 1 | for i in {1, 2, ..., n} do |
| 2 | Provide Q and {l1, ..., li} to LLM |
| 3–6 | if LLM indicates error at step i then s* ← i; Identify responsible agent A* in li; Return A*, s* |
| 9 | No error found |

## Appendix A.3. Details of Binary Search
**Covers:** Appendix A.3, Algorithm 2

| Step | Action as printed |
|---|---|
| Require / Ensure | Same Q, L; return A*, s* |
| Init | low ← 1, high ← n |
| Loop | while low < high |
| Mid | mid ← (low + high) / 2 |
| Segment | Extract log segment L' ← {l_low, l_low+1, ..., l_mid} |
| Query | Provide Q and L' to LLM |
| Branch | if LLM indicates error in L' then high ← mid else low ← mid + 1 |
| Return | s* ← low, identify responsible agent A* in l_s*; Return A*, s* |

## Appendix B. Ablation of Reasoning Prompts
**Covers:** Appendix B.1, Figure 7

- Setup verbatim: "in both the all-at-once and step-by-step approaches, we explicitly require the LLMs to not only conduct failure attributions but also specify the reasons for these attributions within the prompt."
- "We don't include binary search here because it doesn't include reasoning mechanisms in their prompt. We only want binary search to do simple classification task."
- Ablation: "we conduct additional experiments where the reasoning prompt is removed, allowing the LLMs to directly provide the judgment results."
- Result verbatim: "We observed a significant drop in performance after removing the explicit reasoning prompts for failure attribution in both metrics."
- Exact numbers stated in text: "in algorithm-generated multi-agent systems, the agent-level accuracy decreased by 7.4% for the all-at-once method. For the step-by-step method, the step-level performance drops 4.4%."
- Conclusion verbatim: "These results highlight the necessity of incorporating additional reasoning mechanisms in failure attributions."
- Figure 7 caption verbatim: "Ablation of the explicit reasoning prompts in all-at-once and step-by-step. From the result we could observe that the explicit specify reasoning in failure attributing methods could greatly boost their performance."
- Figure 7 panels: (a) Alg.-Generated Agent-Level, (b) Alg.-Generated Step-Level, (c) Hand-Crafted Agent-Level, (d) Hand-Crafted Step-Level, comparing With Reasoning vs Without Reasoning for Once-for-All / All-at-once and Step-by-Step (numeric bar labels in chunk are garbled by extraction and are not quoted here).

## Appendix C. More Details of Who&When — Overview
**Covers:** Appendix C.1, Table 5

Verbatim: "We then provide more details about the Who&When dataset, which comprises 184 failure annotations tasks from both hand-crafted and algorithm-generated agentic systems."

| Row | Algorithm-Generated GAIA | Algorithm-Generated AssistantBench | Hand-Crafted GAIA | Hand-Crafted AssistantBench |
|---|---|---|---|---|
| Total Number | 98 | 28 | 30 | 28 |
| Maximum Agent Number | 4 | 4 | 5 | 4 |
| Minimum Agent Number | 1 | 3 | 1 | 2 |
| Maximum Log Length | 10 | 10 | 130 | 129 |
| Minimum Log Length | 5 | 6 | 5 | 8 |

Table 5 caption verbatim: "Additional details about the Who&When benchmark: We present the total number of tasks for each category, along with the maximum and minimum number of agents and log lengths."
- Text notes Table 5 shows totals plus max/min agents and log lengths, Figure 8 visualizes each instance, and "Note that due to task overlap, some data points may appear sparse in the visualization," plus "We also show an failure task example in Figure 9."

**Covers:** References (Xie, Zhang, Chen, ...) + Appendix A–C.1 (Algorithms, Figure 7 ablation, Table 5 Who&When); C.2 distribution plot data garbled in extraction.
