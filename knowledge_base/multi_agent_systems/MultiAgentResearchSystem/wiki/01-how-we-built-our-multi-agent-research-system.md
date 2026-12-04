> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# How we built our multi-agent research system

**In one sentence:** Anthropic's Research feature uses an orchestrator-worker multi-agent system in which a lead agent plans and spawns parallel subagents with separate context windows to compress vast corpora, outperforming single agents on breadth-first queries at the cost of ~15× chat token usage.

## Key points

- A lead agent (Claude Opus 4) plans the research strategy and spawns parallel subagents (Claude Sonnet 4) that search simultaneously, then synthesizes their condensed findings into a final answer.
- On an internal research eval, the multi-agent system (Opus 4 lead + Sonnet 4 subagents) outperformed single-agent Claude Opus 4 by 90.2%, succeeding for example on identifying all board members of Information Technology S&P 500 companies where sequential single-agent search failed.
- Three factors explained 95% of performance variance on the BrowseComp evaluation, with token usage alone explaining 80%, plus number of tool calls and model choice; upgrading to Claude Sonnet 4 beat doubling the token budget on Claude Sonnet 3.7.
- Agents typically use about 4× more tokens than chat interactions, and multi-agent systems use about 15× more tokens than chats, so they are only economically viable for high-value tasks.
- Subagents enable compression by operating in parallel with their own context windows and separation of concerns (distinct tools, prompts, exploration trajectories), reducing path dependency and allowing pivots on open-ended, path-dependent problems where linear one-shot pipelines fail.
- The production workflow is: user query → LeadResearcher thinks, saves plan to Memory (to survive truncation when context exceeds 200,000 tokens), creates N subagents that web-search with interleaved thinking → LeadResearcher synthesizes and optionally spawns more → CitationAgent attributes claims → cited results returned to user.
- Unlike static Retrieval Augmented Generation (RAG) that fetches query-similar chunks once, the Research architecture uses multi-step search that dynamically finds, adapts to new findings, and analyzes results.
- Multi-agent systems fit valuable tasks with heavy parallelization, information exceeding single context windows, and numerous complex tools; they are a poor fit where all agents must share the same context or have many dependencies, such as most coding tasks.

---

## Research feature and system origin

Published Jun 13, 2025.

> "Our Research feature uses multiple Claude agents to explore complex topics more effectively. We share the engineering challenges and the lessons we learned from building this system."

- Claude Research searches across the web, Google Workspace, and any integrations to accomplish complex tasks.
- Definition used: "A multi-agent system consists of multiple agents (LLMs autonomously using tools in a loop) working together."
- Research flow: an agent plans a research process based on user queries, then uses tools to create parallel agents that search simultaneously.
- Stated challenges introduced by multiple agents: agent coordination, evaluation, and reliability.

## Benefits of a multi-agent system

**Covers:** Benefits of a multi-agent system

Research is open-ended and unpredictable: required steps cannot be predicted in advance, a fixed path cannot be hardcoded, and investigators must continuously update their approach and follow emerging leads. This demands many autonomous turns pivoting on intermediate findings.

> "The essence of search is compression: distilling insights from a vast corpus."

| Mechanism | How it works in this system |
|---|---|
| Parallel context windows | Subagents explore different aspects simultaneously, each in its own context window, then condense the most important tokens for the lead agent |
| Separation of concerns | Distinct tools, prompts, and exploration trajectories enable thorough, independent investigations and reduce path dependency |
| Collective scaling | "Once intelligence reaches a threshold, multi-agent systems become a vital way to scale performance" — analogy to human collective intelligence in the information age |

Quantified benefits:

| Metric | Value |
|---|---|
| Multi-agent (Opus 4 lead + Sonnet 4 subagents) vs single-agent Opus 4 on internal research eval | +90.2% |
| Variance in BrowseComp explained by 3 factors (token usage, tool calls, model choice) | 95% |
| Variance explained by token usage alone | 80% |
| Model efficiency effect | Upgrading to Claude Sonnet 4 is a larger gain than doubling token budget on Claude Sonnet 3.7 |

Example: asked to identify all board members of the companies in the Information Technology S&P 500, the multi-agent system decomposed the task for subagents and found the correct answers, while the single-agent system failed with slow, sequential searches.

Costs and fit:

| Metric / Condition | Value / Claim |
|---|---|
| Agent token use vs chat | ~4× |
| Multi-agent token use vs chat | ~15× |
| Economic rule | Task value must be high enough to pay for increased performance |
| Good fit | Valuable tasks with heavy parallelization, information exceeding single context windows, interfacing with numerous complex tools |
| Poor fit | Domains requiring all agents to share the same context or with many inter-agent dependencies; most coding tasks (fewer truly parallelizable tasks; agents not yet great at real-time coordination/delegation) |

## Architecture overview for Research

**Covers:** Architecture overview for Research

> "Our Research system uses a multi-agent architecture with an orchestrator-worker pattern, where a lead agent coordinates the process while delegating to specialized subagents that operate in parallel."

Workflow:

1. User submits a query.
2. Lead agent analyzes it, develops a strategy, and spawns subagents to explore different aspects simultaneously (e.g., in the article's example, different aspects of AI agent companies in 2025).
3. Subagents act as intelligent filters by iteratively using search tools, then return condensed lists/findings to the lead agent.
4. Lead agent compiles/synthesizes the final answer.

Full production loop from the process diagram:

1. System creates a LeadResearcher agent on user query.
2. LeadResearcher thinks through the approach and saves its plan to Memory to persist context, since "if the context window exceeds 200,000 tokens it will be truncated and it is important to retain the plan."
3. LeadResearcher creates specialized subagents (two shown, but it can be any number) with specific research tasks.
4. Each subagent independently performs web searches, evaluates tool results using interleaved thinking, and returns findings.
5. LeadResearcher synthesizes results and decides whether more research is needed — if so, creates additional subagents or refines strategy.
6. On sufficiency, exits the research loop and passes findings to a CitationAgent, which processes documents and the research report to identify specific citation locations so "all claims are properly attributed to their sources."
7. Final research results with citations are returned to the user.

Contrast with traditional RAG:

| Approach | Retrieval behavior |
|---|---|
| Traditional RAG | Static retrieval: fetches chunks most similar to the input query, then generates a response |
| Research multi-agent architecture | Multi-step search that dynamically finds relevant information, adapts to new findings, and analyzes results to formulate high-quality answers |

**Covers:** Intro and system overview: Anthropic's multi-agent Research feature, why multiple Claude agents explore complex topics (chunk 01-how-we-built-our-multi-agent-research-system.md, sections: intro through Architecture overview for Research)
