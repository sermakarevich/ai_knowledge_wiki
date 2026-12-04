> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# triggerdotdev/trigger.dev — In Plain Language

## What is this about?

Trigger.dev is an open-source toolkit for running background work in TypeScript.

Think of it this way: most web apps do two kinds of work.
There is the fast work — show a page, answer a click.
And there is the slow work — process a video, sync a thousand records,
run an AI agent that takes ten minutes, wait for a human to approve something.

Trigger.dev handles the slow work.

You write a normal TypeScript function called a "task," give it a name,
and Trigger.dev runs it for you — even if it takes a very long time,
even if it needs extra software like a browser, Python, or video tools,
even if it has to pause for hours and resume later.

It comes with a dashboard where you can see every run,
what happened at each step, what failed, and why.

## Why does it matter?

Normal serverless platforms put a time limit on your code.

A function on AWS Lambda or Vercel must finish in seconds or a few minutes.
That breaks AI workflows, video processing, big data syncs,
and anything that waits on a person.

Trigger.dev removes that limit.

It also solves the boring-but-hard problems that come with slow work:

- If the server crashes halfway, the work resumes instead of starting over.
- If an API call fails, it retries automatically with sensible backoff.
- If a thousand jobs arrive at once, queues and concurrency limits keep things orderly.
- If a customer asks "where is my report?", you have full logs and traces to answer.
- If you need a person to approve a step, the workflow can pause cleanly until they do.

Without something like this, every team rebuilds the same machinery:
queues, retries, status pages, alerting, scaling.
Trigger.dev gives you all of that out of the box, or lets you self-host it.

## How does it work?

The flow has three parts: you define work, the platform runs it, you watch it.

**1. You define tasks in your own code.**

Tasks live in your repository, next to the rest of your app.
A minimal task looks like this: a unique id plus a run function.
You can add options for retries, schedules, queues, machine size,
timeouts, tags, and metadata.

A command-line tool helps locally: `dev` runs tasks on your laptop
without containers, and `deploy` packages them into images and ships them.
A config file records which project they belong to and which folders to scan.

**2. The platform executes every run reliably.**

When something triggers a task — an API call, a schedule, another task —
the run goes through a lifecycle engine.

It is queued in Redis, saved in Postgres, and its history and metrics
go to analytics storage. A component called the supervisor picks up
queued work and starts a container to run it, on Docker or Kubernetes.

If the run fails, it is retried. If it waits — for a timer, a date,
or a human approval token — it is checkpointed, meaning its progress is saved
and it uses no computer time while sleeping. When the timer fires or the
human clicks approve, it resumes where it left off.

Big jobs can be split into batches of up to a thousand items,
delayed into the future, repeated on a cron schedule, or paused at
decision points for human judgment.

**3. You watch and connect it to your frontend.**

Every run gets tracing, logs, and alerts when it fails.
Realtime features let a web page subscribe to a run and show live progress,
including streaming text from a language model as it is generated.
React hooks make this a few lines of code on the frontend.

Underneath, shared libraries keep types consistent between your code,
the command-line tool, and the web dashboard. Internal services handle
billing, login, scheduling, webhooks, caching, and analytics.

For teams that cannot use the cloud version, the same system ships as
Docker Compose stacks and a Kubernetes chart, with Postgres, Redis,
object storage, and streaming services bundled in.

## Where can this be used?

- **AI agents and workflows:** multi-step agents that call tools, retry, and run for minutes or hours.
- **Video and media processing:** transcoding, thumbnails, waveforms, browser-based rendering.
- **Data syncs and migrations:** nightly imports, thousand-record batches, API scraping with rate limits.
- **Scheduled jobs:** cron-style reports, reminders, cleanups, per-customer schedules.
- **Human approval flows:** refunds, content moderation, publishing — pause until someone says yes or no.
- **User-facing long operations:** onboarding exports, document generation, with a live progress bar in the UI.
- **Webhooks and integrations:** reliably deliver, receive, and retry third-party events.
- **Self-hosted platforms:** teams that must keep data and compute inside their own cloud.

## Conclusions & takeaways

Trigger.dev is best understood as "reliable background functions for TypeScript."

Its core promise is simple: write ordinary code, and the platform makes it
durable, observable, and scalable — no timeouts, no lost work, no custom queue plumbing.

The trade-off is also clear: you adopt its task model, its CLI and config,
and its dashboard or self-hosted stack. In return you stop maintaining
that infrastructure yourself.

If your product has any work that is slow, bursty, scheduled, or human-gated —
especially AI work — this is the category of tool you will need, whether you
build it or borrow it.

## Jargon decoder

| Term | What it really means |
|------|----------------------|
| Task | A named background function you write; the unit of work the platform runs. |
| Run | One single execution of a task, with its own logs, status, and output. |
| Trigger | Starting a run, either from your app, a schedule, or another task. |
| Retry | Automatically trying a failed run again, waiting longer between attempts. |
| Queue | A waiting line that controls how many runs go at once, so nothing overloads. |
| Schedule | A cron rule that starts a task repeatedly, like "every night at midnight." |
| Checkpoint | A saved snapshot of progress, so a paused run can resume without redoing work. |
| Supervisor | The part that picks up queued runs and starts containers to execute them. |
| Machine preset | A size choice for the container, like small or large, setting CPU and memory. |
| Idempotency key | A unique label that prevents the same work from running twice by accident. |
| Waitpoint | A pause placed at a decision step, waiting for a human or another signal. |
| Realtime stream | Live updates from a run sent to your frontend as the work happens. |
