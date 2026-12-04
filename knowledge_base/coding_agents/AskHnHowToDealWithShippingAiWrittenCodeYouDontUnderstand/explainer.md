> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Ask HN: How to deal with shipping AI-written code you don't understand? | Hacker News — In Plain Language

## What is this about?
This is a plain-language guide to a large Hacker News debate.
It started when a Meta engineer said shipping AI-written code feels like a black box.
He understands the high level, but not every detail.
He asked: how much understanding is enough before you ship?
The post drew 628 points and 766 comments, because many engineers feel the same pressure.
On one side, managers and velocity incentives push to merge fast.
On the other side, reviewers cannot read thousands of new lines per week.
Some just approve pull requests because they have to.
The thread asks whether to slow down, design first, or accept partial understanding.
The core split is simple: "you don't ship what you don't understand"
versus "nobody ever understood everything."
In the middle are practical workflows for staying safe without reading every line.
Examples include human-owned design, bite-sized jobs, and testing safety nets.
The debate also covers grief, burnout, and talk of leaving software for trades.
Others report optimism as solo builders using AI while keeping quality control.

## Why does it matter?
It matters because the person who merges the code still owns the outage.
You cannot fire the AI when something breaks at 2am.
Shipping code nobody understands raises real risks.
These include security holes, data loss, slow incident response, and tech debt.
A rare hallucinated bug can be far worse than ordinary human slop.
Examples discussed include a delete method that forgets its safety check
or code that adds an unwanted network call tests never catch.
Writing code also keeps deeper system knowledge fresh.
On mature systems, coding may be only 5-10% of the work,
but that small share keeps engineers grounded.
Give it away and teams lose tacit understanding that reviews cannot replace.
There is also an economic split.
For simple business CRUD apps, an agent fix may cost under 10 euros,
while a deep human review may cost 100 to 1,000 euros.
For money movement, accounts, migrations, and safety-critical paths,
the cost of being wrong is much higher than the cost of review.
Careers matter too: some fear lower-paid maintenance roles, deskilling,
or pressure to approve junk they did not write.

## How does it work?
The thread converges on control the system, not every line.
First, keep humans in charge of design.
Define abstractions, APIs, data models, and one-way doors up front.
Let the AI fill gaps inside that frame, in small one-module steps.
Second, make jobs reviewable.
Use bite-sized stories, 10-15 minutes of questions before saying "do it,"
small pull requests, and no AI commits without a human owner.
Third, judge code at its seams.
Check the public API, measured performance, contracts, tests,
failure modes, and observability instead of memorizing internals.
Fourth, replace line-by-line reading with layered checks.
Use guardrails for every feature plus verifiers for each feature,
typed constraints, linters, static analysis, tests, fuzzing,
mutation testing, canaries, feature flags, rollbacks, and staging soak.
Fifth, separate the writer from the checker.
Use one model to code and a different model to review adversarially.
Ask for assumption lists, docs, diagrams, and before/after proof.
Finally, match care to risk.
Understand the skeleton and critical data paths deeply.
Let replaceable "flesh" ship with tests and monitoring.
Keep irreversible changes, security paths, and schemas under human control.

## Where can this be used?
This approach applies anywhere teams ship AI-assisted software.
For side projects and throwaway scripts, quick functional tests may be enough.
For web front ends, many accept vibe-coded UI with visual checks and fast remakes.
For APIs and services, use specs, implementation plans, and end-to-end tests.
For databases and migrations, keep human-owned schemas and migration tests.
For infrastructure teams, rely on monitoring, alerts, backups, and rollbacks.
For regulated or safety-critical code, demand deeper review or formal proofs.
For large existing codebases, limit AI to one file or one folder per change.
For solo builders, this is a chance to build ambitious products cheaply
if quality, readability, and small scope stay non-negotiable.
For large companies, the same ideas become rate limits, design docs,
architecture gates, two approvals, and per-bug-class rules.
The pattern travels: scope it small, prove it works, monitor it live.

## Conclusions & takeaways
Do not knowingly ship code you cannot defend, especially where harm is high.
If you merge it, you own it, even if an agent wrote it.
Design first, then let AI implement inside clear boundaries.
Keep changes small, tested, observable, and reversible.
Review decisions and seams, not just file diffs.
Separate code-writing from test-writing and reviewing.
Use different models, fuzzing, mutation testing, and production checks.
Expect AI to follow herd patterns and undermine details unless guided.
Tight feedback loops work for CRUD; novel or long-training work needs more help.
Tests alone do not prove security, performance, or good design.
Externalize memory into docs, runbooks, specs, and living API notes.
When in doubt, slow the rollout, read deeper, or refuse the change.
Quality remains the human edge; speed without understanding borrows against the future.

## Jargon decoder
| Term | What it means in plain language |
|---|---|
| Black box | Code you use without knowing exactly how it works inside. |
| Tacit knowledge | Know-how you gain by doing the work, hard to write down. |
| Guardrails | Automatic checks that apply to every change, like linters. |
| Verifiers | Checks made for one feature, like its unit or integration tests. |
| YOLO merge | Approving code from its title alone without reading it. |
| Slop | Fast, messy AI output that works on the surface but rots later. |
| Mutation testing | Breaking code on purpose to see if tests catch the break. |
| Fuzzing | Throwing random or strange inputs at code to find crashes. |
| Tech debt | Shortcuts today that make changes slower and riskier tomorrow. |
| Blast radius | How much damage a failure can cause if it goes wrong. |
