# EvoAgentX: An Automated Framework for Evolving Agentic Workflows
Source: https://arxiv.org/abs/2507.03616
Kind: pdf
Fetched: 2026-10-08T11:21:40.511589+00:00
Tool: pdftotext
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/agentic_factories_survey_202610
Topic: multi_agent_systems

                                          EvoAgentX: An Automated Framework for Evolving Agentic Workflows

                                                        Yingxu Wang1 Siwei Liu2 Jinyuan Fang3 Zaiqiao Meng3 *
                                               1
                                                   Mohamed bin Zayed University of Artificial Intelligence 2 University of Aberdeen
                                                                             3
                                                                               University of Glasgow
                                                               yingxv.wang@gmail.com, siwei.liu@abdn.ac.uk
                                                        j.fang.2@research.gla.ac.uk, zaiqiao.meng@glasgow.ac.uk



                                                                Abstract                          planning, reasoning, or code generation, MAS de-
                                                                                                  compose intricate problems into controllable sub-
                                              Multi-agent systems (MAS) have emerged as a




arXiv:2507.03616v2 [cs.AI] 23 Sep 2025
                                              powerful paradigm for orchestrating large lan-      tasks and assign them to agents capable of solving
                                              guage models (LLMs) and specialized tools to        them (Yuan et al., 2024; Zhang et al., 2025a). This
                                              collaboratively address complex tasks. How-         flexible and modular architecture makes MAS well-
                                              ever, existing MAS frameworks often require         suited for addressing complex real-world problems.
                                              manual workflow configuration and lack native       As a result, MAS have been widely deployed in
                                              support for dynamic evolution and performance       applications such as multi-hop question answer-
                                              optimization. In addition, many MAS optimiza-       ing (Hong et al., 2023), software engineering au-
                                              tion algorithms are not integrated into a unified
                                                                                                  tomation (Li et al., 2023), code generation (Liu
                                              framework. In this paper, we present EvoA-
                                              gentX, an open-source platform that automates       et al., 2025), mathematical problem solving (Gao
                                              the generation, execution, and evolutionary op-     et al., 2024), and dialogue systems (Shi et al.,
                                              timization of multi-agent workflows. EvoA-          2024).
                                              gentX employs a modular architecture consist-          Despite these promising developments, con-
                                              ing of five core layers: the basic components,      structing a multi-agent system typically requires
                                              agent, workflow, evolving, and evaluation lay-
                                                                                                  manual efforts in defining the roles of agents, spec-
                                              ers. Specifically, within the evolving layer,
                                              EvoAgentX integrates three MAS optimization         ifying task decomposition strategies, designing
                                              algorithms, TextGrad, AFlow, and MIPRO, to          agent interactions, and configuring execution work-
                                              iteratively refine agent prompts, tool config-      flows (Tang et al., 2024; Xiao et al., 2024). Frame-
                                              urations, and workflow topologies. We eval-         works like CrewAI 1 , CAMEL AI (Li et al., 2023),
                                              uate EvoAgentX on HotPotQA, MBPP, and               and LangGraph 2 have provided general-purpose
                                              MATH for multi-hop reasoning, code gener-           frameworks for building such multi-agent systems,
                                              ation, and mathematical problem solving, re-
                                                                                                  but they primarily rely on hand-crafted configu-
                                              spectively, and further assess it on real-world
                                              tasks using GAIA. Experimental results show
                                                                                                  rations or rule-based orchestration. This reliance
                                              that EvoAgentX consistently achieves signifi-       limits scalability and usability, especially when
                                              cant performance improvements, including a          adapting workflows to new tasks or domains. As
                                              7.44% increase in HotPotQA F1, a 10.00% im-         the complexity of multi-agent systems grows, there
                                              provement in MBPP pass@1, a 10.00% gain in          is an urgent need for automating workflow con-
                                              MATH solve accuracy, and an overall accuracy        struction to reduce manual efforts and facilitate the
                                              improvement of up to 20.00% on GAIA. The            rapid development of agent-based applications.
                                              source code is available at: https://github.
                                              com/EvoAgentX/EvoAgentX.                               Another challenge lies in enabling MAS to
                                                                                                  evolve and optimize themselves dynamically rather
                                         1    Introduction                                        than relying on static, predefined configurations
                                                                                                  (Zhang et al., 2025a). Real-world tasks, such as
                                         Multi-agent systems (MAS) are emerging as a pow-
                                                                                                  multi-hop question answering or software debug-
                                         erful paradigm for orchestrating large language
                                                                                                  ging, often involve changing inputs, intermedi-
                                         models (LLMs) and specialized tools to solve com-
                                                                                                  ate outcomes, or increasing task complexities (Xu
                                         plex tasks collaboratively (Hong et al., 2023; Gao
                                                                                                  et al., 2024). These characteristics make it essen-
                                         et al., 2024; Fang et al., 2025). By coordinating
                                         multiple agents with distinct capabilities, such as         1
                                                                                                         https://www.crewai.com/
                                             * Corresponding author.                                 2
                                                                                                         https://www.langchain.com/langgraph
tial for multi-agent systems to support workflow           • EvoAgentX integrates three optimization al-
evolution and optimization to continuously adapt             gorithms, TextGrad, AFlow, and MIPRO, to
strategies to meet task requirements and respond to          enable evolutionary workflow optimization.
varying conditions. By adjusting workflow topolo-
gies, modifying prompt templates, and choosing             • EvoAgentX provides built-in benchmarks and
the most suitable tools, MAS can iteratively refine          standardized evaluation metrics, supporting
their workflows for improved problem-solving ef-             dynamic workflow evolution that consistently
fectiveness (Zhou et al., 2024). However, most               improves performance on datasets such as
existing MAS frameworks lack mechanisms for                  HotPotQA, MBPP, and MATH, as well as on
dynamic workflow evolution or optimization. Al-              real-world benchmarks like GAIA.
though some multi-agent optimization methods like      2     Related Work
DSPy (Khattab et al., 2023) and TextGrad (Yuksek-
gonul et al., 2024) provide approaches for prompt      2.1    Multi-Agent Systems
refinement or agent orchestration, they remain frag-   Recent research on multi-agent systems (MAS)
mented and are not integrated into unified plat-       has explored how multiple language model agents
forms, making it difficult for practitioners to ap-    can collaborate to solve complex tasks by distribut-
ply and compare them consistently and effectively      ing subtasks across specialized components (Wang
across diverse tasks.                                  et al., 2024; Kapoor et al., 2024). Frameworks such
   To this end, we propose EvoAgentX, an open-         as CAMEL AI, CrewAI, and LangGraph provide
