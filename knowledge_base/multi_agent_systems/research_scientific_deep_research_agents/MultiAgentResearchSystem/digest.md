> [[index|Wiki]] | [[summary|Summary]]

# How we built our multi-agent research system \ Anthropic — Digest

## 1. [[wiki/01-how-we-built-our-multi-agent-research-system|How we built our multi-agent research system]]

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

## 2. [[wiki/02-prompt-engineering-and-evaluations-for-research|Prompt engineering and evaluations for research agents]]

**In one sentence:** Since each agent is steered by a prompt, prompt engineering with good heuristics, guardrails, and fast iteration plus flexible outcome-based evaluation (small samples first, LLM-as-judge rubrics, and human testing) is the primary lever for fixing multi-agent coordination failures.

## Key points
- Multi-agent coordination complexity grows rapidly: early agents spawned 50 subagents for simple queries, scoured the web endlessly for nonexistent sources, and distracted each other with excessive updates.
- The lead agent must delegate with objective, output format, tool/source guidance, and task boundaries; vague instructions like 'research the semiconductor shortage' caused one subagent to explore the 2021 automotive chip crisis while 2 others duplicated 2025 supply-chain searches.
- Effort is scaled explicitly in prompts: 1 agent with 3–10 tool calls for simple fact-finding, 2–4 subagents with 10–15 calls each for direct comparisons, and more than 10 subagents with divided responsibilities for complex research.
- Parallelization cuts research time by up to 90% for complex queries: the lead agent spins up 3–5 subagents in parallel and subagents use 3+ tools in parallel, doing in minutes work that took hours.
- A tool-testing agent that rewrote flawed MCP tool descriptions after dozens of uses produced a 40% decrease in task completion time by helping future agents avoid mistakes.
- Evaluation must judge outcomes plus reasonable process (not fixed steps), starting immediately with ~20 real-usage queries where a prompt tweak can move success from 30% to 80%, then scaling with a single-call LLM judge (scores 0.0–1.0 plus pass-fail) and human testing for edge cases like preferring SEO content farms over academic PDFs or personal blogs.

## 3. [[wiki/03-production-reliability-and-engineering-challenge|Production reliability and engineering challenges]]

**In one sentence:** Prototype agent code becomes a reliable production system only through durable resumable execution with retry logic and checkpoints, full production tracing plus privacy-preserving observability, rainbow deployments, and engineering for compounding errors, statefulness, and synchronous-execution bottlenecks.

## Key points
- In agentic systems minor changes cascade into large behavioral changes, so writing code for complex agents that must maintain state in a long-running process is remarkably difficult, unlike traditional software where a bug might just break a feature or cause an outage.
- Agents are stateful over long runs with many tool calls so errors compound and restarts are expensive and frustrating, requiring durable execution that resumes from where the agent was plus deterministic safeguards (retry logic, regular checkpoints) combined with model adaptability (telling the agent a tool is failing and letting it adapt).
- Agents make dynamic, non-deterministic decisions even with identical prompts, so debugging reports like agents "not finding obvious information" required adding full production tracing to diagnose bad queries, poor sources, or tool failures systematically.
- Beyond standard observability, the team monitors agent decision patterns and interaction structures without monitoring individual conversation contents to maintain user privacy, which helped diagnose root causes and fix common failures.
- Agent systems are highly stateful webs of prompts, tools, and execution logic running almost continuously, so updates use rainbow deployments that gradually shift traffic from old to new versions while both run simultaneously instead of updating every agent at once.
- Lead agents currently execute subagents synchronously and wait for each set to complete, which simplifies coordination but blocks information flow (lead cannot steer subagents, subagents cannot coordinate, one slow search blocks everything); async execution would add parallelism at the cost of result-coordination, state-consistency, and error-propagation complexity.
- The last mile is most of the journey because one failing step can push agents onto entirely different trajectories with unpredictable outcomes, yet multi-agent systems proved valuable for open-ended research with careful engineering, testing, prompt/tool design, operational practices, and research–product–engineering collaboration.

## The argument in five moves

1. Research is open-ended and unpredictable, so Anthropic built an orchestrator-worker system where a lead agent plans, saves the plan to memory, and spawns parallel subagents with separate contexts that compress vast corpora into condensed findings for synthesis and citation.
2. This parallel compression beats single agents on breadth-first tasks (+90.2% on the internal eval), with token usage, tool calls, and model choice explaining 95% of variance — but at ~15× chat token cost, so it fits only high-value, parallelizable, over-context-window tasks.
3. Since each agent is steered by a prompt, coordination failures (50 subagents for simple queries, duplicated or drifting searches, endless hunting for nonexistent sources) are fixed by heuristic prompt engineering: explicit delegation, effort scaling, parallel tool use, and agents improving their own prompts and tool descriptions.
4. Because valid research paths vary, evaluation judges outcomes plus reasonable process, starting with ~20 real queries, then scaling with a single-call LLM judge on accuracy, citations, completeness, source quality, and efficiency, plus human testing for bias and hallucinations.
5. Prototype code becomes production-ready only through durability (resume-from-checkpoint, retries, model adaptability), full tracing with privacy-preserving observability, and rainbow deployments — since minor changes cascade and errors compound in stateful long runs.
6. Synchronous subagent execution remains a bottleneck that blocks steering and coordination, so async execution is the expected next step once models handle longer tasks well enough to justify its coordination, consistency, and error-propagation costs.
