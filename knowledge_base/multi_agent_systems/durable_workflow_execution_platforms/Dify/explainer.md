> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# langgenius/dify — In Plain Language

## What is this about?

Dify is an open-source platform for building apps on top of large language models.

Think of it as a workshop that takes you from a rough prototype to a live product.

It bundles seven building blocks: visual workflows, support for hundreds of models,
a prompt editor, a document-search pipeline, autonomous agents, operations
monitoring, and ready-made APIs.

You can run it yourself with Docker Compose, use the hosted cloud version,
or buy the enterprise edition with login and support extras.

Starting is simple: you need at least 2 CPU cores and 4 GB of RAM,
copy the example settings file, start the containers, and open the dashboard
in your browser to finish setup.

Under the hood it is a large monorepo: a Python backend, a Next.js frontend,
an agent run server, a sandbox runtime, a command-line tool, and lots of
automation around them.

## Why does it matter?

Building with language models is normally a pile of separate jobs.

You have to pick models, write prompts, connect documents, run multi-step
logic, watch quality, and ship it all somewhere safe.

Dify puts those jobs in one place so teams do not glue five tools together.

For non-experts, the visual canvas and prompt editor lower the barrier:
you can draw a workflow instead of wiring code by hand.

For engineers, the self-hosted option keeps data in your own environment,
with your own database, storage, and vector search.

For operators, built-in logging, monitoring hooks, and deployment templates
make the "day two" work — updates, settings, translations — repeatable.

The project also standardizes how contributors work: shared code owners,
review checklists, automated tests, and translation pipelines.

## How does it work?

Picture three layers: what you see, what thinks, and what runs things safely.

What you see is the web console. Builders draw workflows, manage document
collections, configure models and tools, and publish shareable chat or
workflow apps. End users then talk to those published apps.

What thinks is the Python backend. It serves the API, runs workflows,
handles document ingestion and retrieval, manages models, and schedules
background jobs. Long or heavy work is handed to background workers.

Agents are the newest layer. A separate run server assembles each agent run
from small pieces: a prompt, model settings, tools, file and shell access,
conversation history, and human-approval steps.

Each run is resumable: it can pause to ask a person a question, save its
state, and continue later with the answer.

What runs things safely is the sandbox. Agent shell commands execute in
isolated sessions with limited file access, recorded output, and snapshots
of the working home folder.

Around all this are helpers: a command-line tool that discovers server
operations from a catalog, client libraries for popular languages, typed
contracts that keep frontend and backend in sync, and end-to-end tests
that boot the whole stack in a browser.

Deployment ties it together with Compose files, an nginx gateway, and a
safety proxy that filters outgoing web requests.

## Where can this be used?

A support team can publish a chat app that answers from company documents
instead of making customers dig through PDFs and slides.

A product team can prototype a multi-step assistant — gather input, call
tools, summarize results — then expose the same logic through an API in
their own product.

Developers can give an agent a safe computer: run commands, install tools,
work with files, and stop for human approval when a decision matters.

Companies with strict data rules can self-host the whole stack, choose
their vector database, and keep secrets out of exported app packages.

Open-source teams can reuse theContributor machinery: containerized dev
setup, lint and type checks, generated API contracts, stress-test harness,
and localized docs for many languages.

Anyone automating operations can drive Dify from scripts with the CLI or
SDKs: create runs, stream answers back, upload files, and chain calls.

## Conclusions & takeaways

Dify is best understood as "app factory plus agent runtime," not just a chatbot.

Its strength is breadth: workflow drawing, document search, many models,
agents with real computer use, and shipping helpers in one repo.

Its trade-off is size: many services, settings files, and conventions to
learn before you can operate it confidently.

If you only need one model call, it is overkill. If you need prototypes
that grow into monitored, self-hosted products, that breadth pays off.

The agent-and-sandbox design is the clearest signal of direction: runs are
composable, pausable for humans, and isolated by default.

Start with the hosted or Compose version, learn the workflow and document
concepts first, and treat the advanced sandbox and multi-service setup as
step two.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Workflow | A drawn flowchart of steps: start, ask a model, use tools, end. |
| RAG pipeline | A way to feed your documents to the model so answers use them. |
| Agent | A helper that can act on its own: run commands and use tools. |
| Sandbox | A fenced-off computer where risky agent work runs safely. |
| LLMOps | Watching real usage to improve prompts, data, and models. |
| Prompt IDE | An editor for writing prompts and comparing model answers. |
| Vector store | A special database that finds documents by meaning, not keywords. |
| Backend-as-a-Service | Every feature also has an API you can call from your own code. |
| Human-in-the-loop | The agent pauses and asks a person before continuing. |
| Run snapshot | A saved checkpoint of an agent run you can resume later. |