source platform designed for the automated gen-        general-purpose infrastructures that allow users to
eration and evolutionary optimization of multi-        define agents with distinct roles, specify commu-
agent workflows. As illustrated in Figure 1, EvoA-     nication protocols, and design execution logic and
gentX employs a modular architecture consist-          interaction patterns. These systems have enabled
ing of five core layers: basic components, agent,      significant progress in areas such as multi-hop rea-
workflow, evolving, and evaluation. The cen-           soning, dialogue simulation, tool-augmented rea-
tral feature of EvoAgentX is the evolving layer,       soning, and software engineering automation (Ma
which seamlessly integrates three state-of-the-art     et al., 2024). However, most existing MAS frame-
optimization algorithms, TextGrad (Yuksekgonul         works rely on hand-crafted workflows or rule-based
et al., 2024), AFlow (Zhang et al., 2024b), and        orchestration, requiring users to manually predefine
MIPRO (Opsahl-Ong et al., 2024), to iteratively        agent hierarchies, interactions, and execution strate-
refine agent prompts, tool configurations, and         gies for each task (Gao et al., 2024; Islam et al.,
workflow topologies. We evaluate EvoAgentX             2024). This places a substantial burden on users
comprehensively across diverse benchmarks, in-         and limits the scalability and adaptability of such
cluding HotPotQA for multi-hop reasoning (Yang         systems, particularly when workflows need to be
et al., 2018), MBPP for code generation (Austin        adjusted for new tasks or changing conditions. To
et al., 2021a), MATH for mathematical problem-         address this limitation, EvoAgentX introduces au-
solving (Hendrycks et al., 2021), and the GAIA         tomatic workflow generation from high-level task
benchmark for real-world multi-agent tasks (Mi-        descriptions, eliminating the need for manual work-
alon et al., 2023). Experimental results demon-        flow design and significantly reducing human effort
strate that EvoAgentX achieves substantial perfor-     in building multi-agent systems.
mance improvements through dynamic workflow
evolution, including improvements of 7.44% in          2.2    Multi-Agent Optimization
HotPotQA F1, 10.00% in MBPP pass@1, 10.00%             Recent work on multi-agent optimization aims
in MATH solve accuracy, and up to 20.00% overall       to enhance task performance by refining agent
accuracy on GAIA.                                      prompts, execution strategies, and communica-
   The contributions of our demo are as follows:       tion structures (Agarwal et al., 2024; Zhou et al.,
                                                       2025). Early studies focused on prompt optimiza-
   • We present EvoAgentX, an open-source plat-        tion, with methods such as DSPy (Khattab et al.,
     form that enables easy customization and au-      2023) and TextGrad (Yuksekgonul et al., 2024)
     tomatic generation of multi-agent workflows       demonstrating that prompt-level refinement im-
     from high-level goal descriptions, reducing       proves orchestration efficiency. In parallel, frame-
     manual efforts in system design.                  works like DyLAN (Liu et al., 2023) and Cap-
Figure 1: The framework of EvoAgentX. It illustrates the modular architecture including the basic components,
agent, workflow, evolving, and evaluation layers.

tain Agent (Song et al., 2024) explored dynamic         rithms such as TextGrad (Yuksekgonul et al., 2024),
topology adjustments through reactive modifica-         AFlow (Zhang et al., 2024b), and MIPRO (Opsahl-
tions to agent sets or communication links. A sig-      Ong et al., 2024), and built-in benchmarks with
nificant advancement was achieved when multi-           standardized evaluation metrics for systematic per-
agent topology was formalized as a search and           formance assessment. To enable these capabilities,
optimization problem. Approaches such as Aut-           as shown in Figure 1, EvoAgentX adopts a mod-
oFlow (Li et al., 2024) and GPTSwarm (Zhuge             ular architecture comprising five core layers: the
et al., 2024) defined topological search spaces us-     basic components, agent, workflow, evolving, and
ing natural language programs or computational          evaluation layers.
graphs and applied reinforcement learning to opti-
mize agent connections. Building on this, Score-        3.1      Basic Component Layer
Flow (Wang et al., 2025) and G-Designer (Zhang
et al., 2024a) introduced preference learning and       The basic components layer forms the foundation
deep generative models to produce task-adaptive         of EvoAgentX, providing essential services that
communication structures. Recent work has further       ensure the system’s stability, scalability, and exten-
unified prompt and topology optimization, as in         sibility. It simplifies infrastructure management,
ADAS (Hu et al., 2024), FlowReasoner (Gao et al.,       supporting high-level agent design and workflow
2025), and MaAS (Zhang et al., 2025b), which            construction. Core modules include configuration
jointly optimize agent configurations, prompts, and     management, logging, file handling, and storage.
execution graphs using meta-search, reinforcement       The configuration manager validates system param-
learning, or probabilistic supernets. Despite these     eters from structured files (e.g., YAML or JSON),
advances, most existing frameworks rely on frag-        while the logging module tracks system events and
mented toolchains or require manual setup, making       performance metrics. File handling components
them difficult to apply consistently across diverse     manage workflow states and agent checkpoints,
tasks. EvoAgentX addresses this gap by providing        ensuring experiment reproducibility. The storage
an integrated platform that automates multi-agent       manager supports both persistent and temporary
workflow generation and unifies optimization tech-      storage, including caching and checkpointing.
niques in a single end-to-end system.                      To further enhance the system’s flexibility and
                                                        adaptability, EvoAgentX integrates with a vari-
3   System Design
                                                        ety of LLMs through frameworks such as Open-
EvoAgentX is an open-source framework designed          Router 3 and LiteLLM 4 in the basic component
to automate the generation, execution, evaluation,      layer, enabling seamless integration of LLMs from
and evolutionary optimization of agentic work-          diverse sources.
flows. It supports automatic multi-agent workflow
generation from high-level task descriptions, seam-        3
                                                               https://openrouter.ai/
                                                           4
less integration of evolutionary optimization algo-            https://www.litellm.ai/
3.2   Agent Layer                                          The workflow layer supports both general-
                                                        purpose workflows (WorkFlowGraph) and stream-
The agent layer serves as the core functional unit of
                                                        lined linear workflows (SequentialWorkFlow-
EvoAgentX, enabling the construction of modular,
                                                        Graph). The former provides a flexible framework
intelligent entities that integrate reasoning, mem-
                                                        for explicitly defining complex task graphs, includ-
ory, and action execution capabilities in a seam-
                                                        ing custom nodes, edges, conditional branches, and
less and flexible manner. Each agent is designed
                                                        parallel execution patterns. It allows users to spec-
as a composition of a LLM, action modules, and
                                                        ify detailed task dependencies and exercise fine-
memory components, together supporting flexible,
                                                        grained control over data flow and execution logic.
context-aware decision-making and tools.
                                                        In contrast, the latter is designed for simplicity,
   At the center of the agent architecture, the LLM
                                                        automatically inferring graph connections based
is responsible for high-level reasoning, response
                                                        on task input-output dependencies and generating
generation, and context interpretation. It is spec-
                                                        nodes, agents, and edges without the need for man-
ified through direct instantiation or configuration
                                                        ual graph specification. This dual design facilitates
files and serves as the foundation for all agent op-
                                                        rapid prototyping while preserving the expressive-
erations. Actions define the operational logic of
                                                        ness needed to model complex structures.
