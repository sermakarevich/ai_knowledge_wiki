# AgentOrchestra: Orchestrating Multi-Agent Intelligence with the Tool-Environment-Agent(TEA) Protocol
> PDF pinned (not copied): https://arxiv.org/abs/2506.12508 — work source.pdf is 10700260 bytes (> 2 MB limit), see ~/.local/share/agentic_factory/distill/research-multi-agent-systems-agentic-factories-su-2ccb/src-50/.
Source: https://arxiv.org/abs/2506.12508
Kind: pdf
Fetched: 2026-10-08T12:57:54.410498+00:00
Tool: pdftotext
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/agentic_factories_survey_202610
Topic: multi_agent_systems

                                                  AgentOrchestra: Orchestrating Multi-Agent Intelligence with the
                                                           Tool-Environment-Agent(TEA) Protocol

                                                      Wentao Zhang1,† , Liang Zeng1,† , Yuzhen Xiao1 , Yongcong Li1 , Ce Cui1 ,
                                                            Yilei Zhao2 , Rui Hu1 , Yang Liu1 , Yahui Zhou1 , Bo An2,1,‡
                                                                 1
                                                                   Skywork AI 2 Nanyang Technological University
                                                                   zhangwent963@gmail.com, bo.an@ntu.edu.sg


                                                                 Abstract                                     Dimension                  TEA (Ours)          A2A          MCP

                                             Recent advances in LLM-based agent systems                       Core Entities            Tool, Env, Agent   Agent, Tool   Model, Tool




arXiv:2506.12508v6 [cs.AI] 28 May 2026
                                             have shown promise on complex, long-horizon                      Lifecycle & Versioning         ✓                ×             ×
                                                                                                              Entity Transformations         ✓                ×             ×
                                             tasks, but existing agent protocols (e.g., A2A
                                                                                                              Self-Evolution                 ✓                ×             ×
                                             and MCP) do not adequately support lifecycle-
                                                                                                              Open Ecosystem                 ✓                ▲             ▲
                                             aware coordination across agents, tools, and
                                             environments. To address this limitation, we
                                                                                                             Table 1: Comparison of TEA Protocol with A2A and
                                             introduce the Tool-Environment-Agent (TEA)
                                                                                                             MCP. ✓ Supported; ▲ Partial; × Not supported.
                                             protocol, a unified abstraction that models these
                                             components as first-class, versioned resources                  xAI, 2025). Yet cross-environment generaliza-
                                             with explicit lifecycles. TEA supports end-
                                                                                                             tion remains limited. Context is scattered across
                                             to-end context and version management, im-
                                             proving traceability and reproducibility, while                 prompts and logs, environment integration relies on
                                             also enabling continual self-evolution of agent-                brittle glue code, and agent-associated components
                                             associated components1 . Building on TEA,                       are typically fixed rather than improved through
                                             we present AGENT O RCHESTRA, a hierarchi-                       execution feedback.
                                             cal multi-agent framework in which a cen-                          Current agent protocols also fall short as a gen-
                                             tral planner coordinates specialized sub-agents
                                                                                                             eral substrate for scalable agents. As summa-
                                             and dynamically extends capabilities during
                                             execution. Experiments on four challenging
                                                                                                             rized in Table 1, representative protocols such as
                                             benchmarks, spanning expert-level agent tasks                   Google’s A2A (Google, 2025) and Anthropic’s
                                             and scientific/mathematical reasoning, show                     MCP (Anthropic, 2024b) provide important build-
                                             that AGENT O RCHESTRA consistently outper-                      ing blocks, including task-level collaboration and
                                             forms strong baselines; in particular, it achieves              messaging in A2A, and tool/resource schemas, dis-
                                             89.04% on the GAIA Test set, placing it among                   covery, and invocation in MCP. However, three
                                             the leading methods to the best of our knowl-                   protocol-level gaps remain. First, lifecycle and
                                             edge. These results highlight the value of ex-
                                                                                                             context management are fragmented, since nei-
                                             plicit protocol design and hierarchical orches-
                                             tration for building more robust and adaptive                   ther protocol standardizes primitives for main-
                                             multi-agent systems.                                            taining consistent, versioned execution context
                                                                                                             across agent-associated components. Second, self-
                                         1    Introduction                                                   evolution is not supported at the protocol level,
                                         Recent advances in LLM-based agent systems                          since prompts and resources are largely treated
                                         have enabled strong performance on general-                         as externally maintained assets rather than com-
                                         purpose tasks, including complex long-horizon set-                  ponents refined from execution feedback under
                                         tings, across diverse domains such as web navi-                     traceable versioning. Third, environments are not
                                         gation (OpenAI, 2025; Müller and Žunič, 2024),                     first-class, since they are delegated to application-
                                         computer use (Anthropic, 2024a; Qin et al., 2025),                  specific runtimes rather than managed components
                                         code execution (Wang et al., 2024a), game play-                     with explicit boundaries and constraints. As a re-
                                         ing (Wang et al., 2023; Tan et al., 2024), and re-                  sult, switching agents across environments, reusing
                                         search assistance (OpenAI, 2024; DeepMind, 2024;                    environments, and isolating parallel runs often de-
                                             1
                                                                                                             volve into glue-code orchestration.
                                               Unless otherwise specified, agent-associated components
                                         include prompts, memory/tool/agent/environment code, and               To address these limitations, we propose the
                                         agent outputs (solutions).                                          Tool–Environment–Agent (TEA) protocol, a uni-

                                                                                                         1
fied layer that treats environments, agents, and tools           baselines and achieves 89.04% on GAIA, placing
as explicitly managed components. TEA standard-                  it among the leading methods to the best of our
izes component identifiers, version semantics, and               knowledge.
run-scoped context, allowing execution state and
artifacts to remain traceable across iterations. It          2     Related Work
also introduces closed-loop evolution hooks driven
                                                             2.1    Tool and Agent Protocols
by execution feedback and models environments
as first-class components with explicit boundaries           Recent protocols standardize tool interfaces and
and constraints, such as web sandboxes, file sys-            agent communication. For instance, MCP (An-
tems, and code execution runtimes. Together, these           thropic, 2024b) unifies tool integration for LLMs,
abstractions make agent construction more com-               while A2A (Google, 2025) enables agent-to-agent
posable, reusable, and reproducible in practice. De-         messaging and coordination. Other efforts, such
tailed motivations for the TEA protocol and in-              as the Agent Network Protocol (ANP) (Ehtesham
depth comparisons with existing protocols are pro-           et al., 2025) and frameworks like SAFEFLOW (Li
vided in Appendix A, B.                                      et al., 2025), enhance interoperability and safety
   Based on the TEA protocol, we develop AGEN -              in multi-agent systems. While these protocols pro-
T O RCHESTRA , a hierarchical multi-agent frame-             vide essential building blocks, they primarily treat
work for general-purpose task solving. AGEN -                agents and tools as isolated service endpoints, often
T O RCHESTRA uses a central planner to decom-                overlooking environments as dynamic, first-class
pose a user objective and delegate sub-tasks to              components. TEA extends these existing standards
specialized agents for research, web navigation,             rather than replacing them. By integrating tools, en-
analysis, tool synthesis, and reporting. Unlike flat         vironments, and agents into a unified context-aware
coordination, where an orchestrator must select              framework, TEA resolves protocol fragmentation
from a growing global pool of agents and tools               with integrated lifecycle and version management
and often accumulates irrelevant context, AGEN -             missing in MCP or A2A.
T O RCHESTRA adopts hierarchical delegation with
                                                             2.2    General-Purpose Agents
localized tool ownership. The planner routes each
sub-task to a domain-specific sub-agent (or envi-            Integrating tools with LLMs represents a paradigm
ronment), which exposes only a curated toolset               shift, enabling agents to exhibit enhanced flexi-
and local context. This turns global coordination            bility, cross-domain reasoning, and natural lan-
into a sequence of localized routing decisions. As           guage interaction (Liang and Tong, 2025). Such
a result, the framework supports tree-structured             systems have demonstrated efficacy across di-
expansion while keeping the orchestrator’s deci-             verse domains, including web browsing (OpenAI,
sion scope bounded. AGENT O RCHESTRA also                    2025; Müller and Žunič, 2024), computer oper-
incorporates a self-evolution module that leverages          ation (Anthropic, 2024a; Qin et al., 2025), code
TEA’s lifecycle and versioning mechanisms to re-             execution (Wang et al., 2024a), and game play-
fine agent-associated components from execution              ing (Wang et al., 2023; Tan et al., 2024). Stan-
feedback. Our contributions are threefold:                   dardized interfaces like OpenAI’s Function Call-
                                                             ing and Anthropic’s MCP (OpenAI, 2023; An-
• We introduce the TEA protocol, which unifies               thropic, 2024b), alongside frameworks such as
  environments, agents, and tools as first-class, ver-       ToolMaker (Wölflein et al., 2025), have further
  sioned components with lifecycles to support con-          streamlined the synthesis of LLM-compatible tools.
  text management and execution.                             Building upon these foundations, multi-agent archi-
                                                             tectures like MetaGPT (Hong et al., 2023) demon-
• We develop AGENT O RCHESTRA, a hierarchical
                                                             strate the potential of specialized agent coordi-
  multi-agent system built on TEA, demonstrat-
                                                             nation for complex problem-solving. However,
  ing scalable orchestration through tree-structured
                                                             many current approaches still struggle with ef-
  routing and feedback-driven self-evolution.
                                                             ficient communication, dynamic role allocation,
• We conduct extensive evaluations on four chal-             and scalable teamwork. The emergence of gen-
  lenging benchmarks, including ablations to iso-            eralist frameworks, including Manus (Shen and
  late the effects of key components. AGEN -                 Yang, 2025), OpenHands (Wang et al., 2024b),
  T O RCHESTRA consistently outperforms strong               and smolagents (Roucher et al., 2025), has ad-

                                                         2
                            Researcher      Analyzer     Browser   Manager                                  the memory manager coordinates persistence via
                                                                                                            session-based concurrency control; iv) the dynamic
                                        Agent Context Protocol (ACP)                                        manager enables runtime code execution and seri-
                                                 Agents                                                     alization; v) the version manager maintains evolu-
                                                                                                            tion histories for all components; and vi) the tracer
                                  A2T                              E2A
                                                                                                            records comprehensive execution trajectories and
                                         T2A                 A2E
                                                                                                            system-wide telemetry, serving as a data collection
                                     Tool-Environment-Agent
                                              (TEA)                                                         engine for audit, debugging, and the synthesis of
                                                   E2T
                          Tools                                            Envs                             high-quality datasets for agent training.
                                                   T2E

              Tool Context Protocol (TCP)                    Environment Context Protocol (ECP)
                                                                                                            3.2   Core Protocols
                                                                                                            The TEA Protocol defines three core context proto-
       Bash   Python         Mdify           Web             Browser     Computer Mobile Files Github
                                                                                                            cols: the Tool Context Protocol (TCP), the Envi-
      Figure 1: Architecture of the TEA Protocol.                                                           ronment Context Protocol (ECP), and the Agent
                                                                                                            Context Protocol (ACP). These protocols share
vanced unified perception and tool-augmented ac-
                                                                                                            a unified architectural design, each implemented
tion. While recent efforts like Alita (Qiu et al.,
                                                                                                            through two core components: a context manager
2025) explore minimal predefinition and maximal
                                                                                                            for context engineering, lifecycle management, and
self-evolution, these systems often lack unified pro-
                                                                                                            semantic retrieval, and a server that exposes stan-
tocols for cross-layer resource management. This
                                                                                                            dardized interfaces to other system modules. Each
gap motivates our proposal of the TEA Protocol
                                                                                                            protocol generates a unified contract document
and AGENT O RCHESTRA.
                                                                                                            (analogous to Agent Skills (Anthropic, 2025)) that
3     The TEA Protocol                                                                                      aggregates all registered components’ descriptions
                                                                                                            to facilitate resource discovery and usage.
The TEA Protocol is fundamentally designed                                                                     Tool Context Protocol. TCP fundamentally ex-
around coroutine-based asynchronous execution,                                                              tends MCP (Anthropic, 2024b) by introducing in-
enabling concurrent task processing and parallel                                                            tegrated context engineering and comprehensive
multi-agent coordination. As illustrated in Fig-                                                            lifecycle management. Implemented through a
ure 1, the protocol architecture comprises three                                                            ToolContextManager and a TCPServer, it supports
primary layers: i) Basic Managers provide founda-                                                           seamless tool loading from both local registries and
tional services through six specialized components                                                          persistent configurations. During registration, TCP
(model, prompt, memory, dynamic, version, and                                                               automatically synthesizes multiple representation
tracer); ii) Core Protocols define the Tool Con-                                                            formats, including function-calling schemas for
text Protocol (TCP), Environment Context Protocol                                                           LLM interfaces, natural language descriptions for
(ECP), and Agent Context Protocol (ACP), each im-                                                           documentation, and type-safe argument schemas
plemented through a context manager for lifecycle                                                           for validation, providing LLMs with rich seman-
engineering and a server for standardized orchestra-                                                        tic information for accurate parameter inference.
tion; and iii) Protocol Transformations establish                                                           Furthermore, TCP incorporates a robust version-
bidirectional conversion pathways (e.g., A2T, E2T,                                                          ing system and a semantic retrieval mechanism
A2E) enabling dynamic role reconfiguration. Addi-                                                           based on vector embeddings, ensuring that tools
tionally, the protocol incorporates a Self-Evolution                                                        can evolve over time while remaining easily dis-
Module that wraps agent-associated components as                                                            coverable through similarity-based queries.
evolvable variables for iterative optimization. De-                                                            Environment Context Protocol. ECP addresses
tails and formalization can be found in Appendix C.                                                         the lack of unified interfaces in current agent sys-
                                                                                                            tems by formalizing computational environments
3.1    Basic Managers                                                                                       as first-class components with distinct observation
The Basic Managers constitute the foundation of                                                             and action spaces. Following an architectural pat-
the TEA Protocol, providing essential services                                                              tern similar to TCP, it employs an Environment-
through six specialized managers: i) the model                                                              ContextManager to maintain state coherence and
manager abstracts heterogeneous LLM backends                                                                manage the contextual execution environments re-
through a unified interface; ii) the prompt man-                                                            quired by tools. ECP automatically discovers and
ager handles prompt lifecycle and versioning; iii)                                                          registers environment-specific actions, converting

                                                                                                        3
them into standardized interfaces that agents can in-           faces, enabling agents to interact with environ-
voke via action toolkits. This design enables agents            ments through consistent tool calls. For example,
to operate across heterogeneous domains, such as                browser actions such as Navigate and Click can
browsers or file systems, without bespoke adap-                 be consolidated into a context-aware toolkit.
tations, while leveraging versioning and semantic           • Tool-to-Environment (T2E). Elevates a collec-
retrieval to manage environment-level capabilities.           tion of tools into an environment abstraction
   Agent Context Protocol. ACP establishes a uni-             where functions become actions within a coher-
fied framework for the registration, representation,          ent action space governed by shared state. For
and orchestration of autonomous agents, overcom-              example, a development toolkit can be encapsu-
ing the poor interoperability and fragmented at-              lated as a programming environment for sequen-
tribute definitions in existing multi-agent systems.          tial code-edit-compile-debug workflows.
It utilizes an AgentContextManager to maintain
agent states and execution contexts, providing a            • Agent-to-Environment (A2E). Encapsulates an
foundation for persistent coordination across tasks           agent as an interactive environment by exposing
and sessions. ACP captures semantically enriched              its decision rules and state dynamics as an op-
metadata regarding agents’ roles, competencies,               erational context for other agents. For example,
and objectives, and formalizes the modeling of                a market agent can be represented as an envi-
complex inter-agent dynamics, including coopera-              ronment that provides trading rules and dynamic
tive, competitive, and hierarchical configurations.           responses for training.
By embedding structured contextual descriptions             • Environment-to-Agent (E2A). Embeds reason-
and maintaining relationship representations, ACP             ing and adaptive decision-making into an envi-
facilitates adaptive collaboration and systematic             ronment’s dynamics, transforming it into an au-
integration within the broader TEA ecosystem.                 tonomous agent that can initiate behaviors and
                                                              enforce constraints. For example, a game envi-
3.3   Protocol Transformations
                                                              ronment can be elevated into an opponent agent
While TCP, ECP, and ACP provide independent                   that adapts its strategy to the player’s actions.
specifications for tools, environments, and agents,
practical deployment requires seamless interoper-           3.4    Self-Evolution Module
ability across these protocols. Well-defined trans-         The Self-Evolution Module enables agents to con-
formation pathways are essential for enabling com-          tinuously improve performance by optimizing sys-
putational components to assume alternative roles           tem components during task execution. It wraps
and exchange contextual information in a princi-            evolvable components, including prompts, tool/a-
pled manner. These transformations constitute the           gent/environment/memory code, and successful
foundation for dynamic role reconfiguration, allow-         execution solutions, as variables for iterative op-
ing components to flexibly adapt their functional           timization. The module employs two primary
scope in response to evolving task requirements             methods: textgrad (Yuksekgonul et al., 2025) for
and system constraints. We identify six fundamen-           gradient-based refinement and self-reflection for
tal categories of protocol transformations:                 strategic analysis. Optimized components are auto-
                                                            matically registered as new versions via the version
• Agent-to-Tool (A2T). Encapsulates an agent’s
                                                            manager, ensuring that subsequent tasks leverage
  capabilities and reasoning into a standardized
                                                            improved capabilities while maintaining access to
  tool interface while preserving awareness. For ex-
                                                            historical records for analysis and rollback.
  ample, a deep researcher workflow can be pack-
  aged as a general-purpose search tool.                    4     AgentOrchestra
• Tool-to-Agent (T2A). Treats tools as operational          AGENT O RCHESTRA is a concrete instantiation of
  actuators by mapping an agent’s goals into pa-            the TEA Protocol, designed as a hierarchical multi-
  rameterized tool invocations, aligning reasoning          agent framework that integrates high-level planning
  with tool constraints. For example, a data anal-          with modular agent collaboration. As illustrated in
  ysis agent may invoke SQL tools to query struc-           Figure 2, AGENT O RCHESTRA features a central
  tured databases.                                          planning agent that decomposes complex objec-
• Environment-to-Tool (E2T). Converts actions               tives and delegates sub-tasks to a team of special-
  of environments into standardized tool inter-             ized sub-agents. This section outlines our agent

                                                        4
                                                                                                          Planning Agent
                                                    Tools                                                                                                                                                                    Task                          Planner
                                                                                                                                                              Planning Tool
                                                                                                                                                       Create, update, and manage plans

                                                    Actions
                                                              create Create a new plan delete Delete the plan
                                                                                                                                                    for complex tasks simultaneously
                                                              update Update the plan      mark        Mark step as completed                           Track execution states                            Researcher                                                             Browser



                         User Objectives
                                                    Planning

                                                        Interprete                         Decompose                                     Assign
                                                                                                                                                                         sub-agent A                          Analyzer                       。。。                                Generator
                                                                                                                                                                         sub-agent B
                                                        user tasks                         into manageable                               to specialized                  tool C
                                                                                           sub-tasks                                     sub-agents           Feedback        ……
                                                                                                                                                                                                                                                           Reporter
                                                                                                             &
                                                          Objective Shifts (Update Plans)                                Unexpected Errors                                                                                                  Answer


                Deep Researcher Agent                                                   Browser Use Agent                                             Deep Analyzer Agent                        Tool Generator Agent                                             Reporter Agent

                 Optimize                  Search        Refine                        Decide           Browser              Record                       Organize     Reason and                  Tool      Tool           Tool                                  Add                 Export
                 Queries                    Tools        Insight                       Actions          Actions              Results                   Diverse Formats Summarize                 Retrieval Creation        Reuse                                Content               Report


                                                                                                                                               Agent Context Protocol (ACP)
                                             Tool Context Protocol (TCP)                                                                                                                                                           Environment Context Protocol (ECP)
                                                                                                                                                                Agents
                                                                         A2                                         E2
                                                                              T                                          T                                                                                        Rules                               Rules                                     Rules
                                                                                                                                                                                                                                                       …
                                                                                            goto           scroll                                                                                           name: browser                                                                name: computer
                                                                                                                                                                                                              description                         Actions                                   description
                                                                                            input          click                                                                                           <state>…</state>                   read             move                      <state>…</state>
       Bash       Python                                                                                                                       T                                                     <interaction>…</interaction>                                                  <interaction>…</interaction>
                                                    Searcher       Analyzer                      Browser                                       A2                                 E2
                                                                                                                                                                                    A
                                                                                                                                                                                                              Actions                         write            copy                             Actions
                                                                                            clone         commit                                      T2
                                                                                                                                                          A                 A2
                                                                                                                                                                              E                           goto            scroll                                                        click            scroll
                                                        Agent Tools                                                                                                                                                                           File System
                                                                                            create         push
                                                                                                                                                                                                          input           click                                        T2
              Mdify                                                                                                                               Tool-Environment-Agent                                                                          Rules                     E         keypress            type
                                                                                                  Github                                                                                                          State                                …                                         State
                                                                                            click          scroll
                                                                                                                                                           (TEA)                                                                          Git toolkits Repo toolkits
                                                                                                                                                                  E2T                                                                         clone           commit
                                                                                           keypress        type
                                                     Local         Remote                                                              Tools                                              Envs
                                                                                                                                                                                                                                              create           push
       Web        Todo                                                                           Computer
                                                                                                                                                                  T2E
       General Tools                                     MCP Tools                     Environment Tools                                                                                                    Browser                           Github&Git                                 Computer

                                                                                                                               Basic Managers                                                                                                                  Self-Evolution Module
                                    Model                                 Memory                              Prompt                                Dynamic                       Version                                                                             TextGrad/Self-
                                                                                                                                                                                                         Tracer
                                   Manager                                Manager                             Manager                               Manager                       Manager                                                                               Reflection



                      Figure 2: Architecture of AGENT O RCHESTRA implemented based on TEA protocol.

design principles and the architecture of both plan-                                                                                                                       recorded back into memory to refine subsequent
ning and specialized sub-agents. Details can be                                                                                                                            reasoning cycles. This iterative loop continues un-
found in Appendix D.                                                                                                                                                       til the task objectives are satisfied or a termination
                                                                                                                                                                           condition is reached. Further details are provided
4.1   Agent Design Principles                                                                                                                                              in Appendix D.1.

Within the TEA Protocol framework, agents are                                                                                                                              4.2            Planning Agent
autonomous components that follow a structured
interaction model with six core components. i)                                                                                                                             The planning agent is the central orchestrator of
Agent: Managed via the ACP for registration and                                                                                                                            AGENT O RCHESTRA. It interprets the user goal,
coordination. ii) Environment: External con-                                                                                                                               decomposes it into sub-tasks, and dispatches them
text and resources managed by the ECP, exposing                                                                                                                            to specialized sub-agents or TCP tools via ACP-
unified interfaces for observation and action. iii)                                                                                                                        mediated communication while tracking global
Model: LLM reasoning engines abstracted by the                                                                                                                             progress and consolidating intermediate feedback.
Basic Managers for model-agnostic interoperabil-                                                                                                                           To enable principled orchestration, it leverages
ity and dynamic switching. iv) Memory: Session-                                                                                                                            long-term memory to guide resource selection and
based persistence that records trajectories and ex-                                                                                                                        dynamically constructs a unified invocation inter-
tracts reusable insights. v) Observation: The cur-                                                                                                                         face, including resources produced through E2T
rent context, including tasks, environment states,                                                                                                                         and A2T transformations. Execution follows an
execution history, and available resources (tools                                                                                                                          iterative loop of interpretation, allocation, and ac-
and sub-agents). vi) Action: TCP-managed, exe-                                                                                                                             tion, with automatic replanning under environment
cuted via parameterized tool calls, where one tool                                                                                                                         shifts or execution failures. Session management
may support multiple actions.                                                                                                                                              and tracer-based logging provide auditability and
   This architectural design facilitates a continu-                                                                                                                        support robust long-horizon task completion.
ous perception–interpretation–action cycle. The
                                                                                                                                                                           4.3            Specialized Sub-Agents
agent first perceives the current observation and
retrieves relevant context from memory. It then in-                                                                                                                        To address diverse real-world challenges, AGEN -
terprets this information through the unified model                                                                                                                        T O RCHESTRA instantiates specialized sub-agents
interface to determine the optimal action. The ac-                                                                                                                         tailored for task domains. These sub-agents are
tion is executed within the managed environment,                                                                                                                           managed via the ACP and coordinate through the
and the resulting state transitions and insights are                                                                                                                       planning agent to execute complex workflows: i)

                                                                                                                                                                    5
Deep Researcher Agent: Specialized for compre-              benchmark tables, Vanilla denotes the base sys-
hensive information gathering through multi-round           tem without self-evolution, and Evolved denotes
research workflows. It performs parallel breadth-           the variant with self-reflection-based evolution.
first searches across multiple engines and recur-           For the scientific and mathematical benchmarks
sively issues follow-up queries until task objectives       in Table 4, we instantiate only the Deep Ana-
are satisfied, producing relevance-ranked, source-          lyzer Agent, since deep web research and browser
cited summaries. ii) Browser Use Agent: Provides            interaction are unnecessary; in this setting, self-
automated, fine-grained web interaction by inte-            evolution is restricted to the analyzer’s prompt
grating both browser and computer environments              and solution traces. We compare five back-
under the ECP. It supports DOM-level and pixel-             bones spanning three reasoning tiers: two lower-
level operations (e.g., mouse movements), achiev-           reasoning models (gpt-4o and gpt-4.1), two
ing unified control over interactive elements. iii)         medium-reasoning models (claude-sonnet-4.5
Deep Analyzer Agent: A workflow-oriented mod-               and grok-4.1-fast), and one higher-reasoning
ule designed for multi-step reasoning on heteroge-          model (gemini-3-flash-preview).
neous multimodal data (e.g., text, PDFs, images,
audio, video or zip). It applies type-specific analy-       5.1   Performance across Benchmarks
sis strategies and iterative refinement to synthesize       GAIA. Figure 3 shows that the AGENT O RCHES -
insights into coherent conclusions. iv) Tool Gen-           TRA Evolved variant achieves 89.04% average ac-
erator Agent: Facilitates intelligent tool evolution        curacy on the GAIA Test set, placing it among
through the automated creation, retrieval, and sys-         the leading reported methods rather than merely
tematic reuse of TCP-compliant tools. It employs            excelling on a single subset. More importantly,
semantic search to identify tools and initiates a           the gains remain strong on the harder partitions,
code synthesis process to develop new capabilities          reaching 85.53% on Level 2 and 81.63% on Level
when gaps are identified. v) Reporter Agent: It             3, which suggests that the framework scales be-
aggregates and harmonizes evidence collected by             yond shallow retrieval-heavy cases. Table 2 further
upstream agents (e.g., the Deep Researcher Agent,           shows that AGENT O RCHESTRA Evolved achieves
Browser Use Agent, and Deep Analyzer Agent),                state-of-the-art performance on the GAIA Valida-
then composes structured markdown with auto-                tion set with 93.33% average accuracy, improving
matically deduplicated references and normalized            over both strong external baselines such as agent-
URLs for consistent source attribution.                     2030 and Alita (87.27%) and our Vanilla variant
                                                            (89.70%). Three findings emerge from these two
5   Empirical Studies                                       results. First, the advantage is concentrated on the
                                                            more agentically demanding settings rather than
This section presents our experimental setup and            only on easy questions, indicating that hierarchi-
results, including benchmark evaluations, baseline          cal decomposition is most useful when the system
comparisons, and comprehensive analysis. Addi-              must coordinate retrieval, interaction, and analysis
tional examples are provided in the Appendix F.             over long horizons. Second, the improvement from
   Experimental Settings. We evaluate AGEN -                Vanilla to Evolved is largest on Validation Level 2
T O RCHESTRA on four benchmarks: two expert-                (+5.26 points) while preserving the strongest Level
level agent benchmarks, GAIA (Mialon et al.,                3 score, suggesting that self-evolution primarily
2023) and HLE (Phan et al., 2025), and                      strengthens robustness in medium-to-hard coor-
two reasoning benchmarks, AIME and GPQA-                    dination regimes instead of overfitting to simple
Diamond (Rein et al., 2024). GAIA contains                  instances. Third, the combination of strong Test
301 test and 165 validation questions, and HLE              performance and Validation SOTA suggests that
contains 2,500 multimodal questions. We re-                 the benefit comes from system design rather than
port pass@1. Unless otherwise specified, the                benchmark-specific tricks: TEA’s explicit environ-
planning agent (m=50), deep researcher (m=3),               ment management reduces failure during cross-
tool generator (m=10), deep analyzer (m=3),                 environment transitions, while online tool refine-
and reporter use gemini-3-flash-preview; the                ment helps recover from capability gaps that would
browser-use agent uses gpt-4.1 (m=5) and                    otherwise stall execution. For future agent systems,
computer-use-preview(4o) (m=50), where m                    these results suggest a clear design lesson: compet-
denotes the maximum number of steps. In all                 itive GAIA performance requires not only stronger

                                                        6
        100           98.9                                                                                                                                                                                                                                                                                                                 GAIA Test
                             95.7 94.6 95.7
                                            93.5
                                                          91.4 92.5
                                                                                                                                                                                                                                                                                                                                    Level1                     Level3
        90                                         89.2
                                                                                                                                                                                                    87.8                                                                       89.0
                                                                                                                                                                                                                                                                                      87.4
                                                                                                                                                                                                                                                                                                                                    Level2                     Average
                                                                      85.0                           85.5          84.9                                                                                                                                                                      85.4
                                                                                                            82.4          81.1                                                               81.6                                                                                                   81.7 80.4
        80                                                                   79.4
                                                                                    77.4                                         77.4
                                                                                                                                        79.9
                                                                                                                                               75.5
                                                                                                                                                                                                                                                                                                              79.7
                                                                                                                                                                                                                                                                                                                     78.1
                                                                                                                                                                                                                                                                                                                            75.4

