> [[index|Wiki]] | [[summary|Summary]]

# FAME: QoS-aware Async Service Orchestration for Agentic Workflows — Digest

## 1. [[wiki/01-fame-qos-aware-async-service-orchestration|FAME: QoS-aware Async Service Orchestration for Agentic Workflows]]

**In one sentence:** FAME is a FaaS-based service-oriented middleware that optimizes MCP-enabled agentic workflows via modular service orchestration, explicit state management, MCP input/output reduction, and timeout-safe async invocation for long-running external services.

## Key points

- Agentic workflows (ReAct, Reflexion, LLM Compiler) combine LLM reasoning, planning, memory, and tool invocation, increasingly via Model Context Protocol (MCP) services for tool discovery and invocation.
- Always-on VMs and managed agent runtimes (e.g., AWS Bedrock AgentCore) simplify deployment but over-provision bursty short-running workloads and bill idle wait time or hit execution limits on long-running tool calls lasting minutes to hours.
- FaaS offers elastic scaling and fine-grained billing but its stateless, time-limited execution conflicts with agent memory, large MCP payloads, and long external tool calls.
- FAME decomposes agentic patterns into modular serverless (FaaS) agent roles, persists workflow state through agent memory injection, and reduces MCP overhead via S3 handle passing and tool-output caching.
- For long-running external MCP (EMCP) tools, FAME checkpoints agent and orchestrator state, suspends execution while the tool runs, and resumes from callbacks without billing idle waits, making agent–tool and orchestrator–agent bridges timeout-safe.
- Across 26 short-running service tasks over 10 MCP servers, FAME reduces infrastructure cost by 8–12× vs VMs and 43–106× vs managed runtimes, latency by up to 17×, input tokens by up to 88%, and total cost by up to 66%.
- On two long-running MLZero workloads from MLE-Bench, FAME completes all iterations while synchronous AWS Step Functions time out, and is 3.64–4.24× cheaper than AWS Durable Functions at the agent level and 2.67–8.23× cheaper at the orchestrator level.

## 2. [[wiki/02-background-agentic-workflows-and-service-tradeoffs|Background: Agentic Workflows and Service Trade-offs]]

**In one sentence:** Agentic workflows decompose LLM tasks into stateful reasoning plus MCP tool calls that fit bursty FaaS execution but need externalized state and async invocation to avoid prompt inflation, idle billing, and timeouts.

## Key points

- Four evaluated patterns — ReAct (plan–act–observe), Reflexion (self-reflection over failed trajectories), LLM Compiler (tool calls into a dependency graph), and MLZero (iterative code generation/execution) — all form composite services depending on explicit workflow state and external MCP invocation.
- Agent memory is distinguished across three scopes — (i) within an invocation across reasoning/tool-use steps, (ii) across turns within a user session, (iii) across sessions — and must be externalized because FaaS functions are stateless, or later turns fail, repeat tool calls, and inflate latency and LLM input tokens.
- MCP services expose tools for discovery/invocation while the agent decides what to call, but large responses inflate prompts/context, repeated calls increase latency, long-running tools block execution, and workloads increasingly compose many MCP tools.
- FaaS (e.g., AWS Lambda, Azure Functions) offers event-driven execution, auto-scaling, and fine-grained billing matching bursty traffic, but functions are stateless and time-limited, so state must be externalized, large MCP payload movement avoided, and tools exceeding the invocation window handled.
- Bursty Research Paper Summarization with ReAct (bursts of 8, 24, 48 requests/s with 180 s idle, repeated 5×): FAME lowers platform cost 8–12× vs VM sizes and 43–106× vs AgentCore, translating to 8–43% overall cost reduction since LLM tokens still dominate, with latency comparable to managed runtime.
- Long-running MLZero Tabular-2022 with external sandbox MCP (minutes-to-hours training/evaluation): VM/AC cost 35–81× higher than FAME due to retained billable resources, while synchronous AWS Step Functions blocks inside Lambda and times out on 3 of 10 Coder iterations at the 900 s limit versus FAME suspend/resume from callbacks.
- AWS Lambda Durable Functions checkpoint progress and resume from events/callbacks for long logical executions, but cost depends on durable operations, callbacks, checkpoints, and replay steps, making runtime and billing model central to FaaS agentic design.

## 3. [[wiki/03-fame-architecture-and-role-decomposed-orchestration|FAME Architecture and Role-Decomposed Orchestration]]

