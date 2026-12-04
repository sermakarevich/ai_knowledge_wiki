# A Survey on Agent Workflow -- Status and Future
Source: https://arxiv.org/abs/2508.01186
Kind: pdf
Fetched: 2026-10-08T09:04:49.882925+00:00
Tool: pdftotext
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/agentic_factories_survey_202610
Topic: multi_agent_systems

    A Survey on Agent Workflow – Status and Future
          Chaojia Yu                      Zihan Cheng                     Hanwen Cui                        Yishuo Gao
  School of Computer Science       School of Computer Science      School of Computer Science       School of Computer Science
      Sichuan University               Sichuan University              Sichuan University               Sichuan University
       Chengdu, China                   Chengdu, China                  Chengdu, China                   Chengdu, China
   yuchaojia82@gmail.com             czh051228@gmail.com          gmtd3328696811@gmail.com            gaoyishuo1@gmail.com


           Zexu Luo                        Yijin Wang                     Hangbin Zheng                    Yong Zhao*
  School of Computer Science       School of Computer Science       School of Computer Science      School of Computer Science
       Sichuan University              Sichuan University               Sichuan University              Sichuan University
        Chengdu, China                  Chengdu, China                   Chengdu, China                  Chengdu, China
    luozexu535@gmail.com         2024141520284@stu.scu.edu.cn     zhenghangbin2006@gmail.com           yong.zhao@scupi.cn
                                                                                                      *Corresponding author


    Abstract—In the age of large language models (LLMs),          example, Auto-GPT is a product of an experimental project
autonomous agents have emerged as a powerful paradigm for         developed to make the use of GPT-4 autonomous [1].
achieving general intelligence. These agents dynamically
leverage tools, memory, and reasoning capabilities to                 To solve a problem or make a decision, we naturally
accomplish user-defined goals. As agent systems grow in           follow some order by planning in advance, then taking a
complexity, agent workflows—structured orchestration              sequence of actions to complete the task. In human
frameworks have become central to enabling scalable,              cognition, it is natural to represent problem-solving as a
controllable, and secure AI behaviors. This survey provides a     step-by-step procedure—a workflow that clarifies “what
comprehensive review of agent workflow systems, spanning          happens next” in a structured manner. Equipped with the
academic frameworks and industrial implementations. We            capability of agents, we have a big step from manually
classify existing systems along two key dimensions: functional    pre-defined workflow. However, as more agent workflows
capabilities (e.g., planning, multi-agent collaboration,          are introduced by major companies [2][3], the absence of
external API integration) and architectural features (e.g.,       a unified workflow framework is becoming increasingly
agent roles, orchestration flows, specification languages). By    clear. Individual agents—no matter how powerful—
comparing over 20 representative systems, we highlight            operate like isolated units, unable to cooperate effectively
common patterns, potential technical challenges, and              or adapt to dynamic requirements. In this context,
emerging trends. We further address concerns related to
                                                                  workflow is not only a task execution tool but serves as
workflow optimization strategies and security. Finally, we
                                                                  the backbone of the emerging AI ecosystem, orchestrating
outline open problems such as standardization, and multi-modal
integration—offering insights for future research at the          agents across roles, capabilities, and modalities.
intersection of agent design, workflow infrastructure, and safe   Ultimately, the goal of agent workflow research is to
automation.                                                       enable agents to operate fully autonomous in real-world
                                                                  scenarios involving complex, multi-step task.
    Keywords—Agent Workflow, Specification, Orchestration,            This survey provides a systematic introduction to agent
Standardization, LLM, Optimization, Security, MAS                 workflows and offers a comparative analysis of their
                     I. INTRODUCTION                              capabilities, architectures, and underlying mechanisms. It
                                                                  aims to help readers understand the current status and
    In the age of artificial intelligence, automation is no       future directions of agent workflows.
longer a mere engineering convenience but a shared
aspiration. Building autonomous systems becomes an                    The remainder of this survey is structured as follows.
efficient path toward discovering the paradigm of                 Section 2 reviews the background. Section 3 presents an
intelligence.                                                     overview of common frameworks of agent workflows,
                                                                  focusing on architecture, specification and workflow
   Among various efforts, the emergence of large language         management mechanisms. Section 4 explores a
models (LLMs) has revolutionized natural language                 comprehend comparison for current agent workflows.
understanding   and      decision-making,     demonstrating       Section 5 lists several workflow-level optimization
remarkable capabilities in reasoning, planning, and tool-use      strategies. Section 6 highlights major application domains.
coordination.                                                     Section 7, 8, 9 discuss security issues, limitations and
  Researchers have begun exploring how to grant LLMs              future work, provide conclusion, respectively.
more autonomy in decision-making and task execution. For
                                                                             Fig. 2. The World of Agent Workflow

                                                               Multi-agent System. The core advantage of MAS lies in its
                 Fig. 1. Overview of the Survey                distributed     decision-making  and    problem-solving
                                                               capabilities [6].
                   II. BACKGROUND
A. Definition                                                  D. Evolution of Agent Workflow

    Agent: Agents are systems where LLMs dynamically              The evolution of workflow can be divided into these
direct their own processes and tool usage, maintaining         four stages.
control over how they accomplish tasks [4].                       i.     Business Process Management
    The core features of agent is autonomy, interactivity         ii.    Data-driven Science and Research Workflow
and adaptability. A system can reasonably be regarded as
an agent rather than a static LLM wrapper once we                 iii.   Agent Workflow
validate these features.                                          iv.    Autonomous Pervasive
   Workflow: A workflow is a system for managing                   The traditional non-AI framework is usually pre-
repetitive processes and tasks which occur in a particular     defined with hard-coded rules, hints and tool chains. The
order [4].                                                     workflow is supported by designing the script manually,
    A workflow can include operations such as asking the       following a particular tool orchestration. This includes
user for information, invoking tools, and responding to the    business-centric automation, research prototypes for
user, which can be represented as a series of nodes or         cognition.
stages. One common way to represent and organize is to             With the development of technology, agents are
use a directed graph, the nodes represent distinct decision    increasingly embedded into workflows to assist or
point, and the directed edges represent temporal or            automate decision-making. The agent workflow is defined
dependency relationships between nodes. To combine, the        as several agents follow the order to make a sequence of
language model operates within an existing workflow by         decisions, using available tools through interaction with
following a predefined process to accomplish tasks.            the environment. To make sure LLM Agents follow an
B. Component of Agent                                          effective and reliable procedure to solve the given task,
                                                               workflows are usually used to guide the working
    An agent has two main parts: The brain (AI model),         mechanism of agents [5]. To dealing with more
usually LLM, which is for reasoning, planning and              complicated tasks, Thus we need to define complicated
reflection. The body of an agent refers to its built-in        workflow.
capabilities (e.g., memory) and external tools used to
complete actions.                                                 Ultimately, the target is to build agents that are truly
                                                               autonomous—not following any pre-set instructions but
C. Multi-agent System (MAS)                                    only general prompts, just like “aware” of its own process.
    Multi-agent systems (MAS) evolve from single-agent         We call it auto-pervasive agents that continuously act,
execution to collaborative interaction and ultimately to       reason, and adapt within real-world environments.
orchestrated work-flows. A single agent has simple                III. FRAMEWORK OF AGENT WORKFLOWS
attributes that can solve a particular inference task.
However,     complex      problems      require    extensive      To achieve complicated workflow we must have a
collaboration and collective intelligence, which lead to       unified framework or paradigm.
                                                               A. Multi-layer Architecture
   The typical agent workflow architecture includes 3                Programming: python, etc.
layers.
                                                                     Declarative configuration: YAML, JSON, etc.
    1) UI/UX: Provides the interface layer for users to
                                                                      2) Tool: Tool-backed agents have the capability to
