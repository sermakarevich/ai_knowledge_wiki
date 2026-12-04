> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# What Is Eval-Driven Development? How to Improve AI Agents — In Plain Language
## What is this about?
Eval-driven development (EDD) is a simple work habit for building AI agents.
The rule: decide what "good" means, write the test first, then build toward it.
Think of it like test-driven development for normal software,
but adapted for agents that give a different answer every time.
Instead of clicking around and guessing whether the agent got better,
you keep one fixed scoreboard and check every change against it.
The core loop has three steps:
- Define what good looks like for one behavior.
- Write the eval before you build.
- Make your change and compare experiments.
Each change to the agent gets its own experiment run,
so you can line up "before" and "after" side by side.
The running example is a company docs agent.
Today it searches internal docs or the web.
The team wants to add a tool that files IT tickets.
Before writing any code, the team writes down when a ticket should be filed,
when it should not, and what must keep working.
## Why does it matter?
Manually trying prompts stops working once an agent grows past a toy demo.
Without a fixed scoreboard, you cannot tell whether your latest tweak
helped or quietly broke something else.
Agents are harder to test than normal code for three plain reasons:
- The same question can get a different answer on each run.
- Two differently worded answers can both be right.
- The agent picks its own steps, and may take a wrong path yet land on a right answer.
That means a normal pass/fail unit test is too narrow.
You need evals that score whole runs across many examples.
EDD also protects what already works.
A fix for one case often breaks another,
and only per-example comparison catches that.
Automated evals matter more as you ship faster.
They stop untested changes from reaching users
and catch regressions before release.
Finally, production traffic always brings surprises your test set missed,
so live monitoring feeds new failures back into the dataset.
## How does it work?
Step 1 — define what good looks like, for one behavior at a time.
Pick a narrow target, such as "file a ticket only when the user reports something broken."
Write down four things:
- When the behavior should happen.
- What the agent should do.
- What the agent must not do.
- Which existing behaviors must keep working.
Make the rules sharp enough to score as pass or fail.
A narrow target keeps one change from muddying the effect of another.
Step 2 — write the eval before you build.
First build a dataset: a small set of test cases with inputs and expected answers.
The best inputs come from real agent runs, because users phrase things strangely.
Add cases that guard existing behavior, so breakage shows up.
Then stretch coverage synthetically — for example, ask an LLM to rewrite
examples as angrier messages and check the agent still picks the right tool.
Next write the scorer.
Use a plain code check when the answer is clear-cut
(for example, "did it call the right tool?").
Use an LLM judge when the answer needs judgment
(for example, "was this reply correct and helpful?").
Then run a baseline before changing anything.
The new ticket cases should fail because the tool does not exist yet,
and the old cases record what already works.
Step 3 — make your change and compare.
Build the change, run the same eval, and compare the two experiments example by example.
Watch the average score, but more importantly watch for regressions
where one fix breaks another case.
When something fails, open the trace:
the step-by-step record of model calls and tool calls.
In the example, the new tool's description said "VPN and laptop issues,"
so every VPN question filed a ticket; narrowing the description fixed it.
Guard against overfitting with a held-out set you do not look at while tuning.
A perfect score on a tiny set can hide brittleness on new phrasings.
Once the loop works, automate it:
- Fast code checks run on every pull request and can block a bad merge.
- Slower LLM-judge evals run nightly or before a release.
- Live traffic is scored with online evaluators, human review queues, and dashboards.
## Where can this be used?
- Support bots, docs assistants, coding agents, and ticket-filing helpers.
- Any project where prompt tweaks feel random
and nobody can say whether the agent improved this week.
- Any workflow where one fix keeps breaking something else,
such as tool choice (search docs vs. file a ticket).
- Any CI setup where evals sit next to code (pytest or Vitest)
and block a bad merge before users see it.
- Any production agent where live runs need scoring, human spot-checks,
and dashboards tracking score, cost, and latency over time.
- Any benchmark-style effort, such as tuning an agent against a sandbox suite,
where tasks and grading scripts are written first
and experiments are compared the same way.
## Conclusions & takeaways
- Write the failing eval first; if it passes before you build, it proves nothing.
- Work on one behavior at a time so one change does not muddy another.
- Judge every change experiment-vs-experiment and read per-example results.
- Averages alone hide breakage — one broken case can hide behind a higher mean.
- Tie each eval to a real change: a feature about to ship or a failure you saw.
- Match eval speed to the workflow: fast checks gate merges, slow judges run later.
- Check your LLM judge against human scores first, ask narrow questions,
and prefer pass/fail over a fuzzy 1-to-10 scale.
- Keep feeding production failures back into the dataset
so coverage grows with real use.
## Jargon decoder
| Term | What it means in plain language |
| --- | --- |
| Eval | A fixed test that scores how the agent behaved on a set of examples. |
| Dataset / example | The test set: a list of inputs plus the expected answer or action. |
| Evaluator / judge | The scorer: plain code for clear-cut checks, an LLM judge for fuzzy ones. |
| LLM-as-a-judge | Asking another AI model to grade the agent's answer when rules alone cannot. |
| Experiment | One full run of the agent over the dataset, saved so versions can be compared. |
| Trace | The step-by-step receipt of one run: every model call and tool call. |
| Hill-climbing | Repeating evaluate, compare, and adjust until the score clearly improves. |
| Regression | A fix that helps one case but breaks one that used to work. |
| Held-out set | Extra test cases hidden during tuning, used to check for overfitting. |
| Online evaluator | A scorer that grades live user traffic as it arrives. |
| Annotation queue | A to-do list where people hand-check flagged runs. |
| Dashboard | A chart tracking eval scores, cost, and latency over time. |
