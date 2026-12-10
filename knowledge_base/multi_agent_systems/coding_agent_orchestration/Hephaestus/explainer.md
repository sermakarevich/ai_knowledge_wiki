> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Ido-Levi/Hephaestus — In Plain Language

## What is this about?

Hephaestus is a system for letting teams of AI coding agents build software together.

Think of it like a smart project manager for AI workers. You give it a big job —
"build me a web app with login and a database" or "fix this bug" — and it breaks
the job into pieces, hands each piece to a separate AI agent, and keeps track
of everything on a shared to-do board.

Its big idea is simple: instead of writing out every step and every backup plan
in advance, you define a few kinds of work — roughly "think," "build," and "check" —
and let the agents invent new tasks as they discover new needs.

For example, a testing agent that notices a slow database query can create a new
"investigate this speedup" task for someone else, while it keeps doing its own test.
Nobody had to predict that branch ahead of time. The plan grows like a tree,
shaped by what the agents actually find.

Out of the box it ships with five ready-made workflows: building software from
a requirements document, fixing bugs, adding features, writing documentation,
and scanning a codebase to learn how it works.

## Why does it matter?

Normal automation breaks when reality surprises it.

The usual way to run AI agents is to script every path: do A, then B, and if C
happens do D. That works for small, predictable jobs. It falls apart for big
software jobs, where one test can reveal a bug, a security hole, or a speedup
nobody expected.

Hephaestus matters because it handles surprises without falling apart.

It gives just enough structure — clear job descriptions, a shared ticket board,
a definition of "done," and automatic supervisors — so agents do not duplicate
each other or wander off. But it leaves the details open, so agents can react
to discoveries in real time.

The result is less babysitting. A human does not have to re-plan the project
every time a test fails or an optimization appears. The system branches, retries,
and re-checks on its own, while the human watches progress on a live dashboard.

## How does it work?

In plain terms, the loop looks like this.

First, you pick a workflow and fill in a short form. For a new app that might be
a product description; for a bug fix it is a bug report with severity and steps
to reproduce.

Second, the system creates the first task — usually an analysis task — and starts
an AI worker for it. Each worker runs in its own isolated copy of the code
(a git worktree) inside its own terminal session, so workers do not step on
each other's files.

Third, workers talk to the system through a central server. They create tasks,
update status, save notes to shared memory, and link their code changes to tickets.
Tickets live on a Kanban board — columns like Backlog, Building, Verifying, Done —
with rules about what can block what.

Fourth, two kinds of watchers keep things healthy. A Guardian watches each agent's
trail and nudges or restarts it if it gets stuck, drifts off-task, or repeats
errors. A Conductor watches the whole team for duplicated work, confusion, or
jobs that should stop.

Fifth, checking is built in, not bolted on. Validation tasks run file checks,
commands, and tests, or ask a separate reviewer agent to approve the work. A failed
check sends the ticket back for another fix-and-retest round. Only passing work
gets merged back into the main code.

Underneath, shared memory stores lessons and codebase facts in a searchable
database, so later agents benefit from what earlier ones learned. A web dashboard
shows tasks, agents, tickets, memories, and live output as it happens.

## Where can this be used?

The five bundled workflows point at everyday software chores.

Building a small product from a short spec is the showcase: one analysis step fans
out into several parallel builds — login, API, frontend, database, background jobs —
then testing spins off fixes and improvements until the result passes.

Fixing bugs systematically is another fit: reproduce the bug, apply a minimal fix
with a regression test, then verify. If verification fails, the ticket loops back
for another fix instead of being forgotten.

Adding features to an existing project works the same way: split the feature into
a few linked work items, build them in order, test each one, and catch regressions.

Writing documentation and indexing an unfamiliar codebase are quieter uses.
The system can scan a repository, save what each part does into memory, then use
that memory to write guides one page at a time.

In general, it fits any coding job where the steps cannot all be known upfront
and where parallel AI workers need shared context, visible progress, and
automatic quality checks.

## Conclusions & takeaways

Hephaestus is best understood as "planned work plus room to improvise."

Structure lives in phases, tickets, quality bars, and watchers. Freedom lives in
letting agents write new tasks whenever they find a reason to.

That trade pays off for messy, discovery-heavy coding work: fewer rigid scripts,
fewer lost findings, fewer silent failures. The cost is complexity — databases,
search services, terminal sessions, and dashboards to run — plus the need for
good task descriptions so freedom does not turn into wandering.

If you only need one script to do one thing, this is overkill. If you need a team
of agents to build, fix, and check software over hours while staying coordinated,
this is what it was designed for.

## Jargon decoder

| Term | What it means in plain language |
|------|---------------------------------|
| Phase | A kind of work, such as thinking, building, or checking |
| Task | One concrete job given to one agent, with a clear finish line |
| Ticket | A shared to-do card on the board that tracks a work item and its history |
| Kanban board | The column-based view showing where each ticket stands |
| Guardian | The watcher that checks one agent's progress and steers it back on track |
| Conductor | The watcher that checks the whole team for overlap and confusion |
| Worktree | A separate copy of the code where one agent works safely alone |
| Validation | The checking step that decides whether work really passes tests and rules |
| RAG / vector memory | Searchable shared notes so agents remember lessons and codebase facts |
| Done definition | The checklist that says when a task counts as finished |
