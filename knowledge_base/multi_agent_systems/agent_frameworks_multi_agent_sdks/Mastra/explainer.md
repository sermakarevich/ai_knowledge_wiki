> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# mastra-ai/mastra — In Plain Language

## What is this about?

Mastra is a toolkit for building software that uses large language models (LLMs).

Think of it this way: an LLM on its own can only answer questions in a chat
window. Mastra turns that raw ability into real applications — assistants that
remember you, use tools, follow multi-step plans, and run reliably in
production.

It is written in TypeScript (the language of most modern web apps), and it
covers the whole journey: start a project with one command
(`npm create mastra@latest`), experiment in a local dashboard called Studio
(at `http://localhost:4111`), then ship the same code as a server.

Under the hood it has two core building blocks. The first is the **agent**:
a loop where the model reasons about a goal, picks a tool, looks at the
result, and repeats until the job is done. The second is the **workflow**:
an explicit step-by-step plan (do A, then B, branch on C) for processes
that must run in a fixed order.

It also solves the boring-but-hard problems: talking to 40+ model providers
through one interface, remembering conversation history, pausing to ask a
human for approval, and surviving server restarts without losing progress.

## Why does it matter?

Building with LLMs looks easy in a demo and gets hard fast in practice.

Models forget things between messages. They call tools with bad arguments.
Long tasks crash halfway and start over. Each model vendor has a different
interface, so switching from one to another means rewriting code. And once
an app is live, nobody can see why it made a bad decision.

Mastra matters because it treats these as framework problems, not problems
every team should re-solve. Memory, tool calling, human approval,
observability (tracing what happened), and evaluation (measuring quality)
come built in rather than bolted on.

It also matters because it is honest about control. Fully autonomous agents
are powerful but unpredictable; fixed step-by-step plans are predictable but
rigid. Mastra offers both and lets teams mix them — for example, letting an
agent route work freely but gating completion on real checks like "do the
tests pass," an idea the project explored under the name Ralph Wiggum.

Finally, it is mostly open source (Apache-2.0), with only enterprise-only
directories under a separate license — so small teams can adopt it freely
while larger ones pay for extras.

## How does it work?

A Mastra app is assembled from a handful of parts that snap together.

You define **agents** (goal + model + tools + instructions) and **tools**
(small functions with declared inputs and outputs, like "search the web" or
"look up a customer"). At runtime the agent loops: think, call a tool, read
the result, repeat — until it produces a final answer or hits a stop limit.

For processes that need guarantees, you define **workflows** instead: a
graph of steps with explicit sequencing (`.then()`), choices (`.branch()`),
and parallel work (`.parallel()`). A workflow can pause mid-run to ask a
human something ("approve this refund?"), save its state to storage, and
resume days later exactly where it stopped.

Everything persists through **stores**: plug-in adapters for databases
(Postgres, LibSQL, MongoDB, Redis, and 25+ more) and vector databases
(for semantic memory — finding past messages by meaning, not keywords).
A shared test harness pins the same behavior across every adapter, so
switching databases does not change app semantics.

For durability at scale, workflows can run on external engines (Inngest or
Temporal) that checkpoint each step, and events travel over a PubSub
transport (Redis Streams, Google Cloud Pub/Sub) so work survives crashes
and spreads across machines.

The app is exposed through **server adapters** (Express, Fastify, Hono,
Next.js, and more all mount the same routes), consumed by **client SDKs**
(a typed JS client, React hooks like `useChat`, streaming chat endpoints),
and watched through **observability** (traces, logs, and metrics exported
to the database, OpenTelemetry, Langfuse, PostHog, Sentry, and others).

Around the edges: **auth providers** (Auth0, Clerk, Firebase, Google, Okta
and more) verify users and map groups to permissions; **voice providers**
add speech in and out; **browser tools** let agents click and read web
pages; **channels** connect agents to Slack and Discord; and **deployers**
package the app for Mastra Cloud, Cloudflare, Vercel, Netlify, or sandboxes.

## Where can this be used?

- **Customer support bots** that remember past conversations, look up
  orders with tools, and pause for a human agent on tricky cases.
- **Coding assistants** that drive editors, terminals, and browsers —
  the repo even ships its own one (MastraCode) plus wrappers for
  external runtimes (Claude, Cursor, OpenAI SDKs).
- **Research and search agents** using the built-in web search/fetch
  integrations (Tavily, Perplexity, BrightData, Parallel) to gather
  and summarize information.
- **Voice call centers**, with turn-by-turn phone handling, memory per
  caller, and text-to-speech/speech-to-text vendors to choose from.
- **Back-office automation**: refund flows, onboarding checklists,
  stand-up digests, document Q&A — anywhere a repeatable multi-step
  process benefits from a little judgment per step.
- **Embedded copilots** inside existing React/Next.js products, via the
  client SDKs and streaming UI routes, without rebuilding the app.

Starter templates exist for many of these, scaffolded with
`npx create-mastra@latest --template <name>`.

## Conclusions & takeaways

- Mastra's bet: AI apps need a framework the way web apps needed Rails —
  agents and workflows are the new routes and controllers.
- Its signature move is pairing freedom with control: autonomous agents
  for open-ended work, explicit workflows for anything auditable, and
  human-in-the-loop pauses where stakes are high.
- The moat is breadth plus sameness: dozens of storage, auth, voice,
  and deploy targets behind uniform interfaces, so teams swap vendors
  without rewriting app logic.
- Watch the complexity bill: a monorepo of ~9,000 files across 29+
  packages is powerful but heavy; small projects should start from a
  template and ignore most of it.
- Open core with paid enterprise extras is the deal — fine for most
  users, but check the `ee/` license before betting production on
  enterprise-only features.

## Jargon decoder

| Term | Plain definition |
|---|---|
| Agent | A loop where the model thinks, uses a tool, reads the result, and repeats until done. |
| Tool | A single capability you hand an agent, e.g. "search the web" — a function with declared inputs and outputs. |
| Workflow | A fixed multi-step plan with explicit order, branches, and parallel steps. |
| Model routing | One interface for 40+ AI providers, so swapping models rarely means rewriting code. |
| Memory | Stored conversation history plus summaries, so the agent stays coherent across sessions. |
| Vector database | A store that finds things by meaning ("find similar past chats"), used for long-term recall. |
| Human-in-the-loop | The ability to pause an agent or workflow, ask a person, then resume where it stopped. |
| Observability | Tracing, logs, and metrics showing what the agent did and why — the flight recorder. |
| Evals / scorers | Automated grades for agent answers, used to measure and improve quality over time. |
| Deployer | A packager that bundles the app for a hosting target (cloud, Vercel, edge, sandbox). |
| PubSub | A messenger service between app parts or machines, so events survive crashes. |
| MCP | An open plug-in standard letting tools and agents work across different vendors' systems. |
