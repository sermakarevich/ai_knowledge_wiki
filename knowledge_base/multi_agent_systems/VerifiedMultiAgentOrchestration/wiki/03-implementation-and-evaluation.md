> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Implementation and Evaluation
**In one sentence:** VMAO is implemented with LangGraph plus Strands on AWS Bedrock using Sonnet 4.5 / Haiku 4.5 with Opus 4.5 verification over 42 MCP tools, and on 25 market-research queries it reaches 4.2 completeness and 4.1 source quality versus 3.1/2.6 for a single agent at the cost of 850K tokens and 900s per query.
## Key points
- VMAO uses LangGraph for workflow orchestration and the Strands Agent framework for agent execution, integrated with AWS Bedrock.
- Execution uses Claude Sonnet 4.5 as primary with Claude Haiku 4.5 fallback, while verification and evaluation use Claude Opus 4.5 to provide an independent quality signal.
- Agents access tools through the Model Context Protocol (MCP) via independent HTTP microservices, with eight MCP servers and 42 unique tools total, enabling horizontal scaling, fault isolation, and adding tools without modifying agent code.
- Production safety uses max 10 consecutive same-tool calls, 50 total calls per agent, default 600s per-execution timeout, phase-level token tracking, and Server-Sent Events for real-time observability.
- Evaluation uses 25 expert-curated market-research queries (8 Performance Analysis, 7 Competitive Intelligence, 5 Financial Investigation, 5 Strategic Assessment), each taking 500K–1.1M tokens and 10–20 minutes plus expert review.
- VMAO (4.2 completeness, 4.1 source quality, 850K tokens, 900s) beats Single-Agent (3.1, 2.6, 100K, 165s) by +35% completeness and +58% source quality, and beats Static Pipeline (3.5, 3.2, 350K, 420s).
- Token use is dominated by execution at 61% (verification 16%, synthesis 10%, planning 8%, replanning 5%), gains are largest on Strategic Assessment (+53% completeness), and >75% of queries terminate via resource-based conditions.
---
## Implementation stack
**Covers:** Implementation (LangGraph / Strands / Bedrock / MCP / safety)

> "We implement VMAO using LangGraph for workflow orchestration and the Strands Agent framework for agent execution, integrated with AWS Bedrock."

- Primary model: Claude Sonnet 4.5; fallback: Claude Haiku 4.5 for graceful degradation when Sonnet 4.5 is unavailable.
- Verification and evaluation: Claude Opus 4.5 "to provide an independent quality signal."
- MCP "exposes domain-specific capabilities via independent HTTP microservices" and "allows adding new tools without modifying agent code"; agents "automatically select appropriate tools based on sub-question requirements."
- Agent taxonomy (Table 3 in source): eight MCP servers, 42 unique tools total; "Each server runs independently, enabling horizontal scaling and fault isolation."
- Safety mechanisms: "tool call limiters prevent infinite loops (max 10 consecutive same-tool calls, 50 total per agent)", "per-execution timeouts enforce bounded latency (default 600s)", "phase-level token tracking enables budget enforcement", and "Real-time observability is provided through Server-Sent Events that stream execution progress to the frontend."

## Dataset: market research queries
**Covers:** Section 5.1

- Domain: market research tasks where "traditional research typically requires 2–4 weeks of human effort"; challenging because "relevant data is scattered across heterogeneous sources", "answering questions requires diverse expertise (financial, operational, competitive)", and "synthesis demands cross-referencing while resolving contradictions."
- 25 queries curated from domain experts:
  - Performance Analysis (8 queries): "Operational metrics, trends, and causal factors. Example: 'What factors explain the year-over-year change in customer satisfaction?'"
  - Competitive Intelligence (7 queries): "Comparison with industry peers and market positioning. Example: 'How does our market share compare to regional competitors?'"
  - Financial Investigation (5 queries): "Financial metrics combined with operational context. Example: 'What is driving the change in revenue per customer?'"
  - Strategic Assessment (5 queries): "Open-ended synthesis across multiple dimensions. Example: 'What are the key risks and opportunities for geographic expansion?'"
- Complexity: simpler queries have "3–5 sub-questions, 2–3 agent types"; complex ones have "8–12 sub-questions, 5+ agent types with multi-level dependencies."
- Cost per query: "500K–1.1M tokens and requires 10–20 minutes of execution plus domain expert review, making 25 queries a practical yet meaningful evaluation set."

## Baselines and configuration
**Covers:** Section 5.2

