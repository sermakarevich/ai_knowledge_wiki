---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: FAME: QoS-aware Async Service Orchestration for Agentic Workflows

### Q1. What is FAME, and what four mechanisms does it use to optimize MCP-enabled agentic workflows?
> [!tip]- Answer
> FAME is a FaaS-based service-oriented middleware that runs agentic patterns as modular serverless roles. It uses composite FaaS agent roles, agent memory injection for state persistence, S3 handle passing plus tool-output caching for MCP overhead reduction, and checkpoint-suspend-resume with callbacks for long-running external tools. See [[wiki/01-fame-qos-aware-async-service-orchestration|FAME: QoS-aware Async Service Orchestration for Agentic Workflows]].

### Q2. Why do bursty short-running workflows favor FaaS, and why do long-running MLZero sandbox waits break synchronous execution?
> [!tip]- Answer
> FaaS scales with bursts of 8–48 requests/s and stops billing during idle periods, cutting platform cost 8–12× vs VMs and 43–106× vs AgentCore with comparable latency. Long-running MLZero Coder sandbox waits last minutes to hours, so VM/AC retain billable resources at 35–81× higher cost while synchronous Step Functions blocks inside Lambda and times out on 3 of 10 iterations at the 900 s limit. See [[wiki/02-background-agentic-workflows-and-service-tradeoffs|Background: Agentic Workflows and Service Trade-offs]].

### Q3. How does FAME decompose agentic patterns into FaaS roles, and what three forms of state does it separate?
> [!tip]- Answer
> The orchestrator is itself a FaaS function invoking role-specific Lambda functions (e.g., ReAct Planner/Actor/Evaluator, MLZero Perception/Semantic/Coder), waiting synchronously for short roles and using the async path for long ones. It separates Client Memory (user-visible history), Agent Memory (LLM messages, MCP inputs/outputs, tool handles, role decisions persisted in DynamoDB), and an actor memory prompt telling the Actor when to reuse prior outputs. See [[wiki/03-fame-architecture-and-role-decomposed-orchestration|FAME Architecture and Role-Decomposed Orchestration]].

### Q4. How do the agent–tool and orchestrator–agent async bridges work, and what makes checkpointing selective?
> [!tip]- Answer
> The agent dispatches the EMCP call, checkpoints LangGraph state to S3 keyed by TaskId/ThreadId, and suspends; the EMCP callback to the agent FunctionUrl restores state from the stored NextNode, and the same pattern applies between orchestrator and long-running Coder. Checkpointing is selective via a checkpoint-required flag set only by nodes that can dispatch long-running services, decided from the MCP service profile by the workflow designer rather than at runtime. See [[wiki/04-mcp-service-automation-caching-and-emcp-bridges|MCP Service Automation, Caching, and EMCP Async Bridges]].

### Q5. What workloads, baselines, memory configurations, and controls define the FAME evaluation setup?
> [!tip]- Answer
> Short-running ReAct/Reflexion/LLM Compiler run over RS, LA, TauBench, and LiveMCPBench (26 tasks, 10 MCP services) on Step Functions plus Lambda with GPT-4o-mini, versus VM and AgentCore baselines across E/N/C/M/MC memory-cache configs. Long-running MLZero runs Tabular-2022 (10 MCTS iterations) and Dog-Breed (3 iterations) via the callback-driven async orchestrator with Deepseek-V4-pro, versus VM, AgentCore, synchronous Step Functions, and Durable Functions. See [[wiki/05-service-workloads-and-experimental-setup|Service Workloads and Experimental Setup]].

### Q6. How does stateful service context change multi-turn ReAct completion and per-turn latency?
> [!tip]- Answer
> Without persisted context, baseline E DNFs on later turns for RS/P1, RS/P2, LA/F1, and LA/F2, while N completes more often but repeats work for lack of internal traces and S3 handles. M and MC reuse prior execution state, cutting RS/P1 Q1 from about 100 s (E) and 75 s (N) to about 25 s, and LA/F2 Q3 from about 190 s (N) to about 40–55 s. See [[wiki/06-short-running-evaluation-latency-and-tool-calls|Short-Running Evaluation — Latency and Tool Calls]].

### Q7. Why is MCP payload reduction the dominant cost lever, and when does caching actually help?
> [!tip]- Answer
> Input tokens dominate output tokens and LLM cost is 61–94% of total cost, so cutting RS/P1 session input tokens by about 85% (33,277 under N to 4,536–6,013 under M/C/MC) lowers total cost up to 5.2× on P1 and 9.3× on P3. Caching helps only with deterministic reuse: RS shows 6/22 hits under C but 0/16 under MC because agent memory prevents the repeated calls, while TauBench and LiveMCPBench show zero hits. See [[wiki/07-mcp-payload-reduction-tokens-and-cost|MCP Payload Reduction: Tokens and Cost]].

