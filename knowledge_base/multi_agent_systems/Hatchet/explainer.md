> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# hatchet-dev/hatchet — In Plain Language

## What is this about?

Hatchet is a system for running work in the background.

Most apps do two kinds of work. There is the fast kind: show a page,
save a form, answer a click. Then there is the slow kind: send a batch
of emails, process an upload, run an AI agent, retry a failed payment,
run a nightly report. Hatchet handles the slow kind.

You describe your background work in code using one of four languages:
Python, TypeScript, Go, or Ruby. You run small programs called workers
that wait for jobs. Hatchet decides which worker gets which job, retries
failures, and shows you what is happening in a web dashboard.

You can use it two ways: pay for the hosted Hatchet Cloud, or run it
yourself on your own servers with Docker.

## Why does it matter?

Background work looks easy until it breaks at 3 a.m.

Computers crash mid-job. A partner API goes down. One customer floods
you with jobs and starves everyone else. A job runs twice and charges
a card twice. Nobody can tell which step failed or why.

Hatchet exists to make this boring and safe:

- If a worker crashes mid-job, the job is not lost. It can resume or retry.
- If a job fails, it retries automatically, waiting longer between tries.
- If one customer is heavy, limits and fair sharing keep others moving.
- If something goes wrong, logs, alerts, and a live dashboard show where.
- If you self-host, you mostly need Postgres, a database many teams
  already run, instead of a pile of special infrastructure.

In short: fewer lost jobs, fewer double-charges, fewer midnight pages,
and answers when things do go wrong.

## How does it work?

The flow has five steps, in plain terms:

1. You write a task. A task is just a function: "when X happens, do Y."
   You also say how it starts: on an event (a signup happened), on a
   schedule (every night at 2 a.m.), at a future time, or via a webhook
   (another service calls a URL).

2. You start workers. A worker is a program you run that says: "I can
   do these tasks, and I have this much room." That "room" is measured
   in slots, so a small machine takes less work than a big one.

3. Something triggers work. Your app pushes an event like
   "user:created", or the clock hits a cron time, or a webhook arrives.
   Hatchet writes that down in Postgres first, so nothing is lost even
   if everything restarts.

4. The scheduler hands out jobs. It looks at who is free, who is allowed
   (labels match skills to workers), who is over their limit (rate
   limits, per-customer caps), and who is most urgent (priority). Then it
   sends the job to a worker over a fast internal channel.

5. The worker reports back. It says started, finished, or failed.
   On failure, Hatchet retries with growing delays. Long jobs can pause
   on purpose: sleep for an hour, wait for a human approval click, then
   pick up exactly where they stopped. That pause-and-resume trick is
   called a durable task.

Around this core sit three helpers: a web API that checks who you are
and what you may see, a dashboard and command-line tool for watching
and managing runs, and the database layer that keeps the record of
everything.

## Where can this be used?

Anywhere slow, repeated, or fragile work lives:

- Web app chores: welcome emails, image or video processing, exports,
  password-reset and notification delivery.
- Recurring jobs: nightly billing, daily reports, cleanup scripts, cron
  replacements you can watch and retry from a UI.
- AI features: agents that loop (think, act, check), fan-out work to
  specialist sub-tasks, retrieval pipelines (ingest, chunk, embed,
  answer), and flows that pause for human approval.
- Data pipelines: multi-step jobs where step B needs step A's output,
  with branching and skipping when data is missing.
- Event-driven systems: one event fans out to many listeners across
  services, instead of tangled direct calls.
- Webhook receivers: accept calls from Stripe, GitHub, or Shopify and
  process them reliably with retries.
- Multi-team products: separate customers or teams into tenants with
  their own users, roles, and visibility rules.

## Conclusions & takeaways

- Hatchet is a background-work manager: you bring the functions, it
  brings delivery, retries, scheduling, and visibility.
- Its headline trick is durability: long jobs survive crashes and can
  sleep or wait for events, then resume.
- Fairness is built in: priorities, rate limits, concurrency caps, and
  worker slots stop one tenant or task from hogging everything.
- It speaks four SDK languages and runs hosted or self-hosted, with
  Postgres as the main record-keeper.
- Operations come first: live dashboard, logs, alerts, metrics, and a
  CLI with both human-friendly screens and JSON output.
- The tradeoff is scope: for one tiny script on one machine it is
  overkill; it pays off when jobs matter, multiply, or must not be lost.

## Jargon decoder

| Term | What it really means |
|---|---|
| Workflow | A named bundle of steps that run in order or as a graph |
| Task / step | One unit of work, usually a single function run |
| Worker | A program you run that picks up tasks and executes them |
| Event trigger | Starting work because something happened, e.g. a signup |
| Cron / scheduled run | Starting work by the clock, now or at a future time |
| Retry with backoff | Trying a failed job again, waiting longer after each failure |
| DAG | A recipe where steps depend on each other, with no loops |
| Durable task | A long job that can pause, survive a crash, and resume |
| Rate limit / concurrency | Rules that cap how much runs at once, per API or per customer |
| Queue / scheduler | The waiting line plus the dispatcher that hands jobs to workers |
| Tenant | One customer or team kept separate, with its own users and roles |
| Observability | Logs, metrics, alerts, and dashboards that show what happened |