- Three configurations compared:
  - Single-Agent: "One reasoning agent with access to all tools, relying on internal reasoning to determine tool invocation order."
  - Static Pipeline: "Predefined agent sequence (RAG → Web → Financial → Analysis → Synthesis) without verification or replanning."
  - VMAO: "Full framework with dynamic decomposition, parallel execution, verification-driven replanning, and stop conditions."
- "All configurations use Claude Sonnet 4.5 for agent execution and the same tool set."
- Metrics: "Completeness (how thoroughly all query aspects are addressed, 1–5 scale) and Source Quality (proper citation and traceability, 1–5 scale)."
- Two-stage evaluation: "an LLM judge (Claude Opus 4.5) first scores each response using structured rubrics, then human domain experts review and adjust scores where the LLM assessment appears inconsistent or misses domain-specific nuances."
- "We deliberately use a different, more capable model for evaluation than for execution to reduce self-evaluation bias, though both models belong to the same family."
- Alignment: "human reviewers adjusted fewer than 15% of LLM scores, typically by ±0.5 points, indicating reasonable LLM-human alignment on these metrics."
- Rationale: "We evaluate Completeness rather than accuracy because deep research queries have no single ground truth"; "Completeness measures whether all relevant aspects are addressed with supporting evidence" while "Source Quality ensures answers are grounded in verifiable sources."

## Results
**Covers:** Section 5.3, Table 4, Figure 3

Table 4 — Comparison of orchestration methods (1–5 scale, higher is better):

| Method | Completeness | Source Quality | Avg Tokens | Avg Time (s) |
|---|---|---|---|---|
| Single-Agent | 3.1 | 2.6 | 100K | 165 |
| Static Pipeline | 3.5 | 3.2 | 350K | 420 |
| VMAO (Ours) | 4.2 | 4.1 | 850K | 900 |

- "VMAO achieves substantially higher completeness (+35%) and source quality (+58%) compared to Single-Agent."
- "The Static Pipeline improves over Single-Agent but cannot adapt when initial agents return insufficient results."
- "VMAO's verification-driven approach identifies gaps and adaptively replans, leading to more complete answers with better source attribution. The increased resource usage reflects verification overhead, justified by quality improvements."
- Token distribution for a typical query (Figure 3(a)): "execution dominates (61%)" with verification 16%, synthesis 10%, planning 8%, replanning 5%, "while verification and synthesis remain efficient."
- By category (Figure 3(b)): "consistent improvements across all query categories" with "largest gains on Strategic Assessment queries (+53% completeness), which require synthesizing information across multiple dimensions"; "Performance Analysis queries show more modest gains, as these often have well-defined data sources that even single agents can locate."
- Termination: "most queries (>75%) terminate via resource-based conditions (diminishing returns, max iterations, or token budget), reflecting conservative thresholds that prioritize thoroughness over speed. These parameters are configurable for deployments requiring faster responses or lower costs."
- Stated evaluation limitations: "(1) 25 queries is a modest evaluation set without reported confidence intervals, (2) the LLM judge (Opus 4.5) belongs to the same model family as the execution model (Sonnet 4.5), potentially introducing shared biases despite human review, and (3) the Static Pipeline baseline tests verification and replanning jointly without a component-level ablation."

## Discussion: when verification helps most
**Covers:** Section 6 (as present in chunk)

- Contrast: "Unlike skill-based systems (e.g., AutoGPT plugins) that invoke capabilities sequentially within a single agent, VMAO offers explicit DAG decomposition for interpretable plans, parallel execution reducing latency, verification-driven iteration for progressive refinement, and cross-agent synthesis with source attribution."
- "The LLM-based verification serves as a principled coordination signal—assessing whether collective results satisfy the query—decoupling coordination from agent implementation."
- "The largest gains from verification-driven replanning appear on open-ended, multi-dimensional queries (Strategic Assessment: +53% completeness) where initial decomposition inevitably misses relevant aspects."
- "For narrower queries with well-defined data sources (Performance Analysis), single agents already locate most relevant information, and the marginal benefit of replanning is smaller."
- "This suggests verification is most valuable when the query space is difficult to fully characterize upfront—precisely the setting where static pipelines fail."
- "We also observe that the majority of replanning actions are retries of incomplete sub-questions rather than introduction of entirely new ones, indicating that agent execution variance (tool failures, insufficient search results) is a larger contributor to gaps than poor initial decomposition."
**Covers:** Implementation through Section 6 as contained in chunk 03-we-implement-vmao-using-langgraph-for (pp. 5–7 in chunk).
