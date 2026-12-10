> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Verified Multi-Agent Orchestration: A Plan-Execute-Verify-Replan Framework for Complex Query Resolution — In Plain Language

## What is this about?

Imagine asking "What are the key risks and opportunities for expanding into a new region?"
No single search or single AI answer can cover it. You need financial numbers, competitor moves, customer feedback, and news — then someone to connect the dots with citations.
Verified Multi-Agent Orchestration (VMAO) is a recipe for doing that with a team of specialized AI agents.
Think of it like a research manager coordinating data gatherers, analysts, and writers.

Instead of one agent trying everything, VMAO splits the big question into smaller sub-questions, hands each to the right specialist, runs them in parallel when possible, checks whether the combined answers cover the original question, and fills gaps by retrying or asking follow-ups.
It repeats this Plan-Execute-Verify-Replan loop until the answer is good enough or it hits a time, cost, or effort limit, then merges everything into one cited final answer.
On 25 expert-written market research queries, the team scored 4.2 out of 5 for completeness (up from 3.1 for a single agent) and 4.1 out of 5 for source quality (up from 2.6).

## Why does it matter?

Hard research questions are messy: information is scattered across internal databases, filings, news, and competitor reports; you need financial, operational, and competitive skills; and the final synthesis must cross-check sources and resolve conflicts.
Older teamwork styles do not fully solve this. Debate-style or role-playing setups improve discussion but have no clear plan and no independent completeness check. Toolkits like AutoGen and MetaGPT let agents talk but lack principled verification and automatic replanning.
Single-model tricks like Chain-of-Thought, Self-Refine, or Reflexion improve one answer at a time. They do not check whether a whole team has covered all sides of a big question.
VMAO adds that missing manager-level check: an independent verification step that looks at the collective result, spots what is thin or missing, and triggers targeted fixes.
Without it, a static pipeline keeps marching forward even when an early agent returned thin results.
With it, the system pauses, grades coverage, and only then decides whether to dig deeper or wrap up.
That matters most for open-ended questions you cannot fully map out in advance. The biggest gain was on Strategic Assessment questions (+53% completeness), where the right follow-ups only become clear after seeing first results.

## How does it work?

VMAO runs in five plain phases: Plan, Execute, Verify, Replan, Synthesize.
**1. Plan: break the question into a task map.** A planner model turns the big query into sub-questions organized as a directed acyclic graph (DAG) — a map of what depends on what, with no loops.
Each sub-question gets an ID like sq_001, question text, specialist type, dependencies, priority 1–10, a flag for including earlier results, and criteria for what counts as complete.
The guiding rules are simple: search internal knowledge first, keep independent tasks parallel, and add a dependency only when one answer truly feeds into another.
**2. Execute: run specialists in waves.** An executor finds all "ready" tasks whose dependencies are done and runs up to 3 at a time in parallel.
For example, Wave 1 might fetch service metrics, customer feedback, profit data, and external news at once; Wave 2 benchmarks competitors and correlates results; Wave 3 explains the root cause using everything before it.
Each run has guardrails: a 600-second timeout, at most 10 repeats of the same tool call, and at most 50 tool calls per agent.
Token use is tracked per phase so the budget can be enforced, and progress streams live to a dashboard.
Agents themselves range from data gatherers (internal retrieval, web search, financial data, competitor data) through analysts (statistics, cross-domain reasoning, Python data work) to output makers (reports and charts).
**3. Verify: grade the coverage, not just each answer.** A separate, stronger verifier model scores each result as complete, partial, or incomplete, with a 0–1 completeness score, missing aspects, contradictions, and a recommendation to accept, retry, or escalate.
Already-complete results are reused, so the system does not pay to re-check them every round.
**4. Replan: patch the holes without losing good work.** If gaps remain, a replanner retries low-scoring questions, adds new sub-questions for missing angles, or merges old and new attempts. Previous results are kept, so retries refine rather than restart.
It stops when any one of five rules fires: 80% of tasks complete, 75% confidence with at least 50% complete, less than 5% improvement, a 1-million-token budget, or 3 rounds max.
**5. Synthesize: merge into one cited answer.** Once stopping hits, results are grouped by specialist type, summarized per group for large sets, then woven into an executive summary, key findings with citations, analysis, and conclusions with confidence and gaps.
Under the hood, the tested setup used LangGraph for workflow control, Strands agents on AWS Bedrock, Claude Sonnet 4.5 for work (Haiku 4.5 fallback), Claude Opus 4.5 for verification, and 42 tools reached through 8 independent MCP microservices.

