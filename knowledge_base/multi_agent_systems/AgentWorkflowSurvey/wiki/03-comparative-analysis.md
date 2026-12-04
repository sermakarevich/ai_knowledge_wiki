> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Comparative Analysis
**In one sentence:** The chunk compares ~24 agent workflow systems via capability checkmarks and architecture mechanisms, with snapshots of n8n, ReWoo, Agno, ReAct, and AutoGen.
## Key points
- n8n is described as a non-LLM-driven, "no-code agent execution shell" similar to an agent workflow system in process automation, tool integration, and task scheduling.
- ReWoo uses a "reasoning-without-observation" strategy that plans tool calls in advance then executes them collectively, resembling a "planner + executor" pattern with low token cost and low coupling.
- Agno aligns with the ReAct and AutoGen paradigm as a lightweight framework for building multi-modal agents, whose "team mode" enables structured multi-agent collaboration.
- ReAct interleaves natural language reasoning traces with task-specific actions for QA, fact-checking, and decision-making, and forms the foundation for LangChain Agent, AutoGPT (Action Planner), WebGPT, HuggingGPT, DSPy, etc.
- AutoGen's OptiGuide workflow uses a Commander agent coordinating a Writer (code generation and explanation) and a Safeguard (code safety checking), iterating with Python execution until completion or timeout.
- Table 2 contrasts architectures across systems by Agent Roles, Flow (Control/Mixed/Data), Representation (e.g., DAG, Stage-based, Trace), Language, Protocol, and Deployment.
- Capability rows list years from 2019 (n8n) to 2025 (DeepResearch), with Agentverse marked 2023 and symbols √, ◑, ×, ⚪, √*.
---
## Capability comparison rows
**Covers:** Capability and architecture comparison tables across ~24 workflow systems

Verbatim capability rows as present in the chunk (column headers not present in chunk):

- `Agentverse [55]         √        √        √        √       ◑     √           √          √             √               √        2023`
- `Agno [56]            √        √        √        √       ×     √           √          √             √               √        2024`
- `AutoGen [3]           √        √        √        √       ×     √           √          √             ◑               √        2023`
- `CAMEL [57]             √        √        √        √       ×     √           √          √             √               √        2023`
- `ChatDev [58]           √        √        √        √       ×     ×           ◑          √             √               √        2023`
- `Coze [59]            √        √        √        √       √     √          ⚪           √             √               √        2024`
- `CrewAI [60]           √        √        √        ⚪       ×     √           √          √             ◑               √        2024`
- `DeepResearch [61]        √        √       ⚪         √       √     √*          ◑          √             √               ×        2025`
- `Dify [62]            √        √        ×        √       ×     √*         ⚪           √             √               √        2023`
- `DSPy [63]            √        √       ⚪         √       √     √*          √          √             √               √        2023`
- `ERNIE-agent [64]         √        √        √        ⚪       √     √           ×          √             √               √        2024`
- `Flowise [65]          √        √        ×        √       ×     √           ×          √             √               √        2023`
- `LangGraph [66]          √        √        √        √       ×     √           √          √             ◑               √        2023`
- `Magnetic-One [67]        √        √        √        √       √     √           √          √             ◑               √        2024`
- `Meta-GPT [2]           √        √        √        ◑       ×     √*          ×          √             √               √        2023`
- `n8n [68]            √        √        ×        √       √     √           ×          √             √               √        2019`
- `OmAgent [69]           √        √        ×        √       ×     √           √          √            ⚪                √        2024`
- `OpenAI Swarm [70]         √        √        √        ×       ×     √           ×          √             √               √        2024`
- `Phidata [71]          √        √        √        √       ×     √*          ×          √             √               √        2024`
- `Qwen-agent [72]         √        √        √        √       √     √           √          √             √               √        2024`
- `ReAct [14]            √        √        ×        ×       ×     √           ×          √             ×               √        2022`
- `ReWoo [23]            √        √        ×        ×       ×     √           ×          √             ×               √        2024`
- `Semantic Kernel [73]      √        √        ×        √       ×     √*          ×          √             √               √        2023`

## Performance snapshots (E. Performance Snapshots)
The chunk states: "We provide a closer look at the capabilities of several representative agent workflow systems."

