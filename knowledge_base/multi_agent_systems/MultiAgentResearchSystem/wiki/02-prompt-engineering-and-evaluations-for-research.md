> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Prompt engineering and evaluations for research agents
**In one sentence:** Since each agent is steered by a prompt, prompt engineering with good heuristics, guardrails, and fast iteration plus flexible outcome-based evaluation (small samples first, LLM-as-judge rubrics, and human testing) is the primary lever for fixing multi-agent coordination failures.
## Key points
- Multi-agent coordination complexity grows rapidly: early agents spawned 50 subagents for simple queries, scoured the web endlessly for nonexistent sources, and distracted each other with excessive updates.
- The lead agent must delegate with objective, output format, tool/source guidance, and task boundaries; vague instructions like 'research the semiconductor shortage' caused one subagent to explore the 2021 automotive chip crisis while 2 others duplicated 2025 supply-chain searches.
- Effort is scaled explicitly in prompts: 1 agent with 3–10 tool calls for simple fact-finding, 2–4 subagents with 10–15 calls each for direct comparisons, and more than 10 subagents with divided responsibilities for complex research.
- Parallelization cuts research time by up to 90% for complex queries: the lead agent spins up 3–5 subagents in parallel and subagents use 3+ tools in parallel, doing in minutes work that took hours.
- A tool-testing agent that rewrote flawed MCP tool descriptions after dozens of uses produced a 40% decrease in task completion time by helping future agents avoid mistakes.
- Evaluation must judge outcomes plus reasonable process (not fixed steps), starting immediately with ~20 real-usage queries where a prompt tweak can move success from 30% to 80%, then scaling with a single-call LLM judge (scores 0.0–1.0 plus pass-fail) and human testing for edge cases like preferring SEO content farms over academic PDFs or personal blogs.
---
## Prompt engineering principles
**Covers:** Prompt engineering and evaluations for research agents: prompts

> "Since each agent is steered by a prompt, prompt engineering was our primary lever for improving these behaviors."

| Principle | Mechanism in chunk |
|---|---|
| Think like your agents | Build simulations in Console with exact prompts and tools, watch step-by-step; revealed continuing after sufficient results, overly verbose queries, wrong tool choice |
| Teach the orchestrator how to delegate | Subtask needs objective, output format, tool/source guidance, clear boundaries; otherwise duplication, gaps, missed information |
| Scale effort to query complexity | 1 agent / 3–10 calls (simple); 2–4 subagents / 10–15 calls each (comparisons); >10 subagents with divided roles (complex research) |
| Tool design and selection | Heuristics: examine all available tools first, match tool to user intent, web for broad external exploration, prefer specialized over generic; each tool needs distinct purpose and clear description |
| Let agents improve themselves | Claude 4 models diagnose prompt failures and suggest fixes; tool-testing agent rewrites MCP descriptions after dozens of trials → 40% decrease in task completion time |
| Start wide, then narrow down | Counter long specific queries with few results: start short and broad, evaluate availability, then progressively narrow |
| Guide the thinking process | Lead agent uses extended thinking to plan tools, complexity, subagent count and roles; subagents use interleaved thinking after tool results to evaluate quality, find gaps, refine next query |
| Parallel tool calling | Lead spins up 3–5 subagents in parallel; subagents use 3+ tools in parallel → up to 90% research-time cut for complex queries |

> "Our prompting strategy focuses on instilling good heuristics rather than rigid rules."

Strategies encoded from skilled humans: decomposing difficult questions, evaluating source quality, adjusting search based on new information, recognizing depth vs. breadth trade-offs, plus explicit guardrails against spiraling and a fast iteration loop with observability and test cases.

## Effective evaluation of agents
**Covers:** Prompt engineering and evaluations for research agents: eval design, quality measurement

> "Because we don't always know what the right steps are, we usually can't just check if agents followed the 'correct' steps we prescribed in advance."

Multi-agent paths vary validly (3 vs. 10 sources, different tools for the same answer), so evaluation judges outcomes plus reasonable process.

| Eval practice | Details from chunk |
|---|---|
| Start immediately with small samples | ~20 queries representing real usage; large effects (e.g., 30% → 80% success from a prompt tweak) are visible without hundreds of cases |
| LLM-as-judge, done well | Single LLM call, single prompt, scores 0.0–1.0 plus pass-fail was most consistent and aligned with humans; rubric: factual accuracy (claims match sources?), citation accuracy (sources match claims?), completeness, source quality (primary over secondary), tool efficiency; also used for clear-answer checks (e.g., "did it accurately list the pharma companies with the top 3 largest R&D budgets?"); scales to hundreds of outputs |
| Human evaluation | Catches hallucinations on unusual queries, system failures, source-selection bias; e.g., early agents chose SEO-optimized content farms over academic PDFs or personal blogs → added source-quality heuristics |
| Emergent behaviors | Small lead-agent changes unpredictably change subagent behavior; prompts must be collaboration frameworks (division of labor, problem-solving approaches, effort budgets), refined via prompting, tool design, heuristics, observability, and tight feedback loops |
