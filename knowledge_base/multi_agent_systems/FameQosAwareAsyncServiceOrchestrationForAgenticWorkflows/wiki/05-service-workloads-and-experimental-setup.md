> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Service Workloads and Experimental Setup
**In one sentence:** FAME is evaluated on short-running MCP workloads (ReAct/Reflexion/LLM Compiler over four apps and five memory/cache configs on Step Functions + Lambda) and long-running EMCP workloads (MLZero on two MLE-Bench tasks via a callback-driven async orchestrator), all on AWS ap-south-1 with fixed prompts, services, models, and inputs so differences reflect runtime, memory, I/O, and checkpointing behavior.
## Key points
- Two execution dimensions are studied: short-running MCP invocations across ReAct, Reflexion, and LLM Compiler, and long-running EMCP services with MLZero.
- Short-running workflows are orchestrated with AWS Step Functions; long-running EMCP workflows use FAME's callback-driven async orchestrator.
- All experiments run on AWS ap-south-1: short-tool workflows use Lambda + Step Functions with OpenAI GPT-4o-mini, long-running MLZero workflows use Deepseek-V4-pro through OpenRouter, both at temperature=0.
- Short-running workloads exercise 26 service tasks over 10 MCP services and 54 exposed tools, of which 24 tools are invoked by the evaluated tasks.
- Baselines for short tools are VM (EC2 c7i.* with 2/4/8 vCPUs) and AWS Bedrock AgentCore; for long-running EMCP they are VM (c7i.large), AgentCore, synchronous Step Functions, Durable Functions (DF), and FAME.
- Five memory/cache configurations are compared for short workloads: E (empty), N (client-native), C (MCP-output caching), M (agent memory injection), and MC (memory + caching).
- Metrics for short workloads cover E2E/per-turn latency, LLM input/output tokens, monetary cost, Actor-level splits, invocations, and cache hits; long-running metrics cover infrastructure/checkpoint/storage cost, billed duration, latency, and Did Not Finish (DNF) outcomes.
- Cost accounting uses provider pricing for the same region and time window: AC bills memory retention/active background work during I/O waits, while FAME fully suspends FaaS agent and orchestrator and resumes only on callback.

---
## Two evaluation dimensions
> "We evaluate FAME along two service-execution dimensions."

- First: short-running MCP service invocations using ReAct, Reflexion and LLM Compiler across four applications and five memory/cache configurations.
- These stress "cross-turn service context, MCP service input/output reduction, FaaS MCP wrapping, caching and S3 handle passing."
- Second: long-running EMCP services using MLZero on two MLE-Bench tasks.
- These stress "timeout-safe async service invocation, within-turn checkpointing, callback-based suspend/resume and idle-billing across service run-times."
- Orchestration: "short-running workflows are orchestrated with AWS Step Functions, whereas long-running EMCP workflows use FAME's callback-driven async orchestrator."

**Covers:** Section 5 introduction
## Common experimental controls

| Aspect | Short-running | Long-running EMCP |
|---|---|---|
| Region | AWS ap-south-1 | AWS ap-south-1 |
| Compute / orchestration | AWS Lambda and Step Functions | Callback-driven async orchestrator; sandbox in Docker on EC2 m6i.xlarge |
| Model | OpenAI GPT-4o-mini for all agent roles | Deepseek-V4-pro through OpenRouter across all platform configurations |
| Temperature | 0 | 0 |
| Controls | Prompts, services, model settings, task inputs fixed | Prompts, services, model settings, task inputs fixed |

> "So measured differences reflect service runtime, memory, MCP service I/O and checkpointing behavior rather than prompt or service variation."

**Covers:** Section 5 common setup
## Short-running MCP service workloads
> "The MCP tools are exposed through FaaS MCP service deployments, allowing FAME to apply S3 handle passing, service-output caching and singleton or consolidated MCP layouts."

- Scope: multi-turn applications, benchmark tasks, payload-heavy service interactions, and payload-light database lookups.
- Total: 26 service tasks over 10 MCP services and 54 exposed tools, of which 24 tools are invoked by the evaluated tasks.

**Covers:** Section 5.1 introduction
## Research Paper Summarization (RS)
- Three-turn session summarizing a paper from its title; Q1–Q3 ask for introduction/contributions, methods/analysis, and conclusions/implications.
- Q1 execution "downloads the paper PDF using an ArXiv MCP service [1] and summarizes sections using a RAG MCP service [4]."
- Q2/Q3 do not repeat the paper title, so later turns "must recall the Q1 paper context through memory injection rather than re-discovering/processing the PDF."
- Evaluated on three papers (P1–P3) of sizes 5.6 MB, 2.1 MB, and 3.7 MB.
- Payload-heavy because tools fetch and process large PDF artifacts.

**Covers:** Section 5.1.1
## Log Analytics (LA)
- Three-turn session over system logs: count error states, summarize timestamp statistics for most frequent error, generate comparative statistics with visualization.
- Uses 3 MCP servers: Log Analyzer for fetching/filtering logs, Calculator for aggregate statistics, and Visualization for generating/executing plotting code.
- Evaluates Apache, Hadoop, and OpenSSH log files (F1–F3) of sizes 170 KB, 380 KB, and 220 KB from LogHub.
- FAME's "pass by reference optimization using S3 handles is to avoid repeatedly embedding log contents in prompts."

