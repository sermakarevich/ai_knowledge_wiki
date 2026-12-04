# Demystifying the Lifecycle of Failures in Platform-Orchestrated Agentic Workflows
Source: https://arxiv.org/abs/2509.23735
PDF: https://arxiv.org/abs/2509.23735 (source.pdf not copied: 3206668 bytes > 2 MB; original at ~/.local/share/agentic_factory/distill/research-agentic-factories-extension-2026-10-10/src-01/source.pdf)
Kind: pdf
Fetched: 2026-10-10T04:45:12.652854+00:00
Tool: pdftotext
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/2026-10-10
Topic: multi_agent_systems

                                          Demystifying the Lifecycle of Failures in Platform-Orchestrated
                                                               Agentic Workflows
                                                                Xuyan Ma∗                                                       Xiaofei Xie                                  Yawen Wang∗†
                                                        Institute of Software                                  Singapore Management University                           Institute of Software
                                                    Chinese Academy of Sciences                                      Singapore, Singapore                            Chinese Academy of Sciences
                                                           Beijing, China                                             xfxie@smu.edu.sg                                      Beijing, China
                                                     maxuyan2021@iscas.ac.cn                                                                                           yawen2018@iscas.ac.cn

                                                             Junjie Wang∗†                                                       Boyu Wu∗                                     Mingyang Li∗
                                                       Institute of Software                                           Institute of Software                             Institute of Software




arXiv:2509.23735v2 [cs.AI] 27 Feb 2026
                                                   Chinese Academy of Sciences                                     Chinese Academy of Sciences                       Chinese Academy of Sciences
                                                          Beijing, China                                                  Beijing, China                                    Beijing, China
                                                        junjie@iscas.ac.cn                                           boyu_wu2021@163.com                              mingyang2017@iscas.ac.cn

                                                                                                                              Qing Wang∗†
                                                                                                                       Institute of Software
                                                                                                                   Chinese Academy of Sciences
                                                                                                                          Beijing, China
                                                                                                                         wq@iscas.ac.cn

                                         Abstract                                                                                        CCS Concepts
                                         Agentic workflows built on low-code orchestration platforms enable                              • Software and its engineering → Software testing and debug-
                                         rapid development of multi-agent systems, but they also introduce                               ging.
                                         new and poorly understood failure modes that hinder reliability
                                         and maintainability. Unlike traditional software systems, failures                              Keywords
                                         in agentic workflows often propagate across heterogeneous nodes
                                                                                                                                         Agentic workflows, Failure lifecycle, Failure attribution, Root cause
                                         through natural-language interactions, tool invocations, and dy-
                                                                                                                                         analysis, Failure repair
                                         namic control logic, making failure attribution and repair particu-
                                         larly challenging. In this paper, we present an empirical study of                              ACM Reference Format:
                                         platform-orchestrated agentic workflows from a failure lifecycle                                Xuyan Ma, Xiaofei Xie, Yawen Wang, Junjie Wang, Boyu Wu, Mingyang Li,
                                         perspective, with the goal of characterizing failure manifestations,                            and Qing Wang. 2018. Demystifying the Lifecycle of Failures in Platform-
                                         identifying underlying root causes, and examining corresponding                                 Orchestrated Agentic Workflows. In Proceedings of Make sure to enter the cor-
                                         repair strategies. We present AgentFail, a dataset of 307 real-world                            rect conference title from your rights confirmation email (Conference acronym
                                         failure cases collected from two representative agentic workflow                                ’XX). ACM, New York, NY, USA, 9 pages. https://doi.org/XXXXXXX.XXXXXXX
                                         platforms. Based on this dataset, we analyze failure patterns, root
                                         causes, and repair difficulty for various failure root causes and
                                         nodes in the workflow. Our findings reveal key failure mechanisms                               1    Introduction
                                         in agentic workflows and provide actionable guidelines for reliable                             Large Language Models (LLMs) have recently shown remarkable ca-
                                         failure repair, and real-world agentic workflow design.                                         pabilities in reasoning, planning, and knowledge-intensive tasks[18],
                                         ∗ Also With State Key Laboratory of Complex System Modeling and Simulation Tech-                which promotes their widespread adoption across diverse appli-
                                         nology, Beijing, China;                                                                         cation domains [4]. Building on these advances, agentic systems
                                         Science & Technology on Integrated Information System Laboratory, Beijing, China;               powered by LLMs are gaining increasing attention, as they enable
                                         University of Chinese Academy of Sciences, Beijing, China;
                                                                                                                                         multiple specialized agents to collaborate toward complex goals.
                                         † Corresponding author                                                                          Such agentic systems have been applied to software development,
                                                                                                                                         information retrieval and research assistance [12], where the coor-
                                         Permission to make digital or hard copies of all or part of this work for personal or
                                         classroom use is granted without fee provided that copies are not made or distributed           dination of agents often outperforms single-agent solutions.
                                         for profit or commercial advantage and that copies bear this notice and the full citation          To further lower the barrier to building such systems, a new wave
                                         on the first page. Copyrights for components of this work owned by others than the              of low-code agentic AI development platforms, such as Dify [6],
                                         author(s) must be honored. Abstracting with credit is permitted. To copy otherwise, or
                                         republish, to post on servers or to redistribute to lists, requires prior specific permission   Coze [5], n8n [20] and AutoGen [29], has emerged. These platforms
                                         and/or a fee. Request permissions from permissions@acm.org.                                     provide intuitive workflow editors, pre-configured tool integrations,
                                         Conference acronym ’XX, Woodstock, NY                                                           and flexible orchestration mechanisms, allowing users to rapidly
                                         © 2018 Copyright held by the owner/author(s). Publication rights licensed to ACM.
                                         ACM ISBN 978-1-4503-XXXX-X/2018/06                                                              prototype and deploy multi-agent solutions without extensive pro-
                                         https://doi.org/XXXXXXX.XXXXXXX                                                                 gramming expertise. Although these low-code and template-based
Conference acronym ’XX, June 03–05, 2018, Woodstock, NY                                                                                                                                                                                       Trovato et al.




                                                          REPLY DIRECTLY
                                                                                                              PRASING OBJECTS                   AGGREGATE RESULTS
                                                                                                                                                                                               ANALYZE RESULTS
                         BEGIN


                                                                                                                                                                                                                             REPLY DIRECTLY
                  User Input: I plan to travel to                                                            ACT/SUBTASK PROCESSING
                  Iceland from July 1st to 8th.           PARAMETER EXTRACTION

                                                                                                                                                    VARIABLE ASSIGNMENT

                         PROBLEM DECOMPOSITION          Lack of consideration for                                                                                                                AGGREGATE ANSWERS

                                                           travel constraints                                                                                                                                        Stage 1: Error Exposure
                                                          SUBTASK RESULT PROCESS                                                      Output non-summer tourism activities
                                                                                                                                                                                              Answers:
                  PROBLEM DECOMPOSITION                                                                   ITERATE1 Output: Aurora observation, glacier hiking, …                                                                   Wrong Answer
                                                                                                                                                                                              In July 2025, Iceland offers a
                  Output:                                                                                 ITERATE2 Output: In July, Iceland has very long daylight
                                                                                                                                                                                              rich travel experience,…, schedule (Itinerary does not
                  1. Search for tourism activities in      Error propagates and hard to detected          hours and almost no darkness at night.
                                                                                                                                                                                              evening excursions to observe the     meet the time
                  Iceland                                                                                 ITERATE3 Output: Driving conditions are good in summer.
                                                                                                                                                                                              aurora at designated aurora-
                                                                                                                                                                                                                                     constraints.)
 Stage : Root
                  2. Check weather conditions in                                                                                                                                              viewing spots.
                  Iceland in July                                                                      Stage 2: Failure Attribution
                  3. Query local transportation and
         3

 Cause Analysis
                  travel options in Iceland                            Repaired prompt design:                                                             PROBLEM DECOMPOSTION New Output:
                    Root Cause : F1.5 Poor                             You are a problem decomposition expert,…., you should                               1. Determine seasonal and daylight constraints for
                                                                                                                                          Repaired                                                                                   Correct
                    prompt design (lack of                             follow the instructions:                                                            Iceland in July 2025
                                                        Stage4:                                                                            Result                                                                                    Answer
                  decomposition instructions)                          Step 1: Identify any feasibility factors implied by the user                        2. Filter tourist activities based on seasonal feasibility
                                                         Repair
                                                                       Step 2:….                                                                           3. Plan transportation and routing for feasible activities



                                                                           Figure 1: Example of failure lifecycle in agentic workflow.


