> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# google/adk-python — In Plain Language

## What is this about?

Think of google/adk-python as a construction kit for AI helpers.

Instead of writing one giant chatbot prompt, you write small
Python pieces — an "agent" that knows how to talk, and a "workflow"
that says which piece runs after which.

The kit is called the Agent Development Kit (ADK), version 2.0.
It is open-source, written in Python, and built around plain code
rather than clicking through a website.

In everyday terms: you describe a helper ("greet the user warmly"),
give it abilities ("look up the weather"), and then draw a map
of how several helpers work together ("first pick a fruit,
then explain why it is healthy").

The same kit also covers the boring-but-important parts:
running your helper on your laptop, testing whether it answers well,
and shipping it to the cloud so other people can use it.

## Why does it matter?

Before kits like this, connecting a language model to real work
was fiddly: every project reinvented memory, tool calls, retries,
and teamwork between models.

ADK matters because it standardizes those hard parts:

- One way to give a model tools, whether that is a web search,
  a database query, or your own Python function.
- One way to remember things, from a single chat to facts
  that survive across many chats.
- One way to combine helpers, from a simple two-step chain
  to teams of specialists with routing, parallel work, and retries.
- One way to run, test, and deploy, so what works on your laptop
  can move to a server without being rewritten.

It is built to work best with Google's Gemini models, but it is
not locked to them — you can plug in other models and still use
the same structure. That keeps projects portable instead of
trapped inside one provider.

## How does it work?

Picture a small theatre company with a stage manager.

The actors are Agents. Each one has a name, written instructions
("you are a helpful assistant"), and a toolbox of functions it may call.
Most actors are language-model actors; they think in words and call
tools when they need facts or actions.

The script is a Workflow. It is a map of steps connected by arrows:
start here, then do this, then split into parallel tasks and join
the results back together. Steps can be plain functions, AI actors,
or even whole smaller workflows nested inside.

The stage manager is the Runner. When a user sends a message, the
Runner opens the right conversation file (a Session), hands the actor
everything it needs (an InvocationContext), collects the Events the
actor produces, saves files (Artifacts) and long-term memories, and
streams the answer back.

Three everyday mechanics make this feel solid:

- State with labels. Notes are tagged by who can see them: just this
  chat, the whole app, one user across chats, or throwaway notes
  that vanish after the turn.
- Pauses for humans. A step can stop and ask a person a question
  ("approve this refund?"), wait for the answer, and then continue.
- Delegation. One agent can hand a job to another, either as a free
  chat-style handover or as a strict task ("do this and report back
  with a result in this shape").

You build and run it with short commands: install with pip,
try it with `adk run` or a browser playground with `adk web`,
check quality with `adk eval`, and ship it with `adk deploy`.

## Where can this be used?

Anywhere you want a model to do multi-step work reliably:

- Customer helpers that look things up, file tickets, and explain answers.
- Office assistants that read files, run checks, and draft reports.
- Data helpers that query databases, chart results, and summarize findings.
- Teams of specialists: one agent plans, another searches, a third writes,
  coordinated through the workflow map.
- Services that talk to other services: one ADK helper can call another
  over the network, so companies can connect agents built by different teams.
- Voice and live helpers, where speech, text, and tool calls happen
  at the same time without blocking each other.

The project also ships hundreds of small runnable examples and a large
test suite, so teams can copy a pattern (approvals, parallel workers,
retries, evaluations) instead of inventing it from scratch.

## Conclusions & takeaways

- ADK turns "a clever prompt" into "a real program": agents plus
  a visible workflow map plus tools, memory, and tests.
- Its core deal is simple: Agents do the thinking, Workflows set
  the order, the Runner handles the plumbing.
- Memory and state rules keep chats coherent without leaking
  private facts where they do not belong.
- Human-in-the-loop pauses and structured delegation make it safer
  to let agents act in the real world.
- Because it is code-first and deployment-neutral, prototypes can
  grow into production systems without a rewrite.
- The trade-off is learning the map: routing, branches, retries, and
  session scopes take a little study, but they replace a lot of
  fragile custom glue code.

## Jargon decoder

| Term | What it means in plain words |
|------|-------------------------------|
| Agent | One AI helper with instructions and tools; the "actor". |
| Workflow | The map of steps and arrows saying what runs after what. |
| Runner | The stage manager that runs each turn and saves the results. |
| Session | The file for one conversation: who said what, plus saved notes. |
| State | Shared notes, labeled so the right people and chats can see them. |
| Tool | A function an agent may call, like search, math, or a database lookup. |
| Event | One recorded happening: a message, a tool call, or a decision. |
| Context | The bundle handed to a step: its notes, files, and controls. |
| A2A | A common language letting one agent call another over the network. |
| Human-in-the-loop | A planned pause where a person must approve or answer before continuing. |
