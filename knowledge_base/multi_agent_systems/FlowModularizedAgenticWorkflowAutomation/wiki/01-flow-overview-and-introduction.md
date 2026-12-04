> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Flow: Overview and Introduction
**In one sentence:** Flow defines multi-agent workflows as activity-on-vertex (AOV) graphs and improves efficiency and error tolerance through modular design (high parallelism, low dependency complexity) plus continuous dynamic refinement based on historical performance and previous AOVs.
## Key points
- Workflows are defined as an activity-on-vertex (AOV) graph — a directed acyclic graph (DAG) where each subtask is a node with status and logs and directed edges capture dependencies.
- Initial workflow selection generates multiple candidate AOV graphs and selects the one with the highest parallelism and lowest dependency complexity.
- During execution the framework continuously checks and refines the workflow, updating subtask allocations and agent roles based on ongoing performance data and the current workflow, especially when a subtask fails.
- Updates are localized because high modularity means minimal dependency complexity, so updating one subtask/module does not necessarily affect others.
- Dynamic updates reuse the initial-selection rule: generate multiple AOV graphs and select the one with highest parallelism and lowest dependency complexity.
- Modularity is defined as decomposing a complex task into smaller, interchangeable subtask modules that can execute concurrently without bottlenecks, improving efficiency and ease of dynamic updating.
- Baselines compared are MetaGPT (SOPs with predefined sequential roles: product manager, project manager, engineer), CAMEL (two pre-defined agents interacting sequentially), and AutoGen (auto-created agent list executed sequentially); Flow instead executes subtasks in parallel.
---
## Abstract
**Covers:** p. 1, Abstract (arXiv:2501.07834v2 [cs.AI] 23 Feb 2025)

> "Multi-agent frameworks powered by large language models (LLMs) have demonstrated great success in automated planning and task execution. However, the effective adjustment of agentic workflows during execution has not been well studied."

Claims:

- Effective workflow adjustment is crucial because the initial plan must adjust to unforeseen challenges and changing conditions in real time.
- Flow allows "continuous workflow refinement by LLM agents through dynamic subtask allocation adjustment based on historical performance and previous AOVs."
- Design emphasizes "modularity in workflow design based on evaluating parallelism and dependency complexity."
- Reported outcome: "efficient concurrent execution of subtasks, effective goal achievement, and enhanced error tolerance."
- Code stated as available at: `https://github.com/tmllab/2025_ICLR_FLOW`.

Authors/affiliations in chunk: Boye Niu (1), Yiliao Song (2), Kai Lian (1), Yifan Shen (3), Yu Yao (1), Kun Zhang (3,4), Tongliang Liu (1†); 1 University of Sydney; 2 University of Adelaide; 3 Mohamed bin Zayed University of Artificial Intelligence; 4 Carnegie Mellon University. Correspondence to Tongliang Liu (tongliang.liu@sydney.edu.au).

## 1 Introduction — background and gap
**Covers:** p. 2, Section 1, paras 1–2

- LLMs underpin applications "from conversational agents [28] and content creation tools [27] to advanced analytics and decision-making systems [17, 23]."
- Multi-agent advance: "multiple LLM-based agents collaborate to address complex tasks, leveraging their collective reasoning and planning abilities."
- Existing frameworks characterized in chunk:
  - MetaGPT [8]: programming tasks via Standardized Operating Procedures (SOPs) [25, 6, 3]; predefined roles (product manager, project manager, engineer); strict sequential workflow.
  - CAMEL [10]: varied task types; requires users to pre-define two agents; sequential interaction with specific responsibilities.
  - AutoGen [26]: diverse tasks; can automatically create an agent list with different roles based on subtask requirements; agents execute sequentially in list order.
- Goal stated verbatim: "our work aims to further improve existing general-purpose multi-agent frameworks by enabling dynamically updating workflows during task execution and encouraging modularity in workflows when planning the workflows."

## 1 Introduction — dynamic updating and modularity
**Covers:** p. 2, Section 1, paras 3–4