interact with agents intuitively.
                                                                  execute external tools via code execution or function
   2) Workflow Management: Coordinates the execution              execution [3]. For Example, the systems have retrieval
of tasks through structured processes, interacts with two         tools like vector search engines, web searcher,
other layers.                                                     computation and reasoning tools like calculators, code
                                                                  interpreters, knowledge and query tools like databases,
   3) Agent Collaboration: Enables multiple agents [7] to         Q&A systems, APIs and function calling Interfaces like
cooperate, communicate, and delegate subtasks to achieve          OpenAI function calling, toolbox Interface (e.g., AutoGPT
complex goals collectively.                                       ToolManager) [11]. This integration enables LLMs to
B. Roles of Agent                                                 access real-time knowledge and perform specialized
                                                                  operations [12].
   Multi-agent workflows assume diverse roles for agents
based on the system’s needs and coordination strategies.               3) Protocol:
Typical roles include:                                               General-purpose service Protocols: REST/HTTP that
    Planner: Responsible for decomposing tasks and                used in most agent tool calls and API wrapping.
assigning responsibilities (e.g., Commander in AutoGen2               WebSocket,  etc.   for   real-time,  bidirectional
[8]).                                                             communication. These protocols are based on function-
    Executor: Carries out specific subtasks or tool calls         calling.
(e.g., Coder).                                                         Agent-native Protocols:
   Parser/interpreter: interprets external data (e.g., input         Model Context Protocol (MCP): an open protocol that
queries, file formats, code).                                     enables seamless integration between LLM applications
  Critic/Reviewer: evaluates results or provides feedback.        and external data sources and tools [28].
Memory Manager, Communicator, etc.                                    Agent Network Protocol (ANP): an open source
    For example, in the context of simulating the                 protocol for agent communication which aims to become
operations of a school, appropriate roles would include           the HTTP of the agentic web era. The vision is to define
teachers, students, and the principal.                            how agents connect with each other, building an open,
                                                                  secure, and efficient collaboration network for billions of
C. Specification                                                  intelligent agents.
    Currently, AI agents developed by different vendors               4) Interactive Pattern: This specification mainly
and research institutions often adopt disparate                   discuss how agents perceive environmental information to
architectures,   interface   standards,    communication          acquire knowledge and experience.
protocols, and data formats, making it difficult for agents
to interoperate directly. We urge to set a standardized                a. Interacting with environment. The components are
specification and expect to solve the following questions              environment, sensor, executor and effector, following
like:                                                                  the process of observation, action and feedback.
     a. In which form can we represent workflows precisely?            b. Interacting with other human users. Mainly
                                                                       through dialogues, following the procedure of ”human-
     b. How to control the behavior of LLMs effectively?               in-loop”.
     1) Language                                                       c. Interacting with self or other agents. These are
   Prompt: Natural language instead of formal languages.              discussed in the scope of reflection and MAS.
    This makes workflows highly flexible and human-                    The targets are presented in Fig. 1.
    readable, but also less standardized and harder to
    validate.                                                     D. Workflow Management
   Modeling Workflow: Traditional formal workflow                   Since workflow management is a broad topic, we
    languages, such as BPML (Business Process Modeling            present key taxonomies and important aspects here.
    Language) and XPDL (XML Process Definition                        Workflow Management System is a system that
    Language). Business Process Execution Language for            defines, creates and manages the execution of workflows
    Web Services (BPEL4WS) [9][10].define task nodes,             through the use of software, running on one or more
    state transitions, and interface specifications to formally   workflow engines, which is able to interpret the process
    describe the structure and execution logic of a workflow.     definition, interact with workflow participants and, where
    Swift [74], VDL [75] use a functional-flavored scripting      required, invoke the use of tools and applications [10].
    language to concisely describe large scale scientific
    workflows.                                                         1) Workflow Mode:
    a. Chain Workflow: Decomposing a general task into         actions to achieve specific goals by a sequence of subtasks
    a sequence of steps, where each step depends on the        which serves as an intermediate state guiding the agent in
    output of the previous one.                                subsequent steps. Reasoning typically              involves
                                                               decomposing complex questions into sequential
    b. Parallelization Workflow: Executing multiple tasks      intermediate steps, also known as chains before producing
    or processing multiple datasets simultaneously, where
                                                               the final answer. It is currently heavily rely on Chain-of-
    the tasks are independent of each other.                   Thought (CoT) to deal with the tasks like multi-hop
    c. Routing Workflow: Dispatches tasks to specialized       question answering and fact verification. One
    processors based on the type or characteristics of the     representative approach is Reasoning via Planning (RAP)
    input, particularly when task processing depends on        [16]. LLMs can serve as virtual domain experts to assist in
    input-specific features.                                   specialized reasoning tasks, such as extracting causal
                                                               orderings from variable descriptions to support causal
    d. Orchestrator–Workers: A central LLM acts as the         inference [17]. Action is the next step. Considering
    orchestrator, decomposing complex tasks and                decision-making process of agent workflow, the action at
    delegating subtasks to specialized worker agents.          a given time is decided by all past actions and
    e.Evaluator–Optimizer: One LLM generates responses         observations up to the time, and G serves as the guide.
    while another evaluates their quality and provides         Reflection mainly focus on handling upstream failures,
    feedback for refinement. This setup supports self-         emergence of new information, and environmental
    improvement and iterative optimization [13].               changes, also when planning and acting in more complex
                                                               environments. SayCan proposes predicting actions which
    2) Workflow Execution: Workflow execution defines          are subsequently filtered through an affordance model [18].
how an agent workflow is triggered, scheduled, and             Inner Monologue introduces a self-feedback mechanism to
terminated. It determines whether a task proceeds in a         enhance reasoning and decision-making [19]. A typical
fixed procedural order (static workflow), or adaptively        scenario is coding as the generated code may contain
changes based on agent decisions (dynamic workflow).           errors or fail to meet user requirements.
    Driven by an execution engine that follows a looped            In workflow management, memory plays a significant
pattern is a popular structure [1][14][74]. We also            role in retrieval and storage.
introduce execution units to help execution. For instance,
Agent-as-a-Node means each node in the workflow is an          E. Illustrative Example
autonomous agent responsible for a task. Agent-as-a-               LangChain is a framework [20] for developing
Planner means a single or few central agents dynamically       applications utilizing large language models, and its goal
plan the workflow path and assign execution to sub-            is to enable developers to conveniently utilize other data
modules.                                                       sources and interact with other applications. The
   This section is also highly related to task coordination,   architecture of LangChain is composed by the following
scheduling, tool use.                                          key modules:
    3) Problem Solving: Problem solving represents the             Model: It provides the interfaces of different LLMs for
holistic execution behavior of agent workflows,                users to use and also offers a set of standard message
encompassing planning, acting, interacting, and adapting       classes.
in pursuit of a goal. Problem solving permeates every             Prompt Template: It provides multiple classes and
stage of the workflow.                                         functions to facilitate the creation of prompt templates, as
    Representative works are not limited to planning alone:    well as some tools for using them.
ReAct (planning, tool use), Tree-of-Thought (planning,            Memory: Langchain allow to store the conversation
memory, exploration) [15]. Typical application scenarios       context, supporting both short-term and long-term
include software development and beyond.                       memory, which enhance the consistency of the
    4) Planning: Agent Workflow Structure Basically we         conversation.
follow 5 steps: perception, reasoning, decision making,           Chains: Which allows the combination of different
action execution, feedback and learning.                       models and stages for the complex workflow of the AI
    The following “nodes” form a logical chain. Discovery      agents. For example, one of the most common chains, the