**In one sentence:** FAME runs orchestrators and agent roles as FaaS functions with checkpointed async bridges to external tools, and restores persistent Agent Memory from DynamoDB/S3 across turns to avoid missing state or redundant tool calls.

## Key points

- The orchestrator workflow is itself a FaaS function that invokes agent roles, routes workflow state, and either waits synchronously for short-running roles or uses the async path for long-running roles.
- Long-running External MCP (EMCP) tools remain external while orchestrator and agent roles run as FaaS components; FAME checkpoints state and suspends execution across both the orchestrator-agent and agent-tool bridges, then resumes from callbacks.
- FAME separates three forms of state: Client Memory (user-visible request/response history), Agent Memory (workflow execution state including LLM messages, MCP inputs/outputs, tool handles, role decisions), and an actor memory prompt instructing when to reuse prior outputs.
- FAME persists Agent Memory in DynamoDB using session and invocation identifiers, compressing or replacing large tool payloads with S3 handles before injecting state into the role that needs it, with Evaluator or Joiner persisting updated state for later turns.
- Stateless execution fails in two ways that persistent AM avoids: later turns fail because earlier tool outputs are missing, or they repeat earlier tool calls and re-ingest large payloads into the prompt, stressing LLM context size.
- Four implemented patterns differ in control flow but all form composite services depending on workflow state and LLM-directed MCP service calls: ReAct (Planner, Actor, Evaluator, 512 MB), Reflexion (Actor, Evaluator, Self-Reflection, 256 MB), LLM Compiler (Planner, Executor, Joiner 256 MB; TFU 128 MB), MLZero (Perception, Semantic, Coder 512 MB; MCTS, SyncS3 128 MB).
- MLZero is the driving workload for timeout-safe async execution because its Coder role invokes an EMCP sandbox whose execution can exceed the FaaS function lifetime, while agent roles stay FaaS and the long tool call stays outside FaaS via checkpointed async bridges.

## 4. [[wiki/04-mcp-service-automation-caching-and-emcp-bridges|MCP Service Automation, Caching, and EMCP Async Bridges]]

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

## 5. [[wiki/05-service-workloads-and-experimental-setup|Service Workloads and Experimental Setup]]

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

## 6. [[wiki/06-short-running-evaluation-latency-and-tool-calls|Short-Running Evaluation — Latency and Tool Calls]]

**In one sentence:** Persisted stateful service context lets multi-turn ReAct workflows complete later turns and cuts per-turn latency by reusing prior execution state and avoiding repeated MCP calls and large prompt payloads.

## Key points

- Without persisted context, baseline E DNFs on later turns for all four input files (queries Q2/Q3 for RS/P1, RS/P2, LA/F1 and LA/F2).
- Baseline N completes more often than E because it includes prior user-visible turns, but still repeats work because it lacks the internal service trace and S3 handles stored in AM.
- Variants M and MC inject prior execution state and reuse tool outputs, improving success rate and avoiding redundant MCP calls.
- On RS/P1 Q1, latency drops from about 100 s under E and 75 s under N to about 25 s under C/M/MC.
- The later-turn effect is larger: RS/P1 Q3 is DNF under E, about 200 s under N, and about 20–35 s under C/M/MC.
- On LA/F2 Q3, latency falls from about 190 s under N to about 40–55 s under C/M/MC.
- Reflexion follows the same trend as ReAct with up to 17× lower E2E latency by using persisted trajectories and reflections to steer retries, while LLM Compiler shows smaller gains on RS and weaker results on LA due to single-shot DAG planning mis-references, executor failures and expensive replans.

## 7. [[wiki/07-mcp-payload-reduction-tokens-and-cost|MCP Payload Reduction: Tokens and Cost]]

**In one sentence:** Reducing MCP service payloads via agent memory, S3 handle passing, and caching is the dominant cost lever for short-tool workflows because input tokens dominate cost and FAME cuts them by ~85%, lowering total cost by up to ~9.3×.

## Key points

