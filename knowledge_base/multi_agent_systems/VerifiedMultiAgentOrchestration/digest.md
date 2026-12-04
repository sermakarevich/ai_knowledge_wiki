> [[index|Wiki]] | [[summary|Summary]]
# Verified Multi-Agent Orchestration: A Plan-Execute-Verify-Replan Framework for Complex Query Resolution — Digest

## 1. [[wiki/01-vmao-overview|VMAO Overview: Verified Multi-Agent Orchestration]]
**In one sentence:** Verified Multi-Agent Orchestration (VMAO) coordinates specialized LLM agents through a Plan-Execute-Verify-Replan loop over a DAG of sub-questions with LLM-based completeness verification and configurable stop conditions, improving answer completeness from 3.1 to 4.2 and source quality from 2.6 to 4.1 (1–5 scale) on 25 expert-curated market research queries.
## Key points
- VMAO decomposes a complex query into a directed acyclic graph (DAG) of sub-questions with assigned agent types and dependencies for dependency-aware parallel execution with automatic context propagation.
- VMAO executes sub-questions through domain-specific agents in parallel where dependencies permit, addressing heterogeneous sources and diverse analytical expertise (financial, operational, competitive).
- VMAO verifies collective result completeness via LLM-based evaluation at the orchestration level, decoupled from individual agent implementations.
- When gaps are identified, VMAO adaptively replans by generating new sub-questions or marking incomplete ones for retry until stop conditions are met.
- Stop conditions balance answer quality against resource usage using completeness thresholds, confidence scores, and resource constraints.
- On 25 expert-curated market research queries, VMAO improves answer completeness from 3.1 to 4.2 and source quality from 2.6 to 4.1 (1–5 scale) compared to single-agent and static multi-agent baselines.
- Prior frameworks (debate-style, role-playing, AutoGen, MetaGPT) lack structured decomposition, completeness verification, or adaptive refinement; single-LLM methods (Chain-of-Thought, Tree-of-Thoughts, Self-Consistency, Self-Refine, Reflexion) operate at individual response level, not orchestration-level verification.

## 2. [[wiki/02-dag-planning-and-verification|DAG Planning, Parallel Execution, and Verification-Driven Replanning]]
**In one sentence:** VMAO decomposes complex queries into a DAG of typed sub-questions with dependencies and priorities, executes them in parallel waves with timeout and tool-call limits, then verifies completeness and replans (retry/new/merge) until one of five stop conditions triggers hierarchical synthesis.
## Key points
- QueryPlanner decomposes a complex query into sub-questions organized as a DAG where an LLM identifies information requirements, assigns each to an agent type, establishes dependencies, and sets execution priorities (1–10).
- Each sub-question record carries id (e.g., sq_001), question text, agent type, dependencies, priority (1–10), context-from-deps flag, and verification criteria.
- DAGExecutor executes ready questions whose dependencies have completed in parallel batches (default k = 3), prepending dependency results when context-from-deps is enabled, with a configurable timeout (default 600s) and a tool-call limiter.
- ResultVerifier scores each result with status (complete/partial/incomplete), completeness score (0–1), missing aspects, contradictions, and recommendation (accept/retry/escalate), reusing results already marked complete to avoid redundant LLM calls.
- AdaptiveReplanner corrects gaps by retrying low-scoring sub-questions while preserving previous results, introducing new queries for missing aspects, or merging multiple attempts, enabling progressive refinement without losing earlier findings.
- Iteration stops when any of five conditions is met: 80% complete, 75% confidence with 50% complete, <5% improvement, 1M-token budget, or 3 max iterations, then proceeds to synthesis.
- For large result sets (>15K characters or 10+ results), hierarchical synthesis groups results by agent type, synthesizes within each group, then integrates group summaries into a coherent final answer with source attribution.

