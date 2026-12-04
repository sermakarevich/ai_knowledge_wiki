> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Agent, Workflow, MAS and Framework
**In one sentence:** Agents are LLM systems that dynamically direct their own processes and tool usage with autonomy, interactivity and adaptability, evolving from single agents to collaborative multi-agent systems orchestrated by workflows within a three-layer framework of UI/UX, workflow management and agent collaboration.
## Key points
- An agent qualifies as an agent rather than a static LLM wrapper only once autonomy, interactivity and adaptability are validated.
- An agent has two parts: the brain (usually an LLM) for reasoning, planning and reflection, and the body (built-in capabilities such as memory plus external tools) for completing actions.
- A workflow is a system for managing repetitive ordered tasks (asking the user for information, invoking tools, responding), commonly represented as a directed graph where nodes are decision points and edges are temporal or dependency relations.
- Multi-agent systems evolve from single-agent execution to collaborative interaction and ultimately to orchestrated workflows, needed because complex problems require extensive collaboration and collective intelligence.
- Workflow evolution has four stages: Business Process Management, Data-driven Science and Research Workflow, Agent Workflow, and Autonomous Pervasive; the target is auto-pervasive agents that continuously act, reason and adapt with only general prompts.
- The typical agent workflow architecture has 3 layers: UI/UX for intuitive user interaction, Workflow Management coordinating execution between the other two layers, and Agent Collaboration enabling multiple agents to cooperate, communicate and delegate subtasks.
- Workflow management covers 5 modes (Chain, Parallelization, Routing, Orchestrator–Workers, Evaluator–Optimizer), 2 execution types (static fixed-order vs dynamic adaptive), and a 5-step planning chain of perception, reasoning, decision making, action execution, and feedback and learning.
- LangChain illustrates the framework with modules for Model, Prompt Template, Memory (short- and long-term), Chains (e.g. LLMChain combining Prompt Template, Model and Guardrails), and tools via OpenAI-functions-format / JSON output, running a ReAct think-and-act loop later extended into LangChain Expression Language and LangGraph.
---
## Agent
> "Agents are systems where LLMs dynamically direct their own processes and tool usage, maintaining control over how they accomplish tasks [4]."

**Covers:** Agent definition

Core features are autonomy, interactivity and adaptability. Quote: "A system can reasonably be regarded as an agent rather than a static LLM wrapper once we validate these features."

## Workflow
> "A workflow is a system for managing repetitive processes and tasks which occur in a particular order [4]."

**Covers:** Workflow definition

- Operations include asking the user for information, invoking tools, and responding to the user, represented as a series of nodes or stages.
- Common representation: directed graph; nodes represent distinct decision points, directed edges represent temporal or dependency relationships between nodes.
- Language model operates within an existing workflow by following a predefined process to accomplish tasks.

## Components of an agent
**Covers:** B. Component of Agent

| Part | Function |
|---|---|
| Brain (AI model, usually LLM) | Reasoning, planning and reflection |
| Body | Built-in capabilities (e.g. memory) and external tools used to complete actions |

## Multi-agent system (MAS)
**Covers:** C. Multi-agent System (MAS)

- MAS evolve from single-agent execution to collaborative interaction and ultimately to orchestrated workflows.
- A single agent has simple attributes that can solve a particular inference task; complex problems require extensive collaboration and collective intelligence.

## Evolution of workflow
**Covers:** Four stages of workflow evolution

1. Business Process Management
2. Data-driven Science and Research Workflow
3. Agent Workflow
4. Autonomous Pervasive

- Traditional non-AI framework is pre-defined with hard-coded rules, hints and tool chains, supported by manually designed scripts and particular tool orchestration, including business-centric automation and research prototypes for cognition.
- Agent workflow is defined as several agents following the order to make a sequence of decisions, using available tools through interaction with the environment; workflows guide agents to follow an effective and reliable procedure, with more complicated workflows needed for more complicated tasks.
- Target: "to build agents that are truly autonomous—not following any pre-set instructions but only general prompts, just like 'aware' of its own process. We call it auto-pervasive agents that continuously act, reason, and adapt within real-world environments."

## Framework of agent workflows — multi-layer architecture
**Covers:** III. Framework, A. Multi-layer Architecture

The typical architecture includes 3 layers:

