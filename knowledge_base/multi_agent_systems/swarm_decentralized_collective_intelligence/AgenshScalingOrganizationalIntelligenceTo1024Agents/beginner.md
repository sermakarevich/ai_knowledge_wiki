> [[index|Wiki]] | [[summary|Summary]]

# Agensh: Scaling Organizational Intelligence to 1,024 Agents — Beginner

This guide explains the paper in plain words.
It is for a first-time reader.
Each sentence holds one idea.

## What is this about?

An agent is a computer program that does a small job on its own.
Agensh is a system that runs many agents at the same time.
It can run up to 1,024 agents at once.
There is no central boss in this system.
A boss here means one program that tells all others what to do.
Each agent picks its own small job.
Each agent also checks its own work.
Agents share what they learn with all other agents.
They store all finished work in one shared place.
The paper tests this system by rebuilding known programs.
The agents must rebuild the programs from observed behavior.
They get six hours for each test.
They have no internet access during the test.
The test score is the share of hidden checks that pass.
More agents led to higher scores in these tests.
More agents also reached good scores in less time.
The agents also split duties on their own as teams grew.

## Why does it matter?

One agent can only do one thing at a time.
One agent can only hold a limited amount of text at once.
So one agent is slow on very large programs.
Many past systems use one boss program plus many helpers.
The boss plans the work for all helpers.
The boss also joins all finished pieces.
But the boss can only handle so much work at once.
So the boss itself becomes slow when the team grows.
Agensh removes the boss.
Each agent plans its own small job.
This lets the team grow much larger.
Large teams can finish large rebuilds faster.
This matters when time is fixed and short.
The test gave each team only six hours.
Teams of 128 agents scored higher than one agent.
A team of 1,024 agents scored highest on one test.
The mean score rose from 19.31% to 28.78% from 1 to 128 agents.
On one program the score rose from 33.89% to 55.06% at 1,024 agents.
So agent count is a new way to gain better results.

## How does it work (in plain steps)?

Each agent repeats the same five steps.
Agents do not wait for each other between steps.
The steps are listed below.

1. Look at the shared goal and shared state.
2. Read what other agents have done.
3. Pick one small job to do next.
4. Tell all others that you picked this job.
5. Do the job with the tools you have.
6. Write down any useful fact you find.
7. Check your work against clear rules.
8. Fix your work until it passes the checks.
9. Add your finished work to the shared place.
10. Write a short note about what you changed.
11. Go back to step 1 and pick the next job.

Shared work is stored with a version control tool.
Version control means a record of every change over time.
Messages use one shared channel and private notes.
The shared channel holds news for the whole team.
A private note goes to one agent only.
Shared facts are stored as short typed notes.
The note types are OBSERVED, FACT, FAIL, CLAIM, and PATCH_SUMMARY.
Each agent sees new notes soon after they are written.
If two agents pick the same job, they talk and fix it.
If finished pieces clash, the agent updates and joins again.

## Where can this be used?

It can be used to rebuild a large program from scratch.
It can be used when a team has a fixed time limit.
It can be used to copy the behavior of a known tool.
The paper tests document tools and media tools.
It also tests science tools and code tools.
It can be used where many small jobs can run at once.
It can be used where workers must share facts fast.
It can be used where no single planner can guide all workers.
It needs a shared place for work and notes.
It needs clear checks to test each small job.

## Conclusions & takeaways

No central boss is needed for up to 1,024 agents.
Self picked jobs can still join into one shared result.
More agents gave better final scores in the tests.
More agents also reached good scores earlier.
Teams split duties on their own as size grew.
Small teams agreed on shared rules for joint work.
Larger teams set fixed review and join steps.
The largest team formed expert roles for review and repair.
Agent count is thus a path to faster and better results.
It may help other long tasks with hard time limits.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Agent | A computer program that does a small job on its own |
| Orchestrator | One central program that plans and hands out work |
| Shared workspace | One shared place that holds all team work |
| Message interface | The tool agents use to send news to each other |
| Shared context | The shared list of short facts and claims |
| CLAIM | A note that says which small job an agent took |
| PATCH_SUMMARY | A short note that says which files changed and why |
| Test-pass rate | The share of hidden checks that pass |
| ProgramBench | A test set where teams rebuild known programs |
| Merge | The act of adding one finished piece to the shared work |
