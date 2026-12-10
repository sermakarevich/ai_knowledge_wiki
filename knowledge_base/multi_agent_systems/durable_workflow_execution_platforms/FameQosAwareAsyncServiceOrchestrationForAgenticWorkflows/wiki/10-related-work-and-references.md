> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Related Work Reference and Appendix: Cross-Turn Memory and Workflow Implementation
**In one sentence:** This chunk supplies reference [44] (Zou et al. 2014 on QoS-aware dynamic composition) plus FAME Appendix A–B detailing DynamoDB-backed cross-turn Agent Memory and the ReAct, Reflexion, and LLM Compiler serverless implementations with exact limits and fault handling.
## Key points
- Agent Memory (AM) is persisted outside the FaaS runtime in DynamoDB keyed by session id plus invocation id, each record storing an `expireAt` field and an optimized `messages` object.
- On the first invocation of a session FAME commits the Evaluator's accumulated state; on later invocations it retrieves prior AM, compresses or replaces large tool outputs with S3 handles, injects state into Planner or Actor, and after each run appends only the new Evaluator delta.
- Three ReAct memory modes are defined: Empty memory provides only the current User Request (UR), Client Memory (CM) adds prior user-visible requests/responses, and Agent Memory (AM) additionally injects internal tool calls, tool outputs, and S3 handles, combined with the actor-memory prompt to avoid missing context and redundant MCP calls.
- Fault handling uses at-least-once Lambda semantics with Step Functions workflow management, idempotent upserts keyed by session id:invocation id, exponential-backoff retries for transient FaaS faults, and bounded replanning with max iterations=3.
- Reflexion adds a two-tier model over ReAct AM: Short-Term Memory (STM) holds the Actor per-attempt trajectory and is cleared after Self-Reflection consumes it, while Long-Term Memory (LTM) holds a bounded sliding window of MAX REFLECTIONS=3 natural-language reflections injected into later Actor attempts; default AM retains optimized intra-session history, drops unnecessary system messages, replaces large payloads with S3 URIs, and enforces a 350 KB size cap before injection.
- ReAct is composed as a Step Functions workflow of Lambda role functions implemented as LangGraph subgraphs, with Planner and Evaluator each containing an LLM-call node, Actor iterating LLM reasoning plus MCP tool invocation until plan complete or loop limit 25, and Evaluator routing feedback to Planner for replanning.
- Reflexion adds an explicit Self-Reflection role producing verbal feedback stored as LTM and retried until success or bounded trial count, then Fail; LLM Compiler uses Planner numbered task list with dependencies (e.g. Task 3 -> Task 5), Task Fetching Unit dependency tracker, Step Functions Map with up to 10 parallel Executors, direct MCP attempt plus fallback LangGraph repair-agent retry, inner TFU -> ExecuteBatch -> TFU DAG-drain loop and outer Joiner -> Planner loop with up to 3 replans, plus concurrency limits, timeouts, and idempotent task identifiers.
---
## Reference [44]
Full citation as given:

> Guobing Zou, Qiang Lu, Yixin Chen, Ruoyun Huang, You Xu, and Yang Xiang. QoS-aware dynamic composition of web services using numerical temporal planning. IEEE Transactions on Services Computing, 2014.

**Covers:** references tail [44]
## Appendix A — Cross-Turn Agent Memory
FAME persists AM outside the FaaS runtime so later turns reuse internal execution state rather than only user-visible conversation history.

| Mechanism | Detail from chunk |
|---|---|
| Store | DynamoDB, keyed by session id (user session) and invocation id (workflow execution) |
| Record fields | `expireAt` field and optimized `messages` object |
| First invocation | Commit Evaluator's accumulated state to DynamoDB |
| Later invocations | Retrieve prior AM, compress/replace large tool outputs with S3 handles, inject into Planner or Actor before normal execution |
| After each run | Append only new delta produced by Evaluator as next memory state |
| Execution semantics | At-least-once Lambda; Step Functions provide workflow-level execution management; AM persistence inside Lambdas using idempotent upserts keyed by session id:invocation id |
| Retries | Transient FaaS faults retried with exponential backoff; agentic failures by bounded replanning, max iterations=3 |

