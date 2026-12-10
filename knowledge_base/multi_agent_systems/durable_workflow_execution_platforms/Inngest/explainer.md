> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# inngest/inngest — In Plain Language

## What is this about?

Inngest is an open-source platform for running reliable background work.

Normally, when your app needs to do something slow or multi-step — send emails,
process images, charge a card and then ship an order — you need queues, cron jobs,
retry logic, and a database to remember where you left off.

Inngest replaces all of that plumbing with one idea: the durable function.

You write an ordinary-looking function in TypeScript, Python, Go, or Java/Kotlin.
You split the important parts into "steps". Inngest remembers each finished step,
retries the failed ones, and can pause a function for minutes or months and then
wake it up exactly where it stopped.

The repository at `inngest/inngest` is the engine behind this: a Go server and CLI,
a local Dev Server with a dashboard, language SDKs, and a Cloud or self-hosted
option for production.

In short: events go in, dependable step-by-step functions come out, and developers
never manage queue servers, schedulers, or state tables directly.

## Why does it matter?

Background work is where most outages and lost data hide.

Without a tool like Inngest, every team rebuilds the same machinery: a queue to
hold jobs, workers to run them, retries with backoff, rate limits so you do not
overload a partner API, and dashboards to see what failed.

That hand-built stack is fragile. A deploy at the wrong moment loses a job. A slow
API call blocks everything behind it. A workflow that must wait three days for a
user to reply needs a database row, a cron scan, and constant babysitting.

Inngest matters because it makes reliability the default rather than a project.

Steps are retried automatically. Runs survive restarts and deploys. Long waits use
almost no resources while sleeping. Flow controls like concurrency, throttling,
debouncing, and prioritization are settings, not new services.

For product teams this means faster shipping: write business logic, declare "run
this on that event", and let the platform handle delivery, ordering, and recovery.

## How does it work?

The everyday loop has five stages.

1. Write functions with an SDK. You declare a trigger — an event name, a cron
   schedule, or a webhook — plus optional flow controls and a list of steps.
2. Run the Dev Server locally. `npx inngest-cli@latest dev` starts a server and a
   dashboard at `http://localhost:8288`, so you can send test events and watch runs.
3. Deploy your app anywhere. Your code stays on your own infrastructure.
4. Sync functions with Inngest. Either the hosted Cloud or a self-hosted server
   learns which functions exist and which events trigger them.
5. Send events over HTTPS. Inngest receives each event and securely calls your
   function over HTTPS whenever its trigger matches.

Inside the self-hosted server the path is roughly: Event API, event stream,
Runner, multi-tenant Queue, Executor, and State store backed by a database.

The Executor walks through each run step by step. After every step it saves the
result to the State store, so a crash just resumes from the last saved point.

Special building blocks cover the hard cases: sleep until a time, wait for another
event, call another function, fan out a batch, or schedule deferred work later.
A connect gateway keeps persistent connections to SDKs, while GraphQL and REST
APIs plus the dashboard UI expose runs, traces, and retries for operators.

## Where can this be used?

Anywhere an app must react to something happening, especially when the reaction
takes more than one move or more than a few seconds.

- E-commerce: on `shop/product.imported`, copy images to storage, resize them,
  then update the catalog — each stage retried on its own.
- Billing and onboarding: charge a card, wait for payment confirmation, send a
  receipt days later, and nudge users who never finish signup.
- SaaS automation: respond to webhooks from Stripe, GitHub, or Shopify without
  building a queue consumer for each provider.
- Data pipelines: ingest events in batches, throttle calls to a slow partner API,
  and process large backlogs with concurrency limits per customer.
- AI and agents: chain model calls, tool calls, and human approvals into long
  workflows that pause for input and resume safely.
- Internal tooling: nightly cron cleanups, report generation, and fan-out
  notifications with rate limiting and prioritization.

If the work is "do A, then B, but wait for C, and never lose track", it fits.

## Conclusions & takeaways

Inngest turns background work from infrastructure into application code.

The durable-function model — triggers plus flow control plus checkpointed steps —
removes whole categories of bugs around retries, restarts, and long waits.

The local Dev Server gives fast feedback with production-like behavior, while the
same functions can run on hosted Cloud or a fully self-hosted stack with Postgres
or SQLite, Redis-backed queues, and protobuf-defined APIs.

The tradeoff is the usual platform tradeoff: you gain reliability and speed, but
you adopt Inngest's execution model, event shapes, size limits, and retention
rules. Long sleeps, unbounded waits, and debounce windows need deliberate cleanup.

Takeaway: for event-driven, multi-step, failure-prone work, start with a durable
function before reaching for a queue, a scheduler, and a state table.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Durable function | A function that remembers its progress, so it can crash and resume where it stopped. |
| Step | One checkpointed chunk of work inside a function; each step is retried on its own. |
| Trigger | The signal that starts a function: an event, a cron schedule, or a webhook. |
| Event | A named fact like `shop/product.imported` with data attached, sent to Inngest. |
| Run | One single execution of a function for one trigger, with its own ID and history. |
| Queue | The waiting line that holds runs and steps until a worker is ready for them. |
| Executor | The part of Inngest that actually walks through steps and calls your code. |
| State store | The database where finished step results are saved so runs can resume. |
| Retry with backoff | Trying a failed step again, waiting longer each time to avoid hammering. |
| Concurrency / throttling | Knobs that limit how many runs happen at once or how fast they run. |
| Debounce | Waiting to collapse many rapid events into one run instead of many. |
| Dev Server | The local Inngest server plus dashboard used to build and test functions. |
