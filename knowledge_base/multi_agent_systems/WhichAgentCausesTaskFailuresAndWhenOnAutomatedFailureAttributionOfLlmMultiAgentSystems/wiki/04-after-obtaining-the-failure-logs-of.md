[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Failure Logs, Human Annotation Cost, and Automated Attribution Setup
**In one sentence:** After collecting failure logs, three experts annotate the decisive error agent and step at high time cost with 15–30% uncertainty, motivating three LLM attribution methods (all-at-once, step-by-step, binary search) tested with and without ground truth where all-at-once leads on agent-level accuracy.
## Key points
- Three human experts in AI agents (anonymized as 0dmfogp3, 8n3d0wmg, and 204nd84n) perform multiple rounds of annotation using a standardized guideline in Appendix F.
- Round I distributes the failure logs from all agentic systems for each query equally among the three experts, each annotating the single erroneous agent primarily responsible, the specific error step, and a third element per guideline.
- Annotation is very time-consuming: the three annotators spent 30.9, 30.2, and 23.2 human hours respectively (Figure 2(a)), requiring parsing complex logs, following each agent's logic, and checking evidence such as browser history and visited websites.
- Attribution is often ambiguous because several agents make mistakes and annotators must select the most severe one that directly causes failure; uncertain-annotation percentages range from 15% to 30% across annotators (Figure 2(b)), with residual disagreement before discussion (Figure 2(c)).
- To reduce human effort, the authors propose automated failure attribution with LLMs via three methods: (1) all-at-once, (2) step-by-step, and (3) binary search, usable independently or in combination.
- Experiments use two scenarios — With Ground Truth (development-set debugging) and Without Ground Truth (log-only self-reflection) — and report average accuracy across both unless otherwise specified.
- Primary model is GPT-4o, plus open-source Llama and Qwen series, closed-source GPT series, and reasoning models OpenAI o1 and DeepSeek R1 (results in Appendix 4.8).
- On the Who&When dataset with GPT-4o (Table 1), all-at-once leads agent-level accuracy: 19.13% and 20.69% higher than step-by-step with ground truth, and 25.1% and 20.69% higher without ground truth, while binary search falls between the other two.
---
## Annotation procedure
**Covers:** Failure-log collection and annotation procedure after obtaining logs

After obtaining failure logs of various agentic systems, the authors introduce an annotation procedure to identify the decisive error agent ("decisive error failure") and decisive error step. Multiple rounds of annotation are performed by the three experts above.

> "Round I: In the first round, we distribute the failure logs from all agentic systems for each query equally among three experts."

Each expert annotates three elements: the single erroneous agent primarily responsible for the task failure, the specific step at which the error occurred, and the third element specified by the guideline (truncated in chunk).

## Why annotation is hard and costly

> "Annotating the decisive error agent and identifying the specific step of the error is challenging for both non-expert people and domain experts."

Annotators must parse complex logs, follow each agent's problem-solving logic, and judge whether each action is correct or misleads the whole process. Example given: if an agent uses a web browser to gather essential information, annotators must check browser history, visit each website, and decide whether failure is due to unavailable website information or the agent's retrieval failure.

Time cost (Figure 2(a)):

| Annotator | Hours |
|---|---|
| 0dmfogp3 / annotator 1 | 30.9 |
| 8n3d0wmg / annotator 2 | 30.2 |
| 204nd84n / annotator 3 | 23.2 |

Additional difficulty: in many instances several agents err, so annotators must identify all mistakes and select the most severe one as formulated in Section 2; severity can be subtle and subjective. Uncertain percentages range 15%–30% (Figure 2(b)), and voting on each other's uncertain data still shows disagreement before discussion to reach agreement (Figure 2(c)).

## Can LLMs help identify when and which agent causes failures?

Section 4 setup, verbatim framing:

> "As revealed in Section 3.3, detecting the failure-responsible agent and corresponding failure step in agentic system are often subtle, requiring significant human effort."
> "Can LLMs help identify when and which agent causes task failures in multi-agent systems?"

Goal is automated failure attribution where LLMs detect errors and provide signal for humans to perform essential improvement.

## Three judgement methods (Section 4.1)

- (1) All-at-once: LLM is given a query and the complete failure log, and must identify the failure-responsible agent and the specific decisive-error step.
- (2) Step-by-step: LLM is given a query and the log presented step-by-step; at each step it decides whether a mistake occurred. On first detected mistake the process terminates and returns the responsible agent name plus current step number; otherwise it continues to the final step.
- (3) Binary search: intermediate receptive field. Starting with the query and full log, the LLM decides whether the mistake is in the upper or lower half of the logs, then is given the selected half and repeats iteratively until a single step is identified.

Three algorithms and prompts are detailed in Appendix A and Appendix G. Extensive experiments show each method has distinct advantages and limitations and they can be applied independently or in combination.

## Settings (Section 4.2)

| Setting | Description in chunk |
|---|---|
| (1) With Ground Truth | Final query ground truth available to LLMs; simulates typical development-cycle debugging on a development dataset. |
| (2) Without Ground Truth | Final ground truth unavailable; LLMs attribute failure from running logs only; viewed as self-reflection (Huang et al., 2023; Shinn et al., 2024) for improving multi-agent systems. |

Models: GPT-4o primary unless otherwise specified; Llama and Qwen series (open-source), GPT series (closed-source) for consistency; OpenAI o1 and DeepSeek R1 reasoning models evaluated in Appendix 4.8.

## Overall performance start (Section 4.3, Table 1)

Experiments compare the three methods on the Who&When dataset with GPT-4o, reported in Table 1, split by With / Without Ground Truth and by Algorithm Generated vs Hand Crafted system types.

| Method | Agent-Level (With: Algo / Hand) | Step-Level (With: Algo / Hand) | Agent-Level (Without: Algo / Hand) | Step-Level (Without: Algo / Hand) |
|---|---|---|---|---|
| Random | 29.10 / 12.00 | 19.06 / 4.16 | 29.10 / 12.00 | 19.06 / 4.16 |
| All-at-Once | 54.33 / 55.17 | 12.50 / 5.26 | 51.12 / 53.44 | 13.53 / 3.51 |
| Step-by-Step | 35.20 / 34.48 | 25.51 / 7.02 | 26.02 / 32.75 | 15.31 / 8.77 |
| Binary Search | 44.13 / 51.72 | 23.98 / 6.90 | 30.11 / 36.21 | 16.59 / 6.90 |

Table caption in chunk:

> "Performance of the three failure attribution methods on the Who&When dataset with and without labels, evaluated on the GPT-4o model. For agent-level accuracy, all-at-once outperforms binary search, which in turn surpasses step-by-step. Conversely, for step-level accuracy, step-by-step achieves the best performance, followed by binary search and then all-at-once."

Agent-level finding in text:

> "Agent-Level Accuracy Relies on Large Receptive Field."

All-at-once agent-level accuracy is stated as 19.13% and 20.69% higher than step-by-step when judging with ground truth, and 25.1% and 20.69% higher when judging without ground truth, respectively; binary search falls between the two approaches.

**Covers:** Failure-log collection and annotation procedure after obtaining logs (chunk 04-after-obtaining-the-failure-logs-of; Sections 3.3–4.3 through Table 1 agent-level lead)