tools have significantly lowered the bar for building agentic work-                                                                      targeted environment optimizations for failure repair. Wang et al.
flows, the inherent fragility of LLMs, such as their susceptibility to                                                                   [27] introduced Maestro, a framework-agnostic holistic optimizer
hallucinations, combined with the structural complexity of agentic                                                                       that jointly searches over graphs and configurations to maximize
orchestration makes such systems prone to failure in practice.                                                                           agent quality under explicit rollout/token budgets. However, these
   Similar to traditional software, repairing such failures to re-                                                                       localization and repair attempts are generally optimization-based
store correct system behavior also requires attributing the fail-                                                                        and do not fundamentally understand the failure mechanisms or
ure, identifying its root cause, and then deriving a corresponding                                                                       corresponding repair strategies inherent in this new paradigm of
fix, which is a non-trivial process [28]. More than that, repairing                                                                      agent systems.
such agentic workflows is more challenging. Unlike traditional                                                                              Cemri et al. [1] proposed MASFT (Multi-Agent System Failure
software, which follows deterministic execution logic and well-                                                                          Taxonomy), which identifies 14 unique failure modes involving
defined control flows, real-world agentic workflows are driven                                                                           specification issues, inter-agent misalignment, and task verification.
by large language models and dynamic interactions. As a result,                                                                          Lu et al. [16] analyzed agent failures from the perspective of execu-
failure traces frequently exhibit rich and entangled interaction in-                                                                     tion stages: task planning, task execution, and response generation.
formation, including natural language prompts, multi-step agent                                                                          Zhu et al. [35] proposed AgentErrorTaxonomy, a failure modes
communications, and tool-invocation records [7]. Due to the in-                                                                          spanning memory, reflection, planning, action, and system-level
herent ambiguity of natural-language descriptions, attributing the                                                                       operations. Yet, these works largely describe failure manifestations
root cause of a failure becomes highly complex. Furthermore, fixing                                                                      without delving into their underlying root causes, let alone propos-
these failures does not merely involve code modifications; it may                                                                        ing concrete repair strategies. For example, in the MASFT taxonomy
also require refining prompts, restructuring the workflow, and other                                                                     [1], the most frequent failure is “step repetition”, which is merely a
adjustments. Figure 1 illustrates an example of this process. At the                                                                     surface-level symptom. In Lu et al.[16], we can know the manifes-
final result presentation stage, the user observes that the model                                                                        tations of failure “Infinite loop with same response”, but still find it
outputs a travel plan that does not meet the given time constraints.                                                                     difficult to grasp the underlying reasons for the failure. Even when
By carefully tracing back through 7 intricate node dependencies,                                                                         developers are informed of this failure, they cannot link it back to
systematically examining the conversational context, tool-call se-                                                                       a root cause, which leaves them without actionable guidance for
quences, and natural-language reasoning chains of each agent, and                                                                        repair. This lack of holistic understanding fundamentally hinders
cross-referencing their inputs/outputs with the intended business                                                                        progress in achieving reliable workflow repair.
logic, the user eventually attributes the error: the planning agent                                                                         To bridge this gap, we present an empirical study from the per-
made a mistake during task decomposition because its prompt de-                                                                          spective of the failure lifecycle in platform-orchestrated agentic
sign did not explicitly provide decomposition constraints, causing it                                                                    workflows, aiming to characterize failure manifestations, identify
to overlook the travel time in task decomposition. Finally, the user                                                                     potential root causes, and explore corresponding repair strategies.
revises the prompt to instruct the LLM to identify any feasibility                                                                       We first introduce a dataset named AgentFail1 that explicitly cap-
factors implied by the user, thereby fixing the issue.                                                                                   tures the entire failure lifecycle to support systematic analysis. It
   Several existing studies have begun to explore failure localization                                                                   consists of 307 failure trajectories collected from two representa-
and repair in LLM-based multi-agent systems. FAMAS [9] attempted                                                                         tive agentic workflow development platforms, annotated through
to identify responsible agents and steps using spectrum analysis.                                                                        multi-round expert labeling with reliable consensus. Each instance
AgenTracer [33] constructed TracerTraj via programmatic fault in-                                                                        includes the user query, the agentic workflow configuration, execu-
jection and counterfactual corrections, then trained a dedicated fail-                                                                   tion failure logs, and detailed lifecycle annotations covering failure
ure attributor through reinforcement learning with multi-grained                                                                         location, root cause, and repair strategy. Based on this dataset, we
rewards. Song et al. [24] designed Aegis, which employs a set of                                                                         1Website URL: https://github.com/Jenna-Ma/JaWs-AgentFail
Demystifying the Lifecycle of Failures in Platform-Orchestrated Agentic Workflows                            Conference acronym ’XX, June 03–05, 2018, Woodstock, NY