agents. Each action encapsulates a specific task
                                                           An example in A.2 illustrates how to create a
(e.g., summarization, retrieval, API invocation) and
                                                        workflow within EvoAgentX.
consists of a prompt template, input-output format
specifications, and optional tool integrations. For-    3.4   Evolving Layer
mally, an agent ai is represented as:
                                                        The evolving layer of EvoAgentX consists of three
                                   (j)                  core components: agent optimizer, workflow op-
        ai = ⟨LLMi , Memi , {Acti }M
                                   j=1 ⟩,        (1)
                                                        timizer, and memory optimizer. These optimizers
                                                        provide a unified mechanism for iteratively refin-
where Memi denotes the memory module, and
   (j)                                                  ing agent configurations, workflow topologies, and
Acti denotes the set of action components.              memory management strategies. This architecture
  An example in A.1 illustrates how to create an        enables the system to dynamically adapt to chang-
agent within EvoAgentX.                                 ing task requirements, optimize multi-agent coordi-
                                                        nation, and improve overall performance.
3.3   Workflow Layer
                                                           (1) The agent optimizer aims to refine agent
The workflow layer is another core component of         prompt templates, tool configurations, and action
EvoAgentX, supporting the construction, orchestra-      strategies to enhance each agent’s performance
tion, and execution of multi-agent workflows in a       across diverse tasks. Formally, for an agent ai
structured and flexible manner. It provides a formal    parameterized by its prompt Prompti and configu-
representation for capturing task dependencies, ex-     ration θi , the optimizer seeks to compute
ecution flows, and communication between agents.
                                                                (t+1)      (t+1)                (t)   (t)
Each workflow is modeled as a directed graph:           (Prompti        , θi  ) = Oagent (Prompti , θi , E),
                                                                                                         (3)
                   W = (V, E),                   (2)    where Oagent (·) denotes the agent-level optimiza-
                                                        tion operator that updates prompts and configu-
where V denotes the set of nodes (tasks) and E rep-     rations based on evaluation feedback, and E de-
resents directed edges encoding dependencies and        notes evaluation feedback. The TextGrad (Yuk-
data flow between tasks. Each node v ∈ V corre-         sekgonul et al., 2024) and MIPRO (Opsahl-Ong
sponds to a WorkFlowNode, defining a specific task,     et al., 2024) optimizers are employed for agent op-
its inputs, outputs, associated agents, and execution   timization, jointly applying gradient-based prompt
status (PENDING, RUNNING, COMPLETED, or FAILED).        tuning, in-context learning, and preference-guided
Nodes can encapsulate either a set of agents, allow-    refinement to iteratively align prompts, tool con-
ing dynamic selection of optimal actions during         figurations, and agent outputs with task-specific
execution, or an ActionGraph specifying an ex-          objectives based on the performance signal.
plicit sequence of operations. Edges (vi , vj ) ∈ E        (2) The workflow optimizer focuses on improv-
capture task dependencies, execution order, and         ing task decomposition and execution flow by ad-
optional priority weights for scheduling.               justing the structure of the workflow graph W =
Table 1: Statistics of different benchmarks. We denote                         Table 2: Performance comparison across different
Question Answering and Natural Questions as QA and                             benchmarks. Bold indicates the best performance.
NQ, respectively.
                                                                                              HotPotQA      MBPP       MATH
 Task                     Dataset Name            # Train   # Dev     # Test       Method
                                                                                               (F1%)     (Pass@1 %)   (Solve %)
 QA                       NQ                      79,168    8,757      3,610
 Multi-Hop QA             HotPotQA                90,447    7,405          /
 Math                     GSM8K                    7,473        /      1,319
                                                                                   Original    63.58       69.00        66.00
 Math                     MATH                     7,500        /      5,000       TextGrad    71.02       71.00        76.00
 Code Generation          HumanEval                    /        /        164
 Code Generation          MBPP                         /        /        427
                                                                                   AFlow       65.09       79.00        71.00
 Code Generation          LiveCodeBench (v1∼v5)        /        /   400∼880        MIPRO       69.16       68.00        72.30
 Code Execution           LiveCodeBench                /        /        479
 Test Output Prediction   LiveCodeBench                /        /        442
                                                                               reasoning and generation capabilities of large lan-
(V, E). Formally, its objective is to compute                                  guage models to deliver flexible and context-aware
                                                                               evaluations. It supports qualitative assessments,
               W (t+1) = Oworkflow (W (t) , E),                          (4)
                                                                               consistency checking, and dynamic criteria that are
where Oworkflow (·) denotes the workflow-level op-                             not easily captured by static metrics.
timization operator that updates the graph struc-                                Formally, given a workflow W and dataset D,
ture based on evaluation feedback, and E denotes                               the evaluation process is defined as
evaluation feedback. The SEW (Liu et al., 2025)
and AFlow (Zhang et al., 2024b) optimizers are                                                   P = T (W, D),                  (6)
employed for workflow optimization, iteratively
restructuring workflow graphs by reordering nodes,                             where T (·) maps workflow executions to aggre-
modifying dependencies, and exploring alternative                              gated performance metrics P. The design supports
execution strategies guided by the task performance                            both WorkFlowGraph and ActionGraph structures,
signal and convergence criteria.                                               allowing evaluation at various abstraction levels.
   (3) The memory optimizer remains under active
development. Its objective is to provide structured,                           4     Experiments
persistent memory modules Mi that enable selec-                                We evaluate EvoAgentX across three tasks: (1)
tive retention, dynamic pruning, and priority-based                            Evolution Algorithms, which optimize agent con-
retrieval (Zeng et al., 2024). Formally, it aims to                            figurations and workflow topologies to improve
compute                                                                        performance; (2) Applications, where EvoAgentX
                    (t+1)                          (t)                         is applied to enhance multi-agent systems on real-
               Mi            = Omemory (Mi , E),                         (5)
                                                                               world benchmarks; and (3) Case Study, demonstrat-
where Omemory (·) denotes the memory-level opti-                               ing EvoAgentX’s capability to optimize workflows
mization operator that updates the agent’s memory                              and enhance agent performance through practical
module based on evaluation feedback, and E de-                                 examples.
notes evaluation feedback.
                                                                               4.1    Evolution Algorithms
  An example in A.3 demonstrates how to use the
optimizer within EvoAgentX.                                                    Experimental Settings. We evaluate EvoAgentX’s
                                                                               evolutionary optimization capabilities by applying
