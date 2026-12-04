[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Long-running EMCP Async Execution and Checkpointing
**In one sentence:** Long-running agentic tools run for minutes to hours and prior tool/MCP work ignores runtime/orchestrator behavior during those waits, so FAME adds timeout-safe async suspend/resume with selective LangGraph checkpointing at both bridges, proving cheaper than Durable Functions and timeout-free versus Step Functions on two MLE-Bench MLZero workloads.
## Key points
- Long-running agentic workflows increasingly appear in scientific, machine-learning, and compute-bound settings where external tools execute for minutes to hours.
- Tool collections and MCP wrappers expose sandboxes, HPC systems, simulations, and scientific data tools to LLM agents, but focus on tool availability and domain capability without evaluating agent runtime and orchestrator behavior during long tool execution.
- FAME targets this execution-fabric gap: the long-running tool stays external, while the agent and orchestrator are FaaS components that must avoid timeouts and idle billing.
- FAME checkpoints selected LangGraph state, suspends FaaS execution during external tool waits, and resumes from callbacks across both the agent-tool and orchestrator-agent bridges.
- Compared with alternatives, Durable Functions uses durable operations and replay while Step Functions supports callback-based orchestration at the workflow level; FAME differs by applying selective LangGraph checkpointing at both bridges to reduce durable-operation and replay overhead.
- On two MLE-Bench MLZero workloads, FAME avoids synchronous Step Functions timeouts and is 3.64–4.24× cheaper than Durable Functions at the agent level and 2.67–8.23× cheaper at the orchestrator level.
- Across 26 short-tool tasks over 10 MCP servers (reported in Conclusions), FAME reduces latency by up to 17×, input tokens by up to 88%, and total cost by up to 66%, via modular serverless roles, agent-memory state externalization, and S3 handle passing plus tool-output caching.
---
## Long-running workflows and the execution-fabric gap
**Covers:** long-running EMCP path: suspend/resume, checkpointing, timeout-safety

Tool collections and MCP wrappers expose external services such as sandboxes, HPC systems, simulations, and scientific data tools to LLM agents. These works primarily focus on tool availability and domain capability and do not evaluate how the agent runtime and orchestrator behave while tools execute for minutes to hours.

> "FAME focuses on this execution-fabric gap."

The long-running tool itself remains external, but the agent and orchestrator are FaaS components that must avoid timeouts and idle billing.

## Async models and FAME's selective checkpointing

| System | Async mechanism stated in chunk |
|---|---|
| Durable Functions | Durable operations and replay |
| Step Functions | Callback-based orchestration at the workflow level |
| FAME | Selective LangGraph checkpointing at both the agent-tool and orchestrator-agent bridges |

FAME's stated difference is applying selective LangGraph checkpointing at both bridges, which reduces durable operation and replay overhead while preserving timeout-safe suspend/resume for External MCP workflows.

> "For long-running External MCP workflows, FAME provides timeout-safe async execution across both the agent-tool and orchestrator-agent bridges."

Mechanism as stated: it checkpoints selected LangGraph state, suspends FaaS execution during external tool waits, and resumes from callbacks.

## Reported long-running results and future work

On two MLE-Bench MLZero workloads, FAME avoids synchronous Step Functions timeouts and is 3.64–4.24× cheaper than Durable Functions at the agent level and 2.67–8.23× cheaper at the orchestrator level.

Future work stated in the chunk: adaptive placement and consolidation for FaaS MCP tools, memory summarization with provenance and TTL policies, and broader evaluation on write-heavy MCP tools, long-running scientific services, and multi-cloud FaaS deployments.
