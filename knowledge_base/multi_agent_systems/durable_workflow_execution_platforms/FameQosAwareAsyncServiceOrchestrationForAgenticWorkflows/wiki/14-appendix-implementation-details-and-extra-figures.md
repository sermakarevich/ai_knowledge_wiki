[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: Implementation Details and Extra Figures
**In one sentence:** This appendix chunk supplies Figure 18 on MCP caching/consolidation benefits for ReAct research-paper summarization and Table 5 comparing FAME against three AWS service-runtime baselines on orchestration, state, billing, and timeout behavior.
## Key points
- Figure 18 reports benefits of MCP optimizations for ReAct on Research Paper Summarization (P1), split into (a) MCP Caching (Latency and Cache Hits) and (b) MCP Consolidation (Cold-start and sustained latency).
- Table 5 compares four service runtimes: FAME (proposed QoS-aware FaaS middleware for MCP-enabled agentic workflows), AWS Bedrock AgentCore (managed agent runtime baseline), AWS Lambda Durable Functions (durable async FaaS baseline), and AWS Lambda Step Functions (synchronous FaaS orchestration baseline).
- FAME uses FaaS agent roles with callback-driven async orchestration for long EMCP waits, with dispatch, checkpoint, suspend, callback, restore, and resume across agent–tool and orchestrator–agent bridges.
- FAME persists cross-turn agent memory in DynamoDB and within-turn LangGraph checkpoints in S3, and resumes via EMCP callback to agent FunctionUrl plus agent callback to orchestrator restored by TaskId/ThreadId and NextNode.
- During long EMCP waits FAME's agent and orchestrator are inactive with cost shifted to checkpoint/callback/restore/resume, and it is timeout-safe through callback-based resume with selective checkpointing to reduce S3 Put/List/Get cost.
- Bedrock AgentCore uses a managed distributed runtime with long-running sessions plus background task and polling, cross-turn short-term memory, caller-poll resume, and an 8-hour runtime-lifetime timeout bound.
- Durable Functions uses checkpoint-and-replay durable execution with async operations/callbacks/replay, durable-managed state, timeout-safe async execution, and cost from durable operations, data-written, storage, and replay.
---
## Figure 18: MCP optimization benefits
**Covers:** Figure 18, ReAct on Research Paper Summarization (P1)

Verbatim caption in chunk:

> Figure 18: Benefits of MCP optimizations for ReAct on Research Paper Summarization (P1).

Subpanels in chunk:

- (a) MCP Caching (Latency and Cache Hits)
- (b) MCP Consolidation (Cold-start and sustained latency)

Axis/label fragments preserved in chunk (order garbled, values not reliably parseable): `Avg. Time (Seconds)`, `Avg. Cache Hits`, `Request Timeline`, `N` / `C`, `Consolidated`, `Singular`, and tick fragments `10`, `200`, `100`, `0`, `5`, `2`, `1`, `0`, `30`, `20`, `10`, `40`, `50`, `60`. No complete latency or cache-hit numbers can be quoted from this chunk alone.

## Table 5: Comparison of service runtimes used
**Covers:** Table 5 (p. 40–41 in source pagination)

Verbatim table title in chunk:

> Table 5: Comparison of service runtimes used.

| Aspect | FAME (our work) | AWS Bedrock AgentCore (AC) | AWS Lambda Durable Functions | AWS Lambda Step Functions |
|---|---|---|---|---|
| Role in evaluation | Proposed QoS-aware FaaS middleware for MCP-enabled agentic workflows. | Managed agent runtime baseline. | Durable async FaaS baseline. | Synchronous FaaS orchestration baseline. |
| Orchestration model | FaaS agent roles with callback-driven async orchestration for long EMCP waits. | Managed distributed agent runtime. | Durable workflow runtime with checkpoint and replay. | Step Functions orchestrates Lambda roles synchronously. |
| Long-running EMCP handling | Dispatch, checkpoint, suspend, callback, restore, and resume across agent–tool and orchestrator–agent bridges. | Long-running agent session with background task and polling in evaluated baseline. | Async execution through durable operations, callbacks, and replay. | Coder Lambda waits synchronously for EMCP completion. |
| State persistence | Cross-turn AM in DynamoDB; within-turn LangGraph checkpoints in S3. | Cross-turn AgentCore short term memory. | Durable execution state managed by Durable Functions (DF). | Step Functions state plus Lambda-local execution state. |
| Resume mechanism | EMCP callback to agent FunctionUrl; agent callback to orchestrator; restore by TaskId/ThreadId and NextNode. | Caller polls job status in the evaluated implementation. | Durable callback and replay mechanism. | No within-Lambda resume for long EMCP waits. |
| Billing behavior during long waits | FaaS agent and orchestrator are inactive during EMCP wait; cost shifts to checkpoint, callback, restore, and resume. | Pure I/O wait does not bill idle CPU, but active background work, polling, retained session memory cost remain relevant. | Avoids synchronous timeout, but durable steps, callbacks, data-written cost, and replay accumulate. | Lambda remains active while waiting and can hit the function lifetime limit. |
| Timeout behavior | Timeout-safe for EMCP waits through callback-based resume. | Times out when the Coder/Orchestrator background tasks extend beyond the runtime lifetime (8 hrs). | Timeout-safe through durable async execution. | Times out when the Coder Lambda waits beyond the FaaS lifetime. |
| Main long-running cost drivers | S3 Put/List/Get, callback, restore, and continuation; fewer checkpoints through selective checkpointing. | Runtime/session resource use, background work or polling, retained memory. | Durable operations (invoke, callback, step), data-written, storage, and replay. | Lambda billed duration until timeout or completion. |
| Main advantage | Lowest measured async infrastructure cost; avoids replay and idle FaaS wait. | Managed production runtime for agent deployment. | Native durable async semantics. | Simple orchestration for short-running FaaS workflows. |
| Main limitation | Requires FAME wrappers, checkpoint store, callbacks, and explicit async classification for EMCP services. | Cost and session behavior depend on workload and implementation pattern. | Higher durable-operation and replay overhead in evaluated workloads. | Not suitable for long-running external tool calls. |

**Covers:** appendix tail: Figure 18 and Table 5 implementation/baseline details
