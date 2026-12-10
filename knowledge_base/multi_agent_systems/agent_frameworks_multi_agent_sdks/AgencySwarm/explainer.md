> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# VRSEN/agency-swarm — In Plain Language

## What is this about?

Agency Swarm is a toolkit for building teams of AI assistants that work together.

Instead of one chatbot doing everything, you set up several specialists.
Each one has its own job description, its own instructions, and its own tools.

Think of it like a small company. You might have a manager, a researcher,
and a report writer. A customer talks to the manager, and the manager
asks the specialists for help behind the scenes.

The project builds on top of OpenAI's agent software. It adds the missing
"teamwork" layer: who can talk to whom, what is shared, and how the team
is served to users as a web service or a voice call.

You install it with one command (`pip install agency-swarm`), write a bit
of Python, and you get runnable demos: a terminal chat, a web UI, or an
API endpoint other programs can call.

## Why does it matter?

One giant AI prompt becomes messy fast. It forgets things, mixes up roles,
and is hard to test or fix.

Splitting work across a team fixes that:

- Each agent stays focused. The researcher researches; the writer writes.
- Rules are explicit. You write down who is allowed to contact whom,
  so conversations stay predictable instead of chaotic.
- Knowledge can be shared safely. Agents pass notes through a shared
  notepad instead of stuffing everything into chat messages.
- Quality can be checked. You can add checkers that block off-topic
  questions or retry bad answers automatically.
- It is built for real use. Conversation history can be saved and reloaded,
  usage and cost can be tracked, and the whole team can be served over
  the web with login tokens and live streaming.

There is also a full manual, dozens of runnable examples, and a large test
suite, so you are copying working patterns rather than starting from zero.

## How does it work?

You define the team in plain Python in five everyday steps.

First, you give each agent a role: a name, a set of instructions, and a
model to run on. One agent is the entry point — the "front desk" the user
talks to first.

Second, you give agents tools. A tool is just a small function, like "look
up customer data" or "search the web." Inputs are checked automatically,
so bad data is caught early.

Third, you draw the org chart. These are called communication flows. You
write things like "the manager can talk to the developer," and the system
enforces it. There are two styles: ask-a-colleague (quick question, then
continue your own work) and hand-off (pass the whole task to someone else).

Fourth, agents collaborate at run time. When one agent needs help, it calls
a built-in messaging tool, the other agent does its part, and the answer
comes back. Shared facts live in a common memory, and each pair of agents
keeps its own conversation thread so histories do not get tangled.

Finally, you run and serve the team. During development you chat in the
terminal or a demo web page and view the org chart as an interactive
diagram. For production you serve the team as a web API, a tool server
for other AIs, or a voice agent. Safety checks, reminders, file search,
and cost tracking wrap around the whole run.

A built-in helper system can even scaffold a new team for you: research
available integrations, draft a short plan, create the folders and
instructions, add the tools, then test with sample questions until it passes.

## Where can this be used?

- Customer support: a front agent talks to the user while specialist
  agents look up orders, check policies, and draft replies.
- Finance and reporting: one agent fetches market data, another scores
  risk, and a third writes the final report in a fixed format.
- Document helpers: agents search uploaded files or trusted websites
  and answer with citations, instead of guessing.
- Software teams: a lead splits tasks between developer and security
  agents, each with its own tools and checks.
- Voice and chat products: the same team powers a terminal demo today
  and a website widget, phone call, or Slack integration tomorrow.
- Mixed-model setups: most agents run on OpenAI models while specific
  agents route to other providers for research or cost reasons.

If the job looks like "several experts plus shared notes plus review
steps," this toolkit fits.

## Conclusions & takeaways

Agency Swarm treats groups of AI agents like a real organization: clear
roles, clear reporting lines, shared memory, and review steps.

That structure makes complex jobs more reliable, easier to understand,
and easier to ship as a product. Examples and tests carry much of the
weight, so new teams reuse proven patterns for messaging, memory,
streaming, files, and web serving.

The trade-off is upfront design: you must decide the roles, the allowed
conversations, and the checks. But once that org chart exists, the system
handles the plumbing — threads, memory, tools, retries, and serving —
so you can focus on what each team member should actually do.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Agent | One AI assistant with a name, a job description, and its own tools. |
| Agency | The whole team: the agents plus the rules for how they work together. |
| Communication flow | A written rule saying who is allowed to talk to whom, and in which direction. |
| SendMessage | The "ask a colleague" action: get help but keep working on your own task. |
| Handoff | The "pass the task along" action: hand full control to another agent. |
| Tool | A small skill an agent can use, such as searching files or calling an API. |
| Shared context | A common notepad all agents can read and write without chatting. |
| Guardrail | An automatic checker that blocks off-topic input or retries a bad answer. |
| Thread | The saved chat history for one conversation, so work can pause and resume. |
| FastAPI serving | Turning the team into a website endpoint other programs can call. |
