> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# SolaceLabs/solace-agent-mesh — In Plain Language

## What is this about?

Solace Agent Mesh is an open-source toolkit for building teams of AI helpers
that work together instead of one giant chatbot doing everything.

Think of it like a small company: you ask the front desk a question, and the
front desk (called the Orchestrator) figures out which specialist should handle
it — one that reads databases, one that makes images, one that reads web pages,
one that converts documents — and then hands the work over.

The specialists talk to each other through a shared message system (the Solace
event broker), so no one needs to know where the others live or how busy they
are. Messages just arrive on the right topic, like mail sorted into pigeonholes.

Important note: the Python version described here is deprecated and read-only.
It still works as a reference, but it gets no new features, fixes, or security
updates. Solace points users to the newer Agent Mesh product and desktop app.

You set everything up with a command-line helper called `sam`: `sam init`
creates a project, `sam add` adds a new helper, and `sam run` starts the team.
A click-through setup wizard exists too, for people who prefer forms over flags.

## Why does it matter?

One AI model trying to do everything gets messy: it needs every password, every
file, and every skill at once, which is fragile and hard to grow.

Splitting the work into specialists solves several real problems:

- Each helper can have its own instructions, model, and tools, so a diagram
  maker never touches your database password.
- You can add, remove, or upgrade one helper without rebuilding the whole team.
- The shared message system keeps things fast and loose: helpers work at the
  same time and hand off files and results without waiting in a single line.
- Work can start small on a laptop and later move to servers or containers
  with the same configuration files.
- Built-in scorekeeping (did the right tool run? was the answer close? what did
  a judge model think?) lets you test whether changes actually helped.

In short, it turns "a clever demo" into something closer to dependable office
machinery: repeatable, testable, and extendable.

## How does it work?

The flow has roughly five stages, from setup to conversation to checking.

First, you describe your team in plain configuration files. These say things
like "there is a helper named WebAgent, it may browse the web, it stores files
here, and it is allowed to talk to these teammates." Shared defaults (which
message server, which AI model) live in one place so every file can reuse them.

Second, when you start the project, each helper connects to the message broker
and announces itself with a small business card: what it can do and which
inputs it accepts. The Orchestrator reads those cards to decide who does what.

Third, you talk to the team through a door called a gateway: a chat web page, a
REST API, Slack, or a webhook. The gateway translates your message into the
standard agent-to-agent format and posts it on the broker under your team's
private topic area.

Fourth, the Orchestrator breaks your request into steps. It may call one helper
directly, run several in sequence or in parallel, branch on answers, repeat a
check in a loop, or follow a fixed recipe called a workflow. Helpers pass files
(artifacts) by reference or embedded content, fill in live placeholders in
answers (dynamic embeds), and report progress as they go.

Fifth, everything is stored and checked. Conversations and files land in session
and artifact storage (memory, local disk, S3, or Azure). A separate evaluation
runner can replay scripted test suites, grade each run, and build an HTML report
with charts, so you can see what improved and what broke.

## Where can this be used?

Anywhere a question needs more than one skill or more than one step:

- Office paperwork: convert PDFs and spreadsheets to readable text, make charts
  from CSV files, and bundle the results into a report.
- Research help: search the web, summarize pages, and keep the sources attached
  to the answer.
- Creative support: draw diagrams from a text description, describe pictures,
  or turn written dialogue into spoken audio.
- Data chores: query a company database in plain language, reshape results, and
  hand back a file instead of a wall of text.
- Customer front ends: answer chat questions on a website or in Slack, and pass
  hard cases to the right specialist behind the scenes.
- connecting outside help: wrap an external service as a proxied agent, so the
  rest of the team can call it like any other teammate.
- Repeatable pipelines: encode a fixed recipe (validate order, enrich customer,
  check stock, compute price) as a workflow that runs the same way every time.

If the job is a single one-shot question, this machinery is overkill. It pays
off when tasks repeat, need several tools, or must be audited later.

## Conclusions & takeaways

Solace Agent Mesh is best understood as plumbing for AI teamwork: a standard
way for specialized helpers to find each other, share files, and split work
over reliable messaging, all described in reusable config files.

Its strengths are modularity (add one helper at a time), flexibility (many
doors in: web, API, Slack), and built-in testing and reporting rather than raw
model cleverness. The templates, examples, and presets make a basic team quick
to start, while plugins and custom gateways leave room to grow.

The main caveat is status: this Python codebase is archived as a reference.
Treat it as a learning resource and a working prototype, and plan any new
production work on the supported successor.

If you remember one idea, make it this: describe the team on paper, let the
message system carry the work, and let the Orchestrator do the delegating.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Agent | One AI helper with a name, a job description, and its own tools. |
| Orchestrator | The front-desk helper that splits your request and picks who does each part. |
| Gateway | A door into the team: the chat page, API, Slack, or webhook you actually touch. |
| Event mesh / broker | The shared post office that carries messages between helpers by topic. |
| A2A protocol | The agreed envelope format so any helper can read any other helper's mail. |
| Artifact | A file the team makes or shares, like a report, image, or audio clip. |
| Tool | A single skill a helper can call, such as querying data or making a chart. |
| Embed | A live placeholder in an answer that gets filled in with real data or files. |
| Workflow | A fixed step-by-step recipe, used when you want the same path every time. |
| Session service | The team's short-term memory: who said what in each conversation. |
| Namespace | The team's private label on the message system, keeping its mail separate. |
| Plugin | A ready-made extra helper or connector you can install instead of building. |
