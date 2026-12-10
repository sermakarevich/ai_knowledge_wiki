> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks — In Plain Language

## What is this about?

Imagine hiring a smart assistant who knows a little about everything
but has never learned your team's exact way of doing things.
That is today's AI agent: powerful, but missing specialist know-how.
An "Agent Skill" is like a short employee handbook for one kind of job.
It lives as ordinary files, with a required `SKILL.md` sheet plus
optional scripts and examples that tell the agent how to do the work.
Until now there was no standard test for whether these handbooks
actually help. SkillsBench is that test.
In plain numbers, the benchmark contains:

- 87 hands-on tasks across 8 job areas, from science to finance to coding
- expert-written Skills paired with each task
- automatic pass-or-fail checkers, so no human judge is needed
- 18 combinations of AI models and agent programs tested twice:
  once without Skills, once with Skills

The headline result: without Skills agents solve 33.9% of tasks,
with expert Skills they solve 50.5%. That is +16.6 percentage points,
or about one-quarter of the remaining failures fixed.

Every one of the 18 setups improved, but by very different amounts,
from +4.1 to +25.7 points. So Skills help broadly, but not equally.

## Why does it matter?

AI models are trained on public internet text. They miss the quiet,
specialist procedures experts use every day: which data source to trust,
which formula regulators expect, which file format a tool demands.

The usual fixes are expensive. Retraining a model for each specialty
costs a lot and makes it less general. Writing longer prompts helps
only for one question at a time.
Skills offer a middle path. They are cheap to write, easy to share,
and work across different models because they are just files.
If they work, a smaller, cheaper model with a good handbook can
match a larger, expensive model without one.
But the wider world already has about 2,014,000 such Skills floating
around, growing fast. Most were never tested.
Without a fair test, teams cannot know what to install, what to write,
or when a Skill will actually hurt.
SkillsBench matters because it replaces stories with measurement.
It asks the same task twice in the same container, changing only
whether the Skill is present. That paired difference is the Skill's
true contribution, not luck or a stronger computer.

## How does it work?

Think of each task as a sealed exam room.
Each room contains four things:

1. Instruction: what to produce, written for a skilled human.
2. Environment: a fresh computer container with data files.
3. Oracle: a known-good solution that must score 100%, kept hidden.
4. Verifier: automatic tests that give reward 1 for pass, 0 for fail.

The instruction never names the Skill. The agent must find and use it
on its own, just as a new hire must notice the handbook on the shelf.

There are three test conditions:

- A: no Skills, instruction alone, scored as rA
- B: expert Skills mounted in the room, scored as rB
- C: the agent writes its own Skills first, then solves, scored as rC

Skill value is the paired lift: curated lift = rB minus rA,
self-made lift = rC minus rA. Each task is run three times,
then averaged across all 87 tasks.

Building the exam was strict. From 400 ideas sent by 142 contributors,
only 87 passed. Checks required human-written instructions, working
oracles, no leaked answers inside Skills, and fewer than 10 focused
tests. Tasks range from under one hour for an expert to over four hours.

Results were checked with 95% confidence intervals, and costs,
tokens, and time were tracked. The whole setup runs on containers
with no internet, so results are repeatable.

## Where can this be used?

Use Skills where success depends on exact procedures, not general chat.
Best fits found in the test:

- science work like flood analysis, protein analysis, earthquake math
- security work like intrusion detection from logs
- finance work like reading SEC filings and comparing quarters
- office work like building Excel pivot tables with code
- factory scheduling with machine downtime rules

For example, one cache task jumped from 1.9% to 94.4% with Skills.
Intrusion detection jumped from 0% to 81.5%. Factory scheduling
jumped from 0% to 55.6%. The top 10 tasks gained +67.0 points on average.

Practical rules from the data:

- Keep it short: 1 to 3 Skills per task gained +18 to +19 points,
  while 4 or more gained only +10.1. Compact guides beat long manuals.
- Ship ready tools: include a script with safe defaults, name the one
  correct data source, spell out the exact file rule the checker wants.
- Add limits: say when not to use the Skill and offer a simple fallback.
- Remember the helper matters: the same model scored 60.8% in one
  harness and 52.8% in another. Test Skills in your own setup.

Avoid trusting self-written Skills alone. When agents wrote their own
packs, they scored 8 to 11 points worse than doing nothing, often
because they never opened the pack or locked in a confident mistake.

## Conclusions & takeaways

Skills work, but design decides how much.
Expert, focused Skills lift the fleet from 33.9% to 50.5% at roughly
the same time cost, and sometimes even save time by cutting search.
Small models with Skills can beat bigger models without them.

Three failure patterns explain the 13 tasks where Skills hurt:
too-heavy pipelines, overriding a better built-in habit, and pointing
at a tool the agent cannot debug. The fix is an explicit contract:
cost, when it applies, and a lightweight fallback.

Limits remain. Tests cover terminal computer work, not visual or
multi-agent jobs. Only high-quality Skills were tested, so average
internet Skills may help less. Longer context alone does not explain
the gain, but stronger length-matched controls are still needed.

The core lesson: do not ask "how smart is my agent?" Ask "how much
does this handbook help this agent on this job?" Paired testing
gives that answer, and good handbooks beat thick manuals.

## Jargon decoder

| Term | What it really means |
|---|---|
| Agent Skill | A reusable handbook for one kind of task, stored as files |
| SKILL.md | The required instruction sheet inside every Skill |
| Harness | The program that connects the model to files and tools |
| Paired evaluation | Same task run twice, only changing Skill access |
| Pass rate | Share of tasks fully passing all automatic checks |
| Normalized gain | Share of fixable failures that Skills actually fixed |
| Oracle | Hidden reference solution known to score 100% |
| Verifier | Automatic tests that give 1 for pass, 0 for fail |
| Invocation rate | How often the agent actually opened the Skill |
| Leakage audit | Check that the Skill does not hide the exact answer |
