> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# openai/swarm — In Plain Language
## What is this about?
Swarm is a small, experimental toolkit from OpenAI for building
teams of chat-based helpers that can pass work to each other.
Think of it as a receptionist who knows exactly which specialist
should handle your request, and hands you over cleanly.
It was built for learning and trying ideas, not for running
real production services.
For production work, OpenAI points people to its newer Agents SDK instead.
Under the hood, Swarm sits on top of the regular chat API.
It does not keep any memory on a server between calls.
Your program holds the conversation history and hands it back each time.
The whole toolkit is built around just two ideas: helpers
(called Agents) and handovers from one helper to another (called handoffs).
An Agent is simply a set of written instructions plus a short list
of jobs it is allowed to do, such as answering questions,
calling a helper function, or passing the chat to a teammate.
## Why does it matter?
Most chatbots try to squeeze every skill into one giant prompt:
be polite, handle refunds, change flights, look up documents.
That single prompt gets long, confusing, and hard to test.
Swarm shows a simpler path: split the work into small specialists,
each with short instructions and only the tools it needs.
That makes each helper easier to understand, control, and test on its own.
It also keeps the machinery honest and visible.
There is no hidden memory, no hosted conversation thread,
no magic background storage.
The program loop asks the model what to do, runs any requested job,
passes results back, and repeats until the answer is ready.
Because everything is explicit, you can test it without the internet
by faking the model's replies, which the project does with mock clients.
In short, Swarm matters as a teaching example of how to organize
multi-helper systems without heavy frameworks or hidden state.
## How does it work?
You start by defining one or more Agents in plain Python code.
Each Agent has a name, a model choice, written instructions,
and a list of functions it may call.
You also pick a starting Agent and a starting message list,
plus optional shared notes called context variables, such as a user name.
Then you call a single workhorse function, `client.run()`.
You give it the current Agent and the message history.
It returns the new messages, the Agent who finished, and updated notes.
Inside, it repeats a short loop until there is nothing left to do:
First, it asks the chat model what the current Agent would say next,
using only that Agent's instructions as the system prompt.
Second, if the model asks to call tools, it runs those Python functions
and adds their answers to the history as tool messages.
Third, if a function returned another Agent, it switches
the active helper to that new Agent for the next round.
Fourth, it merges any updated shared notes from the function results.
Fifth, if there are no more tool calls to handle, it stops and returns.
A few options shape this loop: a cap on turns, a switch to skip
running tools and just report what would be called, a debug flag,
and a streaming mode that sends back small pieces as they arrive.
For everyday chatting, a built-in demo loop handles the typing,
printing, and carrying of history from one user turn to the next.
## Where can this be used?
The included demos show the same pattern applied to everyday tasks.
The simplest demos pass a Spanish-speaking visitor from an English
helper to a Spanish helper, greet someone by name using shared notes,
look up the weather for a city, or chat in a bare-bones loop.
A triage demo acts like a shop front desk: one greeter listens briefly,
then sends refund questions to a refunds helper and shopping questions
to a sales helper, with a way to send people back if they went wrong.
A weather demo shows a single helper with two jobs: checking weather
and sending an email with the result.
Bigger demos handle airline customer service with layers of helpers
for triage, flight changes, cancellations, and lost baggage,
each following strict written policies and calling mock booking tools.
A personal-shopper demo connects helpers to a small customer database
to place orders, refund items, and notify people by email or phone.
A support-bot demo pairs a friendly front helper with a help-center
helper that searches stored help articles and files tickets.
The test and log folders show two supporting uses: checking behavior
with fake replies instead of paid API calls, and saving short
traces of who said what for later review.
## Conclusions & takeaways
Swarm is best read as a clear sketch, not a finished platform.
Keep helpers small, give each one short instructions and few tools,
and let handoffs do the organizing work.
Keep state in your own program, pass history and notes explicitly,
and the system stays easy to follow and debug.
Test routing separately from talking: check that the right tool
or handoff was chosen before worrying about wording.
If you need memory, hosting, file search, or safety guardrails,
use a fuller framework such as the Agents SDK.
If you want to learn how multi-helper chats work, copy Swarm's loop:
define helpers, let the model pick tools and handoffs,
run the jobs, update notes, and repeat.
## Jargon decoder
| Term | What it means in plain words |
| --- | --- |
| Agent | One helper with its own instructions and allowed jobs. |
| Handoff | Passing the chat from one helper to another helper. |
| client.run() | The main loop that chats, runs jobs, and follows handoffs. |
| Context variables | Shared notes, like a user name, passed to helpers and jobs. |
| Tool / function call | A small Python job the helper can ask to run, like checking weather. |
| Response | The result parcel: new messages, last helper, and updated notes. |
| Result | A standard way for a job to return text plus notes or a handoff. |
| Triage agent | The front-desk helper that routes each request to the right specialist. |
| Streaming | Sending the answer back piece by piece instead of all at once. |
| Mock client | A fake stand-in for the AI service used to run tests for free. |
