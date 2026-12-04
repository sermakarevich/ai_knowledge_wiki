> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# hatchet-dev/hatchet — In Plain Language

## What is this about?

Hatchet is an open-source engine for running work behind the scenes.

Think of every app as having two kinds of work: what the user sees
right away, and what has to happen quietly in the background — sending
emails, processing uploads, charging a card, running an AI agent.

Hatchet manages that second kind. You tell it what the job is, and it
queues the job, hands it to a worker, retries it if it fails, remembers
what happened, and shows you all of it on a dashboard.

It works with code written in Python, TypeScript, Go, and Ruby. You can
use it as a hosted cloud service or run it yourself on your own servers.
Local development starts with one command through its command-line tool
plus Docker.

Under the covers it is a big Go project with a web API, a Postgres
database for memory, four language libraries for developers, a React
dashboard, and lots of examples and automation.

## Why does it matter?

Background work is where apps most often break.

Without a tool like Hatchet, a failed payment retry, a crashed AI task,
or a lost upload means writing custom recovery code over and over —
and hoping you notice failures in time.

Hatchet matters because it makes background work reliable by default:

- Jobs survive crashes and restarts instead of disappearing.
- Failures retry automatically instead of needing manual fixes.
- Every run keeps a history, so you can debug what actually happened.
- Live monitoring, alerts, and logs come built in.
- It scales sideways by adding more workers when load grows.

Its standout choice is using Postgres — an ordinary, well-understood
database — as the memory layer for both running jobs and observing them.
That makes self-hosting much simpler than systems that need a cluster
of special-purpose services. The trade-off is higher resource cost than
lighter queues like Redis or RabbitMQ, but with stronger guarantees.

It is built for systems where correctness, reliability, scale, and
visibility are not optional.

## How does it work?

In everyday terms, Hatchet works like a post office with tracking.

1. **You drop off a letter.** Your app pushes an event, such as
   "new signup" or "run this AI workflow," through a library or API.
2. **It gets sorted and queued.** The engine records the request in
   Postgres, decides which queue it belongs to, and applies rules such
   as schedule, priority, rate limits, or which worker is allowed to take it.
3. **A worker picks it up.** A worker — just your code running somewhere —
   registers what jobs it can do, says "I am alive" with regular
   heartbeats, and receives tasks over a fast messaging channel.
4. **It runs with a safety net.** If a step fails, Hatchet retries it,
   enforces timeouts, and routes failures to alerts in Slack or email.
5. **Everything is written down.** Each run, step, log line, and status
   change is stored, so the dashboard, command-line tool, and API can
   show progress, replay runs, or cancel them.

Behind that simple story are a few moving parts: a web API that checks
who you are and what you may see, an engine of background services that
schedule and dispatch work, a set of fixed API shapes so all four
language libraries agree, and small rule expressions that let tenants
customize routing and concurrency safely.

Long-running AI work gets extra help: tasks can sleep, wait for outside
events, branch into child tasks, and resume without losing their place.

## Where can this be used?

Anywhere work must happen reliably outside a single web request:

- **Web apps:** welcome emails, image or video processing, report
  generation, webhook delivery, subscription billing retries.
- **AI products:** chat agents, multi-step reasoning loops, teams of
  specialist agents coordinated by one boss task, tool calls that wait
  for model or human input and then continue.
- **Data pipelines:** scheduled imports, fan-out jobs that split one
  event into hundreds of parallel tasks, nightly cleanups with cron rules.
- **Operations:** rate-limited calls to outside APIs, priority lanes for
  paying customers, affinity rules that send GPU jobs to GPU machines.
- **Platform teams:** self-hosted job infrastructure with audit history,
  per-team access roles, and one dashboard for every workflow and worker.

If the job is quick, rare, and losing it would not matter, a simpler
queue may be enough. Hatchet pays off when jobs are many, long-lived,
valuable, or must be explained afterwards.

## Conclusions & takeaways

Hatchet turns "hope the background job worked" into something you can
see, retry, and trust.

The big ideas to remember are: describe jobs in the language you already
use, let the engine handle queuing and recovery, keep every run's
history in Postgres, and watch it all from one place.

For builders, that means less custom plumbing for retries, schedules,
and alerts, and more time on the actual product. For operators, it means
one self-hostable system instead of a patchwork of queues, cron tools,
and log scrapers.

The cost is real — running a durable engine takes more resources and
learning than a bare queue — but for AI agents and business-critical
workflows, the reliability and visibility are the point.

## Jargon decoder

| Term | What it means in plain language |
| ---- | ------------------------------- |
| Workflow / task | A recipe (workflow) made of individual jobs (tasks) that run in order or in parallel. |
| Worker | Your program running somewhere, waiting to pick up jobs Hatchet sends it. |
| Queue | A waiting line where jobs sit until a suitable worker is free. |
| Retry | Trying a failed job again automatically, with pauses between attempts. |
| Durable execution | A job that remembers where it stopped, so it can resume after a crash or a long wait. |
| Event | A signal like "order placed" that triggers one or more jobs. |
| Cron / schedule | A timetable rule, such as "every night at midnight," that starts jobs on its own. |
| Rate limit | A speed cap, such as "at most 10 calls per second," that protects outside services. |
| Tenant | One customer or team sharing the system, kept separate from the others. |
| RBAC (roles) | Permission levels — owner, admin, member, viewer — that decide who can see or change things. |
| Postgres durability layer | Using a trusted database as the system's memory, so no job history is lost. |
| Observability | Dashboards, logs, and alerts that show what ran, what failed, and why. |
