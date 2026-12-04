[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Background: Agentic Workflows and Service Trade-offs
**In one sentence:** Agentic workflows decompose LLM tasks into stateful reasoning plus MCP tool calls that fit bursty FaaS execution but need externalized state and async invocation to avoid prompt inflation, idle billing, and timeouts.
## Key points
- Four evaluated patterns — ReAct (plan–act–observe), Reflexion (self-reflection over failed trajectories), LLM Compiler (tool calls into a dependency graph), and MLZero (iterative code generation/execution) — all form composite services depending on explicit workflow state and external MCP invocation.
- Agent memory is distinguished across three scopes — (i) within an invocation across reasoning/tool-use steps, (ii) across turns within a user session, (iii) across sessions — and must be externalized because FaaS functions are stateless, or later turns fail, repeat tool calls, and inflate latency and LLM input tokens.
- MCP services expose tools for discovery/invocation while the agent decides what to call, but large responses inflate prompts/context, repeated calls increase latency, long-running tools block execution, and workloads increasingly compose many MCP tools.
- FaaS (e.g., AWS Lambda, Azure Functions) offers event-driven execution, auto-scaling, and fine-grained billing matching bursty traffic, but functions are stateless and time-limited, so state must be externalized, large MCP payload movement avoided, and tools exceeding the invocation window handled.
- Bursty Research Paper Summarization with ReAct (bursts of 8, 24, 48 requests/s with 180 s idle, repeated 5×): FAME lowers platform cost 8–12× vs VM sizes and 43–106× vs AgentCore, translating to 8–43% overall cost reduction since LLM tokens still dominate, with latency comparable to managed runtime.
- Long-running MLZero Tabular-2022 with external sandbox MCP (minutes-to-hours training/evaluation): VM/AC cost 35–81× higher than FAME due to retained billable resources, while synchronous AWS Step Functions blocks inside Lambda and times out on 3 of 10 Coder iterations at the 900 s limit versus FAME suspend/resume from callbacks.
- AWS Lambda Durable Functions checkpoint progress and resume from events/callbacks for long logical executions, but cost depends on durable operations, callbacks, checkpoints, and replay steps, making runtime and billing model central to FaaS agentic design.
---
## Agentic workflow decomposition
**Covers:** §2 Background

Agentic workflows "decompose an LLM-driven task into repeated reasoning, tool invocation, observation and state update steps."

| Pattern | Mechanism per chunk |
|---|---|
| ReAct | Iterates over plan–act–observe steps [39] |
| Reflexion | Adds self-reflection over failed trajectories [33] |
| LLM Compiler | Compiles tool calls into a dependency graph [18] |
| MLZero | Uses iterative code generation and execution for machine-learning engineering tasks [15] |

> "These patterns differ in control flow, but all form composite services that depend on explicit workflow state and external MCP service invocation."

## Agent memory and MCP service plane
**Covers:** §2 Background

- Memory scopes: "(i) Within an invocation across reasoning and tool-use steps, (ii) Across turns within a user session, and (iii) Across sessions."
- "Prior works identify memory as a core requirement for agentic systems [35, 22]."
- "In cloud deployments, this state must be externalized because FaaS functions are stateless. Otherwise, later turns can fail due to missing context or repeat earlier tool calls, increasing latency and LLM input tokens."
- "MCP services provide the tooling plane for these workflows. It exposes tools for discovery and invocation, while the agent decides which tool to call and how to use the returned output [31]."
- Bottlenecks: "large tool responses can inflate prompts and LLM context usage, repeated tool calls can increase latency, and long-running tools can block agent execution."
- "Recent MCP benchmarks show that practical agentic workloads increasingly compose many MCP tools, making this plane important for runtime performance [30, 28]."

## FaaS properties and limits
**Covers:** §2 Background

- "Function-as-a-Service (FaaS) platforms such as AWS Lambda and Azure Functions provide event-driven execution, auto-scaling and fine-grained billing [14, 20]."
- "These properties match bursty agentic traffic, but FaaS functions are stateless and time-limited."
- Required: "externalize workflow state, avoid repeatedly moving large MCP payloads, and handle external tools whose execution exceeds the function invocation window."
- "AWS Lambda Durable Functions (DF) address long logical executions by checkpointing progress and resuming from events or callbacks [8, 9]. However, their cost depends on the number of durable operations, callbacks, checkpoints and replay steps."

## Why FaaS for bursty short-running workflows
**Covers:** §2.1, Fig. 2a

Workload: "Research Paper Summarization workflow using ReAct" with "bursts of 8, 24, and 48 requests/s, followed by 180 s idle periods, repeated five times," comparing "FAME with EC2 VM-based and AWS AgentCore managed agentic runtimes."

| Result | Exact numbers from chunk |
|---|---|
| Platform cost vs VMs | 8–12× lower relative to different VM sizes |
| Platform cost vs AgentCore | 43–106× lower |
| Overall cost reduction | 8–43%, because "total cost is still dominated by LLM token use" |
| Latency | "comparable to the managed runtime, with modest overhead relative to the largest VM configuration" |

Mechanism: "FaaS scales with the burst and stops billing during idle periods, while always-on VMs continue to pay for provisioned resources while managed runtimes charge a premium."

## Why async invocation for long-running external services
**Covers:** §2.2, Fig. 2b

- Setting: "In MLZero from MLE-Bench [15], the Coder agent invokes an external sandbox MCP service that trains or evaluates code for minutes to hours. During this period, a synchronous agent does no useful compute, but the platform may continue billing the agent and orchestrator runtime."
- Workload: "Tabular-2022 MLZero workload."
- VM/AC: "complete the run, but retain billable resources while the sandbox executes, leading to 35–81× higher cost than FAME."
- Synchronous AWS Step Functions: "cheaper than always-on runtimes, but it blocks inside the constituent Lambda function and times out on 3 of the 10 Coder iterations, at the 900 s function limit."
- FAME: "suspends during the external tool wait and resume from callbacks, avoiding both idle billing and function timeouts."
- Summary claim: "short-running service workflows need cross-turn state and MCP service I/O reduction to control prompt cost and latency, while long-running External MCP services need timeout-safe async invocation across both the agent-service and orchestrator-agent bridges."

## FAME architecture framing in chunk
**Covers:** §3–§3.1 (as included in chunk tail)

- "FaaS Agentic Workflow Middleware for MCP and Async Execution (FAME) is our service-oriented middleware for deploying MCP-enabled stateful agentic FaaS workflows [31, 30]."
- Design principles: "(1) agentic patterns are decomposed into role-specific functions; (2) workflow state is externalized from the FaaS runtime; (3) FAME optimizes the MCP service plane: short-running MCP services are wrapped as FaaS endpoints [31, 14, 20], while long-running or resource-heavy services remain external and are accessed through async MCP bridges with checkpointed suspend/resume [8, 9, 13]."
- "FAME is open-sourced at http://github.com/dream-lab/FAME."
- "FAME maps the agents of an agentic workflow to a set of stateless FaaS roles choreographed by an orchestrator. Each role contains a small LangGraph subgraph [21] with its own prompt, resource configuration and state interface."

**Covers:** §2–§3.1, Fig. 2a–2b
