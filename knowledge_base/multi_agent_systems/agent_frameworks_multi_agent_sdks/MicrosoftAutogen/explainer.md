> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# microsoft/autogen — In Plain Language

In one sentence: AutoGen is a toolkit for building teams of AI agents that
talk to each other (and to people) to get work done — now in maintenance mode,
with new projects pointed at its successor, Microsoft Agent Framework.

## What is this about?

Imagine you want not one chatbot but a small crew: one agent that writes code,
another that browses the web, another that checks the work, plus a human who
can step in when needed. AutoGen is the scaffolding for that crew.

It gives you ready-made building blocks for agents, the messaging system they
use to talk, ready-made connections to language models and tools, and a
point-and-click studio for trying ideas without writing code.

Concretely, the project ships two parallel implementations — Python and .NET —
plus shared message contracts, design documents, a benchmark suite, and a web
based builder called AutoGen Studio.

One important status note: AutoGen will not get new features. It is community
managed, and Microsoft directs new users to Microsoft Agent Framework, with a
migration guide for existing users.

## Why does it matter?

A single language model is good at answering one question. Many real jobs need
more than that: planning, using tools, running code, checking results, asking
a person for approval, and splitting work across specialists.

AutoGen mattered because it turned those messy patterns into reusable parts.
Instead of wiring every conversation by hand, you could pick a ready-made team
shape — a pair chat, a round-robin group, a task-delegating assistant — and
plug in models, tools, and stop rules.

It also mattered as an experiment that others learned from. Built in Microsoft
Research, its orchestration patterns inspired a wave of multi-agent tools, and
its lessons fed directly into the enterprise-ready successor.

Finally, it treated safety as part of the design: run generated code in
containers, keep a human in the loop, limit what each agent can see and do,
and reuse the safety filters of the underlying models.

## How does it work?

Think of AutoGen as layers stacked on top of each other.

At the bottom is the Core layer. Every agent gets an address (a type plus a
key, like "coder / default"), and a runtime delivers messages. Agents can send
a message to one specific agent or publish an event to a topic that several
agents subscribe to. If a message arrives for an agent that does not exist yet,
the runtime can create it on demand.

Above that sits AgentChat: simpler, ready-to-use conversation shapes. You get
chat agents such as assistants and user proxies, teams such as round-robin or
selector-based groups, handoffs where one agent passes control to another, and
stop conditions such as "stop after ten messages" or "stop when someone says
TERMINATE". Conditions can even be combined with and/or logic.

The Extensions layer plugs in the outside world: model clients for OpenAI,
Azure, Anthropic, Mistral, Gemini, Ollama and others, sandboxed code runners
(local or Docker-based), web browsers, file tools, memory stores, and tool
protocols such as MCP. A showcase team called Magentic-One bundles browsing,
coding, and file handling into one crew.

Across languages, shared Protobuf and gRPC contracts keep Python and .NET
agents speaking the same message language, with CloudEvent envelopes carrying
each event's identity, source, and type.

Around all of this are developer tools: AutoGen Studio for no-code building,
AutoGen Bench for scoring agent performance, automated checks and signed
releases for Python and .NET, and a one-click dev container that sets up both
runtimes side by side.

## Where can this be used?

- Coding and data helpers: an agent writes code, another runs it in a sandbox,
  a checker reviews the output, and a person approves risky steps.
- Research assistants: one agent searches files or the web, another summarizes,
  another keeps notes in memory across sessions.
- Customer or team copilots: a general assistant delegates math, chemistry, or
  domain questions to specialist sub-agents exposed as tools.
- Prototyping without code: non-developers assemble agents, models, tools, and
  teams in Studio, then export or harden the design later.
- Cross-language systems: Python and .NET agents cooperate over the same
  message contracts, with in-process use for demos and distributed hosting for
  larger deployments.

The honest boundary: treat AutoGen as a proven prototype base, not a growing
platform. Start new production work on Microsoft Agent Framework, and keep
human review plus container isolation wherever agents run code or touch data.

## Conclusions & takeaways

AutoGen showed that multi-agent apps work best as layers: addresses and
topics at the bottom, team shapes in the middle, model and tool plugs on top.

Its practical recipe — specialist agents, clear stop rules, tool sandboxes,
and human checkpoints — still applies even if you build on its successor.

If you remember three things: crews beat lone chatbots for complex jobs,
messaging plus subscriptions is what makes a crew manageable, and safety
habits (containers, approvals, least privilege) are part of the architecture.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Agent | A software helper with a name and a job, powered by a language model |
| Team | A group of agents with rules for who speaks next and when to stop |
| Runtime | The post office: delivers direct messages and topic broadcasts |
| Topic | A named channel agents subscribe to, like "code reviews" |
| Subscription | A rule mapping a topic to the agent that should handle it |
| Handoff | One agent passing the task to a better-suited teammate |
| Termination condition | A stop rule, such as a message limit or a keyword |
| Workbench / tool | A safe plug that lets an agent use a browser, code runner, or API |
| Model client | The adapter connecting an agent to a specific AI model provider |
| Magentic-One | A ready-made demo crew for browsing, coding, and files |
| AutoGen Studio | The no-code web app for building and running agent teams |
| Agent Framework | Microsoft's newer, supported successor to AutoGen |