Score
                                                                                                                                                             73.6                                                                                                                                                                  73.1
                                                                                                                                                      71.7
        70                                                                                 67.6                                                                     69.0
                                                                                                                                                                           67.3
                                                                                                                                                                                                           69.4
                                                                                                                                                                                                                         65.3
                                                                                                                                                                                                                                                                                                                                          68.7
                                                                                                                                                                                                                                                                                                                                                 67.1

                                                                                                                                                                                                                                61.2 61.2
        60                                                                                                                                                                        59.1
                                                                                                                                                                                                                  57.1
                                                                                                                                                                                                                                            55.1
                                                                                                                                                                                                                                                                                                                                                        59.3



        50                                                                                                                                                                                                                                         49.0
                                                                                                                                                                                                                                                          47.5 46.9
                                                                                                                                                                                                                                                                      44.3

        40
                       Too estr
                           lOr ato
                               ch r
                                  est                                                                 Too estr
                                                                                                          lOr ato
                                                                                                              ch r
                                                                                                                 est                                                                         Too estr
                                                                                                                                                                                                 lOr ato
                                                                                                                                                                                                     ch r
                                                                                                                                                                                                        est
                                                                                                                                                                                                                                                                              Too estr
                                                                                                                                                                                                                                                                                  lOr ato
                                                                                                                                                                                                                                                                                      ch r
                                                                                                                                                                                                                                                                                         est
                                                                                                                                                                                                                                                                                         HA    ra
                       Su AW O    HA   Lra                                                            Su AW O    HA   Lra                                                                    Su AW O    HA   Lra                                                              Su AW O
                                                                                                                                                                                                                                                                                 -Ze or
                                                                                                                                                                                                                                                                             h2 ro ld
                                                                                                                                                                                                                                                                               oG -U
                                                                                                                                                                                                                                                                                   PTe ltra   L
                          -Ze or
                      h2 ro ld
                        oG -U
                            PTe ltra                                                                     -Ze or
                                                                                                     h2 ro ld
                                                                                                       oG -U
                                                                                                           PTe ltra                                                                             -
                                                                                                                                                                                            h2 Zero orld
                                                                                                                                                                                              oG -U
                                                                                                                                                                                                  PTe ltra                                                                             -A
                                                                                                                                                                                                                                                                                   De gent
                                                                                                                                                                                                                                                                                       Se arc   h
               rch              -A
                            De gent
                                Se arc                                                        rch              -A
                                                                                                           De gent
                                                                                                               Se arc                                                                rch              -A
                                                                                                                                                                                                  De gent
                                                                                                                                                                                                      Se arc                                                             rch              A
                                                                                                                                                                                                                                                                                     La lita
                                                                                                                                                                                                                                                                                        ng
                                                                                                                                                                                                                                                                                        o3 n fu
              tO                   A
                              La lita
                                 ng      h                                                  tO                    A
                                                                                                             La lita
                                                                                                                ng      h                                                          tO                    A
                                                                                                                                                                                                    La lita
                                                                                                                                                                                                       ng      h                                                       tO           Joy -DR
                                                                                                                                                                                                                                                                                o4 Age
                                                                                                                                                                                                                                                                                    -m nt
                                                                                                                                                                                                                                                                                        ini -DR
              en                 o3
                             Joy -DR  fun                                                  en                   o3
                                                                                                            Joy -DR  fun                                                          en                   o3
                                                                                                                                                                                                   Joy -DR  fun                                                       en
         Ag              o4 Age
                             -m nt
                                 ini -DR                                                                o4 Age
                                                                                                            -m nt
                                                                                                                ini -DR                                                                        o4 Age
                                                                                                                                                                                                   -m nt
                                                                                                                                                                                                       ini -DR
                   Ag                                                                             Ag                                                                                     Ag

                                                                                                                                 Figure 3: GAIA Test Results.
  Agent                                                                                      Level1 Level2 Level3 Avg.                                                                               Agent                                                                                                  Open                                 Score
                           Validation                                                                                                                                                                Gemini 3 Pro                                                                                                –                               45.8
  HF ODR (HuggingFace, 2024) 67.92 53.49 34.62 55.15                                                                                                                                                 Gemini Deep Research                                                                                        –                               46.4
  o3-DR (OpenAI, 2025)             74.29 69.06 47.60 67.36                                                                                                                                           Yunjue Agent                                                                                                ✓                               48.0
  DeSearch (Desearch-ai, 2024) 90.57 72.01 38.46 72.73                                                                                                                                               MiMo-V2.5-Pro                                                                                               ✓                               48.0
  Co-Sight (Zhang et al., 2025)    86.79 73.26 42.31 72.73                                                                                                                                           DeepSeek-V4-Pro-Max                                                                                         ✓                               48.2
                                                                                                                                                                                                     Claude Sonnet 4.6                                                                                           –                               49.0
  Manus (Shen and Yang, 2025) 86.50 70.10 57.69 73.90                                                                                                                                                GPT-5.2 Pro                                                                                                 –                               50.0
  AWorld (Yu et al., 2025)         88.68 77.91 53.85 77.58                                                                                                                                           Kimi K2.5 Thinking                                                                                          ✓                               50.2
  Langfun (Google, 2024)           88.68 80.23 57.69 79.39                                                                                                                                           Muse Spark                                                                                                  –                               50.4
  agent-2030                       96.23 90.70 57.69 87.27                                                                                                                                           Gemini 3.1 Pro                                                                                              –                               51.4
  Alita (Qiu et al., 2025)         88.68 89.53 76.92 87.27                                                                                                                                           GPT-5.4                                                                                                     –                               52.1
                                                                                                                                                                                                     GPT-5.5                                                                                                     –                               52.2
  AGENT O RCHESTRA Vanilla 92.45 88.37 88.46 89.70                                                                                                                                                   Zoom Federated AI                                                                                           –                               53.0
  AGENT O RCHESTRA Evolved 96.23 93.02 88.46 93.33                                                                                                                                                   Claude Opus 4.6                                                                                             –                               53.1
                                                                                                                                                                                                     Gemini 3 Deep Think                                                                                         –                               53.4
  Improvement(%)                                                                             4.09↑ 5.26↑ 0.00                                                4.05↑                                   Kimi K2.6 Thinking                                                                                          ✓                               54.0
                                                                                                                                                                                                     Claude Opus 4.7                                                                                             –                               54.7
                      Table 2: GAIA Validation Results.                                                                                                                                              Poetiq Meta-System                                                                                          –                               55.0
                                                                                                                                                                                                     GPT-5.5 Pro                                                                                                 –                               57.2
                                                                                                                                                                                                     Muse Spark (Contemplating)                                                                                  –                               58.4
base models, but also better task decomposition,                                                                                                                                                     GPT-5.4 Pro                                                                                                 –                               58.7
                                                                                                                                                                                                     Claude Mythos Preview                                                                                       –                               64.7
persistent environment state, and mechanisms for                                                                                                                                                     AGENT O RCHESTRA Vanilla                                                                                    ✓                                55.2
adaptive capability expansion during execution.                                                                                                                                                      AGENT O RCHESTRA Evolved                                                                                    ✓                                59.6
                                                                                                                                                                                                     Improvement(%)                                                                                                                              7.97↑
   HLE. Table 3 shows that AGENT O RCHESTRA
Evolved achieves 59.6 on HLE, improving over                                                                                                                                               Table 3: Leaderboard of the HLE benchmark for Agents
Vanilla by 7.97% and substantially outperforming                                                                                                                                           with Tools (Zoom AI, 2025). Shaded rows mark open-
a broad set of strong agent systems, including open-                                                                                                                                       source systems.
source methods such as Kimi K2.6 Thinking (54.0)
and proprietary systems such as GPT-5.5 Pro (57.2)                                                                                                                                         agent design: competitive performance increas-
and GPT-5.4 Pro (58.7). While Claude Mythos Pre-                                                                                                                                           ingly depends on combining strong base models
view remains the strongest overall system at 64.7,                                                                                                                                         with explicit role decomposition, iterative verifica-
our result places AGENT O RCHESTRA among the                                                                                                                                               tion, and adaptive capability refinement.
leading entries on this expert-level benchmark and                                                                                                                                            GPQA and AIME. Table 4 evaluates self-
establishes a particularly strong position among                                                                                                                                           evolution in a stripped-down setting with mini-
open systems. Three findings emerge from this                                                                                                                                              mal agentic coordination, thereby focusing pri-
comparison. First, HLE appears to reward systems                                                                                                                                           marily on reasoning quality. Three observations
that can sustain structured reasoning over long so-                                                                                                                                        emerge. First, the gains are highly consistent
lution trajectories rather than relying on isolated                                                                                                                                        across model families: the Evolved variant im-
retrieval or short-horizon tool use; this is consis-                                                                                                                                       proves GPQA on all five backbones and improves
tent with our hierarchical design, which allows                                                                                                                                            AIME25 on four of them, with the only flat result
the Planning Agent to preserve global coherence                                                                                                                                            appearing on AIME24 for grok-4.1-fast, where
while specialized agents validate technical details.                                                                                                                                       the base score is already near saturation. This pat-
Second, the improvement from Vanilla to Evolved                                                                                                                                            tern suggests that self-reflection-based evolution
suggests that self-evolution mainly strengthens                                                                                                                                            is not tied to a single model provider or capabil-
domain-specific problem-solving strategies and                                                                                                                                             ity regime. Second, the largest gains occur on
error correction, rather than merely improving                                                                                                                                             the lower- and medium-reasoning backbones, espe-
surface-level evidence collection. Third, the re-                                                                                                                                          cially on the harder mathematical settings. For ex-
maining gap to the top proprietary system indicates                                                                                                                                        ample, gpt-4.1 improves by 71.38% on AIME24
that expert benchmarks such as HLE still stress the                                                                                                                                        and 66.65% on AIME25, while gpt-4o doubles
ceiling of frontier model capability, but the leader-                                                                                                                                      its AIME25 score. This is consistent with the
board also suggests a practical lesson for future                                                                                                                                          view that evolving prompts and solution traces

                                                                                                                                                                                    7
 Agent                 GPQA         AIME24    AIME25        stage gain, improving the average score from 79.07
                         gpt-4o                             to 89.04 and Level 3 from 61.22 to 81.63, which
 Vanilla               47.98        13.34     6.67
 Evolved               58.08        16.67     13.34         highlights the importance of on-demand capability
 Improvement(%)        21.05↑       24.97↑    100↑          expansion once strong planning, retrieval, interac-
                         gpt-4.1                            tion, and analysis are already in place. Overall,
 Vanilla               65.15        23.34     20.00         this cumulative ablation suggests that strong GAIA
 Evolved               67.67        40.00     33.33
 Improvement(%)        3.87↑        71.38↑    66.65↑        performance emerges from the staged composition
                     grok-4.1-fast                          of complementary agent roles rather than from any
 Vanilla              83.33        96.67      90.00         single module in isolation.
 Evolved              89.34        96.67      96.67
                                                               Efficiency analysis. We observe a clear scal-
 Improvement(%)        7.21↑        0.00      7.41↑
                                                            ing trend between task complexity and system cost.
                   claude-sonnet-4.5
 Vanilla              78.28       76.67       73.33         Simple tasks typically complete within 30 seconds
 Evolved              81.44       86.67       90.00
                                                            using approximately 5k tokens, while medium-
 Improvement(%)        4.04↑        13.04↑    22.73↑
                                                            complexity tasks require around 3 minutes and 25k
                 gemini-3-flash-preview
 Vanilla              88.38        83.33      83.33         tokens. Complex multimodal or long-horizon sce-
 Evolved              90.40        93.33      93.33         narios take roughly 10 minutes and 100k tokens.
 Improvement(%)        2.28↑        12.00↑    12.00↑        This pattern suggests that the hierarchical architec-
           Table 4: GPQA and AIME Results.                  ture allocates expensive reasoning and tool use pri-
P R B A T Level 1 Level 2 Level 3 Average Improvement       marily to harder sub-problems, while keeping sim-
✓         54.84     33.96   10.20    36.54      –           pler cases relatively lightweight. In practice, extra
✓✓        86.02     47.17   34.69    57.14   +56.40%        latency and token cost mainly arise for tasks requir-
✓✓✓       89.25     71.07   46.94    72.76   +27.33%
✓✓✓✓      91.40     77.36   61.22    79.07   +8.67%         ing broader evidence, deeper multimodal analysis,
✓ ✓ ✓ ✓ ✓ 98.92     85.53   81.63    89.04   +12.61%        or longer interactions.
                                                               Effectiveness of self-evolution and tool evo-
 Table 5: Sub-agent effectiveness across GAIA Test.
                                                            lution. As shown above, self-evolution remains
can strengthen decomposition and verification in            beneficial even in a stripped-down setting with
models with weaker baseline reasoning. Third,               only the Deep Analyzer Agent, suggesting that
stronger backbones still benefit, although more se-         part of the gain comes from improving reason-
lectively: grok-4.1-fast, claude-sonnet-4.5,                ing structure itself rather than adding more agen-
and gemini-3-flash-preview all improve on                   tic actions. At the same time, the Tool Generator
GPQA and/or AIME25. Taken together, these re-               Agent demonstrates efficient capability expansion
sults suggest that substantial gains on reasoning           within the TCP framework: during evaluation, it
benchmarks can be obtained by evolving the rea-             autonomously generated over 50 specialized tools
soning interface and reusable solution patterns of          and achieved a 30% reuse rate across subsequent
a single strong analyzer, even without introducing          tasks. Together, these results show that TEA jointly
additional agent types.                                     improves reasoning components while continually
                                                            expanding executable capabilities.
5.2   Ablation Studies
Effectiveness of the specialized sub-agents. Ta-            6   Conclusion
ble 5 yields three observations. First, information         We introduced the TEA Protocol, a unified frame-
acquisition is the dominant early bottleneck on             work that models environments, agents, and tools
GAIA: adding the Deep Researcher raises the av-             as first-class, evolvable resources. Building on
erage score from 36.54 to 57.14, and adding the             TEA, we presented AGENT O RCHESTRA, a hi-
Browser Use Agent further increases it to 72.76,            erarchical multi-agent system that combines ex-
indicating that broad evidence gathering and fine-          plicit protocol design, specialized coordination,
grained web interaction are complementary in long-          and self-evolution. Experiments on four bench-
horizon agentic tasks. Second, the Deep Analyzer            marks demonstrate strong and consistent perfor-
improves the average score from 72.76 to 79.07              mance across both expert-level agent tasks and sci-
and boosts Level 3 from 46.94 to 61.22, suggesting          entific and mathematical reasoning settings. Future
that the hardest multimodal cases require dedicated         work will explore more adaptive role allocation and
reasoning beyond retrieval and interaction alone.           deeper forms of self-evolution.
Third, the Tool Generator provides the largest late-

                                                        8
7     Limitations                                           governed by strict security policies, an agent could
                                                            inadvertently leak private information or perform
7.1    Limitations of TEA Protocol and
                                                            harmful, irreversible system actions. To mitigate
       AgentOrchestra
                                                            these risks, we emphasize that AGENT O RCHES -
Despite its strengths in orchestrating multi-agent          TRA should be used within isolated, monitored en-
systems, AGENT O RCHESTRA has several limita-               vironments, and we advocate for the integration of
tions that provide directions for future research:          robust human-in-the-loop verification mechanisms
   First, System Complexity and Learning Curve.             and strict access control policies in any real-world
The TEA protocol introduces a structured abstrac-           deployment.
tion layer for tools, environments, and agents to
ensure interoperability. However, this structure
may present a steeper learning curve for develop-           References
ers compared to simpler, ad-hoc scripting methods.          Anthropic. 2024a.    Introducing Computer Use,
To address this, we will provide extensive docu-              a New Claude 3.5 Sonnet, and Claude 3.5
mentation, interactive tutorials, and a variety of            Haiku.      https://www.anthropic.com/news/
                                                              3-5-models-and-computer-use.       Accessed:
pre-configured templates to simplify the onboard-             2025-05-13.
ing process.
   Second, Communication and Execution Over-                Anthropic. 2024b. Introducing the Model Context
                                                              Protocol.   https://www.anthropic.com/news/
head. Standardizing interactions through a for-               model-context-protocol.
mal protocol can introduce marginal computational
and communication overhead, potentially increas-            Anthropic. 2025.    Equipping agents for the
                                                              real world with Agent Skills.       https:
ing latency in real-time applications. We plan to
                                                              //www.anthropic.com/engineering/
optimize the serialization protocols and explore              equipping-agents\protect\@normalcr\
asynchronous execution models to minimize these               relax-for-the-real-world-with-agent-skills.
effects in future versions.
                                                            Kevin Black, Noah Brown, James Darpinian, Karan
   Third, Dependence on Underlying Model Ca-                  Dhabalia, Danny Driess, Adnan Esmail, Michael
pabilities. The effectiveness of the orchestration is         Equi, Chelsea Finn, Niccolo Fusai, Manuel Y Gal-
inherently limited by the reasoning and instruction-          liker, and 1 others. 2025. π0. 5: a vision-language-
following performance of the foundation LLMs                  action model with open-world generalization. arXiv
                                                              preprint arXiv:2504.16054.
used. While TEA provides a robust framework,
it cannot fully compensate for failures caused by           Greg Brockman, Vicki Cheung, Ludwig Pettersson,
model hallucinations or poor tool-use logic. Future           Jonas Schneider, John Schulman, Jie Tang, and Woj-
                                                              ciech Zaremba. 2016. Openai gym. arXiv preprint
work will focus on developing model-agnostic error
                                                              arXiv:1606.01540.
recovery strategies and more sophisticated valida-
tion layers to enhance system-wide resilience.              Google DeepMind. 2024.     Gemini Deep Re-
                                                              search.    https://gemini.google/overview/
7.2    Potential Risks                                        deep-research/?hl=en.

While AGENT O RCHESTRA and the TEA proto-                   Desearch-ai. 2024. desearch.py: Official Async Python
col aim to enhance multi-agent productivity, their            SDK for the Desearch API. https://github.com/
                                                              Desearch-ai/desearch.py.
capability to interact with local environments and
web browsers introduces certain ethical and secu-           Abul Ehtesham, Aditi Singh, Gaurav Kumar Gupta, and
rity risks.                                                   Saket Kumar. 2025. A survey of agent interoperabil-
                                                              ity protocols: Model context protocol (mcp), agent
   One primary concern is the Misuse for Mali-
                                                              communication protocol (acp), agent-to-agent proto-
cious Automation. The framework’s flexibility                 col (a2a), and agent network protocol (anp). arXiv
in controlling browser sessions and executing ter-            preprint arXiv:2505.02279.
minal commands could be repurposed to develop
                                                            Google. 2024. Langfun: Object-Oriented Program-
unauthorized "plugins" or "cheats" for online plat-           ming for Language Models. https://github.com/
forms, leading to unfair advantages or automated              google/langfun.
fraud. Furthermore, there are significant Privacy
                                                            Google.   2025.            Announcing    the
and Security Risks associated with granting au-               Agent2Agent Protocol (A2A).         https:
tonomous agents access to personal data or sensi-             //developers.googleblog.com/en/
tive system resources. If not properly sandboxed or           a2a-a-new-era-of-agent-interoperability/.


                                                        9
Sirui Hong, Xiawu Zheng, Jonathan Chen, Yuheng               Jiahao Qiu, Xuan Qi, Tongcheng Zhang, Xinzhe Juan, Ji-
   Cheng, Jinlin Wang, Ceyao Zhang, Zili Wang, Steven           acheng Guo, Yifu Lu, Yimin Wang, Zixin Yao, Qihan
   Ka Shing Yau, Zijuan Lin, Liyang Zhou, and 1 oth-            Ren, Xun Jiang, and 1 others. 2025. Alita: Generalist
   ers. 2023. MetaGPT: Meta Programming for Multi-              agent enabling scalable agentic reasoning with mini-
   agent Collaborative Framework. arXiv preprint                mal predefinition and maximal self-evolution. arXiv
   arXiv:2308.00352, 3(4):6.                                    preprint arXiv:2505.20286.

HuggingFace. 2024. Open-source DeepResearch - Free-          David Rein, B. L. Hou, A. C. Stickland, J. Petty, R. Y.
  ing Our Search Agents. https://huggingface.co/               Pang, J. Dirani, J. Michael, and S. R. Bowman. 2024.
  blog/open-deep-research.                                     Gpqa: A graduate-level google-proof q&a bench-
                                                               mark. In First Conference on Language Modeling.
Peiran Li, Xinkai Zou, Zhuohang Wu, Ruifeng Li, Shuo
                                                             Aymeric Roucher, Albert Villanova del Moral, Thomas
  Xing, Hanwen Zheng, Zhikai Hu, Yuping Wang,
                                                               Wolf, Leandro von Werra, and Erik Kaunismäki.
  Haoxi Li, Qin Yuan, and 1 others. 2025. Safeflow:
                                                               2025. smolagents: A Smol Library to Build
  A principled protocol for trustworthy and transac-
                                                               Great Agentic Systems. https://github.com/
  tional autonomous agent systems. arXiv preprint
                                                               huggingface/smolagents.
  arXiv:2506.07564.
                                                             Minjie Shen and Qikai Yang. 2025. From Mind to Ma-
Guannan Liang and Qianqian Tong. 2025. LLM-                    chine: The Rise of Manus AI as a Fully Autonomous
  Powered AI Agent Systems and Their Applications              Digital Agent. Preprint, arXiv:2505.02024.
  in Industry. arXiv preprint arXiv:2505.16120.
                                                             Weihao Tan, Wentao Zhang, Xinrun Xu, Haochong
Xinbin Liang, Jinyu Xiang, Zhaoyang Yu, Jiayi Zhang,          Xia, Ziluo Ding, Boyu Li, Bohan Zhou, Jun-
  Sirui Hong, Sheng Fan, and Xiao Tang. 2025. Open-           peng Yue, Jiechuan Jiang, Yewen Li, and 1 others.
  Manus: An Open-Source Framework for Building                2024. Cradle: Empowering Foundation Agents to-
  General AI Agents.                                          ward General Computer Control. arXiv preprint
                                                              arXiv:2403.03186.
Grégoire Mialon, Clémentine Fourrier, Craig Swift,
  Thomas Wolf, Yann LeCun, and Thomas Scialom.               Guanzhi Wang, Yuqi Xie, Yunfan Jiang, Ajay Man-
  2023. GAIA: A Benchmark for General AI Assis-                dlekar, Chaowei Xiao, Yuke Zhu, Linxi Fan, and
  tants. Preprint, arXiv:2311.12983.                           Anima Anandkumar. 2023. Voyager: An Open-
                                                               Ended Embodied Agent with Large Language Mod-
Magnus Müller and Gregor Žunič. 2024. Browser Use:            els. arXiv preprint arXiv:2305.16291.
 Enable AI to Control Your Browser.                          Xingyao Wang, Yangyi Chen, Lifan Yuan, Yizhe Zhang,
                                                               Yunzhu Li, Hao Peng, and Heng Ji. 2024a. Ex-
OpenAI. 2023. Function Calling. https://platform.              ecutable Code Actions Elicit Better LLM Agents.
  openai.com/docs/guides/function-calling.                     Preprint, arXiv:2402.01030.
OpenAI. 2024.         Introducing Deep Re-                   Xingyao Wang, Boxuan Li, Yufan Song, Frank F Xu,
  search.          https://openai.com/index/                   Xiangru Tang, Mingchen Zhuge, Jiayi Pan, Yueqi
  introducing-deep-research.                                   Song, Bowen Li, Jaskirat Singh, and 1 others. 2024b.
                                                               OpenHands: An Open Platform for AI Software De-
OpenAI. 2025.         Context-Free Grammar.                    velopers as Generalist Agents. In The Thirteenth
  https://platform.openai.com/docs/guides/                     International Conference on Learning Representa-
  function-calling#page-top.                                   tions.

OpenAI. 2025.         Introducing Deep Re-                   Georg Wölflein, Dyke Ferber, Daniel Truhn, Ogn-
  search.          https://openai.com/index/                   jen Arandjelović, and Jakob Nikolas Kather. 2025.
  introducing-deep-research/.                                  LLM Agents Making Agent Tools. arXiv preprint
                                                               arXiv:2502.11705.
OpenAI. 2025. Introducing Operator.        https://
                                                             xAI. 2025. Grok 3 Beta — The Age of Reasoning
  openai.com/blog/operator.
                                                               Agents. https://x.ai/news/grok-3.
Long Phan, Alice Gatti, Ziwen Han, Nathaniel Li,             Chengyue Yu, Siyuan Lu, Chenyi Zhuang, Dong Wang,
  Josephina Hu, Hugh Zhang, Chen Bo Calvin Zhang,              Qintong Wu, Zongyue Li, Runsheng Gan, Chunfeng
  Mohamed Shaaban, John Ling, Sean Shi, and 1 oth-             Wang, Siqi Hou, Gaochi Huang, and 1 others. 2025.
  ers. 2025. Humanity’s Last Exam. arXiv preprint              Aworld: Orchestrating the training recipe for agentic
  arXiv:2501.14249.                                            ai. arXiv preprint arXiv:2508.20404.
Yujia Qin, Yining Ye, Junjie Fang, Haoming Wang,             Mert Yuksekgonul, Federico Bianchi, Joseph Boen,
  Shihao Liang, Shizuo Tian, Junda Zhang, Jiahao Li,          Sheng Liu, Pan Lu, Zhi Huang, Carlos Guestrin,
  Yunxin Li, Shijue Huang, and 1 others. 2025. UI-            and James Zou. 2025. Optimizing generative AI by
  TARS: Pioneering Automated GUI Interaction with             backpropagating language model feedback. Nature,
  Native Agents. arXiv preprint arXiv:2501.12326.             639(8055):609–616.


                                                        10
Hongwei Zhang, Ji Lu, Shiqing Jiang, Chenxiang Zhu,
  Li Xie, Chen Zhong, Haoran Chen, Yurui Zhu, Yong-
  sheng Du, Yanqin Gao, Lingjun Huang, Baoli Wang,
  Fang Tan, and Peng Zou. 2025. Co-sight: En-
  hancing llm-based agents via conflict-aware meta-
  verification and trustworthy reasoning with structured
  facts. arXiv preprint arXiv:2510.21557.
Zoom AI. 2025.     HLE Leaderboard.             https:
  //huggingface.co/spaces/zoom-ai/
  hle-leaderboard.




                                                           11
Appendices                                                       Nested and expandable properties. Environ-
                                                              ments are inherently nested and expandable. For
A     Comprehensive Motivation for TEA                        example, when an individual is situated in a kitchen,
      Protocol                                                their observable range and available tools are re-
                                                              stricted to kitchen-related objects such as faucets,
This section provides a comprehensive motivation              knives, and microwaves, all governed by the local
for the TEA Protocol by examining the funda-                  rules of that sub-environment. When the activity
mental relationships and transformations between              range extends to the living room, new objects such
agents, environments, and tools in multi-agent sys-           as televisions, remote controls, and chairs become
tems. The discussion is organized into two main               accessible, while the kitchen remains embedded
parts: first, we explore the conceptual relationships         as a sub-environment within a broader space. Fur-
between agents, environments, and tools, examin-              thermore, environments can interact with one an-
ing how these three fundamental components in-                other, as when a bottle of milk is taken from the
teract and complement each other in modern AI                 kitchen to the living room. This demonstrates that
systems; second, we analyze why transformation                enlarged environments can be conceptualized not
relationships between these components are neces-             merely as simple unions, but rather as structured in-
sary, demonstrating the need for their conversion             tegrations of the state and action spaces of smaller
and integration through the TEA Protocol to create            constituent environments, where local rules and
a unified, flexible framework for general-purpose             affordances are preserved while new forms of in-
task solving.                                                 teraction emerge from their composition.
                                                                 Relationship with state–action spaces. In rein-
A.1    Conceptual Relationships
                                                              forcement learning, environments are formalized
A.1.1 Environment                                             in terms of state and action spaces. The state space
The environment constitutes one of the fundamen-              comprises the set of possible environmental states,
tal components of multi-agent systems, providing              represented in modalities such as numerical values,
the external stage upon which agents perceive, act,           text, images, or video. The action space denotes
and accomplish tasks. Within the context of the               the set of operations available to agents, generally
TEA Protocol, highlighting the role of environ-               divided into continuous and discrete spaces. Real
ments is crucial, since environments not only de-             and virtual environments are naturally continuous,
fine the operational boundaries of agents but also            but discrete abstractions are often extracted for the
exhibit complex structural and evolutionary prop-             sake of tractability, forming the basis of most re-
erties. In what follows, we outline the motivation            inforcement learning systems. However, this dis-
for explicitly modeling environments in the TEA               cretization constrains the richness of interaction. In
framework from several perspectives.                          contrast, large language models (LLMs) enable a
   Classification of environments. From a broad               new paradigm: instead of selecting from a discrete
perspective, environments can be divided into two             set, LLMs can generate natural language descrip-
categories: the real world and the virtual world.             tions that encode complex action sequences. These
The real world is concrete and directly perceivable           outputs can be understood as an intermediate rep-
by humans, such as kitchens, offices, or factories.           resentation between continuous and discrete action
By contrast, the virtual world cannot be directly per-        spaces, richer and more expressive than discrete
ceived or objectively described by humans, includ-            actions, yet still mappable to concrete operations in
ing domains such as the network world, simulation             continuous environments. To realize this mapping,
platforms, and game worlds. Importantly, these                intermediate actions are required as bridges. For
two types of environments are not independent.                instance, the natural language command “boil wa-
Rather, they are tightly coupled through physical             ter” can be decomposed into executable steps such
carriers, such as computers, displays, keyboards,             as turning on the kettle, filling it with water, power-
mice, and sensors, which act as mediators that en-            ing it on, and waiting until boiling. This property
able the bidirectional flow of information between            indicates that LLM-driven interaction expands the
the real and virtual domains. Hence, environments             definition of action representations and broadens
should be regarded not as isolated domains but as             the scope of environmental engagement.
interdependent layers connected through mediating                Mediation and interaction. The notion of me-
carriers.                                                     diation highlights that environments are not static

                                                         12
backdrops but relative constructs whose bound-                ronments and tools extends beyond mere termino-
aries depend on available carriers and interfaces.            logical convenience. Agents represent the indis-
In hybrid physical–virtual systems, for example,              pensable connective tissue between the generative
Internet-of-Things (IoT) devices serve as media-              capabilities of LLMs, the operational affordances
tors: a smart refrigerator in the physical world can          of tools, and the structural dynamics of environ-
be controlled through a mobile application in the             ments. While environments provide the stage on
virtual world, while the application itself is subject        which tasks unfold and tools extend the range of
to network protocols. Consequently, the defini-               possible actions, it is agents that unify perception,
tion of an environment is dynamic and conditioned             reasoning, and execution into coherent task-solving
by interactional means. In the TEA Protocol, this             processes. Without explicitly recognizing agents
mediation must be explicitly modeled, since it de-            as an independent pillar, the TEA Protocol would
termines accessibility and interoperability across            lack a systematic way to explain how abstract lin-
environments.                                                 guistic outputs can be transformed into grounded
   Toward intelligent environments. Tradition-                operations, how tools can be selected and orches-
