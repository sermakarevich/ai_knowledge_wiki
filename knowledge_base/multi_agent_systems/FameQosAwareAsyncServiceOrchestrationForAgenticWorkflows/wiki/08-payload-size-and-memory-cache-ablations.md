[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Checkpoint Cost Breakdown and Async Savings (Fig. 9, Discussion, Related Work)
**In one sentence:** FAME lowers long-running MLZero cost by checkpointing only at suspension points on S3, beating DF on operation and storage cost and beating synchronous/step-function orchestration on billed wait time, with evaluation scoped to service-execution behavior rather than agent quality.
## Key points
- On Tabular-2022, FAME Coder-agent infrastructure cost is 0.083¢ vs DF 0.30¢ (3.64× cheaper) with 52.3 s vs 136.7 s latency; on Dog-Breed it is 0.022¢ vs 0.094¢ (4.24× cheaper) with 12.5 s vs 43.3 s latency.
- FAME checkpoints only at the 40 async call nodes in Tabular-2022 while DF checkpoints after every node/step plus an additional 60 steps, avoiding log-based replay for the full durable execution.
- At the orchestrator level on Tabular-2022, FAME costs 0.042¢ vs 0.11¢ for DF (2.67×) and 0.32¢ for Step Functions (7.25×); on Dog-Breed 0.014¢ vs 0.039¢ (2.79×) and 0.11¢ (8.23×), with comparable async latencies so the benefit is cost.
- For the Agent–Tool bridge on Tabular-2022, FAME S3 Put/List/Get operations cost 0.044¢ vs 0.103¢ for DF callbacks alone, about 3.7× lower after DF step overhead; Dog-Breed is about 3.8× lower.
- Despite storing larger objects, FAME storage is 95.2× cheaper (Tabular-2022) and 175× cheaper (Dog-Breed) at the Coder level; agent–tool storage is 95.2× cheaper despite 3.4× larger size and orchestrator checkpoint 142.1× cheaper despite 2.28× larger size because S3 storage is 324× cheaper than DF.
- Synchronous Step Functions fails when Coder Lambda waits beyond FaaS lifetime (3 of 10 Coder iterations for Tabular-2022, 2 of 3 for Dog-Breed), while AC completes but bills idle waits (e.g., Tabular-2022 Coder 168 s useful over 6,810 s billed; orchestrator 11.2 s useful over 7,279 s billed).
- Timeout-safe execution requires async at both bridges since suspending only the Coder still leaves the orchestrator billable; FAME cost scales with checkpoint, callback and resume operations rather than external tool wait-time, but does not cover lost callbacks, storage outages, checkpoint corruption, or adversarial MCP outputs.
---
## Figure 9: MLZero checkpoint operation and storage breakdown
**Covers:** Figure 9 caption and garbled Data Size (KB) / Cost (¢) / Op Count axes for (a) Tabular-2022 and (b) Dog-Breed

| Item | Exact text/numbers from chunk |
|---|---|
| Caption | "Figure 9: MLZero checkpoint operation and storage breakdown for DF and FAME." |
| Claim | "FAME reduces operation cost through selective checkpointing and reduces storage cost despite storing larger checkpoint objects." |
| Axes (garbled OCR) | "Data Size (KB) Data Size (KB)", "Cost (¢)", "Op Count", "DF FAME Ops Ops", "DF FAME Data Data", "(a) Tabular-2022", "(b) Dog-Breed" |

## Async service invocation reduces Coder-agent cost
**Covers:** Coder cost/latency paragraph plus sync-failure and AC billed-window context

- Synchronous Step Functions "times out when the Coder Lambda waits beyond the FaaS lifetime, failing on 3 of 10 Coder iterations for Tabular-2022 (Fig. 8a) and 2 of 3 iterations for Dog-Breed (Fig. 8b)."
- "Appendix Fig. 12 shows the per-iteration Tabular-2022 behavior."
- "AC completes the runs, but its billed cost is dominated by the long active-task window: for Tabular-2022, the Coder performs 168 s of useful compute over 6,810 s of billed session activity, and the orchestrator performs 11.2 s of useful compute over 7,279 s of billed session activity."
- Tabular-2022: "FAME costs 0.083¢ compared to DF's 0.30¢, making FAME 3.64× cheaper; its runtime latency is also lower at 52.3 s compared to 136.7 s for DF (Fig. 8a)."
- Dog-Breed: "FAME costs 0.022¢ compared to DF's 0.094¢, making FAME 4.24× cheaper, with 12.5 s latency compared to 43.3 s for DF (Fig. 8b)."
- Mechanism: "This gain comes from checkpointing only at suspension points rather than using log-based replay for the full durable execution."
- Mechanism detail: "in Tabular-2022, FAME checkpoints only at the 40 async call nodes while DF checkpoints after every node/step resulting in an additional 60 steps."

## Async orchestration reduces orchestrator cost
**Covers:** Orchestrator cost/latency paragraph

| Workload | FAME | DF | Step Functions | Ratios |
|---|---|---|---|---|
| Tabular-2022 | 0.042¢ | 0.11¢ | 0.32¢ | 2.67× and 7.25× lower (Fig. 8a) |
| Dog-Breed | 0.014¢ | 0.039¢ | 0.11¢ | 2.79× and 8.23× lower (Fig. 8b) |

> "The corresponding runtime latencies are comparable across async orchestrators, which indicates that the main benefit is on cost rather than latency alone."

## Checkpoint operation cost explains the difference from DF
**Covers:** Fig. 9 decomposition and storage-cost paragraph

- "For the Agent–Tool bridge on Tabular-2022, FAME's S3 Put/List/Get operation set costs 0.044¢, compared to 0.103¢ for DF callbacks alone; after adding DF step overhead, FAME's operation cost is about 3.7× lower (Fig. 9a)."
- "For Dog-Breed, the same trend holds, with FAME operation cost about 3.8× lower than DF after step overhead (Fig. 9b)."
- "Although FAME stores larger checkpoint objects, S3 storage is cheaper in this regime, yielding 95.2× lower storage cost for Tabular-2022 and 175× lower storage cost for Dog-Breed at the Coder level."
- "Appendix §E gives the Tabular-2022 operation and storage breakdown."
- "The agent–tool checkpoint storage costs are 95.2× cheaper for FAME than DF despite being larger in size by 3.4×."
- "The orchestrator checkpoint is similarly 142.1× cheaper on storage costs than DF despite 2.28× larger size."
- "These gains are a direct consequence of FAME leveraging S3, whose storage costs are 324× cheaper than DF."

## Summary: cost scales with operations, not wait-time
**Covers:** Summary paragraph (long-running EMCP workflows)

> "For long-running EMCP workflows, timeout-safe execution requires async handling at both bridges. Suspending only the Coder avoids the agent-side wait, but the orchestrator still remains billable unless the orchestrator–agent bridge also suspends."
> "FAME applies selective checkpointing at both levels, so its cost scales with checkpoint, callback and resume operations rather than with the external tool wait-time."

## Discussion (§6.6)
**Covers:** §6.6 evaluation scope and limits

- "Our evaluation focuses on service execution behavior rather than agent-quality benchmarking."
- Fixed across configurations: "prompts, tools, model settings, decoding parameters and task inputs"; reported: "latency, tokens, infrastructure cost, checkpoint cost, billed duration and DNF outcomes."
- "This isolates service runtime, memory, MCP service I/O and checkpointing effects, but does not claim that FAME improves the semantic quality of the underlying LLM agent."
- Scope: "AWS ap-south-1, 26 short-running service tasks over 10 MCP servers, and two long-running MLZero workloads from MLE-Bench."
- Trend statement: "Absolute costs depend on provider pricing and implementation choices, but the main trends follow from service runtime semantics: VM and managed runtimes bill idle and background task waits, synchronous FaaS can hit function lifetime limits, and async FaaS shifts cost to checkpoint, callback and resume operations."
- Limit: "FAME provides timeout-safe async service invocation, not exhaustive fault tolerance: callbacks are keyed to suspended executions for idempotent resume, but recovery from lost callbacks, storage outages, checkpoint corruption and adversarial MCP outputs remains future work."

## Related Work (§7–§7.0.3, partial §7.0.4 heading)
**Covers:** §7 through §7.0.4 heading as present in chunk

- Agentic workflows on FaaS (§7.0.1): "Prior works examine QoS-aware service composition, service placement, and FaaS function delivery for conventional service workloads [44, 17, 40]. But few explore agentic workflow service orchestration on FaaS runtimes."
- "AgentX [36] proposes using Step Functions to orchestrate agents, but its design focuses on basic serverless control flow and does not evaluate realistic MCP-enabled workflows, cross-turn memory, FaaS MCP optimizations, or long-running external tools."
- "In contrast, FAME implements and evaluates ReAct, Reflexion, LLM Compiler and MLZero on FaaS, separates agent roles from the MCP tool plane, and quantifies latency, token, cost, timeout and checkpoint behavior across short-tool and long-tool workloads."
- Serverless/event-driven systems "provide elasticity and fine-grained billing, but the agentic setting introduces two additional requirements: LLM-driven workflows must preserve conversational and execution state across turns, and tool calls can produce large prompt payloads or block for long durations."
- FAME response: "combining cross-turn agent memory, S3 handle passing, MCP tool-output caching, and callback-based suspend/resume."
- Agentic frameworks and memory (§7.0.2): "LangGraph [21], AutoGen [38] and related graph-based approaches [12, 29] provide abstractions for composing LLM calls, tools and control-flow edges" but "do not by themselves determine an efficient cloud runtime."
- "FAME takes the latter path and adds the missing deployment mechanisms: per-role FaaS orchestration, durable cross-turn state, MCP I/O reduction and async bridges for long-running tools."
- Memory framing: "FAME instead treats memory as a systems primitive. It distinguishes client-visible history from internal agent memory, persists execution state outside the FaaS runtime, injects only the state needed by subsequent roles, and replaces large tool outputs with S3 handles."
- MCP protocols and tool-plane optimization (§7.0.3): "MCP standardizes how agents discover and invoke tools [31]"; benchmarks/directories "focus on tool-use capability, task coverage, and benchmark construction [30, 26, 37]" and are "complementary to FAME."
- "For short-running tools, FAME wraps MCP servers as FaaS endpoints and applies S3 handle passing, caching and singleton/consolidated deployments."
- "For long-running or resource-heavy tools, FAME does not force tool execution into FaaS; instead, it treats the MCP service as external and optimizes the agent-side and orchestrator-side async bridges."
- Chunk ends at heading "7.0.4 Long-running agentic and scientific workflows" with no body in this chunk.