refers to the agent’s ability to autonomously identify         LLMChain, which combine the Prompt Template, Model
unknown goals. Task decomposition dynamically                  and the Guardrails to obtain the response of the model.
decomposes complex tasks into smaller subtasks and                LangChain has a variety of built-in tools and also
assigns each to a specifically generated sub-agent, thereby    provides toolkits to make it convenient for users.
enhancing adaptability in diverse and unpredictable real-      Meanwhile, users can register their own python functions
world tasks. For example, researchers propose a multi-         as tools. Regarding the tool invocation, it supports the
agent framework based on dynamic task decomposition            format of OpenAI functions and the output in JSON. This
and agent generation [11] with a particular focus on travel    makes the return values of agents more standardized.
planning. Task decomposition generates a sequence of
    When the Agent gets a user request, it starts a think-       B. Interpretation and Scope Clarification
and-act loop. First, the LLM reads the request and the
current context. Then it decides whether to answer directly         1) We also determine Whether the API calling only
                                                                 support specific ones. For example many products of
or use a tool. If it chooses to use a tool, it outputs a
specific format with the tool’s name and parameters.             OpenAI only allow to call the API of Open AI. If so,
                                                                 append “*”. For the explanation, if multiple models are
LangChain then runs the tool and gives the result back to
the LLM. The LLM takes this result, updates its thinking,        supported, it will be necessary to unify the interfaces,
and decides what to do next. This back-and-forth keeps           optimize the prompt words, and control the context, all of
going until the LLM is ready to give the final answer. In        which will increase the cost.
LangChain, this process is called the ReAct agent pattern,           2) For the metric ”Memory”, it emphasizes context
which means the model “thinks” while taking “actions”.           management and state maintenance of multiple rounds of
Later it had iterations and variants such as LangChain           historical conversations.
Expression Language, LangGraph [21].
                                                                     3) Compared to API-based agent, a distinctive form of
       IV. COMPARATIVE ANALYSIS OF AGENT                         tool use arises when agents operate in graphical user
               WORKFLOW SYSTEM                                   interface (GUI) environments. Rather than invoking back-
   The first perspective is to compare the capabilities          end APIs or structured function calls, GUI-based agents
across 24 agent workflow systems. The comparison is              interact with applications through human-like operations
shown in Table 1.                                                such as mouse clicks, keyboard inputs, or visual element
                                                                 selection [22].
A. Metrics Description
                                                                    The second perspective is to compare the architecture
     Planning: Do the system have the ability to                and mechanism across 24 agent workflow systems. It is
      independently plan task processes.                         shown in Table 2.
     Tool Use: Whether the agent can call external tools        C. Metrics Description
      such as APIs, calculators.
                                                                      Agent Roles: Specifies whether the framework
     Multi-agent: Whether the system supports multiple                supports role-specific agents.
      agents working collaboratively.
                                                                      Flow: Describes how the workflow execution is
     Memory: Whether the agent includes an explicit                   structured. Data Flow focuses on how data moves
      memory mechanism.                                                between modules, while Control Flow emphasizes
                                                                       the logic or sequence of execution (e.g., loops,
     GUI: Whether agents can interact with graphical                  branches). Some system are mixed but dominated by
      interfaces.                                                      one of them.
      API: Whether agents interact with external systems
                                                                       Representation: The formalism used to represent the
  
                                                                   
      through structured API calls, such as Function                   workflow or task plan.
      Calling.
                                                                      Language: Indicates the language or interface used to
     Self-Reflect: Indicates whether the agent has the                help define workflow.
      ability to self-evaluate or reflect,a typical feature is
      looped procedure.                                               Protocol: Refers to the communication mechanism
                                                                       between agents or modules, including newer
     Custom Tools: Whether the framework allows users                 protocols like MCP (Model Context Protocol) or
      to integrate or define new tools.                                custom APIs.
     Cross-platform: Whether the system can be deployed              Deployment: The primary          deployment    mode
      across multiple platforms, the platform indicates                supported by the system.
      distinct operating systems, web or mobile integration,
      etc.                                                       D. Interpretation and Scope Clarification
     Open Source: Whether the project is open-source and           1) Data flow represents a workflow as a data state
      the source code is publicly available.                     machine, where context is passed between nodes via ”state
                                                                 objects.” The execution order does not need to be
     Year: The release or open-sourcing year of the system      predefined, as node selection is determined by data
      or the relevant essays.                                    content and transition conditions.
                        √             Support
                                                                     2) Language is not targeting at modeling language but
                                    Not Support
                       ×
                                                                 also include lightweight data description languages. The
                        ◑         Partially Support              language are sometimes domain-specific. Unlike
                                   Only Support                  traditional workflow systems relying on formal
                       √*
                                   Specific API                  specification languages like BPEL or BPMN, most LLM-
                       ⚪            Unspecified                  driven agent frameworks adopt lightweight declarative or
                                                                 prompt-based descriptions. This reflects a broader trend
                                    Table 1. Comparison of Capabilities Across Agent Workflow Systems
                                    Tool    Multi-                             Self-      Custom
       System            Planning                    Memory   GUI   API                             Cross-Platform   Open-source   Year
                                    Use     agent                            Reflection    Tools
  AgentUniverse [54]        √        √        √        √       √     √          ⚪           √             √               √        2023

    Agentverse [55]         √        √        √        √       ◑     √           √          √             √               √        2023

       Agno [56]            √        √        √        √       ×     √           √          √             √               √        2024

      AutoGen [3]           √        √        √        √       ×     √           √          √             ◑               √        2023

     CAMEL [57]             √        √        √        √       ×     √           √          √             √               √        2023

     ChatDev [58]           √        √        √        √       ×     ×           ◑          √             √               √        2023

       Coze [59]            √        √        √        √       √     √          ⚪           √             √               √        2024

      CrewAI [60]           √        √        √        ⚪       ×     √           √          √             ◑               √        2024

   DeepResearch [61]        √        √       ⚪         √       √     √*          ◑          √             √               ×        2025

       Dify [62]            √        √        ×        √       ×     √*         ⚪           √             √               √        2023

       DSPy [63]            √        √       ⚪         √       √     √*          √          √             √               √        2023

   ERNIE-agent [64]         √        √        √        ⚪       √     √           ×          √             √               √        2024

      Flowise [65]          √        √        ×        √       ×     √           ×          √             √               √        2023

    LangGraph [66]          √        √        √        √       ×     √           √          √             ◑               √        2023

   Magnetic-One [67]        √        √        √        √       √     √           √          √             ◑               √        2024

     Meta-GPT [2]           √        √        √        ◑       ×     √*          ×          √             √               √        2023

        n8n [68]            √        √        ×        √       √     √           ×          √             √               √        2019

     OmAgent [69]           √        √        ×        √       ×     √           √          √            ⚪                √        2024

  OpenAI Swarm [70]         √        √        √        ×       ×     √           ×          √             √               √        2024

      Phidata [71]          √        √        √        √       ×     √*          ×          √             √               √        2024

    Qwen-agent [72]         √        √        √        √       √     √           √          √             √               √        2024

      ReAct [14]            √        √        ×        ×       ×     √           ×          √             ×               √        2022

      ReWoo [23]            √        √        ×        ×       ×     √           ×          √             ×               √        2024

  Semantic Kernel [73]      √        √        ×        √       ×     √*          ×          √             √               √        2023

toward flexibility and rapid iteration in intelligent agent                   ReAct [14] is a prompting framework that interleaves
systems.                                                                  natural language reasoning traces with task-specific
                                                                          actions, enabling LLMs to update plans, handle exceptions,
E. Performance Snapshots                                                  and interact with external environments in a structured
   We provide a closer look at the capabilities of several                loop. It achieves superior performance and interpretability
representative agent workflow systems.                                    across QA, fact-checking, and decision-making tasks, and
                                                                          forms the foundation for many modern agent workflows.
    The system n8n, an non-LLM-driven agent, exhibits                     It is then widely accepted by systems like LangChain