## Where can this be used?

The direct test was market research, with 25 queries across four types.
Performance Analysis (8): metrics, trends, and causes, such as why satisfaction changed year over year.
Competitive Intelligence (7): peer comparison and positioning, such as market share versus regional rivals.
Financial Investigation (5): money plus operational context, such as what drives revenue per customer.
Strategic Assessment (5): open multi-part synthesis, such as risks and opportunities for geographic expansion.
The same pattern fits any job where evidence is scattered and no one agent knows it all: legal discovery across filings and emails, scientific literature review across papers and datasets, due diligence, policy research, or deep customer and product investigations.
Narrower questions with one obvious source benefit less — even a single agent can often find those answers.
The method shines when the question is broad, multi-angle, and impossible to fully outline on the first try.
The core pieces — task map, parallel workers, independent checker, and targeted replanning — are domain-agnostic. You swap in different agents and tools for the new field.
Use it when thoroughness and citations matter more than instant speed.

## Conclusions & takeaways

- A team with a checker beats a lone agent: 4.2 vs. 3.1 completeness and 4.1 vs. 2.6 source quality, with the largest wins on open-ended synthesis tasks.
- Most fixing comes from retries, not brand-new questions — flaky tool runs and thin searches cause more gaps than bad initial plans.
- Quality has a price: about 850K tokens and 900 seconds per query, roughly 8.5x the tokens of a single agent, with 61% spent on execution and most queries stopping on cost or iteration limits.
- Checking completeness is not checking truth: the verifier confirms a claim is present and sourced but cannot prove it is true, so subtle errors can slip through.
- A bad split can mislead the checker: a well-sourced but off-topic answer may pass if the sub-question was framed poorly.
- Evidence is still narrow: only 25 queries, one model family (Claude), and no per-part ablation, so cross-model and cross-domain results are unknown.
- Static baselines also ran cheaper (350K tokens for a fixed pipeline, 100K for a single agent), so choose VMAO when the extra thoroughness is worth the wait.
- Next steps are practical: learn smarter stopping rules from past runs, test each component alone, try diverse model families, and add human review for high-stakes answers.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Verified Multi-Agent Orchestration (VMAO) | Specialist AI agents divide a big question, with an independent check-and-fix loop before answering. |
| DAG (directed acyclic graph) | A task map showing which sub-questions depend on which, flowing forward with no loops. |
| QueryPlanner | The "divider" that turns one big query into small assigned sub-questions with priorities. |
| DAGExecutor | The "scheduler" that runs ready sub-questions in parallel waves and passes earlier results forward. |
| ResultVerifier | The "checker" that grades each result for completeness, evidence, and contradictions. |
| AdaptiveReplanner | The "fixer" that retries weak answers, adds missing questions, or merges attempts without discarding good work. |
| Stop conditions | Five quit rules (enough done, confident enough, barely improving, over budget, too many rounds) balancing quality versus cost. |
| Hierarchical synthesis | Grouping partial answers by specialist type, summarizing each group, then merging into one cited report. |
| MCP tools / microservices | Plug-in search and analysis tools added without rewriting agents, with isolated scaling and failures. |
| Completeness vs. source quality | Two scores: did the answer cover all angles, and can each claim be traced to a named source. |
