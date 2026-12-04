# FAME: QoS-aware Async Service Orchestration for Agentic Workflows
Source: https://arxiv.org/abs/2601.14735
Kind: pdf
Fetched: 2026-10-08T11:55:19.784684+00:00
Tool: pdftotext
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/agentic_factories_survey_202610
Topic: multi_agent_systems

                                         FAME: QoS-aware Async Service Orchestration
                                                   for Agentic Workflows
                                           Haseeb Abdullah Kollorath1 , Vaibhav Jha1 , Varad Kulkarni1 , Vinay1 ,
                                              Nikhil Reddy1 , Anand Eswaran2 , Praveen Jayachandran2 and
                                                                   Yogesh Simmhan1

                                                    1
                                                        Indian Institute of Science, Bangalore 560012 India
                                                              2
                                                                IBM Research Lab, Bangalore, India




arXiv:2601.14735v3 [cs.DC] 10 Aug 2026
                                             haseebabdul1@iisc.ac.in, vaibhavjha@iisc.ac.in
                                                 varadk@iisc.ac.in, simmhan@iisc.ac.in


                                                                               Abstract

                                              Agentic workflows built on Large Language Models (LLMs) increasingly rely
                                          on external tools, with Model Context Protocol (MCP) services emerging as a
                                          common interface for tool discovery and invocation. These workflows are stateful,
                                          bursty and can block for minutes to hours while external tools execute. Always-on
                                          virtual machines and managed agent runtimes simplify deployment, but can over-
                                          provision capacity, bill idle wait time or encounter execution limits for long-running
                                          tool calls. We present FAME, a service-oriented middleware that optimizes MCP-
                                          enabled agentic workflows through modular service orchestration, explicit state
                                          management, MCP service input/output reduction and timeout-safe async invo-
                                          cation for long-running external services. FAME realizes these composite services
                                          using FaaS-based agent roles, persists workflow state through agent memory injec-
                                          tion, and reduces MCP service overhead using S3 handle passing and tool-output
                                          caching. For long-running external MCP tools, FAME checkpoints agent and or-
                                          chestrator state, suspends execution and resumes from callbacks without billing idle
                                          waits. Across 26 short-running service tasks over 10 MCP servers, FAME improves
                                          service-level QoS by reducing infrastructure cost by 8–12× relative to virtual ma-
                                          chines and 43–106× relative to managed runtimes, while reducing latency by up
                                          to 17×, input tokens by up to 88% and total cost by up to 66%. On two long-
                                          running MLZero workloads from MLE-Bench, FAME completes all iterations while
                                          synchronous AWS Step Functions time out, and is 3.64–4.24× cheaper than AWS
                                          Durable Functions at the agent level and 2.67–8.23× cheaper at the orchestrator
                                          level.




                                                                                    1
                                                                        LLMs

                                                         Params for      Decide if Task
               User    Task          Generate Plan      Tool(s) Exec.      Success
                      Request
                      Prompt            Memory

                                      Reason                  Act         Observe
                                      Agent                   Agent         Agent

                                   Query List        Execute Tool API
                                    of Tools

                                MCP Servers
                                         Task Not Completed. Replan
                                 Task Completed. Return Task Response.


Figure 1: Agentic workflow using the ReAct pattern. The agent uses memory and LLM
reasoning to select MCP tools, observes tool outputs, and iterates until task completion.


1    Introduction
Agentic workflows built on Large Language Models (LLMs) combine reasoning, plan-
ning, memory and tool invocation to complete multi-step user tasks. These workflows
are commonly expressed using recurring patterns such as ReAct [39], Reflexion [33] and
LLM Compiler [18], and authored using graph-based frameworks such as LangGraph [21]
and AutoGen [38]. Fig. 1 illustrates this execution model for ReAct: the agent reasons
over the user request and memory, invokes external tools, observes their outputs and it-
erates until the task completes. In practice, these tools are increasingly exposed through
Model Context Protocol (MCP) services, which act as endpoints for tool discovery and
invocation [31, 30]. Thus, the services-computing problem is not only how to build
an agent, but how to compose, manage and optimize stateful tool-using services under
latency, cost and completion constraints.
    Always-on Virtual Machines (VMs), commonly used to host agentic frameworks
as monolithic services [7], and managed agent runtimes such as AWS Bedrock Agent-
Core [10] simplify deployment, but are often inefficient for agentic workflows. Short-
running workflows are bursty across users and tenants, causing VM deployments to
under-utilize provisioned capacity and managed runtimes to incur higher platform charges.
Long-running workflows expose a different failure mode: the agent and orchestrator may
remain allocated while an external MCP tool executes for minutes to hours, even though
they are only waiting for a result. Function-as-a-Service (FaaS) offers elastic scaling and
fine-grained billing [14, 20], but its stateless and time-limited execution model conflicts
with agent memory, large MCP payloads and long external tool calls.
    These observations lead to three service-orchestration gaps. First, agentic work-
flows require explicit state management (memory) across turns, across agent roles and
within long-running iterations. Without this, later turns either fail due to missing
context or repeat earlier tool calls, inflating latency and input tokens [35, 22]. Sec-
ond, MCP service input/output must be treated as a first-class QoS concern. While

                                                 2
MCP is the de facto tool-interface for agentic systems, repeatedly moving large tool
outputs through prompts increases LLM latency, context usage and cost, while naı̈ve
FaaS wrapping of MCP servers can multiply cold starts and redundant tool invoca-
tions [31, 30]. Third, long-running External MCP services require timeout-safe async
invocation. FaaS platforms impose bounded function lifetimes, while durable workflows
and managed runtimes greatly differ in how they bill wait-time, callbacks, checkpoints
and replay [14, 8, 9, 10].
    We present FAME, a FaaS middleware that optimizes MCP-enabled agentic work-
flows for both short-running and long-running MCP services. FAME decomposes agentic
patterns into modular serverless roles, persists workflow state through agent memory
injection, and reduces MCP input/output overhead using S3 handle passing and tool-
output caching. For long-running EMCP tools, FAME checkpoints agent and orches-
trator state, suspends execution while the tool runs, and resumes using callbacks. This
makes the agent–tool and orchestrator–agent bridges timeout-safe, while avoiding billing
of FaaS wait-times.
    We makes these specific contributions in this article:

    1. We identify service runtime trade-offs for MCP-enabled agentic workflows, con-
trasting always-on VM, AWS AgentCore managed-runtime, synchronous Step Func-
tions, AWS Durable Functions (DF) and FAME deployments for bursty short-running
and long-running service workloads (§2).

    2. We design FAME to map ReAct, Reflexion, LLM Compiler and MLZero workflows
to stateful composite services built from modular FaaS agent roles, cross-turn agent
memory management and within-turn checkpoints (§3, §4).

    3. We optimize MCP service invocation through automated FaaS wrapping, S3 han-
dle passing, tool-output caching and callback-based async invocation for long-running
EMCP services (§3.3, §4).

    4. We evaluate FAME on 26 short-tool tasks over 10 MCP services and two long-
running MLZero workloads from MLE-Bench. FAME reduces short-tool invocation cost
by 8–12× relative to VMs and 43–106× relative to managed runtimes, reduces input
tokens by up to 88% and is 3.64–4.24× cheaper than DF at the agent level and 2.67–
8.23× cheaper at the orchestrator level for long-running workflows (§6).

     A preliminary version of this work appeared in IEEE ICWS 2026 [19]. It focused on
short-running agentic applications, cross-turn agent memory injection, and FaaS MCP
optimizations such as S3 handle passing and tool-output caching. This article adds a
critical long-running service-orchestration layer that is increasingly important. It iden-
tifies timeout and idle-billing failure modes (§2.2), introduces within-turn checkpointing
and callback-based suspend/resume across both the agent–tool and orchestrator–agent
bridges (§4), contrasts FAME from DF and Step Functions through checkpoint/replay
and timeout comparisons (§6.5), and evaluates two long-running MLZero workloads from
MLE-Bench (§5, §5).

                                            3
2     Background
Agentic workflows decompose an LLM-driven task into repeated reasoning, tool invoca-
tion, observation and state update steps. In this paper, we evaluate four representative
patterns: ReAct, which iterates over plan–act–observe steps [39]; Reflexion, which adds
self-reflection over failed trajectories [33]; LLM Compiler, which compiles tool calls into
a dependency graph [18]; and MLZero, which uses iterative code generation and execu-
tion for machine-learning engineering tasks [15]. These patterns differ in control flow,
but all form composite services that depend on explicit workflow state and external
MCP service invocation.
    Agent memory is the workflow state that allows an agent to use prior context rather
than restarting from an empty prompt. We distinguish state across three scopes: (i)
Within an invocation across reasoning and tool-use steps, (ii) Across turns within a user
session, and (iii) Across sessions. Prior works identify memory as a core requirement for
agentic systems [35, 22]. In cloud deployments, this state must be externalized because
FaaS functions are stateless. Otherwise, later turns can fail due to missing context or
repeat earlier tool calls, increasing latency and LLM input tokens.
    MCP services provide the tooling plane for these workflows. It exposes tools for
discovery and invocation, while the agent decides which tool to call and how to use
the returned output [31]. This separation improves modularity, but also makes MCP
input/output a systems bottleneck: large tool responses can inflate prompts and LLM
context usage, repeated tool calls can increase latency, and long-running tools can block
agent execution. Recent MCP benchmarks show that practical agentic workloads in-
creasingly compose many MCP tools, making this plane important for runtime perfor-
mance [30, 28].
    Function-as-a-Service (FaaS) platforms such as AWS Lambda and Azure Functions
provide event-driven execution, auto-scaling and fine-grained billing [14, 20]. These
properties match bursty agentic traffic, but FaaS functions are stateless and time-limited.
Thus, an agentic FaaS platform must externalize workflow state, avoid repeatedly mov-
ing large MCP payloads, and handle external tools whose execution exceeds the function
invocation window. AWS Lambda Durable Functions (DF) address long logical execu-
tions by checkpointing progress and resuming from events or callbacks [8, 9]. However,
their cost depends on the number of durable operations, callbacks, checkpoints and re-
play steps. This makes the execution runtime and billing model central to the design of
FaaS-based agentic workflows.
    Next, we present studies that motivate the observed service runtime trade-offs. The
complete workload definitions and platform configurations are described in §5.

2.1   Why FaaS for Bursty Short-running Service Workflows?
Agentic services often see bursty request arrivals across users and tenants. Fig. 2a
compares FAME with EC2 VM-based and AWS AgentCore managed agentic runtimes,
for a representative Research Paper Summarization workflow using ReAct. The workload


                                            4
                                                          Total Cost     Infra Cost   LLM Cost
                               800                                                                                   200



               E2E Times (secs.)                                                                                      Total cost (¢)
                               600                                                                                   150
                               400                                                                                   100
                               200                                                                                   50
                                                              DNF              DNF
                                                                                         DNF
                                                                                         DNF           DNF
                                 0      V2c V4c V8c AC FM         V2c V4c V8c AC FM          V2c V4c V8c AC FM       0
                                                8rps                    24rps                     48rps
               (a) Research Paper Summarization with ReAct on VM, AgentCore,
               and FAME at different RPS.

                                        Infra cost     LLM cost         E2E time      Tool       LLM      Platform

                                                                                                                 10000
                                   60                                                                            8000

                      Cost (¢)                                                                                              Latency (s)
                                   40                                                                            6000
                                                                       3/10 DNF                                  4000
                                   20                                                                            2000
                                    0      AC            VM               SFN            DF            FAME      0
                                             Always-on                                 FaaS
               (b) Long-running MLZero Tabular-2022 on                                                        Always-on
               (AC=AgentCore,    VM) vs FaaS (SFN=Step                                                        Functions,
               DF=Durable Functions, FAME).

Figure 2: Cost–time trade-offs motivating FaaS for agentic workflows. FAME and DF
keep infra cost low during long tool waits; SFN times out on 3/10 coder iterations
(DNF).


issues bursts of 8, 24, and 48 requests/s, followed by 180 s idle periods, repeated five
times.
    FAME lowers platform cost by 8–12× relative to different VM sizes and 43–106×
relative to AgentCore. This is because FaaS scales with the burst and stops billing
during idle periods, while always-on VMs continue to pay for provisioned resources
while managed runtimes charge a premium. Since total cost is still dominated by LLM
token use, the platform-cost reduction translates into an overall 8–43% cost reduction.
FAME’s latency remains comparable to the managed runtime, with modest overhead
relative to the largest VM configuration.

2.2   Why Async Invocation for Long-running External Services?
Long-running agentic workflows expose a different bottleneck. In MLZero from MLE-
Bench [15], the Coder agent invokes an external sandbox MCP service that trains or
evaluates code for minutes to hours. During this period, a synchronous agent does
no useful compute, but the platform may continue billing the agent and orchestrator
runtime.
   Fig. 2b shows this for the Tabular-2022 MLZero workload. VM and AC runtimes
complete the run, but retain billable resources while the sandbox executes, leading to


                                                                           5
35–81× higher cost than FAME. A synchronous AWS Step Function deployment is
cheaper than always-on runtimes, but it blocks inside the constituent Lambda function
and times out on 3 of the 10 Coder iterations, at the 900 s function limit. In contrast,
our async FaaS FAME runtime suspends during the external tool wait and resume from
callbacks, avoiding both idle billing and function timeouts.
    These two observations motivate FAME: short-running service workflows need cross-
turn state and MCP service I/O reduction to control prompt cost and latency, while
long-running External MCP services need timeout-safe async invocation across both the
agent-service and orchestrator-agent bridges.


