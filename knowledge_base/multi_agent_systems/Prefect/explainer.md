> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# PrefectHQ/prefect — In Plain Language

## What is this about?

Prefect is a Python toolkit that turns ordinary scripts into reliable, production-ready workflows.

You write plain Python functions and add two labels — `@flow` for the whole job
and `@task` for the individual steps. With just those few lines, your script gains
scheduling, retries, caching, and event-based automation.

Every run is tracked. You can watch what happened, what failed, and what the
inputs and outputs were, either in a self-hosted Prefect server UI or in the
managed Prefect Cloud dashboard.

Think of it as "a script elevator": ground floor is a file on your laptop,
top floor is a monitored pipeline that recovers when the world changes.

## Why does it matter?

Data work breaks in boring ways: a website is down, a database is slow,
a step runs twice, nobody notices a failure until Monday.

Prefect matters because it handles that boring-but-critical layer for you:

- **Resilience out of the box.** Add `retries=3` to a flaky download step instead of writing your own retry loops.
- **Visibility.** Logs, tags, inputs, and outputs for every run appear in one dashboard.
- **Reaction.** Runs can pause for human approval, resume on an event (like a merged pull request), or fire automations when states change.
- **Scale control.** Global concurrency limits protect scarce resources such as GPUs, so only one worker uses them at a time.
- **Low adoption cost.** A minimal `@flow`-only script works immediately; you add tasks, schedules, and deployments only when you need them.

In short: fewer 3 a.m. pages, fewer silent failures, less glue code.

## How does it work?

The picture has three layers: define, run, observe.

**1. Define — flows, tasks, and states.**
A `flow` is the whole recipe; `task` functions are the steps inside it.
Each step moves through states (for example, scheduled, running, completed,
failed). Prefect records results and retries reading them a few times before
giving up, so short hiccups do not lose your data.

**2. Run — engines, server, and deployments.**
Dedicated engines execute flows and tasks, drive retries and timeouts, and
report state changes. The self-hosted server exposes about thirty API areas —
flows, flow runs, task runs, deployments, events, workers, concurrency limits —
that store and coordinate everything. A deployment bundles your flow with a
schedule (cron, interval, or rule-based), parameters, and infrastructure settings,
validated against JSON-schema contracts in `prefect.yaml`.

A slimmed-down `prefect-client` package lets remote machines talk to the server
without installing the server or command-line code. Workers pick up scheduled
runs and execute them where the resources live.

**3. Observe and improve — UI, docs, and safety nets.**
Two web interfaces (the older Vue app and the newer React rewrite) show
dashboards, runs, deployments, blocks, automations, and live run graphs.
Runnable examples demonstrate common shapes: extract-transform-load, web
scraping, dbt runs, asset pipelines, human-or-AI approvals, and AI agents
wrapped as tasks. Behind the scenes, layered test suites, live-server
integration tests, speed benchmarks, load-testing telemetry, and even a
math-based safety model for concurrency leases guard correctness and speed.

## Where can this be used?

- **Nightly data pipelines.** Fetch an API, reshape it into a table, save a CSV — with retries on the flaky fetch step.
- **Web scraping.** Separate "download the page" (retryable) from "parse the article", then compose both into one flow.
- **Analytics engineering.** Run dbt `deps → seed → run → test` steps with caching and per-model visibility.
- **Asset pipelines.** Chain `raw → processed → analytics` datasets where each step declares what it needs, plus shareable reports.
- **Machine learning with scarce hardware.** Let downloads run freely but guard the GPU step with a concurrency limit per worker.
- **Human-in-the-loop operations.** Pause a database cleanup for a person to approve, or let an AI assistant investigate first.
- **Event-driven recovery.** Automatically return a failed run to "scheduled" when a fix is merged.
- **Durable AI workflows.** Wrap chat agents in tasks with retry and timeout rules and structured outputs.

If your work is "run this Python reliably, on a schedule, where I can see it,"
Prefect fits.

## Conclusions & takeaways

- Prefect's core bet: decorating Python functions is enough to get production orchestration.
- The system separates *what to run* (flows and tasks) from *where and when* (deployments, schedules, workers) and *what happened* (server, UI, events).
- Small starts stay small: one decorator gives you tracking; you opt into retries, limits, approvals, and AI patterns as needed.
- The project invests heavily in guardrails — tests, benchmarks, load harnesses, schema validation, and formal models — because pipelines fail in subtle ways.
- Trade-off to remember: the client package cannot do everything the full package can, and some server features need careful configuration.

Takeaway for a newcomer: write a tiny `@flow`, start the local server, watch it run, then add one superpower at a time.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Flow | The whole job: a Python function marked with `@flow` that Prefect tracks and can schedule. |
| Task | One step inside a flow, marked with `@task`; it can have its own retries and caching. |
| Flow run / Task run | A single execution of a flow or task, with its own logs, inputs, and final state. |
| State | The status of a run, such as scheduled, running, completed, failed, or paused. |
| Deployment | A packaged flow plus its schedule, parameters, and infrastructure settings — "how and when to run it." |
| Worker / Work pool | A helper process (and the group it belongs to) that picks up scheduled runs and executes them. |
| Concurrency limit | A rule like "only one run may use this GPU at a time," enforced across workers. |
| Asset / Materialize | A named dataset plus the step that creates it, so pipelines chain by data, not just by call order. |
| Automation | A "when X happens, do Y" rule, such as resuming a run when a pull request merges. |
| Block | A saved configuration for connecting to outside tools, such as storage or chat services. |
