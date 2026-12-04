[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# FAME Architecture and Role-Decomposed Orchestration
**In one sentence:** FAME runs orchestrators and agent roles as FaaS functions with checkpointed async bridges to external tools, and restores persistent Agent Memory from DynamoDB/S3 across turns to avoid missing state or redundant tool calls.
## Key points
- The orchestrator workflow is itself a FaaS function that invokes agent roles, routes workflow state, and either waits synchronously for short-running roles or uses the async path for long-running roles.
- Long-running External MCP (EMCP) tools remain external while orchestrator and agent roles run as FaaS components; FAME checkpoints state and suspends execution across both the orchestrator-agent and agent-tool bridges, then resumes from callbacks.
- FAME separates three forms of state: Client Memory (user-visible request/response history), Agent Memory (workflow execution state including LLM messages, MCP inputs/outputs, tool handles, role decisions), and an actor memory prompt instructing when to reuse prior outputs.
- FAME persists Agent Memory in DynamoDB using session and invocation identifiers, compressing or replacing large tool payloads with S3 handles before injecting state into the role that needs it, with Evaluator or Joiner persisting updated state for later turns.
- Stateless execution fails in two ways that persistent AM avoids: later turns fail because earlier tool outputs are missing, or they repeat earlier tool calls and re-ingest large payloads into the prompt, stressing LLM context size.
- Four implemented patterns differ in control flow but all form composite services depending on workflow state and LLM-directed MCP service calls: ReAct (Planner, Actor, Evaluator, 512 MB), Reflexion (Actor, Evaluator, Self-Reflection, 256 MB), LLM Compiler (Planner, Executor, Joiner 256 MB; TFU 128 MB), MLZero (Perception, Semantic, Coder 512 MB; MCTS, SyncS3 128 MB).
- MLZero is the driving workload for timeout-safe async execution because its Coder role invokes an EMCP sandbox whose execution can exceed the FaaS function lifetime, while agent roles stay FaaS and the long tool call stays outside FaaS via checkpointed async bridges.
---
## Figure 3: FaaS orchestrator, agents, and checkpointed bridges
**Covers:** Fig. 3 and p. 7 async-path statement

> "Figure 3: Architecture of FAME for long-running External MCP (EMCP) workflows. The orchestrator and agent roles run as FaaS components, while long-running tools remain external. FAME checkpoints state and suspends execution across both the orchestrator-agent and agent-tool bridges, then resumes from callbacks when the downstream execution completes."

- Labeled flow in figure: `#0 : DynamoDB Restore` (State Summary with `turn_metadata`, `agent_trace`), `#1 : S3 Put from FO`, `#4 : S3 List+Read from FO'`, `#2 : S3 Put from FA`, `#3 : S3 List+Read from FA'`, `#5 : DynamoDB Push State Summary`, with S3 Checkpoint Store, Cache Manager, MCP Servers, Coding Sandbox, and MCTS Tree persisting the turn's agent memory.
- Orchestrator behavior:

> "The orchestrator workflow is itself a FaaS function in Fig. 3: it invokes agent roles, routes workflow state and either waits synchronously for short-running roles or uses the async path in §4 for long-running roles."

## Table 1: Agentic patterns mapped to FAME
**Covers:** Table 1 and §3 four-pattern summary

> "Table 1 summarizes the four patterns we implement [39, 33, 18, 15]. They differ in control flow, from sequential plan–act–evaluate loops to DAG execution and MCTS search, but all form composite services that depend on workflow state and LLM-directed MCP service calls [44, 17]."

| Pattern | Roles (Lambda, MB) | Control Flow | Memory Model |
|---|---|---|---|
| ReAct (RT) [39] | Planner, Actor, Evaluator (512) | Iterative plan→act→evaluate loop (Fig. 1); Evaluator routes failure feedback to Planner for replanning | Cumulative intra-session AM (default) |
| Reflexion (RX) [33] | Actor, Evaluator, Self-Reflection (256) | Rather than replanning on failure, agent self-reflects on its trajectory; verbal feedback steers subsequent attempts | Two-tier: short-term trajectory + long-term reflections (App. §A.1) |
| LLM Compiler (LM) [18] | Planner, Executor, Joiner (256); TFU (128) | Compiles request into DAG of concurrent tool calls, exposing parallelism where dependencies permit | Default AM: Planner injects prior session context; Joiner saves summary, DAG structure, tool outputs |
| MLZero [15] | Percep., Semantic, MCTS optimizer [24] iteratively; Coder (512); MCTS, SyncS3 (128) | MCTS optimizer expands tree; Coder generates and executes code in sandbox | Default AM via Perception; MCTS tree grown per iteration (code, stdout/err, evals) |

> "MLZero differs from the first three short-tool patterns because its Coder role invokes an EMCP sandbox whose execution can exceed the FaaS function lifetime. We therefore use MLZero as the driving workload for the timeout-safe async execution design (§4). The agent roles remain FaaS functions, while the long tool call remains outside FaaS and is accessed through checkpointed async bridges."

Implementation details are in Appendix §B.

## Persistent Agent Memory across Turns (§3.2)
**Covers:** §3.2, including Fig. 11 reference and per-pattern specialization

> "Agentic workflows require state even when each FaaS function is stateless."

- Three forms of state:
  - "Client Memory (CM) is the user-visible request and response history [22]."
  - "Agent Memory (AM) is the workflow execution state, including intermediate LLM messages, MCP inputs and outputs, tool handles and role-level decisions [35, 22]."
  - "The same memory abstraction records tool outputs and handles from both FaaS-wrapped MCP tools and EMCP tools, so downstream roles can reuse prior results without depending on where the tool executed."
  - "Lastly, the actor memory prompt is an instruction that tells the Actor when to reuse prior tool outputs rather than issuing redundant MCP calls."
- Memory modes illustrated in Appendix Fig. 11 for ReAct: "empty memory uses only the current request, client-native memory adds prior user-visible turns, and AM injects internal execution state to preserve context and avoid redundant tools."
- Persistence mechanism: "FAME persists AM in DynamoDB using session and invocation identifiers. On each workflow invocation, FAME retrieves the relevant prior AM, compresses or replaces large tool payloads with S3 handles, and injects the resulting state into the role that needs it. On completion, the Evaluator or Joiner persists the updated state for later turns."
- Failure modes avoided: "later turns can fail because earlier tool outputs are missing in the state, or they can repeat earlier tool calls and re-ingest large payloads into the prompt, stressing the LLM context size."
- Per-pattern specialization: "ReAct and LLM Compiler use cumulative intra-session AM. Reflexion additionally stores short-term trajectories and long-term reflections to steer retries. MLZero persists tree state across iterations, including generated code, execution output, evaluation results, and selected MCTS nodes. These variants use the same externalization mechanism, but differ in what state each pattern needs to resume or improve later steps."

## MCP service distinction (§3.3 opening)
**Covers:** §3.3 first lines only (chunk truncates thereafter)

> "FAME distinguishes between FaaS MCP services and External MCP services. FaaS MCP services are used for short-running service invocations that can execute within the function lifetime and benefit from elastic scaling, fine-grained billing, S3 handle passing,"
