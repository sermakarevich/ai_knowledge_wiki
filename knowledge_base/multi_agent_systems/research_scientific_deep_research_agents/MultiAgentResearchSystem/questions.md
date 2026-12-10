---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: How we built our multi-agent research system \ Anthropic

### Q1. What is the orchestrator-worker architecture of Anthropic's Research system, including the roles of the lead agent, subagents, and CitationAgent?

> [!tip]- Answer
> A lead agent (Claude Opus 4) plans the strategy, saves it to Memory, and spawns parallel subagents (Claude Sonnet 4) that search with interleaved thinking before returning condensed findings. The lead synthesizes the results, optionally spawns more subagents, and passes the report to a CitationAgent that attributes every claim to its sources. See [[wiki/01-how-we-built-our-multi-agent-research-system|How we built our multi-agent research system]].

### Q2. Why does the multi-agent design beat a single agent on breadth-first research, and what does it cost?

> [!tip]- Answer
> Parallel subagents with separate context windows compress vast corpora and reduce path dependency, beating single-agent Opus 4 by 90.2% on the internal eval (e.g., listing all IT S&P 500 board members). The price is about 15x chat token usage, so it fits only high-value, parallelizable tasks exceeding one context window, not shared-context work like most coding. See [[wiki/01-how-we-built-our-multi-agent-research-system|How we built our multi-agent research system]].

### Q3. What must a lead-agent delegation prompt contain, and how is effort scaled to query complexity?

> [!tip]- Answer
> Each subtask needs an objective, output format, tool and source guidance, and clear boundaries; without them subagents duplicate or drift, as in the semiconductor-shortage example. Effort scales from 1 agent with 3-10 tool calls for simple facts, to 2-4 subagents with 10-15 calls each for comparisons, to 10+ subagents for complex research with 3-5 subagents and 3+ tools in parallel. See [[wiki/02-prompt-engineering-and-evaluations-for-research|Prompt engineering and evaluations for research agents]].

### Q4. How should research-agent evaluation be designed when valid solution paths vary?

> [!tip]- Answer
> Judge outcomes plus reasonable process rather than fixed steps, starting immediately with about 20 real-usage queries where a prompt tweak can lift success from 30% to 80%. Then scale with a single-call LLM judge scoring 0.0-1.0 plus pass-fail on accuracy, citations, completeness, source quality, and efficiency, complemented by human testing for hallucinations and source bias. See [[wiki/02-prompt-engineering-and-evaluations-for-research|Prompt engineering and evaluations for research agents]].

### Q5. Why are agents stateful and error-compounding, and what makes execution durable?

> [!tip]- Answer
> Agents run long processes over many tool calls, so one failure can push them onto a different trajectory and restarts are expensive and frustrating. Durability comes from resuming from checkpoints plus retry logic, combined with model adaptability such as telling the agent a tool is failing and letting it adapt. See [[wiki/03-production-reliability-and-engineering-challenge|Production reliability and engineering challenges]].

### Q6. How do tracing, privacy-preserving observability, rainbow deployments, and synchronous execution shape production reliability?

> [!tip]- Answer
> Full production tracing diagnoses non-deterministic failures such as missing obvious information, while monitoring decision patterns rather than conversation contents preserves privacy. Rainbow deployments shift traffic gradually between old and new versions since stateful agents run continuously, and synchronous subagent execution simplifies coordination but blocks steering and lets one slow search stall everything. See [[wiki/03-production-reliability-and-engineering-challenge|Production reliability and engineering challenges]].

### Q7. A team wants multi-agent research for a cheap, high-volume task where all agents must share one context and coordinate in real time — should they adopt it?

> [!tip]- Answer
> No: recommend a single agent or simpler retrieval instead, because multi-agent costs about 15x chat tokens and is only viable for high-value, parallelizable, over-context-window work. Shared-context, dependency-heavy tasks such as most coding gain little parallelism and suffer the synchronous bottleneck, so the extra coordination and deployment complexity is unjustified. See [[wiki/01-how-we-built-our-multi-agent-research-system|How we built our multi-agent research system]].