**Covers:** Section 5.1.2
## TauBench (TB) and LiveMCPBench (LM)

| Workload | Tasks / turns | Domain | Payload character |
|---|---|---|---|
| TauBench (TB) | 10 read-only airline tasks: reservation retrieval, membership checks, policy enforcement | Database hosted on EC2 VM, exposed as MCP tools | Payload-light: "caching has limited benefit; memory primarily avoids redundant tool calls and preserves prior task context" |
| LiveMCPBench (LM) | 10 tasks: report generation, trend analysis over GitHub and arXiv, web reconnaissance, news/financial aggregation | Multi-MCP-server real-world tasks, single-turn | Often payload-heavy PDF/Markdown/JSON artifacts; stresses S3 handle passing and MCP I/O reduction; "cache hits are less common because task-local tool calls usually have unique signatures" |

**Covers:** Sections 5.1.3–5.1.4
## Long-running External MCP service workloads (MLZero)
> "We use MLZero for long-running EMCP service evaluation [15]. It decomposes Machine-Learning Engineering (MLE) into Perception, Semantic, Coder and MCTS roles."

- Coder invokes an EMCP sandbox service that executes generated code, trains models, and returns evaluation results.
- "This tool execution can exceed a single FaaS invocation window, so the sandbox remains external while FAME leverages async operations across the bridges."

| MLE-Bench task | Dataset | Iterations |
|---|---|---|
| Tabular-2022 (binary classifier) | 0.57 MB | 10 MCTS iterations |
| Dog-Breed (multi-class image classifier) | 0.75 MB | 3 iterations |

- Sandbox: Docker container on EC2 m6i.xlarge, 1 hour tool-side timeout.
- Four tools: exec sandbox, write file, read file, and kill processes.
- "Each configuration has its own sandbox to avoid interference."

**Covers:** Section 5.2
## Service runtime baselines

| Runtime | Short-tool (bursty) setup | Long-running EMCP setup |
|---|---|---|
| VM | Same agent graphs + MCP servers on EC2 c7i.* with 2/4/8 vCPUs | Same agent graphs on single EC2 c7i.large; only agent-side EC2 wall-clock counted as VM cost |
| Managed runtime (AC) | AWS Bedrock AgentCore (AC) with distributed agent runtimes | Distributed agent graphs on AgentCore |
| Step Functions | — | AWS Lambda functions without checkpointing: "the Coder Lambda waits synchronously for EMCP completion" |
| DF | — | Orchestrator + Coder on AWS Durable Functions with native checkpointing |
| FAME | FaaS MCP wrapping + memory/cache variants | Selective checkpointing and suspend/resume for both async bridges |

- All baselines use identical tools, prompts, model settings, and task inputs.
- "Appendix Table 5 contrasts these runtimes."

**Covers:** Section 5.3
## Configurations
Short-running memory/cache configurations:

| Config | Meaning |
|---|---|
| E | Empty memory, no prior context across turns |
| N | Client-native memory: prior user prompts and final responses |
| C | MCP service-output caching without agent memory |
| M | Agent memory injection: prior execution state and S3 handles retrieved and injected |
| MC | Combines agent memory and MCP caching |

- These "separate the effects of user-visible history, internal service execution state and deterministic service reuse."
- For C and MC: S3-based MCP caching with developer-set TTL, default 1-day TTL; S3 MCP cache flushed between independent runs.
- For M and MC: actor memory prompt enabled; it "instructs the Actor to inspect prior service messages and reuse matching service outputs before issuing new MCP calls."
- Long-running EMCP: exercises runtime platforms (VM, AC, synchronous Step Functions, DF, FAME) rather than memory/cache variants; FAME uses the M variant.

**Covers:** Section 5.4
## Metrics and cost accounting
Short-running:
- Reports E2E latency per session, per-turn latency, LLM input and output tokens, monetary cost, Actor-level latency splits, MCP service invocations, and cache hits.
- Monetary cost includes LLM tokens and FaaS components (Lambda, Step Functions, DynamoDB, S3).
- Deterministic tasks (LA, TB) validated against expected outputs; non-deterministic (RS) checked with predefined LLM rubric.
- Averages over three independent runs.

Long-running EMCP:
- Isolates agent and orchestrator behavior; reports infrastructure cost, checkpoint operation cost, storage cost, billed duration, infrastructure latency, and Did Not Finish (DNF) outcomes.
- "LLM, external service execution and application-function costs are common across runtimes."
- Stacked bars decompose infrastructure cost into cold-start overhead, communication/compute, and checkpoint operations/storage; markers report latency and billed duration.
- Median run selected by E2E latency across three trials.
- Billing semantics: "While AC does not bill idle CPU during pure I/O waits, long-running sessions are billed for retaining memory footprint and active background work such as waiting for long tool-calls [10]. In contrast, FAME fully suspends the FaaS agent and orchestrator and resumes only on callback, mitigating billed time."
- "Costs are computed from metered durations, storage operations and token counts using provider pricing for the same region and time window."
- Relative trends driven by runtime semantics: "always-on runtimes bill idle waits, synchronous FaaS can hit function lifetime limits, and async FaaS shifts cost to dispatch, checkpoint, callback, restore and resume."

**Covers:** Section 5.5
