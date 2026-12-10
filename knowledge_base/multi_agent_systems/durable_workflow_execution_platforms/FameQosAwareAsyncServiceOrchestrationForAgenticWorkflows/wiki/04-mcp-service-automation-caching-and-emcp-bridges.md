[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# MCP Service Automation, Caching, and EMCP Async Bridges
**In one sentence:** FAME keeps long-running EMCP services externally hosted while making the agent-side path timeout-safe via async dispatch, checkpointed suspension and callback resume, and wraps short-running MCP tools as FaaS endpoints with S3 handle-passing, TTL caching, and singleton/consolidated layouts whose cost scales with resume operations rather than wait duration.
## Key points
- EMCP services are used for long-running or resource-heavy endpoints such as code-execution sandboxes or scientific services whose execution can exceed FaaS limits or require specialized resources.
- For EMCP tools FAME retains the service in its external hosting environment (e.g., VMs, baremetal) and optimizes only the agent-side communication path using async dispatch, checkpointed suspension, and callback-based resume.
- For FaaS MCP tools FAME wraps MCP servers as FaaS endpoints by normalizing tool inputs and outputs for HTTP invocation, preserving MCP tool semantics and collecting telemetry such as execution duration and resource usage.
- Two FaaS MCP input/output optimizations: S3 handle passing stores large tool outputs in AWS S3 and passes object handles through prompts and downstream tools; tool-output caching stores deterministic MCP outputs under argument-derived keys in S3 with developer-configured TTL values.
- For FaaS MCP services FAME supports singleton layouts (one function per MCP service or tool, improving isolation and resource sizing) and consolidated layouts (frequently co-invoked tools combined into one function service, amortizing cold starts and reducing steady-state invocation overhead).
- Timeout-safe invocation covers two bridges: the agent–tool-service bridge (agent dispatches EMCP tool, checkpoints and suspends) and the orchestrator–agent bridge (orchestrator dispatches long-running agent role, checkpoints and suspends), both resuming from callbacks so neither Coder agent nor orchestrator is billed during the external wait.
- Selective checkpointing replaces the default LangGraph checkpoint store with a custom S3 CRUD backend and adds a checkpoint-required flag set only by nodes that can dispatch a long-running service; the long/short decision comes from the MCP service profile by the workflow designer, with short-running FaaS MCP services executing synchronously and EMCP services marked async when they use external resources, have tool-side timeouts approaching/exceeding the Lambda limit, or are known to run minutes to hours (e.g., MLZero sandbox).
- Cost driver shifts from wait duration to resume operations: callbacks (EMCP invokes agent FunctionUrl; agent invokes orchestrator callback) make cost independent of tool runtime after dispatch, using cheaper S3 Put, List and Get versus DF durable invoke, callback, step, data-written and replay operations, with FAME storing larger explicit checkpoints but for fewer durable operations and avoiding replay of intermediate graph steps.
---
## EMCP services and FaaS MCP wrapping
FAME distinguishes two MCP service classes. EMCP services handle long-running or resource-heavy endpoints such as code-execution sandboxes or scientific services, whose execution can exceed FaaS limits or require specialized resources. For these, FAME retains the service within its external hosting environment (e.g., VMs, baremetal) and optimizes the agent-side communication path using async dispatch, checkpointed suspension and callback-based resume.

For FaaS MCP tools, FAME wraps MCP servers as FaaS endpoints by normalizing tool inputs and outputs for HTTP invocation, preserving MCP tool semantics and collecting telemetry such as execution duration and resource usage. This allows workflow developers to deploy short-running MCP tools as elastic cloud functions rather than maintaining long-running services/VMs for bursty interactions.

## Input/output optimizations: S3 handle passing and caching
FAME applies two input/output optimizations to FaaS MCP tools:

| Optimization | Mechanism |
|---|---|
| S3 handle passing | Stores large tool outputs in AWS S3 and passes object handles through prompts and downstream tools |
| Tool-output caching | Stores deterministic MCP outputs under argument-derived keys in S3 with developer-configured time-to-live (TTL) values |

These optimizations reduce repeated prompt payloads, redundant tool execution and LLM input tokens.

## Singleton vs consolidated FaaS layouts
For FaaS MCP services, FAME supports both singleton and consolidated layouts. Singleton deployments assign one function to each MCP service or tool, improving isolation and resource sizing. Consolidated deployments combine frequently co-invoked tools into one function service, amortizing cold starts and reducing steady-state invocation overhead.

## Timeout-safe async invocation for long-running workflows
Long-running agentic workflows expose a mismatch between FaaS execution limits and external service runtimes. In MLZero workloads, the Coder agent invokes an EMCP sandbox that may run training or evaluation jobs for minutes to hours. If the Coder Lambda function waits synchronously, it can hit the function lifetime limit; if the orchestrator waits synchronously for the Coder, the orchestrator also becomes a long-running FaaS execution even though it is only waiting for the agent callback. Thus timeout-safe service invocation must cover both the agent–tool-service bridge and the orchestrator–agent bridge.

The async path works as follows: the agent–tool bridge dispatches the EMCP tool, checkpoints the agent FaaS state and suspends the agent; the orchestrator–agent bridge dispatches the long-running agent role, checkpoints the orchestration FaaS state and suspends the orchestrator. Both bridges resume from callbacks, so neither the Coder agent nor the orchestrator is billed during the external tool wait.

Figure 4 in the chunk details the 12-step agent-tool sequence: node-exec complete, evaluate whether checkpoint is required (selective checkpointing for cost savings), save state to S3, acknowledge checkpoint saved, ACK, dispatch request to EMCP, acknowledge task received, agent function suspends, async callback (response + Task ID), FAME wrapper catches callback and fetches state, request checkpoint (Task ID), retrieve state from S3, return checkpoint state (twice in diagram), pass restored state fused with response, then agent restores state and resumes next steps. The pattern is similar for the orchestrator–agent bridge.

## Agent–Tool Service Async Bridge
When the agent dispatches an EMCP call, the service returns an ACK and an MCP TaskId. FAME uses this TaskId as the LangGraph ThreadId for checkpoint correlation. The agent's LangGraph state, agent memory, pending tool-call arguments, service metadata, callback target, and execution metadata are serialized through the LangGraph checkpointer and stored using a custom S3 CRUD backend. The execution metadata also records the NextNode, which identifies where the agent graph should continue after the tool result arrives. Once the checkpoint is committed, the Lambda call returns, suspending the agent FaaS execution.

The EMCP service returns results through a callback to the agent's Lambda FunctionUrl. Per the chunk:

> "This avoids polling, whose cost grows with the number of status checks, and instead makes response delivery independent of the tool duration."

The callback enters a FAME resume-mode path in the Lambda handler, uses the returned TaskId/ThreadId to locate the latest S3 checkpoint, deserializes the LangGraph state, attaches the tool result or S3 result handle, and resumes execution from the stored NextNode. Thus the agent consumes FaaS time only for dispatch, checkpoint, callback, restore and resume.

## Orchestrator–Agent Async Bridge
The same suspend/resume pattern applies between the orchestrator and a long-running agent role such as the Coder, with the orchestrator being the FaaS and the Coder being the long-duration invocation. The orchestrator internally uses a LangGraph wrapper for the long-running agent call. Before dispatching the Coder, FAME checkpoints the orchestration state, pending agent invocation metadata, callback target, and continuation state through the same S3-backed checkpointing interface. The orchestrator then invokes the Coder asynchronously and returns after receiving an ACK, rather than waiting while the Coder blocks on the EMCP sandbox.

When the Coder completes, it invokes the orchestrator callback. The callback restores the orchestration checkpoint from S3, attaches the Coder result to the workflow state, and resumes the orchestrator from the resume point. This separates the billable lifetime of the orchestrator from the billable time of the Coder and the external sandbox, while preserving the same logical workflow order as synchronous execution.

## Selective checkpointing
FAME builds on the LangGraph checkpointer but replaces the default checkpoint store with a custom S3 CRUD backend. A naive implementation checkpoints every graph node, which increases S3 Put/List/Get operations and callback-restore overhead. FAME instead adds a checkpoint-required state flag: nodes that can dispatch a long-running service set this flag before execution; other nodes remain on the synchronous inline path.

The long/short decision is made from the MCP service profile by the workflow designer rather than by waiting at runtime; short-running FaaS MCP services execute synchronously. EMCP services are marked async when they use external resources, have tool-side timeouts that can approach/exceed the Lambda limit, or are known from the workflow design to run for minutes to hours, e.g., the MLZero sandbox.

Per the chunk:

> "Selective checkpointing is the key distinction between FAME and durable execution platforms such as AWS DF, which records durable operations and replays execution on resume."

FAME stores explicit LangGraph state only at service suspension boundaries, i.e., the two bridges. Implementation details are in Appendix §B.

## Cost implications
The async design changes the cost driver from wait duration to resume operations. In synchronous VM, AgentCore or Step Functions, platform cost scales with the EMCP wait because the agent or orchestrator remains allocated. Polling also scales with wait duration through repeated billed checks. FAME instead uses callbacks: EMCP invokes the agent FunctionUrl, and the agent invokes the orchestrator callback, so cost is independent of tool runtime after dispatch.

A FAME checkpoint set uses (cheaper) S3 Put, List and Get: storing the serialized LangGraph checkpoint, finding the latest checkpoint for the ThreadId, and restoring it on callback. DF instead charges durable invoke, callback, step, data-written and replay operations. Thus FAME may store larger explicit checkpoints but for fewer durable operations, and avoids replaying intermediate graph steps.

This explains the long-running results in §6.5: Step Functions times out on synchronous waits, DF and FAME avoid the timeout, and FAME is cheaper because it checkpoints only at service suspension boundaries using the LangGraph state and S3-backed checkpoint store.

**Covers:** chunk §8 caching and consolidation / EMCP services through §4–4.4 timeout-safe async invocation, both bridges, selective checkpointing, and cost implications
