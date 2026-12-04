[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# GPTSwarm: Language Agents as Optimizable Graphs
**In one sentence:** GPTSwarm unifies disparate LLM prompt-engineering and multi-agent approaches by representing language agents as computational graphs that can be recursively combined into composite swarm graphs and automatically improved via node-level prompt refinement and edge-level orchestration optimization.
## Key points
- Unifies human-designed prompt-engineering techniques for LLM problem solvers by describing LLM-based agents as computational graphs.
- Defines nodes as operations that process multimodal data or query LLMs (e.g., LLM inference or tool use), and edges as the information flow between operations.
- Defines an agent as a graph of nodes and a swarm as a composite graph where each subgraph represents a collaborative agent.
- Models collaboration and communication as information flow between graphs, and orchestration as edge connections in the composite graph.
- Introduces two novel automatic graph optimizers: (1) node optimization refining node-level LLM prompts and (2) edge optimization changing graph connectivity.
- Claims experiments demonstrate the framework can be used to efficiently develop, integrate, and automatically improve various LLM agents.
- States graph connectivity (adjacency matrices) between agents can self-improve online as a task is being solved or its solution is transferred to another task.
---
## Abstract
**Covers:** Abstract (arXiv:2402.16823v3 [cs.AI] 22 Aug 2024)

- Authors: Mingchen Zhuge *¹, Wenyi Wang *¹, Louis Kirsch ², Francesco Faccio ¹², Dmitrii Khizbullin ¹, Jürgen Schmidhuber ¹² (¹ AI Initiative, KAUST; ² The Swiss AI Lab IDSIA, USI, SUPSI).
- Venue: Proceedings of the 41st International Conference on Machine Learning, Vienna, Austria. PMLR 235, 2024.
- Site: https://gptswarm.org
- Verbatim claim: "We unify these approaches by describing LLM-based agents as computational graphs. The nodes implement functions to process multimodal data or query LLMs, and the edges describe the information flow between operations."
- Verbatim claim: "Graphs can be recursively combined into larger composite graphs representing hierarchies of inter-agent collaboration (where edges connect operations of different agents)."
- Verbatim claim: "Our novel automatic graph optimizers (1) refine node-level LLM prompts (node optimization) and (2) improve agent orchestration by changing graph connectivity (edge optimization)."
- Verbatim claim: "Experiments demonstrate that our framework can be used to efficiently develop, integrate, and automatically improve various LLM agents."

## 1. Introduction
**Covers:** Section 1. Introduction

- Motivates the work by rising interest in LLM-powered autonomous problem solvers or agents, while much work remains to incorporate them into a cohesive society and improve their structure automatically.
- Surveys prior structure: zero-shot/few-shot prompting, chain of thought (COT), ReAct, tree of thought (TOT), Reflexion, Graph of Thought (GOT), single-agent applications (Auto-GPT, BabyAGI, LangChain, Llama-index), and multi-agent frameworks where LLMs take different roles and communicate in natural language.
- Argues multi-agent specialization often outperforms single agents but leads to increasingly different and disparate code bases requiring human engineering for prompting schemes and workflows.
- Inspired by "society of mind" (SOM) (Minsky, 1988; Zhuge et al., 2023), describes language-agent systems through graph representations where each node has a specific function and edges define processing topology mirroring prior prompting schemes.
- Verbatim definition: "A swarm is defined as a composite graph, where each subgraph represents a collaborative agent. This creates a deeper hierarchy of intelligence."
- States approaches such as COT, TOT, and Self-Consistency can be represented by these graphs.
- States the representation lends itself to optimization via prompting and evolutionary or reinforcement-learning techniques so agents can improve communication (or orchestration) patterns.

## Figure 1. Main Features
**Covers:** Figure 1 caption and labels

- Main features listed as: "1 Operation = Node", "2 Agent = Graph of Nodes", "3 Swarm = Composite Graph", "A Collaboration and Communication = Information Flow between Graphs", "B Orchestration = Edge Connections in the Composite Graph", "C Optimization = Optimization of Nodes or Edges".
- Verbatim caption: "GPTSwarm is a framework that represents agents as graphs. In this framework, each node represents an operation (e.g., LLM inference or tool use). An agent is a graph composed of these nodes. An edge between two agent graphs characterizes a communication channel; each agent collaborates with others through different channels. When connected, multiple agents form a composite graph with a certain orchestration topology. This graph representation lends itself to optimization of nodes and edges via prompting and evolutionary or reinforcement learning techniques."
- Example labels visible in figure: Query, TOT, Search, Answer, TOT, COT, A, B, C, 1, 2, 3.

## 2. GPTSwarm (opening)
**Covers:** Section 2 opening through start of 2.1 Language Agents as Graphs

- Verbatim transition: "orchestration) patterns. The graph connectivity (adjacency matrices) between agents can self-improve online as a task is being solved or its solution is transferred to another task."
- Section 2 begins: "2. GPTSwarm" followed by "2.1. Language Agents as Graphs" (body beyond this point belongs to the next chunk).