conduct detailed qualitative analysis, develop automated technique                           Ground Truth Comparison: For tasks with deterministic ground
for repair, and evaluate the performance of different failure types                      truth or validation mechanism (e.g., code generation), we directly
in terms of repair success rate and cost. Moreover, we provide                           compare the outputs against the provided ground truth. One execu-
in-depth examination of failure occurrence patterns, root causes,                        tion is considered successful if the output either passes test-based
and repair difficulty across various types of failure root causes and                    verification (e.g., functional correctness in code execution) or ex-
agent nodes. Together, these analyses offer a clearer understanding                      actly matches the reference solution.
of the failure mechanisms in this emerging paradigm of agentic                               Multi-LLM Judge: For tasks lacking deterministic ground truth
systems and deliver actionable guidelines to facilitate the develop-                     (e.g., task planning, deep research), we adopt LLM-as-a-judge [11]
ment of more reliable and robust automated failure attribution and                       technique. Specifically, we use multiple independent LLMs as eval-
repair approaches. Besides, we also provide practical guidelines for                     uators, each tasked with assessing whether the system output sat-
developers to construct more robust agentic workflows on platform,                       isfied the task requirements. Then, a consensus voting strategy is
ensuring that our study not only deepens understanding but also                          applied, where an output was marked as correct if a majority of
supports real-world platform practices.                                                  LLM judges agreed on its validity.
                                                                                             To identify the root location of failure where the failure origi-
                                                                                         nates, we consider node actions that could be decisive: if replacing
                                                                                         a wrong action with a correct one (while keeping previous steps
2    Background                                                                          unchanged) changes the trace from failure to success, we regard
Agentic AI Development Platform. Modern agentic AI devel-                                this action as decisive. When multiple such actions exist, we follow
opment platforms (e.g., Dify, Coze, n8n) expose agentic workflow                         an earliest-in-time principle and select the first decisive action as
construction through a node-based paradigm, where each node                              the failure root. Based on the identified location, we further analyze
corresponds to a functional unit. By connecting nodes, users can                         and summarize the underlying root causes of failure.
define complex multi-agent system that combine reasoning, con-
trol, and external interactions. The node types are summarized as
follows: 1) Start and Termination Nodes; 2) LLM and Agent Nodes;                         3   The AgentFail Dataset
3) Knowledge Nodes; 4) Logic and Control Nodes; 5) Code and Tem-                         We collect systems execution data from two popular agentic AI de-
plate Nodes; 6) Tool and Integration Nodes. These nodes extend the                       velopment platforms, Dify and Coze, which provide the capabilities
platform’s capability beyond built-in components, enabling work-                         of visual workflow composition and tool integration. The dataset
flows to interact with external services, databases, or custom tools.                    AgentFail contains 307 failure logs from ten platform-orchestrated
These node types are further analyzed in Sec. 4.1 except Start and                       agentic workflows in total, with five from each platform. Each in-
Termination nodes because they serve as the entry and exit markers                       stance in the dataset includes four elements: (1) Query, a query
of the workflow and do not directly contribute to execution failures.                    obtained from the real test case; (2) Failure log: the full conversa-
   Failure Definition. Since we would like to collect failure tra-                       tional trace of a system failing to complete the task. (3) Workflow
jectories of agentic workflows, we first need to determine whether                       and configuration: including the node orchestration structure and
the current execution has deviated from expected behavior. In our                        the information of each node, like agent’s name, agent’s prompt,
setting, the execution of system interrupts is directly regarded as a                    code, tool configuration. (4) Annotations: the root location of fail-
failure. For the concluded executions, we adopt the following two                        ure, the root cause taxonomy labels, further explanation about why
evaluation strategies for different types of tasks:                                      the failure took place and the corresponding repair strategy.

Table 1: Dataset Information. For test data sources with a large scale, we randomly select a subset of 100 samples to form the
test set. We use the format Hand-crafted-Platform Name-Task Name to name the test data created by ourselves. The failure logs
come from our run or community.

                                                                                                                                      Failure Log
         Platform                    Task                   Structure               Test Data Source         Test Data size
                                                                                                                                  (Run + Community)
                             Code Generation                 Looping              HumanEval [3]                     163                  23 (21+2)
                              Program Repair                 Looping             SWE-bench [14]                     100                  62 (62+0)
            Dify           Product QA Assistant             Branching         Hand-crafted-Dify-QA                  100                  18 (17+1)
                             Travel Assistant                Parallel           TravelPlanner [31]                  180                  32 (31+1)
                              Deep Research                  Hybrid         ninja-x-deepreasearch [21]              182                  27 (26+1)
                         Product QA Assistant                 Hybrid         Hand-crafted-Coze-QA                   100                  37 (34+3)
                            Travel Assistant                  Parallel            TravelPlanner                     180                  31 (28+3)
            Coze        Market Research Assistant              Serial       Hand-crafted-Dify-Market                100                  30 (29+1)
                             Deep Research                     Serial         ninja-x-deepreasearch                 182                  27 (25+2)
                           Industry Analysis                  Parallel      Hand-crafted-Dify-Industry              100                  20 (20+0)
            Sum                                                                                                   1,387                307 (293+14)
Conference acronym ’XX, June 03–05, 2018, Woodstock, NY                                                                                                                        Trovato et al.


3.1     System selection                                                  4 Demystifying Failure Lifecycle
The agentic workflows span a variety of task categories, includ-          4.1 Failure Attribution
ing software development, information insight, task planning, and
                                                                          4.1.1 Failure Manifestation. We conduct a comprehensive anal-
question & answering. Both platform-provided templates and user-
                                                                          ysis of all failure attribution nodes in the dataset. Specifically, we
defined systems we select from the platforms are included to ensure
                                                                          first examine the types of nodes that are identified as being respon-
coverage of typical cases. To ensure diversity, we consider not only
                                                                          sible for the final failure, as defined in Sec. 2. Secondly, we also
the task types but also the structural design of systems, covering
                                                                          analyze their positions within the workflow execution, including
five common categories: serial, parallel, branching, looping, and
                                                                          the distance to the point where failures are ultimately exposed and
hybrid structures, whose details can be found on the website. This
                                                                          their distances relative to the start and end of the workflow.
choice enables our analysis to cover diversified failure modes that
                                                                              Node Type. We present the types of nodes that are more likely
are specific to both task semantics and orchestration patterns.
                                                                          to introduce failures in AgentFail to demystify the failure distri-
                                                                          bution. As Figure 2(a) shows, LLM & Agent nodes dominate fail-
3.2     Failure log collection                                            ure root causes, accounting for over half of all cases, indicating
                                                                          that agent-level reasoning and planning are the primary sources
Failure logs analyzed in this study are obtained from two sources:
                                                                          of failures in agentic workflows. The logic & control nodes and
(1) open-source community contributions, where users had publicly
                                                                          knowledge nodes are the second and third most error-prone nodes
shared, whose example can be found on the website. From these
                                                                          respectively, suggesting that unreasonable orchestration and wrong
reports, we reproduce the executions based on the user input to
                                                                          knowledge retrieval also play significant roles. Code and template
construct failure cases; and (2) our own controlled runs, in which
                                                                          nodes, whose failures are related to traditional software, account
we execute public datasets (e.g., HumanEval [3], TravelPlanner
                                                                          for only a very small proportion of all failures cases, highlighting
[31]) or hand-crafted datasets based on the task, 1,387 test data in
                                                                          that in this emerging agent-based systems, the failure patterns and
total, on corresponding workflow and systematically record the
                                                                          corresponding repair priorities are fundamentally different from
traces. For hand-crafted datasets (denoted as Hand-crafted-Platform
                                                                          those in traditional software systems.
name-Task name), we carefully design the construction criteria to
                                                                              Position. We further analyze the failure root position by mea-
ensure the representativeness and diversity of the inputs, which
                                                                          suring the distance D between the root cause node and the failure
can be found on our website. For each run, success or failure is
                                                                          exposed node, to characterize how long an error propagates through
determined by the criteria described in Sec. 2. Finally, we collect
                                                                          the workflow before becoming observable. Since agentic workflows
307 failure logs totally and these combined sources ensure that our
                                                                          vary in length, we normalize this distance D by dividing its value
dataset captured both naturally occurring failures and reproducible
                                                                          by the total length of the workflow, enabling fair comparison across
benchmark failures. Detailed stats of AgentFail are listed in Table 1.
                                                                          workflows of different scales.
                                                                              Figure 2(b) illustrates the distribution of the normalized distance
3.3     Failure Root Location & Cause Annotation                          across all failed workflows. In 32% of failures, the root cause node
To systematically identify both where failures originate and why          differs from the failure symptom node, with propagation distances
they occur, we identify the failure root location and root cause          exceeding 40% of the workflow length in over 10% of cases. Partic-
based on multiple rounds of annotation. During the process, we            ularly, nodes such as LLM&Agent and logic & control are prone to
adopt Grounded Theory (GT) annotation method [10], which is a             such long-distance error propagation, significantly amplifying the
qualitative research method that directly constructs theories from        challenge of failure repair. As Figure 2(c) shows, for LLM & Agent
empirical data, to identify root cause patterns.                          nodes, approximately 40% of failure root causes occur at locations
   (i) Independent Annotation. Three annotators with expertise            different from where the failures are exposed. This proportion is
