# Plan — FAME: QoS-aware Async Service Orchestration for Agentic Workflows

Source: https://arxiv.org/abs/2601.14735
Research dir: ~/ai/knowledge/research/FameQosAwareAsyncServiceOrchestrationForAgenticWorkflows

| # | Chunk slug | Planned wiki page | Covers |
|---|------------|-------------------|--------|
| 1 | 01-fame-qos-aware-async-service-orchestration-for | 01-fame-qos-aware-async-service-orchestration.md | Covers paper intro: FAME middleware, MCP-enabled agentic workflows, QoS goals |
| 2 | 02-3-2-background-agentic-workflows-decompose | 02-background-agentic-workflows-and-service-tradeoffs.md | Covers background: agentic patterns, VM/managed-runtime vs FaaS trade-offs |
| 3 | 03-6-restore-previous-turn-s-orchestrators-agent | 03-fame-architecture-and-role-decomposed-orchestration.md | Covers FAME architecture: FaaS roles, orchestrator, agent memory restore |
| 4 | 04-8-caching-and-consolidation-emcp-services | 04-mcp-service-automation-caching-and-emcp-bridges.md | Covers MCP plane: FaaS wrapping, S3 handle passing, caching, EMCP async bridges |
| 5 | 05-5-service-workloads-and-experimental-setup | 05-service-workloads-and-experimental-setup.md | Covers workloads and setup: short-running tasks, MLZero EMCP tasks, baselines, metrics |
| 6 | 06-avg-time-seconds-avg-mcp-tool | 06-short-running-evaluation-latency-and-tool-calls.md | Covers short-running evaluation figures: E2E time and MCP tool-call behaviour |
| 7 | 07-reducing-mcp-service-payloads-is-the | 07-mcp-payload-reduction-tokens-and-cost.md | Covers MCP I/O reduction effects: payload sizes, input tokens, cost |
| 8 | 08-data-size-kb-data-size-kb | 08-payload-size-and-memory-cache-ablations.md | Covers data-size figures and memory/cache configuration ablations |
| 9 | 09-long-running-agentic-workflows-are-increasingly | 09-long-running-emcp-async-execution-and-checkpointing.md | Covers long-running EMCP path: suspend/resume, checkpointing, timeout-safety |
| 10 | 10-44-guobing-zou-qiang-lu-yixin | 10-related-work-and-references.md | Covers references tail: related service-composition and agentic-systems literature |
| 11 | 11-latency-s-1000-800-10-10-7-10 | 11-long-running-cost-latency-and-dnf-results.md | Covers long-running results figures: latency, billed duration, DNF outcomes |
| 12 | 12-avg-time-seconds-avg-mcp-tool | 12-per-turn-latency-and-actor-level-splits.md | Covers per-turn/actor-level latency splits and MCP invocation breakdowns |
| 13 | 13-and-output-tok-and-output-tok | 13-token-usage-and-total-cost-analysis.md | Covers token usage (input/output) and total-cost accounting |
| 14 | 14-avg-time-seconds-10-200-10 | 14-appendix-implementation-details-and-extra-figures.md | Covers appendix tail: implementation details and supplementary figures/tables |