- Input tokens dominate output tokens for the evaluated ReAct workloads, so cutting prompt payloads is the dominant cost lever.
- On RS/P1, aggregated session input tokens are 35,646 (E) and 33,277 (N) versus 4,536–6,013 for M/C/MC, an ≈85% reduction from reusing AM and S3 handles instead of re-inserting large tool outputs.
- Token savings lower RS total cost by ≈5.2× on P1 and ≈9.3× on P3 relative to N, with the same qualitative trend on LA/F1 Q3 where C/M/MC visibly lower the input-token bar and the LLM-cost marker.
- Reflexion follows the same trend with up to ≈84% fewer input tokens and order-of-magnitude cost reduction on RS, while LLM Compiler cuts RS tokens by 66–74% but its gains do not always transfer to LA because plan-quality errors trigger replans.
- Across short-tool applications LLM cost is ≈61–94% of total cost, so reducing input tokens matters more than reducing Lambda/Step Functions time: 50,000 input tokens cost ¢0.75 versus ≈50 s of Step Functions at ¢0.085, about 9× lower.
- MC gives the strongest savings on payload-heavy workloads: up to 88% input-token reduction and up to 66% total-cost reduction for the evaluated short-tool workloads.
- Payload-heavy LiveMCPBench tasks gain most (T9 ≈170 s under N to ≈85 s under MC; T2 ≈80 s to ≈40 s), while payload-light TauBench tasks gain less or neutrally (T8 and T10 ≈80 s to ≈60 s; T7 ≈110 s both; T6 modestly higher under MC).
- Caching helps only with deterministic reuse: RS C 6/22 (27%) vs MC 0/16 (0%) because AM prevents repeated calls, LA C 11/54 (20%) and MC 10/55 (18%), TauBench and LiveMCPBench 0 hits.

## 8. [[wiki/08-payload-size-and-memory-cache-ablations|Checkpoint Cost Breakdown and Async Savings (Fig. 9, Discussion, Related Work)]]

**In one sentence:** FAME lowers long-running MLZero cost by checkpointing only at suspension points on S3, beating DF on operation and storage cost and beating synchronous/step-function orchestration on billed wait time, with evaluation scoped to service-execution behavior rather than agent quality.

## Key points

- On Tabular-2022, FAME Coder-agent infrastructure cost is 0.083¢ vs DF 0.30¢ (3.64× cheaper) with 52.3 s vs 136.7 s latency; on Dog-Breed it is 0.022¢ vs 0.094¢ (4.24× cheaper) with 12.5 s vs 43.3 s latency.
- FAME checkpoints only at the 40 async call nodes in Tabular-2022 while DF checkpoints after every node/step plus an additional 60 steps, avoiding log-based replay for the full durable execution.
- At the orchestrator level on Tabular-2022, FAME costs 0.042¢ vs 0.11¢ for DF (2.67×) and 0.32¢ for Step Functions (7.25×); on Dog-Breed 0.014¢ vs 0.039¢ (2.79×) and 0.11¢ (8.23×), with comparable async latencies so the benefit is cost.
- For the Agent–Tool bridge on Tabular-2022, FAME S3 Put/List/Get operations cost 0.044¢ vs 0.103¢ for DF callbacks alone, about 3.7× lower after DF step overhead; Dog-Breed is about 3.8× lower.
- Despite storing larger objects, FAME storage is 95.2× cheaper (Tabular-2022) and 175× cheaper (Dog-Breed) at the Coder level; agent–tool storage is 95.2× cheaper despite 3.4× larger size and orchestrator checkpoint 142.1× cheaper despite 2.28× larger size because S3 storage is 324× cheaper than DF.
- Synchronous Step Functions fails when Coder Lambda waits beyond FaaS lifetime (3 of 10 Coder iterations for Tabular-2022, 2 of 3 for Dog-Breed), while AC completes but bills idle waits (e.g., Tabular-2022 Coder 168 s useful over 6,810 s billed; orchestrator 11.2 s useful over 7,279 s billed).
- Timeout-safe execution requires async at both bridges since suspending only the Coder still leaves the orchestrator billable; FAME cost scales with checkpoint, callback and resume operations rather than external tool wait-time, but does not cover lost callbacks, storage outages, checkpoint corruption, or adversarial MCP outputs.

## 9. [[wiki/09-long-running-emcp-async-execution-and-checkpointing|Long-running EMCP Async Execution and Checkpointing]]

**In one sentence:** Long-running agentic tools run for minutes to hours and prior tool/MCP work ignores runtime/orchestrator behavior during those waits, so FAME adds timeout-safe async suspend/resume with selective LangGraph checkpointing at both bridges, proving cheaper than Durable Functions and timeout-free versus Step Functions on two MLE-Bench MLZero workloads.

