> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Flow: Modularized Agentic Workflow Automation — In Plain Language

## What is this about?

Imagine hiring a team of AI assistants to build a conference website, a board game, or a set of lecture slides. The usual way is a fixed assembly line: one assistant finishes, hands work to the next, and so on. If one step fails, the whole line stalls.

Flow runs that team differently. It draws the whole job as a map of small tasks with arrows showing which tasks must wait for which others. Tasks that do not depend on each other run at the same time, each handled by its own AI assistant.

The key trick is that the map is not fixed. An AI supervisor watches progress and redraws the map whenever something finishes, fails, or turns out missing. That lets the team recover from mistakes without starting over.

In short: split big work into small independent pieces, run as many in parallel as possible, and keep fixing the plan while work runs.

The paper compares this against three well-known setups. MetaGPT follows strict standard procedures with preset managers and engineers. CAMEL pairs exactly two agents in a long dialogue. AutoGen invents its own roster of agents but marches them through in list order. Flow is the only one of the four designed from the start for concurrent steps plus mid-run repair.

## Why does it matter?

Fixed step-by-step AI teams have three problems. First, they are slow: even unrelated tasks are forced to wait in line. Second, they are fragile: one bad step poisons everything downstream. Third, popular frameworks lock in roles and order up front.

MetaGPT assigns fixed roles like product manager and engineer. CAMEL uses just two agents talking back and forth. AutoGen creates agents automatically but still runs them one by one.

Flow attacks all three at once. Fewer waiting lines means faster results. Fewer tangled links means one failure harms less. Live replanning means the team can add a fix-up task, drop a useless one, or reassign work when reality differs from the plan.

The paper backs this with a simple proof: add even one extra dependency and the expected number of finished tasks goes down. Keeping dependencies sparse directly improves the odds of finishing. In tests on websites, games, and slides, Flow averages about 93% success versus roughly 49–71% for older frameworks, plus higher scores from 50 human judges.

## How does it work?

Think of it as a to-do map with three habits: pick a good map, run everything ready, and redraw as needed.

First, brainstorm several maps and pick the best. The AI planner proposes multiple candidate maps listing subtasks, agents, and waiting lines. Flow scores each on parallelism (how much can run at once) and dependency tangle (how concentrated the links are). It picks the most parallel map, breaking ties by the least tangled one. At the start there is no ground truth to check, so this layout heuristic stands in for verification.

Second, run everything that is ready at the same time. Internally the map is a simple dictionary, one entry per task with status, stored output, count of unfinished parents, children, and agent. That converts cleanly to JSON, which language models read well. Any task with zero unfinished parents may start. If two ready tasks need the same specialist, Flow clones that specialist so neither queues.

Third, check, double-check, and redraw. After each task finishes, a supervisor prompt reviews completed outputs for detail and relevance, then audits the whole map for gaps, redundancies, bad links, or bottlenecks. It may clarify, add, remove, or rewire tasks for more parallelism. If nothing needs changing it returns an empty update to save tokens. Experiments use the cautious variant — wait for running tasks to finish before redrawing — saving model calls at some time cost.

Verification is deliberately redundant. Flow trusts neither a bare "done" flag nor a parent counter alone: it asks the model whether every requirement of the subtask is truly fulfilled. That second opinion catches misreported completions and odd system glitches before they spread.

There is also a speed-versus-safety dial. Redrawing the instant any task finishes is fastest but can waste calls on soon-obsolete plans. Waiting for the whole running batch, the paper's choice, is calmer and cheaper. Either way the selection rule stays the same: most parallel wins, least tangled breaks ties.

Example: after "define website structure" finishes, CSS work is rewired onto the new HTML skeleton. In a game project with two empty outputs, Flow inserts replacements such as a UI redesign and an AI rewrite.

## Where can this be used?

Any project that splits into semi-independent chunks benefits: website and app building (pages, styles, schedules, maps, forms in parallel), game and software prototyping (rules, logic, AI opponent, interface, testing overlapping), and document or slide generation (motivation, problem, explanation, equations drafted side by side, then compiled).

It also fits any AI-agent setup where failures are likely. In masking tests that deliberately blank out task outputs, Flow with updating still succeeds 87–93% of the time versus 0–67% without updating. Cost-aware teams get a knob: skip updating for the fastest runs on simple jobs, enable it for harder jobs. The pattern held for both GPT-3.5-Turbo and the stronger GPT-4o-mini.

It fits less well when tasks are inherently one-at-a-time, when history grows too long for the supervisor's global view, or when extra model calls for replanning are unaffordable.

Speed measurements sharpen the picture. Without updating, Flow is the fastest framework in every tested combination of model and task — for example well under half the time of the slowest baseline on website jobs. Turning updates on adds overhead everywhere, sometimes substantially, which is exactly the adaptability-versus-efficiency bargain the paper names. Even so, Flow with updates usually remains faster than the older frameworks.

## Conclusions & takeaways

- Draw AI teamwork as a task map, not a fixed assembly line.
- Prefer maps with many parallel paths and few tangled links.
- Store the map in a simple model-readable form with clear ready signals.
- Supervise continuously: verify outputs, then fix the map locally.
- Small local fixes beat full restarts when modules stay independent.
- Expect a trade-off: live updates cost time but greatly raise resilience.
- Limits: the best-looking map is still not provably optimal, and global review struggles with very long histories.

One sentence to remember: keep tasks small, independent, and parallel, and let an overseer quietly redraw the plan whenever reality intrudes.

Future work points the same way: a model trained specifically to manage workflows, plus narrower scoped reviews instead of one giant global view, could push speed and scale further.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| AOV graph | To-do map where each dot is a task and each arrow means "wait for that first" |
| DAG | A map with no loops, so work can never circle back to its start |
| Modularity | Splitting work so each piece can change or fail without breaking the rest |
| Parallelism | How many tasks can safely run at the same time |
| Dependency complexity | How tangled the waiting lines are; spread-out links beat one overloaded hub |
| Topological sort | Lining tasks up so each comes after the ones it waits for |
| Agent cloning | Copying a specialist so two ready tasks need not queue for one helper |
| Dynamic updating | Redrawing the to-do map mid-project when tasks finish or fail |
| Masking experiment | Deliberately erasing outputs to test whether the system recovers |
| Human rating | Scores from 50 people ranking which system's output they liked best |
| Trade-off | Gaining resilience by paying extra time or model calls |