3     FAME Architecture
FaaS Agentic Workflow Middleware for MCP and Async Execution (FAME) is our
service-oriented middleware for deploying MCP-enabled stateful agentic FaaS work-
flows [31, 30]. We view an agentic workflow as a composite service in which LLM agent
roles provide decision services, MCP services provide tool access, and the orchestrator
manages stateful service composition. This is analogous to QoS-aware service compo-
sition but with LLM-selected service invocations and MCP-specific state and payload
concerns [44, 17].
    Its design follows three principles. First, agentic patterns are decomposed into
role-specific functions, so that each role can be configured, scaled and retried indepen-
dently. Second, workflow state is externalized from the FaaS runtime, allowing session
to preserve context within and across turns without keeping functions alive [14, 20,
35, 22]. Third, FAME optimizes the MCP service plane: short-running MCP services
are wrapped as FaaS endpoints [31, 14, 20], while long-running or resource-heavy ser-
vices remain external and are accessed through async MCP bridges with checkpointed
suspend/resume [8, 9, 13].
    Fig. 3 shows the long-running execution path used for External MCP (EMCP) tools,
while Fig. 10 in Appendix shows a ReAct workflow with short MCP tool-calls. These
principles support the short-tool optimizations evaluated in §6.2–6.4; timeout-safe execu-
tion for long-running external tools is described separately in §4. FAME is open-sourced
at http://github.com/dream-lab/FAME.

