> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# MCP Payload Reduction: Tokens and Cost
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
---
## Reducing MCP service payloads is the dominant cost lever
**Covers:** chunk § on input-token dominance, cost savings, and short-tool cost breakdown (Fig. 6a/6b refs)

Fig. 6 shows that input tokens dominate output tokens for the evaluated ReAct workloads. On RS/P1, the Q3 N input bar is the largest in the panel, while C/M/MC reduce it by roughly an order of magnitude (Fig. 6a).

Aggregated over the session, E and N consume 35,646 and 33,277 input tokens, while M/C/MC reduce this to 4,536–6,013 input tokens. This is:

> "an ≈ 85% reduction from reusing AM and S3 handles instead of repeatedly inserting large tool outputs into prompts."

Token savings translate into end-to-end cost savings. For RS, the token reduction lowers total cost by ≈5.2× on P1 and ≈9.3× on P3 relative to N. The same qualitative trend appears in LA: for LA/F1 Q3, N has the largest input-token bar in the panel, while C/M/MC are visibly lower and also reduce the LLM-cost marker (Fig. 6b).

Reflexion follows the same trend, with up to ≈84% fewer input tokens and order-of-magnitude cost reduction on RS. LLM Compiler reduces tokens by 66–74% on RS, but:

> "its gains do not always transfer to LA because plan-quality errors trigger replans and inflate token use."

LLM cost dominates FaaS platform cost for short-tool workflows. Across short-tool applications, LLM cost accounts for ≈61–94% of total cost. Thus, reducing input tokens through AM, S3 handle passing and caching has a larger effect on total cost than reducing Lambda or Step Functions execution time alone. E.g., 50,000 input tokens with the GPT model cost ¢0.75, while ≈50 s of Step Functions execution costs ¢0.085, about 9× lower.

Summary quote:

> "For short-tool workflows, FAME reduces cost primarily by avoiding repeated prompt payloads rather than by reducing FaaS execution cost alone. Agent memory removes repeated tool/action traces across turns, while S3 handles and caching prevent large artifacts from re-entering prompts. This is why MC gives the strongest savings on payload-heavy workloads: up to 88% input-token reduction and up to 66% total-cost reduction for the evaluated short-tool workloads."

Detailed latency and cost/token results for Reflexion and LLM Compiler are in Appendix §D.2.

## Applicability across agentic service benchmarks
**Covers:** chunk §6.4, Fig. 7a/7b task latencies and Table 2 cache behavior

Payload-heavy benchmark tasks benefit most from FAME. Fig. 7a shows that MC reduces latency across most LiveMCPBench tasks. For example, task T9 falls from ≈170 s under N to ≈85 s under MC, and T2 drops from ≈80 s to ≈40 s. These tasks often coordinate multiple MCP tools and produce large PDF/Markdown/JSON artifacts. S3 handle passing and AM reduce the amount of artifact data reintroduced into prompts, so the gains are largest for document generation, report generation and trend-aggregation tasks.

Payload-light benchmark tasks show smaller and mixed latency effects. TauBench tasks are primarily database-style lookups and policy checks with compact tool outputs. Fig. 7b shows that MC improves some tasks, such as T8, which falls from ≈80 s to ≈60 s, and T10, which falls from ≈80 s to ≈60 s. However, some tasks are similar or slightly slower under MC, such as T7, where both configurations are ≈110 s, and T6, where MC is modestly higher. Thus, TauBench confirms functional applicability and bounded overhead on payload-light tasks, but does not show the large latency gains seen on payload-heavy workloads.

Caching helps only when deterministic reuse exists. Table 2 cache hits (hits over MCP lookups under C and MC):

| App | Success | Cache hits (C) | Cache hits (MC) |
|---|---|---|---|
| RS (3 runs) | 3/3 | 6/22 (27%) | 0/16 (0%) |
| LA (3 runs) | 3/3 | 11/54 (20%) | 10/55 (18%) |
| TauBench (10 tasks) | 10/10 | 0/46 (0%) | 0/9 (0%) |
| LiveMCPBench (10 tasks) | 10/10 | - | 0/24 (0%) |

On RS, C records 27% cache hits, while MC records no cache hits because AM prevents the repeated tool calls from being issued. On LA, both C and MC observe cache hits at about 18–20% because later turns reuse intermediate log-processing outputs. In contrast, TauBench and LiveMCPBench show 0 cache hits, consistent with unique lookup keys or single-turn task-local tool calls.

Summary quote:

> "The benchmark results show that FAME is not tied to one application. It provides the largest gains for payload-heavy workflows that exchange large artifacts through MCP tools, while maintaining successful execution on payload-light workflows where the latency effect is smaller or neutral."

> "The relative contribution of each optimization depends on workload structure: AM helps multi-turn context reuse, S3 handles help large artifacts, and caching helps repeated calls."

## FAME cost analysis for long-running workflows (section onset only)
**Covers:** chunk §6.5 opening lines + Fig. 8 caption fragment present in chunk tail

Synchronous service invocation either times out or bills idle waits. Fig. 8 shows the cost-time trade-off for the Coder agent and orchestrator on the two MLZero workloads. Figure 8 caption fragment in chunk: MLZero orchestrator and Coder-agent cost-time trade-offs across AgentCore (AC), synchronous Step Functions, Durable Functions (DF), and FAME, where synchronous service runtimes either retain billable resources during EMCP waits or time out, while async service runtimes suspend during EMCP execution. The chunk tail figure data is garbled/OCR-fragmented, so no numeric cost-time values from Fig. 8 are claimed here.
