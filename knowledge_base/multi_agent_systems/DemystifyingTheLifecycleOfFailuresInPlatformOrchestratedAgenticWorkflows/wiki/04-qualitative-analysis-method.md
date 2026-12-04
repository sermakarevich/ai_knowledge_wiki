[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Qualitative Analysis Method
**In one sentence:** The study conducts detailed qualitative analysis of failures, develops automated failure attribution and repair evaluated by repair success rate and cost, and grounds this in explicit failure definitions, decisive-action root localization, and the 307-log AgentFail dataset to guide more reliable platform workflows.
## Key points
- The stated goal is to conduct detailed qualitative analysis, develop an automated technique for repair, and evaluate different failure types by repair success rate and cost.
- Analysis also examines failure occurrence patterns, root causes, and repair difficulty across root-cause types and agent nodes to clarify failure mechanisms.
- Platform workflows use a node-based paradigm with six node types: Start and Termination; LLM and Agent; Knowledge; Logic and Control; Code and Template; Tool and Integration Nodes (e.g., Dify, Coze, n8n).
- Any system execution interrupt is directly regarded as a failure; concluded executions are judged by Ground Truth Comparison for deterministic tasks or Multi-LLM Judge for non-deterministic tasks.
- Ground Truth Comparison marks one execution successful if output passes test-based verification (e.g., functional correctness in code execution) or exactly matches the reference solution.
- Multi-LLM Judge uses multiple independent LLMs as evaluators with consensus voting, marking output correct only if a majority of judges agree it satisfied task requirements.
- Root location is defined by decisiveness: replacing a wrong action with a correct one while keeping previous steps unchanged flips failure to success, with earliest-in-time selection when multiple decisive actions exist.
- AgentFail contains 307 failure logs from ten platform-orchestrated workflows (five each from Dify and Coze) drawn from 1,387 test cases (293 run + 14 community), each instance bundling query, failure log, workflow/configuration, and annotations.
---
## Background: Agentic AI Development Platform
Modern agentic AI development platforms (e.g., Dify, Coze, n8n) expose workflow construction "through a node-based paradigm, where each node corresponds to a functional unit." Users define complex multi-agent systems combining reasoning, control, and external interactions by connecting nodes.
Node types summarized in the chunk:
1. Start and Termination Nodes
2. LLM and Agent Nodes
3. Knowledge Nodes
4. Logic and Control Nodes
5. Code and Template Nodes
6. Tool and Integration Nodes
These extend capability "beyond built-in components, enabling workflows to interact with external services, databases, or custom tools." Start and Termination nodes are excluded from further analysis in Sec. 4.1 because "they serve as the entry and exit markers of the workflow and do not directly contribute to execution failures."
## Failure Definition
Since the work collects failure trajectories, it must determine whether execution deviated from expected behavior:
> "the execution of system interrupts is directly regarded as a failure."
For concluded executions, two strategies are used:
### Ground Truth Comparison
> "For tasks with deterministic ground truth or validation mechanism (e.g., code generation), we directly compare the outputs against the provided ground truth. One execution is considered successful if the output either passes test-based verification (e.g., functional correctness in code execution) or exactly matches the reference solution."
### Multi-LLM Judge
> "For tasks lacking deterministic ground truth (e.g., task planning, deep research), we adopt LLM-as-a-judge [11] technique. Specifically, we use multiple independent LLMs as evaluators, each tasked with assessing whether the system output satisfied the task requirements. Then, a consensus voting strategy is applied, where an output was marked as correct if a majority of LLM judges agreed on its validity."
### Root location identification
> "To identify the root location of failure where the failure originates, we consider node actions that could be decisive: if replacing a wrong action with a correct one (while keeping previous steps unchanged) changes the trace from failure to success, we regard this action as decisive."
When multiple such actions exist, the chunk follows "an earliest-in-time principle and select[s] the first decisive action as the failure root," then analyzes underlying root causes from that location.
## The AgentFail Dataset
Data are collected "from two popular agentic AI development platforms, Dify and Coze, which provide the capabilities of visual workflow composition and tool integration." The dataset "AgentFail contains 307 failure logs from ten platform-orchestrated agentic workflows in total, with five from each platform."
Each instance includes four elements:
1. Query — "a query obtained from the real test case"
2. Failure log — "the full conversational trace of a system failing to complete the task"
3. Workflow and configuration — "including the node orchestration structure and the information of each node, like agent's name, agent's prompt, code, tool configuration"
4. Annotations — "the root location of failure, the root cause taxonomy labels, further explanation about why the failure took place and the corresponding repair strategy"
Table 1 (Dataset Information; test-data naming format Hand-crafted-Platform Name-Task Name; failure logs from run or community):
| Platform | Task | Structure | Test Data Source | Test Data size | Failure Log (Run + Community) |
|---|---|---|---|---|---|
| Dify | Code Generation | Looping | HumanEval [3] | 163 | 23 (21+2) |
| Dify | Program Repair | Looping | SWE-bench [14] | 100 | 62 (62+0) |
| Dify | Product QA Assistant | Branching | Hand-crafted-Dify-QA | 100 | 18 (17+1) |
| Dify | Travel Assistant | Parallel | TravelPlanner [31] | 180 | 32 (31+1) |
| Dify | Deep Research | Hybrid | ninja-x-deepreasearch [21] | 182 | 27 (26+1) |
| Coze | Product QA Assistant | Hybrid | Hand-crafted-Coze-QA | 100 | 37 (34+3) |
| Coze | Travel Assistant | Parallel | TravelPlanner | 180 | 31 (28+3) |
| Coze | Market Research Assistant | Serial | Hand-crafted-Dify-Market | 100 | 30 (29+1) |
| Coze | Deep Research | Serial | ninja-x-deepreasearch | 182 | 27 (25+2) |
| Coze | Industry Analysis | Parallel | Hand-crafted-Dify-Industry | 100 | 20 (20+0) |
| Sum | | | | 1,387 | 307 (293+14) |
Note: "For test data sources with a large scale, we randomly select a subset of 100 samples to form the test set."
**Covers:** qualitative analysis method and automated analysis development (Background platform nodes; Failure Definition; AgentFail Dataset Table 1)
