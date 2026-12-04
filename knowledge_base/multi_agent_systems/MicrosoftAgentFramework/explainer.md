> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# microsoft/agent-framework — In Plain Language

## What is this about?

Think of Microsoft Agent Framework as a construction kit for AI helpers.

Instead of building a single chatbot that answers one question and forgets
everything, this kit helps you build assistants that can use tools, remember
context, talk to each other, and run reliably in real products.

It works in three everyday programming languages: Python, C# (.NET), and Go.
The Go part actually lives in a separate repository; Python and .NET live here.

Out of the box you get two ways to build:

- Write a little code: create an agent, give it instructions, and run it.
- Write a settings file: describe the agent in YAML, with no code changes.

A minimal example looks like this in plain words: "Create a cheerful helper
called HaikuAgent, connect it to a language model, and ask it to write a haiku
about the framework." Both the Python and .NET versions do exactly that.

The kit also includes ready-made examples organized as lessons, from "hello
agent" to tools, memory, multi-step conversations, team workflows, hosting on
the web, and full demo apps.

## Why does it matter?

A single prompt is fine for a toy demo. Real work is messier.

Imagine customer support: one helper gathers symptoms, another opens a ticket,
another routes it to the right team, and a specialist resolves it. Or imagine
research: one helper searches, one plans, one writes, and one checks the work.

This framework matters because it is built for that jump from demo to
production. It gives you:

- Teamwork patterns: helpers working in sequence, in parallel, handing off to
  each other, or chatting as a group with a manager.
- Memory and checkpoints: work can pause, restart, and continue where it
  left off instead of starting over.
- Watching and control: built-in tracing, safety checks, data rules, and a
  way for a human to approve risky steps.
- Freedom of choice: you can switch model providers — Foundry, Azure OpenAI,
  OpenAI, GitHub Copilot, and others — without rewriting everything.
- A shared foundation: Python and .NET teams use the same ideas, so a design
  in one language makes sense in the other.

In short: less custom plumbing, fewer surprises in production, and agents that
behave more like reliable coworkers than clever parrots.

## How does it work?

Picture three layers: a single helper, a team of helpers, and a place to run them.

1. A single helper: an agent plus a model plus tools.

You pick a language model, write plain instructions like "You are an upbeat
assistant," and optionally hand the agent tools such as "get the weather" or
"search the documentation." The agent calls the model, the model asks for a
tool when needed, the tool runs, and the answer comes back.

2. A team of helpers: a workflow or orchestration.

You choose a teamwork shape with a builder:

- Sequential: helper A finishes, then B, then C — like an assembly line.
- Concurrent: several helpers work at the same time, then combine results.
- Handoff: a receptionist helper passes the job to billing or support.
- Group chat: helpers discuss, with rules for who speaks next.
- Manager-led: a manager plans, assigns work, checks progress, and restarts
  stuck workers — useful for open-ended research.

Each builder ends with a simple "build" step that produces a runnable workflow.

3. A no-code option: YAML files.

Instead of code, you can describe an agent in a YAML file: its name,
instructions, which model to use, what shape the answer should take, and which
tools it may call. Workflows are also YAML: a list of steps like "call this
agent," "check a condition," "go back to an earlier step," or "finish."

4. A place to run and remember: hosting and storage.

When agents run on a server, the framework keeps conversation state, saved
sessions, and checkpoints separate from your website code. That means your web
app handles logins and routing, while the framework remembers "where were we?"

5. Guardrails and workshop tools.

There is a developer screen for testing and debugging, automatic tracing for
seeing what happened, sample checkers that verify examples still work, and
design notes that explain why things were built this way.

## Where can this be used?

Anywhere you need more than a one-shot answer:

- Customer support: troubleshoot step by step, open tickets, route to the
  right team, and escalate to a human when stuck.
- Research assistants: plan a question, search sources, write a draft, and
  review citations before answering.
- Content pipelines: one helper outlines, the next writes, and the next edits —
  for example, marketing copy for a new product.
- Study buddies: two agents play student and teacher, looping until the idea
  clicks or a turn limit is reached.
- Documentation helpers: an agent that browses official docs through a standard
  connector and answers with checkable links.
- Office automation: agents hosted as web services, connected to chat apps,
  tools, memories, and company data stores.
- Experiments: a separate lab area for trying ideas like benchmarking,
  learning from feedback, and code-writing agents.

If your task has steps, tools, memory, teamwork, or a human approver, this kit
fits. If you only need one stateless question-answer call, it is overkill.

## Conclusions & takeaways

- This is a production toolkit, not a demo toy: it focuses on teamwork,
  memory, hosting, observation, and human approval.
- You can start tiny — one agent, one model, one sentence of instructions —
  and grow to teams of specialists without changing the whole design.
- Code and no-code mix: developers write code, others can tweak YAML files.
- Provider flexibility protects you: models and hosting can change while your
  workflow shape stays the same.
- Good habits are built in: examples, tests, tracing, design records, and
  contribution rules keep a growing project understandable.
- Pick the right size: single prompt, single agent with tools, small team, or
  full hosted system — do not build a team when one helper will do.

## Jargon decoder

| Term | What it really means |
|---|---|
| Agent | An AI helper with instructions, a model, and optional tools. |
| Tool / Function call | A real action the helper can take, like checking weather or searching docs. |
| Workflow / Orchestration | A recipe for how several helpers work together. |
| Sequential / Concurrent / Handoff / Group chat | Teamwork shapes: in a line, at the same time, passing the baton, or discussing together. |
| Checkpoint | A saved progress point so work can resume after a pause or crash. |
| Session / Memory | What the helper remembers about the current conversation. |
| Human-in-the-loop | A person approves risky steps before the agent continues. |
| Provider | The company or service supplying the language model. |
| Declarative / YAML agent | An agent described in a settings file instead of code. |
| Hosting | Running agents as a lasting web service other apps can call. |