- n8n: "an non-LLM-driven agent, exhibits behaviors that are highly similar to those of an agent workflow system in terms of process automation, tool integration, and task scheduling, which is a typical “no-code agent execution shell”."
- ReWoo [23]: "proposes a composable, modular, and low-token-cost approach to reasoning workflows. Instead of fol-lowing the ReAct-style step-by-step tool-feedback prompting, ReWoo adopts a “reasoning-without-observation” strategy—planning the tool calls in advance and then executing them collectively. This resembles a “planner + executor” pattern, with a particular focus on reasoning efficiency and low coupling between components."
- Agno: "closely aligns with the ReAct and AutoGen paradigm and is a lightweight framework for building multi-modal agents. Its “team mode” introduces explicit multi-agent workflow characteristics, enabling structured collaboration among agents."
- Fragment: "toward flexibility and rapid iteration in intelligent agent systems."
- ReAct [14]: "is a prompting framework that interleaves natural language reasoning traces with task-specific actions, enabling LLMs to update plans, handle exceptions, and interact with external environments in a structured loop. It achieves superior performance and interpretability across QA, fact-checking, and decision-making tasks, and forms the foundation for many modern agent workflows." / "It is then widely accepted by systems like LangChain Agent, AutoGPT (Action Planner), WebGPT, HuggingGPT, DSPy, etc."
- AutoGen: "has been used to construct a structured multi-agent workflow for coding-based reasoning tasks, such as interpreting optimization results in OptiGuide. In this system, the user submits a question to a Commander agent, which coordinates two sub-agents: the Writer, responsible for code generation and explanation, and the Safeguard, responsible for checking code safety. The Commander acts as the central controller, executing code (e.g., via Python), relaying results to the Writer for interpretation, and handling exceptions by routing debugging information back when necessary. This back-and-forth process may iterate multiple times until the task is completed or times out [3]."

## Table 2. Comparison of Architectures and Mechanisms Across Agent Workflow Systems
Verbatim rows as present in the chunk:

| System | Agent Roles | Flow | Representation | Language | Protocol | Deployment |
|---|---|---|---|---|---|---|
| AgentUniverse | PEER, DOE | Control | Pattern Factory | python, YAML | ⚪ | Local(mainly) |
| Agentverse | Expert, Decider, etc | Control | Stage-based | python | Self-defined | Local or Specific Environment |
| Agno | Single/Team | Mixed | Trace | python | API-based | Local/Cloud |
| AutoGen | Commander, Worker, Critic | Control | DAG | python | Function Schema | Local |
| CAMEL | Planner, Executor, etc | Control | Modular Graph | YAML-based | MCP | Local/Web |
| ChatDev | CEO/CTO/CPO/Programmer | Control | DAG-like | python | ⚪ | ⚪ |
| Coze | Conversational | Control | Node-based | ⚪ | API-based | Web/Mobile/API Endpoint |
| CrewAI | Planner, CrewMember | Control | Plan Graph | python DSL | Function Schema | Local CLI |
| Deep Research | Searcher, Analyzer, etc | Mixed | Semantic Plan Trace | ⚪ | Internal | OpenAI Only |
| Dify | NA | Control | Prompt chain | JSON | Function Schema | Saas/Local |
| DSPy | Planner, Retriever, etc | Mixed | Modular Graph | python | API-based | Local/Distributed |
| ERNIE-agent | Implicit | Mixed | Flowchart | python | ⚪ | Local CLI |
| Flowise | NA | Data | DAG | JSON | Langchain | Web/Docker/Local |
| LangGraph | By Node | Mixed | DAG | python SDK | Langchain tool protocal | CLI/SDK |
| Magnetic-One | Orchestrator, Coder | Control | DAG | python SDK | AutoGen-Chat based | Local |
| Meta-GPT | PM, Engineer, etc | Control | Class | python | ⚪ | Local CLI |
| n8n | By Node | Control | Flowchart | javascript | Webhook, OAuth, REST API | Cloud/Docker/Local |
| OmAgent | Planner, Retriever, etc | Control | Text Plan | python | ⚪ | Specific System |
| OpenAI Swarm | Worker, Router | Mixed | Encapsulated | python, YAML | NA | Local |
| Phidata | Team | Control | DAG-like | python DSL | ⚪ | Web/Local |
| Qwen-agent | Self-defined | Control | Code | python | MCP | Local/Cloud |
| ReAct | NA | ⚪ | Step List | ⚪ | NA | NA |
| ReWoo | NA | Mixed | Script | python | Self-defined | Local |
| Semantic Kernel | Implicit | ⚪ | DAG | python, YAML | Function Schema | Local/Cloud/Saas |

**Covers:** Capability and architecture comparison tables across ~24 workflow systems