- Dynamic updating: "agents to adjust subtask allocations and agent roles in real-time based on ongoing performance feedback and changing conditions."
- Example given: "if an agent encounters a roadblock in data preprocessing, the system can reassign this subtask to another agent or introduce a new subtask to resolve the issue."
- Modularity definition: "dividing a system into separate, independently operating modules, each responsible for specific functionalities [2]"; here "decomposition of a complex task into smaller, interchangeable subtask modules."
- Mechanism claims:
  - "A highly modularized workflow enables subtasks to execute concurrently, without bottlenecks from other parts of the workflow."
  - "When workflows are highly modularized, the dependency complexity between subtasks is minimal. Therefore, updating one subtask does not affect others, allowing for small workflow adjustments."
  - High-modularity example: "if an agent responsible for data preprocessing encounters an unexpected obstacle, a system of high modularity can adapt by introducing only one subtask with minimal impact on the rest of the workflow."

## Framework sketch and Figure 1 comparison
**Covers:** pp. 2–3, Figure 1 caption + bridging text

- Mechanism: "formulating the entire workflow as an Activity-on-Vertex (AOV) graph, which is a directed acyclic graph (DAG) where each subtask is represented as a node with its status and generated logs, while the directed edges capture dependencies."
- Selection rule: "generate multiple candidate AOV graphs for the task. These candidates are then evaluated based on their degree of parallelism and the complexity of their dependencies. The AOV graph with the highest parallelism and lowest dependency complexity is selected."
- Runtime loop: "continuously checks and refines the workflow, updating it when a subtask fails (see Fig. 2: Check & Refine)"; "updates subtask allocations and agent roles based on ongoing performance data and current workflow"; localized adjustments "(see Fig. 2: Update)."
- Figure 1 caption verbatim: "Comparative evaluations among four frameworks—AutoGen, CAMEL, MetaGPT, and Flow (ours)—across two tasks, present notable differences in performance."
  - Left task: "AutoGen, CAMEL, and MetaGPT only managed to produce basic designs lacking in completeness while Flow excelled by creating a fully developed and well-structured website."
  - Right task: "Flow demonstrated superior capability by successfully generating a working game with a clear and intuitive interface, while the other frameworks struggled to deliver fully functional code."

## Key contributions (verbatim list)
**Covers:** p. 3, contribution list

> "Our key contributions are as follows: 1) We introduce and encourage modularity in multi-agent workflows, emphasizing the design of workflows with high parallelism and low dependency complexity. This modular design enhances efficiency, robustness, and scalability by enabling concurrent subtask execution and minimizing bottlenecks caused by complex interdependence. 2) We propose a practical multi-agent framework that supports highly flexible updates to the workflow during runtime. Our method enables local updates to the entire workflow based on global information, allowing agents to efficiently adapt to unexpected challenges while maintaining system coherence and consistency. 3) Through comprehensive experiments, we demonstrate significant improvements in both the adaptability and efficiency of our multi-agent framework compared to existing approaches."

## 2 Related Work (fragment present in chunk)
**Covers:** p. 3, Section 2 (partial, cut off at AFlow sentence)

- LLM-based task decision-making: ReAct [27] "iteratively generate thoughts and actions based on current observations until task completion"; Reflexion [18] adds self-reflection where "the agent evaluates and adjusts its reasoning during execution"; ADAPT [15] "introduces recursive task decomposition."
- Stated limitation: "these approaches often overlook dynamic task reallocation, particularly in multi-agent settings, which is where our work extends the current research."
- Multi-agent frameworks fragment: "DyLAN [12] and MACNET [16] utilize static graphs to represent workflows"; "GPTSwarm [32] enhances agent interactions but maintains a fixed agent topology"; "DataInterpreter [7] updates workflows primarily in response to execution failures in subtasks, adjusting subsequent tasks while leaving completed tasks unchanged"; "AFlow [29] introduces a dynamic workflow generation framework based on Monte Carlo Tree Search, enabling adaptive adjustments through iterative code modification."
- Chunk ends mid-sentence: "This highlights the need for dynamic workflow updates."

**Covers:** Paper header + Abstract + Section 1 (pp. 1–3) + Section 2 fragment (p. 3, Related Work start through AFlow sentence); Figure 1 caption; no method details, experiments, or full references in this chunk.