## Key points

- Long-running agentic workflows increasingly appear in scientific, machine-learning, and compute-bound settings where external tools execute for minutes to hours.
- Tool collections and MCP wrappers expose sandboxes, HPC systems, simulations, and scientific data tools to LLM agents, but focus on tool availability and domain capability without evaluating agent runtime and orchestrator behavior during long tool execution.
- FAME targets this execution-fabric gap: the long-running tool stays external, while the agent and orchestrator are FaaS components that must avoid timeouts and idle billing.
- FAME checkpoints selected LangGraph state, suspends FaaS execution during external tool waits, and resumes from callbacks across both the agent-tool and orchestrator-agent bridges.
- Compared with alternatives, Durable Functions uses durable operations and replay while Step Functions supports callback-based orchestration at the workflow level; FAME differs by applying selective LangGraph checkpointing at both bridges to reduce durable-operation and replay overhead.
- On two MLE-Bench MLZero workloads, FAME avoids synchronous Step Functions timeouts and is 3.64–4.24× cheaper than Durable Functions at the agent level and 2.67–8.23× cheaper at the orchestrator level.
- Across 26 short-tool tasks over 10 MCP servers (reported in Conclusions), FAME reduces latency by up to 17×, input tokens by up to 88%, and total cost by up to 66%, via modular serverless roles, agent-memory state externalization, and S3 handle passing plus tool-output caching.

## 10. [[wiki/10-related-work-and-references|Related Work Reference and Appendix: Cross-Turn Memory and Workflow Implementation]]

**In one sentence:** This chunk supplies reference [44] (Zou et al. 2014 on QoS-aware dynamic composition) plus FAME Appendix A–B detailing DynamoDB-backed cross-turn Agent Memory and the ReAct, Reflexion, and LLM Compiler serverless implementations with exact limits and fault handling.

## Key points

- Agent Memory (AM) is persisted outside the FaaS runtime in DynamoDB keyed by session id plus invocation id, each record storing an `expireAt` field and an optimized `messages` object.
- On the first invocation of a session FAME commits the Evaluator's accumulated state; on later invocations it retrieves prior AM, compresses or replaces large tool outputs with S3 handles, injects state into Planner or Actor, and after each run appends only the new Evaluator delta.
- Three ReAct memory modes are defined: Empty memory provides only the current User Request (UR), Client Memory (CM) adds prior user-visible requests/responses, and Agent Memory (AM) additionally injects internal tool calls, tool outputs, and S3 handles, combined with the actor-memory prompt to avoid missing context and redundant MCP calls.
- Fault handling uses at-least-once Lambda semantics with Step Functions workflow management, idempotent upserts keyed by session id:invocation id, exponential-backoff retries for transient FaaS faults, and bounded replanning with max iterations=3.
- Reflexion adds a two-tier model over ReAct AM: Short-Term Memory (STM) holds the Actor per-attempt trajectory and is cleared after Self-Reflection consumes it, while Long-Term Memory (LTM) holds a bounded sliding window of MAX REFLECTIONS=3 natural-language reflections injected into later Actor attempts; default AM retains optimized intra-session history, drops unnecessary system messages, replaces large payloads with S3 URIs, and enforces a 350 KB size cap before injection.
- ReAct is composed as a Step Functions workflow of Lambda role functions implemented as LangGraph subgraphs, with Planner and Evaluator each containing an LLM-call node, Actor iterating LLM reasoning plus MCP tool invocation until plan complete or loop limit 25, and Evaluator routing feedback to Planner for replanning.
- Reflexion adds an explicit Self-Reflection role producing verbal feedback stored as LTM and retried until success or bounded trial count, then Fail; LLM Compiler uses Planner numbered task list with dependencies (e.g. Task 3 -> Task 5), Task Fetching Unit dependency tracker, Step Functions Map with up to 10 parallel Executors, direct MCP attempt plus fallback LangGraph repair-agent retry, inner TFU -> ExecuteBatch -> TFU DAG-drain loop and outer Joiner -> Planner loop with up to 3 replans, plus concurrency limits, timeouts, and idempotent task identifiers.

## 11. [[wiki/11-long-running-cost-latency-and-dnf-results|Long-Running Cost, Latency, and DNF Results]]