3.5     Evaluation Layer                                                       three integrated algorithmsm, TextGrad, MIPRO,
The evaluation layer of EvoAgentX provides a mod-                              and AFlow, to iteratively refine agent prompts,
ular and extensible framework for systematically                               tool configurations, and workflow topologies, using
assessing workflow performance across tasks and                                metrics such as F1 score for multi-hop reasoning,
benchmarks. It integrates two complementary com-                               pass@1 accuracy for code generation, and solve
ponents: (1) the task-specific evaluator and the                               rate for mathematical problem solving.
LLM-based evaluator. The task-specific evaluator                                  Datasets. We assess EvoAgentX on HotPotQA
computes domain-relevant metrics by comparing                                  for multi-hop question answering requiring com-
workflow outputs against ground truth labels, sup-                             positional reasoning (Yang et al., 2018), MBPP
porting validation on datasets such as HotPotQA,                               for Python code generation from natural language
MBPP, and MATH. More details about the bench-                                  descriptions(Austin et al., 2021b), and MATH
marks provided in EvoAgentX are shown in Ta-                                   for solving high-school level mathematical prob-
ble 1; (2) the LLM-based evaluator leverages the                               lems (Hendrycks et al., 2021).
           (a) Performance of Open Deep Research.                       (b) Performance of OWL Agent.

       Figure 2: Performance improvements of Open Deep Research and OWL Agent on the GAIA benchmark.

   Results Analysis. As shown in Table 2, EvoA-             real-world multi-agent systems through automated
gentX’s optimization algorithms consistently en-            prompt and topology optimization.
hance performance across all benchmarks. Specifi-
cally, TextGrad substantially improves multi-hop            4.3    Case Study
reasoning, increasing the HotPotQA F1 score from            We present a case study to illustrate the practical ap-
63.58% to 71.02%. AFlow significantly boosts                plication of EvoAgentX in refining agent prompts
code generation accuracy, raising MBPP pass@1               and workflow configurations within existing multi-
from 69.00% to 79.00%. Similarly, TextGrad                  agent systems, including examples from AFlow,
strengthens mathematical reasoning, improving the           TextGrad, and MIPRO. More detailed analysis and
MATH solve rate from 66.00% to 76.00%. These                results are presented in Appendix A.4.
results demonstrate the EvoAgentX can effectively
refine multi-agent workflow topologies to align             5     Conclusion
with task-specific objectives across domains.               We present EvoAgentX, an open-source platform
                                                            that automates the generation, execution, evalua-
4.2      Applications
                                                            tion and optimization of multi-agent workflows. It
Experimental Settings. We apply EvoAgentX to                addresses key limitations of existing frameworks by
optimize existing multi-agent systems on a real-            eliminating the need for manual workflow design
world benchmark. Specifically, We select two                and providing support for dynamic, task-specific
representative open-source frameworks from the              optimization. By integrating multiple optimiza-
GAIA leaderboard (Mialon et al., 2023), Open                tion algorithms, including TextGrad, AFlow, and
Deep Research 5 and OWL 6 , and refine their agent          MIPRO, EvoAgentX enables the iterative refine-
prompts and workflow configurations using EvoA-             ment of agent prompts, tool configurations, and
gentX, evaluating performance based on accuracy,            workflow topologies with minimal manual inter-
which measures the correctness of generated an-             vention. Experiments on diverse benchmarks, such
swers against the ground truth.                             as HotPotQA, MBPP, MATH and GAIA, demon-
   Results Analysis. As shown in Figure 2, EvoA-            strate that EvoAgentX consistently achieves sub-
gentX significantly improves the performance of             stantial performance improvements in multi-hop
both Open Deep Research and OWL across all eval-            reasoning, code generation, mathematical problem
uation levels on the GAIA benchmark. For Open               solving, and real-world multi-agent applications. In
Deep Research, the overall accuracy increases by            the future, we will extend EvoAgentX with more
18.41%, with notable improvements of 20.00% at              optimization algorithms, richer tool integration,
Level 1, 8.71% at Level 2, and 7.69% at Level 3.            and long-term memory to further enhance agent
Similarly, OWL achieves an overall accuracy im-             adaptability and contextual awareness. We also
provement of 20.00%, driven by gains of 28.57%              plan to explore advanced evolution strategies (Fang
at Level 1, 10.00% at Level 2, and a remark-                et al., 2025), including MASS (Zhou et al., 2025),
able 100.00% at Level 3. These results demon-               AlphaEvolve (Novikov et al., 2025), and Darwin
strate the effectiveness of EvoAgentX in enhancing          Gödel Machine (Zhang et al., 2025c), to advance
   5
       https://github.com/langchain-ai/open_deep_research   the strategies of multi-agent optimization.
   6
       https://github.com/camel-ai/owl
References                                                   autonomous agents for desktop and web. In Euro-
                                                             pean Conference on Computer Vision, pages 161–
Eshaan Agarwal, Vivek Dani, Tanuja Ganu, and Ak-             178. Springer.
  shay Nambi. 2024. Promptwizard: Task-aware
  agent-driven prompt optimization framework. arXiv        Omar Khattab, Arnav Singhvi, Paridhi Maheshwari,
  preprint arXiv:2405.18369.                                Zhiyuan Zhang, Keshav Santhanam, Sri Vard-
                                                            hamanan, Saiful Haq, Ashutosh Sharma, Thomas T
Jacob Austin, Augustus Odena, Maxwell Nye, Maarten          Joshi, Hanna Moazam, and 1 others. 2023.
   Bosma, Henryk Michalewski, David Dohan, Ellen            Dspy: Compiling declarative language model calls
   Jiang, Carrie Cai, Michael Terry, Quoc Le, and 1         into self-improving pipelines.   arXiv preprint
   others. 2021a. Program synthesis with large language     arXiv:2310.03714.
   models. arXiv preprint arXiv:2108.07732.
                                                           Guohao Li, Hasan Hammoud, Hani Itani, Dmitrii
Jacob Austin, Augustus Odena, Maxwell Nye, Maarten           Khizbullin, and Bernard Ghanem. 2023. Camel:
   Bosma, Henryk Michalewski, David Dohan, Ellen             Communicative agents for" mind" exploration of
   Jiang, Carrie Cai, Michael Terry, Quoc Le, and 1 oth-     large language model society. Advances in Neural
   ers. 2021b. Program synthesis with large language         Information Processing Systems, 36:51991–52008.
   models. arXiv preprint arXiv:2108.07732.
                                                           Zelong Li, Shuyuan Xu, Kai Mei, Wenyue Hua, Bal-
Jinyuan Fang, Yanwen Peng, Xi Zhang, Yingxu Wang,
                                                             aji Rama, Om Raheja, Hao Wang, He Zhu, and
   Xinhao Yi, Guibin Zhang, Yi Xu, Bin Wu, Siwei
                                                             Yongfeng Zhang. 2024. Autoflow: Automated work-
   Liu, Zihao Li, and 1 others. 2025. A comprehensive
                                                             flow generation for large language model agents.
   survey of self-evolving ai agents: A new paradigm
                                                             arXiv preprint arXiv:2407.12821.
   bridging foundation models and lifelong agentic sys-
   tems. arXiv preprint arXiv:2508.07407.
                                                           Siwei Liu, Jinyuan Fang, Han Zhou, Yingxu Wang, and
