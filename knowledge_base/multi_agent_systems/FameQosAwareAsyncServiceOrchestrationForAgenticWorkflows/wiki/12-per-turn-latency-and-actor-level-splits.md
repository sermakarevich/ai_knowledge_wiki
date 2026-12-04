> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Per-Turn Latency and Actor-Level Splits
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
---
## ReAct detailed per-turn analysis: RS/P3 and LA/F3
**Covers:** Fig. 13, Section D.1

| Figure | Workloads | Configurations | Observation |
|---|---|---|---|
| Fig. 13(a) Research Summary (RS/P3) | Query1, Query2, Query3; E, N, C, MMC | Avg. Time (seconds) and Avg. MCP Tool Calls per turn | Third-input trends match main-text ReAct results in Fig. 5 |
| Fig. 13(b) Log Analytics (LA/F3) | Query1, Query2, Query3; E, N, C, MMC | Avg. Time (seconds) and Avg. MCP Tool Calls per turn | Third-input trends match main-text ReAct results in Fig. 5 |

> "Fig. 13 complements the main-text ReAct latency results by showing the third RS and LA inputs."
> "As in Fig. 5, configurations with agent memory and MCP I/O optimizations reduce later-turn latency by avoiding repeated tool calls and repeated prompt insertion of large artifacts."

## Reflexion and LLM Compiler results
**Covers:** Section D.2, Fig. 14(a)–14(d)

| Pattern | Workload | Result |
|---|---|---|
| Reflexion RS/P1 | Fig. 14(a); configs E, N, C, M, MC across Query1–Query3 | Optimized configurations achieve up to 17× lower latency |
| Reflexion LA/F1 | Fig. 14(b) | Smaller but consistent reductions |
| LLM Compiler RS/P1 | Fig. 14(c); Planner (light), TFU + Executors (medium), Joiner (dark), MCP tool calls | Modest latency gains because workflow is mostly linear across turns |
| LLM Compiler LA/F1 | Fig. 14(d) | Plan-quality issues cause executor failures and replans, increasing latency for optimized configurations relative to N |

> "With Reflexion, failed turns become targeted retries guided by persisted trajectories and reflections in DynamoDB."
> "The reasons mirror ReAct: memory reduces repeated work across turns, and S3 handles and caching reduce large prompt payloads."
> "LLM Compiler exposes workflow-level parallelism, but the benefit depends on the structure and quality of the generated task DAG."
> "These failures arise from the LLM Compiler planning pattern rather than from the FAME deployment mechanism."

Figure 14 splits per-turn latency by role: Reflexion shows Evaluator (Light), Actor (Medium), Self-Reflection (Dark) plus MCP Tool Calls; LLM Compiler shows Planner (light), TFU + Executors (medium), Joiner (dark) plus MCP tool calls.

## Token and cost (RS, LA)
**Covers:** Section D.3, Fig. 15(a)–15(d) as present in chunk

- Reflexion follows the same token and cost trends as ReAct.
- On RS/P1, optimized configurations reduce input tokens by up to ≈ 84% relative to N, with corresponding cost reductions (Fig. 15a).
- LA/F1 shows the same qualitative trend, with lower token use and lower cost under memory and MCP I/O optimizations (Fig. 15b).
- For LLM Compiler on RS/P1, M reduces token use by ≈ 74% and cost by 3.16×, while C/MC reduce token use by ≈ 66–67% with 2.4–2.7× cost reductions (Fig. 15c).
- On LA/F1, the plan-quality failures discussed above increase token use and weaken cost gains (Fig. 15d).

## Benchmarks and AgentCore comparison
**Covers:** Sections D.4–D.5, Fig. 16–17 as described in chunk

- Fig. 16 extends benchmark evaluation to Reflexion: latency follows the same pattern as main-text ReAct benchmark results.
- Payload-heavy LiveMCPBench tasks benefit more from MC, while TauBench shows smaller and task-dependent changes because its tool outputs are compact.
- Fig. 17 compares FAME and AgentCore under MC: "Latency is comparable across inputs, while FAME has lower total cost in this deployment."
- "The difference reflects the use of FaaS-based role execution and MCP I/O optimizations in FAME, compared with the managed-runtime deployment used for AgentCore."

## MCP deployment strategies (partial in chunk)
**Covers:** Section D.6 opening as present in chunk

- Compares singleton deployments, with one Lambda per MCP server or tool, against consolidated deployments that fuse frequently co-invoked tools.
- The experiment replays each application's tool-call trace at 1 RPS for 120 s.
- Stated purpose in chunk: "Consolidation amortizes cold starts" — remainder cut off in this chunk.

**Covers:** per-turn/actor-level latency splits and MCP invocation breakdowns