3.1   Role-decomposed FaaS Orchestration
FAME maps the agents of an agentic workflow to a set of stateless FaaS roles chore-
ographed by an orchestrator. Each role contains a small LangGraph subgraph [21] with
its own prompt, resource configuration and state interface. MCP tools are invoked
through a service plane that may be FaaS-wrapped for short-running tools or external
for long-running ones [31, 14, 20]. This separation avoids hosting the complete agent
workflow as a monolithic service, while allowing the tool runtime to pick the layer best
suited for its execution needs.



                                            6
                                                                                                             Restore Previous Turn's
                                              Orchestrators                                                  Agent Memory
                                               Step Function             LLM API   Perception Agent
                                                     OR
                                             FaaS Orchestrator
                                                                                     Agent Wrapper                           DynamoDB
            Polled Response {
             "session_id":uuid,                (DF, FAME++)                                                         #0 : DynamoDB Restore
             "Validation_scores":                                                                                   State Summary
             […],                                                                                                   {"turn_metadata":{"user_
             "run_details": ...,}          FaaS Orchestrator                                                        query/…",
                                                                                                                    "agent_trace" :
            Request :
            {"data_repo_s3":url,
                                            Orch Wrapper                           Semantic Agent
                                                                                                                    {"perception/…",
                                                                                                                    :…}
             "session_id": uuid,
             "invoc_id":uuid,
              "user_prompt":"This
              ..."}


                        #4 : S3 List+Read from FO'            ASYNC                                Fmcp
                                                                                                                      Emcp
                        {"NextNode":"semantic/…",
                          "user_prompt":"This ...",           BRIDGE
                                                                                                  Cache
                                                                                                 Manager
                                                                                                                      MCP
                          ...}
                       #1 : S3 Put from FO
                                                                                                   MCP               Server
                                                                                                  Server
                       {"NextNode":”semantic/…”,
                        "session_id":uuid,                                                                           Coding
                         "user_prompt":"This ...",
                         ...}
                                                                                                                    Sandbox
                                                                                   Coder Agent
                                                                                                                            ASYNC
                                            #3 : S3 List+Read from FA'                                                      BRIDGE
                                            {"NextNode":”evaluate/…”,
                                              "generated_code":"",
                                              ...}                                                         #5 : DynamoDB Push State
                                                                                                           Summary
                 S3                        #2 : S3 Put from FA
                                           {"NextNode":”evaluate/…”,
                                                                                                           {"turn_metadata":{"user_
                                                                                                           query/…",
            Checkpoint                      "session_id":uuid,
                                            "generated_code":"",
                                                                                    MCTS Tree              "agent_trace" :
                                                                                                           {"perception/…",
              Store                          ...}                                                          :…}
                                                                                                           Persisting this Turn's
                                                                                                           Agent Memory




Figure 3: Architecture of FAME for long-running External MCP (EMCP) workflows.
The orchestrator and agent roles run as FaaS components, while long-running tools
remain external. FAME checkpoints state and suspends execution across both the
orchestrator-agent and agent-tool bridges, then resumes from callbacks when the down-
stream execution completes.

Table 1: Agentic patterns mapped to FAME. Implementation details are in Ap-
pendix §B.
                  Roles (Lambda,
Pattern                                                  Control Flow                                           Memory Model
                  MB)
                                                         Iterative plan→act→evaluate loop
ReAct             Planner, Actor,                                                           Cumulative intra-session AM
                                                         (Fig. 1); Evaluator routes failure
(RT) [39]         Evaluator (512)                                                           (default)
                                                         feedback to Planner for replanning
                                        Rather than replanning on failure,
Reflexion         Actor, Evaluator,     agent self-reflects on its trajectory; Two-tier: short-term trajectory +
(RX) [33]         Self-Reflection (256) verbal feedback steers subsequent long-term reflections (App. §A.1)
                                        attempts
                                                         Compiles request into DAG of                           Default AM: Planner injects prior
LLM               Planner, Executor,
                                                         concurrent tool calls, exposing                        session context; Joiner saves
Compiler          Joiner (256);
                                                         parallelism where dependencies                         summary, DAG structure, tool
(LM) [18]         TFU (128)
                                                         permit                                                 outputs
            Percep., Semantic, MCTS optimizer [24] iteratively   Default AM via Perception; MCTS
MLZero [15] Coder (512); MCTS, expands tree; Coder generates and tree grown per iteration (code,
            SyncS3 (128)       executes code in sandbox          stdout/err, evals)



   The orchestrator workflow is itself a FaaS function in Fig. 3: it invokes agent roles,
routes workflow state and either waits synchronously for short-running roles or uses the


                                                                             7
async path in §4 for long-running roles.
    Table 1 summarizes the four patterns we implement [39, 33, 18, 15]. They differ
in control flow, from sequential plan–act–evaluate loops to DAG execution and MCTS
search, but all form composite services that depend on workflow state and LLM-directed
MCP service calls [44, 17]. MLZero differs from the first three short-tool patterns
because its Coder role invokes an EMCP sandbox whose execution can exceed the FaaS
function lifetime. We therefore use MLZero as the driving workload for the timeout-safe
async execution design (§4). The agent roles remain FaaS functions, while the long tool
call remains outside FaaS and is accessed through checkpointed async bridges.

3.2   Persistent Agent Memory across Turns
Agentic workflows require state even when each FaaS function is stateless. FAME sep-
arates three forms of state. Client Memory (CM) is the user-visible request and re-
sponse history [22]. Agent Memory (AM) is the workflow execution state, including
intermediate LLM messages, MCP inputs and outputs, tool handles and role-level de-
cisions [35, 22]. The same memory abstraction records tool outputs and handles from
both FaaS-wrapped MCP tools and EMCP tools, so downstream roles can reuse prior
results without depending on where the tool executed. Lastly, the actor memory prompt
is an instruction that tells the Actor when to reuse prior tool outputs rather than issuing
redundant MCP calls.
     Fig. 11 in Appendix illustrates these memory modes for ReAct: empty memory uses
only the current request, client-native memory adds prior user-visible turns, and AM
injects internal execution state to preserve context and avoid redundant tools.
     FAME persists AM in DynamoDB using session and invocation identifiers. On each
workflow invocation, FAME retrieves the relevant prior AM, compresses or replaces large
tool payloads with S3 handles, and injects the resulting state into the role that needs it.
On completion, the Evaluator or Joiner persists the updated state for later turns. This
mechanism avoids the two failure modes seen with stateless execution: later turns can
fail because earlier tool outputs are missing in the state, or they can repeat earlier tool
calls and re-ingest large payloads into the prompt, stressing the LLM context size.
     The memory model is specialized by pattern. ReAct and LLM Compiler use cumu-
lative intra-session AM. Reflexion additionally stores short-term trajectories and long-
term reflections to steer retries. MLZero persists tree state across iterations, including
generated code, execution output, evaluation results, and selected MCTS nodes. These
variants use the same externalization mechanism, but differ in what state each pattern
needs to resume or improve later steps.

3.3   MCP Service Automation and I/O Optimizations
FAME distinguishes between FaaS MCP services and External MCP services. FaaS
MCP services are used for short-running service invocations that can execute within the
function lifetime and benefit from elastic scaling, fine-grained billing, S3 handle passing,


                                             8
caching and consolidation. EMCP services are used for long-running or resource-heavy
service endpoints, such as code-execution sandboxes or scientific services, whose execu-
tion can exceed FaaS limits or require specialized resources [13, 16].
    For EMCP tools, FAME retains the service within their external hosting environment
(e.g., VMs, baremetal). Instead, it optimizes the agent-side communication path using
async dispatch, checkpointed suspension and callback-based resume. For FaaS MCP
tools, FAME wraps MCP servers as FaaS endpoints by normalizing tool inputs and
outputs for HTTP invocation, preserving MCP tool semantics and collecting telemetry
such as execution duration and resource usage. This allows workflow developers to
deploy short-running MCP tools as elastic cloud functions rather than maintaining long-
running services/VMs for bursty interactions.
    FAME applies two input/output optimizations to FaaS MCP tools. First, S3 handle
passing stores large tool outputs in AWS S3 and passes object handles through prompts
and downstream tools. Second, tool-output caching stores deterministic MCP outputs
under argument-derived keys in S3 with developer-configured time-to-live (TTL) values.
These optimizations reduce repeated prompt payloads, redundant tool execution and
LLM input tokens.
    For FaaS MCP services, FAME supports both singleton and consolidated layouts [36].
Singleton deployments assign one function to each MCP service or tool, improving isola-
tion and resource sizing. Consolidated deployments combine frequently co-invoked tools
into one function service, amortizing cold starts and reducing steady-state invocation
overhead.


4    Timeout-safe Async Service Invocation for Long-running
     Workflows
Long-running agentic workflows expose a mismatch between FaaS execution limits and
external service runtimes. In MLZero workloads [15, 13], the Coder agent invokes an
EMCP sandbox that may run training or evaluation jobs for minutes to hours. If the
Coder Lambda function waits synchronously, the FaaS can hit the function lifetime limit.
If the orchestrator waits synchronously for the Coder, the orchestrator also becomes a
long-running FaaS execution, even though it is only waiting for the agent callback. Thus,
timeout-safe service invocation must cover both the agent–tool-service bridge and the
orchestrator–agent bridge.
    Fig. 3 shows this async path in FAME. The agent–tool bridge dispatches the EMCP
tool, checkpoints the agent FaaS’s state and suspends the agent. The orchestrator–
agent bridge dispatches the long-running agent role, checkpoints orchestration FaaS’s
state and suspends the orchestrator. Both bridges resume from callbacks, so neither the
Coder agent nor the orchestrator are billed during the external tool wait.




                                           9
                                          FaaS Agent
                                                                                                                                    EMCP
                Langgraph               Custom S3                                                       Checkpoint Store
                                                                             FAME Wrapper                                     External Sandbox
               Coder Agent              CRUD Store                                                           S3
                                                                                                                                    MCP

                          Node Exec Complete
                      1

                                Evaluates if checkpoint is required
                            Selective Checkpointing for Cost Savings)

                                                    Save state to S3
                                               2

                                                    Acknowledge checkpoint saved
                                                                                                                3
                                       Ack
                                               4

                                                              Dispatch request to EMCP
                      5


                                                         Acknowledge Task received                                                   6

             Agent function suspends

                                                                                        Async callback Response + Task ID
                                                                                                                                      7

                                                           FAME wrapper catches callback & fetches state

                                                    Request checkpoint Task ID
                                                                                   8

                                                    Retrieve state from S3
                                               9

                                                    Return checkpoint state
                                                                                                                10

                                                    Return checkpoint state
                                               11


                           Pass restored state Fused with response)
                                                                                   12


      Agent restores state and resumes next steps




Figure 4: FAME checkpoints state and suspends execution across agent-tool bridges,
then resumes from callbacks when the downstream execution completes. The pattern is
similar for the orch-agent bridge


4.1    Agent–Tool Service Async Bridge
The lower path in Fig. 3 and Fig. 4 detail how an agent invokes a long-running Exter-
nal MCP (EMCP) service without remaining active during the wait. When the agent
dispatches an EMCP call, the service returns an ACK and a MCP TaskId. FAME
uses this TaskId as the LangGraph ThreadId for checkpoint correlation. The agent’s
LangGraph state, agent memory, pending tool-call arguments, service metadata, call-
back target, and execution metadata are serialized through the LangGraph checkpointer
and stored using a custom S3 CRUD backend. The execution metadata also records the
NextNode, which identifies where the agent graph should continue after the tool result
arrives. Once the checkpoint is committed, the Lambda call returns, suspending the
agent FaaS execution.
    The EMCP service returns results through a callback to the agent’s Lambda FunctionUrl.
This avoids polling, whose cost grows with the number of status checks, and instead
makes response delivery independent of the tool duration. The callback enters a FAME
resume-mode path in the Lambda handler, uses the returned TaskId/ThreadId to lo-
cate the latest S3 checkpoint, deserializes the LangGraph state, attaches the tool result
or S3 result handle, and resumes execution from the stored NextNode. Thus, the agent
consumes FaaS time only for dispatch, checkpoint, callback, restore and resume.



                                                                               10
4.2   Orchestrator–Agent Async Bridge
The upper path in Fig. 3 applies the same suspend/resume pattern between the orches-
trator and a long-running agent role such as the Coder, analogous to Fig. 4 but with
orchestrator being the FaaS and Coder being the long duration invocation. The or-
chestrator internally uses a LangGraph wrapper for the long-running agent call. Before
dispatching the Coder, FAME checkpoints the orchestration state, pending agent invo-
cation metadata, callback target, and continuation state through the same S3-backed
checkpointing interface. The orchestrator then invokes the Coder asynchronously and
returns after receiving an ACK, rather than waiting while the Coder blocks on the
EMCP sandbox.
     When the Coder completes, it invokes the orchestrator callback. The callback re-
stores the orchestration checkpoint from S3, attaches the Coder result to the workflow
state, and resumes the orchestrator from the resume point. This separates the billable
lifetime of the orchestrator from the billable time of the Coder and the external sandbox,
while preserving the same logical workflow order as synchronous execution.

4.3   Selective Checkpointing
FAME builds on the LangGraph checkpointer but replaces the default checkpoint store
with a custom S3 CRUD backend [23]. A naı̈ve implementation checkpoints every graph
node, which increases S3 Put/List/Get operations and callback-restore overhead. FAME
instead adds a checkpoint required state flag. Nodes that can dispatch a long-
running service set this flag before execution; other nodes remain on the synchronous
inline path.
    The long/short decision is made from the MCP service profile by the workflow de-
signer rather than by waiting at runtime; short-running FaaS MCP services execute
synchronously. EMCP services are marked async when they use external resources,
have tool-side timeouts that can approach/exceed the Lambda limit, or are known from
the workflow design to run for minutes to hours, e.g., the MLZero sandbox.
    Selective checkpointing is the key distinction between FAME and durable execution
platforms such as AWS DF, which records durable operations and replays execution
on resume [8, 9]. FAME stores explicit LangGraph state only at service suspension
boundaries, i.e., the two bridges. Implementation details are in Appendix §B.

4.4   Cost Implications
The async design changes the cost driver from wait duration to resume operations. In
synchronous VM, AgentCore or Step Functions, platform cost scales with the EMCP
wait because the agent or orchestrator remains allocated. Polling also scales with wait
duration through repeated billed checks. FAME instead uses callbacks: EMCP invokes
the agent FunctionUrl, and the agent invokes the orchestrator callback, so cost is
independent of tool runtime after dispatch.



                                           11
    A FAME checkpoint set uses (cheaper) S3 Put, List and Get: storing the serialized
LangGraph checkpoint, finding the latest checkpoint for the ThreadId, and restoring
it on callback. DF instead charges durable invoke, callback, step, data-written
and replay operations. Thus, FAME may store larger explicit checkpoints but for fewer
durable operations, and avoids replaying intermediate graph steps.
    This explains the long-running results in §6.5: Step Functions times out on syn-
chronous waits, DF and FAME avoid the timeout, and FAME is cheaper because it
checkpoints only at service suspension boundaries using the LangGraph state and S3-
backed checkpoint store.


5     Service Workloads and Experimental Setup
We evaluate FAME along two service-execution dimensions. First, we study short-
running MCP service invocations using ReAct, Reflexion and LLM Compiler across four
applications and five memory/cache configurations. These workloads stress cross-turn
service context, MCP service input/output reduction, FaaS MCP wrapping, caching
and S3 handle passing. Second, we study long-running EMCP services using MLZero
on two MLE-Bench tasks. These stress timeout-safe async service invocation, within-
turn checkpointing, callback-based suspend/resume and idle-billing across service run-
times. Accordingly, short-running workflows are orchestrated with AWS Step Functions,
whereas long-running EMCP workflows use FAME’s callback-driven async orchestrator.
    All experiments run on AWS ap-south-1. Short-tool workflows use AWS Lambda
and Step Functions, with all agent roles calling the OpenAI GPT-4o-mini endpoint.
Long-running MLZero workflows use Deepseek-V4-pro through OpenRouter across all
platform configurations; both use temperature= 0. For each comparison, prompts,
services, model settings and task inputs are fixed. So measured differences reflect service
runtime, memory, MCP service I/O and checkpointing behavior rather than prompt or
service variation.

5.1     Short-running MCP Service Workloads
The short-running workloads span multi-turn applications, benchmark tasks, payload-
heavy service interactions and payload-light database lookups. The MCP tools are
exposed through FaaS MCP service deployments, allowing FAME to apply S3 handle
passing, service-output caching and singleton or consolidated MCP layouts. In total,
these exercise 26 service tasks over 10 MCP services and 54 exposed tools, of which 24
tools are invoked by the evaluated tasks.

5.1.1    Research Paper Summarization (RS)

This is a three-turn session that summarizes a paper from its title [32]. The Q1–
Q3 prompts ask for the introduction and contributions, methods and analysis, and
conclusions and implications. The expected Q1 execution downloads the paper PDF


                                            12
using an ArXiv MCP service [1] and summarizes sections using a RAG MCP service [4].
The user does not repeat the paper title in Q2 or Q3, so later turns must recall the
Q1 paper context through memory injection rather than re-discovering/processing the
PDF. We evaluate three papers (P1–P3) of sizes 5.6 MB, 2.1 MB, and 3.7 MB [19]. This
workload is payload-heavy because tools fetch and process large PDF artifacts.

5.1.2    Log Analytics (LA)

This is a three-turn session over system logs [19]. The prompts count error states,
summarize timestamp statistics for the most frequent error, and generate comparative
statistics with a visualization. The workflow uses 3 MCP servers: Log Analyzer for
fetching and filtering logs [3], Calculator for aggregate statistics [2], and Visualization for
generating and executing plotting code [5]. We evaluate Apache, Hadoop and OpenSSH
three log files (F1–F3) of sizes 170 KB, 380 KB and 220 KB from LogHub [43]. FAME’s
pass by reference optimization using S3 handles is to avoid repeatedly embedding log
contents in prompts.

5.1.3    TauBench (TB)

This evaluates multi-turn agentic workflows in task-oriented domains [11]. We use 10
read-only tasks from the airline domain, covering reservation retrieval, membership
checks and policy enforcement. The database is hosted on an EC2 VM, and database
operations are exposed as MCP tools. These tasks are payload-light, so caching has
limited benefit; memory primarily avoids redundant tool calls and preserves prior task
context.

5.1.4    LiveMCPBench (LM)

This evaluates agentic workflows that coordinate across multiple MCP servers for real-
world tasks [30]. We select 10 tasks covering report generation, trend analysis over
GitHub and arXiv, web reconnaissance and news/financial aggregation. These are single-
turn tasks but often payload-heavy, producing PDF/Markdown/JSON artifacts. They
stress S3 handle passing and MCP input/output reduction, while cache hits are less
common because task-local tool calls usually have unique signatures.

5.2     Long-running External MCP Service Workloads
We use MLZero for long-running EMCP service evaluation [15]. It decomposes Machine-
Learning Engineering (MLE) into Perception, Semantic, Coder and MCTS roles. Coder
invokes an EMCP sandbox service that executes generated code, trains models and
returns evaluation results. This tool execution can exceed a single FaaS invocation
window, so the sandbox remains external while FAME leverages async operations across
the bridges.
    We evaluate two MLE-Bench tasks [13]. Tabular-2022 trains a binary classifier over
a 0.57 MB dataset and runs for 10 MCTS iterations. Dog-Breed trains a multi-class

                                              13
image classifier over a 0.75 MB dataset and runs for 3 iterations. The EMCP sandbox
runs in a Docker container on an EC2 m6i.xlarge instance and enforces a 1 hour tool-
side timeout. The service has four tools: exec sandbox, write file, read file
and kill processes. Each configuration has its own sandbox to avoid interference.

5.3   Service Runtime Baselines
For the bursty short-tool study, we compare FAME against two service runtime classes.
The VM baseline hosts the same agent graphs and MCP servers on EC2 c7i.* in-
stances with 2/4/8 vCPUs. The managed-runtime uses AWS Bedrock AgentCore (AC)
with distributed agent runtimes. All baselines use identical tools, prompts, model set-
tings and task inputs.
    For long-running EMCP workflows, we compare five service runtime configurations.
VM deploys the same agent graphs on a single EC2 c7i.large; only the agent-side
EC2 wall-clock time is counted as VM cost. AC deploys the distributed agent graphs on
AgentCore. Step Functions uses AWS Lambda functions, which lack checkpointing,
so the Coder Lambda waits synchronously for EMCP completion. DF deploys the
orchestrator and Coder using AWS Durable Functions with native checkpointing [8, 9].
FAME enables selective checkpointing and suspend/resume for both async bridges.
Appendix Table 5 contrasts these runtimes.

5.4   Configurations
For short-running service workloads, we evaluate five memory/cache configurations. E
uses empty memory and provides no prior context across turns. N uses client-native
memory, consisting of prior user prompts and final responses. C enables MCP service-
output caching without agent memory. M enables agent memory injection, where prior
execution state and S3 handles are retrieved and injected into the workflow. MC com-
bines agent memory and MCP caching. These separate the effects of user-visible history,
internal service execution state and deterministic service reuse (Details in Appendix § C-
A).
    For C and MC, FAME wrappers enable S3-based MCP caching with developer-set
TTL; we default to a 1-day TTL, and the S3 MCP cache is flushed between independent
runs. The actor memory prompt is enabled for M and MC. It instructs the Actor to
inspect prior service messages and reuse matching service outputs before issuing new
MCP calls.
    For long-running EMCP service workloads, we exercise the runtime platforms rather
than memory/cache variants: VM, AC, synchronous Step Functions, DF and FAME;
we use the M variant for FAME.

5.5   Metrics and Cost Accounting
For short-running service workloads, we report end-to-end (E2E) latency per session,
per-turn latency, LLM input and output tokens, monetary cost, Actor-level latency


                                           14
splits, MCP service invocations and cache hits. Monetary cost includes LLM tokens and
FaaS components such as Lambda, Step Functions, DynamoDB and S3. Deterministic
tasks such as LA and TB are validated against expected outputs, while non-deterministic
ones such as RS are checked using a predefined LLM rubric. We report averages over
three independent runs.
    For long-running EMCP service workloads, we isolate agent and orchestrator be-
havior, and report infrastructure cost, checkpoint operation cost, storage cost, billed
duration, infrastructure latency and Did Not Finish (DNF) outcomes; LLM, external
service execution and application-function costs are common across runtimes. Stacked
bars decompose infrastructure cost into cold-start overhead, communication/compute
and checkpoint operations/storage, while markers report latency and billed duration.
All long-running values use the median run, selected by E2E latency across three trials.
    While AC does not bill idle CPU during pure I/O waits, long-running sessions are
billed for retaining memory footprint and active background work such as waiting for
long tool-calls [10]. In contrast, FAME fully suspends the FaaS agent and orchestrator
and resumes only on callback, mitigating billed time.
    Costs are computed from metered durations, storage operations and token counts
using provider pricing for the same region and time window. Absolute costs are as listed
by provider, but the relative trends are driven by service runtime semantics: always-on
runtimes bill idle waits, synchronous FaaS can hit function lifetime limits, and async
FaaS shifts cost to dispatch, checkpoint, callback, restore and resume.


6     Experimental Results
We first evaluate how service runtime choice affects cost and latency for bursty short-
running MCP service workflows (§6.1), then quantify how agent memory and MCP
service I/O optimizations affect completion, latency, tokens and cost (§6.2–6.3). We next
examine generalization across agentic benchmarks (§6.4), and finally evaluate timeout-
safe async service invocation for long-running EMCP workflows (§6.5). We close with a
discussion of limitations (§6.6).

6.1   Service Runtime Choice Affects Cost and Latency
Fig. 2a summarizes the bursty RPS sweep described in §2.1. FAME achieves 8–12×
lower platform cost than VM deployments and 43–106× lower platform cost than AC.
This is because FAME scales FaaS capacity with the burst and stops billing during
idle intervals, while VM deployments continue paying for provisioned instances and AC
charges managed runtimes during the workflow.
    The platform-cost reduction translates into an 8–43% reduction in total cost, since
LLM token charges still dominate the end-to-end bill. Latency remains comparable to
AC and has a modest 1.4–2.2× overhead relative to the largest VM configuration. This
is the expected trade-off: the largest VM keeps capacity warm and can reduce latency,
but it pays higher for that capacity even during idle periods.


                                           15
                  225                                                          6                                      200                                                 10
                               Plan (Light)     Evaluate (Dark)




 Avg. Time (seconds)                                                          Avg. MCP Tool Calls    Avg. Time (seconds)                                                  Avg. MCP Tool Calls
                               Act (Medium)     MCP Tool Calls                                                        160                                                 8
                  150                                                          4
                                                                                                                      120                                                 6
                                                                                                                           80                                             4
                       75                                                      2
                                                                                                                           40                                             2
                                          DNF                DNF                                                                            DNF            DNF
                        0                                                      0                                            0                                             0
                            E N C MMC         E N C MMC           E N C MMC                                                     E N C MMC    E N C MMC      E N C MMC
                             Query1             Query2             Query3                                                        Query1           Query2         Query3
                             (a) Research Summary (RS/P1)                                                                          (b) Log Analytics (LA/F1)

                  125                                                          5                                      250                                                 15




 Avg. Time (seconds)                                                          Avg. MCP Tool Calls    Avg. Time (seconds)                                                  Avg. MCP Tool Calls
                  100                                                          4                                      200                                                 12
                                                                                                                      150                                                 9
                       50                                                      2                                      100                                                 6

                        DNF
                                                                                                                           50                                             3
                        DNF               DNF                DNF                                                                            DNF            DNF
                        0                                                      0                                            0                                             0
                            E N C MMC         E N C MMC           E N C MMC                                                     E N C MMC    E N C MMC      E N C MMC
                             Query1             Query2             Query3                                                        Query1           Query2         Query3
                             (c) Research Summary (RS/P2)                                                                          (d) Log Analytics (LA/F2)

Figure 5: Average per-turn latency for ReAct on Research Summarization and Log An-
alytics. Memory and MCP optimizations reduce later-turn latency by avoiding repeated
tool calls and large prompt payloads.


    These results support using FaaS as the default service runtime for bursty short-
running agentic service workflows. The benefit is strongest when request arrivals are
sparse or bursty and when the VM baseline is sized for peak demand. The remaining cost
is dominated by LLM input tokens, which motivates the memory and MCP input/output
optimizations evaluated next.

6.2                     Stateful Service Context Improves Completion and Latency

Stateful service context is needed for multi-turn sessions. Fig. 5 shows per-turn latency for
ReAct on RS and LA. Without persisted context, E DNFs on later turns for all four
input files, i.e., queries Q2/Q3 for RS/P1, RS/P2, LA/F1 and LA/F2. N completes
more often because it includes prior user-visible turns, but it still repeats work because
it lacks the internal service trace and S3 handles stored in AM. In contrast, M and
MC inject prior execution state and reuse tool outputs, improving the success rate and
avoiding redundant MCP calls. Plots and analysis for P3/F3 are in Appendix D.1.
Memory and MCP optimizations reduce latency on payload-heavy workflows. On RS/P1,
Q1 latency drops from about 100 s under E and 75 s under N to about 25 s under
C/M/MC (Fig. 5a). The later-turn effect is larger: RS/P1 Q3 is DNF under E, about
200 s under N, and about 20–35 s under C/M/MC. LA shows the same pattern: LA/F2
Q3 falls from about 190 s under N to about 40–55 s under C/M/MC (Fig. 5d). This


                                                                                                    16
                8K                                              2.00                                                                                          2.50
                                                                                                                   Planner input        Evaluator output
                                                                                                          10K      Planner output       Total cost
                                                                                                                                                              2.00

 Avg. Input (10×)
                6K                                              1.50                                               Actor input          Infra cost


                                                                                       Avg. Input (10×)
                                                                  Avg. Cost (¢)
                                                                                                                   Actor output         LLM cost



                                                                                                                                                                Avg. Cost (¢)
                                                                                                      7.5K         Evaluator input
                                                                                                                                                              1.50


 and Output Tok.                                                                       and Output Tok.
                4K                                              1.00
                                                                                                          5K                                                  1.00
                2K                                              0.50                                  2.5K                                                    0.50
                                  DNF            DNF                                                                          DNF                DNF
                    0                                           0.00                                        0                                                 0.00
                        E N C M MC E N C M MC E N C M MC                                                        E N C M MC E N C M MC E N C M MC
                         Query1         Query2         Query3                                                    Query1              Query2          Query3
                         (a) Research Summary (RS/P1)                                                             (b) Log Analytics (LA/F1)

                6K                                              2.00                                      10K                                                 2.50

                                                                                                                                                              2.00

 Avg. Input (10×)
                                                                1.50

                                                                                       Avg. Input (10×)
                                                                                                      7.5K



                                                                  Avg. Cost (¢)                                                                                 Avg. Cost (¢)
                4K
                                                                                                                                                              1.50


 and Output Tok.                                                                       and Output Tok.
                                                                1.00                                      5K
                                                                                                                                                              1.00
                2K
                                                                0.50                                  2.5K
                                                                                                                                                              0.50
                    DNF           DNF            DNF
                    DNF
                    0                                           0.00                                        0                                                 0.00
                        E N C M MC E N C M MC E N C M MC                                                        E N C M MC E N C M MC E N C M MC
                         Query1         Query2         Query3                                                    Query1              Query2          Query3
                         (c) Research Summary (RS/P2)                                                             (d) Log Analytics (LA/F2)

Figure 6: Input/output tokens and cost for ReAct. Each pair of bars reports input
tokens, scaled by 10×, and output tokens; markers report LLM, FaaS agent and FaaS
MCP cost.

is because caching and S3 handle passing avoid re-ingesting large artifacts, while AM
avoids repeated tool calls.
The benefit depends on the agentic pattern. Reflexion follows the same trend as ReAct,
with up to 17× lower E2E latency by using persisted trajectories and reflections to steer
retries. LLM Compiler shows smaller gains on RS and weaker results on LA because
single-shot DAG planning can mis-reference intermediate outputs, trigger executor fail-
ures and cause expensive replans; detailed Reflexion and LLM Compiler plots are in
Appendix §D.2. This indicates that FAME’s optimizations behave as intended, while
the realized gain depends on the control-flow robustness of the agentic pattern.
Summary. For multi-turn short-tool workflows, agent memory is both a correctness
mechanism and a performance optimization. It preserves the internal execution state
needed by later turns, while S3 handles and caching reduce repeated MCP input/output.
The gains are largest when workflows move large files and modest when tool outputs
are already compact.

6.3                 Token and Cost Savings

Reducing MCP service payloads is the dominant cost lever. Fig. 6 shows that input tokens
dominate output tokens for the evaluated ReAct workloads. On RS/P1, the Q3 N
input bar is the largest in the panel, while C/M/MC reduce it by roughly an order


                                                                                  17
                     200                                                      140




 Total E2E Time (secs.)                                   Total E2E Time (secs.)
                     175     N                                                120
                     150     MC                                               100
                     125                                                       80
                     100
                                                                               60
                      75
                      50                                                       40
                      25                                                       20
                       0 T1 T2 T3 T4 T5 T6 T7 T8 T9 T10                         0 T1 T2 T3 T4 T5 T6 T7 T8 T9 T10
                          (a) LiveMCP Bench ReAct                                     (b) Tau Bench ReAct

Figure 7: Per-task latency on LiveMCPBench and TauBench under ReAct, comparing
client-native memory N against agent memory with caching MC.


of magnitude (Fig. 6a). Aggregated over the session, E and N consume 35,646 and
33,277 input tokens, while M/C/MC reduce this to 4,536–6,013 input tokens. This is
an ≈ 85% reduction from reusing AM and S3 handles instead of repeatedly inserting
large tool outputs into prompts. Detailed latency and cost/token results for Reflexion
and LLM Compiler are in Appendix §D.2.
Token savings translate into end-to-end cost savings. For RS, the token reduction lowers
total cost by ≈ 5.2× on P1 and ≈ 9.3× on P3 relative to N. The same qualitative trend
appears in LA: for LA/F1 Q3, N has the largest input-token bar in the panel, while
C/M/MC are visibly lower and also reduce the LLM-cost marker (Fig. 6b). Reflexion
follows the same trend, with up to ≈ 84% fewer input tokens and order-of-magnitude
cost reduction on RS. LLM Compiler reduces tokens by 66–74% on RS, but its gains do
not always transfer to LA because plan-quality errors trigger replans and inflate token
use.
LLM cost dominates FaaS platform cost for short-tool workflows. Across short-tool appli-
cations, LLM cost accounts for ≈ 61–94% of total cost. Thus, reducing input tokens
through AM, S3 handle passing and caching has a larger effect on total cost than reduc-
ing Lambda or Step Functions execution time alone. E.g., 50, 000 input tokens with the
GPT model cost ¢0.75, while ≈ 50 s of Step Functions execution costs ¢0.085, about 9×
lower.
Summary. For short-tool workflows, FAME reduces cost primarily by avoiding re-
peated prompt payloads rather than by reducing FaaS execution cost alone. Agent
memory removes repeated tool/action traces across turns, while S3 handles and caching
prevent large artifacts from re-entering prompts. This is why MC gives the strongest
savings on payload-heavy workloads: up to 88% input-token reduction and up to 66%
total-cost reduction for the evaluated short-tool workloads.




                                                          18
Table 2: ReAct task success and cache behavior under memory/cache configurations.
Hits are cache hits over MCP lookups under C and MC.
           App                       Success Cache hits (C) Cache hits (MC)
           RS (3 runs)                 3/3         6/22 (27%)     0/16 (0%)
           LA (3 runs)                 3/3         11/54 (20%)   10/55 (18%)
           TauBench (10 tasks)        10/10         0/46 (0%)      0/9 (0%)
           LiveMCPBench (10 tasks)    10/10             -         0/24 (0%)


6.4   Applicability Across Agentic Service Benchmarks

Payload-heavy benchmark tasks benefit most from FAME. Fig. 7a shows that MC reduces
latency across most LiveMCPBench tasks. For example, task T9 falls from ≈ 170 s
under N to ≈ 85 s under MC, and T2 drops from ≈ 80 s to ≈ 40 s. These tasks often
coordinate multiple MCP tools and produce large PDF/Markdown/JSON artifacts. S3
handle passing and AM reduce the amount of artifact data reintroduced into prompts, so
the gains are largest for document generation, report generation and trend-aggregation
tasks.
Payload-light benchmark tasks show smaller and mixed latency effects. TauBench tasks are
primarily database-style lookups and policy checks with compact tool outputs. Fig. 7b
shows that MC improves some tasks, such as T8, which falls from ≈ 80 s to ≈ 60 s,
and T10, which falls from ≈ 80 s to ≈ 60 s. However, some tasks are similar or slightly
slower under MC, such as T7, where both configurations are ≈ 110 s, and T6, where
MC is modestly higher. Thus, TauBench confirms functional applicability and bounded
overhead on payload-light tasks, but does not show the large latency gains seen on
payload-heavy workloads.
Caching helps only when deterministic reuse exists. Table 2 shows that cache hits occur for
RS and LA, where repeated deterministic tool calls arise across turns. On RS, C records
27% cache hits, while MC records no cache hits because AM prevents the repeated tool
calls from being issued. On LA, both C and MC observe cache hits at about 18–20%
because later turns reuse intermediate log-processing outputs. In contrast, TauBench
and LiveMCPBench show 0 cache hits, consistent with unique lookup keys or single-turn
task-local tool calls.
Summary. The benchmark results show that FAME is not tied to one application.
It provides the largest gains for payload-heavy workflows that exchange large artifacts
through MCP tools, while maintaining successful execution on payload-light workflows
where the latency effect is smaller or neutral. The relative contribution of each opti-
mization depends on workload structure: AM helps multi-turn context reuse, S3 handles
help large artifacts, and caching helps repeated calls.

6.5   FAME Cost Analysis for Long-running Workflows

Synchronous service invocation either times out or bills idle waits. Fig. 8 shows the cost-
time trade-off for the Coder agent and orchestrator on the two MLZero workloads.

                                              19
             Comms+Compute             Cold Start        Total Latency   e2e Min-Max                                   Orch Cost        Checkpoint         Comms+Compute       Cold Start
                                                                                                                       Coder Cost       Checkpoint         Comms+Compute       Cold Start

                       0.48                   48 0.24                       48                                                 0.24                  24 0.12                    24



                                                                                  Orch Latency (s)                                                                                 Orch Latency (s)
                       0.40                   40 0.20                       40

                                                                                                               Orch Cost (¢)
                                                                                                                               0.20                  20 0.10                    20

       Orch Cost (¢)
                                      3/10
                                      DNF                                                                                                      2/3
                                                                                                                                               DNF

                       0.32                   32 0.16                       32                                                 0.16                  16 0.08                    16


                                                                                                             Coder Cost (¢) (3×)                                                 Coder Latency (s) (3×)
                       0.24                   24 0.12                       24


                                                                                Coder Latency (s) (4×)
                                                                                                                               0.12                  12 0.06                    12

     Coder Cost (¢) (4×)
                       0.16                   16 0.08                       16                                                 0.08                  8 0.04                     8
                       0.08                   8   0.04                      8                                                  0.04                  4 0.02                     4
                       0.00                   0   0.00                      0                                                  0.00                  0 0.00                     0
                              AC Step                         DF    FAME                                                              AC Step                     DF    FAME
                                 (a) Tabular-2022                                                                                             (b) Dog-Breed

Figure 8: MLZero orchestrator and Coder-agent cost-time trade-offs across AgentCore
(AC), synchronous Step Functions, Durable Functions (DF), and FAME. Synchronous
service runtimes either retain billable resources during EMCP waits or time out, while
async service runtimes suspend during EMCP execution.


                    Orch Cost                DF Data     FAME Data                                                       Orch Cost           DF Invoke       DF Step          FAME Ops
                    Coder Cost               DF Data     FAME Data                                                       Coder Cost          DF Callback     DF Overhead      FAME Ops
                    Invoke/Callback          DF Step     Total Ops       Data Size                                    0.07                   70            0.07                 2800
           0.21                      210               0.21                 7000
                                                                                                                      0.06                   60            0.06                 2400
           0.18                      180               0.18                 6000



                                                                                          Data Size (KB)                                                                                Data Size (KB)
           0.15                      150               0.15                 5000                                      0.05                   50            0.05                 2000
                                      Op Count                                                                                                 Op Count
  Cost (¢)                                                                                                  Cost (¢)
           0.12                      120               0.12                 4000                                      0.04                   40            0.04                 1600
           0.09                      90                0.09                 3000                                      0.03                   30            0.03                 1200
           0.06                       Cost (¢)
                                     60                0.06                 2000                                      0.02                   20Cost (¢)    0.02                 800
           0.03                      30                0.03        2e-42e-4 1000                                      0.01                   10            0.01        6e-58e-5 400
           0.00                      0                 0.00                 0                                         0.00                   0             0.00                 0
                           DF FAME                             DF FAME                                                             DF FAME                         DF FAME
                           Ops Ops                            Data Data                                                            Ops Ops                        Data Data
                                 (a) Tabular-2022                                                                                             (b) Dog-Breed

Figure 9: MLZero checkpoint operation and storage breakdown for DF and FAME.
FAME reduces operation cost through selective checkpointing and reduces storage cost
despite storing larger checkpoint objects.


Synchronous Step Functions times out when the Coder Lambda waits beyond the FaaS
lifetime, failing on 3 of 10 Coder iterations for Tabular-2022 (Fig. 8a) and 2 of 3 itera-
tions for Dog-Breed (Fig. 8b). Appendix Fig. 12 shows the per-iteration Tabular-2022
behavior. AC completes the runs, but its billed cost is dominated by the long active-
task window: for Tabular-2022, the Coder performs 168 s of useful compute over 6,810 s
of billed session activity, and the orchestrator performs 11.2 s of useful compute over
7,279 s of billed session activity.
Async service invocation reduces Coder-agent cost. Among async deployments, FAME
reduces Coder-agent infrastructure cost relative to DF. On Tabular-2022, FAME costs
0.083¢ compared to DF’s 0.30¢, making FAME 3.64× cheaper; its runtime latency is also
lower at 52.3 s compared to 136.7 s for DF (Fig. 8a). On Dog-Breed, FAME costs 0.022¢
compared to DF’s 0.094¢, making FAME 4.24× cheaper, with 12.5 s latency compared
to 43.3 s for DF (Fig. 8b). This gain comes from checkpointing only at suspension points


                                                                                                           20
rather than using log-based replay for the full durable execution. E.g., in Tabular-2022,
FAME checkpoints only at the 40 async call nodes while DF checkpoints after every
node/step resulting in an additional 60 steps.
Async orchestration reduces orchestrator cost. The orchestrator shows the same trend. On
Tabular-2022, FAME costs 0.042¢ at the orchestrator level, compared to 0.11¢ for DF
and 0.32¢ for Step Functions, giving 2.67× and 7.25× lower cost respectively (Fig. 8a).
On Dog-Breed, FAME costs 0.014¢, compared to 0.039¢ for DF and 0.11¢ for Step
Functions, giving 2.79× and 8.23× lower cost respectively (Fig. 8b). The corresponding
runtime latencies are comparable across async orchestrators, which indicates that the
main benefit is on cost rather than latency alone.
Checkpoint operation cost explains the difference from DF. Fig. 9 decomposes the check-
point cost. For the Agent–Tool bridge on Tabular-2022, FAME’s S3 Put/List/Get oper-
ation set costs 0.044¢, compared to 0.103¢ for DF callbacks alone; after adding DF step
overhead, FAME’s operation cost is about 3.7× lower (Fig. 9a). For Dog-Breed, the same
trend holds, with FAME operation cost about 3.8× lower than DF after step overhead
(Fig. 9b). Although FAME stores larger checkpoint objects, S3 storage is cheaper in
this regime, yielding 95.2× lower storage cost for Tabular-2022 and 175× lower storage
cost for Dog-Breed at the Coder level. Appendix §E gives the Tabular-2022 operation
and storage breakdown. The agent–tool checkpoint storage costs are 95.2× cheaper for
FAME than DF despite being larger in size by 3.4×. The orchestrator checkpoint is
similarly 142.1× cheaper on storage costs than DF despite 2.28× larger size. These
gains are a direct consequence of FAME leveraging S3, whose storage costs are 324×
cheaper than DF.
Summary. For long-running EMCP workflows, timeout-safe execution requires async
handling at both bridges. Suspending only the Coder avoids the agent-side wait, but
the orchestrator still remains billable unless the orchestrator–agent bridge also suspends.
FAME applies selective checkpointing at both levels, so its cost scales with checkpoint,
callback and resume operations rather than with the external tool wait-time.

6.6   Discussion
Our evaluation focuses on service execution behavior rather than agent-quality bench-
marking. We fix prompts, tools, model settings, decoding parameters and task inputs
across configurations, and report systems metrics such as latency, tokens, infrastructure
cost, checkpoint cost, billed duration and DNF outcomes. This isolates service runtime,
memory, MCP service I/O and checkpointing effects, but does not claim that FAME
improves the semantic quality of the underlying LLM agent.
    The results are scoped to AWS ap-south-1, 26 short-running service tasks over
10 MCP servers, and two long-running MLZero workloads from MLE-Bench. Absolute
costs depend on provider pricing and implementation choices, but the main trends follow
from service runtime semantics: VM and managed runtimes bill idle and background
task waits, synchronous FaaS can hit function lifetime limits, and async FaaS shifts


                                            21
cost to checkpoint, callback and resume operations. FAME provides timeout-safe async
service invocation, not exhaustive fault tolerance: callbacks are keyed to suspended
executions for idempotent resume, but recovery from lost callbacks, storage outages,
checkpoint corruption and adversarial MCP outputs remains future work.


7    Related Work
7.0.1   Agentic workflows on FaaS

Prior works examine QoS-aware service composition, service placement, and FaaS func-
tion delivery for conventional service workloads [44, 17, 40]. But few explore agentic
workflow service orchestration on FaaS runtimes. AgentX [36] proposes using Step Func-
tions to orchestrate agents, but its design focuses on basic serverless control flow and
does not evaluate realistic MCP-enabled workflows, cross-turn memory, FaaS MCP opti-
mizations, or long-running external tools. In contrast, FAME implements and evaluates
ReAct, Reflexion, LLM Compiler and MLZero on FaaS, separates agent roles from the
MCP tool plane, and quantifies latency, token, cost, timeout and checkpoint behavior
across short-tool and long-tool workloads.
    Serverless workflow systems and FaaS orchestration have been studied extensively
for event-driven cloud applications [14, 20]. These systems provide elasticity and fine-
grained billing, but the agentic setting introduces two additional requirements: LLM-
driven workflows must preserve conversational and execution state across turns, and tool
calls can produce large prompt payloads or block for long durations. FAME addresses
these requirements by combining cross-turn agent memory, S3 handle passing, MCP
tool-output caching, and callback-based suspend/resume. Thus, FAME is not only a
mapping of agents to functions, but a service execution runtime specialized for MCP-
enabled agentic workflows.

7.0.2   Agentic frameworks and memory

Agentic frameworks such as LangGraph [21], AutoGen [38] and related graph-based
approaches [12, 29] provide abstractions for composing LLM calls, tools and control-flow
edges. These simplify application authoring, but they do not by themselves determine an
efficient cloud runtime. A LangGraph workflow can be hosted monolithically on a VM,
deployed through managed runtimes or decomposed into FaaS roles. FAME takes the
latter path and adds the missing deployment mechanisms: per-role FaaS orchestration,
durable cross-turn state, MCP I/O reduction and async bridges for long-running tools.
     Memory is a core requirement for agentic systems [35, 22]. Prior framework support
typically focuses on what memory is exposed to the LLM, such as conversational history,
summaries or tool messages. FAME instead treats memory as a systems primitive. It
distinguishes client-visible history from internal agent memory, persists execution state
outside the FaaS runtime, injects only the state needed by subsequent roles, and replaces
large tool outputs with S3 handles. This makes memory both a correctness mechanism


                                           22
for later turns and a cost mechanism for reducing prompt and tool call bloat.

7.0.3   MCP protocols and tool-plane optimization

MCP standardizes how agents discover and invoke tools [31]. Recent MCP benchmarks
and directories focus on tool-use capability, task coverage, and benchmark construc-
tion [30, 26, 37]. These efforts are complementary to FAME: they help define realistic
tool-using workloads, while FAME studies how such workloads should be deployed and
optimized on cloud execution substrates. In particular, FAME measures the systems
cost of MCP invocation, large tool outputs, repeated calls, FaaS cold starts and long
external waits.
    Other work targets API-to-MCP conversion or protocol-level interoperability [27, 25].
FAME addresses a different layer. It assumes MCP as the tool service interface and op-
timizes the execution path beneath it. For short-running tools, FAME wraps MCP
servers as FaaS endpoints and applies S3 handle passing, caching and singleton/consoli-
dated deployments. For long-running or resource-heavy tools, FAME does not force tool
execution into FaaS; instead, it treats the MCP service as external and optimizes the
agent-side and orchestrator-side async bridges.

7.0.4   Long-running agentic and scientific workflows

Long-running agentic workflows are increasingly appearing in scientific, machine-learning
and compute-bound settings. Tool collections and MCP wrappers expose external ser-
vices such as sandboxes, HPC systems, simulations and scientific data tools to LLM
agents [13, 16, 32, 42, 34, 41]. These works primarily focus on tool availability and do-
main capability. They do not evaluate how the agent runtime and orchestrator behave
while tools execute for minutes to hours.
    FAME focuses on this execution-fabric gap. The long-running tool itself remains
external, but the agent and orchestrator are FaaS components that must avoid time-
outs and idle billing. Durable Functions provide one possible async execution model
through durable operations and replay [8, 9], while Step Functions supports callback-
based orchestration at the workflow level [6]. FAME differs by applying selective Lang-
Graph checkpointing at both the agent-tool and orchestrator-agent bridges. This reduces
durable operation and replay overhead while preserving timeout-safe suspend/resume
for External MCP workflows.


8    Conclusions and Future Work
This article presents FAME, a FaaS middleware for MCP-enabled agentic workflows.
FAME decomposes agentic patterns into modular serverless roles, externalizes workflow
state through agent memory, and reduces MCP input/output overhead using S3 handle
passing and tool-output caching. Across 26 short-tool tasks over 10 MCP servers, FAME
reduces latency by up to 17×, input tokens by up to 88%, and total cost by up to 66%.


                                           23
    For long-running External MCP workflows, FAME provides timeout-safe async exe-
cution across both the agent-tool and orchestrator-agent bridges. It checkpoints selected
LangGraph state, suspends FaaS execution during external tool waits, and resumes from
callbacks. On two MLE-Bench MLZero workloads, FAME avoids synchronous Step
Functions timeouts and is 3.64–4.24× cheaper than Durable Functions at the agent
level and 2.67–8.23× cheaper at the orchestrator level.
    Future work will study adaptive placement and consolidation for FaaS MCP tools,
memory summarization with provenance and TTL policies, and broader evaluation on
write-heavy MCP tools, long-running scientific services, and multi-cloud FaaS deploy-
ments.


Acknowledgment
This work was supported by the IBM-IISc Hybrid Cloud lab.
    The authors used AI-assisted tools only for language refinement and clarity. All
ideas, methods, experiments, results and conclusions are the authors’ own, and the final
manuscript was reviewed and approved by the authors.


References
 [1] arxiv-mcp-server: An mcp server that enables interacting with the arxiv api us-
     ing natural language, 2025. https://github.com/prashalruchiranga/
     arxiv-mcp-server.

 [2] calculator-mcp-server: Mathematical calculator mcp server, 2025.          https://
     github.com/huhabla/calculator-mcp-server.

 [3] logscribe-mcp: A lightweight server implementation using model context protocol
     (mcp) to analyze local log files, 2025. https://github.com/haramrit09k/
     logscribe-mcp.

 [4] Rag-mcp: An mcp server for rag that uses llamaparse for easy etl, 2025. https:
     //github.com/alejandro-ao/RAG-MCP.

 [5] visualization-mcp-server: Visualization mcp server, 2025.       https://github.
     com/xlisp/visualization-mcp-server.

 [6] Integrating AWS    Step    Functions  callbacks  and   external
     systems.                https://aws.amazon.com/blogs/compute/
     integrating-aws-step-functions-callbacks-and-external-systems/,
     2026.

 [7] Lingareddy Alva and Bishwajeet Pandey. Agentic ai systems in the age of genera-
     tive models: architectures, cloud scalability, and real-world applications. Artificial
     Intelligence Review, 2026.

                                            24
 [8] Amazon Web Services. Lambda durable functions. https://docs.aws.
     amazon.com/lambda/latest/dg/durable-functions.html, 2025. Ac-
     cessed Jul. 2026.

 [9] Amazon Web Services. Key concepts — AWS durable execution SDK. https:
     //docs.aws.amazon.com/durable-execution/getting-started/
     key-concepts/, 2026.

[10] Amazon Web Services, Inc. Amazon bedrock agentcore. https://aws.amazon.
     com/bedrock/agentcore/, 2025.

[11] Victor Barres, Honghua Dong, Soham Ray, Xujie Si, and Karthik Narasimhan. τ 2 -
     bench: Evaluating conversational agents in a dual-control environment. Technical
     Report 2506.07982, arXiv, 2025.

[12] Maciej Besta, Nils Blach, Ales Kubicek, Robert Gerstenberger, Michal Podstawski,
     Lukas Gianinazzi, Joanna Gajda, Tomasz Lehmann, Hubert Niewiadomski, Piotr
     Nyczyk, and Torsten Hoefler. Graph of thoughts: solving elaborate problems with
     large language models. In AAAI, 2024.

[13] Jun Shern Chan, Neil Chowdhury, Oliver Jaffe, James Aung, Dane Sherburn, Evan
     Mays, Giulio Starace, Kevin Liu, Leon Maksin, Tejal Patwardhan, Aleksander
     Madry, and Lilian Weng. MLE-bench: Evaluating machine learning agents on
     machine learning engineering. In ICLR, 2025.

[14] Nnamdi Ekwe-Ekwe and Lucas Amos. The state of faas: An analysis of public
     functions-as-a-service providers. In IEEE CLOUD, 2024.

[15] Haoyang Fang, Boran Han, Nick Erickson, Xiyuan Zhang, Su Zhou, Anirudh Dagar,
     Jiani Zhang, Ali Caner Turkmen, Cuixiong Hu, Huzefa Rangwala, Ying Nian Wu,
     Bernie Wang, and George Karypis. MLZero: A multi-agent system for end-to-end
     machine learning automation. In NeurIPS, 2025.

[16] Shanghua Gao, Richard Zhu, Pengwei Sui, Zhenglun Kong, Sufian Aldogom,
     Yepeng Huang, Ayush Noori, Reza Shamji, Krishna Parvataneni, Theodoros
     Tsiligkaridis, and Marinka Zitnik. Democratizing ai scientists using tooluniverse.
     Technical Report 2509.23426, arXiv, 2025.

[17] Chandrashekar Jatoth, G. R. Gangadharan, and Rajkumar Buyya. Computatio-
     nal intelligence based QoS-aware web service composition: A systematic literature
     review. IEEE Transactions on Services Computing, 2017.

[18] Sehoon Kim, Suhong Moon, Ryan Tabrizi, Nicholas Lee, Michael W. Mahoney,
     Kurt Keutzer, and Amir Gholami. An llm compiler for parallel function calling. In
     ICML, 2024.




                                          25
[19] Varad Kulkarni, Vaibhav Jha, Nikhil Reddy, Haseeb Abdullah Kollorath, Anand
     Eswaran, Praveen Jayachandran, and Yogesh Simmhan. Optimizing faas platforms
     for mcp-enabled agentic workflows. In International Conference on Web Services
     (ICWS), 2026.

[20] Varad Kulkarni, Nikhil Reddy, Tuhin Khare, Abhinandan S. Prasad, Chitra Babu,
     and Yogesh Simmhan. Characterizing faas workflows on public clouds: The good,
     the bad and the ugly. IEEE Transactions on Parallel and Distributed Systems,
     2026.

[21] LangChain. Langgraph overview.       https://docs.langchain.com/oss/
     python/langgraph/overview.

[22] LangChain. Memory overview - docs by langchain, 2025.        https://docs.
     langchain.com/oss/python/concepts/memory.

[23] LangChain AI. langgraph.checkpoint. https://reference.langchain.com/
     python/langgraph.checkpoint, 2026.

[24] Zujie Liang, Feng Wei, Wujiang Xu, Lin Chen, Yuxi Qian, and Xinhui Wu. I-mcts:
     Enhancing agentic automl via introspective monte carlo tree search. Technical
     Report 2502.14693, arXiv, 2025.

[25] Callie C. Liao, Duoduo Liao, and Sai Surya Gadiraju. Agentmaster: A multi-agent
     conversational framework using a2a and mcp protocols for multimodal information
     retrieval and analysis. In EMNLP, 2025.

[26] Ziyang Luo, Zhiqi Shen, Wenzhuo Yang, Zirui Zhao, Prathyusha Jwalapuram, Am-
     rita Saha, Doyen Sahoo, Silvio Savarese, Caiming Xiong, and Junnan Li. Mcp-
     universe: Benchmarking large language models with real-world model context pro-
     tocol servers. Technical Report 2508.14704, arXiv, 2025.

[27] Meriem Mastouri, Emna Ksontini, and Wael Kessentini. Making rest apis agent-
     ready: From openapi to model context protocol servers for tool-augmented llms.
     Technical Report 2507.16044, arXiv, 2025.

[28] MCP Market. Mcp market: Discover top mcp servers, 2025.

[29] Microsoft Corporation.    Graph-based  chat flow —    autogen.
     https://microsoft.github.io/autogen/stable/user-guide/
     agentchat-user-guide/graph-flow.html, 2026.

[30] Guozhao Mo, Wenliang Zhong, Jiawei Chen, Xuanang Chen, Yaojie Lu, Hongyu
     Lin, Ben He, Xianpei Han, and Le Sun. Livemcpbench: Can agents navigate an
     ocean of mcp tools? Technical Report 2508.01780, arXiv, 2025.

[31] Model Context Protocol contributors. What is the model context protocol (mcp)?
     https://modelcontextprotocol.io/docs/getting-started/intro.

                                        26
[32] Haochen Pan, Ryan Chard, Reid Mello, Christopher Grams, Tanjin He, Alexander
     Brace, Owen Price Skelly, Will Engler, Hayden Holbrook, Song Young Oh, Maxime
     Gonthier, Michael Papka, Ben Blaiszik, Kyle Chard, and Ian Foster. Experiences
     with model context protocol servers for science and high performance computing.
     Technical Report 2508.18489, arXiv, 2025.

[33] Noah Shinn, Federico Cassano, Ashwin Gopinath, Karthik Narasimhan, and
     Shunyu Yao. Reflexion: language agents with verbal reinforcement learning. In
     NeurIPS, 2023.

[34] Masaki Shiraishi, Ikko Hamamura, Tatsuya Ishigaki, and Tadashi Kadowaki. A
     model context protocol server for quantum execution in hybrid quantum-hpc envi-
     ronments. In IEEE International Conference on Quantum Communications, Net-
     working, and Computing (QCNC), 2026.

[35] Theodore Sumers, Shunyu Yao, Karthik R Narasimhan, and Thomas L. Griffiths.
     Cognitive architectures for language agents. Transactions on Machine Learning
     Research, 2024.

[36] Shiva Sai Krishna Anand Tokal, Vaibhav Jha, Anand Eswaran, Praveen Jayachan-
     dran, and Yogesh Simmhan. Towards orchestrating agentic applications as faas
     workflows. In IEEE IPDPS Workshops (IPDPSW), 2025.

[37] Zhenting Wang, Qi Chang, Hemani Patel, Shashank Biju, Cheng-En Wu, Quan
     Liu, Aolin Ding, Alireza Rezazadeh, Ankit Shah, Yujia Bao, and Eugene Siow.
     Mcp-bench: Benchmarking tool-using llm agents with complex real-world tasks via
     mcp servers. Technical Report 2508.20453, arXiv, 2025.

[38] Qingyun Wu, Gagan Bansal, Jieyu Zhang, Yiran Wu, Beibin Li, Erkang Zhu,
     Li Jiang, Xiaoyun Zhang, Shaokun Zhang, Jiale Liu, Ahmed Hassan Awadallah,
     Ryen W. White, Doug Burger, and Chi Wang. Autogen: Enabling next-gen llm
     applications via multi-agent conversations. In Conference on Language Modeling
     (COLM), 2024.

[39] Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan,
     and Yuan Cao. React: Synergizing reasoning and acting in language models. In
     ICLR, 2023.

[40] Guangba Yu, Pengfei Chen, Zibin Zheng, Jingrun Zhang, Xiaoyun Li, and Zilong
     He. FaaSDeliver: Cost-efficient and QoS-aware function delivery in computing
     continuum. IEEE Transactions on Services Computing, 2023.

[41] Zijian Zhang, Aiwei Yin, Amaan Baweja, Jiaru Bai, Ignacio Gustin, Varinia
     Bernales, and Alan Aspuru-Guzik. El agente forjador: Task-driven agent gener-
     ation for quantum simulation. In AI4X – Accelerate Conference 2026, 2026.




                                        27
[42] Alexander Zhao, Achuth Chandrasekhar, and Amir Barati Farimani. Polyjarvis: An
     llm-orchestrated agent for automated all-atom molecular dynamics of amorphous
     homopolymers. Technical Report 2604.02537, arXiv, 2026.

[43] Jieming Zhu, Shilin He, Pinjia He, Jinyang Liu, and Michael R. Lyu. Loghub: A
     large collection of system log datasets for ai-driven log analytics. Technical Report
     2008.06448, arXiv, 2023.

[44] Guobing Zou, Qiang Lu, Yixin Chen, Ruoyun Huang, You Xu, and Yang Xiang.
     QoS-aware dynamic composition of web services using numerical temporal planning.
     IEEE Transactions on Services Computing, 2014.




                                           28
Appendix
A     Cross-Turn Agent Memory
FAME persists agent memory (AM) outside the FaaS runtime so that later turns
can reuse internal execution state rather than relying only on user-visible conversa-
tion history. AM is stored in DynamoDB using session id for the user session and
invocation id for a workflow execution. Each record stores an expireAt field and
an optimized messages object. On the first invocation of a session, FAME commits
the Evaluator’s accumulated state to DynamoDB. On later invocations, FAME retrieves
the prior AM, compresses or replaces large tool outputs with S3 handles, and injects the
resulting state into the Planner or Actor before normal execution. After each run, only
the new delta produced by the Evaluator is appended as the next memory state.
    Fig. 11 illustrates the three memory modes used by ReAct. Empty memory pro-
vides only the current User Request (UR). Client memory (CM) adds prior user-visible
requests and responses. Agent Memory (AM) additionally injects internal execution
state, including prior tool calls, tool outputs, and S3 handles. This AM injection, com-
bined with the actor-memory prompt, is the mechanism used by FAME to avoid missing
context and redundant MCP calls in later turns.
    FAME runs under at-least-once Lambda execution semantics. Step Functions pro-
vide workflow-level execution management, while AM persistence occurs inside role


                                        {"session_id":uuid,
                                         "invoc_id":uuid,
                                          "prompt":"Summarize           LLM APIs
                                           ...",
                                          "mem":True}
         {"session_id":uuid,
          "invoc_id":uuid,
           "response":"Here is..."}
                                                          Planner
                                                             Agent Wrapper
                               Restore Memory
               True
                                                                             LangGraph
                          False {…,"retry":True,                             Agent Logic
                                      "reason":"...",
      {"session_id":uuid,
                                                                                                  Initialize,
       "invoc_id":uuid,           "feedback":"...",                  {…,"plan":“Step 1...",       List tools
        "prompt":"Summarize          "mem": True }                    "mem":True }
         ...",                                         Accumulated
        "mem":True}                                   Agent Memory

                                                         Actor                Tool call      MCP
                                                                                           Wrapper
                                                                                            Cache
                                                                             Response      Manager
            AWS                                                                                    Cache
            Step                                                                                   Miss
          Functions      {…,"eval_result":                                                      MCP
         Orchestrator    "Observation:...",
                            "mem":True }
                                                                                               Server
                   DynamoDB                                                        Cache      Cache Hit
                              Durable                    Evaluator                 Check
                              Agent
                              Memory                                                                Write to
                                                                                      S3 Bucket      cache
                                      Persist Accumulated Agent
                                                       Memory


Figure 10: Architecture of FAME for ReAct Workflow with short tool-call MCP services
orchestated by AWS Step Functions.


                                                                29
         Client & Agent Memory              Empty        Client Native   Agent Memory
         [User] Request 1        CM1        Memory         Memory
                                                                             UR2 UR3
         [Plan1] LLM & MCP I/O
                                                             UR2 UR3         AM1 AM2
         [Act1] LLM & MCP I/O
                                 CM2   UR1 UR2 UR3       UR1 CM1 CM2
         [Eval1] LLM I/O                                                 UR1 CM1 CM2
         [User] Response 1
                                 AM1   P      P      P   P    P     P    P    P   P
         [User] Request 2
         [Plan2] LLM & MCP I/O         A      A      A   A    A     A    A    A   A
         [Act2] LLM & MCP I/O    AM2
         [Eval2] LLM I/O                E     E      E   E    E     E    E    E   E
                                  …
         [User] Response 2
                   …


Figure 11: Client Memory (CM) and Agent Memory (AM) injection into a ReAct work-
flow, together with the current User Request (UR).


Lambdas using idempotent upserts keyed by session id:invocation id. Tran-
sient FaaS faults are retried with exponential backoff. Agentic failures are handled by
bounded replanning, with max iterations=3 in our implementation.

A.1    Memory in Reflexion
Reflexion extends the cumulative intra-session AM used by ReAct with a two-tier mem-
ory model.
    First, Short-Term Memory (STM) stores the Actor’s per-attempt trajectory, in-
cluding LLM reasoning, tool calls, and tool outputs, as current trajectory. The
Evaluator uses this trajectory to score the Actor’s output, and the Self-Reflection role
uses it to diagnose failures. STM is cleared between retries after the Self-Reflection role
consumes it.
    Second, Long-Term Memory (LTM) stores a bounded sliding window of natural-
language reflections, e.g., MAX REFLECTIONS=3. These reflections summarize prior
failure modes and are injected into the Actor’s prompt during subsequent attempts.
                                                                                              
[REFLECTIONS FROM PREVIOUS ATTEMPTS]: 1. The agent hallucinated a value... 2.
 Premature termination...

   The default FAME AM remains responsible for session-level context reuse. It retains
the optimized intra-session history, drops unnecessary system messages, replaces large
tool payloads with S3 URIs, and enforces a size cap of 350 KB before injection. Thus,
ReAct, Reflexion, and LLM Compiler share the same external memory substrate, while
Reflexion adds trajectory and reflection state to improve retry behavior.


B     Agentic Pattern Implementation details
B.1    ReAct Workflow (RT)
FAME composes ReAct as a Step Functions workflow whose agent roles are AWS
Lambda functions. The workflow state is passed between roles as messages, while per-
sistent agent memory is handled separately as described in Appendix §A. Each role is

                                              30
implemented as a small LangGraph subgraph with its own prompt, resource configura-
tion, and state interface.
    The Planner and Evaluator each contain an LLM-call node. The Planner receives
the user request, injected memory, and MCP tool descriptions, and produces a plan for
the Actor. The Actor graph contains an LLM-call node and a tool-call node connected
by conditional edges. The Actor iterates over LLM reasoning and MCP tool invocation
until the plan is complete or a loop limit is reached; our implementation uses a loop limit
of 25. The Evaluator validates the Actor output and either returns the final response
or routes feedback to the Planner for replanning.

B.2    Reflexion Workflow (RX)
Reflexion extends the ReAct execution model with an explicit Self-Reflection role. The
Actor first executes a full ReAct-style inner loop. The Evaluator then checks whether
the Actor’s output satisfies the user request. If the output is valid, the workflow returns
the response to the user. If the output is invalid, the Self-Reflection role analyzes the
execution trajectory and the Evaluator feedback, such as wrong tool use, hallucinated
output, or premature termination.
    The Self-Reflection role produces verbal feedback that is stored as long-term reflec-
tion memory and injected into subsequent Actor attempts. This retry loop continues
until the task succeeds or the bounded trial count is exhausted, at which point a Fail
state terminates the workflow. The memory structure used by Reflexion is described in
Appendix §A.1.

B.3    LLM Compiler Workflow (LM)
FAME realizes LLM Compiler with Planner, Executor, and Joiner agent roles, plus a
Task Fetching Unit (TFU) support function. The Planner produces a numbered task
list with explicit data dependencies, such as Task 3 -> Task 5. The TFU parses
this plan, maintains a dependency tracker, and emits the next ready batch once all
predecessor tasks have completed.
     Ready task batches are executed using a Step Functions Map state with up to 10
parallel Executors. Each Executor first attempts the planned MCP call directly. If the
call fails or the arguments do not match the MCP service signature, the Executor falls
back to a minimal LangGraph repair agent that revises the parameters and retries the
call.
     The workflow has two nested loops. The inner TFU -> ExecuteBatch -> TFU
loop drains the task DAG across dependency levels. The outer Joiner -> Planner
loop allows limited global replanning when the Joiner determines that the compiled task
graph did not produce a valid final answer; our implementation allows up to 3 replans.
Per-batch concurrency limits, task timeouts, and idempotent task identifiers are used to
keep execution compatible with serverless workflow constraints.




                                            31
                                                 Per-iteration median (10 iterations)
                                                                    Median latency / iter           LLM cost (median, min max)
                             1600                                   Infra cost (median, min max)    N/M = successful / total iters

                                                                                                                                     6.0
                             1400
                             1200
                                                                                                                                     4.5


               Latency (s)
                             1000
                              800           10/10                7/10                                                   10/10          Cost (¢)
                                                                                            10/10                                    3.0
                                    10/10
                              600
                              400                                                                                                    1.5
                              200
                                0                                                                                                    0.0
                                    AC      VM                   SFN                         DF                   FAME-OUS

                                    Always-on                                           FaaS
Figure 12: Per-iteration median latency and cost for the Tabular-2022 MLZero run.
Synchronous Step Functions does not finish 3 of 10 Coder iterations; the other platforms
finish all 10 iterations.

B.4    MLZero Workflow
Each MLZero session uses a single coding sandbox. At the beginning of the run,
the orchestrator uploads the problem artifacts, including the problem description and
train/test datasets, to the sandbox and invokes the Perception agent. The Perception
agent scans the problem description and dataset files to extract task structure, dataset
schema, ML problem type, and suitable implementation libraries. This information
initializes the root node of the Monte Carlo Tree Search (MCTS).
    During each MCTS iteration, the orchestrator selects and expands a node in the
search tree, invokes the Semantic agent to retrieve relevant documentation, and passes
the resulting context to the Coder agent. The Coder generates a training script and
invokes the EMCP sandbox to execute the code. The sandbox returns execution output
and evaluation results, which are used to update the expanded node and backpropagate
the reward through the MCTS tree. This process repeats until the search budget is
exhausted.
    Unlike the short-running patterns, MLZero invokes an external sandbox whose exe-
cution can exceed a single FaaS invocation window. This is why MLZero is used as the
driving workload for the timeout-safe async service invocation design in §4.
    Fig. 12 shows the per-iteration behavior behind the aggregate Tabular-2022 result
in Fig. 2b. Synchronous Step Functions fails on three Coder iterations because the
Lambda invocation waits beyond the platform lifetime limit, while VM, AC, DF, and
FAME complete all iterations. The completed iterations also show that the long-running
cost gap is not caused by one outlier iteration; rather, the same pattern repeats across
the MCTS search, with always-active or synchronous runtimes retaining resources across
the sandbox wait while async runtimes resume only after the sandbox returns.




                                                               32
              Table 3: Short-running Workflow Experiment Configurations
 Param.              Values
                                                               Client   Agentic   MCP
 Agentic Patterns    ReAct (RT), Reflexion (RX), LLM    Cfg.
                                                               Mem.      Mem.     Cache
                     Compiler (LC)
                                                         E
 Agentic    Apps.,   Research Paper Summarization, 3×
                                                        N
 # Tasks             (RS); Log Analytics 3× (LA);
                                                        C
                     TauBench (TB), 10×; LiveMCP-
                                                        M
                     Bench (LM), 10×
                                                        MC
 Memory Configs.     E, N, C, M, MC


C     Workflow Configurations and MCP Deployment
C.1    Memory and Cache Configurations
Table 3 summarizes the short-running workflow configurations used in §5.4. E uses no
prior memory, N uses client-visible history, C enables MCP cache reuse, M enables
agent memory injection, and MC combines agent memory with MCP caching.

C.2    AgentCore Implementation
Our AgentCore baseline deploys the orchestrator and agent roles as distributed Agent-
Core runtimes. The orchestrator invokes the Coder agent through invoke agent runtime;
the Coder then invokes the sandbox that executes the generated training script. Since
the sandbox execution can last for minutes to hours, the AgentCore implementation
must keep the agent session alive while the external work progresses.
    To avoid AgentCore idle-timeout behavior, the Coder places the long-running sand-
box call on a background task. The runtime registers the task using app.add async task(),
causing /ping to report HealthyBusy while the task exists. The main request path re-
turns an ACCEPTED response with a job identifier, and the caller polls a check status
action every 30 s. Intermediate results are stored in an in-memory dictionary protected
by a threading.Lock. When the sandbox finishes, app.complete async task()
removes the task and /ping returns to Healthy.
    This implementation keeps the AgentCore session and polling path active across
the sandbox wait, while the external sandbox is billed separately. In contrast, FAME
persists state through checkpointing and resumes only on callback, so the FaaS agent
and orchestrator do not remain active during the EMCP wait.

C.3    Agentic Application Prompts
The short-running workloads use fixed prompts across configurations. For Log Ana-
lytics, the three turns request error counting, timestamp statistics, and comparative
visualization.
                                                                                        
LOG ANALYTICS PROMPT:
Q1: Count the occurrences of error states ⟨STATE⟩ in the log file ⟨FILE⟩; Q2:
Find the mean and standard deviation of timestamps for the most frequent


                                             33
error; Q3: Find the min/max/mean/median timestamps with visualization and
comparison between error states.

    The actor-memory prompt is enabled for M and MC. It instructs the Actor to reuse
prior tool outputs when the prior call matches the current need.
                                                                                            
ACTOR MEMORY PROMPT: Check previous ToolMessage responses in conversation
history before making new tool calls. Extract data from previous tool outputs
 instead of calling tools again with the same parameters. Only make new calls
 if data is unavailable or parameters differ.

    For MLE-Bench, we add task-specific constraints to bound the search budget and ob-
tain valid submissions within the evaluation window. The original MLZero setup allows
much larger search budgets and GPU-enabled sandboxes; our prompts limit training
time and library choices so that the systems comparison focuses on runtime behavior
rather than further agent tuning.
                                                                                            
TABULAR-2022 USER PROMPT: Solve this ML problem with an appropriate choice of
 Deep Learning Model. This is a binary classification problem on tabular data
. Follow these strict requirements:
1. Use the autogluon.tabular library.
2. Use preset "medium_quality" with a "time_limit" = 600. These are all
parameters that you can pass inside the .fit() method.
                                                                                            
DOB-BREED USER PROMPT: Solve this ML problem with an appropriate choice of
Deep Learning Model. This is a Multi-class image classification problem.
Follow these strict requirements: 1. Use the machine_learning tool. 2. Use
smaller models for transfer learning(e.g MobileNetV3-Small). 3. Filter the
training data first (using ‘os.path.exists‘) as some image IDs in ‘labels.csv
‘ are missing. 4. Limit training time to under 1800 secs and predict class
probabilities.



C.4    Automated FaaS Wrappers for MCP Services
The elasticity and cost benefits of exposing agentic patterns as FaaS workflows are fully
realized only if the MCP service plane can scale in the same manner. FAME therefore
provides wrappers that expose MCP tools as Lambda endpoints while preserving MCP
tool semantics.
                                                                                            
@mcp.tool() # Decorator for Anthropic MCP Tool
@fame.wrapper() # Decorator for FAME MCP Wrapper
def fetch(url: str, max_length: int = 5000):
   # Original tool call logic of MCP
   content = fetch_url_content(url)
   result = process_content(content, max_length)
   return result

   The wrapper normalizes HTTP invocation, records execution telemetry, and enables
the MCP optimizations described below. This allows short-running MCP services to
run as elastic cloud functions instead of long-running servers.

                                           34
C.5     Optimizations for FaaS MCP
FAME provides optimizations to reduce latency/costs for FaaS MCP deployments.

C.5.1    Invocation Caching

For deterministic tools, repeated MCP calls with identical arguments can inflate latency
and LLM input tokens, e.g., repeatedly downloading the same arXiv paper. FAME
introduces a cache manager that derives a cache key from the tool name and argu-
ments, stores the tool response in S3, and returns cache hits directly. Cache entries use
developer-defined TTL values to avoid cache bloat; for example, volatile tools can use
short TTLs, while stable document identifiers can use long TTLs. Cacheability is opt-in
so that non-deterministic tools are not reused incorrectly.

C.5.2    S3-based File Handling

Tools that return large inline responses can overwhelm agent memory and the LLM
context window. FAME supports storing large tool outputs in S3 and returning the S3
URI instead of the full payload. Downstream MCP tools can receive the URI as an
argument and download the object locally. For example, a downloader tool can store
a paper PDF in S3 and pass the URI to a downstream RAG tool, avoiding repeated
insertion of the file content into prompts.

C.5.3    Singleton vs. Consolidated MCP Servers

FAME supports both per-tool or per-server singleton Lambdas and consolidated Lamb-
das that expose multiple MCP tools, as suggested by prior work [36]. Singleton deploy-
ments improve isolation and allow tool-specific resource sizing. Consolidated deploy-
ments combine frequently co-invoked tools into one function, amortizing cold starts and
reducing steady-state invocation overhead. Both modes are supported by the wrapper,
allowing workflow developers to choose per application.

C.5.4    Discussion

The MCP wrapper closes the deployment gap between FaaS-hosted agents and MCP-
hosted tools. Combined with agent memory injection, S3 handle passing, and tool-
output caching, it reduces repeated payload movement, redundant tool invocations, and
LLM prompt growth for short-running service workflows.


D     Additional Short-running Results
This appendix provides supporting results for the short-running service workloads dis-
cussed in §6.2–§6.4. It includes additional ReAct inputs, detailed Reflexion and LLM
Compiler plots, benchmark extensions, the AgentCore comparison, and MCP deployment-
strategy measurements.


                                           35
                  350                                              7                                      200                                                 10
                  300                                              6



 Avg. Time (seconds)                                              Avg. MCP Tool Calls    Avg. Time (seconds)                                                  Avg. MCP Tool Calls
                                                                                                          160                                                 8
                  200                                              4                                      120                                                 6
                                                                                                               80                                             4
                  100                                              2
                                                                                                               40                                             2
                       DNF
                       DNF
                                       DNF
                                       DNF         DNF                                                                          DNF            DNF
                       0                                           0                                            0                                             0
                           E N C MMC   E N C MMC    E N C MMC                                                       E N C MMC    E N C MMC      E N C MMC
                            Query1      Query2           Query3                                                      Query1           Query2         Query3
                            (a) Research Summary (RS/P3)                                                               (b) Log Analytics (LA/F3)

Figure 13: Average per-turn latency for ReAct on the third inputs, RS/P3 and LA/F3.
The trends match the main-text ReAct results in Fig. 5.


D.1                        ReAct Detailed Per-Turn Analysis: RS/P3 and LA/F3
Fig. 13 complements the main-text ReAct latency results by showing the third RS and
LA inputs. As in Fig. 5, configurations with agent memory and MCP I/O optimizations
reduce later-turn latency by avoiding repeated tool calls and repeated prompt insertion
of large artifacts.

D.2                        Reflexion and LLM Compiler Results
Reflexion. With Reflexion, failed turns become targeted retries guided by persisted
trajectories and reflections in DynamoDB. On RS/P1, optimized configurations achieve
up to 17× lower latency, while LA/F1 shows smaller but consistent reductions (Fig. 14a,
Fig. 14b). The reasons mirror ReAct: memory reduces repeated work across turns, and
S3 handles and caching reduce large prompt payloads.

LLM Compiler. LLM Compiler exposes workflow-level parallelism, but the benefit
depends on the structure and quality of the generated task DAG. On RS/P1, latency
gains are modest because the workflow is mostly linear across turns (Fig. 14c). On
LA/F1, plan-quality issues can cause executor failures and replans, increasing latency
for optimized configurations relative to N (Fig. 14d). These failures arise from the LLM
Compiler planning pattern rather than from the FAME deployment mechanism.

D.3                        Token and Cost (RS, LA)
Reflexion. Reflexion follows the same token and cost trends as ReAct. On RS/P1,
optimized configurations reduce input tokens by up to ≈ 84% relative to N, with cor-
responding cost reductions (Fig. 15a). LA/F1 shows the same qualitative trend, with
lower token use and lower cost under memory and MCP I/O optimizations (Fig. 15b).

LLM Compiler. For LLM Compiler on RS/P1, M reduces token use by ≈ 74%
and cost by 3.16×, while C/MC reduce token use by ≈ 66–67% with 2.4–2.7× cost



                                                                                        36
              500                 Evaluator (Light)   Self-Reflection (Dark)
                                                                                  25                              150                                                 15
                                  Actor (Medium)      MCP Tool Calls
              400                                                                 20



 Time (seconds)                                                                    MCP Tool Calls    Time (seconds)                                                    MCP Tool Calls
                                                                                                                  100                                                 10
              300                                                                 15

              200                                                                 10
                                                                                                                      50                                              5
              100                                                                 5
                                         DNF
                                         DNF                      DNF                                                                   DNF            DNF
                   0                                                              0                                    0                                              0
                       E N C M MC          E N C M MC               E N C M MC                                             E N C M MC    E N C M MC     E N C M MC
                         Query1                Query2                    Query3                                              Query1           Query2         Query3
                              (a) Reflexion (RS/P1)                                                                               (b) Reflexion (LA/F1)

              100                                                                 20                              100                                                 25
                             Planner (light)                     Joiner (dark)
                             TFU + Executors (medium)            MCP tool calls
                  80                                                                                                  80                                              20
                                                                                  15



 Time (seconds)                                                                   MCP Tool Calls     Time (seconds)                                                   MCP Tool Calls
                  60                                                                                                  60                                              15
                                                                                  10
                  40                                                                                                  40                                              10
                                                                                  5
                  20                                                                                                  20                                              5
                                        DNF                       DNF                                                                   DNF            DNF
                   0                                                              0                                    0                                              0
                       E N C M MC          E N C M MC               E N C M MC                                             E N C M MC    E N C M MC     E N C M MC
                        Query1                 Query2                   Query3                                              Query1            Query2         Query3
                           (c) LLM Compiler (RS/P1)                                                                            (d) LLM Compiler (LA/F1)

 Figure 14: Per-turn latency for Reflexion and LLM Compiler on RS/P1 and LA/F1.


reductions (Fig. 15c). On LA/F1, the plan-quality failures discussed above increase
token use and weaken cost gains (Fig. 15d).

D.4                    Benchmarks: Reflexion on TauBench and LiveMCPBench
Fig. 16 extends the benchmark evaluation to Reflexion. The latency behavior follows the
same pattern as the main-text ReAct benchmark results: payload-heavy LiveMCPBench
tasks benefit more from MC, while TauBench shows smaller and task-dependent changes
because its tool outputs are compact.

D.5                    Per-Application Comparison with AgentCore
Fig. 17 compares FAME and AgentCore under the strongest short-running configuration,
MC. Latency is comparable across inputs, while FAME has lower total cost in this
deployment. The difference reflects the use of FaaS-based role execution and MCP
I/O optimizations in FAME, compared with the managed-runtime deployment used for
AgentCore.

D.6                    MCP Deployment Strategies
We compare singleton deployments, with one Lambda per MCP server or tool, against
consolidated deployments that fuse frequently co-invoked tools. The experiment replays
each application’s tool-call trace at 1 RPS for 120 s. Consolidation amortizes cold starts


                                                                                                    37
                45K                                                        2.50                              30K                                                             2.50
                                                                                                                            Evaluator input         Self-reflection output
                                                                                                                            Evaluator output        Total cost
                                                                           2.00                              25K            Actor input             Infra cost               2.00


 Avg. Input (10×)                                                                             Avg. Input (10×)
                                                                                                                            Actor output            LLM cost



                                                                             Avg. Cost (¢)                                                                                     Avg. Cost (¢)
                30K                                                                                          20K            Self-reflection input
                                                                           1.50                                                                                              1.50


 and Output Tok.                                                                              and Output Tok.
                                                                                                             15K
                                                                           1.00                                                                                              1.00
                15K                                                                                          10K
                                                                           0.50                                  5K                                                          0.50
                                             DNF             DNF                                                                         DNF              DNF
                        0                                                  0.00                                      0                                                       0.00
                            E N C M MC E N C M MC E N C M MC                                                             E N C M MC E N C M MC E N C M MC
                             Query1               Query2          Query3                                                  Query1              Query2           Query3
                                   (a) Reflexion (RS/P1)                                                                      (b) Reflexion (LA/F1)

                                                                           1.50                              7K                                                              1.50
                               Planner input               Joiner input
                6K             Planner output              Joiner output                                     6K
                               Task fetching unit input    Total cost


 Avg. Input (10×)                                                                             Avg. Input (10×)
                5K             Task fetching unit output   Infra cost                                        5K


                                                                             Avg. Cost (¢)                                                                                     Avg. Cost (¢)
                               Executor input              LLM cost        1.00                                                                                              1.00
                4K             Executor output                                                               4K


 and Output Tok.                                                                              and Output Tok.
                3K                                                                                           3K
                                                                           0.50                                                                                              0.50
                2K                                                                                           2K
                1K                                                                                           1K
                                           DNF              DNF                                                                         DNF              DNF
                    0                                                      0.00                                  0                                                           0.00
                        E N C M MC E N C M MC E N C M MC                                                             E N C M MC E N C M MC E N C M MC
                            Query1               Query2           Query3                                                 Query1               Query2           Query3
                              (c) LLM Compiler (RS/P1)                                                                     (d) LLM Compiler (LA/F1)

Figure 15: Token use and cost for Reflexion and LLM Compiler. Bars show input/output
tokens and markers show monetary cost.


and improves steady-state latency (Fig. 18b). For RS, total MCP latency drops from
10.2 s to 7.9 s and per-call cost falls from ¢2.0 to ¢1.6. Singleton deployments remain
useful for rare tools, heterogeneous resource needs, and tighter fault isolation.


E               Long-running Checkpoint Operation and Storage Break-
                down
Table 4 expands the Tabular-2022 checkpoint-cost comparison summarized in §6.5. We
report the two async bridges separately: Agent–Tool (A–T) and Orchestrator–Agent
(O–A). For FAME, an operation set consists of S3 Put, List, and Get: storing the
serialized LangGraph checkpoint, finding the latest checkpoint for the ThreadId, and
restoring the checkpoint on callback. For DF, the operation cost includes durable com-
munication primitives and step overheads.
    For the A–T bridge, FAME has lower base operation cost than DF even before step
overheads are included. After adding DF step overheads, FAME is ≈ 3.7× cheaper on
checkpoint operations. For the O–A bridge, FAME has a slightly higher base unit cost,
but becomes ≈ 2.5× cheaper after DF step overheads are included.
    The storage comparison shows the opposite size/cost trade-off. FAME stores larger
explicit LangGraph checkpoints, but the S3-backed checkpoint store yields lower storage
cost for this workload. Thus, the main advantage is not smaller checkpoint size, but


                                                                                             38
                 140
                                                                                                   70




                                                                               Total E2E Time (secs.)
                 120




 Total E2E Time (s)
                                                                                                   60
                 100                                                                               50
                  80                                                                               40
                  60                                                                               30
                  40                                                                               20
                  20                                                                               10
                   0 T1 T2 T3 T4 T5 T6 T7 T8 T9 T10                                                 0 T1 T2 T3 T4 T5 T6 T7 T8 T9 T10
                      (a) LiveMCP Bench Reflection                                                         (b) Tau Bench Reflexion

Figure 16: Per-task latency on LiveMCPBench and TauBench for Reflexion, comparing
N and MC.

                                                          Total Cost          Infra Cost                   LLM Cost
                                                                                                                             4



                            E2E Times (secs.)
                                            200


                                                                                                                             Total cost (¢)
                                            150                                                                              3
                                            100                                                                              2
                                             50                                                                              1
                                              0   AC FM   AC FM        AC FM                     AC FM     AC FM   AC FM
                                                                                                                             0
                                                  RP 1    RP 2         RP 3                         LA 1   LA 2       LA 3


Figure 17: Comparison of FAME and AgentCore on RS (P1–P3) and LA (F1–F3) under
MC.

fewer durable operations, lower storage cost, and no replay of intermediate LangGraph
steps.




                                                                              39
Table 4: Operations cost (¢) breakdown for Tabular workload between FAME (F) and
Durable Functions (DF).
                                                                            (a) Unit Cost & Base Operations
Bridge Funit                                      DFunit               Ru (Funit /DFunit )                                                                 Fops           DFbase                          Rb (Fops /DFbase )

A-T                          0.00105             0.00258                          0.41×                                                                0.04418            0.10320                                   0.43×
O-A                          0.00104             0.00086                          1.21×                                                                0.02284            0.01806                                   1.26×
                                                                        (b) DF Step Overhead & Final Ratio
Bridge                                      DFstep                                          DFops                                                                                         Ro (Fops /DFops )

A-T                                         0.06020                                       0.16340                                                                                    0.27× (≈ 3.7× cheaper)
O-A                                         0.03956                                       0.05762                                                                                    0.40× (≈ 2.5× cheaper)
                                                                                 (c) Data Storage (KB) & Cost
Bridge                            DFstorage [Min–Max]                        Fstorage [Min–Max]                                                                   Rdata storage (Fs /DFs )             Rdata cost (Fcost /DFcost )

A-T                            922.18 [640.50–922.18] 3138.90 [3138.90–4101.19]                                                                                               3.40×                    0.0105× (≈ 95.2× cheaper)
O-A                          1263.97 [1016.62–1263.97] 2881.08 [2881.08–4017.41]                                                                                              2.28×                   0.0070× (≈ 142.1× cheaper)




       Function Time                   LLM Time            Cache Read Latency     Avg Cache Hits                                              30
       MCP Time                        S3 Upload Latency   Cache Write Latency                                                                                                                           Consolidated




                                                                                                                Total Tool Invocation Time (seconds)
                        300                                                         15            3                                           20                                                         Singular



                                                                                     Avg. MCP Time (seconds)
                                   Query1           Query2            Query3



       Avg. Time (Seconds)
                                                                                                                                              10
                        200                                                         10            2                                            0
                                                                                                                                              30
                                                                                                                                                                                                         Consolidated


                                                                                          Avg. Cache Hits
                                                                                                                                              20                                                         Singular
                        100                                                         5             1
                                                                                                                                              10

                              0                                                     0             0                                                    0          10     20         30           40       50            60
                                   N    C            N     C           N     C                                                                                                Request Timeline
      (a) MCP Caching (Latency and Cache Hits)                                                                            (b) MCP Consolidation (Cold-start and sus-
                                                                                                                          tained latency)

Figure 18: Benefits of MCP optimizations for ReAct on Research Paper Summarization
(P1).




                                                                                                               40
                     Table 5: Comparison of service runtimes used.
                                         AWS Bedrock              AWS Lambda                AWS Lambda Step
Aspect         FAME (our work)
                                         AgentCore (AC)           Durable Functions         Functions
               Proposed QoS-aware
Role in        FaaS middleware for       Managed agent runtime Durable async FaaS           Synchronous FaaS
evaluation     MCP-enabled agentic       baseline.             baseline.                    orchestration baseline.
               workflows.
               FaaS agent roles with
                                                                  Durable workflow          Step Functions
Orchestra-     callback-driven async     Managed distributed
                                                                  runtime with              orchestrates Lambda
tion model     orchestration for long    agent runtime.
                                                                  checkpoint and replay.    roles synchronously.
               EMCP waits.
               Dispatch, checkpoint,
Long-          suspend, callback,        Long-running agent      Async execution
                                                                                            Coder Lambda waits
running        restore, and resume       session with background through durable
                                                                                            synchronously for
EMCP           across agent–tool and     task and polling in our operations, callbacks,
                                                                                            EMCP completion.
handling       orchestrator–agent        evaluated baseline.     and replay.
               bridges.
               Cross-turn AM in
                                                                  Durable execution state Step Functions state
State          DynamoDB; within-turn Cross-turn AgentCore
                                                                  managed by Durable      plus Lambda-local
persistence    LangGraph checkpoints short term memory
                                                                  Functions(DF).          execution state.
               in S3.
               EMCP callback to agent
               FunctionUrl; agent
                                         Caller polls job status in                         No within-Lambda
Resume         callback to orchestrator;                            Durable callback and
                                         the evaluated                                      resume for long EMCP
mechanism      restore by                                           replay mechanism.
                                         implementation.                                    waits.
               TaskId/ThreadId and
               NextNode.
               FaaS agent and            Pure I/O wait does not
                                                                   Avoids synchronous
Billing        orchestrator are inactive bill idle CPU, but active                          Lambda remains active
                                                                   timeout, but durable
behavior       during EMCP wait; cost background work,                                      while waiting and can
                                                                   steps, callbacks,
during long    shifts to checkpoint,     polling, retained session                          hit the function lifetime
                                                                   data-written cost, and
waits          callback, restore, and    memory cost remain                                 limit.
                                                                   replay accumulate.
               resume.                   relevant.
                                      Times out when the
                                                                                            Times out when the
               Timeout-safe for EMCP Coder/Orchestrator         Timeout-safe through
Timeout                                                                                     Coder Lambda waits
               waits through          background tasks          durable async
behavior                                                                                    beyond the FaaS
               callback-based resume. extend beyond the         execution.
                                                                                            lifetime.
                                      runtime lifetime (8 hrs).
             S3 Put/List/Get,            Runtime/session
                                                                  Durable operations
Main         callback, restore, and      resource use,                                      Lambda billed duration
                                                                  (invoke, callback,
long-running continuation; fewer         background work or                                 until timeout or
                                                                  step), data-written,
cost drivers checkpoints through         polling, retained                                  completion.
                                                                  storage, and replay.
             selective checkpointing.    memory
               Lowest measured async
                                      Managed production                                    Simple orchestration
Main           infrastructure cost;                               Native durable async
                                      runtime for agent                                     for short-running FaaS
advantage      avoids replay and idle                             semantics.
                                      deployment.                                           workflows.
               FaaS wait.
               Requires FAME
               wrappers, checkpoint      Cost and session        Higher
                                                                                            Not suitable for
Main           store, callbacks, and     behavior depend on      durable-operation and
                                                                                            long-running external
limitation     explicit async            workload and            replay overhead in
                                                                                            tool calls.
               classification for EMCP   implementation pattern. evaluated workloads.
               services.                        41