Figure 10: "Architecture of FAME for ReAct Workflow with short tool-call MCP services orchestated by AWS Step Functions" — shows Planner/Agent Wrapper, Restore Memory True/False, LangGraph Agent Logic (Initialize, List tools), Actor -> Tool call -> MCP Wrapper -> Cache Manager (Cache Check, Cache Miss/Hit), MCP Server, S3 Bucket/cache write, AWS Step Functions Orchestrator, DynamoDB Durable Agent Memory, Evaluator, Persist Accumulated Agent Memory (session_id/invoc_id prompt/response/feedback messages with `"mem":True`).

Figure 11: "Client Memory (CM) and Agent Memory (AM) injection into a ReAct workflow, together with the current User Request (UR)" — Empty Memory vs Client Native Memory vs Agent Memory across Request 1 / Plan1 / Act1 / Eval1 / Response 1 / Request 2 / Plan2 / Act2 / Eval2, with CM1/CM2, AM1/AM2, UR1/UR2/UR3, and P/A/E rows.

**Covers:** Appendix A, Figures 10–11, pp. 28–29
## A.1 Memory in Reflexion
Reflexion extends cumulative intra-session AM with two tiers:

- Short-Term Memory (STM): stores Actor's per-attempt trajectory including LLM reasoning, tool calls, and tool outputs as current trajectory; Evaluator scores output from it; Self-Reflection role diagnoses failures from it; cleared between retries after Self-Reflection consumes it.
- Long-Term Memory (LTM): stores bounded sliding window of natural-language reflections, e.g. MAX REFLECTIONS=3, summarizing prior failure modes and injected into Actor prompt on subsequent attempts.

Verbatim example from chunk:

> `[REFLECTIONS FROM PREVIOUS ATTEMPTS]: 1. The agent hallucinated a value... 2. Premature termination...`

Shared substrate: "ReAct, Reflexion, and LLM Compiler share the same external memory substrate, while Reflexion adds trajectory and reflection state to improve retry behavior." Default FAME AM retains optimized intra-session history, drops unnecessary system messages, replaces large tool payloads with S3 URIs, enforces 350 KB size cap before injection.

**Covers:** Appendix §A.1
## Appendix B — Agentic Pattern Implementation details
### B.1 ReAct Workflow (RT)
- Step Functions workflow; agent roles are AWS Lambda functions; workflow state passed as messages; persistent AM handled per Appendix §A.
- Each role is a small LangGraph subgraph with its own prompt, resource configuration, and state interface.
- Planner receives user request, injected memory, and MCP tool descriptions, produces plan for Actor; Planner and Evaluator each contain an LLM-call node.
- Actor graph contains LLM-call node and tool-call node connected by conditional edges; iterates LLM reasoning and MCP tool invocation until plan complete or loop limit reached; loop limit 25.
- Evaluator validates Actor output and either returns final response or routes feedback to Planner for replanning.

**Covers:** Appendix §B.1
### B.2 Reflexion Workflow (RX)
- Extends ReAct with explicit Self-Reflection role; Actor first executes full ReAct-style inner loop; Evaluator checks output against user request.
- If valid, return response; if invalid, Self-Reflection analyzes execution trajectory and Evaluator feedback, "such as wrong tool use, hallucinated output, or premature termination."
- Self-Reflection produces verbal feedback stored as long-term reflection memory and injected into subsequent Actor attempts; retry loop continues until success or bounded trial count exhausted, then Fail state terminates workflow; memory structure per Appendix §A.1.

**Covers:** Appendix §B.2
### B.3 LLM Compiler Workflow (LM)
- Roles: Planner, Executor, Joiner, plus Task Fetching Unit (TFU) support function.
- Planner produces numbered task list with explicit data dependencies, "such as Task 3 -> Task 5"; TFU parses plan, maintains dependency tracker, emits next ready batch once predecessors complete.
- Ready batches executed via Step Functions Map state with up to 10 parallel Executors; each Executor first attempts planned MCP call directly; on failure or argument-signature mismatch falls back to minimal LangGraph repair agent revising parameters and retrying.
- Two nested loops: inner TFU -> ExecuteBatch -> TFU drains task DAG across dependency levels; outer Joiner -> Planner allows limited global replanning when Joiner finds compiled graph did not yield valid final answer; up to 3 replans.
- Per-batch concurrency limits, task timeouts, and idempotent task identifiers keep execution compatible with serverless constraints.

**Covers:** Appendix §B.3, pp. 30–31
**Covers:** chunk 10-44-guobing-zou-qiang-lu-yixin (ref [44] + Appendix A–B.3, Figures 10–11)
