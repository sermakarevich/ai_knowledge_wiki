> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# julep-ai/julep — In Plain Language

## What is this about?

Julep is a toolkit for building AI agents that do real work reliably.

Most AI agents today are written as loose scripts: call the model, call a tool,
hope nothing crashes. Julep replaces that with a simple idea — describe
your agent as a clear step-by-step plan, and let the system run that plan safely.

You write ordinary Python. A decorator called `@flow` turns your function
into a visible plan: look up a ticket, clean up the data, ask the model, combine.

Once written, that plan is frozen into a fixed blueprint. The blueprint can be
tested on your laptop with no API key, inspected step by step, and then run
in production where it survives crashes and restarts.

In short: you describe what should happen, Julep makes sure it
happens correctly, even when machines fail or tools misbehave.

## Why does it matter?

AI agents fail in predictable ways, and Julep addresses each one.

First, crashes. A long-running agent can die halfway through — the server
restarts, the network drops, the process gets killed. Normally you lose
everything. Julep's plans pick up where they left off, because every step
is recorded by a durable engine.

Second, unsafe retries. Retrying a read is harmless, but retrying "sending
an email" or "charging a card" twice is a disaster. Julep labels each tool
with what it does, so dangerous steps are never blindly retried and risky
sends can require a human to approve them.

Third, mystery. When an agent gives a strange answer, you want to know why.
Julep keeps a step-by-step trace of every run — what was planned, what
actually happened, and what failed — so you can replay and debug it.

Fourth, changing tools. Outside services change their interfaces all the time.
Julep takes a snapshot of every tool your agent may touch and checks it before
doing real work, failing loudly instead of doing the wrong thing quietly.

Finally, secrets. Passwords and API keys should never leak into logs or stored
history. Julep keeps them in a write-only vault, passes them only where needed,
and scrubs them from everything it records.

## How does it work?

Think of it in five stages: write, freeze, check, run, and observe.

**1. Write the plan in Python.**

You mark small functions as tools (things that touch the world, like looking
up a ticket) or pures (simple data cleanup with no side effects). Then you write
a `@flow` function connecting them, with helpers for thinking (asking the model),
branching (if/else choices), and fan-out (same work over a list in parallel).

There is also an `Agent` style for open-ended helpers that loop: the model may
finish, hand off to a human, call one allowed tool, or call one pre-approved
sub-plan — nothing else.

**2. Freeze it into a blueprint.**

A command called `deploy` turns your Python into a frozen, content-hashed
document. Every tool, prompt, and helper is pinned by its exact content, so
what you tested is exactly what will run later.

**3. Check it before it runs.**

The system validates the shape of the plan, confirms every tool is allowed, and
admits risky patterns (like races where several options compete) only when
provably safe. You can dry-run the whole thing locally with fake models, free.

**4. Run it durably.**

In production the frozen blueprint runs on a durable engine such as Temporal,
with lighter options for Postgres-backed or local runs. Tool and model calls
become tracked activities; big sub-plans become child runs behind a firewall;
long agents run as bounded loops with spending limits so they cannot run forever.

Workers that ship your plan need no custom build per agent. A single generic
worker image downloads your signed bundle of plans and runs it, verifying first.

**5. Observe and manage it.**

A command-line tool manages a whole folder of agents: list, show details, draw
the dependency graph, run, validate, test, and trace a past run. A self-hosted
control plane adds a web API, sealed secret storage, and deployment commands
that publish an immutable release per lane and reconcile workers to match.

## Where can this be used?

The included examples show the range of everyday uses.

Customer support is the classic case: look up a ticket, draft a reply with the
model, and return the combined result. Approval-gated email adds a human
checkpoint before anything irreversible is sent.

Batch work shines: grade a list of records, summarize a batch of episodes, or
label clusters of items — fan out over the list with a parallelism limit, then
merge the results with a small reducer.

Tool-connected helpers use frozen snapshots of outside services, so a memory or
episode service can be read and written safely even as its interface evolves.

One-call prompt packages describe a single model call with a settings file, a
prompt template, and a response schema — handy for triage or de-duplication.

For operations, teams run the same agents on a laptop for testing, on a durable
cluster for production with autoscaling workers, and export traces to
observability dashboards for cost and latency review.

## Conclusions & takeaways

Julep treats agents like engineered pipelines, not clever scripts.

The big takeaway is separation: what you mean (the Python plan) is kept apart
from how it runs (the durable engine) and what it may touch (the frozen tool
list). That separation is what buys crash recovery, safe retries, explanations.

The second takeaway is caution by default. Dangerous actions need approval,
unknown tools are denied, changed tool interfaces stop the run, and secrets
are hidden everywhere. You relax these rules explicitly, not by accident.

The third takeaway is reproducibility. Frozen blueprints, golden test files pinning
the wire format, replayed history checks, and executable docs mean the example
you ran yesterday still runs tomorrow.

If you remember one sentence: write a clear plan in Python, freeze it,
and let Julep carry it through crashes, retries, and audits.

## Jargon decoder

| Term | What it really means |
|---|---|
| Flow | A step-by-step agent plan written in Python |
| Tool | A function that touches the outside world, like a search or send |
| Pure | A tiny data-cleanup function with no side effects |
| Reasoner / think | Asking the language model to produce an answer |
| Deploy / freeze | Locking the plan and its tools into an unchangeable blueprint |
| Dry run | A free local test with fake models and tools |
| Durable execution | The run survives crashes and resumes where it stopped |
| Capability / effect | A label saying what a tool may do and whether it is safe to retry |
| MCP snapshot | A frozen copy of an outside service's tool list, checked before work |
| Projection / trace | The step-by-step replayable record of a run |
| Lane / release | A named production destination and the version published to it |
| WASM sandbox | An isolated box where untrusted helper code runs safely |
