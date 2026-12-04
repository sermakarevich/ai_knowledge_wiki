> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# anthropics/claude-agent-sdk-python — In Plain Language

## What is this about?

This project is a Python toolkit for building programs that talk to Claude.

Think of it like a remote control for a very smart assistant.
You install it with one command, and then your Python code can ask
Claude questions, give it jobs to do, and read back the answers.

There are two main ways to use it.
The first is a simple one-shot question: you send one prompt and get
a stream of answers back. The second is an ongoing conversation: your
program stays connected, asks follow-up questions, interrupts, and keeps
track of the session over many turns.

The toolkit also lets Claude use tools. That means Claude can read files,
run commands, do calculations, or call custom functions you wrote in
Python. You decide which tools Claude is allowed to use.

Around the toolkit there is a lot of supporting material: ready-made
examples, test suites, scripts that package everything up, and automation
that checks every change before it is released.

## Why does it matter?

Talking to a language model over the internet is easy. Building a reliable
product on top of it is hard.

This toolkit solves the hard parts. It handles starting and stopping the
helper program that talks to Claude, sending messages back and forth,
keeping conversations organized, and reporting errors in a clear way.

It also solves the safety problem. You can say in advance which actions
are automatically allowed, which need approval, and which are forbidden.
You can add automatic checkpoints that review Claude's planned actions
before they happen, such as blocking a dangerous command.

Finally, it solves the repeatability problem. Conversations can be saved,
resumed, renamed, and stored in files or databases. Tests check the whole
system both with fake stand-ins and with live calls to the real service,
so behavior stays predictable as the project grows.

In short, it turns a clever chat model into a dependable building block
for real software.

## How does it work?

Picture three layers working together.

At the top is your Python code. You write something like "ask Claude this"
or "stay connected and keep chatting." You pass along settings such as
which model to use, what instructions Claude should follow, how many steps
it may take, how much money it may spend, and which tools it may touch.

In the middle is the toolkit itself. It takes your request, starts a helper
program in the background, and exchanges messages with it line by line.
It translates raw data into neat Python objects: text replies, tool
requests, tool results, and final summaries. It also routes special events,
such as asking your approval function whether a tool call is okay, or
running your checkpoint functions at the right moment.

At the bottom is the helper program that actually contacts Claude. Your
code never talks to the internet directly; the toolkit manages that helper
for you, cleans it up when the job ends, and makes sure no stray background
tasks are left running.

Two extra features make it flexible. First, you can add your own tools as
plain Python functions: describe what the tool does, and the toolkit makes
it appear as something Claude can call. Second, you can add hooks, which
are small Python functions that run automatically at fixed moments, for
example before a tool runs or after it finishes, to add context, approve
or deny the action, or stop the run early.

Sessions, settings, and permissions tie it all together. Settings control
which files, commands, and extensions Claude can see. Sessions remember
where a conversation left off so it can continue later.

## Where can this be used?

Anywhere you want a Python program to get help from Claude.

A common use is a coding helper: review a file, suggest fixes, write
documentation, or generate a changelog from recent changes.

Another use is an operations assistant: triage incoming issues, apply
labels, draft replies, or run safe, pre-approved commands and report
the results.

It also fits task-style helpers: a calculator or data-lookup tool that
Claude can call in the middle of answering, a multi-step research job
with a spending limit, or a chat-like assistant that streams partial
answers as they arrive.

Teams can extend it further by plugging in saved conversation storage,
so chats live in shared databases, or by adding team-specific commands
and skills such as "create a commit this exact way" or "verify the
release scripts without touching the network."

The built-in examples show each of these patterns as small, runnable
recipes you can copy and adapt.

## Conclusions & takeaways

The big idea is simple: one small Python package hides a lot of plumbing
so developers can focus on what Claude should do, not how messages move.

Permissions and checkpoints come first, not as an afterthought. Every
tool call can be auto-approved, reviewed, redirected, or blocked.

Conversations are treated as durable work, not throwaway chats. They can
pause, resume, branch, and move between storage systems.

Quality is guarded on two levels. Fast automatic tests use stand-ins to
check message handling, cleanup, and error paths. Slower live tests spend
a few cents each to prove the real end-to-end behavior still works.

Releases are careful and repeatable. Version numbers are pinned, helper
programs are bundled into installable packages, and automated checks guard
passwords, network access, and publishing limits.

If you remember one thing, remember this: the toolkit makes Claude
programmable, controllable, and testable from ordinary Python.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| One-shot query | Ask one question, get the answer stream, then hang up |
| Interactive client | Stay on the line for a back-and-forth conversation |
| Tool | A job Claude is allowed to do, like reading a file or running a function you wrote |
| In-process tool server | Custom tools that live inside your own program, so no extra programs are needed |
| Hook | A small automatic check that runs before or after some step, like a safety inspector |
| Permission mode | The rulebook that says which tool uses need no approval, need a human, or are banned |
| Session | A saved conversation that can be paused, resumed, renamed, or continued later |
| Session store | Where saved conversations are kept, such as files or a database |
| Streaming | Receiving the answer piece by piece as it is produced, instead of waiting for all of it |
| Subprocess | A helper program the toolkit starts and stops quietly in the background |
