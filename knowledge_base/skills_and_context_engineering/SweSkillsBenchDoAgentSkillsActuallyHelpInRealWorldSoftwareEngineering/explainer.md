> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# SWE-Skills-Bench: Do Agent Skills Actually Help in Real-World Software Engineering? — In Plain Language

## What is this about?

Imagine you hire an assistant to fix a bug in a big, messy codebase.
You hand them a cheat sheet: "here is how we do deployments,"
"here is how we calculate financial risk," "here is our testing routine."
That cheat sheet is what the AI world calls an **agent skill**:
a short markdown document with instructions, examples, and conventions
that gets pasted into the AI's working memory before it starts coding.

People got very excited about cheat sheets. Over 84,000 public skills
were created in just 136 days, and teams started assuming that adding
more skills automatically makes their coding agent smarter.

This work asks a blunt question: does the cheat sheet actually help
the agent finish real programming jobs?

To answer it, the authors built **SWE-Skills-Bench**: 49 real public
software-engineering skills, each paired with a real GitHub project
frozen at a fixed commit, plus plain written requirements with clear
pass/fail acceptance criteria. That gives about 565 realistic tasks
(roughly 11 per skill) across six areas like DevOps, API development,
data science, monitoring, testing, and developer tools.

## Why does it matter?

Before this bench, nobody had measured the payoff of these cheat sheets
on realistic end-to-end coding work.

Older tests miss the point. SWE-Bench Verified (500 tasks) and
TerminalBench (200 tasks) use real projects but never test skills.
HumanEval (164 puzzles) tests tiny isolated functions, not whole repos.
SkillsBench does test skills, but software engineering is only 16 of
its 84 tasks, and it is not built around "did you satisfy the written
requirements in a real repo."

Without a fair test, teams risk cargo-culting: copying popular skills
into every project, paying extra computer costs, and sometimes even
making the agent worse — without knowing it.

This bench gives a simple, honest comparison for each skill: run the
same agent on the same tasks twice, once with the cheat sheet and once
without, and grade both runs with the same deterministic tests.
No AI judge, no vibes — just "did the code pass the tests."

## How does it work?

Think of it as a careful kitchen experiment. Same recipe, same oven,
two attempts: one with the extra spice mix, one without. Then taste both.

**Step 1 — Pick the cheat sheets to test.**
Start from 84,192 public skills. Keep only six software-relevant
categories, drop vague or artistic skills, and drop repos too huge
or expensive to set up. You are left with 49 testable skills:
13 for deployment and DevOps, 12 for monitoring, 10 for APIs,
9 for data science, 4 for security and testing, 1 for developer tools.

**Step 2 — Build realistic jobs for each skill.**
For each skill, find a matching open-source project, freeze it at one
commit, and pack it in a Docker container so anyone can rerun it.
Then write a requirement document with four fixed parts:
Background (what is this about), Requirement (what to build),
File Operations (which files to touch), and Acceptance Criteria
(how we will know it worked).

Crucially, the requirement never mentions the skill. The skill is only
"physically" present or absent: copied into the agent folder in the
with-skill run, deleted in the without-skill run. The agent must
discover it on its own.

**Step 3 — Turn words into automatic tests.**
Every acceptance criterion becomes a pytest test file, written from a
fixed "professional test engineer" template: list what is testable,
cover normal and edge cases, run the code and check real outputs —
never just search for keywords. Each test links back to one requirement.

**Step 4 — Score the difference.**
Run Claude Code with Claude Haiku 4.5 on every task twice.
For each skill, record the pass rate with the skill (Pass+) and without
it (Pass-), the gain Delta = Pass+ minus Pass-, the average token bill
with and without the skill, the overhead ratio (how much extra reading
and writing the skill caused), and a cost-efficiency score
(gain divided by overhead).

A positive Delta means the cheat sheet helped. Zero means irrelevant.
Negative means it got in the way.

## Where can this be used?

This is a measuring tape, not a product. Use it wherever someone claims
"our skill pack makes coding agents better":

- **Skill authors:** test your new DevOps, API, or data skill before
  publishing. If your Delta is zero and your overhead is +200%, rewrite it.
- **Platform teams:** decide which of your 50 company cheat sheets are
  worth loading by default, and which only bloat the prompt.
- **Agent builders:** check whether a new model or framework still needs
  a skill, or has already learned that knowledge during training.
- **Researchers:** extend the same recipe to more models, more agent
  frameworks like SWE-agent or OpenHands, and to harder setups where the
  agent must pick the right skill from a big library instead of getting
  the perfect one pre-installed.
- **Teachers and tech leads:** show a concrete example (the PyTorch
  unsigned-integer task, the Linkerd networking task) of what a good
  requirement plus automatic test looks like.

In short: any place you choose, buy, or write guidance documents for a
coding agent, run this kind of paired test first.

## Conclusions & takeaways

The headline is humbling: on average, cheat sheets barely move the needle.

Across 565 tasks, the pass rate rose from 89.8% to 91.0% — a gain of
only 1.2 percentage points — while the token bill rose 10.5% on average.
39 of 49 skills (about 80%) changed nothing at all: 24 were already
perfect without help, and 15 were stuck on harder reasoning or setup
problems that a document could not fix.

Only 7 skills helped meaningfully (+7% to +30%). The star was a finance
formulas skill (+30% and even 35% cheaper), plus GitLab CI patterns,
search and tracing helpers, and a test-driven checklist.
Three skills hurt (−9% to −10%) because their concrete examples taught
outdated values — e.g., copying an old Linkerd version number and a
nonexistent config field, then adding an unasked-for firewall rule.

The lesson: skills are a narrow tool, not a magic upgrade. Prefer short,
abstract guidance ("check these edge cases") over long, opinionated
templates with hard-coded version numbers. And always measure gain
against token cost, because a skill can quietly double your bill while
changing nothing.

## Jargon decoder

| Term | What it really means |
|---|---|
| Agent skill | A cheat-sheet document with steps, rules, and examples pasted into the AI's memory before it works |
| Requirement-driven verification | Grading by "did it do what the written spec asked," checked with runnable tests |
| Paired evaluation | Running the same job twice — with and without the cheat sheet — and comparing scores |
| Pass rate (Pass+ / Pass-) | Share of tasks solved with (+) versus without (−) the skill |
| Skill utility Delta | The difference in pass rates; positive helps, zero does nothing, negative harms |
| Token overhead | How much more reading and writing the AI did because the skill was added |
| Cost efficiency | Gain per unit of extra cost; high is good, negative means pain without gain |
| Context interference | When extra instructions distract or mislead the AI instead of helping |
| Fixed-commit repo | A project frozen at one exact version so every rerun starts identically |
| Deterministic verifier | An automatic test with the same answer every time, no AI opinion involved |
