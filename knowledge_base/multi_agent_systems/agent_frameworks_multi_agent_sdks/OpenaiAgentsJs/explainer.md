> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# openai/openai-agents-js — In Plain Language

## What is this about?

Think of this project as a starter kit for building helpers out of language models.

Instead of one chatbot answering one question, you define a small team
of specialized helpers — called agents — that talk, use tools, and hand work back and forth.

Each agent is simple to describe: give it a name, instructions
like "you are a helpful assistant", and optionally give it abilities.

There are three flavors of agent in the kit.

A plain text agent answers questions and runs tools in a chat.

A sandbox agent gets its own computer workspace: files, folders, and commands, so it can inspect a repo or do longer work.

A realtime voice agent talks and listens with very low delay in the browser, using a microphone and speakers over WebRTC or WebSocket.

Around the agents there is a supporting cast: tools for doing things,
handoffs for passing work to another agent, guardrails for safety checks,
human approval steps for risky actions, sessions for remembering history,
and tracing for watching what happened.

The whole thing ships as normal npm packages for JavaScript and TypeScript,
works on Node.js 22+, Deno, and Bun, and works experimentally on
Cloudflare Workers. Install is one line: `npm install @openai/agents zod`.

## Why does it matter?

One big model prompt quickly turns into spaghetti when a task has steps.

This kit matters because it turns that spaghetti into a structure:
split the job, give each part to the right specialist, and keep a record.

For example, a triage agent can greet a customer, then hand an airline
seat change to a booking agent and a baggage question to an FAQ agent.

Or a research helper can split into a planner that writes search questions,
several searchers that run in parallel, and a writer that combines answers
into a report, with a checker that rejects weak results.

Safety and trust matter too. Guardrails can stop bad input or output,
a human can be asked to approve a tool call, and tracing shows every step
so you can debug and improve the workflow later.

It also matters that it is not locked to one model. The core is neutral,
with a plug-in layer for OpenAI models, other vendors through adapters,
voice transports like Twilio and Cloudflare, and hosted sandboxes
like E2B, Modal, Daytona, and Vercel.

Finally, it is maintained like serious infrastructure: docs in four
languages, runnable examples for every feature, strict tests that run on
many runtimes, and automation that checks releases and API changes.

## How does it work?

You start by creating an agent and running it.

You write a few lines: create an `Agent` with a name and instructions,
then call `run` with a question. The answer comes back as `finalOutput`.

When the agent needs to act, it calls a tool. Tools can be plain functions
you write, built-in computer or shell helpers, hosted OpenAI helpers
like web search, or tools from outside servers over MCP.

When one agent is not the right expert, it hands off. Either it calls another agent as a tool and keeps control, or it fully hands the conversation to a specialist.

Before and after important steps, guardrails can run. An input guardrail
checks the first message, an output guardrail checks the final answer,
and a tool guardrail checks every tool call. If a tripwire fires,
the run stops instead of continuing with unsafe content.

Long conversations are handled by memory. A session stores history so the
next run remembers the last one, or the app can replay history itself,
or OpenAI can keep it by conversation ID or previous response ID.

If a tool needs permission, the run pauses with an interruption. A person approves or rejects, and the same run resumes where it left off.

Under the hood the code is split into five packages: a thin `@openai/agents`
front door, a neutral `@openai/agents-core` engine, an OpenAI connector,
a realtime voice package, and an extensions package for vendors.

Developers learn from guides and copy from examples, while maintainers rely
on integration tests against a local registry, plus scripts and checks
that validate changes, lock the public API, and keep commits clean.

## Where can this be used?

Anywhere you want a language model to do multi-step work, not just chat.

Customer support is a natural fit: one triage helper routes to FAQ,
booking, or Spanish-speaking specialists.

Research and finance helpers can plan searches, fan out to many sources
in parallel, summarize each, and draft a long report with follow-ups.

Coding and workspace tasks fit sandbox agents: read files, run shell
commands, apply patches, snapshot progress, and resume later — locally,
in Docker, or on hosted sandboxes.

Voice products fit realtime agents: browser talk, phone bridges, server
controlled sessions, and mobile apps, with guardrails and transcripts.

Builders also use it for plumbing: connect outside tools over MCP, stream
answers into Next.js or Vite apps, adapt third-party models through the
AI SDK, remember users with sessions, and watch quality with traces.

In short: chatbots, co-pilots, support desks, research assistants,
coding helpers, and voice bots — wherever small experts beat one giant prompt.

## Conclusions & takeaways

This is a practical toolbox, not a theory paper.

Its big idea is small: define clear agents, give them tools, let them
delegate, check them with guardrails, involve a human when unsure,
remember history, and record everything.

Its strength is completeness: text, workspace, and voice agents share
the same ideas; docs, examples, and tests show every path; and releases
are versioned carefully so apps do not break by surprise.

If you remember one thing, remember the loop: model answers, hands off,
or calls tools — with memory, approval, and tracing around it.

Start small with one text agent, add tools and a second agent, then add
sessions and tracing. Reach for sandbox and voice only when the task
truly needs files or speech.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Agent | A named helper: a language model plus instructions and abilities. |
| Run / Runner | The engine that carries out the back-and-forth until there is an answer. |
| Tool | Something an agent can do: run a function, search the web, run code. |
| Handoff | Passing the conversation to a better-suited agent specialist. |
| Agents as tools | Asking another agent for help while the first agent stays in charge. |
| Guardrail | An automatic safety check on input, output, or a tool call. |
| Human in the loop | Pausing to ask a person to approve or reject a risky step. |
| Session | Saved conversation history so the next run remembers the last one. |
| Tracing | A step-by-step recording used to view, debug, and improve runs. |
| MCP server | An outside tool shelf the agent can borrow tools from. |
| Sandbox | A private file workspace where an agent can read and change files safely. |
| Realtime session | A live voice connection with low delay for talking and listening. |