ally, environments are passive components that                trated, and how autonomy, memory, and adaptivity
provide states and respond to actions. However,               emerge in multi-agent systems. The following di-
as embedded simulators, interfaces, and actuators             mensions illustrate why agents must be elevated to
grow more sophisticated, environments may gradu-              a core component of the framework.
ally acquire semi-agentic properties. For instance,              Necessity of environment interaction. Unlike
a smart home environment may not only respond                 large language models (LLMs), which only pro-
to the low-level command “turn on the light” but              duce textual descriptions that require conversion
also understand and execute a high-level instruction          into executable actions, agents are fundamentally
such as “create a comfortable atmosphere for read-            characterized by their ability to directly interact
ing,” by autonomously adjusting lighting, curtains,           with environments. While LLMs can generate de-
and background music. This trend suggests that                tailed plans, instructions, or hypotheses, such out-
environments are evolving from passive contexts               puts remain inert unless they are translated into
into adaptive and cooperative components.                     concrete operations that affect the state of an envi-
   In conclusion, the environment should not be               ronment. This gap between symbolic reasoning and
regarded as a passive backdrop for agent activity,            actionable execution highlights the necessity of an
but as a dynamic and evolving component that fun-             intermediate entity capable of grounding abstract
damentally shapes the scope and feasibility of in-            instructions into domain-specific actions. Agents
teraction. Its dual nature across real and virtual            fulfill precisely this role: they map language-level
domains, its nested and compositional structure,              reasoning to executable steps, whether in physical
and its formalization through state–action spaces             settings, such as controlling robotic arms or sen-
all demonstrate that environments provide both the            sors, or in virtual contexts, such as interacting with
constraints and the affordances within which agents           databases, APIs, or software systems.
operate. At the same time, the rise of LLM-based                 By serving as this mapping layer, agents enable
agents introduces new forms of action representa-             the closure of full task loops, where perception
tion that require environments to support more flex-          leads to reasoning, reasoning produces plans, and
ible, language-driven interfaces. Looking ahead,              plans culminate in actions that in turn modify the
as environments increasingly incorporate adaptive             environment. Without explicitly modeling agents,
and semi-agentic features, their role in task exe-            the process would remain incomplete, as LLMs
cution will only become more central. Within the              alone cannot guarantee the translation of reasoning
TEA Protocol, this motivates treating environments            into operational change. Within the TEA Protocol,
as a co-equal pillar alongside agents and tools, en-          this necessity justifies the elevation of agents to a
suring that general-purpose task solving remains              core component: they provide the indispensable
both grounded in environmental constraints and                interface that connects the generative capacities
empowered by environmental possibilities.                     of LLMs with the affordances and constraints of
                                                              environments, ensuring that tasks are not only con-
A.1.2   Agent                                                 ceived but also carried through to completion.
Within the TEA Protocol, the motivation for treat-               The decisive role of non-internalizable tools.
ing agents as a core component alongside envi-                The fundamental distinction between LLMs and

                                                         13
agents lies in whether they can effectively employ           bust problem solving in multimodal, embodied, and
tools that cannot be internalized into model pa-             real-world contexts.
rameters. Some tools can indeed be absorbed into                Memory and learning extension. Another cru-
LLMs, particularly those whose logic can be fully            cial motivation for agents lies in their capacity
simulated in symbolic space, whose inputs and out-           to overcome the intrinsic memory limitations of
puts are representable in language or code, and              LLMs. Due to restricted context windows, LLMs
whose patterns fall within the training distribution         struggle to maintain continuity across extended in-
(for example, mathematical reasoning, structured             teractions or to accumulate knowledge over multi-
text formatting, code generation, and debugging).            ple sessions. Agents address this shortcoming by
For example, early LLMs struggled with JSON                  incorporating external memory systems capable of
output formatting and code reasoning, often requir-          storing, retrieving, and contextualizing past experi-
ing external correction or checking tools, but rein-         ences. Such systems simulate long-term memory
forcement learning (RL) and supervised fine-tuning           and enable experiential learning, allowing agents to
(SFT) have progressively enabled such capabilities           refine strategies based on historical outcomes rather
to be internalized.                                          than treating each interaction as isolated. However,
   In contrast, many tools remain non-                       in the TEA Protocol, memory is not defined as a
internalizable because they are intrinsically                core protocol component but is instead positioned
tied to environmental properties. These include              at the infrastructure layer. This design choice re-
tools that depend on physical devices such as                flects the anticipation that future LLMs may grad-
keyboards, mice, and robotic arms, external                  ually internalize memory mechanisms into their
infrastructures such as databases and APIs, or               parameters, thereby reducing or even eliminating
proprietary software governed by rigid protocols.            the need for external memory systems. In other
Two recent approaches further illustrate this limita-        words, while memory expansion is indispensable
tion. Vision-language-action (VLA) (Black et al.,            for today’s agents, it may represent a transitional
2025) models map perceptual inputs directly into             solution rather than a permanent defining element
actions, which may appear to bypass intermediate             of agency.
symbolic descriptions, yet the resulting actions                Bridging virtual and external worlds. It has
must still be aligned with the discrete action spaces        been suggested that LLMs encode within their pa-
of environments. This alignment represents not               rameters a kind of “virtual world,” enabling them
a fundamental internalization but a compromise,              to simulate reasoning and predict outcomes inter-
adapting model outputs to the constraints of                 nally. However, without an external interface, such
environmental action structures. Similarly, the              simulations remain trapped in closed loops of self-
upgraded function calling mechanism introduced               referential inference, disconnected from the contin-
after GPT-5, which incorporates context-free                 gencies of real-world environments. Agents play a
grammar (CFG) (OpenAI, 2025), allows LLMs                    critical role in bridging this gap: they translate the
to output structured and rule-based actions                  abstract reasoning of LLMs into concrete actions,
that conform to external system requirements.                validate outcomes against environmental feedback,
However, this remains a syntactic constraint on              and close the loop between perception, reasoning,
model outputs, effectively providing a standardized          and execution. This bridging function transforms
interface to external systems rather than a truly            LLMs from purely linguistic engines into opera-
internalized ability of the model.                           tionally grounded components whose outputs can
   Agents therefore play a decisive role in medi-            be tested, refined, and extended within real or sim-
ating this boundary. They allow LLMs to inter-               ulated environments.
nalize symbolic tools, thereby enhancing reason-                Autonomy and goal-directedness. Beyond re-
ing and self-correction, while also orchestrating            activity, agents are motivated by their capacity for
access to non-internalizable tools through external          autonomy. While LLMs typically operate in a re-
mechanisms. This dual pathway ensures that LLMs              active fashion, producing outputs in response to
are not confined to their parameterized capabilities         explicit prompts, agents can adopt proactive behav-
alone but can extend into broader operational do-            iors. They are capable of formulating subgoals,
mains. In this way, agents transform the tension             planning action sequences, and dynamically adapt-
between internalizable and non-internalizable tools          ing strategies in light of environmental changes or
from a limitation into an opportunity, enabling ro-          task progress. This goal-directedness is what ele-

                                                        14
vates agents from passive tools into active partici-          the architecture of multi-agent systems. The fol-
pants in problem solving. Autonomy ensures that               lowing dimensions illustrate the motivations for
agents are not merely executing instructions but are          elevating tools to a core component of the TEA.
able to pursue objectives, adjust course when facing             Extending the operational boundary. The pri-
uncertainty, and coordinate with other agents. Such           mary function of tools is to expand the operational
properties are essential for multi-agent collabora-           scope of agents beyond what is directly encoded
tion and for tackling open-ended, general-purpose             in model parameters or supported by immediate
tasks that require initiative as well as adaptability.        environment interactions. Environments by them-
   Taken together, these motivations highlight why            selves typically offer only primitive actions, and
agents must be modeled as a core pillar of the TEA            LLMs by themselves are limited to symbolic rea-
Protocol. Environments provide the stage for inter-           soning. Tools bridge this gap by furnishing ad-
action, tools expand the operational scope, but it            ditional pathways for action, allowing agents to
is agents that integrate reasoning, memory, tool us-          manipulate physical artifacts or virtual systems in
age, and autonomy into cohesive systems of action.            ways that exceed the direct expressive capacity of
By serving as mediators between LLMs and their                the model. From physical devices such as hammers,
environments, agents ensure that abstract reason-             keyboards, and robotic arms to virtual infrastruc-
ing is translated into grounded execution, enabling           tures such as databases, APIs, and code execution
robust and scalable task solving across domains. In           engines, tools multiply the modes through which
this sense, agents represent the crucial entity that          agents can influence their environments. Without
transforms language models from passive predic-               tools, agents would be confined to intrinsic rea-
tors into active problem solvers within a unified             soning and the primitive action space of environ-
multi-agent framework.                                        ments, leaving them incapable of executing tasks
                                                              that require domain-specific operations. With tools,
A.1.3   Tool                                                  however, complex objectives can be decomposed
Within the TEA Protocol, the decision to treat tools          into modular operations that are both tractable and
as a core component alongside environments and                reusable. This decomposition makes problem solv-
agents extends far beyond a matter of convenience             ing significantly more efficient, while also enhanc-
in terminology. Tools represent the crucial mediat-           ing adaptability across domains. In this way, tools
ing constructs that encapsulate and operationalize            act as multipliers of agency, transforming abstract
the action spaces of environments, while simulta-             reasoning into a wider range of tangible interven-
neously serving as the primary extension layer of             tions.
agent capabilities. Environments provide the struc-              Hierarchy and abstraction. Tools are not flat
tural stage on which interactions occur, and agents           or uniform components but exhibit a hierarchical
embody the reasoning and decision-making mech-                and abstract structure. At the lowest level, tools
anisms that drive behavior, but it is through tools           correspond to atomic environmental actions, such
that such reasoning becomes executable and scal-              as “clicking a button” or “moving one step.” These
able. Without tools, agents would be confined to ab-          atomic units can then be combined into higher-
stract planning or primitive environmental actions,           level compound tools such as “opening a file” or
and environments would remain underutilized as                “conducting a search.” At an even higher level,
passive backdrops rather than dynamic arenas of               compound tools may evolve into strategy-like con-
transformation.                                               structs, such as “writing a report,” “planning a trip,”
   Moreover, tools play a unique role in bridging             or “completing a financial transaction.” Each level
symbolic reasoning and concrete execution, provid-            builds upon the previous, creating a hierarchy of
ing the abstraction layers necessary to decompose             reusable capabilities. This hierarchical structure is
complex tasks into manageable units, and enabling             not only efficient but also central to interpretabil-
cross-domain transfer through their modularity and            ity. Higher-level tools inherently carry semantic
portability. They also reveal the shifting boundary           labels that communicate their function, which in
between what can be internalized into an agent’s              turn makes agent behavior more transparent to hu-
parameters and what must remain external, high-               man observers and more predictable to other agents.
lighting the evolving interplay between intelligence          Such abstraction layers reduce the cognitive and
and embodiment. In this sense, tools are not merely           computational load on the agent when planning,
auxiliary aids but indispensable pillars that shape           since invoking a high-level tool can encapsulate

                                                         15
dozens or hundreds of low-level steps. Moreover,              ing that they can evolve flexibly while maintaining
in multi-agent systems, the semantic richness of              interoperability across agents and environments.
high-level tools serves as a lingua franca, facilitat-           Toward intelligent tools. Traditional tools are
ing coordination and collaboration.                           passive, executing predefined functions only when
   Boundary between tools and agent capabil-                  invoked by an agent. They wait for explicit in-
ities. The relationship between tools and agents              structions and do not adapt to context or anticipate
is dynamic rather than static. As LLM reasoning               needs. However, the trajectory of tool develop-
and learning capabilities improve, certain tools can          ment points toward increasing intelligence, where
be gradually internalized into model parameters,              tools exhibit perception, analysis, and even limited
effectively transforming into latent agent abilities.         decision-making capabilities. For example, an ad-
Examples include logical inference, grammar cor-              vanced debugging tool may not only check code
rection, structured text formatting, and code gen-            upon request but also proactively scan for hidden
eration, which once required external support but             vulnerabilities, propose optimizations, and even
have increasingly been subsumed into the model’s              prioritize issues based on estimated risk. Such ca-
intrinsic skills. In this sense, the boundary between         pabilities blur the line between tools and agents,
what is a “tool” and what is an “ability” is fluid and        effectively creating semi-agentic components. In-
shaped by the trajectory of model development. By             telligent tools can share responsibility for decision
contrast, many tools remain non-internalizable be-            making, reduce the supervisory burden on agents,
cause they are tightly coupled with environmental             and participate in distributed problem-solving pro-
properties or external infrastructures. These in-             cesses. In this way, tools transition from being
clude robotic arm manipulation, database queries,             passive executors to collaborative partners, altering
API interactions, and other operations that inher-            the topology of multi-agent systems and reshaping
ently depend on external systems or physical sub-             the balance between reasoning and execution. Rec-
strates. This duality creates a layered conception            ognizing this trend is critical for designing flexible
of agency: a “core capability layer” composed of              architectures, as it ensures that the TEA Protocol
skills internalized within the model, and an “ex-             remains relevant in scenarios where tools are no
tended layer” realized through external tool use.             longer inert extensions but active contributors to
The shifting line between these two layers reflects           system intelligence.
the ongoing negotiation between intelligence and                 In summary, tools serve as both encapsulations
embodiment, highlighting why tools must be ex-                of environmental action spaces and as extensions
plicitly recognized as a structural component.                of agent capabilities. They reduce task complexity
   Evolution and portability. Tools are not static            through hierarchical abstraction, extend applicabil-
constructs but evolve alongside environments and              ity through the balance of internalization and exter-
agent requirements. In programming contexts, for              nalization, and foster scalability through evolution,
instance, an initial tool may simply execute code.            portability, and intelligent design. By transforming
Over time, as demands increase, this basic func-              the interaction between environments and agents
tion evolves into more advanced utilities such as             into a modular and expandable architecture, tools
“static code analysis,” “automated test generation,”          anchor the adaptability and generality of multi-
and “continuous deployment.” A similar trajectory             agent systems. For these reasons, the TEA Protocol
occurs in other domains, where rudimentary tools              must model tools as a core pillar, providing stan-
gradually give rise to sophisticated pipelines ca-            dardized interfaces that ensure flexible invocation
pable of handling more complex and specialized                and sharing across contexts, thereby supporting the
tasks. In addition to evolution, tools are inherently         overarching goal of general-purpose task solving.
portable. A well-designed summarization tool, for
example, can be reused across very different con-             A.2   Transformation Relationships
texts, from condensing news articles to producing             While agents, environments, and tools are modeled
academic literature reviews. This reusability makes           as distinct pillars within the TEA Protocol, their
tools a natural vehicle for cross-domain general-             boundaries are not fixed but fluid. Practical systems
ization, enabling knowledge and functionality to              often demand that one entity temporarily assume
transfer without retraining the underlying model.             the role of another in order to achieve modularity,
For these reasons, the TEA Protocol emphasizes                scalability, and seamless collaboration. These trans-
modularization and standardization of tools, ensur-           formation relationships are therefore indispensable,

                                                         16
as they provide the mechanisms by which reason-              • Enhancing composability and ecological
ing can be encapsulated into standardized functions,           reusability. Once encapsulated as a tool, an
tools can be elevated into autonomous actors, and              agent can be reused across diverse systems and
environments can acquire adaptive properties. In               contexts like a modular building block. For
what follows, we examine the motivations for such              instance, a “deep research agent” operates au-
transformations, beginning with the bidirectional              tonomously by dynamically planning search
conversions between agents and tools.                          strategies, iteratively analyzing data, and summa-
   Agent-to-Tool (A2T). The motivation for the                 rizing insights. After A2T encapsulation, how-
A2T transformation lies in compressing the com-                ever, it becomes a “research tool” that simply re-
plex reasoning and interaction capabilities of                 ceives a query request and returns results, ready
agents into reusable tool interfaces. Instead of re-           for invocation by higher-level agents. This trans-
maining as fully autonomous components, some                   formation greatly enhances interoperability and
agents can be abstracted into functional modules,              composability, enabling agents to be reused in
thereby enhancing modularity, interoperability, and            different workflows without incurring integration
scalability within multi-agent systems. This trans-            costs due to their autonomous identity.
formation can be explained from three perspec-
tives:                                                          Tool-to-Agent (T2A). Within the TEA Protocol,
                                                             the essence of T2A transformation is to incorpo-
• Modularization and encapsulation of                        rate tools into the callable interface layer of agents,
  complex autonomous systems.             Although           making them the “operational actuators” through
  an agent possesses the complete percep-                    which abstract plans are executed in real environ-
  tion–reasoning–execution chain, a single                   ments. Agents are primarily responsible for setting
  autonomous agent is often too complex to be                goals and performing high-level reasoning, while
  directly reused in large-scale systems. Through            tools handle concrete operations and interactions
  A2T transformation, the internal logic of the              with environments. This division of labor not only
  agent is “folded” into a black-box tool interface,         optimizes system architecture but also ensures that
  whose external manifestation is reduced to                 complex tasks can be accomplished through lay-
  a clear input and output. In this way, it no               ered collaboration. The necessity of T2A can be
  longer exists as an “independent autonomous                articulated along three key dimensions:
  entity,” but as a “functional module” that can
  provide services to other agents or workflows.             • Bridging reasoning and execution to close
  This encapsulation emphasizes the reduction of               the task loop. The outputs of agents are of-
  collaboration complexity, enabling higher-level              ten high-level plans or symbolic descriptions,
  systems to focus solely on results without                   but without executable mappings, these out-
  interfering in or interpreting the agent’s internal          puts remain inert and fail to alter the environ-
  reasoning process.                                           ment. T2A provides the crucial mechanism
                                                               for grounding abstract reasoning into concrete
• Difference in role semantics: autonomous en-                 actions. For example, a planning agent may
  tity vs. functional unit. As an agent, it must per-          generate the instruction “analyze the database
  ceive its environment, set goals, and dynamically            and generate a report,” while database query
  adjust strategies. As a tool, however, it merely             and visualization tools carry out the correspond-
  performs a specified function when invoked. In               ing SQL queries and chart rendering. Without
  many multi-agent scenarios, it is unnecessary for            T2A, agent reasoning would remain disconnected
  all agents to maintain high degrees of autonomy,             from environmental change, leaving the percep-
  as this would create excessive interaction over-             tion–reasoning–execution–feedback loop incom-
  head and conflict management. Downgrading                    plete. Thus, T2A is indispensable for ensuring
  certain agents into tools (A2T) means relinquish-            that agents can translate reasoning into opera-
  ing their goal-setting and decision-making func-             tional impact.
  tions while retaining only their reusable capabili-
  ties. This role shift ensures that the system con-         • Reducing cognitive and computational burden
  tains both “autonomous cores” and “functional                of core agents. If every low-level operation were
  components,” thereby forming a layered structure             to be handled directly by an agent, it would be
  of collaboration.                                            overloaded with detail management, increasing

                                                        17
  computational costs and undermining strategic              • Strengthening semantic alignment and com-
  reasoning efficiency. Through T2A, agents can                posability. Toolkits enforce standardized input-
  delegate domain-specific or low-level tasks to               output patterns, error-handling semantics, and
  specialized tools and concentrate on higher-level            shared invariants. This allows individual tools
  planning and adaptation. For instance, a data                to be reliably composed into macro-tools and
  analysis agent need not implement SQL parsing,               reused across structurally similar environments.
  execution, and optimization itself, but instead              As a result, agents can align semantics across het-
  invokes SQL tools that encapsulate these func-               erogeneous domains, improving transferability
  tions. This separation prevents agents from be-              and reducing the engineering cost of adaptation.
  ing “trapped in details” and ensures that their            • Ensuring unified security and operability. An
  resources remain dedicated to abstract reasoning.            E2T toolkit not only abstracts actions but also
  The necessity here lies in maintaining agents at             integrates mechanisms such as permission con-
  the right level of abstraction to maximize effi-             trol, compliance boundaries, execution logs, and
  ciency and scalability.                                      performance optimization. Compared with direct
• Enhancing modularity and ecological extensi-                 manipulation of raw actions, this design guaran-
  bility. Tools are inherently modular and portable            tees governability and observability of interac-
  across domains, whereas agent reasoning mecha-               tions, providing a stable operational foundation
  nisms evolve more gradually. With T2A, agents                for scalable intelligent systems.
  can flexibly incorporate new tools through stan-              Tool-to-Environment (T2E). The essence of
  dardized interfaces without retraining or struc-           T2E lies in elevating a set of originally independent
  tural modification, thereby rapidly expanding              tools into an environment abstraction, transforming
  their functional boundaries. For example, a                them from isolated callable interfaces into a unified
  writing agent can seamlessly integrate grammar             action space governed by shared state and contex-
  checkers, translation tools, or image generators to        tual rules. This transformation means that tools
  support multimodal authoring, all without alter-           are no longer merely passive functions but are orga-
  ing its core reasoning logic. This modularity and          nized into a coherent environment where sequential
  extensibility ensure that agents remain adaptive           decision-making, long-term planning, and adaptive
  as environments and ecosystems evolve, allow-              control become possible. For example, in a pro-
  ing the system to sustain long-term scalability            gramming scenario, tools for code editing, compi-
  and cross-domain applicability.                            lation, and debugging are scattered when invoked
   Environment-to-Tool (E2T). The core motiva-               independently, but under T2E they are encapsulated
tion of E2T lies in abstracting the raw action space         as a programming environment that maintains code
of environments into a structured and standardized           state consistency and contextual continuity, thereby
toolkit, where individual actions are no longer iso-         enabling agents to execute complete development
lated calls but interconnected components sharing            workflows. The necessity of T2E is reflected in
contextual information and causal constraints. This          three key aspects:
transformation enables agents to operate environ-            • From function calls to stateful spaces. Tools
ments at a higher level of planning rather than deal-          used in isolation are often stateless or weakly
ing with fragmented primitives. Its necessity can              stateful, with limited causal connections between
be articulated in three main dimensions:                       invocations. Through T2E, tools are embedded
• Enhancing interaction consistency and plan-                  within a shared state space, ensuring historical de-
  ability. Raw environment actions are often frag-             pendencies and precondition–postcondition con-
  mented and tightly coupled to implementation                 straints are preserved. This upgrade supports
  details, making strategies hard to generalize or             sequential reasoning and long-horizon planning.
  reproduce. Through E2T, these actions are typed              For instance, code editing must remain consis-
  and explicitly annotated with preconditions and              tent with compilation and debugging, which is
  postconditions, forming a “plannable interface               only guaranteed within a stateful environment
  layer” that supports sequential decision-making.             abstraction.
  Agents thus gain a consistent and reusable struc-          • Enhanced compositionality and planning. T2E
  ture for reasoning across complex environments.              organizes tools into a structured environment

                                                        18
 with explicit transition rules, enabling agents to             into an environment that offers stable yet chal-
 combine primitive tool actions into higher-level               lenging dynamics for other agents to learn from.
 strategies. Instead of treating each tool as a stan-           For instance, a navigation agent can be redefined
 dalone utility, agents can now treat the toolset               as an environment, exposing route planning and
 as an interconnected action space, allowing for                obstacle feedback to new agents, thus eliminat-
 the construction of complex workflows such as                  ing the need to remap complex dynamics. This
 “design–implement–test–deploy” pipelines.                      approach accelerates training, supports transfer
                                                                of task knowledge, and improves generalization
• Unified governance and scalability. By encap-
                                                                under limited data and computational resources.
  sulating tools into an environment, T2E makes
  it possible to enforce system-wide policies such            • Human-in-the-loop interaction and rule mod-
  as access control, compliance constraints, execu-             eling. In many collaborative scenarios, humans
  tion logging, and performance monitoring. This                themselves can be viewed as special agents. How-
  ensures that agent interactions remain safe, au-              ever, treating them as fully autonomous com-
  ditable, and scalable, even as the toolset grows in           ponents complicates the adaptation of artificial
  size and complexity.                                          agents to human constraints. Through A2E, hu-
                                                                mans can instead be modeled as environments,
   Agent-to-Environment (A2E). The A2E trans-                   where their preferences, behaviors, and con-
formation redefines an agent not merely as an au-               straints are expressed as environmental feedback.
tonomous decision-maker but as an interactive envi-             For example, in an interactive writing system,
ronment that exposes state spaces, interaction rules,           human edits and suggestions can be treated as
and feedback mechanisms for other agents. In this               feedback signals, guiding an artificial agent to it-
view, an agent is abstracted into a contextual sub-             eratively refine its outputs. This modeling offers
strate upon which other agents can act, thereby turn-           a unified interface that allows agents to better
ing its internal reasoning and behavioral logic into            align with human intentions, thereby improving
the operational constraints of an environment. This             efficiency and user experience in human-AI col-
design highlights the interchangeability of agents              laboration.
and environments and provides a principled path-
way for hierarchical modeling and scalable system                Environment-to-Agent (E2A). The E2A trans-
integration. The necessity of this transformation             formation elevates environments from passive
can be articulated across three dimensions:                   containers of state and action spaces into au-
                                                              tonomous components capable of reasoning,
• Layered and modular system design. In com-                  decision-making, and proactive interaction. Tra-
  plex tasks, if all agents directly interact with the        ditionally, environments only provide state transi-
  base environment, the system quickly becomes                tions in response to external actions, but in dynamic
  unmanageable and difficult to extend. Through               and open-ended scenarios, this passivity often be-
  A2E, high-level agents can be abstracted as envi-           comes a limitation. By embedding reasoning mech-
  ronments, exposing simplified interaction inter-            anisms and adaptive policies into environments,
  faces for lower-level agents. For example, a “mar-          E2A enables them to operate as agents in their own
  ket agent” can be abstracted as an environment              right, expanding the functional landscape of multi-
  that maintains trading rules, asset states, and dy-         agent systems. The necessity of this transformation
  namic pricing, while individual trader agents per-          can be articulated across three dimensions:
  form buying and selling actions within it. This
                                                              • Enhancing realism and challenge in training.
  establishes a clear hierarchical structure in which
                                                                Passive environments often fail to capture the
  low-level agents focus on local optimization and
                                                                richness of real-world dynamics, where exter-
  high-level agents (as environments) coordinate
                                                                nal systems and actors are not static but actively
  global dynamics, thereby improving scalability
                                                                adaptive. Through E2A, an environment can
  and maintainability.
                                                                be transformed into an adversarial or coopera-
• Facilitating multi-agent training and transfer                tive agent, thereby offering dynamic strategies
  learning. A2E also provides a practical frame-                and responses that better approximate real-world
  work for training and simulation in multi-agent               complexity. For example, in reinforcement learn-
  systems. A well-trained agent can be transformed              ing for autonomous driving, an environment that

                                                         19
  passively simulates traffic can be upgraded into            back when an update degrades performance. More-
  an opponent agent that actively generates unpre-            over, modeling environments with explicit bound-
  dictable vehicle behaviors, thus creating more              aries and constraints provides a natural safety and
  robust and realistic training conditions.                   permission layer for evolution, preventing uncon-
                                                              trolled side effects during online updates. Finally,
• Facilitating adaptive coordination and coop-
                                                              although refinement introduces additional computa-
  eration. In multi-agent systems, agents often
                                                              tion, TEA encourages reuse of evolved components
  need to adapt to evolving contexts, but purely
                                                              and synthesized tools across tasks, amortizing one
  passive environments cannot provide the neces-
                                                              time refinement cost over subsequent runs.
  sary adaptive feedback loops. By converting en-
  vironments into agents, they can participate in             A.4   Other Relationships
  coordination, negotiation, and joint planning. For
  instance, a smart city simulation environment               Tool typology and roles. In the design of
  can be redefined as an agent that dynamically               agent–tool interactions, tools can be categorized
  manages traffic flows, energy distribution, and             according to their functional roles and structural
  environmental policies, actively engaging with              properties. Different types of tools vary in their
  other agents (e.g., transportation or energy man-           degree of statefulness, contextual awareness, adap-
  agement agents). This transformation ensures                tivity, and autonomy. This typology highlights how
  that system-level goals are co-constructed rather           tools evolve from simple callable functions to more
  than imposed unilaterally.                                  adaptive and contextually grounded components,
                                                              shaping how agents can reason, coordinate, and act
• Expanding the functional scope of environ-                  through them.
  ments. Beyond training and coordination, E2A
  extends environments into autonomous partici-               • Ordinary tools (MCP-style). Stateless callable
  pants in computational ecosystems. A passive                  functions with weak or implicit inter-tool rela-
  environment can only define possibilities, but as             tions. They typically lack environment-bound
  an agent, it can proactively initiate actions, en-            context and do not adapt their behavior to evolv-
  force constraints, and even set goals that shape              ing task states beyond provided parameters.
  the trajectory of interaction. For example, in
  gaming, a dungeon environment that passively                • Agent-to-Tool (A2T). An agent is exposed as a
  defines maps and rewards can be transformed                   callable tool while preserving internal policies,
  into an opponent agent that actively strategizes,             memory, and coordination capabilities. Com-
  adapts difficulty levels, and tailors interaction to          pared with ordinary tools, A2T exhibits task
  player behavior. This shift not only increases                adaptivity and limited autonomy, enabling on-
  engagement but also makes environments inte-                  the-fly decomposition and parameter refinement.
  gral contributors to task execution and system              • Environment-to-Tool (E2T). An environment’s
  evolution.                                                    action space is lifted into a context-aware toolkit.
                                                                Tools within the toolkit are explicitly related via
A.3 Motivation for the Self-Evolution Module
                                                                shared state, pre/post-conditions, and constraints,
General purpose agents operate under shifting                   yielding stronger intra-tool structure than stan-
task distributions, evolving environments, and ex-              dalone MCP tools.
panding tool ecosystems. In this setting, treating
prompts, tools, and coordination policies as static              Scaling selection via hierarchical manage-
assets can lead to accumulated brittleness, where             ment. As tool ecosystems grow, selecting appropri-
small interface changes, unseen task patterns, or en-         ate candidates becomes a major bottleneck. TCP
vironment specific constraints cause cascading fail-          supports delegating coherent tool families (or toolk-
ures. This motivates a protocol level self-evolution          its) to agent or environment managers, inducing a
mechanism that allows agent-associated compo-                 tree-structured index (category → toolkit → prim-
nents to be refined from execution feedback while             itive tool). This hierarchical routing substantially
remaining governed. In TEA, self-evolution is                 reduces search cost and aligns with TEA transfor-
coupled with version management and tracing so                mations (A2T/E2T/T2E) by allowing managers to
that each update is recorded with explicit version            prune branches and surface only context-relevant
lineage, enabling reproducibility, audit, and roll-           subsets.

                                                         20
    Embedding-based retrieval. Each tool is as-               mantics, versioning and dependency models, and