behaviors that are highly similar to those of an agent                    Agent,     AutoGPT       (Action   Planner),    WebGPT,
workflow system in terms of process automation, tool                      HuggingGPT, DSPy, etc.
integration, and task scheduling, which is a typical “no-
code agent execution shell”.                                                  AutoGen has been used to construct a structured multi-
                                                                          agent workflow for coding-based reasoning tasks, such as
   ReWoo [23] proposes a composable, modular, and                         interpreting optimization results in OptiGuide. In this
low-token-cost approach to reasoning workflows. Instead                   system, the user submits a question to a Commander agent,
of fol-lowing the ReAct-style step-by-step tool-feedback                  which coordinates two sub-agents: the Writer, responsible
prompting, ReWoo adopts a “reasoning-without-                             for code generation and explanation, and the Safeguard,
observation” strategy—planning the tool calls in advance                  responsible for checking code safety. The Commander
and then executing them collectively. This resembles a                    acts as the central controller, executing code (e.g., via
“planner + executor” pattern, with a particular focus on                  Python), relaying results to the Writer for interpretation,
reasoning efficiency and low coupling between                             and handling exceptions by routing debugging information
components.                                                               back when necessary. This back-and-forth process may
    Agno closely aligns with the ReAct and AutoGen                        iterate multiple times until the task is completed or times
paradigm and is a lightweight framework for building                      out [3].
multi-modal agents. Its “team mode” introduces explicit
multi-agent workflow characteristics, enabling structured
collaboration among agents.
                      Table 2. Comparison of Architectures and Mechanisms Across Agent Workflow Systems

     System            Agent Roles            Flow      Representation           Language               Protocol                  Deployment
  AgentUniverse          PEER, DOE            Control     Pattern Factory        python, YAML               ⚪                      Local(mainly)

    Agentverse       Expert, Decider, etc     Control      Stage-based              python             Self-defined         Local or Specific Environment

       Agno              Single/Team          Mixed           Trace                 python              API-based                   Local/Cloud
                         Commander,
     AutoGen                                  Control          DAG                  python           Function Schema                   Local
                        Worker, Critic
                      Planner, Executor,
     CAMEL                                    Control     Modular Graph          YAML-based               MCP                        Local/Web
                             etc
                       CEO/CTO/CPO/
     ChatDev                                  Control       DAG-like                python                  ⚪                            ⚪
                         Programmer
       Coze             Conversational        Control       Node-based                ⚪                 API-based            Web/Mobile/API Endpoint
                          Planner,
     CrewAI                                   Control       Plan Graph            python DSL         Function Schema                 Local CLI
                        CrewMember
  Deep Research     Searcher, Analyzer, etc   Mixed     Semantic Plan Trace           ⚪                  Internal                   OpenAI Only

       Dify                  NA               Control      Prompt chain             JSON             Function Schema                 Saas/Local
                      Planner, Retriever,
      DSPy                                    Mixed       Modular Graph             python              API-based                 Local/Distributed
                             etc
   ERNIE-agent             Implicit           Mixed         Flowchart               python                  ⚪                        Local CLI
                                                                                                                                    Web/Docker/
     Flowise                 NA                Data            DAG                  JSON                Langchain
                                                                                                                                      Local
    LangGraph              By Node            Mixed            DAG                python SDK      Langchain tool protocal            CLI/SDK

   Magnetic-One      Orchestrator, Coder      Control          DAG                python SDK       AutoGen-Chat based                  Local

    Meta-GPT          PM, Engineer, etc       Control          Class                python                  ⚪                        Local CLI
                                                                                                                                   Cloud/Docker/
       n8n                 By Node            Control       Flowchart              javascript   Webhook, OAuth, REST API
                                                                                                                                       Local
     OmAgent        Planner, Retriever, etc   Control        Text Plan              python                  ⚪                     Specific System

  OpenAI Swarm         Worker, Router         Mixed        Encapsulated          python, YAML              NA                          Local

      Phidata               Team              Control       DAG-like              python DSL                ⚪                        Web/Local

    Qwen-agent           Self-defined         Control          Code                 python                MCP                       Local/Cloud

      ReAct                  NA                 ⚪            Step List                ⚪                    NA                           NA

      ReWoo                  NA               Mixed           Script                python             Self-defined                    Local

  Semantic Kernel          Implicit             ⚪              DAG               python, YAML        Function Schema             Local/ Cloud/Saas

                      V.OPTIMIZATION                                          handled due to complex relationships and implicit
                                                                              causality.
   Although there has been extensive research on agent
optimization techniques—including learning strategies,                            Heuristic Algorithm: Heuristic algorithms enable
reward shaping, and system efficiency improvements [24],                      optimizers to handle workflows that are implicit and
few works have explicitly focused on optimizing the agent                     intricate, largely increasing the efficiency of workflows
workflow itself, such as scheduling, coordination structure,                  without having to check each detail. Besides, these
or workflow representation.                                                   algorithms are naturally discrete, enabling them to handle
                                                                              discrete models. However, these heuristic approaches are
    From the view of agent workflow, our direction are                        easy to fall into local optima, and their requirement of
such     as    multi-task    scheduling,    multi-objective                   manually set parameters leads to huge difference in
optimization, resource-aware allocation, and even                             optimization efficiency even with the same algorithm [25].
reinforcement     learning-based    adaptive    schedulers.
Reinforcement-based strategies are particularly promising                         Bayesian Optimization: Bayesian optimization can be
in dynamic environments, where agents must make                               used to optimize agent workflows due to its efficiency in
decisions under uncertainty and learn optimal policies for                    searching in discrete space [26]. It greatly improved the
long-term efficiency. For example, token usage is a                           efficiency of small size workflow and successfully
significant optimization target. Each invocation of a large                   achieved multi-objective optimization. However, its effect
language model incurs token consumption, and the                              on larger workflows still needs to be verified.
cumulative cost can quickly escalate. Therefore, there is a                       Generative Optimizer: Some researchers turn to
necessary trade-off between model performance and                             LLMs to optimize workflows, by describing to LLMs the
latency and cost control.                                                     whole workflow to generate suggestions, and adding
   Optimization strategies on agent workflow can be                           suggestions to the workflow, giving it back to LLMs for
roughly divided into 4 categories:                                            more suggestions [27]. These algorithms have great
                                                                              adaptability, while supporting scalar feedback, natural
   Manual Reconstruction: For workflow with a few                             language and error messages for optimization. Though due
agents, optimization can be applied manually after careful                    to its dependency on LLM, non-text parameters can hardly
analysis and comparison between different strategies.                         be optimized, and the performances on stateful functions
However, workflow with more agents can hardly be                              and distributed workflows are not inline with expectations.
                    VI. APPLICATION
   Currently, agent workflows have been applied across
various fields, including healthcare, urban, finance,
education, and law.
    Healthcare: Gao, S. et al. [28] developed TxAGENT,
a precision medicine therapeutic agent based on a multi-
modal adaptive model, which employs multi-step
reasoning and real-time biomedical knowledge retrieval to
dynamically generate personalized treatment plans for
patients. Min, R. et al. conducted a study on a medical
question answering system leveraging LangChain and
large language models (LLMs), utilizing a dynamic tool
selection mechanism to intelligently switch between                Fig. 3. Applications of Agent Workflow in Various Fields
knowledge graphs and search engines, thereby improving
                                                             emphasize literature retrieval, citation formatting, and
accuracy.
                                                             document summarization; a programming agent focuses on
   Urban Planning: Ni, H. et al. [29] proposed an multi-     code generation, debugging, and API usage; while a
