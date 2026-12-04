> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# apache/burr — In Plain Language

## What is this about?

Apache Burr is a Python toolkit for building software that makes decisions
step by step — chatbots, AI agents, and simulations are the headline examples.

Think of it as a flowchart you can run: you break a job into small steps,
spell out how the steps connect, and Burr runs them in order, remembers
what happened, and lets you watch it happen.

It comes in three parts that fit together.

First, a small Python library with no required dependencies. You write
ordinary Python functions and Burr treats each one as a step in the chart.

Second, a tracking screen (a web UI) that shows every run live: which step
ran, what the data looked like, and where things went wrong.

Third, a set of plug-ins: ready-made connectors for saving data, watching
runs, and working with popular tools such as databases, Streamlit,
OpenTelemetry, LangChain, Hamilton, and others.

Install is one command — `pip install "apache-burr[start]"` — and typing
`burr` starts the UI with demo data so you can click around immediately.

## Why does it matter?

Most AI and chatbot code quickly turns into spaghetti: hidden variables,
mystery branches, and no record of why the program did what it did.

Burr matters because it makes that logic visible and repeatable.

Every step declares what it reads and what it writes, so you can see
exactly which piece of data each step touches.

Every run is saved and can be resumed, so a crashed chatbot or a paused
approval does not lose its place.

Every run can be watched in the UI, annotated, and costed (how many AI
tokens each step burned), so debugging feels like replaying a recording
instead of guessing.

And Burr does not lock you into one AI vendor or framework. It works with
any language model and any way of calling it — Burr only organizes the
steps around the model, it never tells you which model to use.

In short: fewer surprises, easier debugging, and workflows you can trust
in production, not just in a demo notebook.

## How does it work?

You describe your program as a state machine — a fancy word for "a map of
steps and arrows between them."

Each step is a Python function marked with a label like
`@action(reads=[...], writes=[...])`. That label is a promise: "I will
only look at these fields, and I will only change those fields."

You then connect the steps with a builder, in plain words:

- register the steps (`with_actions`),
- draw the arrows between them (`with_transitions`),
- set the starting data (`with_state`),
- pick where to begin (`with_entrypoint`),
- then build and run the app (`build()` and `run()`).

While it runs, Burr carries a shared notebook called State from step to
step. The notebook is never edited in place — each step returns a new
version — so history stays clean and safe to replay.

Between steps, Burr checks the arrows: "given the current notebook, which
step comes next?" Arrows can be plain ("always go here") or conditional
("go here only when the counter is still small").

Around that loop Burr adds the practical machinery:

- saving and loading the notebook (SQLite, Postgres, Redis, MongoDB, and
  others), so runs survive restarts;
- running branches in parallel and merging the results back together;
- pausing for a human (`halt_before` / `halt_after`), then resuming with
  fresh input — the person stays outside the chart, Burr just waits for them;
- plug-in hooks that log, trace, or validate each step;
- streaming answers chunk by chunk so users see progress early.

Everything the app does is reported to the tracking UI: projects contain
applications, applications contain steps, and each step shows its inputs,
outputs, and state. You can annotate steps, compare runs, and see token
costs per model.

## Where can this be used?

Anywhere you need remembered, branching, reviewable steps.

- Simple and memory-aware chatbots, from a hello-world counter to a
  chatbot that remembers conversation history.
- Retrieval chat (RAG): answer from your own documents, a knowledge graph,
  or a mix of local search plus web search with self-checks.
- Multi-agent teamwork: several specialized agents plan, look things up,
  and combine answers, using Hamilton- or LangChain-style building blocks.
- Tool-calling assistants: understand a request, pick the right tool
  (weather, messages, ordering), call it, and format the result.
- Games and simulations: adventure games with hidden state, forecasting
  simulations, model-training loops.
- Streaming experiences: chat answers, images, or code that appear piece
  by piece in Streamlit or a web page.
- Web services: Burr running inside FastAPI, Streamlit, AWS Lambda, or
  Vercel, with saved state per user and tracing turned on.
- Quality control: pytest harnesses, step-by-step test cases, human
  review gates, and full replays of any run.

If the job is "remember what happened, decide what to do next, and show
your work," Burr fits.

## Conclusions & takeaways

Burr's bet is simple: draw the flowchart, keep the notebook, and record
everything — and hard problems get manageable.

For builders, that means: small testable steps, explicit connections,
automatic memory, built-in pause-for-human, and a replayable record.

For teams, that means: easier onboarding (the chart is the docs), easier
debugging (the UI is the flight recorder), and easier operations
(save/resume, parallel branches, cost tracking, release checks).

You do not need to adopt a whole AI platform to use it. Start with two
steps and one arrow — like the counter or the two-step chatbot — then add
memory, branching, humans, and plug-ins only where they earn their keep.

The examples library, the step-by-step docs, and the one-command demo UI
exist so you can learn by running, not just by reading.

## Jargon decoder

| Term | What it really means |
| ---- | -------------------- |
| State machine | A map of steps plus arrows saying which step can follow which |
| Action | One step in the map — a Python function that reads some fields and writes some fields |
| State | The shared notebook carried from step to step; each step returns a new copy |
| Transition | An arrow between steps, optionally with a rule like "only when safe is true" |
| Entrypoint | The step where a run starts |
| Persister | A save/load plug-in (e.g. SQLite) that remembers the notebook between runs |
| Tracker | A reporter that sends each step's activity to the UI for watching later |
| Hook | A small add-on that runs before or after each step, e.g. to log or validate |
| Span / trace | A timed label around part of a step, so you can see what took long and what it cost |
| Halt before / after | A planned pause point so a human can review or supply input before continuing |