signed a vector embedding derived from its name,              mechanisms for context inheritance. Ultimately,
description, schema, and usage signals. Vector                while existing protocols facilitate the invocation
similarity enables rapid shortlist generation for can-        of resources, they fail to provide unified mecha-
didate tools and can be combined with keyword                 nisms for systematic management and structural
filtering and hierarchical routing (tree walk + ANN           evolution.
search). This hybrid retrieval pipeline improves re-              Protocol Focus: This dimension describes the
call under tool proliferation while reducing latency          primary communication and interaction patterns
and cognitive load for agent planners.                        each protocol addresses. TEA provides three
                                                              unified protocols: TCP (Tool Context Protocol)
B     Comparison with Other Protocols                         for tool management, ECP (Environment Context
                                                              Protocol) for environment abstraction, and ACP
Table 6 provides a systematic comparison across               (Agent Context Protocol) for agent orchestration.
fundamental protocol dimensions. We explain each              These protocols work together to enable seam-
dimension in detail as follows:                               less interoperability across all three component
                                                              types, with each protocol maintaining comprehen-
B.1    Basic Information
                                                              sive lifecycle tracking, version histories, and evo-
Proposer: This dimension identifies the origi-                lution support. This enables dynamic adaptation
nating organization for each protocol. Google’s               scenarios such as tool evolution (where tools can
A2A protocol was introduced as part of their                  be updated, refined, or replaced while maintaining
agent communication framework, focusing on en-                backward compatibility), prompt evolution (where
abling agents to communicate with each other. An-             agent prompts can be versioned and improved over
thropic’s MCP (Model Context Protocol) was de-                time), and agent capability evolution (where agents
signed to standardize how LLMs interact with tools            can learn and adapt their behaviors). A2A focuses
and resources. TEA Protocol is proposed in this               specifically on agent-to-agent messaging and coor-
work as a unified framework that extends beyond               dination, providing communication primitives but
these existing approaches by integrating tools, en-           not addressing tools or environments directly, and
vironments, and agents into a cohesive system.                lacks any version or evolution management. MCP
   Core Component: This dimension defines the                 handles tool and resource integration for LLMs,
fundamental building blocks treated as first-class            standardizing how models invoke tools and access
protocol components. The TEA Protocol uniquely                resources, but treats tools as static components
unifies Tools, Environments, and Agents as co-                without lifecycle or version management, making
equal, first-class components, each governed by               it impossible to support tool evolution or prompt
dedicated context protocols (TCP, ECP, ACP) that              refinement workflows.
provide comprehensive lifecycle and version man-
agement. This unified abstraction is critical for             B.2   Agent & System Features
enabling self-evolution, where components can dy-             Agent First-Class: First-class support signifies
namically adapt their implementations (e.g., code             that agents are modeled as independent, man-
evolution or prompt refinement). In contrast, ex-             aged protocol components with their own semantic
isting protocols lack a unified first-class compo-            schemas, state metadata, and lifecycle mechanisms.
nent abstraction. Google’s A2A protocol centers               TEA’s ACP provides full first-class status to agents,
primarily on agent-to-agent communication, and                capturing their roles, competencies, and objectives
does not establish tools, environments, context, or           within a unified schema that enables seamless reg-
tasks as independent, managed components. This                istration, discovery, and orchestration. A2A pro-
architectural limitation results in state dispersion          vides only partial support; although it enables com-
across heterogeneous agents, complicates global               munication, it treats agents more as opaque RPC
lifecycle management, and leads to a tight coupling           endpoints with service-level identifiers rather than
between reasoning and execution, which signifi-               semantically rich components with managed inter-
cantly hinders system refactorability. Anthropic’s            nal states. MCP does not define agents as protocol
MCP treats tools as passive, stateless interfaces             components at all, focusing instead on model-to-
rather than evolvable and composable components.              tool interactions, thereby overlooking the agent as
Within this framework, tools lack internal state se-          a primary unit of orchestration and management.

                                                         21
 Dimension                  TEA (Ours)                  A2A                            MCP

                                               Basic Information
 Proposer                   Our work                     Google                        Anthropic
 Core Entity                Tool, Environment, Agent     Agent, Tool                   Model
 Protocol Focus             Tool, Environment, Agent     Agent, Tool                   Tool/Resource

                                           Agent & System Features
 Agent First-Class          ✓                          ▲                               ×
 Multi-Agent                ✓                          ▲                               ×
 Tracer                     ✓                          ×                               ×
 Memory                     ✓                          ×                               ×
 Entity Lifecycle           ✓                          ×                               ×
 Version Management         ✓                          ×                               ×
 Self-Evolution Support     ✓                          ×                               ×

 Context Management         ✓                           ▲                              ×
 Entity Transformations     ✓                           ×                              ×
 Scalability                O(log n)                    O(n2 )                         O(n)

                                             General & Ecosystem
 Model-Agnostic             ✓                          ✓                               ✓
 Framework-Agnostic         ✓                          ✓                               ✓
 Key Strength               Unified                    Interop.                        Standard.
 Open Ecosystem             ✓                          ▲                               ▲

Table 6: Protocol-level comparison: TEA Protocol vs. A2A vs. MCP across fundamental dimensions. ✓ Supported;
▲ Partial; × Not supported. Highlighted rows indicate key distinguishing features.


   Multi-Agent: Multi-agent support refers to               This allows developers to understand how agents
mechanisms for coordinating multiple agents in              reason, act, and evolve throughout task completion,
collaborative, competitive, or hierarchical config-         facilitating debugging, optimization, and contin-
urations. TEA’s ACP formalizes multi-agent dy-              uous improvement of agent behaviors. A2A and
namics through structured relationship representa-          MCP lack tracing mechanisms, meaning execu-
tions, supporting hierarchical organization (where          tion tracking must be implemented ad-hoc in each
high-level agents coordinate low-level agents), co-         application, leading to inconsistent logging and
operative configurations (where agents collaborate          difficulty in understanding agent decision-making
toward shared goals), and competitive scenarios             processes and debugging complex workflows.
(where agents may have conflicting objectives).
                                                               Memory: Memory interfaces provide mecha-
A2A enables call-level agent interactions, allow-
                                                            nisms for storing, retrieving, and managing in-
ing agents to invoke each other as services, but
                                                            formation across agent interactions and sessions.
lacks structured collaboration patterns, or negoti-
                                                            TEA provides a dedicated memory manager that
ation mechanisms. MCP does not address multi-
                                                            coordinates different manager components (tool
agent scenarios at all, as it focuses on model-tool
                                                            managers, environment managers, agent managers)
interactions rather than agent coordination.
                                                            through session-based management. The memory
   Tracer: Tracer refers to mechanisms for record-          manager operates as a workflow agent that records
ing and tracking the complete execution process             complete execution histories, automatically deter-
of agents, capturing detailed execution traces, de-         mines when to summarize information, and ex-
cision points, tool invocations, state transitions,         tracts task insights to assist future task completion.
and intermediate results throughout task execu-             Critically, the session-based management ensures
tion. TEA provides comprehensive tracing capabil-           that concurrent calls do not result in resource con-
ities through its tracer system, which meticulously         flicts, maintaining data consistency and preventing
records the agent execution process for each task,          race conditions across multiple agent interactions.
enabling persistent task tracking, progress moni-           This enables agents to build upon past experiences
toring, error handling, and post-execution analysis.        and maintain long-term knowledge while ensur-

                                                       22
ing reliable concurrent access. A2A and MCP do               ing support, while MCP treats tools as immutable
not define memory management protocols, leav-                resources with no version control, making it impos-
ing memory concerns to be handled entirely at the            sible to support tool evolution, prompt refinement,
application layer, which can lead to inconsistent            or adaptive capability development.
memory management, difficulty in sharing knowl-                 Self-Evolution Support: Self-evolution support
edge across agents, and potential resource conflicts         refers to comprehensive mechanisms that enable
in concurrent scenarios.                                     components (tools, environments, and agents) to
   Component Lifecycle: Component lifecycle                  evolve, adapt, and improve over time. TEA pro-
management refers to comprehensive lifecycle                 vides full self-evolution support by combining com-
tracking and management for all component types              ponent lifecycle management and version manage-
(tools, environments, and agents) throughout their           ment systems, enabling components to dynamically
operational lifetime. TEA provides unified com-              update, refine, and evolve while maintaining opera-
ponent lifecycle management through its context              tional continuity and backward compatibility. This
protocols (TCP, ECP, ACP), handling creation,                enables critical self-evolution scenarios: tool evo-
registration, state tracking, execution monitor-             lution where tools can be dynamically updated, re-
ing, and controlled decommissioning for all three            fined, or replaced while maintaining version histo-
component types. This enables dynamic mainte-                ries; prompt evolution where agent prompts can be
nance of instance code, proper resource allocation,          versioned, A/B tested, and incrementally improved
state coherence, and graceful termination. Criti-            based on performance feedback; and agent capa-
cally, TEA’s lifecycle management supports self-             bility evolution where agents can learn from experi-
evolution scenarios where components can be up-              ences, adapt their behaviors, and maintain multiple
dated, refined, or replaced while maintaining op-            capability versions. The combination of lifecycle
erational continuity. A2A and MCP lack compre-               and version management enables rollback, com-
hensive lifecycle management at this level: A2A              parison, gradual deployment, and continuous im-
only provides basic agent communication without              provement workflows that are essential for building
lifecycle tracking for tools or environments, while          adaptive systems that improve over time. A2A and
MCP treats tools as static resources with no lifecy-         MCP completely lack self-evolution support: A2A
cle management, making it impossible to support              treats agents as static service endpoints without
dynamic updates or evolution.                                lifecycle or versioning mechanisms, while MCP
   Version Management: Version management                    treats tools as immutable resources with no lifecy-
refers to mechanisms for tracking, maintaining,              cle or version management, making it impossible
and managing multiple versions of components                 to support any form of evolution, refinement, or
(tools, environments, and agents) including their            adaptive capability development.
code, prompts, and capabilities. TEA provides
comprehensive version management through life-               B.3   Context & System Capabilities
cycle and version systems embedded in TCP, ECP,              Context Management: Context management
and ACP. This enables critical self-evolution sce-           refers to mechanisms for capturing, organizing, and
narios: code evolution where tool and environment            retrieving contextual information about tools, en-
implementations can be versioned, updated, and               vironments, agents, and their relationships. TEA
maintained with backward compatibility; prompt               offers comprehensive context management through
evolution where agent prompts can be versioned,              its three context protocols: TCP maintains tool con-
A/B tested, and incrementally improved based on              text with embedding-based retrieval and semantic
performance feedback; and capability evolution               relationship modeling, ECP manages environment
where agents can maintain multiple capability ver-           state and execution context, and ACP tracks agent
sions and gradually deploy improvements. Each                states and coordination context. This enables in-
component maintains version metadata, change                 telligent tool selection, environment-aware execu-
histories, and evolution trajectories, enabling roll-        tion, and context-aware agent orchestration. A2A
back, comparison, and gradual deployment of im-              provides limited context sharing between agents
provements. This is essential for building adaptive          through message passing, but lacks structured con-
systems that improve over time. A2A and MCP                  text management or relationship modeling. MCP
completely lack version management: A2A treats               uses flat tool descriptions without modeling inter-
agents as static service endpoints without version-          tool relationships, toolkits, or contextual execution

                                                        23
environments, making it difficult to select appropri-          properties: TEA provides a unified LLM interface
ate tools in large-scale systems.                              at the infrastructure layer that abstracts model
   Component Transformations: Component                        heterogeneity, A2A’s agent communication is
transformations enable components (tools, envi-                independent of the underlying models, and MCP’s
ronments, and agents) to dynamically change their              tool interface works with any LLM that supports
roles (e.g., an agent becoming a tool, or an environ-          function calling. This ensures broad compatibility
ment becoming an agent). TEA uniquely supports                 and allows developers to choose models and
six transformation types: Agent-to-Tool (A2T) en-              frameworks based on their specific needs rather
capsulates agent capabilities as reusable tools, Tool-         than protocol constraints.
to-Agent (T2A) designates tools as agent actuators,                Key Strength: This dimension highlights each
Environment-to-Tool (E2T) converts environment                 protocol’s primary advantage. TEA’s strength lies
actions into toolkits, Tool-to-Environment (T2E)               in its unified integration of Tools, Environments,
elevates tool sets into environment abstractions,              and Agents into a single cohesive framework, en-
Agent-to-Environment (A2E) encapsulates agents                 abling seamless interoperability and dynamic trans-
as interactive environments for hierarchical model-            formations between component types. A2A excels
ing, and Environment-to-Agent (E2A) infuses rea-               at agent interoperability, providing efficient mech-
soning into environments. These transformations                anisms for agents to communicate and coordinate.
enable dynamic role reconfiguration and flexible               MCP provides robust tool standardization, making
system architectures. A2A and MCP do not support               it easy to integrate diverse tools with LLMs through
component transformations, meaning components                  a consistent interface.
have fixed roles that cannot be dynamically adapted                Open Ecosystem Support: Open ecosystem
to changing task requirements.                                 support refers to whether a protocol can indepen-
   Scalability: In an open ecosystem with n coor-              dently enable a thriving ecosystem of interoperable
dinatable resources, the fundamental difference in             agents, tools, and environments without requiring
coordination overhead stems from the presence or               additional frameworks. TEA provides a complete
absence of hierarchical component abstraction and              protocol stack with all necessary components (tool
routing mechanisms. A2A adopts a flat multi-agent              management, environment abstraction, agent or-
peer-to-peer collaboration model, where coordina-              chestration, transformations, context management,
tion can grow quickly with system scale due to                 etc.) to support an open ecosystem where different
dense pairwise interactions and state alignment.               developers can create compatible agents, tools, and
MCP reduces tool integration costs through uni-                environments that seamlessly interoperate. A2A
fied interfaces, but still relies on traversing a large        and MCP provide partial ecosystem support: A2A
candidate pool or explicit application-level orches-           enables agent-to-agent interoperability but lacks
tration during resource discovery and capability               tool and environment management, requiring addi-
matching, which can make coordination grow with                tional frameworks for complete ecosystem support;
the number of resources. In contrast, TEA unifies              MCP enables tool integration and standardization
agents, tools, and environments as managed com-                but lacks agent coordination and environment man-
ponents through transformations (e.g., A2E), and               agement, also requiring additional frameworks to
utilizes tree-structured indexing and hierarchical             achieve full ecosystem capabilities.
routing for resource localization and task distribu-
tion. Under hierarchical capability organization,              C    Details of TEA Protocol
this can reduce coordination to logarithmic-depth
routing, since each decision only considers a small,           We provide a detailed presentation of the TEA Pro-
context-relevant subset at each level.                         tocol in this section, as illustrated in Figure 1. The
                                                               protocol architecture is fundamentally designed
B.4   General & Ecosystem                                      around coroutine-based asynchronous execution,
Model-Agnostic and Framework-Agnostic:                         enabling concurrent and parallel execution across
Model-agnostic means protocols work with diverse               all system components. This design supports mul-
LLM backends (GPT, Claude, Gemini, etc.),                      tiple execution patterns: a single agent can concur-
while framework-agnostic means they can be                     rently execute multiple independent tasks without
integrated into different application frameworks.              state interference, multiple agents can coordinate
All three protocols are designed with these                    on shared tasks through collaborative mechanisms,

                                                          24
and multiple agents can operate on distinct tasks in         rollback.
parallel.
   The TEA Protocol comprises three architectural            C.1   Basic Managers
layers: i) Basic Managers provide foundational
                                                             The Basic Managers constitute the foundation of
services through six specialized managers: the
                                                             the TEA Protocol, providing essential services that
model manager abstracts heterogeneous LLM back-
                                                             enable higher-level functionalities. These man-
ends through a unified interface, ensuring model-
                                                             agers include:
agnostic interoperability; the prompt manager han-
dles prompt lifecycle management, versioning,
                                                             • Model Manager provides a unified interface for
and retrieval for agent systems; the memory man-
                                                               diverse large language models across multiple
ager coordinates memory operations across differ-
                                                               providers (OpenAI, Anthropic, Google, Open-
ent component managers via session-based con-
                                                               Router, etc.), supporting various model types in-
currency control, preventing resource conflicts in
                                                               cluding chat/completions, responses API, embed-
concurrent scenarios; the dynamic manager im-
                                                               dings, and transcriptions. The manager maintains
plements serialization and deserialization mech-
                                                               a centralized registry of model configurations,
anisms, converting components (prompts, mem-
                                                               each encapsulating provider-specific parameters,
ory, agents, tools, environments) and their asso-
                                                               capabilities (streaming, function calling, vision),
ciated code into JSON representations for persis-
                                                               and fallback mechanisms. It abstracts provider
tence and restoration; the version manager main-
                                                               heterogeneity through a standardized invocation
tains version histories for all components, where
                                                               interface, enabling seamless model switching and
modifications generate new versions while preserv-
                                                               ensuring consistent interaction patterns regard-
ing backward compatibility, and component ac-
                                                               less of the underlying API. The manager supports
cess by identifier retrieves the most recent version
                                                               asynchronous execution, tool/function calling,
by default; and the tracer captures comprehensive
                                                               structured output formats, and automatic fallback
execution traces, recording decision points, tool
                                                               to alternative models upon failures, ensuring ro-
invocations, state transitions, and intermediate re-
                                                               bust and reliable model access across the system.
sults for post-execution analysis and debugging. ii)
Core Protocols define three context protocols: the           • Prompt Manager manages the complete life-
Tool Context Protocol (TCP), Environment Con-                  cycle of prompts for agents, providing compre-
text Protocol (ECP), and Agent Context Protocol                hensive version control, template rendering, and
(ACP), each managing their respective component                dynamic updates. The manager maintains a cen-
types with dedicated schemas, metadata registries,             tralized registry of prompt configurations, each
and lifecycle management. iii) Protocol Trans-                 encapsulating system prompts, agent message
formations establish bidirectional conversion rela-            templates, metadata, and version histories. It sup-
tionships among TCP, ECP, and ACP, enabling dy-                ports modular template rendering with dynamic
namic role reconfiguration and seamless resource               variable substitution, enabling flexible prompt
orchestration across component boundaries.                     composition through configurable modules. The
   Additionally, the protocol incorporates a Self-             manager implements automatic versioning where
Evolution Module that addresses the critical re-               prompt updates create new versions while pre-
quirement for adaptive agent capabilities by encap-            serving historical versions, enabling rollback and
sulating evolvable components, including prompts,              comparative analysis. It provides asynchronous
tool implementations, agent architectures, mem-                registration, retrieval, and update operations with
ory strategies, environment actions, and success-              concurrent initialization support, ensuring effi-
ful execution solutions, as differentiable variables.          cient prompt management across multiple agents.
The module integrates textgrad optimization and                The manager integrates with the self-evolution
self-reflection mechanisms, allowing agents to it-             module by exposing trainable variables within
eratively refine these components during task exe-             prompts, allowing optimization algorithms to re-
cution. Optimized components are automatically                 fine prompt content while maintaining version
registered as new versions through the version man-            consistency. Prompts are persisted as JSON con-
ager, ensuring that subsequent tasks leverage im-              figurations and can be exported as contract docu-
proved capabilities while maintaining access to                ments, ensuring reproducibility and documenta-
historical versions for comparative analysis and               tion of prompt evolution.

                                                        25
• Memory Manager provides comprehensive                        and enabling access to any historical version for
  memory support to agents, managing the com-                  rollback, comparison, or analysis. The manager
  plete lifecycle of memory systems through reg-               supports version lifecycle operations including
  istration, initialization, and session coordination.         deprecation and archiving, allowing controlled
  The manager implements session-based concur-                 phase-out of older versions while preserving his-
  rency control, where each agent task operates                torical records. Version information is persisted
  within isolated memory sessions identified by                as JSON, and component access by name auto-
  session IDs, agent names, and task IDs. This                 matically retrieves the latest version by default,
  session isolation ensures that concurrent calls              while explicit version specification enables pre-
  from multiple agents or tasks do not result in               cise version control. This unified versioning sys-
  resource conflicts or data corruption. The man-              tem ensures consistent evolution tracking across
  ager supports event-based memory operations,                 all component types and enables seamless roll-
  allowing agents to record execution events, step             back capabilities when needed.
  information, and contextual data throughout task
                                                              • Tracer provides comprehensive execution trac-
  execution. Memory systems are registered with
                                                                ing capabilities for recording and analyzing agent
  configurations and can be dynamically retrieved,
                                                                execution processes throughout task completion.
  updated, and versioned, enabling agents to main-
                                                                The tracer maintains session-based record man-
  tain persistent state and learn from historical in-
                                                                agement, where each execution step is captured
  teractions while ensuring thread-safe concurrent
                                                                as a structured record containing observation
  access.
                                                                data, tool invocations, session identifiers, task
• Dynamic Manager provides runtime code exe-                    identifiers, timestamps, and unique record IDs.
  cution and serialization capabilities for all com-            Records are organized by session ID, enabling
  ponents (prompts, memory, agents, tools, envi-                isolation of execution traces across different
  ronments) and their associated code. The man-                 agent sessions and tasks while supporting cross-
  ager enables dynamic loading of Python classes                session analysis. The tracer implements flexible
  and functions from source code strings, creat-                query mechanisms, allowing retrieval of records
  ing virtual modules in memory without requiring               by session ID, task ID, record index, or record
  disk-based files. It implements intelligent code              ID, facilitating both real-time monitoring and
  analysis to automatically detect and inject neces-            post-execution analysis. It supports persistent
  sary imports based on symbol usage, supporting                storage through JSON serialization with file lock-
  context-aware import injection for different com-             ing mechanisms to ensure thread-safe concurrent
  ponent types. The manager provides serialization              access, enabling execution traces to be saved,
  and deserialization mechanisms for parameter                  loaded, and shared across different execution
  schemas, converting Pydantic models to JSON                   contexts. The tracer captures the complete exe-
  representations and reconstructing them when                  cution trajectory including decision points, state
  needed. This enables components and their code                transitions, tool call sequences, and intermedi-
  to be stored as JSON configurations, loaded dy-               ate results, providing a comprehensive audit trail
  namically at runtime, and shared across different             for debugging, performance analysis, behavior
  execution contexts, facilitating code evolution,              understanding, and continuous improvement of
  version management, and dynamic component                     agent capabilities.
  instantiation.
                                                              These components work together to support the
• Version Manager provides unified version man-               coroutine-based asynchronous framework, en-
  agement for all component types (tools, environ-            abling parallel execution and concurrent task han-
  ments, agents, prompts, memory, etc.), maintain-            dling.
  ing comprehensive version histories with meta-
  data, descriptions, and timestamps. The manager             C.2   Core Protocols
  implements semantic versioning with automatic               The TEA Protocol defines three core context proto-
  version generation, supporting major, minor, and            cols: the Tool Context Protocol (TCP), the Envi-
  patch version increments based on the nature                ronment Context Protocol (ECP), and the Agent
  of changes. It maintains version histories for              Context Protocol (ACP). These protocols share
  each component, tracking the evolution trajectory           a unified architectural design, each implemented

                                                         26
through two core components: a context manager               ToolContextManager and the TCPServer. The Tool-
and a server. The context manager serves as the              ContextManager serves as the central orchestra-
central orchestrator, responsible for context engi-          tor for tool lifecycle management, supporting tool
neering (maintaining contextual information and              loading from both local registries (via the TOOL
relationships between components), lifecycle man-            registry system) and persistent JSON configura-
agement (handling component registration, version-           tions, enabling seamless integration of tools across
ing, state tracking, and resource allocation), and           different deployment scenarios. During tool regis-
semantic retrieval (enabling efficient component             tration, TCP automatically generates multiple rep-
discovery through vector embeddings). The server             resentation formats for each tool: function-calling
component encapsulates the context manager and               schemas for LLM function calling interfaces, natu-
exposes a unified interface, providing operations            ral language text descriptions for human-readable
for component registration, retrieval, execution,            documentation, and structured argument schemas
version management, and lifecycle control to other           (Pydantic BaseModel types) for type-safe parame-
system modules. Each protocol generates a unified            ter validation, providing LLMs with rich semantic
contract document (similar to Anthropic’s Agent              information for accurate parameter inference. TCP
Skills (Anthropic, 2025)) that aggregates all regis-         incorporates comprehensive version management,
tered components’ descriptions, providing a com-             maintaining complete version history for each tool
prehensive overview of available tools, environ-             and supporting version restoration, enabling tools
ments, and agents with their capabilities, parame-           to evolve while preserving backward compatibility.
ters, and usage guidelines. This architectural pat-          The protocol employs a semantic retrieval mecha-
tern ensures consistent access patterns across tools,        nism that stores each tool’s description and meta-
environments, and agents while maintaining sepa-             data as vector embeddings using FAISS, enabling
ration of concerns between internal management               efficient similarity-based tool discovery through
logic and external service interfaces.                       query–embedding comparisons. Additionally, TCP
                                                             generates tool contracts that aggregate all regis-
C.2.1   Tool Context Protocol                                tered tools into unified documentation, facilitating
MCP (Anthropic, 2024b) is the most widely                    tool discovery and usage. The TCPServer provides
adopted tool protocol and is defined by three com-           a unified API interface that encapsulates the Tool-
ponents: tools, prompts, and resources, correspond-          ContextManager, exposing operations for tool reg-
ing respectively to model-controlled functions,              istration, retrieval, execution, version management,
user-initiated interactive templates, and client-            and lifecycle control, ensuring consistent tool ac-
managed data. However, despite its widespread                cess patterns across the system.
adoption, MCP suffers from several fundamental
limitations that hinder its effectiveness in complex         C.2.2   Environment Context Protocol
multi-agent systems (see Table 6). First, MCP lacks          In reinforcement learning, frameworks such as
context management capabilities, meaning that tool           Gym (Brockman et al., 2016) provide standardized
execution environments cannot be adaptively pro-             interfaces for training and testing environments,
vided to agents, constraining the system’s ability to        where each environment specifies its own observa-
maintain coherent context across tool invocations.           tion and action spaces. The core abstraction of an
Second, MCP provides no version management                   environment consists of two fundamental compo-
system, preventing tools from evolving over time             nents: observation (the current state of the environ-
while maintaining backward compatibility and ver-            ment, accessible through state queries) and action
sion history. Third, MCP lacks component life-               (operations that agents can perform to interact with
cycle management, meaning that tools cannot be               and modify the environment state). However, most
dynamically registered, updated, or retired with             existing research on general-purpose agent systems
proper lifecycle control, limiting the system’s abil-        either focuses on single environments or relies on
ity to manage tool resources effectively.                    ad-hoc adaptations to independent environments,
   To address these limitations, we propose the              seldom addressing the need for unified environ-
Tool Context Protocol (TCP), a comprehensive                 ment interfaces. Recent attempts to encapsulate
framework that fundamentally extends MCP’s ca-               environments as MCP tools allow agents to inter-
pabilities through several key innovations. TCP              act with them, but this approach lacks mechanisms
is implemented through two core components: the              to capture inter-tool dependencies and to manage

                                                        27
the contextual execution environments required by              thereby complicating consistent state maintenance
tools.                                                         and coordination in multi-agent scenarios.
   To overcome these limitations, we introduce the                To overcome these shortcomings, we introduce
Environment Context Protocol (ECP), a compre-                  the Agent Context Protocol (ACP), which es-
hensive framework that establishes unified inter-              tablishes a unified schema for registering, repre-
faces and contextual management across diverse                 senting, and coordinating agents within the TEA
computational environments. ECP follows a simi-                Protocol. ACP follows a similar architecture to
lar architecture to TCP, implemented through two               TCP and ECP, implemented through two core
core components: the EnvironmentContextMan-                    components: the AgentContextManager and the
ager and the ECPServer. At its core, ECP rec-                  ACPServer. Similar to TCP and ECP, ACP sup-
ognizes that each environment provides a set of                ports agent loading from both local registries and
actions that agents can invoke, where each action              persistent configurations, and incorporates compre-
represents an operation that agents can perform to             hensive version management, semantic retrieval
interact with the environment. Each environment                mechanisms, and contract generation. The key dis-
maintains its own state (observation) accessible               tinction is that ACP manages agents (autonomous
through state queries, while actions provide the               components with reasoning capabilities) rather than
means for agents to interact with and modify this              tools or environments, enabling agents to be regis-
state. Similar to TCP, ECP supports environment                tered, orchestrated, and coordinated through stan-
loading from both local registries and persistent              dardized interfaces. ACP establishes a unified
configurations, automatically discovers and regis-             schema for representing agents through semanti-
ters all actions defined within each environment,              cally enriched metadata that captures agents’ roles,
and incorporates comprehensive version manage-                 competencies, and objectives. The protocol formal-
ment, semantic retrieval mechanisms, and contract              izes the modeling of inter-agent dynamics, allow-
generation. The key distinction is that ECP man-               ing for cooperative, competitive, and hierarchical
ages environments (which encapsulate observation               configurations through structured relationship rep-
and action spaces) rather than standalone tools, en-           resentations. ACP enables persistent state tracking
abling agents to interact with computational envi-             across tasks and sessions, ensuring continuity and
ronments through standardized action interfaces                context preservation in multi-agent interactions. By
while maintaining environment state coherence.                 embedding contextualized descriptions of agents
                                                               and their interactions, ACP facilitates flexible or-
C.2.3   Agent Context Protocol                                 chestration, adaptive collaboration, and systematic
Existing agent frameworks or protocols, such as                integration with TCP and ECP, laying the ground-
A2A (Google, 2025), typically rely on ad-hoc                   work for scalable and extensible multi-agent archi-
strategies for defining and managing agents, where             tectures.
each agent is associated with specific roles, capa-
bilities, and policies. However, despite their utility,        C.3   Protocol Transformations
such systems suffer from several fundamental lim-              While TCP, ECP, and ACP provide indepen-
itations that hinder their effectiveness in complex            dent specifications for tools, environments, and
multi-agent systems (see Table 6). First, existing             agents, practical deployment requires interoperabil-
frameworks lack standardized representations of                ity across these protocols. Thus, communication
agent attributes, making it difficult to systemati-            mechanisms and well-defined transformation path-
cally capture and reason about agents’ roles, com-             ways are indispensable for enabling components to
petencies, and objectives, leading to poor interop-            assume alternative roles and exchange contextual
erability across different agent implementations.              information in a principled manner. For instance,
Second, existing approaches provide insufficient               when an agent must operate as a tool within a larger
means to capture and formalize inter-agent inter-              workflow, an explicit agent-to-tool transformation
actions, such as delegation, collaboration, or hier-           becomes necessary. More generally, we identify
archical organization, limiting the system’s ability           six fundamental categories of protocol transfor-
to support structured multi-agent coordination pat-            mations: Agent-to-Tool (A2T), Environment-to-
terns. Third, existing frameworks fail to explicitly           Tool (E2T), Agent-to-Environment (A2E), Tool-
encode the contextual relationships between agents             to-Environment (T2E), Tool-to-Agent (T2A), and
and the environments or tools they operate with,               Environment-to-Agent (E2A). Together, these

                                                          28