**In one sentence:** Per-iteration Tabular-2022 MLZero results show synchronous Step Functions fails 3 of 10 Coder iterations on long sandbox waits while VM, AC, DF and FAME finish 10/10, with the always-active/synchronous cost gap repeating across MCTS iterations because those runtimes retain resources during the EMCP wait while async runtimes resume only on callback.

## Key points

- Figure 12 reports per-iteration median latency and cost for the Tabular-2022 MLZero run across AC, VM, SFN, DF, and FAME-OUS, split as Always-on versus FaaS, with latency axis 0–1000 s and cost axis 0.0–3.0 ¢.
- Synchronous Step Functions does not finish 3 of 10 Coder iterations (7/10 completed); VM, AC, DF, and FAME complete all 10 iterations (10/10).
- Each MLZero session uses a single coding sandbox: the orchestrator uploads problem description plus train/test datasets, invokes Perception to extract task structure, dataset schema, ML problem type, and libraries, initializing the MCTS root node.
- Each MCTS iteration selects/expands a node, invokes Semantic retrieval, passes context to Coder, generates a training script, executes it in the EMCP sandbox, then updates the node and backpropagates reward until the search budget is exhausted.
- MLZero invokes an external sandbox whose execution can exceed a single FaaS invocation window, which is why it is the driving workload for the timeout-safe async service invocation design in §4.
- The long-running cost gap is not one outlier iteration but the same pattern repeating across MCTS search, with always-active or synchronous runtimes retaining resources across the sandbox wait while async runtimes resume only after the sandbox returns.
- The AgentCore baseline keeps the session alive via background task (`app.add async task()` → `/ping` HealthyBusy, ACCEPTED + job identifier, `check status` poll every 30 s, in-memory dict + `threading.Lock`, `app.complete async task()` → Healthy), while FAME persists state through checkpointing and resumes only on callback so FaaS agent and orchestrator are not active during the EMCP wait.

## 12. [[wiki/12-per-turn-latency-and-actor-level-splits|Per-Turn Latency and Actor-Level Splits]]

**In one sentence:** Per-turn latency breakdowns show optimized FAME configurations reduce later-turn latency by avoiding repeated tool calls and large-artifact prompt insertion, with Reflexion gaining up to 17× on RS/P1 while LLM Compiler gains depend on DAG structure and plan quality.

## Key points

- Figure 13 shows average per-turn latency for ReAct on the third inputs, RS/P3 and LA/F3, with trends matching the main-text ReAct results in Fig. 5.
- Configurations with agent memory and MCP I/O optimizations reduce later-turn latency by avoiding repeated tool calls and repeated prompt insertion of large artifacts.
- With Reflexion, failed turns become targeted retries guided by persisted trajectories and reflections in DynamoDB.
- On RS/P1, optimized Reflexion configurations achieve up to 17× lower latency, while LA/F1 shows smaller but consistent reductions (Fig. 14a, Fig. 14b).
- LLM Compiler exposes workflow-level parallelism, but on RS/P1 latency gains are modest because the workflow is mostly linear across turns (Fig. 14c).
- On LA/F1, LLM Compiler plan-quality issues can cause executor failures and replans, increasing latency for optimized configurations relative to N (Fig. 14d).
- Payload-heavy LiveMCPBench tasks benefit more from MC under Reflexion, while TauBench shows smaller task-dependent changes because its tool outputs are compact.
- Under the strongest short-running configuration MC, FAME latency is comparable to AgentCore across inputs while FAME has lower total cost from FaaS-based role execution and MCP I/O optimizations.

## 13. [[wiki/13-token-usage-and-total-cost-analysis|Token Usage and Total Cost Analysis]]

**In one sentence:** This chunk fragment reports input/output token use and monetary cost for Reflexion and LLM Compiler (Figure 15) together with the Tabular-2022 checkpoint operation/storage cost breakdown showing FAME ≈3.7×/≈2.5× cheaper than Durable Functions on operations and ≈95.2×/≈142.1× cheaper on storage cost despite larger checkpoints.

## Key points