## 3. [[wiki/03-implementation-and-evaluation|Implementation and Evaluation]]
**In one sentence:** VMAO is implemented with LangGraph plus Strands on AWS Bedrock using Sonnet 4.5 / Haiku 4.5 with Opus 4.5 verification over 42 MCP tools, and on 25 market-research queries it reaches 4.2 completeness and 4.1 source quality versus 3.1/2.6 for a single agent at the cost of 850K tokens and 900s per query.
## Key points
- VMAO uses LangGraph for workflow orchestration and the Strands Agent framework for agent execution, integrated with AWS Bedrock.
- Execution uses Claude Sonnet 4.5 as primary with Claude Haiku 4.5 fallback, while verification and evaluation use Claude Opus 4.5 to provide an independent quality signal.
- Agents access tools through the Model Context Protocol (MCP) via independent HTTP microservices, with eight MCP servers and 42 unique tools total, enabling horizontal scaling, fault isolation, and adding tools without modifying agent code.
- Production safety uses max 10 consecutive same-tool calls, 50 total calls per agent, default 600s per-execution timeout, phase-level token tracking, and Server-Sent Events for real-time observability.
- Evaluation uses 25 expert-curated market-research queries (8 Performance Analysis, 7 Competitive Intelligence, 5 Financial Investigation, 5 Strategic Assessment), each taking 500K–1.1M tokens and 10–20 minutes plus expert review.
- VMAO (4.2 completeness, 4.1 source quality, 850K tokens, 900s) beats Single-Agent (3.1, 2.6, 100K, 165s) by +35% completeness and +58% source quality, and beats Static Pipeline (3.5, 3.2, 350K, 420s).
- Token use is dominated by execution at 61% (verification 16%, synthesis 10%, planning 8%, replanning 5%), gains are largest on Strategic Assessment (+53% completeness), and >75% of queries terminate via resource-based conditions.

## 4. [[wiki/04-discussion-limitations-and-prompts|Discussion, Limitations, Transferability, and Prompt Reference]]
**In one sentence:** VMAO's orchestration-level verification improves completeness (3.1 to 4.2) and source quality (2.6 to 4.1) on 25 market-research queries but is limited by completeness-not-accuracy verification, error propagation from poor decomposition, 8.5× token cost, and single-family (Claude) evaluation, with domain-agnostic components and fully specified prompt/config appendices pointing to future work.
## Key points
- LLM-based verification evaluates completeness rather than accuracy and "cannot independently establish its truth," so it may miss subtle factual errors or hallucinations even when a claim is present and sourced.
- Poor query decomposition propagates downstream: if the planner misframes a sub-question, the verifier may accept a well-sourced but irrelevant answer.
- The system costs 8.5× tokens relative to a single agent (850K vs. 100K tokens), which may be prohibitive for latency-sensitive or cost-constrained settings.
- All experiments use a single model family (Claude), so effectiveness with other LLM families remains untested.
- Core components — DAG decomposition, verification, and replanning — are domain-agnostic and should transfer to legal discovery or scientific literature review with appropriate agent and tool configuration.
- Future work lists learning-based stop conditions trained on execution traces, component-level ablations, diverse model-family evaluation, and human-in-the-loop verification for high-stakes queries.
- Conclusion reports that on 25 market-research queries the largest gains are on open-ended queries requiring multi-dimensional synthesis, and open questions remain around component contributions, cross-family/domain generalization, and scalable evaluation methodology.

## The argument in five moves
1. Complex market-research queries need heterogeneous sources and diverse expertise, but prior multi-agent and single-LLM methods lack orchestration-level decomposition, completeness verification, and adaptive refinement.
2. VMAO answers with a Plan-Execute-Verify-Replan-Synthesize loop over a DAG of typed, prioritized sub-questions executed in parallel with context propagation.
3. An LLM-based ResultVerifier plus AdaptiveReplanner (retry/new/merge with result preservation) closes gaps until one of five stop conditions (80% complete, high-confidence, diminishing returns, token budget, max iterations) triggers hierarchical synthesis.
4. Implemented on LangGraph plus Strands/Bedrock with 42 MCP tools, VMAO reaches 4.2 completeness and 4.1 source quality versus 3.1/2.6 single-agent on 25 expert queries, with the largest gains on open-ended Strategic Assessment (+53%).
5. The gain costs 8.5× tokens and is bounded by completeness-not-accuracy verification, decomposition error propagation, and single-family evaluation, leaving domain-agnostic transfer and learned stopping, ablations, and human-in-the-loop verification as future work.