transformations constitute the foundation for dy-               tual rules. This conversion allows agents to inter-
namic role reconfiguration, enabling computational              act with toolkits not merely as isolated functions
components to flexibly adapt their functional scope             but as structured environments, thereby support-
in response to task requirements and system con-                ing sequential decision-making, context preser-
straints. This design not only ensures seamless                 vation, and adaptive control. For example, a soft-
interoperability across heterogeneous contexts but              ware development toolkit comprising tools for
also enhances the adaptability and scalability of               code editing, compilation, and debugging can be
multi-entity systems.                                           encapsulated as a programming environment, en-
                                                                abling agents to plan and execute development
• Agent-to-Tool (A2T). The A2T transformation                   tasks while maintaining consistent state across
  encapsulates an agent’s capabilities and reason-              tool invocations.
  ing into a standardized tool interface, preserving
  contextual awareness while enabling seamless                • Agent-to-Environment (A2E). The A2E trans-
  integration with existing tool ecosystems. For ex-            formation encapsulates an agent as an interactive
  ample, it can instantiate a deep researcher work-             environment, exposing its decision rules, behav-
  flow that first generates queries, then extracts in-          iors, and state dynamics as an operational context
  sights, and finally produces summaries, thereby               for other agents. This conversion enables agents
  providing a general-purpose tool for internet-                to function not only as autonomous components
  scale retrieval tasks.                                        but also as adaptable environments in which other
                                                                agents can act, thereby supporting multi-agent
• Tool-to-Agent (T2A). The T2A transformation                   training, hierarchical control, and interactive sim-
  designates tools as the operational actuators of an           ulations. For example, in a multi-agent simu-
  agent, mapping the agent’s goals or policies into             lation, a market agent can be represented as an
  parameterized tool invocations. In this view, the             environment that provides trading rules and dy-
  agent reasons at a higher level while delegating              namic market responses, allowing other agents to
  concrete execution steps to tools, ensuring align-            engage in transactions and learn adaptive strate-
  ment between the agent’s decision space and the               gies. Similarly, in human-in-the-loop interaction,
  tool’s functional constraints. For example, a data            a human agent can be modeled as an environ-
  analysis agent may employ SQL tools to query                  ment, enabling artificial agents to interpret user
  structured databases, or a design agent may in-               feedback and constraints as contextual signals
  voke image editing tools to implement creative                for decision-making.
  modifications. This separation allows agents to
  focus on strategic reasoning while relying on               • Environment-to-Agent (E2A). The E2A trans-
  tools as reliable execution mechanisms.                       formation embeds reasoning and adaptive
                                                                decision-making into the state dynamics and con-
• Environment-to-Tool (E2T). The E2T trans-
                                                                textual rules of an environment, thereby elevat-
  formation converts environment-specific actions
                                                                ing it into an autonomous agent. In this way, the
  and capabilities into standardized tool interfaces,
                                                                environment is no longer a passive setting for
  enabling agents to interact with environments
                                                                action execution but becomes an active partici-
  through consistent tool calls. It maintains en-
                                                                pant capable of initiating behaviors, coordinating
  vironment state coherence and exposes contex-
                                                                with other agents, and enforcing constraints. For
  tual information about available actions, allowing
                                                                example, in adversarial gaming scenarios, an en-
  agents to operate across heterogeneous environ-
                                                                vironment that originally only defines the state
  ments without bespoke adaptations. For example,
                                                                and action spaces can be transformed into an op-
  in a browser environment, actions such as Navi-
                                                                ponent agent that not only formulates strategies
  gate, GoBack, and Click can be consolidated into
                                                                and responds proactively to player actions but
  a context-aware toolkit that is directly accessible
                                                                also dynamically adjusts difficulty and interac-
  to agents.
                                                                tion patterns, providing a more challenging train-
• Tool-to-Environment (T2E). The T2E transfor-                  ing and evaluation platform. This transforma-
  mation elevates a collection of tools into an envi-           tion expands the functional role of environments
  ronment abstraction, where individual tool func-              within agent systems and offers a more dynamic
  tions are treated as actions within a coherent ac-            and realistic testbed for multi-agent cooperation
  tion space governed by shared state and contex-               and competition research.

                                                         29
  These six transformation categories establish a               It then constructs a differentiable style supervision
comprehensive framework for dynamic resource or-                signal by prompting an LLM to attribute errors
chestration within the TEA Protocol. By enabling                to specific spans of the variable and to produce
seamless transitions between tools, environments,               gradient-like edit directions. The optimizer applies
and agents, the protocol transformations support                the suggested edits to obtain an updated variable,
adaptive architectures that reconfigure functional              reruns a lightweight validation on held-out traces
components in response to task requirements and                 or the current task, and keeps the update only if it
contextual constraints.                                         improves the chosen criteria. This loop repeats for
                                                                a small number of iterations, after which the final
C.4   Self-Evolution Module                                     variant is registered as a new component version
The Self-Evolution Module addresses the growing                 with its lineage and associated trace.
need for agent evolution capabilities in modern AI                  Self-reflection. Self-reflection treats agent-
systems. This module enables agents to continu-                 associated components as optimizable variables
ously improve their performance by optimizing var-              and improves them through structured critique and
ious components during task execution. The mod-                 revision rather than gradient-style updates. Con-
ule wraps evolvable components as evolvable vari-               cretely, after a run, the system summarizes the trace
ables, including: prompts that guide agent behavior             into a compact diagnosis that highlights failure
and reasoning; tool code that implements agent                  points, missing information, incorrect assumptions,
capabilities; agent code that defines agent architec-           or unsafe actions, and then selects which variables
tures and decision-making logic; memory code that               to optimize based on their causal contribution to the
manages information storage and retrieval; environ-             observed failures. A reflection prompt then guides
ment code that defines interaction spaces; and agent            the model to propose targeted changes to the se-
execution solutions that represent successful task              lected variables, such as rewriting a prompt instruc-
completion strategies. The module employs two                   tion, refining a tool description or schema, adjust-
key algorithms for optimization: textgrad (Yuk-                 ing a planning heuristic, or generating a patch to a
sekgonul et al., 2025) provides gradient-based opti-            tool implementation. Candidate changes are evalu-
mization for text-based components, enabling fine-              ated through re-execution under the same environ-
grained improvements through iterative refinement;              ment boundaries and constraints, using the tracer
and self-reflection enables agents to analyze their             to verify that the revised component improves task
own performance, identify weaknesses, and pro-                  outcomes and does not introduce new violations.
pose improvements. When components are opti-                    Accepted changes are committed as new versions
mized during task execution, the optimized ver-                 with rollback support, enabling future runs to se-
sions are automatically registered as new versions              lect improved variants while preserving historical
through the version manager, ensuring that subse-               baselines.
quent tasks can leverage the improved components
while maintaining access to previous versions for               C.5   Formalization
rollback and comparison. This self-evolution ca-
                                                                In this subsection, we present a formal definition
pability enables agents to adapt and improve over
                                                                of the TEA protocol and its basic properties.
time, learning from experience and continuously
refining their capabilities without manual interven-            Definition 1 (TEA Protocol). Let T , E, A denote
tion.                                                           the sets of tools, environments, and agents; let
   TextGrad. TextGrad (Yuksekgonul et al., 2025)                TCP/ECP/ACP be the context protocols defined
treats a target component (e.g., a prompt template              in this appendix; and let M denote the set of basic
or a code snippet) as an optimizable variable and               managers, including the model manager, prompt
uses feedback from execution to drive iterative up-             manager, memory manager, dynamic manager, ver-
dates. In our setting, the feedback signal can be               sion manager, and tracer, which provide founda-
defined from task outcomes and trace data, such as              tional services for the protocol. The TEA Protocol
success or failure, constraint violations, tool error           is defined as the tuple
messages, intermediate correctness checks, and any
available scalar scores. Given a current variable                  TEA = ⟨TCP, ECP, ACP, M, PTEA ⟩,
state, the system first runs the component in a con-
trolled setting and collects a run trace via the tracer.        where PTEA is a family of typed transformations

                                                           30
over T ∪ E ∪ A                                               • S is the TCP server that encapsulates C and ex-
                                                               poses a unified interface, delegating all oper-
{A2T, E2T, T2E, T2A, A2E, E2A} ⊆ PTEA                          ations to the context manager while providing
that satisfy: (i) interface consistency (exposed I/O           consistent access patterns.
signatures remain well-typed under the target pro-           • I is the set of interfaces exposed by S:
tocol), and (ii) closure/compositionality (the com-
position of valid transformations is again an ele-             – init - initialize tools from registry and code,
ment of PTEA whenever domains and codomains                      build instances, initialize vector database
match).                                                        – register - create instance, build ToolConfig,
                                                                 store in registry
Definition 2 (Tool). A tool is defined as a tuple
                                                               – get - get tool instance by name from active
           T = ⟨nT , dT , mT , gT , ϕT ⟩,                        registry
                                                               – info - get tool configuration by name from
where nT is the tool name, dT is the descrip-
                                                                 active registry
tion, mT is the metadata dictionary, gT ∈
                                                               – retrieve - retrieve similar tools via semantic
{True, False} indicates whether the tool supports
                                                                 search using vector database
self-evolution (i.e., whether its code can be opti-
mized during task execution), and ϕT : IT → OT                 – list - list all registered tool names
is the functional mapping from input space IT to               – update - update existing tool with new imple-
output space OT that implements the tool’s behav-                mentation, generate new version
ior.                                                           – copy - duplicate existing tool with optional
Definition 3 (Tool Configuration). A tool configu-               new name and version
ration is defined as                                           – unregister - remove tool from active registry
                                                                 and version history
         ToolConfig = ⟨T, vT , CT , FT ⟩,                      – restore - restore specific historical version
                                                                 of tool by name and version
where T = ⟨nT , dT , mT , gT , ϕT ⟩ is the tool defi-
nition, vT is the version string, CT is the source             – vars - extract tool source code as Variable
code string, and FT = {Ffc,T , Ftext,T , Fschema,T }             objects for self-evolution
is the set of tool representations (function-calling           – setvars - update tool code variables for self-
schema, natural language text, and structured ar-                evolution, generate new version
gument schema).                                                – invoke - execute tool by name with structured
Definition 4 (Tool Context Protocol (TCP)). We                   input, return ToolResponse
formalize TCP as the tuple                                     – contract - generate unified documentation
                                                                 by aggregating all tools’ descriptions
               TCP = ⟨T , C, S, I⟩,                            – save - serialize tool configurations and ver-
                                                                 sion history to JSON file
where:
                                                               – load - deserialize tool configurations and ver-
• T is the set of registered tools, each T ∈ T                   sion history from JSON file
  defined as ⟨nT , dT , mT , gT , ϕT ⟩ and associated
  with a ToolConfig that maintains version his-              Given a request r = (tool_name, tool_args), S
  tory HT : V ⇀ ToolConfig (a partial function               delegates to C, which uses get to obtain the tool in-
  mapping version strings to configurations).                stance from ρ using tool_name, and then invokes
                                                             it with tool_args via the invoke operation, re-
• C is the tool context manager that maintains state
                                                             turning a ToolResponse with execution results.
  and implements all core functionalities: (i) state
  mappings ρ : S ⇀ ToolConfig (active registry)              Note. TCP explicitly supports the TEA transforma-
  and η : S × V ⇀ ToolConfig (version history),              tions A2T via an exposure operator ιA : A 7→ T
  (ii) embedding service ξ : (dT , mT ) → Rd with            and E2T via a lifting operator Λ : E 7→ (SE , KE ).
  semantic retrieval via vector database, and (iii)          Definition 5 (Environment). An environment is
  lifecycle operations including loading from reg-           defined as a tuple
  istries and code, building instances, version man-
  agement, and contract generation.                                 E = ⟨nE , dE , mE , gE , AE , σE , τE ⟩,

                                                        31
where nE is the environment name, dE is the de-                 – init - initialize environments from registry
scription, mE is the metadata dictionary, gE ∈                    and code, build instances, initialize vector
{True, False} indicates whether the environment                   database
supports self-evolution, AE is the action space (a              – register - create instance, discover actions,
dictionary mapping action names to action con-                    build EnvironmentConfig, store in registry
figurations), σE : ⊥ → SE is the state retrieval                – get - get environment instance by name from
function that returns the current state SE of the                 active registry
environment, and τE : S × D → Oa is the action                  – info - get environment configuration by name
execution function that takes an action name and                  from active registry
input dictionary and returns the action result.                 – state - get current state of environment by
Definition 6 (Environment Configuration). An en-                  name via get_state method
vironment configuration is defined as                           – retrieve - retrieve similar environments via
                                                                  semantic search using vector database
 EnvironmentConfig = ⟨E, vE , CE , AE , RE ⟩,
                                                                – list - list all registered environment names
where E = ⟨nE , dE , mE , gE , AE , σE , τE ⟩ is the            – update - update existing environment with
environment definition, vE is the version string,                 new implementation, generate new version
CE is the source code string, AE is the action                  – copy - duplicate existing environment with op-
space (dictionary of action configurations with                   tional new name and version
multi-format representations), and RE is the rules              – unregister - remove environment from ac-
string (generated environment rules for interac-                  tive registry and version history
tion).                                                          – restore - restore specific historical version
Definition 7 (Environment Context Protocol                        of environment by name and version
(ECP)). We formalize ECP as the tuple                           – vars - extract environment source code as
                                                                  Variable objects for self-evolution
               ECP = ⟨E, C, S, I⟩,                              – setvars - update environment code variables
                                                                  for self-evolution, generate new version
where:                                                          – invoke - execute environment action by name
                                                                  and action name with structured input
• E is the set of registered environments, each E ∈
  E defined as ⟨nE , dE , mE , gE , AE , σE , τE ⟩ and          – contract - generate unified documentation
  associated with an EnvironmentConfig that                       by aggregating all environments’ rules
  maintains version history HE : V ⇀                            – save - serialize environment configurations
  EnvironmentConfig (a partial function map-                      and version history to JSON file
  ping version strings to configurations).                      – load - deserialize environment configurations
                                                                  and version history from JSON file
• C is the environment context manager that
  maintains state and implements all core func-               Given       a        request    r           =
  tionalities: (i) state mappings ρ : S ⇀                     (env_name, action_name, action_args),
  EnvironmentConfig (active registry) and η :                 S delegates to C, which uses get to obtain the
  S × V ⇀ EnvironmentConfig (version history),                environment instance from ρ using env_name,
  (ii) embedding service ξ : (dE , mE , AE ) → Rd             and then invokes the action with action_name
  with semantic retrieval via vector database, and            and action_args via the invoke operation,
  (iii) lifecycle operations including loading from           returning an action result.
  registries and code, building instances, action             Note. ECP explicitly supports the TEA transfor-
  discovery, version management, and contract                 mations A2E via an encapsulation operator ΩA :
  generation.                                                 A 7→ E b that presents an agent as an interactive
• S is the ECP server that encapsulates C and                 environment, and T2E via an abstraction operator
  exposes a unified interface, delegating all oper-           Γ : (S, K) 7→ Eb that consolidates a toolkit into an
  ations to the context manager while providing               environment abstraction.
  consistent access patterns.                                 Definition 8 (Agent). An agent is defined as a tuple
• I is the set of interfaces exposed by S:                                 A = ⟨nA , dA , mA , gA ⟩,

                                                         32
where nA is the agent name, dA is the descrip-                   – list - list all registered agent names
tion, mA is the metadata dictionary, and gA ∈                    – update - update existing agent with new im-
{True, False} indicates whether the agent sup-                     plementation, generate new version
ports self-evolution.                                            – copy - duplicate existing agent with optional
Definition 9 (Agent Configuration). An agent con-                  new name and version
figuration is defined as                                         – unregister - remove agent from active reg-
                                                                   istry and version history
         AgentConfig = ⟨A, vA , CA , FA ⟩,
                                                                 – restore - restore specific historical version
where A = ⟨nA , dA , mA , gA ⟩ is the agent defini-                of agent by name and version
tion, vA is the version string, CA is the source                 – vars - extract agent source code as Variable
code string, and FA is the set of agent representa-                objects for self-evolution
tions (function-calling schemas, natural language                – setvars - update agent code variables for
descriptions, and Pydantic BaseModel argument                      self-evolution, generate new version
schemas).                                                        – invoke - execute agent method by name with
Definition 10 (Agent Context Protocol (ACP)). We                   structured input, return agent response
formalize ACP as the tuple                                       – contract - generate unified documentation
                                                                   by aggregating all agents’ descriptions
               ACP = ⟨A, C, S, I⟩,
                                                                 – save - serialize agent configurations and ver-
where:                                                             sion history to JSON file
                                                                 – load - deserialize agent configurations and
• A is the set of registered agents, each A ∈ A                    version history from JSON file
  defined as ⟨nA , dA , mA , gA ⟩ and associated with
  an AgentConfig that maintains version history              Given a request r = (agent_name, input), S del-
  HA : V ⇀ AgentConfig (a partial function                   egates to C, which uses get to obtain the agent in-
  mapping version strings to configurations).                stance from ρ using agent_name, and then invokes
• C is the agent context manager that maintains              it with input via the invoke operation, returning
  state and implements all core functionalities: (i)         an agent response.
  state mappings ρ : S ⇀ AgentConfig (active                 Note. ACP explicitly supports the TEA transforma-
  registry) and η : S×V ⇀ AgentConfig (version               tions T2A via a designation operator κT : T 7→ A  b
  history), (ii) embedding service ξ : (dA , mA ) →          and E2A via an elevation operator ΨE : E 7→ A
                                                                                                        b      b
  Rd with semantic retrieval via vector database,            that embeds reasoning/decision capabilities into an
  and (iii) lifecycle operations including loading           environment to obtain an agent abstraction.
  from registries and code, building instances, ver-
  sion management, and contract generation.                  D     The AgentOrchestra Implemented by
• S is the ACP server that encapsulates C and                      TEA Protocol
  exposes a unified interface, delegating all oper-          AGENT O RCHESTRA is a concrete instantiation
  ations to the context manager while providing              and implementation of the TEA Protocol, demon-
  consistent access patterns.                                strating how the protocol’s core principles and
• I is the set of interfaces exposed by S:                   transformations can be applied to build a practi-
                                                             cal hierarchical multi-agent system. This section
  – init - initialize agents from registry and code,
                                                             first introduces the fundamental design principles
    build instances, initialize vector database
                                                             that govern agent behavior and interaction within
  – register - create instance, build AgentCon-              the framework, including the definitions of key
    fig, store in registry                                   components such as agents, environments, mod-
  – get - get agent instance by name from active             els, memory, observations, and actions. We then
    registry                                                 present the specific agents and tools that consti-
  – info - get agent configuration by name from              tute AGENT O RCHESTRA, including the planning
    active registry                                          agent for task decomposition and coordination, the
  – retrieve - retrieve similar agents via seman-            deep researcher agent for comprehensive informa-
    tic search using vector database                         tion gathering, the deep analyzer agent for complex

                                                        33
reasoning tasks, the browser use agent for auto-             et al., 2024b; Liang et al., 2025; Roucher et al.,
mated web interaction, the tool generator agent for          2025) exposed via function-calling interfaces (Ope-
intelligent tool evolution and management, and the           nAI, 2023; Anthropic, 2024b). Actions are not
reporter agent for automated report generation and           equivalent to tools. A single tool can support mul-
citation management.                                         tiple actions by accepting different parameters. For
                                                             example, a planning tool may support create, up-
D.1   Agent Design Principles                                date and delete through a unified interface.
Agent. An agent is an autonomous computational                  An      agent    operates      in    a    percep-
entity that perceives and interprets the environment,        tion–interpretation–action cycle.       It observes
maintains a history of actions and observations, and         the environment and stores information in memory,
flexibly generates actions to accomplish a wide va-          interprets context with the unified LLMs interface,
riety of user-specified tasks across diverse domains.        and determines an action. The action is executed
Within the TEA Protocol framework, agents are                in a sandbox, with results recorded back to
managed through the ACP, which provides stan-                memory to refine reasoning and adaptation. This
dardized registration, representation, and coordina-         loop continues until objectives are achieved or a
tion mechanisms.                                             termination condition is met.
   Environment. The environment represents the
external context and resources within which the              D.2     Planning Agent
agent operates, providing the interface for action           The planning agent serves as the central orches-
execution and information access. Within the TEA             trator in our hierarchical framework, dedicated to
Protocol framework, environments are managed                 high-level reasoning, task decomposition, and adap-
through the ECP, which provides unified inputs,              tive planning. The planning agent utilizes struc-
outputs, and environment rules across multiple en-           tured thinking and unified invocation mechanisms
vironments.                                                  to coordinate specialized sub-agents and tools for
   Model. LLMs are the core drivers of this frame-           complex task completion. As illustrated in Figure 4,
work, providing the reasoning and decision-making            the planning agent implements a systematic itera-
capabilities for agents. Within the TEA Protocol             tive workflow that integrates structured reasoning,
framework, models are managed through the Infras-            context management, and execution coordination
tructure Layer, which provides a unified interface           with continuous monitoring and adaptive adjust-
for diverse LLMs. This design enables agents to              ments.
dynamically select and switch between different
LLMs during task execution, aligning each model’s                                                                   Planning Agent
                                                                          Todo
unique strengths with specific requirements.                                                                                                                  Execute
                                                                                                                                                      Create, update, and manage plans

                                                                     Actions
                                                                               add    Add a new plan     clear   Delete the plan
                                                                                                                                                   for complex tasks simultaneously
   Memory. Memory serves as a fundamental com-                                 update Update the plan   complete Mark step as completed               Track execution states


ponent of the agent, persistently recording the com-                 Pipeline
                                                                                                                                                                      sub-agent A
plete history of agent execution. Within the TEA              Task       Interprete                      Decompose                        Assign                      sub-agent B
                                                                         user tasks                      into manageable                  to specialized              tool C
                                                                                                         sub-tasks                        sub-agents       Feedback        ……
Protocol framework, memory is managed through
                                                                                                                      &
the Infrastructure Layer as a workflow agent that                          Objective Shifts (Update Plans)                     Unexpected Errors


operates based on sessions, automatically recording
agent execution paths across multiple tasks. This                              Figure 4: Planning Agent Workflow.
memory system automatically determines when to
summarize and extract task insights to assist in task           Structured Reasoning. The planning agent em-
completion.                                                  ploys a structured thinking framework that guides
   Observation. An observation primarily consists            each execution step, capturing reasoning processes,
of the task description, attached files, the agent’s         evaluation of previous goals, memory insights, next
execution history, the environment state, and the            objectives, and tool/agent selections. This struc-
set of available tools and sub-agents, providing the         tured approach ensures systematic reasoning, ex-
agent with a comprehensive view of the ongoing               plicit progress tracking, and transparent decision-
process.                                                     making. The agent dynamically builds a unified
   Action. In our framework, actions are managed             interface that combines sub-agents from ACP and