Dawei Gao, Zitao Li, Xuchen Pan, Weirui Kuang, Zhi-          Zaiqiao Meng. 2025. Sew: Self-evolving agentic
  jian Ma, Bingchen Qian, Fei Wei, Wenhao Zhang,             workflows for automated code generation. arXiv
  Yuexiang Xie, Daoyuan Chen, and 1 others. 2024.            preprint arXiv:2505.18646.
  Agentscope: A flexible yet robust multi-agent plat-
  form. arXiv preprint arXiv:2402.14034.                   Zijun Liu, Yanzhe Zhang, Peng Li, Yang Liu, and Diyi
                                                              Yang. 2023. Dynamic llm-agent network: An llm-
Hongcheng Gao, Yue Liu, Yufei He, Longxu Dou, Chao            agent collaboration framework with agent team opti-
  Du, Zhijie Deng, Bryan Hooi, Min Lin, and Tianyu            mization. arXiv preprint arXiv:2310.02170.
  Pang. 2025. Flowreasoner: Reinforcing query-level
  meta-agents. arXiv preprint arXiv:2504.15257.            Chang Ma, Junlei Zhang, Zhihao Zhu, Cheng Yang,
                                                             Yujiu Yang, Yaohui Jin, Zhenzhong Lan, Lingpeng
Dan Hendrycks, Collin Burns, Saurav Kadavath, Akul           Kong, and Junxian He. 2024. Agentboard: An analyt-
  Arora, Steven Basart, Eric Tang, Dawn Song, and Ja-        ical evaluation board of multi-turn llm agents. arXiv
  cob Steinhardt. 2021. Measuring mathematical prob-         preprint arXiv:2401.13178.
  lem solving with the math dataset. arXiv preprint
  arXiv:2103.03874.                                        Grégoire Mialon, Clémentine Fourrier, Thomas Wolf,
                                                             Yann LeCun, and Thomas Scialom. 2023. Gaia: a
Sirui Hong, Xiawu Zheng, Jonathan Chen, Yuheng               benchmark for general ai assistants. In The Twelfth
   Cheng, Jinlin Wang, Ceyao Zhang, Zili Wang, Steven        International Conference on Learning Representa-
   Ka Shing Yau, Zijuan Lin, Liyang Zhou, and 1              tions.
   others. 2023. Metagpt: Meta programming for
   multi-agent collaborative framework. arXiv preprint     Alexander Novikov, Ngân Vũ, Marvin Eisenberger,
   arXiv:2308.00352.                                         Emilien Dupont, Po-Sen Huang, Adam Zsolt Wag-
                                                             ner, Sergey Shirobokov, Borislav Kozlovskii, Fran-
Shengran Hu, Cong Lu, and Jeff Clune. 2024. Au-              cisco JR Ruiz, Abbas Mehrabian, and 1 others. 2025.
  tomated design of agentic systems. arXiv preprint          AlphaEvolve: A coding agent for scientific and algo-
  arXiv:2408.08435.                                          rithmic discovery. arXiv preprint arXiv:2506.13131.

Md Ashraful Islam, Mohammed Eunus Ali, and                 Krista Opsahl-Ong, Michael J Ryan, Josh Purtell, David
 Md Rizwan Parvez. 2024. Mapcoder: Multi-agent               Broman, Christopher Potts, Matei Zaharia, and Omar
 code generation for competitive problem solving. In         Khattab. 2024. Optimizing instructions and demon-
 Proceedings of the 62nd Annual Meeting of the As-           strations for multi-stage language model programs.
 sociation for Computational Linguistics (Volume 1:          arXiv preprint arXiv:2406.11695.
 Long Papers), pages 4912–4944.
                                                           Juanming Shi, Qinglang Guo, Yong Liao, and Shenglin
Raghav Kapoor, Yash Parag Butala, Melisa Russak,             Liang. 2024. Legalgpt: Legal chain of thought for the
  Jing Yu Koh, Kiran Kamble, Waseem AlShikh, and             legal large language model multi-agent framework.
  Ruslan Salakhutdinov. 2024. Omniact: A dataset             In International Conference on Intelligent Comput-
  and benchmark for enabling multimodal generalist           ing, pages 25–37. Springer.
Linxin Song, Jiale Liu, Jieyu Zhang, Shaokun Zhang,       Guibin Zhang, Yanwei Yue, Xiangguo Sun, Guancheng
  Ao Luo, Shijian Wang, Qingyun Wu, and Chi                 Wan, Miao Yu, Junfeng Fang, Kun Wang, Tian-
  Wang. 2024. Adaptive in-conversation team build-          long Chen, and Dawei Cheng. 2024a. G-designer:
  ing for language model agents. arXiv preprint             Architecting multi-agent communication topolo-
  arXiv:2405.19425.                                         gies via graph neural networks. arXiv preprint
                                                            arXiv:2410.11782.
Xunzhu Tang, Kisub Kim, Yewei Song, Cedric Lothritz,
  Bei Li, Saad Ezzini, Haoye Tian, Jacques Klein, and     Jenny Zhang, Shengran Hu, Cong Lu, Robert Lange,
  Tegawendé F Bissyandé. 2024. Codeagent: Au-               and Jeff Clune. 2025c. Darwin godel machine: Open-
  tonomous communicative agents for code review.            ended evolution of self-improving agents. arXiv
  arXiv preprint arXiv:2402.02172.                          preprint arXiv:2505.22954.

Jize Wang, Ma Zerun, Yining Li, Songyang Zhang,           Jiayi Zhang, Jinyu Xiang, Zhaoyang Yu, Fengwei Teng,
   Cailian Chen, Kai Chen, and Xinyi Le. 2024. Gta:          Xionghui Chen, Jiaqi Chen, Mingchen Zhuge, Xin
   a benchmark for general tool agents. In The Thirty-       Cheng, Sirui Hong, Jinlin Wang, and 1 others. 2024b.
   eight Conference on Neural Information Processing         Aflow: Automating agentic workflow generation.
   Systems Datasets and Benchmarks Track.                    arXiv preprint arXiv:2410.10762.

Yinjie Wang, Ling Yang, Guohao Li, Mengdi Wang,           Han Zhou, Xingchen Wan, Ruoxi Sun, Hamid Palangi,
  and Bryon Aragam. 2025. Scoreflow: Mastering llm          Shariq Iqbal, Ivan Vulić, Anna Korhonen, and Ser-
  agent workflows via score-based preference optimiza-      can Ö Arık. 2025. Multi-agent design: Optimizing
  tion. arXiv preprint arXiv:2502.04306.                    agents with better prompts and topologies. arXiv
                                                            preprint arXiv:2502.02533.
Yihang Xiao, Jinyi Liu, Yan Zheng, Xiaohan Xie, Jianye
  Hao, Mingzhi Li, Ruitao Wang, Fei Ni, Yuxiao Li,        Wangchunshu Zhou, Yixin Ou, Shengwei Ding, Long
  Jintian Luo, and 1 others. 2024. Cellagent: An llm-      Li, Jialong Wu, Tiannan Wang, Jiamin Chen, Shuai
  driven multi-agent framework for automated single-       Wang, Xiaohua Xu, Ningyu Zhang, and 1 oth-
  cell data analysis. arXiv preprint arXiv:2407.09811.     ers. 2024. Symbolic learning enables self-evolving
                                                           agents. arXiv preprint arXiv:2406.18532.
