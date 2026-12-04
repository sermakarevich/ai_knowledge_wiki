> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# langchain-ai/langgraphjs — In Plain Language

## What is this about?

LangGraph.js is a toolkit for building AI helpers that can do
multi-step jobs, not just answer one question and stop.

Think of a normal chatbot as someone who answers and then forgets you.
LangGraph.js is for building something more like a careful assistant
who keeps notes, follows a plan, uses tools, and can pick up
where it left off.

You install it with npm alongside LangChain's core package,
and then you describe your helper as a small flowchart:
steps, choices, loops, and connections between them.

It is deliberately low-level. That means it does not hide
the steps from you. You stay in charge of what happens,
in what order, and what the helper remembers.

It is used by teams at places like Replit, Uber, LinkedIn,
and GitLab for helpers that need to be reliable over long runs.

In short: it turns "ask the AI once" into
"let the AI work through a job, step by step, with memory."

## Why does it matter?

Most interesting jobs take more than one step.
Research, coding help, customer support, data lookup —
they all need follow-up, retries, and context.

Without help, that is fragile. If the program crashes,
the helper forgets everything. If a step looks wrong,
a person cannot easily jump in and fix it.

LangGraph.js matters because it solves those practical problems:

It can save progress as it goes, so a long job can survive
a failure and resume from the same spot instead of starting over.

It lets a person pause the work, look at what the helper is thinking,
change an answer, approve a risky action, and then let it continue.

It gives the helper two kinds of memory: short-term notes
for the current conversation, and long-term memory
that carries over between conversations.

It also makes debugging less painful, with tracing that shows
which path the helper took and how its notes changed,
plus ways to run the same helper on your laptop or on a server.

## How does it work?

Picture a whiteboard and a set of workers passing notes.

First, you define the whiteboard. That is the shared state:
the messages so far, plus any facts your job needs,
like a user name or a draft answer.

Next, you define the workers. Each worker is a simple step:
call the language model, run a database query,
call a web search tool, summarize the chat, and so on.

Then you draw arrows between workers. Some arrows always run.
Some are choices: "if the model asked for a tool, run the tool,
otherwise finish." Some loop back: "model, then tools,
then back to model" until the job is done.

While the job runs, a manager moves it forward step by step.
After every step it saves a snapshot — a checkpoint —
with what changed. That snapshot is what makes resume,
rewind, and "try again from here" possible.

For tools, there is a ready-made helper that runs the tool
the model requested and hands the result back.
For common cases you do not start from zero:
there is a ready-made react-style helper, plus helpers
for a boss-worker team and for a group of helpers
that hand work to each other.

When you want to ship it, a small server and command-line tool
can run your flowchart as a service, with a client library
that lets your app start runs, read progress, stream updates,
and manage saved conversations.

Behind the scenes, tests, examples, docs, and release automation
keep all those pieces working together across browsers,
servers, and different JavaScript setups.

## Where can this be used?

Anywhere an AI helper needs to do real work over time:

Customer support that remembers the customer, looks things up,
asks a clarifying question, and pauses for a human when unsure.

Research helpers that search, read, compare sources,
write a draft, and revise it over several rounds.

Coding and data helpers that list database tables, check the schema,
draft a query, double-check it, and ask before running anything risky.

Teams of helpers: one coordinator that splits work between specialists,
or a group where each helper passes the job to the next best helper.

Live apps that stream progress word by word: chat panels,
dashboards, voice-style narrators, or pages that show pictures
and text being built side by side.

Long jobs that cannot afford to lose progress: onboarding flows,
document review, multi-day analysis, or anything where pause,
approve, edit, and resume are part of the job.

## Conclusions & takeaways

LangGraph.js is plumbing for dependable AI work:
flowcharts plus saved progress plus human checkpoints plus memory.

Its strength is control. You see the steps, you own the flow,
and you can stop, inspect, fix, and continue at any point.

Its price is detail. Because it shows you the machinery,
simple jobs take a little more setup than a one-call chatbot.

A good rule of thumb: use the ready-made helpers for standard jobs,
draw your own flowchart when the job has special rules or approvals,
add checkpoints when the job is long or risky,
and add long-term memory only when remembering across visits helps.

Done well, you get helpers that are easier to trust:
they keep notes, show their work, accept corrections,
and finish long jobs without starting over.

## Jargon decoder

| Term | What it means in plain language |
| --- | --- |
| Agent | A helper that decides what to do next, step by step |
| Graph / flowchart | Your plan drawn as boxes and arrows: steps and how they connect |
| State | The shared whiteboard: messages and facts every step can read and update |
| Checkpoint | A saved snapshot after each step, so you can resume or rewind |
| Human-in-the-loop | A pause where a person checks, edits, or approves before continuing |
| Short-term memory | Notes kept for the current chat or run |
| Long-term memory | Notes saved across chats, reused next time |
| Tool | Something the helper can use, like search, a database, or a calculator |
| Streaming | Showing progress live, piece by piece, instead of waiting for the end |
| Supervisor / swarm | Ways to organize several helpers: one boss, or peers handing off work |
