> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Demystifying evals for AI agents \ Anthropic — In Plain Language

## What is this about?

Think of an AI agent as a new employee who can work on their own.
You give them a goal — "fix this bug", "refund this customer",
"research this market" — and they take many steps: read files,
click buttons, call tools, send messages.

An "eval" is a practice exam for that employee.
You give the agent a task in a safe practice room, watch what it does,
and score it automatically. No real customers are involved.

This guide explains how to build those practice exams well.
The core idea is simple: every test has three parts.

1. A clear task with a definition of success.
2. A practice room that looks like real work.
3. A scoring rule that says pass or fail.

Because agents work over many steps, one small mistake early can
snowball into a big failure later. Evals catch that snowball before
real users feel it.

## Why does it matter?

Without practice exams, teams work like firefighters.
They only learn about problems when users complain.
They fix one bug, accidentally create another, and cannot tell
whether the agent really got better or worse.

That is painful for three reasons.

First, agents are unpredictable. The same task can pass once and
fail the next time, because the agent makes slightly different
choices each run. Gut feeling is not enough.

Second, change is constant. New AI models come out every few months.
Teams without evals need weeks of manual clicking to decide whether
to upgrade. Teams with evals press a button, get a score in hours,
and upgrade in days.

Third, evals pay you back over time. Once the tests exist, you get
free measurements on every run: how slow the agent is, how much it
costs per task, how often it errors. They also force everyone to
agree on what "good" means, instead of arguing from different guesses.

In short: evals turn "the agent feels worse" into a number you can
act on, and turn past failures into protection against future ones.

## How does it work?

A single test works like a school lab experiment.

You set up a starting situation, let the agent work, then check the
result. You save the full recording — every message, tool call, and
thought — so you can replay what happened.

There are three kinds of scoring rules, and strong teams combine them.

- Strict checks: fast, cheap, exact. Did the code pass the tests?
  Did the refund appear in the database? Did it finish in 10 steps?
- AI judges: flexible. Another AI reads the work with a scorecard
  and answers: was it polite, complete, well-explained?
- Human judges: slow but most trusted. Real experts spot-check hard
  or sensitive cases and teach the AI judges what "good" looks like.

Teams keep two kinds of test suites.

- Learning tests start hard, with a low score. They ask: what can
  the agent do at all? They give the team a hill to climb.
- Safety-net tests should almost always pass. They ask: did we break
  something that used to work? A drop here means something regressed.

Because agents are a bit random, teams run each task many times.
Two numbers help read the results: one rewards "at least one win in
many tries" for creative tools, the other rewards "wins every single
time" for customer-facing jobs where reliability matters.

To start from zero, the recipe is practical.

- Begin early with 20 to 50 small tasks taken from real failures.
- Borrow from what you already check by hand: bug reports and
  support tickets, ranked by user pain.
- Write each task so clearly that two experts would grade it the
  same way, and keep a known-good answer that passes.
- Test both sides of a behavior, so you do not over-fix one side.
- Run each try in a fresh, clean room that resembles production.
- Score the result, not the exact path. Give partial credit for
  multi-step jobs. Read many recordings to make sure failures feel fair.
- Keep tests fresh. A test everyone passes only guards against
  breakage; it no longer shows how to improve.

Evals are one safety layer among several. The best teams stack them
like slices of Swiss cheese: automated tests before launch, live
monitoring after launch, careful A/B comparisons, user feedback,
weekly reading of conversations, and occasional deep human studies.

## Where can this be used?

The same pattern fits any agent that does multi-step work.

- Coding helpers: can it fix a reported bug without breaking old tests?
  Can it set up a project from the command line from start to finish?
- Support and sales chat: did it resolve the ticket, stay within the
  refund limit, verify identity, and sound respectful in under 10 turns?
- Research helpers: are claims backed by sources, are key facts covered,
  are sources trustworthy, and are hard facts exactly right?
- Computer helpers: can it complete a browser or desktop job — place
  the order, update the file, change the setting — verified in the real
  system, not just by showing a success screen?

Beyond those four, any team shipping an agent — video editing, shopping,
travel booking, office automation — can use evals to define success
upfront, upgrade models with confidence, and share a common quality
score between product and engineering.

## Conclusions & takeaways

No single test catches every failure. Stack several methods so what
slips through one layer is caught by the next.

Start small and early. Do not wait for a perfect suite. Turn each real
failure you see into a test, make success unmistakable, score results
not paths, and read the recordings.

Treat evals as a living asset, not a one-time chore. Review them, retire
saturated ones to safety-net duty, and write new hard tests before you
build new abilities. Failures become tests, tests prevent repeats, and
numbers replace guesswork — that loop compounds.

## Jargon decoder

| Term | What it means in plain language |
|------|---------------------------------|
| Eval | An automatic practice test: give the agent input, score its output |
| Task | One test question with clear starting point and success rule |
| Trial | One attempt at a task; run many because results vary |
| Grader | The scoring rule that decides pass or fail |
| Transcript | The full replay: messages, tool calls, and steps the agent took |
| Outcome | The final real result, e.g. order placed in the database |
| Harness | The practice room and machinery that runs tests and adds up scores |
| Capability eval | A hard test that shows what the agent can learn to do |
| Regression eval | An easy safety-net test that shows nothing old broke |
| Pass@k | Chance of at least one win in k tries; higher is more creative |
| Pass^k | Chance of winning all k tries; higher is more reliable |
| Swiss Cheese Model | Stacking many imperfect safety layers so holes do not line up |