| Layer | Role |
|---|---|
| 1) UI/UX | Interface layer for users to interact with agents intuitively |
| 2) Workflow Management | Coordinates execution of tasks through structured processes, interacts with two other layers |
| 3) Agent Collaboration | Enables multiple agents [7] to cooperate, communicate, and delegate subtasks to achieve complex goals collectively |

## Roles of agents
**Covers:** B. Roles of Agent

Multi-agent workflows assume diverse roles based on system needs and coordination strategies:

| Role | Responsibility |
|---|---|
| Planner | Decomposing tasks and assigning responsibilities (e.g. Commander in AutoGen2 [8]) |
| Executor | Carrying out specific subtasks or tool calls (e.g. Coder) |
| Parser / interpreter | Interprets external data (e.g. input queries, file formats, code) |
| Critic / Reviewer | Evaluates results or provides feedback |
| Memory Manager, Communicator, etc. | As listed |

Example: in simulating a school, roles would include teachers, students, and the principal.

## Specification
**Covers:** C. Specification

Motivation: AI agents from different vendors adopt disparate architectures, interface standards, communication protocols and data formats, making interoperation difficult. Open questions:

- a. In which form can we represent workflows precisely?
- b. How to control the behavior of LLMs effectively?

### 1) Language
- Prompt: natural language instead of formal languages — highly flexible and human-readable, but less standardized and harder to validate.
- Modeling workflow: traditional formal languages BPML (Business Process Modeling Language), XPDL (XML Process Definition Language), BPEL4WS (Business Process Execution Language for Web Services) [9][10] define task nodes, state transitions and interface specifications; Swift [74], VDL [75] use functional-flavored scripting for large-scale scientific workflows.
- Programming: python, etc.
- Declarative configuration: YAML, JSON, etc.

### 2) Tool
Tool-backed agents execute external tools via code execution or function execution [3]. Examples:

- Retrieval: vector search engines, web searcher
- Computation and reasoning: calculators, code interpreters
- Knowledge and query: databases, Q&A systems, APIs and function-calling interfaces like OpenAI function calling, toolbox interface (e.g. AutoGPT ToolManager) [11]
- Effect: enables LLMs to access real-time knowledge and perform specialized operations [12]

### 3) Protocol
- General-purpose service protocols: REST/HTTP used in most agent tool calls and API wrapping; WebSocket, etc. for real-time bidirectional communication; based on function-calling.
- Agent-native protocols:
  - Model Context Protocol (MCP): open protocol enabling seamless integration between LLM applications and external data sources and tools [28].
  - Agent Network Protocol (ANP): open-source protocol for agent communication aiming to become the HTTP of the agentic web era; vision is to define how agents connect, building an open, secure and efficient collaboration network for billions of intelligent agents.

### 4) Interactive pattern
How agents perceive environmental information to acquire knowledge and experience:

- a. Interacting with environment: components environment, sensor, executor and effector, following observation, action and feedback.
- b. Interacting with other human users: mainly through dialogues, following "human-in-loop".
- c. Interacting with self or other agents: in scope of reflection and MAS.

## Workflow management
**Covers:** D. Workflow Management

> "Workflow Management System is a system that defines, creates and manages the execution of workflows through the use of software, running on one or more workflow engines, which is able to interpret the process definition, interact with workflow participants and, where required, invoke the use of tools and applications [10]."

### 1) Workflow Mode
| Mode | Mechanism |
|---|---|
| a. Chain Workflow | Decompose general task into sequence of steps, each depending on previous output |
| b. Parallelization Workflow | Execute multiple independent tasks or datasets simultaneously |
| c. Routing Workflow | Dispatch tasks to specialized processors based on input type/characteristics |
| d. Orchestrator–Workers | Central LLM orchestrator decomposes complex tasks and delegates subtasks to specialized workers |
| e. Evaluator–Optimizer | One LLM generates responses while another evaluates quality and provides feedback for refinement; supports self-improvement and iterative optimization [13] |

### 2) Workflow Execution
- Defines how workflow is triggered, scheduled and terminated; fixed procedural order = static workflow, adaptive change based on agent decisions = dynamic workflow.
- Popular structure: driven by execution engine following a looped pattern [1][14][74].
- Execution units: Agent-as-a-Node (each workflow node is an autonomous agent for a task); Agent-as-a-Planner (single or few central agents dynamically plan workflow path and assign execution to sub-modules).
- Related to task coordination, scheduling, tool use.

