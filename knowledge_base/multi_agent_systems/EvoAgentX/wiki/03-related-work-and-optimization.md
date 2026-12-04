[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Related Work and Optimization (tain Agent fragment)
**In one sentence:** Prior work moved from reactive topology tweaks to formal search/optimization over prompts and topologies (AutoFlow, GPTSwarm, ScoreFlow, G-Designer, ADAS, FlowReasoner, MaAS), but fragmented toolchains motivate EvoAgentX as an integrated five-layer system that automates generation, execution, evaluation, and evolutionary optimization of agentic workflows.
## Key points
- Dynamic topology work began with reactive modifications to agent sets or communication links, exemplified by tain Agent (Song et al., 2024).
- AutoFlow (Li et al., 2024) and GPTSwarm (Zhuge et al., 2024) formalized multi-agent topology as search/optimization over natural-language programs or computational graphs with reinforcement learning on agent connections.
- ScoreFlow (Wang et al., 2025) and G-Designer (Zhang et al., 2024a) added preference learning and deep generative models to produce task-adaptive communication structures.
- ADAS (Hu et al., 2024), FlowReasoner (Gao et al., 2025), and MaAS (Zhang et al., 2025b) unified prompt and topology optimization, jointly optimizing configurations, prompts, and execution graphs via meta-search, reinforcement learning, or probabilistic supernets.
- EvoAgentX is presented as an integrated open-source platform unifying these techniques end-to-end, with five layers: basic components, agent, workflow, evolving, and evaluation, plus built-in benchmarks and optimizers such as TextGrad, AFlow, and MIPRO.
- The evolving layer splits into three optimizers — agent optimizer (TextGrad/MIPRO), workflow optimizer (SEW/AFlow), and memory optimizer (under active development) — updating prompts/configurations, graph structure W=(V,E), and memory modules from evaluation feedback E.
- Evaluation combines a task-specific evaluator (ground-truth comparison on HotPotQA, MBPP, MATH) and an LLM-based evaluator for qualitative/consistency/dynamic-criteria assessment, formalized as P = T(W, D).
---
## Prior work: from reactive tweaks to joint optimization
**Covers:** chunk 03-tain-agent-song-et-al-2024, related-work fragment (tain Agent through EvoAgentX gap statement)

> "tain Agent (Song et al., 2024) explored dynamic topology adjustments through reactive modifications to agent sets or communication links."

- Significant advancement: multi-agent topology formalized as a search and optimization problem.
- Approaches such as AutoFlow (Li et al., 2024) and GPTSwarm (Zhuge et al., 2024) "defined topological search spaces using natural language programs or computational graphs and applied reinforcement learning to optimize agent connections."
- Building on this, ScoreFlow (Wang et al., 2025) and G-Designer (Zhang et al., 2024a) "introduced preference learning and deep generative models to produce task-adaptive communication structures."
- Recent unification of prompt and topology optimization, as in ADAS (Hu et al., 2024), FlowReasoner (Gao et al., 2025), and MaAS (Zhang et al., 2025b), "which jointly optimize agent configurations, prompts, and execution graphs using meta-search, reinforcement learning, or probabilistic supernets."
- Gap claim (verbatim):
> "Despite these advances, most existing frameworks rely on fragmented toolchains or require manual setup, making them difficult to apply consistently across diverse tasks. EvoAgentX addresses this gap by providing an integrated platform that automates multi-agent workflow generation and unifies optimization techniques in a single end-to-end system."

The chunk also notes EvoAgentX integrates "evolutionary optimization algorithms such as TextGrad (Yuksekgonul et al., 2024), AFlow (Zhang et al., 2024b), and MIPRO (Opsahl-Ong et al., 2024), and built-in benchmarks with standardized evaluation metrics," with "a modular architecture comprising five core layers: the basic components, agent, workflow, evolving, and evaluation layers" (as shown in Figure 1).

## System design overview
**Covers:** §3 System Design + Figure 1 reference in chunk

> "EvoAgentX is an open-source framework designed to automate the generation, execution, evaluation, and evolutionary optimization of agentic workflows. It supports automatic multi-agent workflow generation from high-level task descriptions, seamless integration of evolutionary optimization algo[rithms]"

## Basic Component Layer (§3.1)
**Covers:** §3.1

- Role: "forms the foundation of EvoAgentX, providing essential services that ensure the system's stability, scalability, and extensibility" and "simplifies infrastructure management, supporting high-level agent design and workflow construction."
- Core modules: configuration management, logging, file handling, and storage.
  - Configuration manager validates system parameters from structured files (e.g., YAML or JSON).
  - Logging module tracks system events and performance metrics.
  - File handling manages workflow states and agent checkpoints, ensuring experiment reproducibility.
  - Storage manager supports both persistent and temporary storage, including caching and checkpointing.
- LLM integration: "integrates with a variety of LLMs through frameworks such as OpenRouter and LiteLLM in the basic component layer, enabling seamless integration of LLMs from diverse sources."

## Agent Layer (§3.2)
**Covers:** §3.2, Eq. (1)

- "The agent layer serves as the core functional unit of EvoAgentX, enabling the construction of modular, intelligent entities that integrate reasoning, memory, and action execution capabilities."
- Each agent is "a composition of a LLM, action modules, and memory components, together supporting flexible, context-aware decision-making and tools."
- LLM: "responsible for high-level reasoning, response generation, and context interpretation," specified "through direct instantiation or configuration files and serves as the foundation for all agent operations."
- Actions: "define the operational logic of agents. Each action encapsulates a specific task (e.g., summarization, retrieval, API invocation) and consists of a prompt template, input-output format specifications, and optional tool integrations."
- Formal representation (Eq. 1):
  - `ai = ⟨LLMi, Memi, {Acti^(j)}^M_{j=1}⟩, (1)`
  - where Memi denotes the memory module, and Acti^(j) denotes the set of action components.
- Example pointer only: "An example in A.1 illustrates how to create an agent within EvoAgentX." (code itself is in another chunk, not reproduced here).

## Workflow Layer (§3.3)
**Covers:** §3.3, Eq. (2)

- "supporting the construction, orchestration, and execution of multi-agent workflows in a structured and flexible manner. It provides a formal representation for capturing task dependencies, execution flows, and communication between agents."
- Formal: each workflow is modeled as a directed graph `W = (V, E), (2)` where V is nodes (tasks) and E is directed edges encoding dependencies and data flow.
- Each node v ∈ V corresponds to a WorkFlowNode defining "a specific task, its inputs, outputs, associated agents, and execution status (PENDING, RUNNING, COMPLETED, or FAILED)."
- Nodes can encapsulate "either a set of agents, allowing dynamic selection of optimal actions during execution, or an ActionGraph specifying an explicit sequence of operations."
- Edges (vi, vj) ∈ E "capture task dependencies, execution order, and optional priority weights for scheduling."
- Two supported types:
  - General-purpose workflows (WorkFlowGraph): "flexible framework for explicitly defining complex task graphs, including custom nodes, edges, conditional branches, and parallel execution patterns" with "fine-grained control over data flow and execution logic."
  - Streamlined linear workflows (SequentialWorkFlowGraph): "designed for simplicity, automatically inferring graph connections based on task input-output dependencies and generating nodes, agents, and edges without the need for manual graph specification."
- "This dual design facilitates rapid prototyping while preserving the expressiveness needed to model complex structures." Example pointer: "An example in A.2 illustrates how to create a workflow within EvoAgentX."

## Evolving Layer (§3.4)
**Covers:** §3.4, Eqs. (3)–(5)

- "consists of three core components: agent optimizer, workflow optimizer, and memory optimizer. These optimizers provide a unified mechanism for iteratively refining agent configurations, workflow topologies, and memory management strategies."
- (1) Agent optimizer: "aims to refine agent prompt templates, tool configurations, and action strategies." Formal (Eq. 3): `(Prompti^(t+1), θi^(t+1)) = Oagent(Prompti^(t), θi^(t), E), (3)` where Oagent(·) updates prompts/configurations based on evaluation feedback E. Employs "The TextGrad (Yuksekgonul et al., 2024) and MIPRO (Opsahl-Ong et al., 2024) optimizers," jointly applying "gradient-based prompt tuning, in-context learning, and preference-guided refinement."
- (2) Workflow optimizer: "focuses on improving task decomposition and execution flow by adjusting the structure of the workflow graph W = (V, E)." Formal (Eq. 4): `W^(t+1) = Oworkflow(W^(t), E), (4)`. Employs "The SEW (Liu et al., 2025) and AFlow (Zhang et al., 2024b) optimizers," iteratively "restructuring workflow graphs by reordering nodes, modifying dependencies, and exploring alternative execution strategies guided by the task performance signal and convergence criteria."
- (3) Memory optimizer: "remains under active development. Its objective is to provide structured, persistent memory modules Mi that enable selective retention, dynamic pruning, and priority-based retrieval (Zeng et al., 2024)." Formal (Eq. 5): `Mi^(t+1) = Omemory(Mi^(t), E), (5)`.
- Example pointer: "An example in A.3 demonstrates how to use the optimizer within EvoAgentX."

## Evaluation Layer (§3.5)
**Covers:** §3.5, Eq. (6); Table 1 referenced

- "provides a modular and extensible framework for systematically assessing workflow performance across tasks and benchmarks. It integrates two complementary components: (1) the task-specific evaluator and the LLM-based evaluator."
  - Task-specific evaluator: "computes domain-relevant metrics by comparing workflow outputs against ground truth labels, supporting validation on datasets such as HotPotQA, MBPP, and MATH" (benchmark details in Table 1).
  - LLM-based evaluator: "leverages the reasoning and generation capabilities of large language models to deliver flexible and context-aware evaluations. It supports qualitative assessments, consistency checking, and dynamic criteria that are not easily captured by static metrics."
- Formal (Eq. 6): given workflow W and dataset D, "the evaluation process is defined as P = T(W, D), (6), where T(·) maps workflow executions to aggregated performance metrics P."
- Supports "both WorkFlowGraph and ActionGraph structures, allowing evaluation at various abstraction levels."

## Experiments setup fragment (§4–§4.1, Tables 1–2 as present in chunk)
**Covers:** §4 intro, §4.1 Experimental Settings + Datasets, Tables 1–2 (partial/garbled in chunk)

- Three evaluation strands: "(1) Evolution Algorithms, which optimize agent configurations and workflow topologies to improve performance; (2) Applications, where EvoAgentX is applied to enhance multi-agent systems on real-world benchmarks; and (3) Case Study, demonstrating EvoAgentX's capability to optimize workflows and enhance agent performance through practical examples."
- Experimental Settings: "evaluate EvoAgentX's evolutionary optimization capabilities by applying three integrated algorithms, TextGrad, MIPRO, and AFlow, to iteratively refine agent prompts, tool configurations, and workflow topologies, using metrics such as F1 score for multi-hop reasoning, pass@1 accuracy for code generation, and solve rate for mathematical problem solving."
- Datasets: "HotPotQA for multi-hop question answering requiring compositional reasoning (Yang et al., 2018), MBPP for Python code generation from natural language descriptions (Austin et al., 2021b), and MATH for solving high-school level mathematical problems (Hendrycks et al., 2021)."

Table 1 as printed in chunk (header: "Statistics of different benchmarks. We denote Question Answering and Natural Questions as QA and NQ, respectively."):

| Task | Dataset Name | # Train | # Dev | # Test |
|---|---|---:|---:|---:|
| QA | NQ | 79,168 | 8,757 | 3,610 |
| Multi-Hop QA | HotPotQA | 90,447 | 7,405 | / |
| Math | GSM8K | 7,473 | / | 1,319 |
| Math | MATH | 7,500 | / | 5,000 |
| Code Generation | HumanEval | / | / | 164 |
| Code Generation | MBPP | / | / | 427 |
| Code Generation | LiveCodeBench (v1∼v5) | / | / | 400∼880 |
| Code Execution | LiveCodeBench | / | / | 479 |
| Test Output Prediction | LiveCodeBench | / | / | 442 |

Table 2 as printed in chunk (header: "Performance comparison across different benchmarks. Bold indicates the best performance."; only HotPotQA/MBPP/MATH columns legible):

| Method | HotPotQA (F1%) | MBPP (Pass@1 %) | MATH (Solve %) |
|---|---:|---:|---:|
| Original | 63.58 | 69.00 | 66.00 |
| TextGrad | 71.02 | 71.00 | 76.00 |
| AFlow | 65.09 | 79.00 | 71.00 |
| MIPRO | 69.16 | 68.00 | 72.30 |

Note on source quality: the chunk text is a two-column PDF extraction with interleaved lines and hyphenation artifacts (e.g., "tain Agent" is a truncated name, "Aut-oFlow", "algorithm-sm" typo), but the claims, names, numbers, and equations above are those legible in the chunk; no outside facts were added.
**Covers:** chunk file 03-tain-agent-song-et-al-2024.md (§§ related work through §4.1 plus Tables 1–2 fragment); planned page 03-related-work-and-optimization.md.
