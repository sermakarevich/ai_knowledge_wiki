> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# SkillJuror: Measuring How Agent Skill Organization Changes Runtime Behavior — In Plain Language

## What is this about?

Imagine you give an AI assistant the same instruction manual, but in two different layouts.
One version is a single long document with everything packed together.
The other is a short front page that says: "start here, then open the exact helper file you need, when you need it."
The words and tools are the same. Only the organization is different.
SkillJuror asks a simple question: does that reorganization, by itself, change how the AI behaves?
The study compares two layouts for the same task knowledge:
- **Flat Baseline:** everything folded into one big self-contained instruction.
- **Progressive Disclosure:** a short entry page that points to supporting files, examples, and helper scripts on demand.
To make the comparison fair, the authors rebuild both versions from the same source material, check carefully that nothing important was added or lost, and then run the same AI agent many times under identical conditions.
The headline result comes from 82 tasks, each tried 5 times per layout:
- 410 trials with the flat layout, 410 with Progressive Disclosure.
- Progressive Disclosure wins by 17 extra successful trials, about +4.1%.
- But the bigger change is in behavior: the agent opens many more files (1.18 vs 3.85 different resources per run) and turns more of what it reads into useful work (1.33 vs 3.92 effective uses per run).
In short: same knowledge, different folder structure, noticeably different behavior, modestly different final score.

## Why does it matter?

Most earlier tests ask: "does giving the AI a skill manual help at all?"
SkillJuror points out that this mixes two things together: how good the information is, and how well it is organized. A manual can win because it knows more, or simply because it is easier to navigate.
That matters for anyone who writes instructions, tools, or documentation for AI agents:
- If layout alone changes behavior, writing better manuals is not only about adding facts. It is also about routing: where the agent starts, what it sees first, and when it opens details.
- Final pass-or-fail scores hide the story. Two layouts can get similar scores while the agent works in completely different ways.
- Small layout choices can compound. Opening the right helper at the right moment can fix a bug; opening too many files can waste time or break a fragile output format.
SkillJuror therefore treats skill layout as a control knob for agent behavior, not just cosmetic formatting.

## How does it work?

Think of it as a controlled taste test with three stages.
**1. Build two matched versions.**
For each task, the team first flattens the original materials into one clean flat Baseline file. Then they reorganize that Baseline into a Progressive Disclosure bundle: short front page plus separate reference and script files.
Building the second version from the first is deliberate. It keeps wording, tools, requirements, and output rules as close as possible, so later differences can be read as effects of organization.
**2. Check that meaning was preserved.**
Every pair goes through three layers of checking: automatic layout checks, rule-based meaning checks, and human review for flagged cases.
Out of 88 tasks and 968 checklist items, only 3 needed human adjudication, and all were resolved. Six tricky tasks were dropped before the main run, leaving 82 tasks for the headline comparison.
**3. Run the same race many times and watch the replay.**
Each task is run 5 times with no manual, 5 times with the flat manual, and 5 times with the on-demand manual: 1,230 runs in total, same sandbox, same model, same time limits.
The team does not only count wins. They measure four things: did it finish, how much time and money did it cost, did the agent actually use the manual as intended, and did reading turn into useful local work.
That last measure is called Effective Resource Uptake. Opening a file does not count. Using what was inside to implement, test, fix, or correctly diagnose a blocker does count.
The trajectory data shows the mechanism: with Progressive Disclosure, agents check the manual later in the task, return to it more often, and convert more reads into fixes and checks.

## Where can this be used?

Use the short-front-page style when the task rewards exploration and repair:
- Code reproduction, bug fixing, and software tests with fast feedback.
- System diagnosis where the agent can try something, see an error, open the relevant reference, and try again.
- Any workflow where helpers, examples, and troubleshooting guides are genuinely actionable during the task.
Prefer a single centralized document when the task is constraint-bound:
- Scientific calculations with tight numeric tolerances.
- Exact file, table, or schema outputs where one missed limit breaks success.
- Long artifact pipelines where spreading details across files adds path errors, extra steps, and copy mistakes.
The paper's case studies make this concrete. One coding task jumps from 0 out of 5 wins to 5 out of 5 because the on-demand guide leads straight to the right test loop. One planet-period task drops from 5 out of 5 to 3 out of 5 despite busy local work, because the final number misses a strict tolerance. One video task keeps running but loses strict wins while the agent gets tangled fixing helper paths.
The practical rule: organize for actionable routing, not just brevity. Keep the front page lean, but always say exactly which file to open, when, and why — especially at moments of friction.

## Conclusions & takeaways

- Same content, different layout, different behavior. Organization is an active intervention, not passive documentation.
- The headline outcome gain is real but modest: +17 of 410 trials, with 23 tasks better, 44 tied, and 15 worse for Progressive Disclosure.
- The behavior change is large and comes first: more files touched, more mid- and late-task manual use, and roughly triple the effective uptake.
- Whether extra uptake becomes extra wins depends on the task boundary. Fluid, feedback-rich tasks convert it into wins; rigid numeric or exact schema tasks often do not.
- Simply flattening the original layout does not reproduce the gain, which supports routing — guiding the agent to the right resource at the right time — as the explanation, not length alone.
- For future benchmarks: pair final scores with trajectory evidence, or you will miss how layout reshapes search, repair, and tool use before it ever shows up in the scoreboard.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Agent Skill | A folder of instructions, examples, and helper scripts an AI agent can read and run while doing a task. |
| Progressive Disclosure | A short front page plus separate on-demand files: read a little first, open details only when needed. |
| Flat Baseline | The same knowledge packed into one long self-contained instruction file. |
| Trajectory | The step-by-step replay of what the agent did: what it read, ran, checked, and fixed. |
| Verifier | The automatic grader that decides whether a run truly solved the task. |
| Strict pass | A full win: the grader gives a perfect score, not partial credit. |
| Fanout | How many different skill files the agent touches in one run. |
| Effective Resource Uptake (ERU) | A read that turned into real work: used to build, test, fix, or correctly explain a blocker. |
| Yield-normalized cost | Total time or money across all tries, divided by the number of full wins. |
| Harness | The fixed sandbox, agent software, model, and time limits used so every layout faces the same race. |
