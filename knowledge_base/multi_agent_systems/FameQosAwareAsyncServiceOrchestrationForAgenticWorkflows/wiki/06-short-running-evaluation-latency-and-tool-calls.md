> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Short-Running Evaluation — Latency and Tool Calls
**In one sentence:** Persisted stateful service context lets multi-turn ReAct workflows complete later turns and cuts per-turn latency by reusing prior execution state and avoiding repeated MCP calls and large prompt payloads.
## Key points
- Without persisted context, baseline E DNFs on later turns for all four input files (queries Q2/Q3 for RS/P1, RS/P2, LA/F1 and LA/F2).
- Baseline N completes more often than E because it includes prior user-visible turns, but still repeats work because it lacks the internal service trace and S3 handles stored in AM.
- Variants M and MC inject prior execution state and reuse tool outputs, improving success rate and avoiding redundant MCP calls.
- On RS/P1 Q1, latency drops from about 100 s under E and 75 s under N to about 25 s under C/M/MC.
- The later-turn effect is larger: RS/P1 Q3 is DNF under E, about 200 s under N, and about 20–35 s under C/M/MC.
- On LA/F2 Q3, latency falls from about 190 s under N to about 40–55 s under C/M/MC.
- Reflexion follows the same trend as ReAct with up to 17× lower E2E latency by using persisted trajectories and reflections to steer retries, while LLM Compiler shows smaller gains on RS and weaker results on LA due to single-shot DAG planning mis-references, executor failures and expensive replans.
---
## Figure 5: Average per-turn latency for ReAct on RS and LA
**Covers:** Figure 5 (panels a–d: RS/P1, RS/P2, LA/F1, LA/F2, queries Q1–Q3, baselines E/N/C/MMC)

| Panel | Workflow | What the chunk states |
|---|---|---|
| Fig. 5a | Research Summary (RS/P1) | Per-turn latency with Avg. Time (seconds) and Avg. MCP Tool Calls axes; Q1 about 100 s (E), 75 s (N), about 25 s (C/M/MC); Q3 DNF under E, about 200 s under N, about 20–35 s under C/M/MC |
| Fig. 5b | Log Analytics (LA/F1) | Per-turn latency across Q1–Q3 for E/N/C/MMC with DNF marks stated for E on later turns |
| Fig. 5c | Research Summary (RS/P2) | Per-turn latency across Q1–Q3 for E/N/C/MMC with DNF marks stated for E on later turns |
| Fig. 5d | Log Analytics (LA/F2) | Per-turn latency across Q1–Q3; Q3 about 190 s under N versus about 40–55 s under C/M/MC |

> "Figure 5: Average per-turn latency for ReAct on Research Summarization and Log Analytics. Memory and MCP optimizations reduce later-turn latency by avoiding repeated tool calls and large prompt payloads."

## Section 6.2 — Stateful Service Context Improves Completion and Latency
**Covers:** §6.2 including FaaS-default statement and multi-turn ReAct results

> "These results support using FaaS as the default service runtime for bursty short-running agentic service workflows. The benefit is strongest when request arrivals are sparse or bursty and when the VM baseline is sized for peak demand. The remaining cost is dominated by LLM input tokens, which motivates the memory and MCP input/output optimizations evaluated next."

> "Stateful service context is needed for multi-turn sessions. Fig. 5 shows per-turn latency for ReAct on RS and LA. Without persisted context, E DNFs on later turns for all four input files, i.e., queries Q2/Q3 for RS/P1, RS/P2, LA/F1 and LA/F2. N completes more often because it includes prior user-visible turns, but it still repeats work because it lacks the internal service trace and S3 handles stored in AM. In contrast, M and MC inject prior execution state and reuse tool outputs, improving the success rate and avoiding redundant MCP calls."

> "Memory and MCP optimizations reduce latency on payload-heavy workflows. On RS/P1, Q1 latency drops from about 100 s under E and 75 s under N to about 25 s under C/M/MC (Fig. 5a). The later-turn effect is larger: RS/P1 Q3 is DNF under E, about 200 s under N, and about 20–35 s under C/M/MC. LA shows the same pattern: LA/F2 Q3 falls from about 190 s under N to about 40–55 s under C/M/MC (Fig. 5d)."

> "is because caching and S3 handle passing avoid re-ingesting large artifacts, while AM avoids repeated tool calls."

Pattern dependence stated in the chunk:

> "The benefit depends on the agentic pattern. Reflexion follows the same trend as ReAct, with up to 17× lower E2E latency by using persisted trajectories and reflections to steer retries. LLM Compiler shows smaller gains on RS and weaker results on LA because single-shot DAG planning can mis-reference intermediate outputs, trigger executor failures and cause expensive replans; detailed Reflexion and LLM Compiler plots are in Appendix §D.2. This indicates that FAME's optimizations behave as intended, while the realized gain depends on the control-flow robustness of the agentic pattern."

> "Summary. For multi-turn short-tool workflows, agent memory is both a correctness mechanism and a performance optimization. It preserves the internal execution state needed by later turns, while S3 handles and caching reduce repeated MCP input/output. The gains are largest when workflows move large files and modest when tool outputs are already compact."

Note: the chunk tail includes the opening of §6.3 ("Token and Cost Savings") and part of Figure 6 (input/output tokens and cost for ReAct), but the Figure 6 caption and values are truncated in this chunk, so they are not detailed here beyond the caption fragment present in the chunk.

**Covers:** Figure 5 (a–d) and §6.2 through the opening line of §6.3
