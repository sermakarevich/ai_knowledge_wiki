> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Long-Running Cost, Latency, and DNF Results
**In one sentence:** Per-iteration Tabular-2022 MLZero results show synchronous Step Functions fails 3 of 10 Coder iterations on long sandbox waits while VM, AC, DF and FAME finish 10/10, with the always-active/synchronous cost gap repeating across MCTS iterations because those runtimes retain resources during the EMCP wait while async runtimes resume only on callback.
## Key points
- Figure 12 reports per-iteration median latency and cost for the Tabular-2022 MLZero run across AC, VM, SFN, DF, and FAME-OUS, split as Always-on versus FaaS, with latency axis 0–1000 s and cost axis 0.0–3.0 ¢.
- Synchronous Step Functions does not finish 3 of 10 Coder iterations (7/10 completed); VM, AC, DF, and FAME complete all 10 iterations (10/10).
- Each MLZero session uses a single coding sandbox: the orchestrator uploads problem description plus train/test datasets, invokes Perception to extract task structure, dataset schema, ML problem type, and libraries, initializing the MCTS root node.
- Each MCTS iteration selects/expands a node, invokes Semantic retrieval, passes context to Coder, generates a training script, executes it in the EMCP sandbox, then updates the node and backpropagates reward until the search budget is exhausted.
- MLZero invokes an external sandbox whose execution can exceed a single FaaS invocation window, which is why it is the driving workload for the timeout-safe async service invocation design in §4.
- The long-running cost gap is not one outlier iteration but the same pattern repeating across MCTS search, with always-active or synchronous runtimes retaining resources across the sandbox wait while async runtimes resume only after the sandbox returns.
- The AgentCore baseline keeps the session alive via background task (`app.add async task()` → `/ping` HealthyBusy, ACCEPTED + job identifier, `check status` poll every 30 s, in-memory dict + `threading.Lock`, `app.complete async task()` → Healthy), while FAME persists state through checkpointing and resumes only on callback so FaaS agent and orchestrator are not active during the EMCP wait.
---
## Figure 12: per-iteration median latency and cost
**Covers:** Figure 12, Tabular-2022 MLZero run

Figure caption (verbatim):

> Figure 12: Per-iteration median latency and cost for the Tabular-2022 MLZero run.
> Synchronous Step Functions does not finish 3 of 10 Coder iterations; the other platforms finish all 10 iterations.

Figure labels present in chunk:

| Element | Value in chunk |
|---|---|
| Y-axis (left) | Latency (s): 0, 200, 400, 600, 800, 1000 |
| Y-axis (right) | Cost (¢): 0.0, 1.5, 3.0 |
| Platforms | AC, VM, SFN, DF, FAME-OUS |
| Grouping | Always-on vs FaaS |
| Completion labels | 10/10 (completed platforms), 7/10 (synchronous Step Functions) |

Supporting text (verbatim):

> Fig. 12 shows the per-iteration behavior behind the aggregate Tabular-2022 result in Fig. 2b. Synchronous Step Functions fails on three Coder iterations because the Lambda invocation waits beyond the platform lifetime limit, while VM, AC, DF, and FAME complete all iterations.

## MLZero workflow (B.4)
**Covers:** B.4 MLZero Workflow

- Single coding sandbox per MLZero session; orchestrator uploads problem artifacts including problem description and train/test datasets, then invokes Perception.
- Perception scans problem description and dataset files to extract task structure, dataset schema, ML problem type, and suitable implementation libraries; this initializes the root node of the Monte Carlo Tree Search (MCTS).
- Per-iteration loop: orchestrator selects and expands a node, invokes Semantic agent to retrieve relevant documentation, passes resulting context to Coder agent; Coder generates training script and invokes EMCP sandbox to execute code; sandbox returns execution output and evaluation results used to update expanded node and backpropagate reward through MCTS tree; repeats until search budget exhausted.
- Long-sandbox rationale (verbatim):

> Unlike the short-running patterns, MLZero invokes an external sandbox whose execution can exceed a single FaaS invocation window. This is why MLZero is used as the driving workload for the timeout-safe async service invocation design in §4.

## Why the gap is systematic, not an outlier
**Covers:** B.4 aggregate vs per-iteration discussion

Verbatim:

> The completed iterations also show that the long-running cost gap is not caused by one outlier iteration; rather, the same pattern repeats across the MCTS search, with always-active or synchronous runtimes retaining resources across the sandbox wait while async runtimes resume only after the sandbox returns.

## AgentCore baseline implementation vs FAME (included in chunk)
**Covers:** C.2 AgentCore Implementation

- Orchestrator and agent roles deployed as distributed AgentCore runtimes; orchestrator invokes Coder via `invoke agent runtime`; Coder invokes sandbox executing generated training script; sandbox execution can last minutes to hours so session must stay alive.
- Idle-timeout avoidance: Coder places long-running sandbox call on background task via `app.add async task()`, causing `/ping` to report HealthyBusy; main path returns ACCEPTED with job identifier; caller polls `check status` action every 30 s; intermediate results stored in in-memory dictionary protected by `threading.Lock`; on finish `app.complete async task()` removes task and `/ping` returns to Healthy.
- Billing/behavior contrast (verbatim paraphrase preserved): this implementation keeps the AgentCore session and polling path active across the sandbox wait, while the external sandbox is billed separately; in contrast, FAME persists state through checkpointing and resumes only on callback, so the FaaS agent and orchestrator do not remain active during the EMCP wait.

## Other configuration context present in same chunk
**Covers:** Table 3; C.1, C.3–C.5; D header

Table 3: Short-running Workflow Experiment Configurations (as extracted):

| Param. | Values |
|---|---|
| Agentic Patterns | ReAct (RT), Reflexion (RX), LLM Compiler (LC) |
| Agentic Apps., # Tasks | Research Paper Summarization, 3× (RS); Log Analytics 3× (LA); TauBench (TB), 10×; LiveMCP-Bench (LM), 10× |
| Memory Configs. | E, N, C, M, MC |

Memory/cache definitions in chunk: E uses no prior memory, N uses client-visible history, C enables MCP cache reuse, M enables agent memory injection, and MC combines agent memory with MCP caching.

Also present but not the focus of this page: Log Analytics / Actor-memory / Tabular-2022 / DOB-Breed prompts, `@mcp.tool()` / `@fame.wrapper()` `fetch(url, max_length=5000)` wrapper, FaaS MCP optimizations (invocation caching via S3 + TTL + opt-in cacheability; S3-based file handling via URI passing; singleton vs consolidated MCP servers), and Appendix D header noting supporting short-running results for §6.2–§6.4.

**Covers:** Figure 12 + B.4 MLZero Workflow + C.2 AgentCore contrast; chunk also carries Table 3 / C.1 / C.3–C.5 / D header context