### Q8. How does FAME beat Durable Functions on checkpoint cost, and what limits does the discussion admit?
> [!tip]- Answer
> FAME checkpoints only at the 40 async call nodes in Tabular-2022 versus DF checkpointing every node plus 60 extra steps, giving 3.64× cheaper Coder cost (0.083¢ vs 0.30¢) and 95.2–175× cheaper storage despite 3.4× larger objects because S3 storage is 324× cheaper. The evaluation isolates service-execution behavior rather than agent quality, and FAME does not cover lost callbacks, storage outages, checkpoint corruption, or adversarial MCP outputs. See [[wiki/08-payload-size-and-memory-cache-ablations|Checkpoint Cost Breakdown and Async Savings]].

### Q9. What execution-fabric gap does FAME target for long-running EMCP workflows, and what are the headline long-running results?
> [!tip]- Answer
> Prior tool/MCP work exposes sandboxes, HPC, and simulations but ignores agent-runtime and orchestrator behavior during minutes-to-hours waits, so FAME keeps the tool external and adds timeout-safe suspend/resume with selective LangGraph checkpointing at both bridges. On two MLE-Bench MLZero workloads it avoids synchronous Step Functions timeouts and is 3.64–4.24× cheaper than DF at the agent level and 2.67–8.23× cheaper at the orchestrator level. See [[wiki/09-long-running-emcp-async-execution-and-checkpointing|Long-running EMCP Async Execution and Checkpointing]].

### Q10. How is cross-turn Agent Memory stored and injected, and how do ReAct, Reflexion, and LLM Compiler implementations differ?
> [!tip]- Answer
> Agent Memory persists in DynamoDB keyed by session id plus invocation id with an expireAt field, committing the Evaluator delta on the first turn and on later turns retrieving, S3-handle-compressing, and injecting it into Planner or Actor with idempotent upserts and bounded replanning (max 3). Reflexion adds STM per-attempt trajectories plus an LTM sliding window of MAX REFLECTIONS=3, while LLM Compiler uses a Planner task DAG with TFU dependency tracking, up to 10 parallel Executors, and up to 3 Joiner-to-Planner replans. See [[wiki/10-related-work-and-references|Related Work Reference and Appendix]].

### Q11. What does per-iteration Tabular-2022 evidence show about Step Functions failures versus the systematic cost gap?
> [!tip]- Answer
> Synchronous Step Functions finishes only 7 of 10 Coder iterations while VM, AC, DF, and FAME finish 10/10, because the Coder Lambda waits beyond the platform lifetime limit. The gap repeats across MCTS select-expand-semantic-code-execute-backpropagate iterations rather than coming from one outlier, since always-on runtimes retain resources across the sandbox wait while async runtimes resume only on callback. See [[wiki/11-long-running-cost-latency-and-dnf-results|Long-Running Cost, Latency, and DNF Results]].

### Q12. How do Reflexion and LLM Compiler per-turn latencies differ under FAME optimizations, and how does FAME compare to AgentCore?
> [!tip]- Answer
> Reflexion turns failures into targeted retries guided by persisted trajectories and reflections, reaching up to 17× lower latency on RS/P1 with smaller consistent gains on LA/F1. LLM Compiler gains are modest on RS/P1 because the workflow is mostly linear, and on LA/F1 plan-quality errors cause executor failures and replans that raise latency above N. Under MC, FAME latency is comparable to AgentCore with lower total cost from FaaS roles and MCP I/O reduction. See [[wiki/12-per-turn-latency-and-actor-level-splits|Per-Turn Latency and Actor-Level Splits]].

### Q13. What does the Table 4 checkpoint breakdown show about FAME versus DF on operations and storage?
> [!tip]- Answer
> After DF step overheads, FAME is about 3.7× cheaper on agent–tool operations (ratio 0.27×) and about 2.5× cheaper on orchestrator–agent operations (ratio 0.40×), using S3 Put/List/Get instead of durable invoke/callback/step primitives. FAME stores larger checkpoints (3.40× on A–T, 2.28× on O–A) yet storage cost is about 95.2× cheaper on A–T and 142.1× cheaper on O–A from cheaper S3 rates and no replay of intermediate steps. See [[wiki/13-token-usage-and-total-cost-analysis|Token Usage and Total Cost Analysis]].

### Q14. Evaluation: a team must serve bursty short-turn workloads plus minutes-long sandbox jobs on FaaS with minimal idle billing and no timeouts — what runtime and configuration would you recommend?
> [!tip]- Answer
> Recommend FAME with MC (agent memory plus caching) for short turns and callback-driven async checkpointing at both bridges for sandbox jobs. This combines S3 handle passing and memory reuse for token and latency wins with suspend-during-wait execution that avoids Step Functions timeouts and shifts cost from wait duration to resume operations, accepting the need for wrappers, checkpoint stores, and explicit EMCP classification. See [[wiki/14-appendix-implementation-details-and-extra-figures|Appendix: Implementation Details and Extra Figures]].
