> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# conductor-oss/conductor — In Plain Language

## What is this about?

Conductor is an open-source tool for running multi-step jobs reliably.

Think of it as a smart checklist manager for software.
You describe a job as a series of steps, and Conductor
makes sure every step happens, in the right order,
even if machines crash or networks fail.

It started at Netflix, where thousands of small services
had to work together to stream video.
Today it is maintained by Orkes and a community,
and anyone can run it themselves for free.

A "workflow" is the whole recipe.
A "task" is one step inside that recipe.
A "worker" is any program that does one of the steps.
Workers can be written in Java, Python, Go, JavaScript,
C#, Ruby, or Rust, and they can run anywhere.

Conductor also runs AI agents the same way it runs normal code.
An agent that calls a language model, uses tools,
asks a human for approval, or loops until done
becomes just another durable, visible workflow.

## Why does it matter?

Normal programs forget what they were doing when they crash.
A payment, a booking, or an AI agent with ten tool calls
can get stuck halfway, and nobody knows how to resume it.

Conductor remembers everything.
Every step, every input, every output, and every retry
is saved before moving on.
If something breaks, you can inspect what happened
and then retry, restart, pause, resume, or cancel.

This matters more as software gets split into many small pieces.
No single program sees the whole picture,
so failures hide between services.
Conductor keeps one visible, versioned picture of the whole job.

For AI work this matters even more.
Agents make choices at runtime: which tool to call,
whether to branch, loop, or ask a human.
Conductor turns those free choices into a governed path
with limits, checks, evaluations, and cancellation.

## How does it work?

You write down the job as a simple JSON recipe.
That recipe lists the steps, their order, branches,
loops, parallel forks, retries, and timeouts.

Then the flow goes like this:

1. You start a workflow through the API, the web UI,
   a schedule, or an incoming event.
2. A central decider looks at the recipe and the current
   state, and figures out which tasks are ready to run.
3. Each ready task goes into a queue.
   A worker picks it up, does the work, and reports back.
4. The result is saved, and the decider schedules the next step.
5. This repeats until the workflow finishes, fails, or times out.

Workers do not need special frameworks.
They simply ask "is there work for me?",
do the task, and send back the answer.
The central server handles state, queues, retries, and history.

Built-in task types cover common needs without custom code:
calling an HTTP endpoint, reshaping JSON,
publishing to Kafka, calling a language model,
listing and calling tools, waiting, or asking a human.

Events and schedules trigger work automatically.
A message arriving on Kafka, SQS, NATS, AMQP,
or a cron timer can start a workflow,
complete a task, or fail one.

Everything is stored behind swappable backends.
Redis, Postgres, MySQL, Cassandra, or SQLite
hold the live state, while Elasticsearch or OpenSearch
indexes it so you can search past runs.

## Where can this be used?

Anywhere a job has several steps that must not get lost:

- Order processing: take payment, reserve stock, arrange shipping, handle refunds.
- Media pipelines: ingest video, transcode it, generate thumbnails, publish.
- DevOps automation: provision machines, deploy code, run tests, roll back.
- Data work: fan out to parallel tasks, collect results, retry only failures.
- Approvals: pause for a human approval, then continue with an audit trail.
- AI agents: loop over think, call a tool, observe, evaluate, with guardrails.
- Chat assistants with retrieval: look up documents, call the model, check answer.
- Scheduled jobs: run reports, cleanups, or syncs on a cron timetable.

It fits teams that already run microservices or agents
and want one place to see, control, and recover
long-running work.

## Conclusions & takeaways

Conductor separates two concerns: what to do versus
how each step is done.
The "what" lives in one versioned, inspectable graph.
The "how" stays as plain code in any language.

Durability is the core promise: save each step first,
then move on, so crashes become an inconvenience
rather than a disaster.

The same engine covers classic services and modern AI.
Normal tasks, events, schedules, language models,
tool calls, agents, and human approvals all share
one model of retries, limits, visibility, and recovery.

The price is operating a central system with a database,
a queue, a search index, and workers.
For tiny one-step scripts that is overkill.
For anything long, parallel, regulated, or agentic,
that overhead buys safety and clarity.

In short: describe the job, let workers do the pieces,
and let Conductor remember, coordinate, and recover.

## Jargon decoder

| Term | What it means in plain language |
|------|----------------------------------|
| Workflow | The whole recipe: all steps and their order |
| Task | One single step inside a workflow |
| Worker | A program that picks up a task, does it, and reports back |
| Durable execution | Saving each step so the job survives crashes and can resume |
| Decider | The part that looks at the recipe and state and picks what runs next |
| System task | A ready-made step type, like call HTTP, wait, or call a language model |
| Event queue | A message inbox that can start workflows when new messages arrive |
| Retry and timeout | Try a failed step again, and give up if it takes too long |
| Guardrail | An automatic check that can block or reroute an AI answer |
| MCP tool calling | A standard way for an agent to discover and use outside tools |
| Index / search backend | A catalog of past runs so you can find them quickly |
| Scheduler | A timer that starts workflows on a cron timetable |