### 3) Problem Solving
Holistic execution behavior — planning, acting, interacting and adapting toward a goal, permeating every workflow stage. Representative works: ReAct (planning, tool use), Tree-of-Thought (planning, memory, exploration) [15]; applications include software development and beyond.

Planning–acting–reflecting chain:

- Reasoning: decompose complex questions into sequential intermediate subtasks guiding subsequent steps; heavily relies on Chain-of-Thought (CoT) for multi-hop QA and fact verification; representative approach Reasoning via Planning (RAP) [16]; LLMs as virtual domain experts (e.g. extracting causal orderings for causal inference [17]).
- Action: at a given time decided by all past actions and observations plus guide G; SayCan predicts actions filtered through affordance model [18]; Inner Monologue adds self-feedback [19]; typical scenario is coding where generated code may contain errors.
- Reflection: handles upstream failures, new information, environmental changes when planning/acting in complex environments.
- Memory plays significant role in retrieval and storage.

### 4) Planning: Agent Workflow Structure
5 steps: perception, reasoning, decision making, action execution, feedback and learning. Logical nodes:

- Discovery: autonomously identify unknown goals.
- Task decomposition: dynamically decompose complex tasks into smaller subtasks and assign each to a specifically generated sub-agent, enhancing adaptability; e.g. multi-agent framework with dynamic task decomposition and agent generation [11] focused on travel planning, generating a sequence of subtasks as intermediate states guiding subsequent steps.

## Illustrative example — LangChain
**Covers:** E. Illustrative Example

> "LangChain is a framework [20] for developing applications utilizing large language models, and its goal is to enable developers to conveniently utilize other data sources and interact with other applications."

| Module | Function in chunk |
|---|---|
| Model | Interfaces of different LLMs plus standard message classes |
| Prompt Template | Classes/functions to create prompt templates plus tools for using them |
| Memory | Stores conversation context, short-term and long-term, enhancing consistency |
| Chains | Combines models and stages; e.g. LLMChain combines Prompt Template, Model and Guardrails to obtain model response |
| Tools / toolkits | Built-in tools plus registration of user python functions as tools; invocation supports OpenAI-functions format and JSON output, standardizing return values |

Think-and-act loop: LLM reads request and context, decides to answer directly or use a tool; if tool, outputs tool name and parameters; LangChain runs tool, returns result; LLM updates thinking and decides next step until final answer. Called the ReAct agent pattern ("thinks" while taking "actions"). Later iterations: LangChain Expression Language, LangGraph [21].

## Comparative analysis — metrics (intro in this chunk)
**Covers:** IV. Comparative Analysis, A–D intro (capability and architecture metrics)

Capability metrics across 24 systems (Table 1 in source, truncated in chunk): Planning (independently plan task processes), Tool Use (call external tools e.g. APIs, calculators), Multi-agent (multiple agents collaboratively), Memory (explicit memory mechanism), GUI (interact with graphical interfaces), API (structured API/function calls), Self-Reflect (self-evaluate/reflect, typical looped procedure), Custom Tools (integrate/define new tools), Cross-platform (deploy across OS/web/mobile), Open Source, Year.

Legend in chunk: √ Support, × Not Support, ◑ Partially Support, √* Only Support Specific API, ⚪ Unspecified. Example row visible: AgentUniverse [54] — Planning √, Tool Use √, Multi-agent √, Memory √, GUI √, API √, Self-Reflect ⚪, Custom Tools √, Cross-Platform √, Open-source √, Year 2023.

Architecture metrics (Table 2): Agent Roles, Flow (Data Flow = data/state-object movement without predefined order vs Control Flow = logic/sequence e.g. loops, branches; some mixed but dominated by one), Representation, Language (includes lightweight data-description/domain-specific languages; most LLM frameworks adopt lightweight declarative or prompt-based descriptions vs formal BPEL/BPMN), Protocol (incl. MCP, custom APIs), Deployment.

Scope notes: API-calling-only ("*") e.g. many OpenAI products allow only OpenAI APIs — multiple models require unified interfaces, prompt optimization and context control, increasing cost; Memory emphasizes multi-round context/state management; GUI-based agents use human-like clicks/inputs/visual selection rather than APIs [22]; data flow is a data-state machine with node selection by data content and transition conditions.

**Covers:** Chunk 02-agent-agents-are-systems-where-llms.md (Agent / Workflow / MAS definitions through Framework and start of comparative-analysis metrics and Table 1 header); planned page 02-definitions-and-framework.md per plan.md.
