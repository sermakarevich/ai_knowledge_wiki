> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Production-ready agents with the OpenAI Agents SDK + Temporal | Temporal — In Plain Language

## What is this about?

This post announces a joint integration from OpenAI and Temporal.
In plain terms: you keep building agents the easy OpenAI way,
and Temporal makes them tough enough for real production use.

Key facts in one place:

- The integration was released in Public Preview on July 30, 2025.
- An update notes it became Generally Available for the Python SDK on March 23rd, 2026.
- It is open-source, and the post invites feedback and contributions.
- The promise: prototype fast, then go to production without throwing your code away.

The problem it solves is simple. Agent demos are easy to build,
but real life breaks them: the model is rate-limited, the network drops,
or the app crashes near the end of a long, expensive task.

The answer the post offers is called Durable Execution.
That means your app waits patiently when the model is busy,
retries when the network is flaky, and after a crash,
picks up where it left off instead of starting over.

It can even let you fix a bug and then continue a running execution,
saving both compute time and token costs.

## Why does it matter?

Because without this, moving from demo to production is painful.
A prototype that works on your laptop can fail in production for boring reasons:
too many requests at once, a short network outage, a server restart.

Normally you would write lots of extra code to handle all that:
retry loops, saved checkpoints, recovery logic, scaling logic.

The post argues you should not have to. Its shared design idea is:

- Code only the "happy path" — what should happen when things work.
- Let Temporal handle the error handling for you.
- Keep the agent model as simple as possible, but stay out of the developer's way.

That matters for teams because it protects the investment in prototypes.
You can start small, prove an idea, and then make the same code reliable
and scalable instead of rewriting it from scratch.

It also matters for cost. If a long research task crashes at step 9 of 10,
you do not want to pay for steps 1 through 9 again.

## How does it work?

There are three pieces: the OpenAI side, the Temporal side, and the glue between them.

First, the OpenAI Agents SDK side. It has only four main ideas:

- Agents: each agent is one focused helper, pairing a language model
  with instructions, tools it may use, and a list of other agents it can hand off to.
- Each agent can use a different model, and each runs as its own independent unit.
- You run an agent with something like `Runner.run` or `Runner.run_sync`.
- Or agents pass work to each other through handoffs — for example,
  a triage agent decides a question is about weather and hands off to a weather agent.

Second, the Temporal side. It also has four main ideas:

- Workflows hold your overall plan in normal code. Think of it as your app's `main`.
- Activities do the unpredictable work, such as calling an API or calling the model.
- Updates let you send new data or instructions into a running Workflow.
- Queries let you read data out of a running Workflow.

Temporal watches every Activity: when it was called, with what inputs,
whether it finished, and what it returned. It also remembers how the Workflow
combined those results. That memory is what makes resume-after-crash possible.

Third, the glue. You define agents exactly as before, then put the orchestration
inside a Temporal Workflow class with a run entrypoint.
The clever trick: OpenAI made the Runner an abstract base class,
so Temporal could supply its own Runner. Every time you call `Runner.run`,
Temporal quietly creates a Temporal Activity behind the scenes.

Your code shows no mention of Activities. You still write:

```python
result = await Runner.run(agent, input=prompt)
```

But in the Temporal dashboard you can see an Activity was invoked.
The post calls these "implicit Temporal Activities."

That same path also sends data into OpenAI's tracing system,
so you keep visibility into what the agents did.

Because everything now runs as a Workflow plus Activities,
you automatically get retries, saved state, and crash recovery.

## Where can this be used?

Anywhere you want a demo agent to survive real-world conditions.
The post walks from a tiny example to a large one:

- Hello-world: a single Assistant agent that only answers in haikus.
  Ask it about quantum computing, and it returns a three-line poem.
  Even here, that one `Runner.run` call shows up as an Activity.

- Deep research: a pipeline of many small agents working together.
  A triage agent checks if more user input is needed.
  A clarification agent gathers that input.
  Instruction, planning, and search agents do the research,
  with many search agents running in parallel.
  A writing agent produces the final report.
  Each agent execution appears as its own Activity,
  whether it came from a handoff or a parallel Workflow call.

The post also points to a scaling benefit. Without Temporal,
an agent app effectively runs in one process, so scaling is awkward:
you might need little extra triage capacity but a lot more search capacity.

With the integration, each small agent runs in its own process or thread
as a loosely coupled, event-driven system. Add more Workflow and Activity
capacity, and it goes to wherever the work actually is.

Migration is described as non-breaking: convert an existing Agents SDK app
with the outlined steps, or start Workflow-first from day one.
You can prototype against a local development instance with zero friction.

## Conclusions & takeaways

- Agent prototypes are easy, but production breaks them. This integration targets that gap directly.
- Durable Execution is the core value: wait through rate limits, retry through outages, resume after crashes.
- You do not learn a new way to define agents. Define them normally, orchestrate in a Workflow, and each run becomes an Activity.
- The same pattern stretches from one haiku agent to a parallel deep-research team.
- Beyond reliability, you get a path to horizontal scale, with capacity shared across micro-agents as needed.
- If you remember one line: build the demo fast, keep the same code, and let Temporal make it production-ready.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Durable Execution | The app remembers its progress, so it can wait, retry, and resume after crashes instead of restarting |
| Agent | A focused AI helper: one model plus instructions, tools, and rules for passing work on |
| Handoff | One agent passing control to another, like a receptionist connecting you to the right specialist |
| Guardrail | Safety bumpers around user input, to keep prompts and answers in bounds |
| Session | The app's short-term memory across turns, so the agent remembers context |
| Runner | The starter that runs an agent; Temporal supplies its own version to add reliability quietly |
| Workflow | Your overall plan written as normal code; Temporal tracks it so it can resume after failure |
| Activity | One unpredictable step, like calling a model or API, that Temporal can retry and record |
| Task queue | A named waiting line where Workflows send Activities to be picked up by workers |
| Tracing | A step-by-step record of what agents did, shown in a dashboard for debugging |
