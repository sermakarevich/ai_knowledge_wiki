> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# DAG Planning, Parallel Execution, and Verification-Driven Replanning
**In one sentence:** VMAO decomposes complex queries into a DAG of typed sub-questions with dependencies and priorities, executes them in parallel waves with timeout and tool-call limits, then verifies completeness and replans (retry/new/merge) until one of five stop conditions triggers hierarchical synthesis.
## Key points
- QueryPlanner decomposes a complex query into sub-questions organized as a DAG where an LLM identifies information requirements, assigns each to an agent type, establishes dependencies, and sets execution priorities (1–10).
- Each sub-question record carries id (e.g., sq_001), question text, agent type, dependencies, priority (1–10), context-from-deps flag, and verification criteria.
- DAGExecutor executes ready questions whose dependencies have completed in parallel batches (default k = 3), prepending dependency results when context-from-deps is enabled, with a configurable timeout (default 600s) and a tool-call limiter.
- ResultVerifier scores each result with status (complete/partial/incomplete), completeness score (0–1), missing aspects, contradictions, and recommendation (accept/retry/escalate), reusing results already marked complete to avoid redundant LLM calls.
- AdaptiveReplanner corrects gaps by retrying low-scoring sub-questions while preserving previous results, introducing new queries for missing aspects, or merging multiple attempts, enabling progressive refinement without losing earlier findings.
- Iteration stops when any of five conditions is met: 80% complete, 75% confidence with 50% complete, <5% improvement, 1M-token budget, or 3 max iterations, then proceeds to synthesis.
- For large result sets (>15K characters or 10+ results), hierarchical synthesis groups results by agent type, synthesizes within each group, then integrates group summaries into a coherent final answer with source attribution.
---
## Sub-question schema (Table 1)
| Field | Description |
|---|---|
| id | Unique identifier (e.g., sq_001) |
| question | Specific, answerable question text |
| agent type | Agent from taxonomy to handle this question |
| dependencies | IDs of sub-questions that must complete first |
| priority | Execution priority (1–10); higher = more important |
| context from deps | Whether to include dependency results in prompt |
| verification criteria | Criteria for determining answer completeness |

Agents are organized into three functional tiers (Figure 1b): Tier 1 (Data Gathering) agents retrieve information from diverse sources, Tier 2 (Analysis) agents reason over this data, and Tier 3 (Output) agents produce final deliverables.

**Covers:** Table 1 sub-question schema and three-tier agent organization
## Planning and execution (Section 3.2)
The QueryPlanner decomposes a complex query into sub-questions organized as a DAG. The DAGExecutor then orchestrates execution while respecting dependencies and maximizing parallelism (Algorithm 1): iteratively identify ready questions and execute batches in parallel (default k = 3); for sub-questions with context from deps enabled, results from dependencies are prepended to the query.

> "It iteratively identifies ready questions—those whose dependencies have completed—and executes batches in parallel (default k = 3)."

Each execution is wrapped with a configurable timeout (default: 600s) and a tool call limiter to prevent infinite loops. Figure 2a illustrates Wave 1 (parallel: sq_001 RAG service metrics, sq_002 RAG customer feedback, sq_003 Financial profit data, sq_006 Web external factors), Wave 2 (parallel: sq_004 Competitor benchmarking, sq_007 Analysis correlation), and Wave 3 (sq_005 Analysis root cause).

Algorithm 1 DAG-Based Parallel Execution — Require: Execution plan P = (Q, G), max concurrent k; Ensure: Results R = {r1, ..., rn}:
1. completed ← ∅
2. while |completed| < |Q| do
3. ready ← {q ∈ Q : deps(q) ⊆ completed}
4. batch ← top-k(ready, by = priority)
5. results ← parallel execute(batch)
6. for (q, r) in results: if q.context from deps then r ← enrich with context(r, {R[d] : d ∈ deps(q)}); R[q.id] ← r; completed ← completed ∪ {q}
7. return R

**Covers:** Section 3.2 Planning and Execution, Algorithm 1, Figure 2a DAG waves
## Verification, replanning, and synthesis (Section 3.3)
The ResultVerifier evaluates whether execution results adequately answer their sub-questions (Figure 2b). Figure 2b example: Iteration 1 scores sq_001 (0.90), sq_002 (0.45), sq_003 (0.85), sq_004 (0.30), sq_005 (0.25) with Overall 40.0% | Complete 2/5 → REPLAN retry: [002, 004, 005], new: [006: external factors, 007: correlation analysis]; Iteration 2 scores sq_004 (0.75), sq_005 (0.80), + sq_006 (0.80), + sq_007 (0.85) with Overall 85.7% | Complete 6/7 → SYNTHESIZE (>80% complete, ready for final answer).

> "Results already marked complete are reused to avoid redundant LLM calls."
> "A key feature is result preservation— previous results are stored and merged with retry attempts, enabling progressive refinement without losing earlier findings."

Stop conditions for orchestration termination (Table 2):

| Condition | Threshold | Rationale |
|---|---|---|
| Ready for Synthesis | 80% complete | Sufficient sub-questions answered |
| High Confidence | 75% conf, 50% complete | High reliability despite partial coverage |
| Diminishing Returns | <5% improvement | Further iteration yields minimal gain |
| Token Budget | 1M tokens | Hard cost limit |
| Max Iterations | 3 iterations | Hard iteration limit |

Agent taxonomy with tool allocation across MCP servers (42 unique tools total, Table 3):

| Tier | Agent | Tools | Key Capabilities |
|---|---|---|---|
| 1: Data | RAG | 13 | Semantic, keyword, and hybrid retrieval; metadata filtering |
| 1: Data | Web Search | 4 | General and AI-powered search, news retrieval |
| 1: Data | Financial | 7 | Stock quotes, technical indicators, fundamentals |
| 1: Data | Competitor | 11 | Market positioning, benchmarks, competitor news |
| 2: Analysis | Analysis | 20 | Survey analytics, financial and competitor analysis |
| 2: Analysis | Reasoning | 24 | Cross-domain reasoning with RAG, web, and financial tools |
| 2: Analysis | Raw Data | 1 | Python execution (pandas, matplotlib) |
| 3: Output | Document | 4 | Report generation, tables, source citations |
| 3: Output | Visualization | 6 | Chart generation, statistical summaries |

**Covers:** Section 3.3 Verification, Replanning, and Synthesis; Figure 2b; Tables 2–3