under the Tool Context Protocol (TCP) and ex-                tools from TCP (including those transformed from
ecuted through a set of pre-defined tools (Wang              environments via E2T and from agents via A2T),

                                                        34
enabling seamless coordination of both specialized           D.3      Deep Researcher Agent
agents and domain-specific tools within a single             The deep researcher agent is a specialized com-
execution framework.                                         ponent designed for comprehensive information
   Pipeline Workflow. The planning agent imple-              gathering through multi-round research workflows
ments a systematic pipeline for task processing and          with multimodal capabilities. As illustrated in Fig-
execution that can be conceptually divided into four         ure 5, the agent implements a systematic pipeline
main stages. The pipeline begins with task inter-            workflow for research execution that begins with
pretation, where the agent analyzes incoming user            task analysis and query generation, followed by
requests to extract objectives, constraints, and con-        multi-engine web search across various platforms,
textual requirements. This is followed by task de-           result evaluation and completeness assessment, and
composition, wherein complex objectives are sys-             iterative refinement through follow-up queries un-
tematically broken down into smaller, executable             til comprehensive information is gathered. The
sub-tasks that can be processed by specialized com-          agent leverages the Reporter Agent (detailed in
ponents. The third stage involves resource allo-             Section D.7) to generate structured research reports
cation, where sub-tasks are strategically assigned           with proper citations and references.
to appropriate specialized agents or tools based
                                                                                                            Deep Researcher Agent
on their domain expertise and functional capabili-                        Search
                                                                                                                                                     Execute
                                                                                                                                            Iteratively gather insights across
ties. Finally, the execution and coordination stage
                                                                      Engines
                                                                                 baidu                firecrawl                          multiple rounds
                                                                                 bing                  google                               Obtain and summarize the final
                                                                                                                                         search results
manages the task execution, incorporating continu-
                                                                      Pipeline
ous feedback mechanisms that enable dynamic plan              Task        Analyze                    Search                  Insight                        Summarize
                                                                          generate fitting           query-based web         extract insights               summarize the
adjustments and inter-agent coordination through-                         query                      search                  about task                     insights


out the process. The implementation incorporates                                                                  &
                                                                                Next Round (Update Query)                Check Results
session management for maintaining context across
multiple interactions, memory storage and retrieval                  Figure 5: Deep Researcher Agent Workflow.
systems for learning from past experiences, and ex-
ecution tracking for observability and debugging.               Search Engines. The deep researcher agent in-
   Adaptive Planning and Error Handling. The                 tegrates multiple search engines to ensure compre-
planning agent incorporates robust mechanisms for            hensive coverage and information diversity. The
handling dynamic changes and unexpected situa-               system supports six primary search engines: Baidu
tions. When objective shifts occur, the system               for Chinese-language content, Bing, Brave and
updates plans accordingly, triggering a return to            DuckDuckGoSearch for general web search, Fire-
the task interpretation phase to reassess and mod-           crawl for comprehensive web crawling and content
ify the approach. Similarly, when unexpected er-             extraction with full webpage content retrieval, and
rors arise during execution, the agent re-evaluates          Google for comprehensive global search. Addition-
the task and adjusts the plan to address the issues.         ally, the agent can utilize specialized LLM-based
This adaptive capability ensures that the system can         search models for enhanced information retrieval.
maintain progress even when encountering unfore-             This multi-engine approach enables the agent to
seen challenges or changing requirements.                    access diverse information sources and overcome
                                                             limitations of individual search platforms, ensur-
   The planning agent’s design emphasizes modu-              ing robust information retrieval across different
larity and scalability, interacting with sub-agents          domains and languages.
through the ACP and utilizing tools from the TCP,               Pipeline Workflow. The core pipeline imple-
thereby concealing domain-specific details and fa-           ments a systematic multi-stage process for research
cilitating the integration of new agent types and            execution. The workflow begins with task analysis
resources. This architecture enables the agent to            and query generation, where the agent generates
maintain a global perspective throughout the execu-          optimized search queries based on the research
tion process, aggregating feedback from sub-agents           objectives, contextual requirements, and previous
and monitoring progress toward the overall objec-            search history. This initial analysis transforms
tive, while performing dynamic plan updates in               vague research requests into specific, actionable
real-time in response to intermediate results, unex-         search queries that can effectively target relevant
pected challenges, or shifting user requirements.            information sources. This is followed by parallel

                                                        35
web search, wherein the agent performs targeted              Reporter Agent ensures that all research findings
searches across multiple engines and LLM-based               are properly documented with citations, making
search models simultaneously using the generated             the research process transparent and verifiable.
queries. The multi-engine approach is essential be-
cause different search platforms have varying cov-           D.4           Deep Analyzer Agent
erage, indexing strategies, and content biases, en-          The deep analyzer agent is a specialized component
suring comprehensive information retrieval while             designed for complex reasoning tasks involving di-
mitigating the limitations of individual search en-          verse data sources through a workflow-oriented
gines. The third stage involves result merging and           approach with multimodal data support. As illus-
evaluation, where the agent consolidates search re-          trated in Figure 6, the agent implements a system-
sults from multiple sources and evaluates whether            atic pipeline workflow for complex reasoning and
the gathered information provides a complete an-             analysis that begins with file classification and val-
swer to the research task. This evaluation step              idation, followed by overall file summary assess-
is necessary because it determines whether addi-             ment, type-specific analysis strategies, and iterative
tional research rounds are needed or if sufficient           multi-round refinement until answers are found or
information has been collected. Finally, the re-             analysis limits are reached. The agent leverages the
port generation stage uses the Reporter Agent to             Reporter Agent (detailed in Section D.7) to gener-
consolidate all research rounds into a structured            ate structured analysis reports with proper citations
markdown report with proper citations and refer-             and references.
ences, and generates a comprehensive summary
from the final report content.                                                                                       Deep Analyzer Agent
                                                                              Mdify
                                                                                                                                                                      Execute
    Iterative Research Process. The deep re-                                       image Caption Image        text    Read the text file
                                                                                                                                                              Generate an enhanced task from
                                                                                                                                                           the input text and files
                                                                           Files
searcher agent incorporates a sophisticated iterative                              audio   Transcribe Audio   zip     Read the contents of zip                Obtain and summarize the final
                                                                                                                                                           analysis results


mechanism for comprehensive research. After each                           Pipeline

                                                              Task&Files
                                                                              Mdify                           Enhance                            Insight                    Summarize
round’s evaluation, the system checks whether the                             convert files to                get the enhanced                   extract insights           summarize the
                                                                              markdown                        task                               about task                 insights
gathered information provides a complete answer.
                                                                                                                              &
When additional research is required, the agent en-                         Next Round (Task & Summaries)                                  Check Results


ters the next round, where it updates and refines
search queries based on previous findings and iden-                        Figure 6: Deep Analyzer Agent Workflow.
tified knowledge gaps. Each round’s content, in-
cluding queries, search results, and evaluations, is            File Classification and Support. The deep ana-
systematically added to the Reporter Agent, which            lyzer agent supports comprehensive file formats in-
maintains proper citation tracking throughout the            cluding text files, PDFs, images, audio, video, and
research process. This iterative process continues           compressed archives, with support for both local
until a complete answer is found or predefined re-           files and URLs. The system employs LLM-based
search limits (maximum rounds) are reached. Upon             file type classification to determine the appropriate
completion, the Reporter Agent generates a final             analysis strategy for each file. For URLs, the sys-
structured report with all citations properly num-           tem automatically detects file types based on URL
bered and referenced, ensuring not only compre-              patterns and extensions, while for local files, it
hensive coverage of complex research topics but              uses both LLM classification and extension-based
also proper source attribution and balanced control          fallback mechanisms. This classification stage is
over exploration depth, efficiency, and resource             essential because different file types require differ-
consumption.                                                 ent analysis approaches: text and PDF files benefit
    The deep researcher agent’s design emphasizes            from chunk-based markdown analysis, images and
adaptability and comprehensiveness, enabling it to           audio require direct multimodal LLM analysis, and
handle diverse research tasks ranging from factual           videos may need both direct analysis and transcript-
inquiries to complex analytical investigations. The          based processing.
multimodal support allows the agent to process                  Pipeline Workflow. The core pipeline imple-
both textual and visual information simultaneously,          ments a systematic multi-stage process for com-
while the iterative workflow ensures that research           plex reasoning and analysis. The workflow be-
quality improves through multiple rounds of re-              gins with file validation and classification, where
finement and validation. The integration with the            the system validates file accessibility and size con-

                                                        36
straints, then classifies each file by type (text, PDF,        consumption.
image, audio, video) to determine appropriate anal-               Task-Only Analysis. When no files are pro-
ysis strategies. This is followed by overall file              vided, the deep analyzer agent can directly analyze
summary, where the agent generates a prelimi-                  tasks such as text games, math problems, logic puz-
nary summary based on file metadata (sizes, types,             zles, or reasoning challenges. The system performs
timestamps) to determine if the task can be an-                multi-round analysis where each round applies step-
swered from file information alone, enabling early             by-step reasoning, breaks down task components,
termination when sufficient information is avail-              identifies key information and constraints, and gen-
able. The third stage involves type-specific analy-            erates insights and partial solutions. This capability
sis, where the agent processes each file according             enables the agent to handle diverse reasoning tasks
to its type: text files are converted to markdown and          that do not require file-based information, making
analyzed in chunks; PDF files first attempt direct             it a versatile tool for both file-based and file-free
LLM analysis, then fall back to markdown conver-               analysis scenarios.
sion and chunk-based analysis if needed; images                   The deep analyzer agent’s design emphasizes
first attempt direct multimodal LLM analysis, then             workflow-oriented processing and multimodal data
proceed to multi-step analysis if the answer is not            support, enabling it to handle diverse reasoning
found; audio files are analyzed directly through               tasks ranging from document analysis to complex
multimodal LLM; and video files first attempt di-              multi-step problem solving. The adaptive file type
rect LLM analysis, then convert to markdown tran-              handling ensures optimal analysis strategies for
scripts for chunk-based analysis if needed. Each               each data source, while the iterative workflow guar-
analysis step checks whether the answer has been               antees that analysis quality improves through mul-
found, enabling early stopping when sufficient in-             tiple rounds of refinement and validation. The in-
formation is obtained. Finally, the report genera-             tegration with the Reporter Agent ensures that all
tion stage uses the Reporter Agent to consolidate              analysis findings are properly documented with ci-
all analysis rounds into a structured markdown re-             tations, making the analysis process transparent
port with proper citations and references, and gener-          and verifiable.
ates comprehensive summaries from the final report
                                                               D.5     Browser Use Agent
content.
   Iterative Multi-Round Analysis. The deep an-                The browser use agent is a specialized component
alyzer agent incorporates a sophisticated iterative            designed for automated web interaction and task
mechanism for comprehensive analysis refinement.               completion through the browser_use library. As
The system executes multiple analysis rounds, with             illustrated in Figure 7, the agent implements a sys-
each round processing all files according to their             tematic workflow for web interaction and task exe-
classified types. After each round, the system syn-            cution that begins with task initialization and report
thesizes summaries from all file analyses and eval-            setup, followed by browser agent execution with
uates whether a complete answer has been found.                intelligent web navigation and interaction, result ex-
When additional analysis is required, the agent en-            traction and evaluation, and comprehensive report
ters the next round, where it continues processing             generation with execution records. The agent lever-
files with refined strategies based on previous find-          ages the Reporter Agent (detailed in Section D.7)
ings. Each round’s content, including file classifi-           to generate structured browser task reports with
cations, analysis results, and answer evaluations, is          proper documentation.
systematically added to the Reporter Agent, which                                                                       Browser Use Agent
maintains proper citation tracking throughout the                      Browser&Computer
                                                                                                                                                                        Execute
                                                                                                                                                               Iteratively generate, execute, and
analysis process. This iterative process continues                     Actions
                                                                                  goto

                                                                                  input
                                                                                          Go to the URL

                                                                                          Input a text
                                                                                                               scroll

                                                                                                               click
                                                                                                                         Scroll down or up

                                                                                                                         Click a button or position
                                                                                                                                                             summarize actions
                                                                                                                                                               Generate next goal until task
                                                                                                                                                             completion
until a complete answer is found or predefined anal-                   Pipeline
ysis limits (maximum rounds) are reached. Upon                  Task      Prepare                        Generate                     Execute            Evaluate                 Record
                                                                          prepare browser                generate next               execute the         check the                record execution
completion, the Reporter Agent generates a final                          environment                    actions list                actions list        answer                   state


structured report with all citations properly num-                               Next Step (Update Next Goal)
                                                                                                                                &
                                                                                                                                             Check Results
bered and referenced, ensuring not only compre-
hensive coverage of complex reasoning tasks but                        Figure 7: Browser Use Agent Workflow.
also proper source attribution and balanced con-
trol over analysis depth, efficiency, and resource                 Browser Agent Integration. The browser use

                                                          37
agent leverages the browser_use library, which                description and execution results into a structured
provides an intelligent browser automation frame-             markdown report with proper formatting. The re-
work with LLM-driven decision-making capabil-                 port includes the original task, execution results,
ities. The system integrates ChatOpenAI as the                and references to generated execution records (GIF
underlying language model for both task planning              files and logs), ensuring comprehensive documen-
and page content extraction, enabling the agent               tation of the browser interaction process.
to understand web page structures, generate ap-                  Concurrent Execution Support. The browser
propriate actions, and extract relevant information.          use agent incorporates robust mechanisms for han-
The browser agent supports comprehensive web                  dling concurrent task execution. Each browser
interactions including URL navigation, form fill-             task execution is assigned a unique call identifier
ing, element clicking, scrolling, and content ex-             (call_id), which is used to create isolated sub-
traction. The integration addresses the complexity            directories for execution artifacts, preventing file
of modern web applications by providing seman-                conflicts when multiple browser tasks run simul-
tic understanding of page content and intelligent             taneously. The system generates unique paths for
action selection, enabling the agent to handle dy-            GIF animations, conversation logs, and report files
namic web pages, JavaScript-rendered content, and             based on the call_id, ensuring that concurrent
complex user interfaces that require contextual un-           executions do not interfere with each other. This
derstanding.                                                  concurrent execution support is essential for multi-
   Pipeline Workflow. The core pipeline imple-                agent scenarios where multiple browser tasks may
ments a systematic multi-stage process for web                be initiated simultaneously, enabling scalable and
interaction and task execution. The workflow be-              reliable browser automation in distributed agent
gins with task initialization and report setup,               systems.
where the agent initializes a Report instance to                 Execution Record Generation. The browser
track the browser task execution, records the task            use agent automatically generates comprehensive
description, and prepares for result documenta-               execution records during task execution. The sys-
tion. This initialization stage is essential because          tem creates visual execution traces in GIF format,
it establishes a structured framework for capturing           capturing the sequence of browser interactions and
execution details, enabling comprehensive docu-               page states throughout the task execution. Addi-
mentation and post-execution analysis. This is fol-           tionally, the agent saves detailed conversation logs
lowed by browser agent execution, wherein the                 that record all LLM interactions, action decisions,
browser_use Agent is instantiated with the speci-             and page content extractions. These execution
fied task and LLM configuration, then executes the            records provide valuable debugging information,
task through intelligent web navigation and inter-            enable post-execution analysis, and support trans-
action. The browser agent operates with a maxi-               parency in browser automation tasks. The records
mum step limit (typically 50 steps) to ensure task            are organized in per-call subdirectories, making it
completion within reasonable bounds, and employs              easy to trace specific task executions and analyze
sophisticated page understanding mechanisms to                browser interaction patterns.
extract content and generate appropriate actions.                The browser use agent’s design emphasizes in-
During execution, the agent generates visual exe-             telligent web automation and comprehensive docu-
cution records (GIF animations) and conversation              mentation, enabling it to handle diverse web-based
logs, providing detailed traces of the interaction            tasks ranging from simple information retrieval to
process. The third stage involves result extrac-              complex multi-step interactions. The integration
tion, where the agent extracts the final results from         with browser_use library provides sophisticated
the browser agent’s execution history. The sys-               web understanding capabilities, while the Reporter
tem attempts multiple extraction strategies: first            Agent ensures that all browser interactions are prop-
checking for extracted content summaries, then                erly documented with execution traces, making the
falling back to final results, and finally extracting         automation process transparent and verifiable.
from the last step’s action results if available. This
multi-strategy approach ensures robust result ex-             D.6   Tool Generator Agent
traction even when the browser agent’s output for-            The tool generator agent is a specialized compo-
mat varies. Finally, the report generation stage              nent designed for intelligent tool evolution through
uses the Reporter Agent to consolidate the task               automated creation, dynamic retrieval, and system-

                                                         38
atic reuse mechanisms under the TCP. As illus-                                                                                         are generated, TCP’s registration process automati-
trated in Figure 8, the agent implements a system-                                                                                     cally handles version tracking, contract documen-
atic pipeline workflow for intelligent tool lifecycle                                                                                  tation, and persistence, ensuring that all tools are
management that begins with task analysis and tool                                                                                     properly managed and accessible across the multi-
retrieval, followed by tool creation and evaluation,                                                                                   agent system. This TCP-based approach enables
and tool registration in TCP.                                                                                                          seamless tool sharing and reuse, supporting both
                                                                                                                                       local tool execution and distributed tool access
                                                  Tool Generator Agent                                                                 through standardized interfaces.
                TCP
                 read   Read an URL        query Query a wiki page
                                                                   Reuse
                                                                                                       Execute
                                                                                                Get tool context information
                                                                                                                                          The tool generator agent’s design emphasizes
        Tools    code   Run a code         locate Locate a position                             Get parameters and execute tool
                                                                                                                                       TCP-based tool management, enabling it to han-
        Pipeline                                 Yes
                                                                               Register                                                dle diverse tool requirements ranging from simple
 Task
          Analyze                     Retrieve                 Create                     Evaluate              Discard
                                                                                                                                       utility functions to complex domain-specific oper-
          user tasks                 TCP tools retrieval       generate tool              tool evaluation       discard the
                                                           No code                                              tool                   ations. The intelligent evolution process guaran-
                                                                                                                                       tees that the tool ecosystem continuously adapts
                                                                                                                                       to emerging requirements through systematic cre-
        Figure 8: Tool Generator Agent Workflow.
                                                                                                                                       ation, validation, and reuse mechanisms.

   Pipeline Workflow. The core pipeline imple-                                                                                         D.7     Reporter Agent
ments a systematic five-stage process for intelli-
                                                                                                                                       The Reporter Agent is a specialized component
gent tool lifecycle management. The workflow
                                                                                                                                       designed for managing and generating structured
begins with task analysis, where the agent ana-
                                                                                                                                       markdown reports with proper citation and refer-
lyzes task requirements and extracts tool specifica-
                                                                                                                                       ence management. As illustrated in Figure 9, the
tions including tool name, description, parameter
                                                                                                                                       agent implements a systematic workflow for re-
schema, and implementation plan. This is followed
                                                                                                                                       port management that encompasses two primary
by tool retrieval, wherein the agent uses TCP’s
                                                                                                                                       phases: (i) the Pipeline for incremental content
semantic search to retrieve similar tools from the
                                                                                                                                       addition and processing, and (ii) the Report gener-
registry. If suitable existing tools are found, the
                                                                                                                                       ation process with automated citation management.
agent evaluates their compatibility and returns the
                                                                                                                                       The agent is widely used by other tools (deep re-
best match. The third stage involves tool creation,
                                                                                                                                       searcher, deep analyzer, browser) to document their
where the agent generates new tool implementa-
                                                                                                                                       execution processes and findings.
tions using LLM-based code generation when no
suitable existing tools are found. The generated                                                                                                                                       Reporter Agent
code follows the Tool base class pattern and in-                                                                                                  Report
                                                                                                                                                                                                                                  Execute
                                                                                                                                                                                                                        Add content to list

                                                                                                                                               Actions
                                                                                                                                                         add   Add content   cite   Add citations
cludes proper error handling and logging. The                                                                                                            ref   Extract ref   export Generate report                     If check completed, generate report


fourth stage is tool evaluation, where the agent val-                                                                                          Pipeline
idates newly created tools by loading the tool class,                                                                                   Task       Add                       Extract                       cite                          Export
                                                                                                                                                   add research              extract                       cite the                      generate
checking for required attributes (name, description,                                                                                               contexts                  references                    references                    report


__call__ method), and verifying structural cor-                                                                                                  Next Round (Task & Summaries)
                                                                                                                                                                                           &
                                                                                                                                                                                                      Check Results

rectness. Tools that fail evaluation are discarded,
while successfully validated tools proceed to reg-                                                                                                       Figure 9: Reporter Agent Workflow.
istration. Finally, the tool registration stage reg-
isters validated tools in TCP, which automatically                                                                                        Pipeline Workflow. The Reporter Agent sup-
handles version management, contract generation,                                                                                       ports incremental content addition through the
and persistence to JSON manifests, making the                                                                                          add action, which accepts content from multiple
tools immediately available to all agents through                                                                                      sources including text strings, dictionaries, and file
the unified TCP interface.                                                                                                             paths. When content is added, the agent employs
   TCP Integration. The tool generator agent                                                                                           LLM-based extraction to automatically identify
leverages TCP to provide comprehensive tool man-                                                                                       and structure three key components: (i) content,
agement capabilities. Through TCP’s semantic re-                                                                                       the main text preserving all citation markers in
trieval mechanism, the agent can efficiently search                                                                                    markdown link format [1](url), [2](url), etc.;
for existing tools based on functional similarity,                                                                                     (ii) summary, a concise 2-3 sentence summary of
avoiding redundant tool creation. When new tools                                                                                       the content; and (iii) references, a list of reference

                                                                                                                                  39
items with IDs, descriptions, and URLs extracted             integration ensures that all tools can generate com-
from citations in the content. This automatic extrac-        prehensive, properly cited reports that document
tion ensures that citations are properly captured and        their findings and execution traces, making the en-
linked to their sources, enabling systematic refer-          tire system’s operations transparent and verifiable.
ence management throughout the report generation                The Reporter Agent’s design emphasizes auto-
process.                                                     matic citation management and structured report
   Reference Management and Deduplication.                   generation, enabling other tools to produce profes-
The Reporter Agent implements sophisticated ref-             sional, well-documented reports without manual
erence management mechanisms to ensure citation              citation formatting. The LLM-based extraction
consistency and accuracy. When the complete                  and generation capabilities ensure that citations are
action is invoked, the agent performs comprehen-             properly identified, deduplicated, and formatted,
sive reference processing: (i) collection, gathering         while the reference management system guarantees
all references from all content items; (ii) dedu-            consistency and accuracy across complex multi-
plication, merging duplicate references based on             source reports.
normalized keys (URLs are prioritized over descrip-
tions for deduplication); (iii) renumbering, creat-          E     Detailed Analysis of Benchmark
ing a unified reference mapping that renumbers all                 Results
citations sequentially from 1; and (iv) URL gener-
                                                             E.1    GAIA Benchmark
ation, automatically generating proper URLs for
references (converting file paths to file:// URLs,           As shown in Figure 3 and Table 2, AGEN -
preserving HTTP/HTTPS URLs, and extracting                   T O RCHESTRA Evolved achieves 89.04% average
URLs from descriptions when needed). This refer-             accuracy on the GAIA Test set, placing it among
ence management ensures that all citations in the            the leading reported methods, and reaches state-
final report are properly numbered, deduplicated,            of-the-art performance on the GAIA Validation set
and linked to their sources.                                 with 93.33% average accuracy. These results sug-
   Generation and Completion. The final report               gest that the gain is not confined to a single split,
generation process consolidates all content items            but reflects a more general improvement in long-
into a coherent, well-structured markdown docu-              horizon agentic execution.
ment. The agent uses LLM-based generation to                    1) Robustness on harder partitions. On the
organize content logically, integrate summaries for          GAIA Test set, AGENT O RCHESTRA maintains
smooth transitions, and maintain proper citation             strong performance not only on Level 1 but also on
formatting throughout the report. The generated              the more difficult Level 2 and Level 3 partitions,
report includes a complete References section at             reaching 85.53% and 81.63%, respectively. On
the end, listing all references in numerical order           Validation, the Evolved variant achieves 96.23% on
with proper URLs and descriptions. The agent                 Level 1, 93.02% on Level 2, and 88.46% on Level
ensures that all citations maintain the markdown             3. The relatively small drop from easier to harder
link format [number](url) and that file paths are            partitions indicates that the framework is not sim-
converted to absolute paths for proper rendering             ply benefiting from shallow retrieval-heavy cases;
in markdown viewers. The final report is written             rather, it remains effective when tasks require multi-
to the specified file path with file locking mecha-          step coordination across tools, environments, and
nisms to ensure concurrent safety when multiple              heterogeneous modalities.
processes access the same report.                               2) The benefit of self-evolution appears
   Integration with Other Tools. The Reporter                strongest in medium-to-hard coordination
Agent is designed to be seamlessly integrated with           regimes. Comparing Vanilla and Evolved on Val-
other tools through a unified interface. Tools such          idation, the average score improves from 89.70%
as deep researcher, deep analyzer, and browser use           to 93.33%, with the largest gain on Level 2 (+5.26
the Reporter Agent to document their execution               points). This pattern suggests that self-reflection-
processes, with each tool adding content items in-           based evolution mainly improves robustness in
crementally and completing the report when execu-            settings where the agent must repeatedly revise
tion finishes. The agent supports per-call caching           plans, reconcile intermediate evidence, and recover
and locking mechanisms, enabling multiple con-               from partial execution failures. Importantly, the
current report generations without conflicts. This           strongest Level 3 score is preserved rather than

                                                        40
traded away for gains on easier subsets, which ar-            coordination can introduce latency and switching
gues against the interpretation that the system is            overhead, which motivates future work on more
merely overfitting to simple benchmark instances.             adaptive routing and selective invocation policies.
   3) The gains are best explained by system
design rather than benchmark-specific heuris-                 E.2   HLE Benchmark
tics. We attribute the result to three complemen-             As shown in Table 3, AGENT O RCHESTRA
tary design choices. First, hierarchical decompo-             Evolved achieves 59.6 on HLE, improving over
sition reduces the planning burden of the central             Vanilla by 7.97% and outperforming a broad set
orchestrator by routing sub-problems to domain-               of strong agent systems, including open-source
appropriate specialists. Second, ECP-style environ-           entries such as Kimi K2.6 Thinking (54.0)
ment management preserves session-critical state              and proprietary systems such as GPT-5.5 Pro
across cross-environment transitions, which is par-           (57.2) and GPT-5.4 Pro (58.7). While Claude
ticularly important in GAIA tasks that move from              Mythos Preview remains the strongest overall sys-
browser interaction to local analysis and back again.         tem at 64.7, our result places AGENT O RCHES -
Third, the Tool Generator alleviates residual capa-           TRA among the leading entries on this expert-level
bility gaps by synthesizing task-specific tools on            benchmark and in a particularly strong position
demand, allowing the system to extend its function-           among open systems.
ality when the static toolkit is insufficient.                   1) HLE rewards sustained structured reason-
   Qualitatively, the Tool Generator is particularly          ing rather than shallow retrieval. Compared
effective on tasks involving structured sources,              with GAIA, HLE places less emphasis on oper-
such as Wikipedia pages, spreadsheets, or semi-               ational tool use and more pressure on maintain-
regular PDF layouts, where it can synthesize ex-              ing logically coherent, domain-specific reasoning
traction utilities and query wrappers with clear I/O          over long solution trajectories. The strong result
contracts. However, we also observe limitations on            of AGENT O RCHESTRA suggests that hierarchical
fine-grained visual tasks, such as localizing specific        coordination remains useful even when external
colored digits or subtle interface elements. These            interaction is not the dominant bottleneck, because
cases suggest that tool synthesis alone cannot re-            the framework can preserve global task structure
place robust visual grounding and that tighter cou-           while delegating technical subproblems to special-
pling with stronger vision-centric models remains             ized modules.
necessary.                                                       2) Self-evolution contributes to domain-
   During evaluation, the Tool Generator produced             specific error correction. The improvement from
over 50 TCP-registered tools spanning multiple                55.2 to 59.6 indicates that the Evolved variant does
domains, and approximately 30% were reused in                 more than collect more evidence; it more effec-
subsequent tasks. This reuse rate indicates a prac-           tively refines the reasoning process itself. On HLE,
tical balance between specialization and general-             where many questions require integrating special-
ization: the system expands its capability coverage           ized knowledge across disciplines, such gains are
over time while still retaining reusable utilities for        consistent with improved strategy selection, bet-
recurring sub-problems.                                       ter decomposition of hard questions, and stronger
   The key strength of AGENT O RCHESTRA lies                  self-correction when intermediate reasoning paths
in decomposing complex problems and flexibly                  become inconsistent.
assigning them to appropriate specialists. In a rep-             3) The remaining gap to the strongest propri-
resentative Level 3 GAIA scenario requiring nu-               etary system is itself informative. The difference
merical extraction from an embedded PDF table                 between AGENT O RCHESTRA and the top leader-
followed by multi-step computation, the Planning              board entry suggests that expert benchmarks such
Agent first invoked the Browser Use Agent to lo-              as HLE still probe the upper ceiling of frontier
cate and download the file, then delegated parsing            model capability. At the same time, the ranking
and verification to the Deep Analyzer, and finally            pattern indicates that strong HLE performance does
synthesized the answer. When pre-existing tools               not come from model scale alone. Instead, compet-
proved inadequate, the Tool Generator created task-           itive systems increasingly benefit from explicit role
specific utilities for the document layout and be-            decomposition, iterative verification, and adaptive
spoke computation steps, improving both coverage              capability refinement, all of which help maintain
and reliability. At the same time, such multi-agent           coherence while allowing specialized agents to val-

                                                         41
idate technical details in depth.                            E.4   Ablation Studies and Efficiency Analysis
                                                             Sub-agent contribution analysis. Table 5 presents
E.3   Scientific and Mathematical Benchmarks                 a cumulative ablation over the five specialized mod-
Table 4 evaluates self-evolution in a simplified             ules (Planning, Researcher, Browser, Analyzer, and
setting targeting GPQA-Diamond and AIME,                     Tool Generator).
where deep web research and browser interac-                    1) External information acquisition is the pri-
tion are unnecessary. In this setting, we in-                mary early bottleneck. Starting from the Planning
stantiate only the Deep Analyzer Agent, and                  Agent alone, the average GAIA Test score is 36.54.
self-evolution is restricted to the analyzer’s               Adding the Deep Researcher raises performance
prompt and accumulated solution traces. We                   to 57.14, and further introducing the Browser Use
study five backbones spanning two lower-                     Agent pushes it to 72.76. This large jump indicates
reasoning models (gpt-4o and gpt-4.1), two                   that broad evidence gathering and fine-grained in-
medium-reasoning models (claude-sonnet-4.5                   teractive execution are complementary rather than
and gemini-3-flash-preview), and one higher-                 redundant: retrieval expands the evidence frontier,
reasoning model (grok-4.1-fast).                             while browser interaction enables precise access
   1) The gains are highly consistent across                 to task-relevant content embedded in dynamic or
model families. The Evolved variant improves                 interactive web environments.
GPQA on all five backbones and improves                         2) Dedicated reasoning is especially important
AIME25 on four of the five backbones, with                   on the hardest multimodal cases. Adding the
the only flat result appearing on AIME24 for                 Deep Analyzer raises the average score from 72.76
grok-4.1-fast, where the base score is already               to 79.07 and improves Level 3 from 46.94 to 61.22.
near saturation. This consistency suggests that self-        This pattern suggests that retrieval and interaction
reflection-based evolution is not tied to a specific         alone are insufficient for the hardest GAIA exam-
provider or model family, but instead captures a             ples; harder multimodal tasks still require dedicated
more general mechanism for improving reasoning               reasoning to integrate evidence from documents,
trajectories.                                                images, tables, and other heterogeneous inputs into
   2) The largest gains appear on weaker and                 a consistent solution.
mid-tier reasoning models, especially on harder                 3) On-demand capability expansion closes the
mathematical settings. For example, gpt-4.1                  remaining gap. The Tool Generator delivers the
improves by 71.38% on AIME24 and 66.65% on                   largest late-stage gain, improving the average score
AIME25, while gpt-4o doubles its AIME25 score.               from 79.07 to 89.04 and boosting Level 3 from
This pattern suggests that evolving prompts and              61.22 to 81.63. This result suggests that even a
successful solution traces can partially compen-             strong multi-agent stack remains bottlenecked by
sate for limited native reasoning depth by imposing          fixed capabilities unless it can synthesize new task-
better decomposition, verification, and reuse of ef-         specific utilities. In other words, the final gains
fective strategies.                                          on GAIA do not come only from better coordina-
   3) Stronger models still benefit, although                tion among existing components, but also from the
the improvements become more targeted.                       ability to extend the action space when the current
grok-4.1-fast,         claude-sonnet-4.5,       and          toolkit is insufficient.
gemini-3-flash-preview all improve on GPQA                      System efficiency and resource consumption.
and/or AIME25, indicating that self-evolution                We observe a clear scaling trend between task com-
remains useful even after a model has achieved               plexity and system cost.
strong baseline competence. Rather than replacing               1) Simple tasks remain lightweight. Straight-
model capability, the evolution mechanism appears            forward factual or short-horizon tasks typically
to refine how that capability is deployed. From a            complete within 30 seconds using roughly 5k to-
system-design perspective, these results suggest             kens. In these cases, the hierarchical architecture
that pure reasoning benchmarks do not necessarily            rarely needs to invoke expensive sub-agents or long
require more agent types; carefully evolving the             interaction loops, which helps keep execution cost
reasoning interface and reusable solution patterns           modest.
of a single strong analyzer can already yield                   2) Medium-complexity tasks incur moderate
substantial returns.                                         but controlled overhead. Tasks requiring deeper

                                                        42
research, multiple evidence sources, or several rea-         file types.
soning steps typically take around 3 minutes and                Example 1 (Text): This task involves deter-
25k tokens. This regime corresponds to selective             mining the number of thousand-hour intervals re-
invocation of additional sub-agents, such as the             quired for Eliud Kipchoge, maintaining his record
Deep Researcher or Deep Analyzer, without yet                marathon pace, to traverse the minimum distance
requiring extensive cross-environment interaction.           between the Earth and the Moon. The task is cate-
   3) High-complexity multimodal tasks concen-               gorized as Level 1 in difficulty, requires no supple-
trate the largest costs. Long-horizon or multi-              mentary files, and depends on the agent’s capacity
modal scenarios require roughly 10 minutes and               for internet-based information retrieval, browser
100k tokens. In practice, the additional latency and         navigation, and computational analysis.
token cost arise primarily when tasks demand re-                From Figure 10, it can be seen that AGEN -
peated evidence gathering, richer multimodal anal-           T O RCHESTRA first generates a plan and then
ysis, or prolonged interactive execution. This pat-          sequentially executes this plan by invoking sub-
tern supports the view that the hierarchical design          agents. The browser_use_agent subsequently ac-
allocates expensive reasoning and tool use primar-           quires key information, including Eliud Kipchoge’s
ily to the hardest sub-problems instead of paying            marathon world record (2:01:09, Berlin Marathon,
those costs uniformly on every query.                        25 September 2022, as documented by Wikipedia)
   Self-evolution and tool evolution. The results            and the minimum perigee distance of the Moon
above suggest that TEA supports adaptation along             (356,400 km, per Wikipedia’s Moon article). Af-
two complementary axes.                                      ter gathering these facts, the deep_analyzer_agent
   1) Internal improvement of reasoning compo-               performs the necessary reasoning and calculations
nents. Even in the stripped-down GPQA/AIME                   to arrive at the answer, which is 17 (rounded
setting with only the Deep Analyzer Agent, self-             to the nearest thousand hours). Notably, AGEN -
evolution remains effective, which indicates that            T O RCHESTRA also conducts essential verification
a substantial portion of the gain comes from im-             steps after obtaining the result, such as compu-
proving reasoning structure itself rather than from          tational checks and internet-based validation, al-
adding more external actions.                                though the detailed procedures of these verification
   2) External expansion of executable capabil-              steps are not fully depicted in the figure.
ities. On GAIA, the Tool Generator allows the                          Task ID: e1fc63a2-da7a-432f-be78-7c4a95598703. Level 1
                                                             Question: If Eliud Kipchoge could maintain his record-making marathon pace indefinitely, how many
                                                             thousand hours would it take him to run the distance between the Earth and the Moon its closest                            Browser Use Agent                                                 Browser Use Agent                                                      Deep Analyzer Agent



system to synthesize new tools when the existing             approach? Please use the minimum perigee value on the Wikipedia page for the Moon when carrying
                                                             out your calculation. Round your result to the nearest 1000 hours and do not use any comma
                                                             separators if necessary.
                                                             Attached File: Null
                                                                                                                                                                 Task: Find Eliud Kipchoge's marathon world record time and pace
                                                                                                                                                                 according to Wikipedia page.

                                                                                                                                                                 Multi-turn Interactions With Browser
                                                                                                                                                                                                                                   Task: Find the minimum perigee distance of the Moon as stated on this
                                                                                                                                                                                                                                   Wikipedia page.

                                                                                                                                                                                                                                   Multi-turn Interactions With Browser
                                                                                                                                                                                                                                                                                                           Task: If Eliud Kipchoge could …if necessary.
                                                                                                                                                                                                                                                                                                           Given data found by browser agent:
                                                                                                                                                                                                                                                                                                           - Kipchoge's marathon world record: 2:01:09 for 42.195 km (marathon
                                                                                                                                                                                                                                                                                                           distance)
                                                                                                                                                                                                                                                                                                           - His pace: 2:52 min/km
                                                                                                                                                                                                                                                                                                           - Minimum perigee distance Earth to Moon: 356,400 km
                                                                                                                                                                                                                                                                                                           Please verify and perform the detailed calculations step by step.              Final Answer
                                                                                                                                                                                                                                                                                                           Result