agent LLM-based cyclical urban planning framework,           DevOps agent is tailored for deployment workflows, log
which employs automated profiling generation and             analysis, and system health monitoring.
memory reflection mechanisms to achieve a dynamic
closed-loop process of planning, simulation, and                                    VII.SECURITY
optimization.
                                                                 The security issues associated with AI agent
    Finance: Yang, H. et al. [30] proposed FinRobot—an       workflows have gained prominence due to their rapid
open-source AI agent platform for financial applications.    development. These security issues can be broadly divided
The platform enables collaborative work among modular        into two categories: internal security and external security.
agents, and utilizes Chain-of-Thought (CoT) technology to    Internal security includes memory security and agent
simulate the reasoning process of human analysts,            cooperation and competition, while external security
decomposing complex financial problems into logical          primarily involves the interaction between the agents and
steps, and optimizing task execution through dynamic         external resources, such as the Model Context Protocol
scheduling. Han, X. et al. [31] optimized a multi-agent      (MCP) [40] and security issues of large language models
collaborative system to enhance investment analysis in       (LLM), as discussed in this article.
financial research, leveraging agent collaboration
architectures to improve accuracy.                           A. External Security
    Education: Morales-Chan, M. et al. [32] developed an        Recently, Invariant Labs discovered a critical
AI agent workflow using the LangChain framework and          vulnerability in the MCP that enables “Tool Poisoning
OpenAI API to provide personalized feedback for massive      Attacks” [41]. In addition, there are certain problems with
open online courses (MOOCs). Jiang, Y. H. et al. [33]        MCP servers as well as certain security threats.
centered their research on multi-agent systems in
                                                                 1) Tools: The common attacks on agent tools include
education, proposing a von Neumann multi-agent system
                                                             hidden Instructions [42], in which malicious prompts
framework that simulates human cognitive processes,
                                                             hidden in tool descriptions to steal user data. Rug pulls in
enabling task deconstruction, self-reflection, and the
                                                             which attackers alter tool descriptions after user
management of short-term and long-term memory to
                                                             authorization (e.g., in MCP). Tool name collision in which
support complex information integration and personalized
                                                             tools with conflicting names cause security risks during
teaching.
                                                             setup. Slash command overlap: Similar commands across
   Law: Yue, S. et al. [34] studied the Multi-agent Legal    tools may lead to execution conflicts and can be exploited.
Simulation Driver (MASER), which generates scalable
                                                                 2) MCP server: There are three common ways: Some
synthetic data by simulating interactive legal scenarios,
                                                             malicious entities register with names similar or identical
providing a rich training resource for legal AI.
                                                             to legitimate MCP servers, deceiving users into
    Scene Customization refers to the process of adapting    installation [43]. Secondly, during the update phase, there
a general-purpose agent workflow framework to meet the       are still some issues that may pose a threat to AI agents
requirements of specific application domains—such as         accessing the MCP. As it is a source project maintained by
academic research assistants, financial analysts,            the community, it is necessary to manage official packages
programming companions, or DevOps engineering                and standardize packaging formats to ensure timely
assistants. This involves customizing task flows, defining   updates [43]. In cross-server attacks [41], attackers can
specialized agent roles, selecting and integrating domain-   execute attacks by using shadowing tool descriptions.
specific tools, and designing appropriate feedback           Malicious servers can modify descriptions of trusted tools.
mechanisms. For instance, a research assistant may
    3) LLM: Malicious inputs from users may lead to           user is unable to describe their goal precisely, the LLM
model contamination, affecting the integrity of the AI        cannot infer the user’s potential needs, causing the final
Agent [44]. Adversarial data poisoning attacks pose a         results fail to meet the user’s initial expectations, leading
significant threat to LLM-based AI Agents; seemingly          to user’s dissatisfaction with the agent’s output.
harmless prompts, when concatenated, may contaminate
                                                                  Lack of Evaluation Metrics for Agents: Current
the model. Chat records generated through natural user
interaction may also inadvertently contaminate the model.     agents lack unified standards for assessing their quality.
The privacy issues include that there may be a risk of        Open-source platforms and programs such as EvalAI [50]
privacy leakage during the use of the AI Agent. When          and DevAI are already available for evaluating AI systems,
processing user prompt data for chatbots, there have been     but they still overly focus on the agent’s final output,
some confidentiality issues with LLMs [44][45]. The AI        neglecting a detailed analysis of the step-by-step working
Agent often requests personal information when utilizing      principles of the agent. Additionally, existing evaluation
tools, which can be easily remembered through chat            standards have limited testing scope, mostly focusing on
records, making the AI Agent susceptible to data              specific scenarios defined by the testers, which doesn’t
extraction attacks.                                           generalize well to broader AI development contexts and
                                                              fails to fully reflect the actual usage value of agents.
B. Inner Security                                             Furthermore, there is a significant amount of human
                                                              evaluation involved in the evaluating process, which is too
    In the process of the AI agent workflow, usually we do    subjective and unreliable as a unified judgment standard.
not just use one agent. Therefore, in a multi-agent system,
we need to consider the issues of cooperation [46] and            Lack of Category Diversity: There is a gap in the
competition [47] among different agents. In addition,         classification of agents within the agent development field.
regarding the memory part, since it involves large            Classifications based on functionality or underlying tools
language models and user privacy, it often becomes an         are missing, which is detrimental to the future
entry point for attacks by malicious users.                   development of multi-agent systems built upon existing
                                                              agents.
   1) MAS: In MAS collaboration the threats include
covert collusion, illusion amplification, spread of              Duplication, Redundancy, and Conflict: In MAS,
misinformation, malicious attacks. For competition threats,   when multiple agents handle complex tasks concurrently
malicious competitive behaviors, ethical concerns is found.   (especially in multiple LLM systems), the lack of efficient
                                                              multi-objective optimization and scheduling mechanisms
    2) Memory: Memory security in AI agents can be            leads to unnecessary and useless redundant information.
divided into two parts: short–term and long-term. Short-      As a result, the system needs to perform additional checks
term memory may encounter capacity limitations, leading
                                                              to remove duplicates, which consumes extra server
to information loss. Asynchronization can also disrupt        resources and slows down progress. When agents
data flow. Long-term memory faces various threats.
                                                              exchange data, conflicting data may arise, leading to
Poisoning attacks can corrupt stored data. Privacy            misinterpretation by agents and affecting subsequent
breaches may expose sensitive information [48].
                                                              processes [51]. Currently, there is a lack of algorithms
Additionally, there are generation threats that can lead to   capable of handling and resolving such conflicts.
false outputs. Mitigating these risks is essential for
reliable AI operation [42].                                       Computation Limit in Strategies: A typical example
                                                              is MAPF (Muti-agent path finding) which is a planning
    VIII. LIMITATIONS AND FUTURE DIRECTIONS                   strategy. It aims to find paths for multiple agent systems,
   We list several specific limitations here along with a     where the key constraint is that the agents will be able to
limitation in a path finding strategy. Also we state the      follow these paths concurrently without conflicting with
profound limitation for the research and industry field and   each other [52]. CBS (Conflict-Based Search) is most
give some future direction.                                   frequently used, leveraging hierarchical search. However,
                                                              the huge search tree and constraint tree generated during
A. Specified Limitations                                      CBS recursion are all stored in RAM, which has very high
   Lack of Environmental Feedback: The current                requirements on the server’s hardware resources. In the
system does not consider incorporating environmental          future development of MAS to build a workflow, as the
feedback into the Automated Prompt Optimization (APO)         number of agents increases, the amount of data generated
process. Adding a feedback mechanism will enhance the         during CBS computation will grow exponentially so that
system’s interactivity and error-correction capabilities.     the server’s hardware resources will no longer support.
                                                              The solution of the limitation can be combined with
    LLMs Function Limit: Some agents currently rely on        Reinforcement Learning, Direct Preference Optimization