in agentic systems independently examined the execution traces,           even higher for Logic & Control nodes, reaching 45%, indicating
where each annotator manually identifies the decisive errors and          that failures originating from these nodes are more likely to propa-
corresponding root cause based on the expert knowledge and un-            gate across multiple nodes and manifest as non-local failures. Due
derstanding of failure logs. Additionally, each expert is instructed      to the space limitation, we present the remaining analysis result on
to separate their annotations into two categories: cases where they       the website, including the distance between root cause nodes and
are fully confident in the identified failure, and cases involving any
degree of uncertainty. (ii) Consensus Building. Annotators then           Tool &      Code & template                       ! = 60%                              !=0
                                                                          integration                           ! = 40%
focus specifically on the cases marked as uncertain in the first step.                    3(1%)                               8 (2%)
                                                                                        %)
                                                                                                                          (
                                                                                                                       27
                                                                                     (11
These instances are jointly reviewed, and through collaborative                    34                                     9%
                                                                                                                            )
                                                                             46(15%)
discussion, agreement is reached on the final labels. (iii) Cross Vali-      Knowledge            166 (54%)      64 (21%)
                                                                                                                 !=20%
                                                                                                                                                   !=                            ! = 20%
                                                                                                  LLM & Agent                                      60%
dation. Finally, we adopt a cross-validation procedure. Each expert            58 (19%)
                                                                               Logic &
                                                                                                                                       208 (68%)
                                                                                                                                       !=0
                                                                                                                                                                                    LLM&Agent
                                                                                                                                                                                    Logic & Control
reviews the annotations made by others to assess the consistency               control
                                                                                                                                                                                    Knowledge
                                                                                                                                                                                    Tool & Integration
of labeling standards. If any discrepancies are identified, the annota-                                                                                         ! = 40%
                                                                                                                                                                                    Code & Template

                                                                             (a) Distribution of nodes           (b) Distribution of distance      (c) Relationship between node & distance
tors engage in further discussion and, when necessary, re-annotate
the data together until consensus is achieved. By incorporating
multiple perspectives and enforcing agreement among annotators,           Figure 2: Statistic of Distribution. In (c), each concentric ring
this process enhances the reliability of the final annotations.           indicates the number of failure cases.
Demystifying the Lifecycle of Failures in Platform-Orchestrated Agentic Workflows                        Conference acronym ’XX, June 03–05, 2018, Woodstock, NY


          Step 1 Fine-grained Analysis              Step 2 Root Location Detection   abstraction level at which they originate. The middle layer specifies
                Trajectory & Config
                                                                                     concrete failure root causes, while the rightmost layer summarizes
                                                                                     corresponding repair strategies. Agent-level failures capture failures
                                      Oracle Generator     Action Replace & Re-      that occur within a single agent, primarily due to limitations of the
                                                                  rollout
                                                                                     underlying LLM or its interaction with local resources; Structure-
  Failure Trajectory                                                  Success
                                                                                     level failures arise from coordination or communication among
                                                                                     other agents, often linked to workflow orchestration structures;
                             Trajectory      Node                                    Platform-level failures are attributed to the underlying platform or
                                           Candidate        Failure Attribution
    Workflow Config           Analyst
                                                                 Location            runtime environment. As mentioned in Sec.1, many existing tax-
                                                                                     onomies primarily characterize failure manifestations, such as “step
           Figure 3: The process of failure attribution.                             repetition” in MASFT[1] and “infinite loop with same response” in
                                                                                     Lu et al. [16], which neither aid in understanding the root causes
                                                                                     of failures nor offer guidance for repair. However, our taxonomy
the start node, as well the termination node. These analyses help                    is repair-oriented: each category corresponds to a fundamental
characterize how early failures are introduced during workflow exe-                  cause of failure and is mapped to concrete repair strategies, thereby
cution and to what extent their effects propagate, providing further                 directly supporting actionable fixes.
insights into the non-local nature of failures in agentic workflows.                    Figure 4 also demonstrates the occurrences of each root cause.
                                                                                     Overall, agent-level failures dominate the dataset, with knowledge
4.1.2 Automatic Failure Attribution Performance. As men-                             and reasoning limitations (F1.4) and poor prompt design (F1.5)
tioned in Sec.1, failure attribution is challenging and often requires               being the most frequent categories. Structure-level failures are less
substantial manual effort. Therefore, we aim to investigate the per-                 common but remain important, with missing input validation (F2.1)
formance of automated failure attribution for agentic workflows.                     and unreasonable node dependency (F2.2) appearing most often,
Following prior work [35], we customize an automated framework                       while structural issues such as loops, deadlocks (F2.3), and improper
for failure attribution tailored to agentic workflows, as Figure 3                   task decomposition (F2.5) are relatively rare. Platform-level failures
shows. It consists of two key stages: in Step 1 (Fine-grained Anal-                  constitute the smallest proportion, including network or resource
ysis), we jointly analyze the failure trajectory and the workflow                    fluctuations (F3.1) and service unavailability (F3.2). Due to space
configuration to systematically examine agent interactions, control                  limitations, additional data analyses are provided on our website.
flows of workflow, and intermediate outputs, and identify a small
set of candidate suspicious nodes that are likely to be responsi-
ble for the observed failure. This effectively narrowed down the                     4.2.2 Automatic Root Cause Identification Performance. We
search scope for failure attribution. In Step 2 (Root Location Detec-                further explore how automated techniques can identify the root
tion), we perform re-rollout-based counterfactual verification on                    cause, and investigate whether failure attribution and our proposed
the candidate nodes identified in Step 1. Specifically, we selectively               root cause taxonomy can assist this process. Specifically, we prompt
replace the outputs of a candidate node with corrected ones (gener-                  the LLM to act as a root cause analyst. Given the failure attribution
ated by Oracle Generator) while keeping the rest of the execution                    node, together with the execution trajectory and workflow config-
unchanged, and re-execute the workflow to observe whether the                        uration, we leverage our proposed root cause taxonomy to guide
failure is resolved. The earliest node whose correction turns the                    the analyst toward structured and systematic reasoning about the
failure into a success is identified as the root failure location. To-               failure. In our experiments, we consider four different settings by
gether, these two steps transform failure attribution from heuristic                 varying whether the failure attribution location and the root cause
inspection into a principled, causality-oriented process.                            taxonomy are provided.
   As shown in Table 2, failure attribution without re-rollout veri-                    Table 2 shows that providing both root cause taxonomy and
fication (i.e., w/o RLDetect) achieves 46.3% accuracy. In contrast,                  failure location substantially facilitates root cause identification.
incorporating the re-rollout-based root location detection (illus-                   When neither taxonomy nor failure location is available, the model
trated in Figure 3) improves the attribution accuracy to 65.8%. The                  achieves only 9.6% accuracy, indicating that root cause identification
result indicates that failures in agentic workflows often involve                    in a fully unguided setting is extremely challenging. Introducing the
cross-node dependencies and long-range failure propagation, which                    root cause taxonomy alone leads to a significant performance im-
makes one-shot, end-to-end attribution vulnerable to being misled                    provement, boosting accuracy to 27.4%. This improvement suggests
by local evidence, noisy execution logs, or surface-level symptoms.                  that taxonomy provides strong conceptual guidance by constrain-
Without explicit validation, attribution models may incorrectly as-                  ing the model’s reasoning space to semantically meaningful failure
sign responsibility to nodes that are temporally or structurally close               categories, enabling more structured causal inference even without
to the error manifestation but not causally responsible.                             explicit localization information. However, the gains from location
                                                                                     alone are consistently smaller than those achieved by taxonomy
4.2     Failure Root Cause                                                           alone. This highlights that root cause identification is not merely
4.2.1 Taxonomy & Distribution. We systematically analyze the                         a localization problem, but fundamentally a semantic reasoning
failure cases observed in agentic workflows and construct a struc-                   task. While failure location answers where the failure is observed, it
tured, repair-oriented failure root cause taxonomy, as shown in Fig-                 does not directly explain why the failure occurs, leaving substantial
ure 4. The leftmost layer classifies failures according to the system                ambiguity in complex agentic workflows.
Conference acronym ’XX, June 03–05, 2018, Woodstock, NY                                                                                                           Trovato et al.


                                                F1.1 Tool or Action Planning Error

                                                F1.2 Response Format Error

                                                                                                       Prompt constraint enforcement and
                                                F1.3 Response Content Deviation
                                                                                                                             specification


   Agent-level                                  F1.4 Knowledge or Reasoning Limitation
                                                                                                           Format validation and interface
                                                                                                                                alignment
                                                F1.5 Poor Prompt Design

                                                                                                              Model capability upgrade or
                                                F1.6 Language or Encoding Issue                                            augmentation
                                                F1.7 Tool Invocation or KB Retrieval Error
                                                F2.1 Missing Input Verification                       Encoding and content normalization
   Structure-level
                                                F2.2 Unreasonable Node Dependency
                                                F2.3 Loops and Deadlocks                                    Workflow structural refactoring
                                                F2.4 Faulty Conditional Judgment
                                                F2.5 Improper Task Decomposition                  Explicit context declaration and isolation
   Platform-level                               F2.6 Context Conflict                         Runtime robustness enhancement (e.g., retry)
                                                F2.7 Cross-agent tool or interface mismatch
                                                F3.1 Network and Resource Fluctuation
                                                F3.2 Service Unavailability


                                               Figure 4: Failure Root Cause and Repair Strategy Taxonomy.

Table 2: Performance comparison of failure attribution, root cause identification. RLDetect represents the root location detection
in Figure 3. LO and TA respectively represent failure location and root cause taxonomy.

                         Failure Attribution                                                      Root Cause Identification
                  w/o RLDetect           with RLDetect            w/o LO, w/o TA              w/o LO, with TA         with LO, w/o TA          with LO, with TA
                        46.3%                  65.8%                       9.6%                    27.4%                      22.8%                 45.6%


   The best performance is achieved when both taxonomy and fail-                                   4.3     Failure Repair
ure location are provided simultaneously, with accuracy reaching                                   4.3.1 Repair Strategy Taxonomy. We systematically study what
45.6%. This synergy indicates that taxonomy and localization play                                  are the repair strategies for repairing failed agentic workflows. By
complementary roles. Taxonomy offers an abstract causal frame-                                     analyzing how specific failure causes manifest in agentic work-
work that defines the space of plausible failure mechanisms, while                                 flows, we identify the actionable strategies that directly target the
failure location grounds this reasoning in concrete execution traces.                              underlying issues, as shown in Figure 4. Figure 5 illustrates two
Together, they jointly constrain both the semantic and structural                                  failure modes and the corresponding repair method in agentic work-
dimensions of the problem, enabling more precise and stable root                                   flows: response format errors (F1.2) and knowledge or reasoning
cause identification. Meanwhile, the 45.6% accuracy rate also indi-                                limitations (F1.4). The first failure arises from misaligned output
cates that identifying the root cause is a very challenging task.                                  formats, which can be repaired via adding format verification mod-
                                                                                                   ule; the second stems from insufficient model capability, requiring
                                                                                                   upgrades or external augmentation for effective comprehension
             Retrieve the top 3 relevant documents from the knowledge base and return              and debugging.
             their titles and URLs in JSON format.

        F1.2 Response    Here are the top 3 relevant documents I found:                            4.3.2 Automatic Repair Performance. We construct a repair
        Format Error     1. Amazon‘s 2024 Annual Report, https://.....
                                                                                                   framework based on popular agent-based methods in traditional
                  Repair: Format validation and interface alignment                                program repair domain. Drawing inspiration from established meth-
                  (Add format verification code)
                                                                                                   ods such as SWE-agent [32] and Agentless [30], we construct a
              The following error occurs, please explain why.
                                                                                                   failure repair team consisting of four specialized experts, who col-
              ValueError: Cannot broadcast shape (3,128) into shape (3,64),…,                      laboratively perform the repair task in a staged manner, with each
                                                                                                   expert responsible for a distinct phase of the repair process. Dur-
 F1.4 Knowledge     GPT-3.5: It may be caused by incompatible data types or a                      ing this process, the experts leverage failure trajectories, workflow
 or Reasoning       corrupted index. Try reinitializing the index or restarting..
 Limitation                                                                                        configurations, as well as explicit information about failure loca-
 (Lack of knowledge,                                                                               tions and root causes (if any) to guide their decisions and actions.
 provide generic                             Repair: Model capability upgrade or augmentation
 debugging advice)                           (Replace with GPT-4 / Claude-Sonnet-4)                This setting enables us to examine how failure attribution and root
                                                                                                   cause knowledge contribute to effective and reliable workflow re-
                                                                                                   pair. Accordingly, we apply two other experimental settings based
             Figure 5: Examples of failure and repair.                                             on whether to use failure attribution and root cause information to
Demystifying the Lifecycle of Failures in Platform-Orchestrated Agentic Workflows                                    Conference acronym ’XX, June 03–05, 2018, Woodstock, NY


                             Agentic Workflow Repair Team
                                                                                                 related to formatting (F1.2), encoding (F1.6) have a relatively low
                            ①                                    ②                               sensitivity to the failure location and root cause information. Even
                                             Localize
                                            & Analyze                                            in the absence of clear guidance, they can often be repaired. We
   Failure Root
 Location & Cause            Root Cause &
                                                                                                 also observe that underlying causes that require deeper semantic
                                                    Solution Architect
                              Traj Analyst                                                       understanding (e.g., F1.5 Poor Prompt Design) exhibit a substantial
                                                   Solutions             Validation
                          Validation Fail                                Success                 decrease in repair performance when root cause information is
 Failure Trajectory                                                                   Repaired
                             ④                Patches            ③                    Workflow
                                                                                                 absent. Moreover, when the failure root location is further removed,
                                                                                                 the repair rate continues to drop.
 Original Workflow             Validation                 Technical                                 Furthermore, we investigate the repair rates across different
                               Specialist               Implementer
       Config                                                                                    node types, revealing a clear relationship between node charac-
                                                                                                 teristics and repair effectiveness, as shown in Figure 7. We can see
                      Figure 6: The process of repair.                                           that nodes with more deterministic structures, such as code and
                                                                                                 template nodes, exhibit consistently higher repair success, whereas
                                                                                                 LLM & Agent nodes and tool & integration nodes remain more
explore the significance of the two components. Notably, the set-                                difficult to repair. The observed differences in repair rates suggest
ting “w/o LO & with RC” is not included since it is an unreasonable                              that workflow developers should explicitly account for node het-
experimental setup.                                                                              erogeneity during design. In particular, failures originating from
   Firstly, we investigate the repair success rate and whether                                   LLM & Agent nodes and tool and integration nodes are harder to
the act of repairing introduces any new failures. The new fail-                                  repair, indicating that these nodes should be treated as high-risk
ure rate is measured by re-running the repaired workflow on the                                  components. For more deterministic components, such as code,
original set of test inputs that previously passed (1387 − 307) and                              template, and knowledge nodes, developers can rely on stricter
computing the proportion of failed cases. As shown in Table 3, as                                specifications and automated checks, as errors in these nodes are
the repair guidance information gradually becomes more compre-                                   more likely to be localized and fully repairable.
hensive, the repair success rate significantly increases and the new
error rate continuously decreases. Especially when both the failure
root location and the root cause information are provided simulta-                               5   Discussion
neously, the repair success rate reaches 66.8%, and the new error                                In order to design more effective automatic failure repair methods,
rate is only 2.8%, demonstrating a more effective and safer repair                               we further analyze the cases that are not repaired and identify three
outcome. When neither the failure location information nor the                                   main reasons: (1) the bottleneck of the repair agent’s capabilities,
root cause information is provided, a large number of new errors                                 making it difficult to obtain reliable correct answers, which often
are introduced, indicating that the repair behavior is unreliable.                               leads to incorrect repair directions; (2) the inability to break out of
   Secondly, we analyze repair performance across different                                      cognitive boundaries, which result in very few or no attempts at
root cause categories by measuring repair success rates and the                                  repair; (3) platform mechanism restrictions, which make it difficult
number of repair iterations. As shown in Figure 7, root causes lo-                               for ordinary developers to avoid current failures. Based on these
cated closer to the lower right region of the figure correspond to                               observations, we derive the following recommendations for future
higher repair success rates and lower repair costs, and are there-                               automated failure repair systems. (i) First, for collaborative repair
fore easier to repair. We can find that agent-level root causes are                              teams, it is encouraged for them to actively challenge existing
clustered in the region with high repair success rates and low itera-                            assumptions and explore different viewpoints. In this way,
tion costs, indicating that they are relatively easy to repair through                           they might achieve this goal by constructing broader or oppos-
targeted modifications. In contrast, structure-level root causes, par-                           ing test scenarios. This helps to overcome cognitive biases and
ticularly those involving control logic, node dependencies, or task                              enables the repair work to go beyond the current reasoning scope
decomposition, exhibit lower repair success rates and require more                               of the team. (ii) Secondly, incorporating memory mechanisms
repair iterations. F2.1 (Missing input verification) is an exception:                            or template-based repair strategies can be beneficial, as repair
although it is related to workflow orchestration, it can often be re-                            agents may have encountered similar workflow failures in the past,
paired by simply adding input validation mechanisms, resulting in                                yet such experiences are often underutilized, preventing effective
a relatively high repair success rate. Moreover, we analyze the sensi-                           knowledge transfer across repair attempts.
tivity of repairing different root causes to the availability of failure                             Our ultimate goal is to enable developers to create more ro-
localization and root cause information. We find that the causes                                 bust agentic workflows, so we summarize the following actionable
                                                                                                 guidelines to help improve the process of developing workflows:
Table 3: Performance comparison on failure repair. LO and                                        (i) Clear role specification and modular prompt design can
RC respectively represent the failure location and root cause.                                   mitigate planning errors and response misalignments, two of the
                                                                                                 most frequent failure root cause categories we observed (related
  Methods                     Repair Success Rate                 New Failure Rate               with F1.3 Response content deviation, F1.5 Poor Prompt design).
                                                                                                 (ii) Explicit input and output validation should be incorporated
  w/o LO & w/o RC                           16.3%                        13.9%
                                                                                                 into nodes to prevent cascading errors from malformed data (related
  with LO & w/o RC                          34.9%                        8.4%
                                                                                                 with F1.2 Response formatting error, F2.1 Missing input validation).
  with LO & with RC                         66.8%                        2.8%
                                                                                                 (iii) Comprehensive checks or fallback mechanisms, such as
Conference acronym ’XX, June 03–05, 2018, Woodstock, NY                                                                                                   Trovato et al.


                with LO & with RC                         with LO & w/o RC              w/o LO & w/o RC
                                                                                                                           Repair Rate (Different Node)


                                                                                                                   60.8%                  75.9%                78.3%


                                                                                                              LLM & Agent node Logic & control Node Knowledge node



                                                                                                                           61.8%                        100%



                                                                                                                Tool & integration node       Code & template node

                                                                                                                    Successful Repair             Unsuccessful Repair




Figure 7: Repair Difficulty of Different Root Cause and the repair rate of different node. (In first three subfigures, the size of
each point represents the number of failures labeled as that root cause.)


secondary validation agents or alternative tool paths, help solve the        constructed Who&When dataset to study agent- and step-level
problems at the local level before they propagate across the work-           failure attribution, while Ge et al. [9] proposed methods to estimate
flow (related with F2.4 faulty conditional judgment). Sometimes,             agent responsibility in failed executions. Zhang et al. [33] inves-
such comprehensive checks may introduce additional overhead,                 tigated fine-grained failure localization using curated trajectories.
which requires a balance between robustness and efficiency. (iv)             Beyond failure localization, some efforts explored failure repair and
Progressive workflow design, which starts with simple serial or              optimization, such as Aegis [24] and Maestro [27], which aim to im-
parallel flows and gradually introduces complex patterns. It can             prove system robustness through automated optimization. Another
help build more robust systems (related with F2.2 unreasonable               line of work seeks to analyze the root cause of agent failures. Cemri
node dependency, F2.3 loops and deadlock).                                   et al. [1] proposed the MAST taxonomy to summarize common
                                                                             failure patterns in multi-agent systems. Lu et al. [16] and Zhu et al.
6    Related Work                                                            [35] analyzed failures from the perspectives of execution stages and
                                                                             agent capabilities, respectively. However, existing studies primarily
LLM Multi-Agent Systems. Recent work has explored LLM-based                  focus on where failures occur or how they manifest, rather than
MAS across a variety of application settings. A representative line          why they arise and how to repair them. Many identified failure
of research focuses on agents for software engineering tasks, such           types remain at the level of surface phenomena and do not directly
as code generation, and program repair, exemplified by systems               translate into actionable repair guidance. Our work addresses this
like AutoGen [29], ChatDev [22], MetaGPT[13], AutoAgents[2]                  limitation by emphasizing root-cause–level analysis and propos-
and SWE-agent [32]. For example, MetaGPT [13] organizes LLM                  ing a structured taxonomy that bridges failure manifestations and
agents into structured roles that follow software engineering work-          systematic workflow repair.
flows to collaboratively generate complex software artifacts from
high-level requirements. SWE-agent [32] focuses on autonomously
program repair through iterative interaction with code repositories,         7   Conclusion
tools, and execution environments. In addition, there are also some          Unlike traditional software, failure traces in emerging agentic work-
agents designed for other types of tasks. Both Magentic-One[8]               flows contain complex interaction information, including natural
and Captain Agent[25] are capable of executing tasks from the                language prompts, multi-agent communications, and tool invoca-
GAIA[19] benchmark. Magentic-One employs a multi-agent system                tion logs, making their repair inherently more challenging. This
to collaboratively solve GAIA tasks, while Captain Agent leverages           paper presents a systematic investigation of the whole failure life-
an automatically constructed agent team to perform task decom-               cycle in platform-orchestrated agentic workflows. Through the con-
position and execution, enabling effective problem solving across            struction of AgentFail, a dataset of 307 annotated failure traces, we
diverse GAIA scenarios. CAMEL[15] introduces a role-playing com-             enable fine-grained analysis of where failures originate, how they
munication framework that guides chat-based language agents to               propagate, and how to repair them. We introduce a repair-oriented
cooperate autonomously via prompt-driven interactions. The agen-             root cause taxonomy that bridges the gap between failure mani-
tic workflows studied in this paper are built on low-code platforms.         festations and actionable repair strategies. In addition, we conduct
However, they form a distinct subclass characterized by visual,              an in-depth investigation into different types of failure root causes
template-driven configurations rather than pure code, which in-              and nodes, examining their failure occurrence patterns, underly-
troduces unique challenges in workflow design, debugging, and                ing causes, and repair difficulty. These analyses together provide
repair.                                                                      a clearer understanding of failure mechanisms in this emerging
   Failure Analysis for agentic systems. As LLM-based MASs                   agent-based system paradigm and yield actionable insights to guide
grow increasingly complex, failures in agent coordination [17, 26],          the development of more reliable and robust automated failure at-
tool usage [23], and workflow execution have become a prominent              tribution and repair methods. Our work also offers practical design
challenge. Recent studies have begun to explore failure localiza-            guidelines for building more robust agentic workflows, emphasizing
tion, diagnosis, and repair in such systems. Some works focus on             modular prompt design, explicit validation, comprehensive check,
failure localization and responsibility attribution. Zhang et al. [34]       and progressive design process.
Demystifying the Lifecycle of Failures in Platform-Orchestrated Agentic Workflows                                  Conference acronym ’XX, June 03–05, 2018, Woodstock, NY


References                                                                                [21] Ninja-X Team. 2024. Ninja-X-DeepResearch. https://huggingface.co/datasets/
 [1] Mert Cemri, Melissa Z Pan, Shuyi Yang, Lakshya A Agrawal, Bhavya Chopra,                  ninja-x/deepresearch. Hugging Face dataset.
     Rishabh Tiwari, Kurt Keutzer, Aditya Parameswaran, Dan Klein, Kannan Ram-            [22] Chen Qian, Wei Liu, Hongzhang Liu, Nuo Chen, Yufan Dang, Jiahao Li, Cheng
     chandran, et al. 2025. Why do multi-agent llm systems fail? arXiv preprint                Yang, Weize Chen, Yusheng Su, Xin Cong, Juyuan Xu, Dahai Li, Zhiyuan Liu, and
     arXiv:2503.13657 (2025).                                                                  Maosong Sun. 2024. ChatDev: Communicative Agents for Software Development.
 [2] Guangyao Chen, Siwei Dong, Yu Shu, Ge Zhang, Jaward Sesay, Börje F. Karlsson,             arXiv:2307.07924 [cs.SE] https://arxiv.org/abs/2307.07924
     Jie Fu, and Yemin Shi. 2024. AutoAgents: A Framework for Automatic Agent             [23] Weizhou Shen, Chenliang Li, Hongzhan Chen, Ming Yan, Xiaojun Quan, Hehong
     Generation. arXiv:2309.17288 [cs.AI] https://arxiv.org/abs/2309.17288                     Chen, Ji Zhang, and Fei Huang. 2024. Small LLMs Are Weak Tool Learners: A
 [3] Mark Chen, Jerry Tworek, Heewoo Jun, Qiming Yuan, Henrique Ponde de                       Multi-LLM Agent. arXiv:2401.07324 [cs.AI] https://arxiv.org/abs/2401.07324
     Oliveira Pinto, Jared Kaplan, Harri Edwards, Yuri Burda, Nicholas Joseph, Greg       [24] Kevin Song, Anand Jayarajan, Yaoyao Ding, Qidong Su, Zhanda Zhu, Sihang
     Brockman, Alex Ray, Raul Puri, Gretchen Krueger, Michael Petrov, Heidy Khlaaf,            Liu, and Gennady Pekhimenko. 2025. Aegis: Taxonomy and Optimizations
     Girish Sastry, Pamela Mishkin, Brooke Chan, Scott Gray, Nick Ryder, Mikhail               for Overcoming Agent-Environment Failures in LLM Agents. arXiv preprint
     Pavlov, Alethea Power, Lukasz Kaiser, Mohammad Bavarian, Clemens Winter,                  arXiv:2508.19504 (2025).
     Philippe Tillet, Felipe Petroski Such, Dave Cummings, Matthias Plappert, Fo-         [25] Linxin Song, Jiale Liu, Jieyu Zhang, Shaokun Zhang, Ao Luo, Shijian Wang,
     tios Chantzis, Elizabeth Barnes, Ariel Herbert-Voss, William Hebgen Guss, Alex            Qingyun Wu, and Chi Wang. 2025. Adaptive In-conversation Team Building for
     Nichol, Alex Paino, Nikolas Tezak, Jie Tang, Igor Babuschkin, Suchir Balaji, Shan-        Language Model Agents. arXiv:2405.19425 [cs.CL] https://arxiv.org/abs/2405.
     tanu Jain, William Saunders, Christopher Hesse, Andrew N. Carr, Jan Leike,                19425
     Josh Achiam, Vedant Misra, Evan Morikawa, Alec Radford, Matthew Knight,              [26] Junlin Wang, Roy Xie, Shang Zhu, Jue Wang, Ben Athiwaratkun, Bhuwan
     Miles Brundage, Mira Murati, Katie Mayer, Peter Welinder, Bob McGrew, Dario               Dhingra, Shuaiwen Leon Song, Ce Zhang, and James Zou. 2025. Improv-
     Amodei, Sam McCandlish, Ilya Sutskever, and Wojciech Zaremba. 2021. Eval-                 ing Model Alignment Through Collective Intelligence of Open-Source LLMS.
     uating Large Language Models Trained on Code. arXiv:2107.03374 [cs.LG]                    arXiv:2505.03059 [cs.CL] https://arxiv.org/abs/2505.03059
     https://arxiv.org/abs/2107.03374                                                     [27] Wenxiao Wang, Priyatham Kattakinda, and Soheil Feizi. 2025. Maestro:
 [4] Weize Chen, Yusheng Su, Jingwei Zuo, Cheng Yang, Chenfei Yuan, Chi-Min Chan,              Joint Graph & Config Optimization for Reliable AI Agents. arXiv preprint
     Heyang Yu, Yaxi Lu, Yi-Hsin Hung, Chen Qian, Yujia Qin, Xin Cong, Ruobing Xie,            arXiv:2509.04642 (2025).
     Zhiyuan Liu, Maosong Sun, and Jie Zhou. 2023. AgentVerse: Facilitating Multi-        [28] W. Eric Wong, Ruizhi Gao, Yihao Li, Rui Abreu, and Franz Wotawa. 2016. A
     Agent Collaboration and Exploring Emergent Behaviors. arXiv:2308.10848 [cs.CL]            Survey on Software Fault Localization. IEEE Transactions on Software Engineering
     https://arxiv.org/abs/2308.10848                                                          42, 8 (2016), 707–740. doi:10.1109/TSE.2016.2521368
 [5] Coze Contributors. 2025. Coze. https://www.coze.com/.                                [29] Qingyun Wu, Gagan Bansal, Jieyu Zhang, Yiran Wu, Beibin Li, Erkang Zhu, Li
 [6] Dify Contributors. 2023. Dify. https://dify.ai.                                           Jiang, Xiaoyun Zhang, Shaokun Zhang, Jiale Liu, Ahmed Hassan Awadallah,
 [7] Will Epperson, Gagan Bansal, Victor C Dibia, Adam Fourney, Jack Gerrits,                  Ryen W White, Doug Burger, and Chi Wang. 2023. AutoGen: Enabling Next-
     Erkang (Eric) Zhu, and Saleema Amershi. 2025. Interactive Debugging and                   Gen LLM Applications via Multi-Agent Conversation. arXiv:2308.08155 [cs.AI]
     Steering of Multi-Agent AI Systems. In Proceedings of the 2025 CHI Conference on          https://arxiv.org/abs/2308.08155
     Human Factors in Computing Systems. ACM, 1–15. doi:10.1145/3706598.3713581           [30] Chunqiu Steven Xia, Yinlin Deng, Soren Dunn, and Lingming Zhang. 2024.
 [8] Adam Fourney, Gagan Bansal, Hussein Mozannar, Cheng Tan, Eduardo Salinas,                 Agentless: Demystifying llm-based software engineering agents. arXiv preprint
     Erkang, Zhu, Friederike Niedtner, Grace Proebsting, Griffin Bassman, Jack Gerrits,        arXiv:2407.01489 (2024).
     Jacob Alber, Peter Chang, Ricky Loynd, Robert West, Victor Dibia, Ahmed Awadal-      [31] Jian Xie, Kai Zhang, Jiangjie Chen, Tinghui Zhu, Renze Lou, Yuandong Tian,
     lah, Ece Kamar, Rafah Hosn, and Saleema Amershi. 2024. Magentic-One: A Gen-               Yanghua Xiao, and Yu Su. 2024. TravelPlanner: A Benchmark for Real-World
     eralist Multi-Agent System for Solving Complex Tasks. arXiv:2411.04468 [cs.AI]            Planning with Language Agents. arXiv:2402.01622 [cs.CL] https://arxiv.org/abs/
     https://arxiv.org/abs/2411.04468                                                          2402.01622
 [9] Yu Ge, Linna Xie, Zhong Li, Yu Pei, and Tian Zhang. 2025. Who is Introducing the     [32] John Yang, Carlos E Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik
     Failure? Automatically Attributing Failures of Multi-Agent Systems via Spectrum           Narasimhan, and Ofir Press. 2024. Swe-agent: Agent-computer interfaces enable
     Analysis. arXiv:2509.13782 [cs.SE] https://arxiv.org/abs/2509.13782                       automated software engineering. Advances in Neural Information Processing
[10] B. Glaser and A. L. Strauss. 1968. The Discovery of Grounded Theory: Strategy             Systems 37 (2024), 50528–50652.
     for Qualitative Research. Nursing Research 17, 4 (1968), 377–380.                    [33] Guibin Zhang, Junhao Wang, Junjie Chen, Wangchunshu Zhou, Kun Wang, and
[11] Jiawei Gu, Xuhui Jiang, Zhichao Shi, Hexiang Tan, Xuehao Zhai, Chengjin Xu,               Shuicheng Yan. 2025. AgenTracer: Who Is Inducing Failure in the LLM Agentic
     Wei Li, Yinghan Shen, Shengjie Ma, Honghao Liu, et al. 2024. A survey on                  Systems? arXiv:2509.03312 [cs.CL] https://arxiv.org/abs/2509.03312
     llm-as-a-judge. arXiv preprint arXiv:2411.15594 (2024).                              [34] Shaokun Zhang, Ming Yin, Jieyu Zhang, Jiale Liu, Zhiguang Han, Jingyang Zhang,
[12] Taicheng Guo, Xiuying Chen, Yaqi Wang, Ruidi Chang, Shichao Pei, Nitesh V.                Beibin Li, Chi Wang, Huazheng Wang, Yiran Chen, et al. 2025. Which agent
     Chawla, Olaf Wiest, and Xiangliang Zhang. 2024. Large Language Model based                causes task failures and when? on automated failure attribution of llm multi-agent
     Multi-Agents: A Survey of Progress and Challenges. arXiv:2402.01680 [cs.CL]               systems. arXiv preprint arXiv:2505.00212 (2025).
     https://arxiv.org/abs/2402.01680                                                     [35] Kunlun Zhu, Zijia Liu, Bingxuan Li, Muxin Tian, Yingxuan Yang, Jiaxun Zhang,
[13] Sirui Hong, Mingchen Zhuge, Jiaqi Chen, Xiawu Zheng, Yuheng Cheng, Ceyao                  Pengrui Han, Qipeng Xie, Fuyang Cui, Weijia Zhang, et al. 2025. Where llm
     Zhang, Jinlin Wang, Zili Wang, Steven Ka Shing Yau, Zijuan Lin, Liyang Zhou,              agents fail and how they can learn from failures. arXiv preprint arXiv:2509.25370
     Chenyu Ran, Lingfeng Xiao, Chenglin Wu, and Jürgen Schmidhuber. 2024.                     (2025).
     MetaGPT: Meta Programming for A Multi-Agent Collaborative Framework.
     arXiv:2308.00352 [cs.AI] https://arxiv.org/abs/2308.00352                            Received 20 February 2007; revised 12 March 2009; accepted 5 June 2009
[14] Carlos E Jimenez, John Yang, Alexander Wettig, Shunyu Yao, Kexin Pei, Ofir
     Press, and Karthik Narasimhan. 2023. Swe-bench: Can language models resolve
     real-world github issues? arXiv preprint arXiv:2310.06770 (2023).
[15] Guohao Li, Hasan Abed Al Kader Hammoud, Hani Itani, Dmitrii Khizbullin,
     and Bernard Ghanem. 2023. CAMEL: Communicative Agents for "Mind" Explo-
     ration of Large Language Model Society. In Thirty-seventh Conference on Neural
     Information Processing Systems.
[16] Ruofan Lu, Yichen Li, and Yintong Huo. 2025. Exploring Autonomous Agents: A
     Closer Look at Why They Fail When Completing Tasks. arXiv:2508.13143 [cs.AI]
     https://arxiv.org/abs/2508.13143
[17] Samuele Marro, Emanuele La Malfa, Jesse Wright, Guohao Li, Nigel Shadbolt,
     Michael Wooldridge, and Philip Torr. 2024. A Scalable Communication Protocol
     for Networks of Large Language Models. arXiv:2410.11905 [cs.AI] https://arxiv.
     org/abs/2410.11905
[18] Andrea Matarazzo and Riccardo Torlone. 2025. A Survey on Large Lan-
     guage Models with some Insights on their Capabilities and Limitations.
     arXiv:2501.04040 [cs.CL] https://arxiv.org/abs/2501.04040
[19] Grégoire Mialon, Clémentine Fourrier, Craig Swift, Thomas Wolf, Yann LeCun,
     and Thomas Scialom. 2023. GAIA: a benchmark for General AI Assistants.
     arXiv:2311.12983 [cs.CL] https://arxiv.org/abs/2311.12983
[20] n8n Contributors. 2019. n8n. https://n8n.io.