Yao Xu, Shizhu He, Jiabei Chen, Zihao Wang, Yangqiu
                                                          Mingchen Zhuge, Wenyi Wang, Louis Kirsch,
  Song, Hanghang Tong, Guang Liu, Kang Liu,
                                                            Francesco Faccio, Dmitrii Khizbullin, and Jürgen
  and Jun Zhao. 2024. Generate-on-graph: Treat
                                                            Schmidhuber. 2024. Gptswarm: Language agents
  llm as both agent and kg in incomplete knowl-
                                                            as optimizable graphs. In Forty-first International
  edge graph question answering. arXiv preprint
                                                            Conference on Machine Learning.
  arXiv:2404.14741.

Zhilin Yang, Peng Qi, Saizheng Zhang, Yoshua Ben-
  gio, William W Cohen, Ruslan Salakhutdinov, and
  Christopher D Manning. 2018. Hotpotqa: A dataset
  for diverse, explainable multi-hop question answer-
  ing. arXiv preprint arXiv:1809.09600.

Siyu Yuan, Kaitao Song, Jiangjie Chen, Xu Tan, Dong-
   sheng Li, and Deqing Yang. 2024. Evoagent: To-
  wards automatic multi-agent generation via evolution-
   ary algorithms. arXiv preprint arXiv:2406.14228.

Mert Yuksekgonul, Federico Bianchi, Joseph Boen,
 Sheng Liu, Zhi Huang, Carlos Guestrin, and James
 Zou. 2024. Textgrad: Automatic" differentiation" via
 text. arXiv preprint arXiv:2406.07496.

Ruihong Zeng, Jinyuan Fang, Siwei Liu, and Zaiqiao
  Meng. 2024. On the structural memory of llm agents.
  arXiv preprint arXiv:2412.15266.

Guibin Zhang, Kaijie Chen, Guancheng Wan, Heng
  Chang, Hong Cheng, Kun Wang, Shuyue Hu, and Lei
  Bai. 2025a. Evoflow: Evolving diverse agentic work-
  flows on the fly. arXiv preprint arXiv:2502.07373.

Guibin Zhang, Luyang Niu, Junfeng Fang, Kun Wang,
  Lei Bai, and Xiang Wang. 2025b. Multi-agent archi-
  tecture search via agentic supernet. arXiv preprint
  arXiv:2502.04180.
A     Appendix                                          the agents responsible for executing each task. The
                                                        workflow is executed by providing the necessary
A.1    Creating a Simple Agent in EvoAgentX
                                                        inputs, and the results are collected as outputs.
In EvoAgentX, a simple agent can be created                The following code illustrates the process of cre-
using the CustomizeAgent class, which enables           ating and using a simple workflow in EvoAgentX,
the quick configuration of agents with a specific       where the workflow includes two tasks: "Planning,"
prompt. To create such an agent, the first step is to   in which the agent creates a detailed implementa-
configure the large language model (LLM) that will      tion plan for a given problem, and "Coding," in
be used by the agent. This is done by defining the      which the agent implements the solution based on
LLM settings, such as the model type and API key,       the plan. The workflow is then executed with a
using the OpenAILLMConfig class. After configur-        specified problem, and the results are retrieved as
ing the LLM, the agent is instantiated by specifying    outputs, with the content of each task’s result ex-
its name, description, and prompt, which defines        tracted and displayed sequentially.
the task the agent will perform.
   The following code demonstrates the process          import os
                                                        from dotenv import load_dotenv
of creating and using a simple agent in EvoA-           from evoagentx . workflow import
gentX, where the agent is tasked with printing              SequentialWorkFlowGraph
                                                        from evoagentx . agents import
"hello world." The agent is then executed, and the          AgentManager
result is retrieved as a message object, with the       from evoagentx . models import
content of the response extracted and displayed.            OpenAILLMConfig , OpenAILLM

from evoagentx . models import                          # Load environment variables
    OpenAILLMConfig                                     load_dotenv ()