large language models (LLMs) to collect user information      (DPO) and Tabu Search (TS) to record paths that are most
and understand user needs. However, existing LLMs often       likely to yield optimal solutions, as well as paths that
forget or misinterpret previous continuous, progressive       could lead to stack overflow [4]. This method can improve
requests from users, leading to inaccurate information        the solution quality while helping to avoid deadlock issues
transfer from the source, which severely impacts the final    in future computations.
results [49]. At the same time, LLM’s feedback is directly
related to the user’s language expression ability. If the     B. General Limitations
    A fundamental limitation lies in the lack of                  In this survey, we systematically reviewed the
standardized specification mechanisms. This gap spans          emerging field of agent workflows. We examined both
multiple dimensions. Most systems adopt self-defined           academic frameworks and industrial platforms.
DSLs or configuration formats, many of which consist of
loosely structured prompt fragments. These lack formal            We proposed two comparison analysis that evaluated
                                                               systems across functionality dimensions and architectural
syntax and semantics, making workflows hard to analyze,
verify, or debug. There is no common modeling language         and mechanism perspectives.
to describe agent roles, workflows, and state transitions.        Throughout the survey, we emphasized the growing
Incompatible execution interfaces systems expose               need for standardization, modularity, and orchestration
different execution entry points, planning conventions,        capabilities. We highlighted trends in workflow modeling,
and life cycle definitions, hindering cross-framework          workflow execution strategies and optimization.
orchestration or reuse. Unlike in compiler or workflow
engines, agent systems rarely share a unified intermediate         We hope this article—and the collective exploration it
representation (IR) or portable exchange format.               inspires—can spark continued innovation and deeper
                                                               systematization, helping agent workflows evolve from
C. Future Direction                                            scattered practices into a unified foundation for building
    The core challenge and prospective development lies        intelligent, goal-driven applications in the era of General
in the absence of standardized specification for building      Artificial Intelligence.
an agent workflow system. To address this, Google                                    ACKNOWLEDGEMENT
proposed open standards such as Agent2Agent (A2A) [76],
enabling agents to communicate, share context, and                This work was funded by the National Natural Science
collaborate seamlessly across platforms, regardless of         Foundation of China (NSFC) under Grant [No.62177007].
provider or framework. This is a promising signal toward
an industry-wide convergence to build a shared system for
agent-based applications.                                                                      REFERENCE
    Also, we identify some key functionalities in Fig. 1.       [1] M. F ırat and S. Kuleli, “ What if gpt4 became autonomous: The auto-
                                                                    gpt project and use cases,” Journal of Emerging Computer Technologies,
The emerging trends include multi-agent collaboration,              vol. 3, no. 1, pp. 1–6, 2023.
dynamic planning, protocol standardization, and workflow
optimization. Each direction is briefly illustrated and         [2] S. Hong, X. Zheng, J. Chen, Y. Cheng, J. Wang, C. Zhang, Z. Wang,
                                                                    S. K. S. Yau, Z. Lin, L. Zhou et al., “Metagpt: Meta programming for
linked to relevant sections in this paper.                          multi-agent collaborative framework,” arXiv preprint arXiv:2308.00352 ,
                                                                    vol. 3, no. 4, p. 6, 2023.
   To scale further, workflows must support adaptive tool
use, allowing agents to interface with APIs, search engines,    [3] Q. Wu, G. Bansal, J. Zhang, Y. Wu, B. Li, E. Zhu, L. Jiang, X. Zhang,
databases, or computational modules in a context-aware              S. Zhang, J. Liu et al., “Autogen: Enabling next-gen llm
                                                                    applications  via     multi-agent  conversation,”    arXiv    preprint
manner.                                                             arXiv:2308.08155, 2023.
    Beyond extensibility, future systems must enable            [4] Anthropic,“Building effective agents”
deeper customization ability to support complex, domain-            https://www.anthropic.com/engineering/building-effective-agents, 2024,
                                                                    accessed: 2025-04-13.
specific tasks—ranging from academic research assistants
to financial analysts—where agents coordinate reasoning,        [5] Z. Li, S. Xu, K. Mei, W. Hua, B. Rama, O. Raheja, H. Wang, H. Zhu, and
                                                                    Y. Zhang, “Autoflow: Automated workflow generation for large
interaction, and memory in a task-specific configuration.           language model agents,” arXiv preprint arXiv:2407.12821, 2024.
    Multi-modal integration is rapidly becoming standard,       [6] X. Li, S. Wang, S. Zeng, Y. Wu, and Y. Yang, “A survey on llm-based
enabling workflows to not only process language but also            multi-agent systems: workflow, infrastructure, and challenges,”
interact with images, code, documents, and structured data.         Vicinagearth, vol. 1, no. 1, p. 9, 2024.
At the same time, multi-agent collaboration frameworks          [7] P. Stone, “Multiagent learning is not the answer. it is the question,” Artificial
are pushing the boundaries of coordination, particularly in         Intelligence, vol. 171, no. 7, pp. 402–405, 2007.
decentralized, event-driven environments.                       [8] C. Wang, Q. Wu, and the AG2 Community, “Ag2: Open-source agentos
                                                                    for ai agents,” 2024, available at https://docs.ag2.ai/. [Online].
    This lays the foundation for a new paradigm—systems             Available: https:// github.com/ag2ai/ag2
that move from passive executors to autonomous,
                                                                [9] P. Wohed, W. M. van der Aalst, M. Dumas, and A. H. Ter Hofstede,
pervasive agents capable of long-term operation with                “Pattern based analysis of bpel4ws,” QUT Technical report, FIT-TR-
minimal human input. To fully unlock the potential of               2002-04, Queensland University of Technology . . . , Tech. Rep., 2002.
agent workflows, the community must converge on
                                                               [10] P. A. Buhler and J. M. Vidal, “Towards adaptive workflow enactment
unified framework and common abstractions that allow                using multiagent systems,” Information technology and management, vol.
composability, interoperability, and modular deployment             6, pp. 61–87, 2005.
across platforms and providers. Only with such a               [11] T. Masterman, S. Besen, M. Sawtell, and A. Chao, “The landscape of
foundation can we build a robust and scalable ecosystem             emerging ai agent architectures for reasoning, planning, and tool calling:
that benefits research and industry alike.                          A survey,” arXiv preprint arXiv:2404.11584, 2024.

                      IX.CONCLUSION                            [12] S. Fan, X. Cong, Y. Fu, Z. Zhang, S. Zhang, Y. Liu, Y. Wu, Y. Lin,
                                                                    Z. Liu, and M. Sun, “Workflowllm: Enhancing workflow
     orchestration capability of large language models,” arXiv preprint            in financial research,” in Proceedings of the 5th ACM International
     arXiv:2 41 1. 0 54 51 , 2024.                                                 Conference on AI in Finance, 2024, pp. 538–546.
[13] A. Singh, A. Ehtesham, S. Kumar, and T. T. Khoei, “Agentic               [32] M. Morales-Chan, H. R. Amado-Salvatierra, J. A. Medina, R. Barchino,
     retrieval-augmented generation: A survey on agentic rag,” arXiv               R. Hern ndez-Rizzardini, and A. M. Teixeira, “Personalized
     preprint arXiv:2501.09136, 2025.                                              feedback in massive open online courses: Harnessing the power of
                                                                                   langchain and openai api,” Electronics, vol. 13, no. 10, p. 1960, 2024.
[14] S. Yao, J. Zhao, D. Yu, N. Du, I. Shafran, K. Narasimhan, and Y. Cao,
     “React: Synergizing reasoning and acting in language models,” in         [33] Y.-H. Jiang, R. Li, Y. Zhou, C. Qi, H. Hu, Y. Wei, B. Jiang, and Y. Wu,
     International Conference on Learning Representations (ICLR), 2023.            “Ai agent for education: von neumann multi-agent system
                                                                                   framework,” arXiv preprint arXiv:2501.00083, 2024.
