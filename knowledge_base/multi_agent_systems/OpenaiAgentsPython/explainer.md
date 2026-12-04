> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# openai/openai-agents-python — In Plain Language

## What is this about?

This project is a toolkit for building helpers made of artificial intelligence.
Think of it as a construction set for assistants that can do more than just chat.
You describe what each assistant should do, what tools it may use,
and when it should ask another assistant for help.
The toolkit runs in Python, the language many AI projects already use.
You install it with one command, set one key,
and you can run your first assistant in a few lines.
It covers four kinds of work from one shared foundation:
plain text assistants that answer, write, plan, and call tools;
workspace assistants that look at files, run commands,
and change a project inside a safe work area;
live voice assistants that listen and reply with almost no delay;
and phone-style voice pipelines that turn speech into text,
think, and then speak the answer back.
Around those four, it adds the supporting pieces every real assistant needs:
memory of past conversation, safety checks, human approval steps,
passing work between specialists, and a record of what happened for debugging.

## Why does it matter?

Most AI demos stop at a single chat box, but real work is messier.
A task needs several steps, several skills, and sometimes several specialists.
One assistant books the trip, another handles the refund,
a third checks the rules before anything is sent.
Without a shared toolkit, every team rebuilds the same plumbing:
remembering the conversation, calling tools safely, handling mistakes,
stopping when something looks wrong, and figuring out who did what when it breaks.
This project matters because it makes that plumbing standard and small.
It keeps the core ideas few enough to learn quickly,
but useful enough to run real workflows.
It also matters because it does not lock you to one model.
It works with OpenAI models and many other models,
so a team can switch or mix providers without rewriting everything.
Finally, it treats trust as part of the design.
Safety checks, approval pauses, memory controls, and run records
are built in, not added later as an afterthought.

## How does it work?

You start by describing an assistant in plain settings:
a name, guidance on how it should behave, which model to use,
and which tools it may touch.
Then you hand that assistant and a request to a runner,
the manager of the loop.
The loop is simple to picture. The assistant thinks and replies.
If the reply is a final answer, the run ends.
If it asks to use a tool, the runner runs the tool
and gives the result back to the assistant.
If another specialist should take over, the work is handed off
with the conversation so far.
If a safety check fails or a human must approve,
the run pauses or stops with a clear reason.
Tools are how assistants act in the world.
A tool can be a small Python function, a search service,
a file lookup, a computer action, or another assistant packaged as a tool.
The toolkit checks names, inputs, and approvals
before anything with side effects runs.
Safety checks are called guardrails. Some watch what goes in,
some watch what comes out, and some watch individual tool calls.
A tripped guardrail stops the run instead of letting
a bad input or answer slip through.
Memory is handled by sessions. A session remembers the conversation
across runs, so the user does not repeat everything each time.
There are simple local sessions and hosted sessions for larger systems.
Voice and live modes reuse the same ideas with different plumbing.
A voice pipeline listens, writes down what it heard,
asks the assistant workflow, then speaks the answer.
A live session keeps an open connection so speech
and events flow back and forth quickly.
Everything can be watched through tracing.
Each run leaves a trail of steps: which assistant acted,
which tool ran, which check passed, where time went.
That trail is what you open when something surprises you.
Behind the scenes, strict rules keep this reliable:
one owner for conversation state per turn,
stable identities for tools and assistants,
a save-and-resume format for paused runs,
and automated tests plus packaged release checks.

## Where can this be used?

Anywhere a task needs an AI helper that remembers, acts, and knows its limits.
Customer support is a natural fit.
A first assistant greets the user, then hands off
to a booking expert or a refund expert.
Safety checks watch for sensitive requests,
and a person approves costly or sensitive actions.
Research and office work fit well too.
An assistant can search files or the web, summarize what it found,
draft a reply, and keep the history for follow-up questions.
Coding and workspace help is another use.
A workspace assistant can inspect a project, run safe commands,
propose changes, and remember lessons from earlier runs.
Voice products can use the live and pipeline modes:
hands-free helpers, phone assistants, dictation plus action,
or chatbots that later grow a voice interface.
Teams that run many models or many customers can use
the memory, usage tracking, and tracing pieces
to control cost, compare behavior, and debug failures.
In short: use it when one chat turn is not enough,
and you want turns, tools, handoffs, memory,
safety, and records managed in one place.

## Conclusions & takeaways

This is a small set of ideas applied consistently.
Describe assistants, let a runner manage the loop, give them tools,
guard the inputs and outputs, remember the conversation,
pass work to specialists, pause for humans when needed, and record everything.
The strength is the combination:
text, workspace, live, and voice modes share the same patterns,
so learning one mode helps with the others.
The trade is the usual one for frameworks.
You gain structure, safety, memory, and debugging,
but you accept its vocabulary and its way of running work.
Very simple one-shot questions may not need it;
long, multi-step, multi-assistant work benefits most.
If you remember one picture, remember this:
assistants decide, the runner carries out the loop,
tools act, guardrails protect, sessions remember,
handoffs share work, and tracing shows what happened.

## Jargon decoder

| Term | What it means in plain words |
| --- | --- |
| Agent | An AI helper with a name, guidance, and allowed tools. |
| Runner | The manager that runs the ask-think-act loop until done. |
| Tool | Something an assistant can use, like search, a function, or another helper. |
| Handoff | Passing the task to a more suitable specialist assistant. |
| Guardrail | An automatic safety check on input, output, or a tool call. |
| Session | Saved conversation memory shared across runs. |
| Tracing | A step-by-step record of a run for review and debugging. |
| Sandbox | A safe work area where an assistant can use files and commands. |
| Voice pipeline | The listen, think, then speak path for audio requests. |
| Approval | A pause that waits for a person to allow or reject an action. |