from evoagentx . agents import                          OPENAI_API_KEY = os . getenv ("
    CustomizeAgent                                          OPENAI_API_KEY ")

# Configure LLM                                         # Configure the LLM
openai_config = OpenAILLMConfig (                       llm_config = OpenAILLMConfig ( model =
    model = " gpt -4o - mini " ,                        " gpt -4o - mini " , openai_key = OPENAI_API_KEY
    openai_key =" YOUR_API_KEY " ,                           , stream = True )
    stream = True                                       llm = OpenAILLM ( llm_config )
)
                                                        # Define tasks in the sequential
# Create a simple agent                                     workflow
first_agent = CustomizeAgent (                          tasks = [
    name = " FirstAgent " ,                                 {
    description ="A simple agent that                           " name ": " Planning " ,
        prints ' hello world '" ,                               " description ": " Create a
    prompt =" Print ' hello world '" ,                               detailed plan for code
    llm_config = openai_config                                       generation " ,
)                                                               " inputs ": [{ " name ": " problem " , "
                                                                     type ": " str " , " required ":
# Execute the agent                                                  True }] ,
message = first_agent ()                                        " outputs ": [{ " name ": " plan " , "
print ( f " Response from { first_agent . name                       type ": " str " , " required ":
    }: { message . content . content }")                             True }] ,
                                                                " prompt ": " You are a software
   This approach showcases how a basic agent can                     architect . Create a detailed
be constructed and executed with minimal configu-                      implementation plan for the
                                                                       given problem .\ n\ nProblem :
ration in EvoAgentX.                                                 { problem }" ,
                                                                " parse_mode ": " str "
A.2    Creating a Simple Workflow in                        },
       EvoAgentX                                            {
                                                                " name ": " Coding " ,
In EvoAgentX, workflows enable multiple agents                  " description ": " Implement the
to collaborate sequentially on tasks. A basic se-                    code based on the plan " ,
                                                                " inputs ": [{ " name ": " problem " , "
quential workflow involves defining tasks, each                      type ": " str " , " required ":
with a name, description, input-output specifica-                    True }] ,
tions, and a prompt. To create such a workflow,                 " outputs ": [{ " name ": " code " , "
                                                                     type ": " str " , " required ":
the SequentialWorkFlowGraph class is used to                         True }] ,
define and link tasks. An agent manager oversees                " prompt ": " You are a developer .
               Implement the code based on            flow and the executor_llm for executing the tasks.
               the provided plan .\ n\                The optimizer is run with a benchmark (e.g., the Hu-
               nProblem : { problem }\
               nImplementation Plan : { plan }        manEval benchmark), and the results are retrieved
               ",                                     as outputs, with each optimization step and its cor-
          " parse_mode ": " str "                     responding result displayed sequentially.
     }
]                                                     import os
                                                      from dotenv import load_dotenv
# Create the sequential workflow graph                from evoagentx . optimizers import
graph = SequentialWorkFlowGraph ( goal =                  AFlowOptimizer
" Generate code to solve programming                  from evoagentx . models import
     problems " , tasks = tasks )                         LiteLLMConfig , LiteLLM ,
                                                          OpenAILLMConfig , OpenAILLM
# Initialize the agent manager and add                from evoagentx . benchmark import
     agents                                               AFlowHumanEval
agent_manager = AgentManager ()
agent_manager . add_agents_from_workflow              # Load environment variables
( graph , llm_config = llm_config )                   load_dotenv ()
                                                      OPENAI_API_KEY = os . getenv ("
# Create the workflow instance                            OPENAI_API_KEY ")
workflow = WorkFlow ( graph = graph ,                 ANTHROPIC_API_KEY = os . getenv ("
    agent_manager = agent_manager , llm = llm             ANTHROPIC_API_KEY ")
    )
                                                      # Configure LLMs
# Execute the workflow with inputs                    claude_config = LiteLLMConfig ( model =
output = workflow . execute ( inputs ={ "             " anthropic /
    problem ": " Write a function to find             claude -3 -5 - sonnet -20240620 " ,
    the longest palindromic substring in                   anthropic_key = ANTHROPIC_API_KEY )
     a given string ." })                             optimizer_llm = LiteLLM ( config =
                                                           claude_config )
print ( " Workflow completed !")
print ( " Workflow output :\ n" , output )            openai_config = OpenAILLMConfig ( model ="
                                                          gpt -4o - mini " , openai_key =
  This example demonstrates how a simple se-              OPENAI_API_KEY )
quential workflow can be created and executed in      executor_llm = OpenAILLM ( config =
                                                          openai_config )
EvoAgentX, where agents collaborate in a defined
sequence to accomplish a task.                        # Initialize the benchmark
                                                      humaneval = AFlowHumanEval ()
A.3 A Simple Example about using Optimizer
                                                      # Set up the optimizer
    within EvoAgentX                                  optimizer = AFlowOptimizer (
In EvoAgentX, the AFlow optimizer optimizes               graph_path =
                                                          " examples / aflow / code_generation " , #
multi-agent workflows for tasks like code gener-                Path to the initial workflow
ation. To use the optimizer, the first step is con-            graph
figuring the LLMs for both optimization and ex-           optimized_path =
                                                          " examples /
ecution, one for optimizing the workflow (e.g.,           aflow / humaneval / optimized " , # Path
Claude 3.5 Sonnet) and one for task execution                  to save optimized workflows
(e.g., GPT-4o-mini). The task configuration speci-        optimizer_llm = optimizer_llm , # LLM
                                                               for optimization
fies operators (e.g., Custom, CustomCodeGenerate,         executor_llm = executor_llm , # LLM
ScEnsemble), and the workflow is created using the             for execution
                                                          validation_rounds =3 , # Number of
SequentialWorkFlowGraph class. The optimizer                   validation rounds
is initialized with the paths to the workflow, LLM        eval_rounds =3 , # Number of
configurations, and optimization parameters.                   evaluation rounds
                                                          max_rounds =20 , # Maximum
   The following code demonstrates the process of              optimization rounds
creating and using an AFlow (Zhang et al., 2024b)         task_config =
optimizer in EvoAgentX, where the optimizer re-           EXPERIMENTAL_CONFIG [" humaneval "] #
                                                               Task configuration
fines a multi-agent workflow for code generation.     )
The optimizer is configured with specific settings,
including the selection of LLMs for both optimiza-    # Optimize and test the workflow
                                                      optimizer . optimize ( humaneval )
tion and execution. The process begins by config-     optimizer . test ( humaneval )
uring the optimizer_llm for optimizing the work-
   This illustrates how EvoAgentX dynamically op-
timizes workflows to improve performance through
                                                     Problem , Analysis , and Code Solution : " "
multiple evaluation rounds.                              "

A.4     Case study                                   FORMAT_ANSWER_PROMPT = r"""
A.4.1 AFlow for Workflow Optimization                Given the problem and its solution ,
In this task, we aim to enhance the efficiency and       extract the final numerical answer
                                                         and format it in a box using LaTeX
effectiveness of multi-agent workflows for mathe-        notation \ boxed {}. Ensure the answer
matical problem-solving by optimizing workflows           is accurate and properly formatted .
using AFlow, as shown in the Example 1 and Ex-
                                                     Problem and Solution : """
ample 2.
   The initial workflow used a basic agent con-      class Workflow :
figuration to solve mathematical problems with a
                                                        def __init__ (
simple prompt. After optimization with AFlow                self ,
within EvoAgentX, the workflow was significantly            name : str ,
                                                            llm_config : LLMConfig ,
enhanced by incorporating detailed problem anal-            benchmark : Benchmark
ysis, Python code generation, and solution refine-      ):
ment through an ensemble approach. The workflow             self . name = name
                                                            self . llm = create_llm_instance (
now involves multiple agents for problem analy-                 llm_config )
sis, code generation, and solution refinement, im-          self . benchmark = benchmark
proving both accuracy and clarity. This optimiza-           self . custom = operator . Custom (
                                                                self . llm )
tion results in a more comprehensive and precise            self . programmer = operator .
problem-solving process.                                        Programmer ( self . llm )
                                                            self . sc_ensemble = operator .
class Workflow :
                                                                ScEnsemble ( self . llm )
      def __init__ (
                                                        async def __call__ ( self , problem : str
          self ,
                                                            ):
          name : str ,
                                                            """
          llm_config : LLMConfig ,
                                                            Implementation of the workflow
          benchmark : Benchmark
                                                            """
      ):
                                                            analysis = await self . programmer (
          self . name = name
                                                                problem = problem , analysis ="
          self . llm = create_llm_instance (
                                                                Analyze the math problem and
              llm_config )
                                                                provide a step -by - step
          self . benchmark = benchmark
                                                                approach to solve it .")
          self . custom = operator . Custom (
              self . llm )
                                                            code_solution = await self .
                                                                programmer ( problem = problem ,
      async def __call__ ( self , problem : str
                                                                analysis =f" Generate Python
          ):
                                                                code to solve this problem : {
                                                                problem }")
          """
          Implementation of the workflow
                                                            solutions = []
          """
                                                            for _ in range (3) :
                                                                solution = await self . custom (
          solution = await self . custom (
                                                                    input = problem + f"\
              input = problem , instruction =
                                                                    nAnalysis : { analysis ['
              prompt_custom .
                                                                    output ']}\ nCode Solution :
          SOLVE_MATH_PROBLEM_PROMPT )
                                                                     { code_solution [' output
                                                                    ']} " , instruction =
          return solution [ ' response ']
                                                                prompt_custom .
   Example 1: The workflow before optimization.                 SOLVE_MATH_PROBLEM_PROMPT )
                                                                solutions .
SOLVE_MATH_PROBLEM_PROMPT = r"""                                append ( solution [ ' response '])
Given the math problem , its analysis ,
    and a Python code solution , provide                    best_solution = await self .
    a detailed step -by - step solution .                   sc_ensemble ( solutions = solutions ,
    Ensure your explanation is clear and                        problem = problem )
     thorough . If the code solution is
    relevant , incorporate its logic into                   final_answer = await self . custom (
     your explanation .                                         input =f" Problem : { problem }\
             nSolution : { best_solution ['
             response ']} " , instruction =            Solve the problem using the most direct
         prompt_custom .                                   and appropriate mathematical
             FORMAT_ANSWER_PROMPT )                        methodologies , ensuring each
                                                           calculation step is accurate .
         return final_answer [ ' response ']               Clearly explain the reasoning behind
                                                            each step , enhancing understanding
Example 2: The workflow after AFlow optimization.          by providing brief explanations of
                                                           why specific mathematical properties
                                                            or methods are applicable .
A.4.2 TextGrad for Prompt Optimization
In this task, we aim to improve the efficiency and
                                                       Maintain a smooth and coherent logical
effectiveness of multi-agent workflows for math-           flow throughout the solution , using
ematical problem-solving by optimizing prompts             transitional phrases to connect
using TextGrad, as demonstrated in Example 5 and           different parts of the problem -
                                                           solving process . Where applicable ,
Example 6.                                                 compare alternative methods to solve
   The initial prompt employed a minimalistic in-           the problem , discussing the
struction, directing the agent to solve mathemat-          benefits of each approach to provide
                                                            a comprehensive understanding .
ical problems by simply providing the final an-
swer in a boxed format. Following optimization
                                                       Encourage the use of visual aids , such
with TextGrad within EvoAgentX, the prompt was             as diagrams or charts , to illustrate
substantially refined to support a structured, step-        complex concepts and enhance
by-step reasoning process. The enhanced prompt             comprehension when necessary .
                                                           Explicitly state and verify any
guides the agent to assess problem complexity, ap-         assumptions made during the problem -
ply appropriate mathematical principles, and gener-        solving process , clarifying why
ate executable Python code. It further emphasizes          certain methodologies are chosen .
logical coherence, justification of each solution
step, and the use of explanatory transitions to en-    Conclude with a verification step to
hance interpretability. These improvements lead to         confirm the solution 's correctness ,
                                                           and present the final answer in a
increased solution accuracy and significantly im-          consistent format , such as \\ boxed {{
prove the clarity and transparency of the reasoning        answer }}. Ensure that the final
                                                           expression is in its simplest form
process.                                                   and that all calculations are
"""                                                        accurate and justified .
Answer the math question . The answer
    should be in box format , e.g., \\
    boxed {{123}}\ n                                   Problem : < input >{ problem } </ input >
"""
    Example 3: The prompt before optimization.         """
                                                       Example 4: The prompt after TextGrad optimization.
"""
Begin by assessing the complexity of the
     math problem to determine the
    appropriate level of detail required               A.4.3   MIPRO for Prompt Optimization
    . For complex problems , provide a
    brief introduction to set the                      In this task, we aim to improve the efficiency and
    context and explain the relevance of               effectiveness of multi-agent workflows for math-
     key mathematical concepts . For                   ematical problem-solving by optimizing prompts
    simpler problems , focus on
    delivering a direct and concise                    using MIPRO, as demonstrated in Example 5 and
    solution .                                         Example 6.
                                                          The initial prompt was designed to provide a
Identify and apply relevant mathematical               mathematical solution in a simple boxed format,
     properties or theorems that can                   without elaborating on the solution steps or offer-
    simplify the problem - solving process
    , such as the arithmetic sequence                  ing detailed explanations. Following optimization
    property . Prioritize methods that                 with MIPRO within EvoAgentX, the prompt was
    offer a concise and efficient                      significantly improved to guide the agent through a
    solution , minimizing unnecessary
    steps while maintaining clarity .                  comprehensive, step-by-step solution process. The
                                                       enhanced prompt now incorporates intermediate
steps, clear explanations of relevant mathemati-       Output :
cal concepts, and a thorough breakdown of the          We begin by converting $682_ {10} $ into
                                                            base -6. We see that $6 ^3=216 $ is the
problem-solving approach. Each step is carefully             largest power of 6 that is less
articulated, ensuring a deeper understanding of the         than 682 , and that $3 \ cdot216 =648 $
solution. This optimization not only improves the           is the largest multiple of 216 that
                                                            is less than 682. This leaves us
accuracy of the solution but also enhances the clar-        with a remainder of $682 -648=34 $ ,
ity and transparency of the reasoning process.              which we can express as $5 \ cdot6
                                                            ^1+4\ cdot6 ^0 $. So , $682_ {10}=3\ cdot6
"""                                                         ^3+0\ cdot6 ^2+
Answer the math question . The answer                  5\ cdot {6^1}+4\ cdot6 ^0=3054 _6$ . The first
    should be in box format , e.g., \\                       and last digits are 3 and 4,
    boxed {{123}}\ n                                        respectively , making the product of
"""                                                         the two equal to $\ boxed {12} $.
    Example 5: The prompt before optimization.
                                                       4. Problem : Compute $817_9 - 145 _9 - 266
"""                                                        _9$ . Express your answer in base 9.
Please solve the following math problem ,              Output :
      providing a detailed and clear                   $817_9 - 145 _9 - 266 _9 = 817 _9 - (145 _9
    solution process for better                            + 266 _9 ) = 817 _9 - 422 _9 = \ boxed
    understanding . Ensure that the final                  {385 _9 }$.
      answer is presented in a boxed
    format , according to the LaTeX                    """
    convention (e.g., \(\ boxed {{123}}\) )             Example 6: The prompt after MIPRO optimization.
    .


Make sure to include any necessary
    intermediate steps , calculations , or
     explanations that lead you to the
    final answer .


** Problem :** { problem }


Examples :
1. Problem : The function $f (x)$
      satisfies \n \\[ f(x + y) = f(x) + f(y)
        + 2 xy \\] for all real numbers $x$
      and $y .$ If $f (1) = 4,$ then find
      $f (8) . $
Output :
Setting $x = y ,$ we get
[ f (2 x ) = 2 f(x) + 2x ^2.] Then
\ begin { align *}
f (2) &= 2 f (1) + 2 \ cdot 1^2 = 10 ,
f (4) &= 2 f (2) + 2 \ cdot 2^2 = 28 ,
f (8) &= 2 f (4) + 2 \ cdot 4^2 = \ boxed
      {88}.
\ end { align *}

2. Problem : The product $ab = 1200 $ , $a$
     is an integer , and $b$ is an odd
    integer . What is the largest
    possible value of $b$ ?
Output :
Factoring out the highest power of 2
    from 1200 , we find that $1200 =2^4\
    cdot75$ . Therefore , the largest
    possible value of $b$ is $\ boxed {75}
    $.


3. Problem : What is the product ( in base
     10) of the first and last digits of
     the base -6 representation of $682_
    {10} $ ?

