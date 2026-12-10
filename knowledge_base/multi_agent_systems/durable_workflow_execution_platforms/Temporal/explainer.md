> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# temporalio/temporal — In Plain Language

## What is this about?

Temporal is a system for running important, long-lived work on a computer
without losing track of it when things go wrong.

Think of it like a very reliable personal assistant for your programs.
You tell it *what* should happen — "send this email, wait for approval,
charge the card, book the trip" — and it makes sure each step actually
happens, even if a machine crashes, a network call times out, or the
process takes days to finish.

This repository holds the Temporal *server*: the behind-the-scenes engine
that keeps track of all that work. Your own business logic (the workflows,
the individual steps, the programs that run them) is written separately
in languages like Go or Java, and this server coordinates them.

In short: you write the recipe, the Temporal server makes sure the meal
gets cooked — even if the kitchen loses power halfway through.

## Why does it matter?

Normal programs have short memories. If a service restarts in the middle
of a ten-step task, the program usually forgets where it was. Developers
then hand-write piles of retry logic, timeout handling, and status tables
to recover — tedious, fragile, and easy to get wrong.

Temporal matters because it moves that burden off the developer:

- **Reliability by default.** If a single step fails temporarily, the
  server retries it automatically instead of abandoning the whole task.
- **Long-running work becomes normal.** A process can pause for hours,
  days, or weeks waiting on a human or another system, then resume
  exactly where it left off.
- **Productivity without sacrificing scale.** Teams write ordinary code
  for each step and let the platform handle persistence, recovery, and
  coordination across many machines.
- **One place to watch and operate.** A command-line tool and a web page
  show which tasks are running, stuck, or finished, so operators can
  inspect and fix live systems.

It grew out of Uber's Cadence project, built by the same creators, so it
carries lessons from running this kind of workload at very large scale.

## How does it work?

Picture an order-tracker that never throws away the receipt. Every piece
of work leaves a permanent trail, and the server replays that trail to
recover after any interruption.

The main players are simple:

1. **Workflows** describe the overall plan ("do A, then B, then C").
2. **Activities** are the individual steps (send an email, call an API).
3. **Workers** are the programs that actually execute those steps.

The server sits in the middle with four cooperating roles:

- The **frontend** is the front desk: it accepts requests from your code.
- The **matching** service is the dispatcher: it hands out steps to
  available workers, much like a taxi dispatcher assigns rides.
- The **history** service is the record-keeper: it writes down every
  event so nothing is forgotten, splitting the load across many shards.
- The **worker** service runs background chores: cleanup, archiving,
  scheduled jobs, and repair tasks.

Underneath, a few more pieces keep it solid:

- **Contracts** define exactly how these parts talk to each other, so
  upgrades do not silently break communication.
- **CHASM**, a newer internal framework, treats running work as a tree
  of small state pieces with clear lifecycles (running, paused, done,
  failed), plus tidy rules for safe versus side-effect work.
- **Storage** saves everything into real databases (Cassandra, MySQL,
  Postgres, SQLite, Elasticsearch for search), with versioned migrations
  so schemas can evolve safely.
- **Setup and tools** wire it all together: configuration files pick
  databases and clusters, container images package it for deployment,
  and admin tools create databases, debug live clusters, and monitor
  flaky tests.

Developers run a local server with one command, try sample workflows
against it, and inspect them in a web UI — then ship the same pattern
to production clusters.

## Where can this be used?

Anywhere a task has multiple steps, can fail partway, or must wait:

- **Online orders:** reserve stock, charge payment, arrange shipping —
  retrying the payment step without double-charging.
- **Travel or onboarding flows:** book flight, then hotel, then notify
  the traveler, pausing for approvals in between.
- **Money movement:** transfer funds across systems where every step
  must be recorded and never lost.
- **Background automation:** nightly reports, data pipelines, cleanup
  jobs, and scheduled reminders that must run reliably.
- **Cross-team coordination:** one team's completion triggers another
  team's work, even across data centers or companies.

If the job is "do several things in order and don't lose my place,"
Temporal is a natural fit.

## Conclusions & takeaways

- Temporal is a **durable execution engine**: it remembers where work
  stands and finishes it despite crashes and retries.
- Its power comes from **separating planning from remembering**: you
  write steps in normal code; the server persists progress and replays
  it when needed.
- The design favors **operations as much as code**: versioned database
  schemas, debuggers, dashboards, and test harnesses are first-class.
- For teams building reliable multi-step systems, the takeaway is
  practical: less custom retry plumbing, clearer visibility into live
  work, and a proven path from laptop development to large clusters.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Workflow | The overall plan: a sequence of steps the server tracks to completion. |
| Activity | One single step inside a plan, like sending an email or calling an API. |
| Worker | A program that picks up steps and runs them when told to. |
| Durable execution | The promise that the server remembers progress and resumes after failures. |
| Frontend service | The entry point that receives requests from your applications. |
| Matching service | The dispatcher that assigns waiting steps to free workers. |
| History service | The record-keeper that stores every event of every run. |
| Shard | One slice of the record-keeping load, so many machines share the work. |
| CHASM | A framework for modeling running work as a tree of small saved states. |
| Namespace | A named folder that separates one team's workflows from another's. |
| Visibility store | The searchable index that lets you find runs by status or keyword. |
| DLQ (dead-letter queue) | A holding area for tasks that repeatedly fail and need human attention. |