- Figure 15 reports token use and cost for Reflexion and LLM Compiler across Query1–Query3, with bars for input/output tokens and markers for monetary cost in four panels: (a) Reflexion (RS/P1), (b) Reflexion (LA/F1), (c) LLM Compiler (RS/P1), (d) LLM Compiler (LA/F1).
- The cost/token accounting in the fragment distinguishes Planner input/output, Joiner input/output, Task fetching unit input/output, Executor input/output, plus Total cost, Infra cost, LLM cost, Avg. Input (10×), and Avg. Cost (¢).
- For RS steady-state latency (Fig. 18b), total MCP latency drops from 10.2 s to 7.9 s and per-call cost falls from ¢2.0 to ¢1.6.
- Singleton deployments remain useful for rare tools, heterogeneous resource needs, and tighter fault isolation.
- For checkpointing, a FAME operation set consists of S3 Put, List, and Get — storing the serialized LangGraph checkpoint, finding the latest checkpoint for the ThreadId, and restoring the checkpoint on callback — while DF operation cost includes durable communication primitives and step overheads.
- On checkpoint operations after adding DF step overheads, FAME is ≈3.7× cheaper on the Agent–Tool (A–T) bridge (ratio 0.27×) and ≈2.5× cheaper on the Orchestrator–Agent (O–A) bridge (ratio 0.40×), even though O–A has slightly higher base unit cost (1.21×).
- On storage, FAME stores larger explicit LangGraph checkpoints (3.40× larger on A–T, 2.28× larger on O–A) but the S3-backed store yields lower storage cost (0.0105× / ≈95.2× cheaper on A–T; 0.0070× / ≈142.1× cheaper on O–A), so the main advantage is fewer durable operations, lower storage cost, and no replay of intermediate LangGraph steps.

## 14. [[wiki/14-appendix-implementation-details-and-extra-figures|Appendix: Implementation Details and Extra Figures]]

**In one sentence:** This appendix chunk supplies Figure 18 on MCP caching/consolidation benefits for ReAct research-paper summarization and Table 5 comparing FAME against three AWS service-runtime baselines on orchestration, state, billing, and timeout behavior.

## Key points

- Figure 18 reports benefits of MCP optimizations for ReAct on Research Paper Summarization (P1), split into (a) MCP Caching (Latency and Cache Hits) and (b) MCP Consolidation (Cold-start and sustained latency).
- Table 5 compares four service runtimes: FAME (proposed QoS-aware FaaS middleware for MCP-enabled agentic workflows), AWS Bedrock AgentCore (managed agent runtime baseline), AWS Lambda Durable Functions (durable async FaaS baseline), and AWS Lambda Step Functions (synchronous FaaS orchestration baseline).
- FAME uses FaaS agent roles with callback-driven async orchestration for long EMCP waits, with dispatch, checkpoint, suspend, callback, restore, and resume across agent–tool and orchestrator–agent bridges.
- FAME persists cross-turn agent memory in DynamoDB and within-turn LangGraph checkpoints in S3, and resumes via EMCP callback to agent FunctionUrl plus agent callback to orchestrator restored by TaskId/ThreadId and NextNode.
- During long EMCP waits FAME's agent and orchestrator are inactive with cost shifted to checkpoint/callback/restore/resume, and it is timeout-safe through callback-based resume with selective checkpointing to reduce S3 Put/List/Get cost.
- Bedrock AgentCore uses a managed distributed runtime with long-running sessions plus background task and polling, cross-turn short-term memory, caller-poll resume, and an 8-hour runtime-lifetime timeout bound.
- Durable Functions uses checkpoint-and-replay durable execution with async operations/callbacks/replay, durable-managed state, timeout-safe async execution, and cost from durable operations, data-written, storage, and replay.

## The argument in five moves

1. Stateful, bursty, tool-dependent agentic workflows break on plain FaaS and waste money or time out on always-on VMs, managed runtimes, and synchronous Step Functions.
2. FAME re-architects them as FaaS role-decomposed composite services with externalized Agent Memory (DynamoDB) and S3-backed within-turn checkpoints orchestrated across agent–tool and orchestrator–agent bridges.
3. For short-running MCP tools it wraps servers as FaaS endpoints and cuts prompt/cost bloat with S3 handle passing, TTL caching, and singleton/consolidated layouts under five memory/cache configs.
4. For long-running EMCP tools it keeps execution external and makes both bridges timeout-safe via dispatch, selective checkpoint, suspend, and callback resume, shifting cost from wait duration to resume operations.
5. Across 26 short tasks and two MLZero MLE-Bench workloads this yields order-of-magnitude infra, token, latency, and checkpoint/storage wins over VM, AgentCore, Step Functions, and Durable Functions, scoped to service-execution behavior rather than agent quality.