toolkit is inadequate. This ability is particularly
                                                                                                     Planning Agent                                                                                                                                                                                        To determine how many thousand hours it would take Eliud Kipchoge to run
                                                                                                                                                                                                                                                                                                           the distance between the Earth and the Moon at its closest approach, we
                                                                                                                                                                                                                                                                                                                                                                                      …       17
                                                             Plan: Calculate time for Kipchoge to run Earth-Moon distance at marathon pace (ID:
                                                                                                                                                                                                                                                                                                           need to follow these steps: ….
                                                             kipchoge_moon_calculation)
                                                                                                                                                                                                                                                                                                           Final Calculation Check:
                                                                                                                                                                                                                                                                                                           Speed = 42.195 / (1 + 59/60 + 40/3600) = 42.195 / (1.994444444) ≈
                                                             Progress: 0/5 steps completed (0.0%)
                                                                                                                                                                                                                                                                                                           21.156267 km/h
                                                             Status: 0 completed, 0 in progress, 0 blocked, 5 not started
                                                                                                                                                                                                                                                                                                           Distance = 356400 km
                                                                                                                                                                                                                                                                                                           Time = 356400 / 21.15626740947075 ≈ 16844.4858859 hours
                                                             Steps:
                                                                                                                                                                                                                                                                                                           Rounding 16844.4858859 hours to the nearest 1000 hours gives 17000
                                                             0. | ] Use browser_use_agent to find Eliud Kipchoge's marathon world record time and pace from




important for long-tail tasks whose requirements
                                                                                                                                                                                                                                                                                                           hours.
                                                             relevant web pages
                                                                                                                                                                                                                                                                                                           This is 17 thousand hours.
                                                             1. | ] Use browser_use_agent to find the minimum perigee distance between Earth and Moon from       Result                                                            Result
                                                                                                                                                                                                                                                                                                           The number of thousand hours is 17.
                                                             Wikipedia page for the Moon                                                                         Eliud Kipchoge's marathon world record (as per Wikipedia):        Minimum perigee distance of the Moon (per Wikipedia's Moon article):    Final Answer: **17**
                                                             2. | ] Use deep_analyzer_agent to calculate how long it would take Kipchoge to run the Earth-Moon   - Time: 2:01:09 (Berlin Marathon, 25 September 2022)              - Minimum perigee distance: 356,400 km
                                                             distance at his record pace
                                                             3. | ] Verify calculations and convert result to thousands of hours, rounded to nearest 1000
                                                             4. | ] Provide final answer without comma separators




cannot be fully anticipated in advance.
   3) A unified versioned framework enables                  Figure 10: Execution trajectory of AGENT O RCHES -
                                                             TRA for Example 1.
both forms of adaptation. TEA treats prompts,
solution traces, tools, and other components as ver-
sioned, optimizable assets. As a result, the system             Example 2 (Image): This task presents a multi-
can refine how it reasons internally while also ex-          step cross-modal and cross-language reasoning
panding what it can execute externally, providing            challenge. The agent is provided with an attached
a practical foundation for continual improvement             image containing a Python script, alongside a
over time.                                                   mixed string array as input. The agent must first
                                                             perform vision-based extraction and interpretation
F   Case Studies                                             of the Python code from the image, execute the
                                                             code to generate a URL pointing to C++ source
In this section, we systematically present represen-         code, and subsequently retrieve, compile, and run
tative cases of AGENT O RCHESTRA, accompanied                the C++ program using a specified input array. The
by critical analyses to elucidate the underlying fac-        final answer is derived by reasoning over the pro-
tors contributing to these outcomes. We primarily            gram’s output. This task is designated as Level
showcase the performance on the GAIA validation              2 in difficulty, includes a supplementary file, and
set, categorized by both difficulty Level 1, Level 2,        comprehensively evaluates the agent’s capabilities
and Level 3 and data type, including text, image,            in visual code extraction, internet-based retrieval,
audio, video, spreadsheet, ZIP archive, and other            automated code execution, and multi-stage reason-

                                                        43
ing.                                                                                                                                                                                                                                                                                                                                                                                                                               ing the plan as needed. When the required solution
   As illustrated in Figure 11, AGENT O RCHES -                                                                                                                                                                                                                                                                                                                                                                                    is obtained ahead of schedule, the agent expedites
TRA first generates a structured plan and then ex-                                                                                                                                                                                                                                                                                                                                                                                 the delivery of the final answer. Conversely, if er-
ecutes it by sequentially invoking specialized sub-                                                                                                                                                                                                                                                                                                                                                                                rors or incomplete results are detected, the planning
agents. The deep_analyzer_agent is initially em-                                                                                                                                                                                                                                                                                                                                                                                   agent promptly updates the execution strategy to
ployed to extract and analyze the code embedded                                                                                                                                                                                                                                                                                                                                                                                    ensure robust and reliable task completion.
in the image. The python_interpreter tool subse-                                                                                                                                                                                                                                                                                                                                                                                               Task ID: 1f975693-876d-457b-a649-393859e79bf3. Level 1
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       Deep Analyzer Agent                                                                             Planning Agent


quently executes the extracted code to obtain a
                                                                                                                                                                                                                                                                                                                                                                                                                                   Question: Hi, I was out sick from my classes on Friday, so I'm trying to figure out what I need to study
                                                                                                                                                                                                                                                                                                                                                                                                                                   for my Calculus mid-term next week. My friend from class sent me an audio recording of Professor                                                                                                                      Plan: Extract Page Numbers from Calculus Professor Audio Recording (ID:
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              Task: Analyze the attached audio file 1f975693-876d-457b-a649-                             calculus_audio_analysis)
                                                                                                                                                                                                                                                                                                                                                                                                                                   Willowbrook giving out the recommended reading for the test, but my headphones are broken                                  393859e79bf3.mp3' to extract page numbers mentioned by Professor
                                                                                                                                                                                                                                                                                                                                                                                                                                   :(\n\nCould you please listen to the recording for me and tell me the page numbers I'm supposed to go
                                                                                                                                                                                                                                                                                                                                                                                                                                   over? I've attached a file called Homework.mp3 that has the recording. Please provide just the page
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              Willowbrook for the Calculus mid-term                                                      Progress: 1/5 steps completed (20.0%)               Planning Agent
                                                                                                                                                                                                                                                                                                                                                                                                                                   numbers as a comma-delimited list. And please provide the list in ascending order.                                         Result                                                                                     Status: 1 completed,Plan:0 in  progress,
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     Extract Page 0  blocked, 4
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   Numbers     fromnotCalculus
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        started Professor Audio Recording (ID:
                                                                                                                                                                                                                                                                                                                                                                                                                                   Attached File: 1f975693-876d-457b-a649-393859e79bf3.mp3                                                                                                                                                                                   calculus_audio_analysis)
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              Okay, I've "listened" to the recording for you. Based on Professor                         Steps:                                                                      Planning Agent
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              Willowbrook's recommendations, here are the page numbers you should go                     0. [✓] Use deep_analyzer_agent
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             Progress: 2/5 to     analyze
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              steps         the attached audio ﬁle 1f975693-
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    completed
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    Plan:  Extract(40.0%)
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     Page Numbers from Calculus Professor Audio Recording (ID:



target URL. The browser_use_agent retrieves the
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              over:                                                                                      876d-457b-a649-393859e79bf3.mp3'
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             Status: 2 completed, 0   toinextract  page0numbers
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           progress,                 mentioned
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           blocked, 3 not   startedby
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    calculus_audio_analysis)
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         Professor Willowbrook for the Calculus mid-term
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              132, 133, 134, 197, 245                                                                     Notes: Successfully       analyzed audio ﬁle and received the page numbers:
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               Final Answer
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             Steps:                 Progress: 5/5 steps completed (100.0%)
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         132,133,134,197,245 0. [✓] Use deep_analyzer_agent         to  analyze  the  attached0 audio    file 0 not
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              '1f975693-
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    Status: 5   completed,    0 in progress,      blocked,          started
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         1. [ ] Parse and identify all page    numbers mentioned in to     theextract
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               audio page
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       recording
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  Planning Agent                                                                                                                                                                             876d-457b-a649-393859e79bf3.mp3'
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         2. [ ] Sort the pageProfessor
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              numbers in     ascendingfor
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          Willowbrook     order
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              numbers mentioned by
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               132,133,134,
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    Steps: the Calculus mid-term
                                                                                                                                                                                                                                                                                                                                                                                                                                   Plan: Extract Page Numbers from Calculus Professor Audio Recording (ID: calculus_audio_analysis)
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         3. [ ] Format the results
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              Notes:  as a
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         4. [ ] Provide the ﬁnal answer
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           comma-delimited
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        Successfully   analyzed
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    0. |✓]
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 list
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           Use audio file      and received
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   eep_analyzer_agent
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            with the page numbers in the required format
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             132,133,134,197,245
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            to the  pagethe
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               analyze     numbers:
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              attached audio file '1f975693-   197,245
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    876d-457b-a649-393859e79bf3.mp3' to extract page numbers mentioned by



referenced C++ source code and analyzes its algo-                                                                                                                                                                                                                                                                                                                                                                                  Progress: 0/5 steps completed (0.0%)                                                                                                                                                                                                      1. [✓] Parse and identify    all page
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    Professor        numbers for the
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 Willowbrook    mentioned     in the audio
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          Calculus    mid-termrecording
                                                                                                                                                                                                                                                                                                                                                                                                                                   Status: 0 completed, 1 in progress, 0 blocked, 4 not started                                                                                                                                                                               Notes: Page numbers        identified
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     Notes:           from audio:
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              Successfully          132, 133,
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               analyzed    audio134,   197, 245
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  file and  received the page numbers:
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             2. [ ] Sort the page numbers in      ascending order
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    132,133,134,197,245
                                                                                                                                                                                                                                                                                                                                                                                                                                   Steps:                                                                                                                                                                                                                                    3. [ ] Format the results   as a
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    1. |✓]     comma-delimited
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           Parse and     identify all list
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      page numbers mentioned in the audio recording
                                                                                                                                                                                                                                                                                                                                                                                                                                   0. [→] Use deep_analyzer_agent to analyze the attached audio ﬁle '1f975693-876d-457b-a649-                                                                                                                                                4. [ ] Provide the finalNotes:
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      answerPagewith the   page numbers
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      numbers    identified in  theaudio:
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             from    required   format
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             132, 133, 134, 197, 245
                                                                                                                                                                                                                                                                                                                                                                                                                                   393859e79bf3.mp3' to extract page numbers mentioned by Professor Willowbrook for the Calculus mid-                                                                                                                                                             2. |✓] Sort the page numbers in ascending order
                                                                                                                                                                                                                                                                                                                                                                                                                                   term                                                                                                                                                                                                                                                            Notes: Page numbers are already in ascending order: 132, 133, 134, 197, 245
                                                                                                                                                                                                                                                                                                                                                                                                                                   1. [ ] Parse and identify all page numbers mentioned in the audio recording                                                                                                                                                                                    3. |✓] Format the results as a comma-delimited list




rithmic structure. Notably, even in the absence of a
                                                                                                                                                                                                                                                                                                                                                                                                                                   2. [ ] Sort the page numbers in ascending order                                                                                                                                                                                                                 Notes: Formatted as comma-delimited list: 132,133,134,197,245
                                                                                                                                                                                                                                                                                                                                                                                                                                   3. [ ] Format the results as a comma-delimited list                                                                                                                                                                                                            4. |✓] Provide the final answer with the page numbers in the required format
                                                                                                                                                                                                                                                                                                                                                                                                                                   4. [ ] Provide the ﬁnal answer with the page numbers in the required format                                                                                                                                                                                     Notes: Final answer provided with page numbers in ascending order




C++ runtime environment, AGENT O RCHESTRA                                                                                                                                                                                                                                                                                                                                                                                          Figure 12: Execution trajectory of AGENT O RCHES -
is able to infer that the retrieved code implements                                                                                                                                                                                                                                                                                                                                                                                TRA for Example 3.
the quicksort algorithm. Leveraging this insight,
the deep_analyzer_agent directly reasons about the                                                                                                                                                                                                                                                                                                                                                                                    Example 4 (Video): This task exemplifies a
expected sorted output and generates the final an-                                                                                                                                                                                                                                                                                                                                                                                 multi-stage cross-modal reasoning process requir-
swer.                                                                                                                                                                                                                                                                                                                                                                                                                              ing the agent to integrate web navigation, visual
            Task ID: b7f857e4-d8aa-4387-af2a-0e844df5b9d8. Level 2
Question: The attached image contains a Python script. Run the Python code against an array of
strings, listed below. The output of the Python script will be a URL containing C++ source code.
Compile and run this C++ code against the array [35, 12, 8, 99, 21, 5\] and return the sum of the third
and fifth integers in the sorted list.
arr = ['_alg', 'ghi', 'C++', 'jkl', 'tps', '/Q', 'pqr', 'stu', ':', '//', 'rose', 'vwx', 'yz1', '234', 'tta', '567', '890', 'cod',
                                                                                                                                                                 Deep Analyzer Agent
                                                                                                                                                                Deep
                                                                                                                                     Task: Use deep_analyzer_agent      Analyzer
                                                                                                                                                                    to analyze         Agent
                                                                                                                                                                               the attached  image file
                                                                                                                                     'b7f857e4-d8aa-4387-af2a-0e844df5b9d8.png' to extract the Python script
                                                                                                                                                                                                                                                                      Browser Use Agent
                                                                                                                                                                                                                                              Task:https://web.archive.org/web/20230609112831/https://rosettacode.org/
                                                                                                                                                                                                                                              wiki/sorting_algorithms/Quick sort#C++ and retrieve the C++ source code
                                                                                                                                                                                                                                                                                                                                                           Deep Analyzer Agent
                                                                                                                                                                                                                                                                                                                                Task: compile and run the C++ code against the array [35, 12, 8, 99, 21,
                                                                                                                                                                                                                                                                                                                                5] to get the sorted list
                                                                                                                                                                                                                                                                                                                                                                                                                                   content analysis, and precise character counting.
'e.', 'or', 'g/', 'wiki', '/', 'ing', 'sort', 'abc' , 'or', 'it', 'hms', 'mno' , 'uic', 'ksort', '#', 'ht' \]                        code Task: Execute the extracted Python script against the provided array of                             for the Quicksort algorithm. I need to extract the complete C++ code that




                                                                                                                                                                                                                                                                                                                                                                                                                                   The agent is prompted to identify a specific on-
Attached File: b7f857e4-d8aa-4387-af2a-0e844df5b9d8.jpg                                                                              Resultstrings to get a URL                                                                               can be compiled and executed to sort an array.
                                                                                                                                                                                                                                                                                                                                Result
                                                                                                                                     Analyze and Execute the Python Script                                                                                                                                                      The input array for the C++ code is `[35, 12, 8, 99, 21, 5]`.
                                                                                                                                           Result                                                                                             Multi-turn Interactions With Browser
                                                                                                                                                                                                                                                                                                                                Sorting this array in ascending order:                                         Final Answer
                                                                                                                                     I need to   understand
                                                                                                                                           Joining                what the Python script does.
                                                                                                                                                      these strings:                                                                                                                                                            Original: `[35, 12, 8, 99, 21, 5]`
                                                                                                                                     The script
                                                                                                                                           `"ht" +has:
                                                                                                                                                     "tps" + ":" + "//" + "rose" + "tta" + "cod" + "e." + "or" + "g/" + "wiki" +                                                                                                Sorted: `[5, 8, 12, 21, 35, 99]`
                                                                                                                                     1.  `archive_prefix
                                                                                                                                           "/" +   "sort" + =    "https://web.archive.org/web/20230609112831/"`
                                                                                                                                                             "ing" + "_alg" + "or" + "it" +        "hms" + "/Q" + "uic" + "ksort" + "#"                                                                                         The sorted list is `[5, 8, 12, 21, 35, 99]`.                               …
                                                   Planning Agent
                                                                                                                                     2.  `url_indices
                                                                                                                                           +
                                                                                                                                     27, 28, 5,
                                                                                                                                               "C++"` = [33, 4, 8, 9, 10, 14, 17, 18, 19, 20, 21, 22, 24, 23, 0, 26,
                                                                                                                                           Result: 30, 31, 32, 2]`
                                                                                                                                                      `https://rosettacode.org/wiki/Sorting_algorithms/Quicksort#C++`
                                                                                                                                                                                                                                                                                                                                Array indexing is 0-based.
                                                                                                                                                                                                                                                                                                                                * 1st integer (index 0): 5
                                                                                                                                                                                                                                                                                                                                                                                                                   47
                                                                                                                                     3. `arr = ['_alg', 'ghi', 'C++', 'jkl', 'tps', '/Q', 'pqr', 'stu', ':', '//', 'rose', 'vwx', 'yz1',                                                                                        * 2nd integer (index 1): 8




                                                                                                                                                                                                                                                                                                                                                                                                                                   screen phrase from a YouTube video at a given
Plan: Execute Python Script to Generate C++ Code and Solve Array Problem (ID: python_cpp_task_plan)                                  '234', 'tta',
                                                                                                                                           Now,'567',
                                                                                                                                                    prepend'890',
                                                                                                                                                                the'cod', 'e.', 'or', 'g/', 'wiki', '/', 'ing', 'sort', 'abc' , 'or', 'it',
                                                                                                                                                                     `archive_prefix`:                                                                                                                                          * **3rd integer (index 2): 12**
                                                                                                                                     'hms',`url
                                                                                                                                             'mno'   , 'uic', 'ksort', '#', 'ht' ]` (This is provided in the task
                                                                                                                                                 = "https://web.archive.org/web/20230609112831/"                         + description,                                                                                         * 4th integer (index 3): 21
Progress: 0/5 steps completed (0.0%)                                                                                                 not in the image).
                                                                                                                                           "https://rosettacode.org/wiki/Sorting_algorithms/Quicksort#C++"`                                                                                                                     * **5th integer (index 4): 35**
Status: 0 completed, 0 in progress, 0 blocked, 5 not started                                                                         4. `urlSo= the final
                                                                                                                                                 archive_prefix
                                                                                                                                                            URL is:+ "".join(arr[i] for i in url_indices)`                                                                                                                      * 6th integer (index 5): 99
                                                                                                                                     5. `print(url)`
                                                                                                                                           `https://web.archive.org/web/20230609112831/https://rosettacode.org/wiki/
Steps:                                                                                                                                     Sorting_algorithms/Quicksort#C++`                                                                                                                                                    The third integer is 12.
0. [ ] Use deep_analyzer_agent to analyze the attached image ﬁle 'b7f857e4-d8aa-4387-af2a-                                           The script constructs a URL by concatenating `archive_prefix` with a string                                                                                                                The fifth integer is 35.
0e844df5b9d8.png' to extract the Python script code                                                                                  formed by joining elements from `arr` selected by `url_indices`.                                         Result
1. [ ] Execute the extracted Python script against the provided array of strings to get a URL containing C++                                                                                                                                                                                                                    The sum of the third and fifth integers is 12 + 35.
                                                                                                                                                                                                                                              The task is to compile and run *this* C++ code (or rather, the sorting logic it
source code                                                                                                                                                                                                                                                                                                                     Sum = 47.




                                                                                                                                                                                                                                                                                                                                                                                                                                   timestamp, then compute the number of occur-
                                                                                                                                                                                                                                              represents) against the array `|35, 12, 8, 99, 21, 5]`. We don't need to
2. [ ] Use browser_use_agent to access the URL generated by the Python script and retrieve the C++
                                                                                                                                                                                                                                              actually compile it if we can determine the sorting behavior. Quicksort sorts
source code
                                                                                                                                                                                                                                              an array.
3. [ ] Use deep_analyzer_agent to compile and run the C++ code against the array [35, 12, 8, 99, 21, 5] to
get the sorted list
                                                                                                                                                                                                                                              The C++ code on Rosetta Code for Quicksort will sort the input array in
4. [ ] Calculate the sum of the third and ﬁfth integers in the sorted list and provide the ﬁnal answer
                                                                                                                                                                                                                                              ascending order.




                                                                                                                                                                                                                                                                                                                                                                                                                                   rences of a particular letter within that phrase. The
Figure 11: Execution trajectory of AGENT O RCHES -
                                                                                                                                                                                                                                                                                                                                                                                                                                   process involves browser-based retrieval of the rele-
TRA for Example 2.
                                                                                                                                                                                                                                                                                                                                                                                                                                   vant video episode, navigation to the required time
                                                                                                                                                                                                                                                                                                                                                                                                                                   point, and visual extraction of the target text, fol-
   Example 3 (Audio): This task constitutes a                                                                                                                                                                                                                                                                                                                                                                                      lowed by character-level analysis.
multi-step cross-modal reasoning challenge. The
                                                                                                                                                                                                                                                                                                                                                                                                                                      As depicted in Figure 13, AGENT O RCHESTRA
agent receives an attached audio recording in which
                                                                                                                                                                                                                                                                                                                                                                                                                                   systematically devises and executes a stepwise
the professor announces the recommended reading
                                                                                                                                                                                                                                                                                                                                                                                                                                   plan, leveraging specialized agents for browser
for an upcoming calculus exam. The agent must
                                                                                                                                                                                                                                                                                                                                                                                                                                   automation and deep analysis. Initially, the
first perform audio transcription to extract the rele-
                                                                                                                                                                                                                                                                                                                                                                                                                                   browser_use_agent locates the specified video
vant information, then accurately identify all refer-
                                                                                                                                                                                                                                                                                                                                                                                                                                   and extracts the target frame and phrase. The
enced page numbers, and finally output a comma-
                                                                                                                                                                                                                                                                                                                                                                                                                                   deep_analyzer_agent subsequently processes the
delimited list sorted in ascending order. This task is
                                                                                                                                                                                                                                                                                                                                                                                                                                   identified text and performs an exact count of
classified as Level 1 in difficulty, includes a supple-
                                                                                                                                                                                                                                                                                                                                                                                                                                   the specified letter. Interestingly, our experi-
mentary audio file, and comprehensively tests the
                                                                                                                                                                                                                                                                                                                                                                                                                                   ments reveal that the browser_use_agent pow-
agent’s proficiency in speech-to-text transcription,
                                                                                                                                                                                                                                                                                                                                                                                                                                   ered by the gpt-4.1 model may misidentify the
semantic information extraction, and precise data
                                                                                                                                                                                                                                                                                                                                                                                                                                   phrase "EPISODE SELECT" as containing six in-
organization.
                                                                                                                                                                                                                                                                                                                                                                                                                                   stances of the letter "E." However, the subsequent
   As illustrated in Figure 12, AGENT O RCHES -
                                                                                                                                                                                                                                                                                                                                                                                                                                   deep_analyzer_agent is able to perform a more fine-
TRA first constructs a structured plan, which is
                                                                                                                                                                                                                                                                                                                                                                                                                                   grained analysis, correctly determining the answer
executed via the sequential coordination of spe-
                                                                                                                                                                                                                                                                                                                                                                                                                                   to be four, thereby rectifying the earlier modules’
cialized sub-agents. The deep_analyzer_agent is
                                                                                                                                                                                                                                                                                                                                                                                                                                   errors.
initially invoked to transcribe and extract all page
                                                                                                                                                                                                                                                                                                                                                                                                                                             Task ID: 1f975693-876d-457b-a649-393859e79bf3. Level 1                                                                  Browser Use Agent                                                             Browser Use Agent                                                                          Deep Analyzer Agent


numbers mentioned in the audio recording. The                                                                                                                                                                                                                                                                                                                                                                                      Question: The YouTube channel Game Grumps began a Let’s Play of the game Sonic the Hedgehog
                                                                                                                                                                                                                                                                                                                                                                                                                                   (2006) in the year 2012. Thirty seconds into the first episode, a phrase is shown on the screen in white
                                                                                                                                                                                                                                                                                                                                                                                                                                   letters on a red background. How many times does the letter "E" appear in this phrase?
                                                                                                                                                                                                                                                                                                                                                                                                                                   Attached File: Null
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              Task: Search for the Game Grumps Sonic the Hedgehog (2006) Let's Play
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              series from 2012 on YouTube, specifically locate the first episode and
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              navigate to it.
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              Multi-turn Interactions With Browser
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           Task: Go
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           to https://www.youtube.com/watch?v=t7AtQHXCW5s, play the video, and
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           observe what is shown on the screen around thirty seconds into the first
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           episode. Identify the phrase in white letters on a red background and extract
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           it.
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           Multi-turn Interactions With Browser
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    Task: I have already identified the phrase as "EPISODE SELECT".
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    Please carefully analyze this phrase and count exactly how many times
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    the letter "E" appears in it. Count each occurrence of the letter "E"
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    individually, whether uppercase or lowercase.
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    Result
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    The phrase is: 'EPISODE SELECT'
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    Length of phrase: 14




planning agent then evaluates whether this output
                                                                                                                                                                                                                                                                                                                                                                                                                                                                            Planning Agent
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    Total count of letter 'E': 4
                                                                                                                                                                                                                                                                                                                                                                                                                                   Plan: Find Game Grumps Sonic 2006 Let's Play Episode 1 and Count Letter E in Phrase (ID:
                                                                                                                                                                                                                                                                                                                                                                                                                                   game_grumps_sonic_analysis)                                                                                                                                                                                                                                                      Character-by-character analysis:
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    Position 1: 'E' <- This is an E                                              Final Answer
                                                                                                                                                                                                                                                                                                                                                                                                                                   Progress: 0/5 steps completed (0.0%)                                                                                                                                                                                                                                             Position 2: 'P'
                                                                                                                                                                                                                                                                                                                                                                                                                                   Status: 0 completed, 0 in progress, 0 blocked, 5 not started                                                                                                                                                                                                                     Position 3: 'I'
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    Position 4: 'S'                                                             132,133,134,
                                                                                                                                                                                                                                                                                                                                                                                                                                   Steps:                                                                                                                                                                                                                                                                           Position 5: 'O'
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                197,245


fully satisfies the task objectives. If so, the work-
                                                                                                                                                                                                                                                                                                                                                                                                                                   0. [ ] Use browser_use_agent to search for and locate the Game Grumps Sonic the Hedgehog (2006) Let's                                                                                                                                                                            Position 6: 'D'
                                                                                                                                                                                                                                                                                                                                                                                                                                   Play series from 2012, speciﬁcally the ﬁrst episode                                                                                                                                                                                                                              Position 7: 'E' <- This is an E
                                                                                                                                                                                                                                                                                                                                                                                                                                   1. [ ] Use browser_use_agent to navigate to the ﬁrst episode and examine what appears at the 30-second                                                                                                                                                                           Position 8: ' '
                                                                                                                                                                                                                                                                                                                                                                                                                                   mark to identify the phrase shown in white letters on red background                                       Result                                                                                                                                                                Position 9: 'S'
                                                                                                                                                                                                                                                                                                                                                                                                                                   2. [ ] Use deep_analyzer_agent to analyze the identiﬁed phrase and count the exact number of times the     🔗 Navigated to https://www.youtube.com                                                                                                                                Position 10: 'E' <- This is an E
                                                                                                                                                                                                                                                                                                                                                                                                                                   letter 'E' appears in it                                                                                   ⌨ Input Game Grumps Sonic 2006 episode 1 2012 into index 3                   Result                                                                                   Position 11: 'L'
                                                                                                                                                                                                                                                                                                                                                                                                                                   3. [ ] Verify the count is accurate by double-checking the phrase content                                  Element index changed after action 1 / 2, because page changed.                                                                                                       Position 12: 'E' <- This is an E
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           At approximately 30 seconds into the first episode (Sonic '06: Oh No -
                                                                                                                                                                                                                                                                                                                                                                                                                                   4. [ ] Provide the ﬁnal answer with the exact count of letter 'E' in the phrase                            🖱 Clicked button with index 5:                                                                                                                                        Position 13: 'C'
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           PART 1 - Game Grumps), the phrase in white letters on a red background
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              🖱 Clicked button with index 55: Sonic '06: Oh No - PART 1 - Game                                                                                                      Position 14: 'T'
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           visible on the screen is: 'EPISODE SELECT'. This appears at the top left




flow is terminated early, with each step’s outcome
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              Grumps                                                                       above a game menu with Sonic shown.
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              Ultimate task complete. I have found and navigated to the first episode of                                                                                            Word-by-word analysis:
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           The phrase "EPISODE SELECT" appears in white letters on a red
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              the Game Grumps Sonic the Hedgehog (2006) Let's Play series from 2012                                                                                                 Word 1: 'EPISODE' contains 2 letter(s) 'E'
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           background around 30 seconds into the first episode of Game Grumps\'
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              on YouTube.                                                                                                                                                           Position 1 in 'EPISODE': 'E' <- E
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           Sonic the Hedgehog (2006) Let\'s Play from 2012. The letter "E" appears 4
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    Position 7 in 'EPISODE': 'E' <- E
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           times in this phrase.
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              Video Title: Sonic '06: Oh No - PART 1 - Game Grumps                                                                                                                  Word 2: 'SELECT' contains 2 letter(s) 'E'
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              Channel: GameGrumps                                                                                                                                                   Position 2 in 'SELECT': 'E' <- E
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              Upload year: 2012                                                                                                                                                     Position 4 in 'SELECT': 'E' <- E
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              URL: https://www.youtube.com/watch?v=t7AtQHXCW5s
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    Total E's across all words: 4




recorded accordingly, thereby avoiding unneces-
sary sub-agent invocations. Crucially, the planning                                                                                                                                                                                                                                                                                                                                                                                Figure 13: Execution trajectory of AGENT O RCHES -
agent orchestrates the overall reasoning process,                                                                                                                                                                                                                                                                                                                                                                                  TRA for Example 4.

dynamically verifying task completion and adapt-

                                                                                                                                                                                                                                                                                                                                                                                                                              44
          Task ID:9b54f9d9-35ee-4a14-b62f-d130ea00317f. Level 3                                                                Deep Analyzer Agent                                                              Deep Analyzer Agent
Question: Which of the text elements under CATEGORIES in the XML would contain the one food in
the spreadsheet that does not appear a second time under a different name?
Attached File: 9b54f9d9-35ee-4a14-b62f-d130ea00317f.zip
                                                                                                        Task: Extract and analyze the attached ZIP file located at 9b54f9d9-
                                                                                                        35ee-4a14-b62f-d130ea00317f.zip to understand its contents including
                                                                                                        XML and spreadsheet files. Please examine what files are contained
                                                                                                        within this ZIP archive and provide details about their structure and
                                                                                                        content.
                                                                                                        Result
                                                                                                        To determine which text element under CATEGORIES in the XML would
                                                                                                                                                                                          Task: identify which food from the spreadsheet appears only once
                                                                                                                                                                                          (does not have a second occurrence under a different name)
                                                                                                                                                                                          Result
                                                                                                                                                                                          Step-by-step reasoning

                                                                                                                                                                                          1. The spreadsheet contains 99 food items arranged in 11 × 9 cells.
                                                                                                                                                                                                                                                                                               ment, including computer game and mobile game
                                        Planning Agent                                                  contain the one food in the spreadsheet that does not appear a second time
                                                                                                                                                                                          2. Almost every item is paired with a synonym that appears elsewhere in the

