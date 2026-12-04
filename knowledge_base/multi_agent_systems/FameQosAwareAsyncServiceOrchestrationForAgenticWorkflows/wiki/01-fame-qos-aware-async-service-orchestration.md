[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# FAME: QoS-aware Async Service Orchestration for Agentic Workflows
**In one sentence:** FAME is a FaaS-based service-oriented middleware that optimizes MCP-enabled agentic workflows via modular service orchestration, explicit state management, MCP input/output reduction, and timeout-safe async invocation for long-running external services.
## Key points
- Agentic workflows (ReAct, Reflexion, LLM Compiler) combine LLM reasoning, planning, memory, and tool invocation, increasingly via Model Context Protocol (MCP) services for tool discovery and invocation.
- Always-on VMs and managed agent runtimes (e.g., AWS Bedrock AgentCore) simplify deployment but over-provision bursty short-running workloads and bill idle wait time or hit execution limits on long-running tool calls lasting minutes to hours.
- FaaS offers elastic scaling and fine-grained billing but its stateless, time-limited execution conflicts with agent memory, large MCP payloads, and long external tool calls.
- FAME decomposes agentic patterns into modular serverless (FaaS) agent roles, persists workflow state through agent memory injection, and reduces MCP overhead via S3 handle passing and tool-output caching.
- For long-running external MCP (EMCP) tools, FAME checkpoints agent and orchestrator state, suspends execution while the tool runs, and resumes from callbacks without billing idle waits, making agent–tool and orchestrator–agent bridges timeout-safe.
- Across 26 short-running service tasks over 10 MCP servers, FAME reduces infrastructure cost by 8–12× vs VMs and 43–106× vs managed runtimes, latency by up to 17×, input tokens by up to 88%, and total cost by up to 66%.
- On two long-running MLZero workloads from MLE-Bench, FAME completes all iterations while synchronous AWS Step Functions time out, and is 3.64–4.24× cheaper than AWS Durable Functions at the agent level and 2.67–8.23× cheaper at the orchestrator level.
---
## Abstract
**Covers:** Title block, authors, Abstract (arXiv:2601.14735v3 [cs.DC] 10 Aug 2026)

Paper: "FAME: QoS-aware Async Service Orchestration for Agentic Workflows" by Haseeb Abdullah Kollorath, Vaibhav Jha, Varad Kulkarni, Vinay, Nikhil Reddy, Anand Eswaran (IBM Research Lab, Bangalore), Praveen Jayachandran, and Yogesh Simmhan (Indian Institute of Science, Bangalore).

Verbatim problem statement:

> "These workflows are stateful, bursty and can block for minutes to hours while external tools execute. Always-on virtual machines and managed agent runtimes simplify deployment, but can over-provision capacity, bill idle wait time or encounter execution limits for long-running tool calls."

Verbatim solution claim:

> "We present FAME, a service-oriented middleware that optimizes MCP-enabled agentic workflows through modular service orchestration, explicit state management, MCP service input/output reduction and timeout-safe async invocation for long-running external services."

Mechanisms named in Abstract:

| Mechanism | Detail from Abstract |
|---|---|
| Composite services | Realized using FaaS-based agent roles |
| State persistence | Through agent memory injection |
| MCP overhead reduction | Using S3 handle passing and tool-output caching |
| Long-running tools | Checkpoint agent and orchestrator state, suspend execution, resume from callbacks without billing idle waits |

Reported results (Abstract):

| Workload | Result |
|---|---|
| 26 short-running service tasks over 10 MCP servers | Infrastructure cost reduced 8–12× vs VMs, 43–106× vs managed runtimes; latency reduced up to 17×; input tokens reduced up to 88%; total cost reduced up to 66% |
| Two long-running MLZero workloads from MLE-Bench | Completes all iterations while synchronous AWS Step Functions time out; 3.64–4.24× cheaper than AWS Durable Functions at agent level, 2.67–8.23× cheaper at orchestrator level |

## Agentic workflow model (Figure 1, ReAct)
**Covers:** §1 context, Figure 1

- Workflows commonly use recurring patterns such as ReAct, Reflexion, and LLM Compiler, authored with graph-based frameworks such as LangGraph and AutoGen.
- Figure 1 execution model for ReAct: the agent reasons over the user request and memory, invokes external tools, observes their outputs, and iterates until task completion (paths: "Task Not Completed. Replan" vs "Task Completed. Return Task Response").
- Flow elements: User → Task Request Prompt → Generate Plan (Params for LLM, Memory) → Decide if Task needs Tool(s) Exec. → Reason Agent → Act Agent (Query List of Tools, Execute Tool API, MCP Servers) → Observe Agent → loop.
- Services-computing framing: "the services-computing problem is not only how to build an agent, but how to compose, manage and optimize stateful tool-using services under latency, cost and completion constraints."

## Runtime trade-offs: VMs, managed runtimes, FaaS
**Covers:** §1, paragraphs on Always-on VMs / managed runtimes / FaaS

- Short-running workflows are bursty across users and tenants: VM deployments under-utilize provisioned capacity; managed runtimes incur higher platform charges.
- Long-running workflows expose a different failure mode: agent and orchestrator may remain allocated while an external MCP tool executes for minutes to hours, even though they are only waiting for a result.
- FaaS offers elastic scaling and fine-grained billing, but its stateless and time-limited execution model conflicts with agent memory, large MCP payloads, and long external tool calls.

## Three service-orchestration gaps
**Covers:** §1, three gaps

1. **Explicit state management (memory)** across turns, across agent roles, and within long-running iterations — without it, later turns either fail from missing context or repeat earlier tool calls, inflating latency and input tokens.
2. **MCP service input/output as a first-class QoS concern** — repeatedly moving large tool outputs through prompts increases LLM latency, context usage, and cost, while naïve FaaS wrapping of MCP servers can multiply cold starts and redundant tool invocations.
3. **Timeout-safe async invocation for long-running External MCP services** — FaaS platforms impose bounded function lifetimes, while durable workflows and managed runtimes differ greatly in how they bill wait-time, callbacks, checkpoints, and replay.

## FAME overview
**Covers:** §1, "We present FAME, a FaaS middleware..."

> "FAME decomposes agentic patterns into modular serverless roles, persists workflow state through agent memory injection, and reduces MCP input/output overhead using S3 handle passing and tool-output caching. For long-running EMCP tools, FAME checkpoints agent and orchestrator state, suspends execution while the tool runs, and resumes using callbacks."

- Stated effect: "This makes the agent–tool and orchestrator–agent bridges timeout-safe, while avoiding billing of FaaS wait-times."
- Scope: optimizes for both short-running and long-running MCP services.

## Contributions
**Covers:** §1, contributions list 1–4

1. Identifies service runtime trade-offs for MCP-enabled agentic workflows, contrasting always-on VM, AWS AgentCore managed-runtime, synchronous Step Functions, AWS Durable Functions (DF), and FAME deployments for bursty short-running and long-running service workloads (§2).
2. Designs FAME to map ReAct, Reflexion, LLM Compiler, and MLZero workflows to stateful composite services built from modular FaaS agent roles, cross-turn agent memory management, and within-turn checkpoints (§3, §4).
3. Optimizes MCP service invocation through automated FaaS wrapping, S3 handle passing, tool-output caching, and callback-based async invocation for long-running EMCP services (§3.3, §4).
4. Evaluates FAME on 26 short-tool tasks over 10 MCP services and two long-running MLZero workloads from MLE-Bench: short-tool invocation cost reduced 8–12× vs VMs and 43–106× vs managed runtimes, input tokens reduced up to 88%, and 3.64–4.24× cheaper than DF at agent level / 2.67–8.23× cheaper at orchestrator level for long-running workflows (§6).

## Relation to preliminary version
**Covers:** §1, closing paragraph

- Preliminary version appeared in IEEE ICWS 2026: focused on short-running agentic applications, cross-turn agent memory injection, and FaaS MCP optimizations such as S3 handle passing and tool-output caching.
- This article adds: a long-running service-orchestration layer; timeout and idle-billing failure modes (§2.2); within-turn checkpointing and callback-based suspend/resume across both agent–tool and orchestrator–agent bridges (§4); contrast with DF and Step Functions via checkpoint/replay and timeout comparisons (§6.5); evaluation of two long-running MLZero workloads from MLE-Bench (§5).