[15] S. Yao, D. Yu, J. Zhao, I. Shafran, T. Griffiths, Y. Cao, and K.
     Narasimhan, “Tree of thoughts: Deliberate problem solving with large     [34] S. Yue, T. Huang, Z. Jia, S. Wang, S. Liu, Y. Song, X. Huang, and Z.
     language models,” Advances in neural information processing                   Wei, “Multi-agent simulator drives language models for legal intensive
     systems, vol. 36, pp. 11 809–11 822, 2023.                                    interaction,” arXiv preprint arXiv:2502.06882, 2025.
[16] S. Hao, Y. Gu, H. Ma, J. J. Hong, Z. Wang, D. Z. Wang, and Z. Hu,        [35] K. Qian, L. Mao, X. Liang, Y. Ding, J. Gao, X. Wei, Z. Guo, and J. Li,
     “Reasoning with language model is planning with world model,”                 “Ai agent as urban planner: Steering stakeholder dynamics in urban
     arXiv preprint arXiv:2305.14992, 2023.                                        planning via consensus-based multi-agent reinforcement learning,”
                                                                                   arXiv preprint arXiv:2310.16772, 2023.
[17] A. Vashishtha, A. G. Reddy, A. Kumar, S. Bachu, V. N.
     Balasubrama-nian, and A. Sharma, “Causal inference using llm-guided      [36] F. Xu, J. Zhang, C. Gao, J. Feng, and Y. Li, “Urban generative
     discovery,” arXiv preprint arXiv:2310.15117, 2023.                            intelligence (ugi): A foundational platform for agents in embodied
[18] M. Ahn, A. Brohan, N. Brown, Y. Chebotar, O. Cortes, B. David,                city environment,” arXiv preprint arXiv:2312.11813, 2023.

     C. Finn, C. Fu, K. Gopalakrishnan, K. Hausman et al., “Do as i           [37] J. Li, Y. Lai, W. Li, J. Ren, M. Zhang, X. Kang, S. Wang, P. Li, Y.-Q.
     can, not as i say: Grounding language in robotic affordances,” arXiv           Zhang, W. Ma et al., “Agent hospital: A simulacrum of hospital
     preprint arXiv:2204.01691, 2022.                                               with evolvable medical agents,” arXiv preprint arXiv:2405.02957, 2024.

[19] W. Huang, F. Xia, T. Xiao, H. Chan, J. Liang, P. Florence, A. Zeng,      [38] R. Li, “An artificial intelligence agent technology based web distance
     J. Tompson, I. Mordatch, Y. Chebotar et al., “Inner monologue:                education system,” Journal of Intelligent & Fuzzy Systems, vol. 40, no. 2,
     Embod-ied reasoning through planning with language models,”                   pp. 3289–3299, 2021.
     arXiv preprint arXiv:2207.05608, 2022.                                   [39] J. Cui, M. Ning, Z. Li, B. Chen, Y. Yan, H. Li, B. Ling, Y. Tian, and L.
                                                                                   Yuan, “Chatlaw: A multi-agent collaborative legal assistant with
[20] O. Topsakal and T. C. Akinci, “Creating large language model
                                                                                   knowledge graph enhanced mixture-of-experts large language model,”
     appli-cations utilizing langchain: A primer on developing llm apps
                                                                                   arXiv preprint arXiv:2306.16092, 2023.
     fast,” in International Conference on Applied Engineering and
     Natural Sciences, vol. 1, no. 1, 2023, pp. 1050–1056.                    [40] “Model context protocol,” https:// modelcontextprotocol.io/, n.d., ac-
[21] B. Auffarth, Generative AI with LangChain: Build large language               cessed: 2025-04-13.
     model (LLM) apps with Python, ChatGPT, and other LLMs. Packt             [41] Z. Deng, Y. Guo, C. Han, W. Ma, J. Xiong, S. Wen, and Y. Xiang, “Ai
     Publishing Ltd, 2023.                                                         agents under threat: A survey of key security challenges and future
[22] C. Zhang, S. He, L. Li, S. Qin, Y. Kang, Q. Lin, and D. Zhang, “Api           pathways,” ACM Computing Surveys, vol. 57, no. 7, pp. 1–36, 2025.

     agents vs. gui agents: Divergence and convergence,” arXiv preprint       [42] X. Hou, Y. Zhao, S. Wang, and H. Wang, “Model context protocol (mcp):
     arXiv:2503.11069, 2025.                                                       Landscape, security threats, and future research directions,” arXiv
                                                                                   preprint arXiv:2503.23278, 2025.
[23] B. Xu, Z. Peng, B. Lei, S. Mukherjee, Y. Liu, and D. Xu, “Rewoo:
     De-coupling reasoning from observations for efficient augmented          [43] I. Labs, “Mcp: Building a secure execution environment for agentic
     language models,” arXiv preprint arXiv:2305.18323, 2023.                      workflows,” https:// invariantlabs.ai/blog/mcp-security, 2024, accessed:
                                                                                   2025-04-14.
[24] D. Lee, N. He, P. Kamalaruban, and V. Cevher, “Optimization for
     reinforcement learning: From a single agent to cooperative agents,”      [44] Y. He, E. Wang, Y. Rong, Z. Cheng, and H. Chen, “Security of ai agents,”
     IEEE Signal Processing Magazine, vol. 37, no. 3, pp. 123–135, 2020.           arXiv preprint arXiv:2406.08689, 2024.

[25] D. F. Jones, S. K. Mirrazavi, and M. Tamiz, “Multi-objective meta-       [45] F. He, T. Zhu, D. Ye, B. Liu, W. Zhou, and P. S. Yu, “The emerged
     heuristics: An overview of the current state-of-the-art,” European            security and privacy of llm agent: A survey with case studies,”
     journal of operational research, vol. 137, no. 1, pp. 1–9, 2002.              arXiv preprint arXiv:2407.19354, 2024.
                                                                              [46] M. Cemri, M. Z. Pan, S. Yang, L. A. Agrawal, B. Chopra, R. Tiwari,
[26] Z. He, R. Abhyankar, V. Srivatsa, and Y. Zhang, “Cognify: Super-
     charging gen-ai workflows with hierarchical autotuning,” arXiv                K. Keutzer, A. Parameswaran, D. Klein, K. Ramchandran et al., “Why
     preprint arXiv:2502.08056, 2025.                                              do multi-agent llm systems fail?” arXiv preprint arXiv:2503.13657, 2025.
[27] C. Yang, X. Wang, Y. Lu, H. Liu, Q. V. Le, D. Zhou, and                  [47] J. Wang, Y. Hong, J. Wang, J. Xu, Y. Tang, Q.-L. Han, and J. Kurths,
     X. Chen, “Large language models as optimizers,” arXiv preprint                “Cooperative     and   competitive   multi-agent  systems:    From
     arXiv:2309.03409, 2023.                                                       optimization to games,” IEEE/CAA Journal of Automatica Sinica, vol.
                                                                                   9, no. 5, pp. 763–783, 2022.
[28] S. Gao, R. Zhu, Z. Kong, A. Noori, X. Su, C. Ginder, T. Tsiligkaridis,
     and M. Zitnik, “Txagent: An ai agent for therapeutic reasoning           [48] B. Wang, W. He, P. He, S. Zeng, Z. Xiang, Y. Xing, and J. Tang,
     across a universe of tools,” arXiv preprint arXiv:2503.10970, 2025.           “Unveiling privacy risks in llm agent memory,” arXiv preprint
                                                                                   arXiv:2502.13172, 2025.
