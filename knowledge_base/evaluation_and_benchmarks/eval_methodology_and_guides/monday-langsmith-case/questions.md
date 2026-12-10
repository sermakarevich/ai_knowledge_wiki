---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: monday Service + LangSmith: Building a Code-First Evaluation Strategy from Day 1

### Q1. What is monday Service's AI workforce and why did evaluation become a Day 0 requirement?
> [!tip]- Answer
> monday Service is an AI-native Enterprise Service Management platform whose customizable workforce is a LangGraph-based ReAct agent that resolves inquiries using each customer's own KB articles and tools. Because each ReAct reasoning step depends on the last, a minor prompt or tool-call deviation can cascade into a very different and incorrect outcome, so the team made evals a Day 0 requirement to catch quality issues before users do. See [[wiki/01-code-first-evaluation-strategy-from-day-1|Code-First Evaluation Strategy from Day 1]].

### Q2. What are the two pillars of monday's evaluation framework and what does each cover?
> [!tip]- Answer
> Offline Evaluations act as the Safety Net, a unit-test-like layer running the agent against curated golden datasets to check core logic and edge cases so a prompt tweak does not silently break other tasks. Online Evaluations act as the Monitor, continuously scoring real production performance from an end-to-end business perspective such as Automated Resolution and Containment rates. See [[wiki/01-code-first-evaluation-strategy-from-day-1|Code-First Evaluation Strategy from Day 1]].

### Q3. What did monday's first offline evaluation suite look like?
> [!tip]- Answer
> The team started with about 30 real sanitized resolved IT tickets from its internal help desk covering Access and Identity, VPN and connectivity, and Device and OS support. Checks were deliberately simple: deterministic smoke tests for runtime health, output shape, session persistence, and tool sanity, plus one off-the-shelf OpenEvals Correctness LLM-as-judge comparing responses to the resolved-ticket references. See [[wiki/01-code-first-evaluation-strategy-from-day-1|Code-First Evaluation Strategy from Day 1]].

### Q4. How did monday's offline checks expand, and how does the Vitest plus parallelism setup keep them fast?
> [!tip]- Answer
> From one correctness score the suite grew to KB grounding and citations, conflict handling, guardrails, KB usage timing, and guardrail ordering, using LangSmith prebuilt checks, OpenEvals, and AgentEvals trajectory judges. The layer runs on the LangSmith Vitest integration where each CI run logs as a distinct experiment and each suite is a dataset, with Vitest pool forks for CPU-bound sharding plus ls.describe.concurrent for I/O-bound LLM overlap, cutting 20-ticket runs from 162.35s to 18.60s. See [[wiki/01-code-first-evaluation-strategy-from-day-1|Code-First Evaluation Strategy from Day 1]].

### Q5. Why does monday score whole multi-turn trajectories online, and how is the setup controlled?
> [!tip]- Answer
> Offline evals are static snapshots of synthetic or sanitized examples, so online evals run on real production traces in real time to capture production unpredictability. Because success means guiding the user to resolution over several turns, LangSmith's Multi-Turn Evaluator grades the whole thread with custom LLM-as-judge prompts for satisfaction, tone, and goal resolution, using a custom inactivity window to mark sessions complete and a sampling rate to balance volume against LLM cost. See [[wiki/02-online-evaluations-the-monitor|Pillar B: Online Evaluations — "The Monitor"]].

### Q6. What is Evaluations as Code at monday and what did it unlock?
> [!tip]- Answer
> Judges moved into the repo as structured TypeScript objects, such as a MultiSignalEvaluationPrompt named conversation-analysis on gpt-5.2-pro with high reasoning effort extracting signals like human handoff and automated resolution, so they get version control, peer review, and CI/CD like production code. This unlocked refining prompts in AI IDEs like Cursor and Claude Code and writing offline evaluations for the judges before they touch production, aided by LangChain's Documentation MCP, LangSmith MCP, and LangChain Chat. See [[wiki/02-online-evaluations-the-monitor|Pillar B: Online Evaluations — "The Monitor"]].

### Q7. A team shipping its first support agent can only build one eval layer this quarter and asks whether to start offline or online. What do you recommend and why?
> [!tip]- Answer
> Recommend starting with monday's offline safety net: a small golden dataset of resolved tickets with deterministic smoke checks plus one correctness judge, run in CI with parallelism so feedback stays fast. It catches regressions before users see them and builds the version-controlled judge habit, while online monitoring of whole production trajectories is added next once real traffic exists to grade. See [[wiki/02-online-evaluations-the-monitor|Pillar B: Online Evaluations — "The Monitor"]].
