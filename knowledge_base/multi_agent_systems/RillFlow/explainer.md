> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# weibocom/rill-flow — In Plain Language

## What is this about?

Rill Flow is a traffic controller for software work. Instead of one big program
doing everything, you break work into small steps and let Rill Flow run them
in the right order, on different machines.

Think of it like a recipe card for computers. You write down the steps,
the branches ("if this, do that"), and which helper should do each step.
Rill Flow then follows the recipe, thousands or millions of times a day.

It was built by Weibo to handle very heavy loads: tens of millions of
tasks per day, with each hand-off taking less than a tenth of a second.

You do not have to write everything in code. There is a visual editor where
you draw boxes and arrows, fill in settings, save the flow, test-run it,
and watch what happened. There is also a management website where you see
all your flows and all your past runs.

Under the hood it is a full stack: a Java backend, a MySQL database for
saved templates, Redis for live run state, a web console, a drawing editor,
and small helper services that do the real work.

It also knows about modern AI work. It ships with plug-ins that can call
large language models, so an AI chat step can sit in the middle of an
ordinary business flow.

## Why does it matter?

Most real systems are messy. One job needs five different services, three
databases, an AI model, and a notification at the end. Without a coordinator,
every team wires this up by hand and it breaks in new ways each time.

Rill Flow matters because it gives you one shared way to say "do this,
then that, in parallel, retry if it fails."

A few reasons teams would pick it:

- Speed at scale. It is designed for huge volumes without adding noticeable
  delay between steps.
- Mixed systems. It can coordinate very different helpers: plain web
  services, Python scripts, Java services, sub-flows, and AI models.
- Visual and reusable. Non-specialists can draw a flow, while engineers can
  save reusable task templates and share them.
- Safe to run. It has retries, traffic limits, health checks, versioning,
  gray releases, and archiving of finished runs.
- Easy to start. The whole thing runs locally with one Docker Compose
  command: database, cache, tracer, backend, demo workers, and console.
- Observable. Runs, logs, statistics, and traces are visible through APIs
  and the console, and there are automated tests and build checks.

In short: less glue code, fewer midnight failures, and a common language
for "what should happen next."

## How does it work?

It helps to follow one flow from drawing board to finished run.

1. Draw the recipe. You open the flow-graph editor, drag in task boxes,
   connect them with arrows, and set inputs and outputs. Or you write the
   same thing as a YAML file: a name, a workspace, and a list of tasks
   with "what to do next" links.

2. Save and register it. You submit the YAML to the backend. It is stored
   and versioned by business, feature, and alias, so you can keep a stable
   release next to a test version and route a share of traffic to the new one.

3. Start a run. A run can start three ways: you click submit, a message
   arrives on a Kafka topic, or a cron timer fires. Each start creates an
   execution with its own ID and input data.

4. Check and schedule. The engine parses and validates the recipe: are names
   unique, are there loops, are branches well formed? Then it walks the graph
   and asks "which tasks are ready?" A task runs when its dependencies are
   done; some tasks wait for all parents, streaming tasks start as soon as
   any parent is ready.

5. Do the work. Each task is sent to the right helper. Most go over HTTP to
   small executor services. A header says "sync" (wait for the answer) or
   "async" (answer later through a callback web address). Other tasks call
   a sub-flow, pick a branch, loop over a list, or call an AI plug-in.

6. Remember everything. Live state lives in Redis: what ran, what is running,
   and the data passed between steps. Reusable task definitions live in MySQL.
   Tracing goes to Jaeger. When the flow finishes, results are archived and
   a completion callback can notify whoever started it.

7. Watch and fix. You look up the run in the console, see green and red steps,
   open the YAML, retry failed steps, or roll back to an older version.

Sidecars and plug-ins keep this flexible. A tiny proxy can sit in front of
any helper to add sync/async behavior, and PF4J plug-ins add new task types
without changing the core, such as the Aliyun and ChatGPT callers.

## Where can this be used?

Anywhere work is "many small steps across many services":

- API orchestration. Call one service, take its answer, feed it to the next.
  The samples show greeting flows and generic API-call flows.
- Branching logic. Choose a path by a value using choice or switch steps.
- Parallel work. Split into branches at once, then gather the answers.
- Reusable pipelines. Call one flow from inside another, written once and reused.
- Scheduled jobs. Run cleanup, reports, or syncs on a cron timetable.
- Event-driven jobs. Start a new run every time a Kafka message arrives,
  for orders, alerts, logs, or streaming updates.
- AI features. Put a language-model call in the middle of a flow, build
  multi-step media pipelines like text-to-video demos, or run shell snippets
  through a Python worker.
- Operations and testing. Register flows, submit test inputs, poll until the
  status says SUCCEED, and use the same pattern in continuous integration.

If you can draw it as boxes and arrows, Rill Flow can probably run it.

## Conclusions & takeaways

Rill Flow is plumbing, not magic. It does not do your business logic for you;
your executors do that. What it gives you is order, scale, and visibility.

The big ideas to take away: describe work as a versioned graph, keep live
state fast and separate from long-term records, isolate different workloads,
dispatch by protocol to small helpers, and always be able to see, retry,
and roll back.

For a learner, it is a good example of a complete platform: editor plus
console plus API plus engine plus storage plus triggers plus plug-ins plus
tests, all runnable on a laptop with containers.

For a team, the question is simpler: do you have enough multi-step,
multi-service work that hand-written glue is hurting? If yes, a flow engine
like this pays off. If your work is one script on one machine, it is overkill.

## Jargon decoder

| Term | What it really means |
| --- | --- |
| DAG / flow | The recipe: boxes (tasks) plus arrows (what runs after what). |
| Task | One box in the recipe: call a service, decide, loop, or wait. |
| Executor | A small helper web service that does one task and returns an answer. |
| Descriptor | A saved, versioned recipe the engine can run many times. |
| Execution | One actual run of a recipe, with its own ID and input data. |
| Sync vs async + callback | Wait for the answer now, or get a quick receipt and receive the answer later at a return address. |
| Trigger | An automatic starter: a Kafka message or a cron timer. |
| Plug-in / dispatcher | An add-on that teaches the engine a new kind of task, like calling an AI model. |
| Redis / MySQL | Fast short-term memory for live runs, and durable filing cabinet for saved templates. |
| Tracing (Jaeger / OpenTelemetry) | A trail of breadcrumbs showing where each step spent its time. |