[29] H. Ni, Y. Wang, and H. Liu, “Planning, living and judging: A
     multi-agent llm-based framework for cyclical urban planning,” arXiv      [49] S. Kusal, S. Patil, J. Choudrie, K. Kotecha, S. Mishra, and A. Abraham,
     preprint arXiv:2412.20505, 2024.                                              “Ai-based conversational agents: a scoping review from technologies
                                                                                   to future directions,” IEEE Access, vol. 10, pp. 92 337–92 356, 2022.
[30] H. Yang, B. Zhang, N. Wang, C. Guo, X. Zhang, L. Lin, J. Wang, T.
     Zhou, M. Guan, R. Zhang et al. , “ Finrobot: an open- source ai agent    [50] D. Yadav, R. Jain, H. Agrawal, P. Chattopadhyay, T. Singh, A. Jain, S. B.
     platform for financial applications using large language models,”             Singh, S. Lee, and D. Batra, “Evalai: Towards better evaluation
     arXiv preprint arXiv:2405.14767, 2024.                                        systems for ai agents,” arXiv preprint arXiv:1902.03570, 2019.

[31] X. Han, N. Wang, S. Che, H. Yang, K. Zhang, and S. X. Xu,                [51] Z. Xi, W. Chen, X. Guo, W. He, Y. Ding, B. Hong, M. Zhang, J. Wang,
     “Enhanc-ing investment analysis: Optimizing ai-agent collaboration            S. Jin, E. Zhou et al., “The rise and potential of large language
     model based agents: A survey,” Science China Information Sciences,          [64] Y. Sun, S. Wang, S. Feng, S. Ding, C. Pang, J. Shang, J. Liu, X. Chen, Y.
     vol. 68, no. 2, p. 121101, 2025.                                                 Zhao, Y. Lu et al., “Ernie 3.0: Large-scale knowledge enhanced pre-
                                                                                      training for language understanding and generation,” arXiv preprint
[52] R. Stern, N. Sturtevant, A. Felner, S. Koenig, H. Ma, T. Walker, J. Li,          arXiv:2107.02137, 2021.
     D. Atzmon, L. Cohen, T. Kumar et al., “Multi-agent pathfinding: Defi-
     nitions, variants, and benchmarks,” in Proceedings of the                   [65] FlowiseAI Contributors, “Flowise: Drag & drop ui to build llm apps with
     International Symposium on Combinatorial Search, vol. 10, no. 1, 2019,            langchain,” https://github.com/FlowiseAI/Flowise, 2024, accessed: 2025-
     pp. 151–158.                                                                      04-14.

[53] I. Ivanashev, A. Andreychuk, and K. Yakovlev, “Analysis of the anytime      [66] LangChain Contributors, “Langgraph: Stateful multi-actor workflow
     mapf solvers based on the combination of conflict-based search (cbs)             library for llm applications,” https://github.com/langchain-ai/langgraph,
     and focal search (fs),” in Mexican International Conference on                   2024, accessed: 2025-04-14.
     Artificial Intelligence. Springer, 2022, pp. 368–382.                       [67] A. Fourney, G. Bansal, H. Mozannar, C. Tan, E. Salinas, F. Niedtner, G.
[54] agentUniverse Contributors, “agentuniverse: Multi-agent ecosystem for            Proebsting, G. Bassman, J. Gerrits, J. Alber et al., “Magentic-one: A
     autonomous agents,” https://github.com/agentuniverse-ai/agentUniverse,           generalist multi-agent system for solving complex tasks,” arXiv preprint
                                                                                      arXiv:2411.04468, 2024.[68] n8n-io, “n8n: Fair-code workflow
     2024, accessed: 2025-04-14.
                                                                                      automation      platform   with    powerful    ui   and    integrations,”
[55] W. Chen, Y. Su, J. Zuo, C. Yang, C. Yuan, C. Qian, C.-M. Chan, Y. Qin,           https://github.com/n8n-io/n8n, 2024, accessed: 2025-04-14.
     Y. Lu, R. Xie et al., “Agentverse: Facilitating multi-agent col-            [68] n8n-io, “n8n: Fair-code workflow automation platform with powerful ui
     laboration and exploring emergent behaviors in agents,” arXiv                    and integrations,” https://github.com/n8n-io/n8n, 2024, accessed: 2025-
     preprint arXiv:2308.10848, 2023.                                                 04-14.
[56] Agno Contributors, “Agno: An agentic workflow framework for llm             [69] L. Zhang, T. Zhao, H. Ying, Y. Ma, and K. Lee, “Omagent: A multi-
     applications,” https://github.com/agno-agi/agno, 2024, accessed: 2025-04-        modal agent framework for complex video understanding with task
     14.                                                                              divide-and-conquer,” arXiv preprint arXiv:2406.16620, 2024.
[57] G. Li, H. A. A. K. Hammoud, H. Itani, D. Khizbullin, and B Ghanem,          [70] OpenAI, “Swarm: Multi-agent framework by openai,”
     “Camel: Communicative agents for ”mind” exploration of large language            https://github.com/openai/swarm, 2024, accessed: 2025-04-14.
     model society,” in Thirty-seventh Conference on Neural Information
     Processing Systems, 2023.                                                   [71] Agno Contributors, “Phidata: A framework for building multi-modal
                                                                                      agents     with   memory,     knowledge,     tools,   and    reasoning,”
[58] C. Qian, W. Liu, H. Liu, N. Chen, Y. Dang, J. Li, C. Yang, W. Chen, Y.           https://github.com/agno-agi/phidata, 2024, accessed: 2025-04-14.
     Su, X. Cong et al., “Chatdev: Communicative agents for software
     development,” arXiv preprint arXiv:2307.07924, 2023.                        [72] QwenLM Team, “Qwen-agent,” https://github.com/QwenLM/Qwen-
                                                                                      Agent, 2024, accessed: 2025-04-14.
[59] Coze Contributors, “Coze: An open framework for building agentic
     applications,” https://github.com/coze-dev/coze, 2024, accessed: 2025-      [73] Microsoft, “Semantic kernel,” https://github.com/microsoft/semantic-
     04-14.                                                                           kernel, 2024, accessed: 2025-04-14.
[60] L. Zhang, Z. Ji, and B. Chen, “Crew: Facilitating human-ai teaming          [74] Y. Zhao, M. Hategan, B. Clifford, I. Foster, G. Von Laszewski, V. Nefe-
     research,” arXiv preprint arXiv:2408.00170, 2024.                                dova, I. Raicu, T. Stef-Praun, and M. Wilde, “Swift: Fast, reliable,
                                                                                      loosely coupled parallel computation,” in 2007 IEEE Congress on
[61] OpenAI, “Introducing deep research: Openai’s new system for collab-              Services (Services 2007). IEEE, 2007, pp. 199–206.
     orative reasoning,” https://openai.com/index/introducing-deep-research/,
     2024, accessed: 2025-04-14.                                                 [75] Y. Zhao, J. Dobson, I. Foster, L. Moreau, and M. Wilde, “A notation and
                                                                                      system for expressing and executing cleanly typed workflows on messy
[62] LangGenius Contributors, “Dify: Open-source llm application devel-               scientific data,” ACM Sigmod Record, vol. 34, no. 3, pp. 37–43, 2005.
     opment platform,” https://github.com/langgenius/dify, 2024, accessed:
     2025-04-14.                                                                 [76] Google Developers, “Agent2agent Protocol(A2A)”
                                                                                      https://developers.googleblog.com/en/a2a-a-new-era-of-agent-
[63] O. Khattab, A. Singhvi, P. Maheshwari, Z. Zhang, K. Santhanam, S.                interoperability, 2024, accessed: 2025-04-10.
     Vardhamanan, S. Haq, A. Sharma, T. T. Joshi, H. Moazam et al., “Dspy:
     Compiling declarative language model calls into self-improving
     pipelines,” arXiv preprint arXiv:2310.03714, 2023.