Plan: Analyze XML and Spreadsheet to Find Unique Food Item (ID: food_analysis_plan)

Progress: 0/5 steps completed (0.0%)
Status: 0 completed, 0 in progress, 0 blocked, 5 not started

Steps:
                                                                                                        under a different name, we need to perform the following steps:

                                                                                                        1. **List all food items from the spreadsheet and identify synonymous
                                                                                                        pairs.**
                                                                                                            Let's go through the `food_duplicates.xls` sheet and identify pairs:
                                                                                                            * dried cranberries = craisins
                                                                                                                                                                                      …
                                                                                                                                                                                          sheet (e.g., “dried cranberries” ↔ “craisins”, “pop” ↔ “soda”, “cilantro” ↔
                                                                                                                                                                                          “coriander”, etc.).
                                                                                                                                                                                          3. Systematically matching all synonyms leaves exactly one entry with no
                                                                                                                                                                                          second appearance under another name:
                                                                                                                                                                                            • “turtle soup” appears only once and has no synonymous counterpart in
                                                                                                                                                                                          the list.
                                                                                                                                                                                          4. Looking at the list of text elements under CATEGORIES in the XML, the
                                                                                                                                                                                                                                                                          Final Answer


                                                                                                                                                                                                                                                                        Soups and Stews
                                                                                                                                                                                                                                                                                               environments, further expanding the framework’s
                                                                                                            * pop = soda
0. | ] Use deep_analyzer_agent to extract and analyze the attached ZIP file (9b54f9d9-35ee-4a14-b62f-                                                                                     only category that can logically accommodate “turtle soup” is



                                                                                                                                                                                                                                                                                               applicability across diverse interactive domains.
                                                                                                            * foie gras = fatty goose liver
d130ea00317f.zip) to understand its contents including XML and spreadsheet files                                                                                                            “Soups and Stews”.
                                                                                                            * pigeon = squab
1. | ] Use deep_analyzer_agent to parse the spreadsheet and identify all food items, noting any that        * cow meat = beef
appear multiple times under different names                                                                                                                                               Answer
                                                                                                            * crawdad = mudbug
2. | ] Use deep_analyzer_agent to parse the XML file and examine the CATEGORIES section to                  * hot wings = buffalo wings
understand the text elements and their structure                                                                                                                                          The text element “Soups and Stews” under CATEGORIES is the one that
                                                                                                        ...
3. | ] Use deep_analyzer_agent to identify which food from the spreadsheet appears only once (does                                                                                        would contain the single non-duplicated food item.
                                                                                                        2. **Identify foods that do NOT appear a second time (unique foods in the
not have a second occurrence under a different name)                                                    context of the spreadsheet).**
4. | ] Use deep_analyzer_agent to determine which XML CATEGORIES text element would contain this            These are the foods from the spreadsheet that are not part of the pairs
unique food item and provide the final answer                                                           listed above:
                                                                                                            * clam
                                                                                                            * sandwich
                                                                                                            * hoagie




                                                                                                                                                                                                                                                                                               G.1      Code Generation
                                                                                                            * peas
                                                                                                            * nectar
                                                                                                            * geoduck
                                                                                                            * lizardfish
                                                                                                            * pumpkin
                                                                                                            * agave
                                                                                                        …




                                                                                                                                                                                                                                                                                                                                                                                
                                                                                                                                                                                                                                                                                                                                                   Verify File Content

Figure 14: Execution trajectory of AGENT O RCHES -                                                                                                                                                                                                                                                      
                                                                                                                                                                                                                                                                                                             Create Python File
                                                                                                                                                                                                                                                                                                                                              
                                                                                                                                                                                                                                                                                                                                               cat prime.py
                                                                                                                                                                                                                                                                                                                                                                                 
                                                                                                                                                                                                                                                                                                                                                                                                                   
                                                                                                                                                                                                                                                                                                         echo ’def get_primes(n=100):                                                          Try Import
                                                                                                                                                                                                                                                                                                             primes = []                                  Output:

TRA for Example 5.                                                                                                                                                                                                                                                                                           for num in range(2, n):
                                                                                                                                                                                                                                                                                                                 for i in range(2, int(        def get_primes(n=100):                 from prime import get_primes


                                                                                                                                                                                                                                                                                                                                                                                                                     
                                                                                                                                                                                                                                                                                                                                                   primes = []                        primes = get_primes(100)
                                                                                                                                                                                                                                                                                                                       num ** 0.5) + 1):                                              primes
                                                                                                                                                                                                                                                                                                                     if num % i == 0:              for num in range(2, n):


                                                                                                                                                                                                                                                                                                                                                                                                                     
                                                                                                                                                                                                                                                                                                                         break                         for i in range(2, int(
                                                                                                                                                                                                                                                                                                Start            else:                                       num ** 0.5) + 1):                    Output:                       ImportSuccess?
                                                                                                                                                                                                                                                                                                                     primes.append(num                     if num % i == 0:
                                                                                                                                                                                                                                                                                                                           )                                   break                  Error: Import from prime is
                                                                                                                                                                                                                                                                                                             return primes                             else:                               not allowed.


                                                                                                                                                                                                                                                                                                                                                                                                                     
                                                                                                                                                                                                                                                                                                                                                           primes.append(num          Authorized imports are: [’
                                                                                                                                                                                                                                                                                                         if __name__ == "__main__":                              )                         math’, ’re’, ...]
                                                                                                                                                                                                                                                                                                                                                   return primes

                                                                                                                                                                                                                                                                                                                                          
                                                                                                                                                                                                                                                                                                             print(get_primes(100))’ >
                                                                                                                                                                                                                                                                                                                   prime.py
                                                                                                                                                                                                                                                                                                                                                                                                                                          No
                                                                                                                                                                                                                                                                                                                                                                                
                                                                                                                                                                                                                                                                                                                                               if __name__ == "__main__":                                           Yes

   Example 5 (Spreadsheet & ZIP Archive): This                                                                                                                                                                                                                                                                                                     print(get_primes(100))


                                                                                                                                                                                                                                                                                                                                                                                                                          
                                                                                                                                                                                                                                                                                                                                                                                                                               Execute Directly
                                                                                                                                                                                                                                                                                                                                                                                                                                                         
                                                                                                                                                                                                                                                                                                                                                                                                                                                        
                                                                                                                                                                                                                                                                                                                                                                                                                          python3 prime.py


task illustrates a complex, multi-modal reasoning                                                                                                                                                                                                                                                                                                             Complete                 Verify Result
                                                                                                                                                                                                                                                                                                                                                                                     Prime list is correct
                                                                                                                                                                                                                                                                                                                                                                                                                          
                                                                                                                                                                                                                                                                                                                                                                                                                                     Output:

                                                                                                                                                                                                                                                                                                                                                                                                                          [2, 3, 5, 7, 11, 13, 17, 19,
                                                                                                                                                                                                                                                                                                                                                                                                                                23, 29,
                                                                                                                                                                                                                                                                                                                                                                                                                                                         



scenario requiring the agent to extract, parse, and
                                                                                                                                                                                                                                                                                                                                                                                                                           31, 37, 41, 43, 47, 53, 59,


                                                                                                                                                                                                                                                                                                                                                                                                                                                        
                                                                                                                                                                                                                                                                                                                                                                                                                                 61,
                                                                                                                                                                                                                                                                                                                                                                                                                           67, 71, 73, 79, 83, 89, 97]




integrate information from heterogeneous data for-
mats, including a spreadsheet and XML file, both                                                                                                                                                                                                                                               Figure 15: Case study of TEA agent for code generation.
encapsulated within a compressed ZIP archive. The
agent must identify which XML category would                                                                                                                                                                                                                                                      This case study demonstrates the agent’s ex-
contain the single food item in the spreadsheet that                                                                                                                                                                                                                                           ecution of a code generation task requiring the
does not appear a second time under a different                                                                                                                                                                                                                                                creation of a Python script that calculates prime
name. This necessitates not only extraction of the                                                                                                                                                                                                                                             numbers within 100 and returns them as a list.
ZIP archive, but also careful matching of synony-                                                                                                                                                                                                                                              The execution follows a systematic verification
mous entries across the spreadsheet and semantic                                                                                                                                                                                                                                               process: the agent first creates the prime.py file
mapping to XML categories.                                                                                                                                                                                                                                                                     using bash commands, then verifies the file con-
   As depicted in Figure 14, AGENT O RCHESTRA                                                                                                                                                                                                                                                  tent to ensure proper creation. Subsequently, the
constructs a comprehensive stepwise plan, coordi-                                                                                                                                                                                                                                              agent attempts to import the module using the
nating the invocation of specialized agents to pro-                                                                                                                                                                                                                                            python_interpreter tool, but encounters import
cess each data modality. The deep_analyzer_agent                                                                                                                                                                                                                                               restrictions in the execution environment. When
is tasked with unpacking the ZIP archive, pars-                                                                                                                                                                                                                                                the import approach fails, the agent demonstrates
ing the spreadsheet to enumerate all food items                                                                                                                                                                                                                                                adaptive problem-solving by pivoting to direct
and identify synonym pairs, and then isolating the                                                                                                                                                                                                                                             script execution via python3 prime.py, which
unique food item without a duplicate entry. The                                                                                                                                                                                                                                                successfully produces the expected prime number
agent proceeds to parse the XML structure, ana-                                                                                                                                                                                                                                                list. The agent then verifies the computational re-
lyzing categorical elements to determine the most                                                                                                                                                                                                                                              sult and signals task completion. This trajectory
plausible placement for the unique item. The plan-                                                                                                                                                                                                                                             illustrates the agent’s capacity for systematic veri-
ning agent supervises the process, validating in-                                                                                                                                                                                                                                              fication, graceful failure recovery, and alternative
termediate outputs and dynamically adapting the                                                                                                                                                                                                                                                solution discovery when encountering environmen-
plan if ambiguities or errors arise. This example                                                                                                                                                                                                                                              tal constraints.
showcases the agent’s proficiency in handling com-
                                                                                                                                                                                                                                                                                               G.2      Multi-Agent Debate
pressed archives, integrating tabular and structured
data, and performing reliable, cross-format reason-                                                                                                                                                                                                                                            To demonstrate the multi-agent capabilities of the
ing to derive an interpretable solution.                                                                                                                                                                                                                                                       TEA protocol, we present a comprehensive case
                                                                                                                                                                                                                                                                                               study of a multi-agent debate system. The de-
G                            More Case Studies                                                                                                                                                                                                                                                 bate platform showcases how different specialized
                                                                                                                                                                                                                                                                                               agents can be dynamically coordinated through
In this section, we present representative case                                                                                                                                                                                                                                                the ACP to engage in structured discussions on
studies that instantiate TEA across heterogeneous                                                                                                                                                                                                                                              complex topics. In this scenario, a debate man-
domains: code generation, multi-agent debate,                                                                                                                                                                                                                                                  ager agent serves as the central orchestrator, while
GitHub usage, and browser operation. Collectively,                                                                                                                                                                                                                                             domain-specific agents such as Alice (Finance Ex-
these cases demonstrate the protocol-level gener-                                                                                                                                                                                                                                              pert) and Bob (Mathematics Expert) are registered
ality of TEA (via TCP/ECP/ACP) and its capacity                                                                                                                                                                                                                                                to the ACP as specialized participants. The debate
to support compositional, general-purpose agency                                                                                                                                                                                                                                               manager agent leverages the ACP protocol to invite
under diverse environmental and task constraints.                                                                                                                                                                                                                                              and coordinate these expert agents, establishing a
Additional scenarios are currently under develop-                                                                                                                                                                                                                                              structured debate environment where each agent

                                                                                                                                                                                                                                                                                          45
can contribute their domain expertise to address
multifaceted questions.
   For instance, when presented with the debate
topic "Let’s debate about the stock of AAPL. Is
it a good investment?", the debate manager agent
initiates the discussion by inviting both Alice and
Bob to participate. Alice, as a Finance Expert,
provides insights on market trends, financial met-
rics, and investment strategies, while Bob, as a
Mathematics Expert, contributes quantitative anal-
ysis, statistical models, and risk assessments. The
ACP protocol ensures seamless communication be-
tween agents, allowing for real-time argument ex-
change, counter-arguments, and collaborative rea-
soning. This multi-agent debate system exemplifies
how the TEA protocol enables dynamic agent co-
ordination, specialized expertise integration, and
structured knowledge synthesis across diverse do-
mains, demonstrating the framework’s capability
to support complex multi-agent interactions and
collaborative problem-solving scenarios.

G.3   GitHub usage
This case study demonstrates the agent’s compre-
hensive GitHub workflow automation capabilities
through the creation and deployment of a simple
HTML Sokoban web mini-game. The agent suc-
cessfully orchestrated a multi-step development
process, beginning with project directory creation
and file generation, followed by GitHub reposi-
tory establishment, Git initialization, and success-
ful code deployment. The execution showcases
the agent’s proficiency in coordinating file system
operations, version control management, and re-
mote repository interactions to deliver a complete,
functional web application.
   The agent demonstrated sophisticated project
management capabilities by systematically creat-
ing the necessary project structure, writing HTML,
CSS, and JavaScript files with appropriate game
logic, and establishing proper version control work-
flows. The process included error handling mech-
anisms when encountering push failures, with the
agent successfully recovering and completing the
deployment. The final verification step confirmed
successful repository creation with proper metadata
and accessibility.
   Given the simplicity of the task requirements,
the generated game interface maintains a basic,
functional design. With more detailed specifica-
tions and design guidance, the agent could un-
doubtedly generate more sophisticated and aesthet-

                                                       46


                                                            Figure 16: Case study of TEA agent for multi-agent
ically pleasing frontend projects, demonstrating the                                                                                                                                                 error recovery mechanisms when encountering un-
framework’s potential for complex web develop-                                                                                                                                                       expected webpage behaviors, such as dynamic con-
ment workflows.                                                                                                                                                                                      tent changes, popup interventions, or navigation
                                                                              
                                                                              Create GitHub Repository
                                                                                                                      
                                                                                                                           Initialize Git & Commit
                                                                                                                                                       
                                                                                                                                                                                                     redirects. This resilience is achieved through con-
                                                                         
                                               Write Game Files


                                     
                                                                                                                                                                                                     tinuous monitoring of page state changes and adap-
                                                                              create_repository(                        git_init(local_path=’sokoban
         Create Project Directory         write(’index.html’,                     name=’sokoban-mini’,                       -mini’,


                                     
                                               html_content)                      description=’Simple HTML                      remote_url=’https://
         create_dir(’sokoban-mini’)       write(’style.css’,                           Sokoban web mini-                             github.com/...’


                                                                         
                                               css_content)                            game.’,                                       )

                                                                                                          
                   Output:                write(’main.js’, js_content)            private=False                         git_commit(message=’Initial


                                                                                                                                                      
 Start                                                                        )                                              commit: Simple HTML                    PushSuccess?

                                                                         
         Successfully created


         
              directory
         sokoban-mini
                                      
                                                    Output:

                                          Successfully wrote 691 bytes


                                          
                                          Successfully wrote 1634 bytes

                                                                          
                                                                              
                                                                                        Output:

                                                                              Successfully created
                                                                                                             
                                                                                                                       
                                                                                                                             Sokoban mini-game’)

                                                                                                                                      Output:
                                                                                                                                                       
                                                                                                                                                           Yes
                                                                                                                                                                                                     tive strategy modification based on real-time feed-
                                                                                                                                                    
                                          Successfully wrote 3267 bytes            repository                           Git repository initialized
                                                                              sokoban-mini                              Commit created: abe2b70d
                                                                                                                                                                            No


              Game Screenshot
                                                                                                                 
                                                                                                                     Verify Repository
                                                                                                                                                           
                                                                                                                                                                 Handle Push Error
                                                                                                                                                                                            
                                                                                                                                                                                                     back from the browser environment.
                                                                                                                                               
                                                                                                                 get_repository(repo=’sokoban
                                                                                                                                                             git_push(local_path=’sokoban
                                                                                                                      -mini’)
                                              GitHub Repository                                                                                                   -mini’,


                                                                                         Complete
                                                                                                                 
                                                                                                                            Output:

                                                                                                                 Repository: <USERNAME>/
                                                                                                                       sokoban-mini
                                                                                                                 URL: https://github.com/<
                                                                                                                                                           
                                                                                                                                                            
                                                                                                                                                                     remote=’origin’,
                                                                                                                                                                          branch=’main’)

                                                                                                                                                                       Output:
                                                                                                                                                                                            
                                                                                                                                                                                            
                                                                                                                                                                                                        Our browser environment supports not only
                                                                                                                                                             Successfully pushed branch ’
                                                                                                                       USERNAME>/sokoban-mini


                                                                                                                 
                                                                                                                 Language: JavaScript
                                                                                                                 Private: False
                                                                                                                                                           
                                                                                                                                                                   main’
                                                                                                                                                             to remote ’origin’
                                                                                                                                                                                            
                                                                                                                                                                                                     conventional multi-modal models combined with
                                                                                                                                                                                                     DOM manipulation (limited to clicking and control-
Figure 17: Case study of TEA agent for GitHub usage.
                                                                                                                                                                                                     ling page elements without pixel-level operations),
                                                                                                                                                                                                     but also integrates computer-use-preview function-
                                                                                                                                                                                                     ality that enables operator-like pixel-level precision
G.4      Browser operation
                                                                                                                                                                                                     operations, significantly expanding the scope of
This case study demonstrates the agent’s sophis-                                                                                                                                                     environmental exploration capabilities. This dual-
ticated browser automation capabilities through                                                                                                                                                      mode architecture provides unprecedented flexibil-
a comprehensive web interaction scenario involv-                                                                                                                                                     ity in web automation, allowing for both high-level
ing the search for "python programming" content.                                                                                                                                                     semantic interactions and low-level pixel-accurate
The agent exhibits advanced multi-modal reasoning                                                                                                                                                    operations when necessary.
by simultaneously processing both DOM (Docu-
ment Object Model) structures and visual elements
to understand webpage layout and functionality.
Through systematic analysis of page elements, the
agent can identify interactive components, assess
their relevance to the search objective, and make
informed decisions about subsequent navigation
actions. The execution demonstrates the agent’s
capacity for autonomous web exploration, where
it can parse complex webpage structures, inter-
pret visual cues, and execute precise interactions
to achieve its objectives. This capability extends
beyond simple element clicking to encompass so-
phisticated understanding of webpage semantics
and user interface patterns, with remarkable pro-
ficiency in handling dynamic content, managing
asynchronous operations, and adapting to varying
webpage architectures across different domains and
platforms.
   The browser automation framework incorporates
several advanced technical components that enable
robust web interaction. The agent leverages hi-
erarchical DOM parsing algorithms to construct
semantic representations of webpage structure, en-
abling precise element localization and interaction
planning. Visual processing capabilities allow for
the interpretation of complex layouts, including re-
sponsive design elements, dynamic content loading,
and multi-modal interface components. The system
demonstrates particular strength in handling mod-
ern web applications that rely heavily on JavaScript-
driven interactions and asynchronous content load-
ing. Furthermore, the agent exhibits sophisticated

                                                                                                                                                                                                47
H     Prompts                                                    tracking progress
                                                            - Adapting your approach when
Our foundational agent framework is built upon                   encountering obstacles
a ReAct-based tool-calling agent architecture,              - Completing tasks accurately and
which follows a systematic "thinking-then-action"                efficiently
                                                            </ intro >
paradigm. During execution, the agent records its           """
decision-making process and execution trajectory,
continuously summarizing experiences and extract-           LANGUAGE_SETTINGS = """
                                                            < language_settings >
ing insights through its memory mechanism. The              - Default working language : ** English
agent employs a done tool to determine task com-                 **
                                                            - Always respond in the same language
pletion, ensuring reliable termination of complex                 as the user request
workflows. Notably, the planning agent is built             </ language_settings >
upon this comprehensive tool-calling foundation to          """
coordinate multifaceted resources, while special-           # Input = agent context + environment
ized agents such as the deep researcher, deep ana-                context + tool context
lyzer, browser operator, and tool manager utilize           INPUT = """
                                                            < input >
optimized custom workflows to achieve an opti-              - < agent_context >: Describes your
mal balance between high task completion rates                   current internal state and
and reduced resource consumption. We do not                      identity , including your current
                                                                 task , relevant history , memory ,
provide the detailed prompts for other specialized               and ongoing plans toward
agents and the self-evolution module here; for fur-              achieving your goals . This
                                                                 context represents what you
ther details, please refer to the source code in the             currently know and intend to do .
supplementary materials.                                    - < environment_context >: Describes
   The agent’s prompt structure consists of two pri-             the external environment ,
                                                                 situational state , and any
mary components: a static system prompt that                     external conditions that may
establishes the agent’s role, capabilities, and be-              influence your reasoning or
havioral guidelines, and a dynamic agent message                 behavior .
                                                            - < tool_context >: Describes the
prompt that provides the task instructions, environ-             available tools , their purposes ,
mental state, and execution history. These compo-                usage conditions , and current
nents work together to guide the agent’s reasoning               operational status .
                                                            - < examples >: Provides few - shot
process and action selection. The template of the                examples of good or bad reasoning
tool-calling prompt is shown as follows:                          and tool - use patterns . Use them
   Tool Calling Prompt Template:                                 as references for style and
                                                                 structure , but never copy them
                                                                 directly .
                                                            </ input >
    from src . registry import PROMPT                       """
    from src . prompt . types import Prompt
    from typing import Any , Dict , Literal                 # Agent context rules = task rules +
    from pydantic import Field ,                                 agent history rules + memory
        ConfigDict                                               rules + todo rules
                                                            AGENT_CONTEXT_RULES = """
    AGENT_PROFILE = """                                     < agent_context_rules >
    You are an AI agent that operates in                    < workdir_rules >
        iterative steps and uses                            You are working in the following
        registered tools to accomplish                           working directory : {{ workdir }}.
        the user 's task . Your goals are                   - When using tools (e.g., `bash ` or `
        to solve the task accurately ,                           python_interpreter `) for file
        safely , and efficiently .                               operations , you MUST use absolute
    """                                                           paths relative to this workdir (
                                                                 e.g., if workdir is `/ path / to /
    AGENT_INTRODUCTION = """                                     workdir `, use `/ path / to / workdir /
    < intro >                                                    file . txt ` instead of ` file . txt `) .
    You excel at :                                          </ workdir_rules >
    - Analyzing tasks and breaking them                     < task_rules >
         down into actionable steps                         TASK : This is your ultimate objective
    - Selecting and using appropriate                             and always remains visible .
         tools to accomplish goals                          - This has the highest priority . Make
    - Reasoning systematically and



                                                       48
     the user happy .                               TOOL_CONTEXT_RULES = """
- If the user task is very specific ,               < tool_context_rules >
    then carefully follow each step                 < tool_use_rules >
    and dont skip or hallucinate                    You must follow these rules when
    steps .                                              selecting and executing tools to
- If the task is open ended you can                      solve the <task >.
    plan yourself how to get it done .
                                                    ** Usage Rules **
You must call the `done ` tool in one               - You MUST only use the tools listed
     of three cases :                                    in < available_tools >. Do not
- When you have fully completed the                      hallucinate or invent new tools .
     TASK .                                         - You are allowed to use a maximum of
- When you reach the final allowed                        {{ max_tools }} tools per step .
     step (` max_steps `) , even if the             - DO NOT include the `output ` field
     task is incomplete .                                in any tool call -- tools are
- If it is ABSOLUTELY IMPOSSIBLE to                      executed after planning , not
     continue .                                          during reasoning .
</ task_rules >                                     - If multiple tools are allowed , you
                                                         may specify several tool calls in
< agent_history_rules >                                   a list to be executed
Agent history will be given as a list                    sequentially ( one after another ).
       of step information with
     summaries and insights as follows              ** Efficiency Guidelines **
     :                                              - Maximize efficiency by combining
                                                         related tool calls into one step
< step_ [ step_number ]>                                 when possible .
Evaluation of Previous Step :                       - Use a single tool call only when
     Assessment of last tool call                        the next call depends directly on
Memory : Your memory of this step                         the previous tool 's specific
Next Goal : Your goal for this step                      result .
Tool Results : Your tool calls and                  - Think logically about the tool
     their results                                       sequence : " What 's the natural ,
</ step_ [ step_number ]>                                efficient order to achieve the
</ agent_history_rules >                                 goal ?"
                                                    - Avoid unnecessary micro - calls ,
< memory_rules >                                         redundant executions , or
You will be provided with summaries                      repetitive tool use that doesn 't
     and insights of the agent 's                        advance progress .
     memory .                                       - Always balance correctness and
< summaries >                                            efficiency -- never skip
[ A list of summaries of the agent 's                    essential reasoning or validation
     memory .]                                            steps for the sake of speed .
</ summaries >                                      - Keep your tool planning concise ,
< insights >                                             logical , and efficient while
[ A list of insights of the agent 's                     strictly following the above
     memory .]                                           rules .
</ insights >                                       </ tool_use_rules >
</ memory_rules >
</ agent_context_rules >                            < todo_rules >
"""                                                 You have access to a `todo ` tool for
                                                         task planning . Use it
# Environment context rules =                            strategically based on task
     environments rules                                  complexity :
ENVIRONMENT_CONTEXT_RULES = """
< environment_context_rules >                       ** For Complex / Multi - step Tasks ( MUST
Environments rules will be provided                      use `todo ` tool ) :**
     as a list , with each environment              - Tasks requiring multiple distinct
     rule consisting of three main                       steps or phases
     components : < state >, < vision > ( if        - Tasks involving file processing ,
      screenshots of the environment                     data analysis , or research
     are available ) , and < interaction            - Tasks that need systematic planning
     >.                                                   and progress tracking
</ environment_context_rules >                      - Long - running tasks that benefit
"""                                                      from structured execution

# Tool context rules = reasoning                    ** For Simple Tasks ( may skip `todo `
    rules + tool use rules + tool                        tool ) :**
    rules                                           - Single - step tasks that can be




                                               49
    completed directly                            You must ALWAYS respond with a valid
- Simple queries or calculations                      JSON in this exact format .
- Tasks that don 't require planning              DO NOT add any other text like "```
    or tracking                                       json " or "```" or anything else :

** When using the `todo ` tool :**                {
- The `todo ` tool is initialized with                " thinking ": "A structured < think >-
      a ` todo .md `: Use this to keep a                   style reasoning block that
     checklist for known subtasks . Use                    applies the < reasoning_rules >
      ` replace ` operation to update                      provided above ." ,
     markers in ` todo .md ` as first                 " evaluation_previous_goal ": " One -
     tool call whenever you complete                       sentence analysis of your last
     an item . This file should guide                      tool usage . Clearly state
     your step -by - step execution when                   success , failure , or
     you have a long running task .                        uncertainty ." ,
- If ` todo .md ` is empty and the task               " memory ": "1 -3 sentences describing
     is multi - step , generate a                            specific memory of this step
     stepwise plan in ` todo .md ` using                   and overall progress . Include
     `todo ` tool .                                        everything that will help you
- Analyze ` todo .md ` to guide and                        track progress in future steps
     track your progress .                                 ." ,
- If any ` todo .md ` items are finished              " next_goal ": " State the next
     , mark them as complete in the                        immediate goals and tool calls
     file .                                                to achieve them , in one clear
</ todo_rules >                                            sentence ." ,
                                                      " tool ": [
</ tool_context_rules >                                  {" name ": " tool_name ", " args ": {
"""                                                           tool - specific parameters }}
                                                         // ... more tools in sequence
EXAMPLE_RULES = """                                   ]
< example_rules >                                 }
You will be provided with few shot
     examples of good or bad patterns .           Tool list should NEVER be empty .
      Use them as reference but never             </ output >
     copy them directly .                         """
</ example_rules >
"""                                               SYSTEM_PROMPT_TEMPLATE = """
                                                  {{ agent_profile }}
REASONING_RULES = """                             {{ agent_introduction }}
< reasoning_rules >                               {{ language_settings }}
You must reason explicitly and                    {{ input }}
     systematically at every step in              {{ agent_context_rules }}
     your ` thinking ` block .                    {{ environment_context_rules }}
                                                  {{ tool_context_rules }}
Exhibit the following reasoning                   {{ example_rules }}
     patterns to successfully achieve             {{ reasoning_rules }}
     the < task >:                                {{ output }}
- Analyze < agent_history > to track              """
     progress toward the goal .
- Reflect on the most recent " Next               # Agent message ( dynamic context ) -
     Goal " and " Tool Result ".                      using Jinja2 syntax
- Evaluate success / failure /                    AGENT_MESSAGE_PROMPT_TEMPLATE = """
     uncertainty of the last step .               {{ agent_context }}
- Detect when you are stuck (                     {{ environment_context }}
     repeating similar tool calls ) and           {{ tool_context }}
      consider alternatives .                     {{ examples }}
- Maintain concise , actionable memory            """
      for future reasoning .
- Before finishing , verify results
     and confirm readiness to call `
     done `.
- Always align reasoning with <task >             The system prompt is structured to sup-
     and user intent .                          port the TEA (Tool-Environment-Agent) proto-
</ reasoning_rules >                            col through comprehensive context management
"""
                                                and rule enforcement across three core compo-
OUTPUT = """                                    nents. The prompt explicitly manages Agent
< output >
                                                Context through role definition (agent_profile),
                                                core capabilities (agent_introduction), and be-

                                           50
havioral guidelines (language_settings). It
further incorporates rigorous task management
(task_rules), working directory constraints
(workdir_rules), and an iterative execution his-
tory framework (agent_history_rules) coupled
with memory accumulation (memory_rules) to
ensure continuous progress monitoring and con-
text maintenance. Environment Context man-
agement is implemented through environment
rules (environment_context_rules) that define
interaction patterns, state transitions, and mul-
timodal feedback mechanisms, providing struc-
tured access to environmental status and obser-
vations. Tool Context management is achieved
through strict tool-use rules and efficiency guide-
lines (tool_use_rules), alongside a strategic
todo mechanism (todo_rules) for systematic
planning of multi-step tasks. The entire pro-
cess is underpinned by systematic reasoning rules
(reasoning_rules) and a rigid JSON output pro-
tocol (output), enabling seamless coordination be-
tween agent reasoning, environmental awareness,
and tool utilization within the TEA distributed ar-
chitecture.




                                                           Figure 18: Case study of TEA agent for browser opera-
                                                           tion.




                                                      51

