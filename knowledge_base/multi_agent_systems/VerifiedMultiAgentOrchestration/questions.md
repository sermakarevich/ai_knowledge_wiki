---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Verified Multi-Agent Orchestration: A Plan-Execute-Verify-Replan Framework for Complex Query Resolution

### Q1. What are VMAO's five phases and its three claimed contributions?

> [!tip]- Answer
> VMAO runs Plan, Execute, Verify, Replan, and Synthesize: it decomposes a query into typed sub-questions with dependencies, executes them in parallel where dependencies permit, evaluates completeness, replans on gaps, and merges results with source attribution. Its three contributions are dependency-aware parallel execution over a DAG with automatic context propagation, verification-driven adaptive replanning using an LLM verifier as an orchestration-level signal, and configurable stop conditions balancing quality against resources. On 25 expert-curated market research queries it raised completeness from 3.1 to 4.2 and source quality from 2.6 to 4.1 (1–5 scale). See [[wiki/01-vmao-overview|VMAO Overview: Verified Multi-Agent Orchestration]].

### Q2. How does VMAO's orchestration-level verification differ from prior multi-agent and single-LLM methods?

> [!tip]- Answer
> Debate-style methods improve reasoning but lack structured decomposition, role-playing enables collaboration without completeness verification, and AutoGen/MetaGPT offer flexible interaction but no principled verification or adaptive refinement. Single-LLM methods (Chain-of-Thought, Tree-of-Thoughts, Self-Consistency, Self-Refine, Reflexion) decompose or iterate only within one response, not across agents. VMAO instead evaluates whether the collective results of multiple agents satisfy the original query and triggers targeted replanning when gaps appear. See [[wiki/01-vmao-overview|VMAO Overview: Verified Multi-Agent Orchestration]].

### Q3. What fields does a VMAO sub-question carry, and how does the DAGExecutor schedule them?

> [!tip]- Answer
> Each sub-question record carries an id (e.g., sq_001), question text, agent type, dependencies, priority (1–10), a context-from-deps flag, and verification criteria. The executor iteratively finds ready questions whose dependencies have completed and runs the top-k by priority in parallel (default k = 3), prepending dependency results when context-from-deps is enabled. Each execution is wrapped in a configurable timeout (default 600s) plus a tool-call limiter to prevent infinite loops. See [[wiki/02-dag-planning-and-verification|DAG Planning, Parallel Execution, and Verification-Driven Replanning]].

### Q4. What does the ResultVerifier output, how does the AdaptiveReplanner respond, and when does iteration stop?

> [!tip]- Answer
> The verifier scores each result with a status (complete/partial/incomplete), a completeness score (0–1), missing aspects, contradictions, and a recommendation (accept/retry/escalate), reusing already-complete results to avoid redundant LLM calls. The replanner retries low-scoring sub-questions while preserving prior results, adds new queries for missing aspects, or merges attempts, enabling progressive refinement. Iteration stops when any of five conditions holds — 80% complete, 75% confidence with 50% complete, under 5% improvement, 1M-token budget, or 3 max iterations — then large result sets are hierarchically synthesized by agent tier. See [[wiki/02-dag-planning-and-verification|DAG Planning, Parallel Execution, and Verification-Driven Replanning]].

### Q5. What is VMAO's implementation stack, and what safety mechanisms bound execution?

> [!tip]- Answer
> VMAO uses LangGraph for workflow orchestration and the Strands Agent framework for agent execution on AWS Bedrock, with Claude Sonnet 4.5 as primary, Haiku 4.5 as fallback, and Opus 4.5 for verification and evaluation as an independent signal. Agents reach 42 tools across eight MCP servers running as independent HTTP microservices, so tools can be added without modifying agent code with horizontal scaling and fault isolation. Safety comes from a max of 10 consecutive same-tool calls, 50 total calls per agent, a 600s per-execution timeout, phase-level token tracking, and Server-Sent Events for real-time observability. See [[wiki/03-implementation-and-evaluation|Implementation and Evaluation]].

### Q6. How was VMAO evaluated, what were the headline numbers, and where did verification help most?

> [!tip]- Answer
> Evaluation used 25 expert-curated market-research queries (8 Performance Analysis, 7 Competitive Intelligence, 5 Financial Investigation, 5 Strategic Assessment), each costing 500K–1.1M tokens and 10–20 minutes plus expert review, scored by an Opus 4.5 judge then human-adjusted. VMAO reached 4.2 completeness and 4.1 source quality versus 3.1/2.6 for Single-Agent (and 3.5/3.2 for a Static Pipeline), at 850K tokens and 900s per query; execution dominates token use at 61%, and over 75% of queries end on resource-based stop conditions. Gains were largest on open-ended Strategic Assessment queries (+53% completeness) where upfront decomposition inevitably misses aspects, and smallest on narrow Performance Analysis queries single agents already handle. See [[wiki/03-implementation-and-evaluation|Implementation and Evaluation]].

### Q7. Evaluation: Your team wants VMAO for a latency-sensitive, cost-constrained support copilot. Should you deploy it as-is, and what would you change first?

> [!tip]- Answer
> Do not deploy as-is: the paper reports 8.5× token cost (850K vs. 100K) with ~900s per query, completeness-not-accuracy verification that can miss hallucinations, error propagation from poor decomposition, and single-family (Claude-only) evaluation. First retune the stop conditions (lower max iterations and token budget, higher diminishing-returns threshold), add accuracy or human-in-the-loop checks for high-stakes answers, and re-benchmark on your own queries and models before committing. See [[wiki/04-discussion-limitations-and-prompts|Discussion, Limitations, Transferability, and Prompt Reference]].
