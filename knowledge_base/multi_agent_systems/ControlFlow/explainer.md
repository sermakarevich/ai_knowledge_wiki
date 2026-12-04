> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# PrefectHQ/ControlFlow — In Plain Language

## What is this about?

ControlFlow is a Python toolkit for building workflows where AI agents do the work.

Think of it like managing a small team. You write down a clear job to be done,
you pick which AI helpers should do it, and you put the jobs together
into a larger project.

The whole project is built around three building blocks: tasks, agents, and flows.

A task is one clear job, such as "summarize this text" or "pick a research topic."
An agent is an AI helper with its own instructions, tools, and memory.
A flow is the shared workspace where tasks happen, keeping the history
and background facts everyone can see.

The simplest use is a single line: ask a question and get an answer back.
The toolkit creates a helper and a workspace for you automatically.

Behind the scenes, this project is now archived. Its next-generation engine
was folded into another Prefect project called Marvin.

## Why does it matter?

Giving raw instructions to a language model is easy, but building something
reliable with it is hard.

Without structure, answers come back in random shapes, steps cannot be watched,
and it is unclear which helper did what.

ControlFlow matters because it adds guardrails without taking away flexibility.

It breaks big AI jobs into small steps you can see and check.
It turns chatty AI answers into neat, typed results your normal code can use,
like a number, a category, or a filled-in form.
It lets you give different helpers different skills and personalities.
It keeps a shared record of what happened, so you can debug and monitor work.
And it connects to everyday tools: your own Python functions, web pages,
files, memory stores, and Prefect for observability.

In short: it bridges free-form AI talk and predictable software behavior.

## How does it work?

You start by describing what you want in plain words.

For a simple job, you call one function with a sentence, and you get a result.
You can also say what shape the answer should take, such as text, a number,
a category from a list, or a structured form.

For bigger jobs, you define tasks with extra detail: background facts,
special instructions, which helpers may work on them, and which tasks
must finish first.

Then you choose or create agents. An agent can have a name, a short role
description, detailed instructions, its own tools, its own memory, and its
own language model. If a task does not name an agent, it borrows one
from its parent task, then the flow, then a built-in default.

You group related tasks into a flow. A flow is like a chat thread with memory:
it holds the conversation history, shared background facts, and common tools.
Flows can nest, so a private side-task can keep sensitive details hidden
while the main flow only sees the cleaned-up result.

When you press run, a coordinator takes over. It picks which agent speaks next,
passes the history and tools to the language model, runs any tool the model asks for,
records the events, and checks whether the work is done.

It keeps looping until a stop rule fires: all jobs done, enough jobs done,
a failure happened, or a limit on calls or turns was reached.

Along the way you can watch the work live, ask the user questions,
remember facts for later, or stop early when you already have enough answers.

## Where can this be used?

Anywhere you want AI to do structured, multi-step work instead of
answering one isolated question.

It fits everyday text jobs: summarizing documents, translating,
explaining code, cleaning names and addresses, hiding personal details.

It fits sorting and measuring: labeling headlines, scoring sentiment,
pulling names and dates out of text.

It fits interactive helpers: a language tutor that chats back and forth,
a game that asks whether to play again, a form that works with the user
to pick a topic before writing a proposal.

It fits teamwork between AIs: two debaters arguing opposite sides while
a moderator picks the winner, or a group discussion where each voice
must speak at least once.

It fits helpers with memory: remembering a favorite color, preference,
or past conversation, backed by a simple local store or a database.

And it fits larger apps: a customer-service router that trains new agents,
a research crew that stops after two topics or a call budget,
or a chat bot that gates, researches, checks, and answers questions.

## Conclusions & takeaways

ControlFlow shows a simple recipe for agentic work: clear task, skilled helper,
shared workspace, watched coordination.

Its strength is balance. Beginners get a one-line way to ask and receive.
Advanced builders get dependencies, typed answers, private threads,
early stopping, memory, planning, and live streaming.

Its lesson is that AI workflows need the same care as teamwork:
who does what, what done looks like, what tools are allowed,
what came before, and when to stop.

If you remember only three ideas, remember these: describe the job clearly,
give the right helper the right tools, and keep the shared history tidy.

Note the status: this toolkit is archived, so use it to learn the pattern,
and look to its successor for new work.

## Jargon decoder

| Term | What it really means |
|---|---|
| Task | One clear job you give the AI, with a description of done. |
| Agent | An AI helper with its own instructions, tools, and style. |
| Flow | The shared workspace and chat history for a group of tasks. |
| Result type | The shape you want the answer in, like text, number, or form. |
| Tool | A normal Python function the AI is allowed to call. |
| Memory | A notebook the helper can file facts in and search later. |
| Dependency | A rule that says one task must finish before another starts. |
| Orchestrator | The coordinator that picks who speaks next and when to stop. |
| Turn strategy | The rule for choosing the next helper, such as take turns or volunteer. |
| Run-until rule | A stop signal, like all jobs done or call budget used up. |
| Interactive task | A task that is allowed to ask the real user questions. |
| History | The saved record of messages, tool calls, and task events. |
