> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Which Agent Causes Task Failures and When? On Automated Failure Attribution of LLM Multi-Agent Systems — In Plain Language

## What is this about?

Imagine a team of AI assistants working together on one task.
One browses the web, another reads files, a third writes code.
The team fails — it gives the wrong answer or gets stuck.
Now the hard question: which team member made the key mistake, and at which moment?

This paper gives that debugging question a name: automated failure attribution.
"Who" means which agent is most responsible.
"When" means the exact step — the decisive error — where things went wrong.

To study the problem, the authors built a test collection called Who&When.
It contains failure records from 127 multi-agent systems, with 184 annotated failures.
Each failure is labeled by human experts with three things:
the responsible agent, the exact error step, and a plain-language reason.

They then tested three automatic ways of finding the culprit,
using a language model as the judge instead of a human.

The headline result is sobering.
The best automatic method finds the right agent only about 54% of the time,
and the exact error step only about 14% of the time.
Some methods do worse than random guessing at the exact step.

## Why does it matter?

Multi-agent systems are becoming the normal way to solve hard tasks:
software projects, web research, science helpers, office automation.
Builders improve them in a loop: test, find the failure, fix, repeat.

The middle step — finding the failure — is the bottleneck.
Today a person must read long chat logs, replay what each agent did,
check which websites were visited, and decide who caused the failure.
In this study, three experts spent roughly 23 to 31 hours each on annotation,
and still marked 15–30% of cases as uncertain.

If that step stays manual, bigger teams mean slower progress.
Benchmarks alone do not fix it: a score tells you the team failed,
but not which member needs retraining or which tool needs fixing.
Automatic attribution would turn a vague "it failed" into
a pointed "agent 3 went wrong at step 41 because it misread the search result."

That is why the authors treat this as a new research area,
not just one more benchmark.

## How does it work?

Think of the system as a turn-by-turn chat log.
Each entry records which agent acted and what it did.
The goal is to find the earliest mistake that doomed the task —
the moment where, if that action had been correct, the team could still have succeeded.

The Who&When collection covers two kinds of teams.
Algorithm-generated teams are built automatically by a program called CaptainAgent,
using GPT-4o, and tested on realistic question-answering tasks.
Hand-crafted teams use a fixed five-agent design called Magnetic-One,
with specialists for browsing, files, and code.
Only teams that actually failed are kept, so every case is a real mistake.

Human experts labeled each failure following a shared rulebook,
with discussion and voting when they disagreed.
Those labels become the answer key for testing automatic methods.

The three automatic methods all use a language model as judge:

1. All-at-once. Show the judge the whole log at the end and ask:
   who failed, and at which step? This is the cheapest method — one pass.

2. Step-by-step. Walk through the log one step at a time and ask at each step:
   "has a fatal error happened yet?" Stop at the first flagged step.
   This is careful but expensive, because early steps are re-read many times.

3. Binary search. Ask about halves: "is the big mistake in the first half
   or the second half?" Then zoom into the guilty half and repeat
   until one step is left. This sits between the other two in cost.

The tests run in two settings: with the correct answer available
as a reference (like debugging with the answer key),
and without it (like judging from the log alone).
Having the answer helps every method, but it never makes the task easy.

## Where can this be used?

Anywhere a team of AI agents does multi-step work:

- Coding teams: which agent broke the build — the planner,
  the file reader, the test runner — and at which edit?
- Web research assistants: which agent trusted the wrong page
  or missed the key fact, and when?
- Data and science helpers: which step sent the analysis down the wrong path?
- Everyday agent builders: instead of reading a 100-step log by hand,
  get a first guess about who to fix first.

An important nuance: the current methods are better at team-level patterns
than at exact blame. Across a whole collection of failures,
they correctly identify the most error-prone agent (agent 3 in the hand-made teams).
So a team lead could already use them to ask
"which role fails most often?" even before trusting them on single cases.

The authors also warn about a risk that comes with capable agents:
teams that can run code and change files or websites can cause real harm
if they go wrong, so better debugging matters for safety too.

## Conclusions & takeaways

- This is a new, well-defined task: given a failed multi-agent run,
  predict the responsible agent and the decisive error step.
- Humans find even this hard: long logs, several agents erring,
  and genuine ambiguity about which mistake was fatal.
- No automatic method is close to reliable yet: roughly half right on "who,"
  and roughly one in seven right on "when."
- There is a clear trade-off. Seeing the whole log helps identify *who*;
  checking step by step helps identify *when*.
  Asking for the whole log at once can actually hurt exact-step accuracy,
  partly because models struggle to pinpoint details in very long context.
- Longer logs make everything worse. On the longest hand-made logs
  (around 93–130 steps), all methods drop toward zero on exact steps.
- Allowing a little slack changes the picture: if "within 5 steps" counts,
  the whole-log method jumps to about 43% and overtakes the careful method.
- Combining methods helps but costs more. First pick the suspect agent
  with the whole-log view, then re-check only that agent's steps:
  about 57% agent accuracy and 12% step accuracy,
  at roughly nine times the token cost of the cheapest method.
- Smarter models alone do not solve it. Strong reasoning models such as
  OpenAI o1 and DeepSeek R1 do not consistently beat GPT-4o here —
  but asking the judge to explain its reasoning does help.
- Practical message: use today's tools for statistics ("which role fails most"),
  not for automatic punishment of single steps, and expect this to remain
  an open research problem.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Failure attribution | Answering "who caused the failure and when" after a task fails. |
| Decisive error step | The earliest key mistake that directly doomed the task; fixing it could have saved the run. |
| Who&When dataset | The paper's test collection: 127 failed agent teams with expert labels for culprit and step. |
| All-at-once | The judge reads the entire log once, then names the culprit and step. |
| Step-by-step | The judge checks the log one step at a time and stops at the first error it sees. |
| Binary search | The judge halves the log again and again ("first half or second half?") until one step remains. |
| Agent-level accuracy | How often the judge names the correct responsible agent. |
| Step-level accuracy | How often the judge names the exact correct error step; much stricter. |
| Tolerance | Giving partial credit: a guess within a few steps of the true error still counts. |
| Ground truth | The correct answer to the task, given to the judge as a reference when available. |
| Hybrid method | First use the whole-log view to pick the suspect, then re-check only that agent's steps. |
| Long-context retrieval problem | Models get worse at finding one exact detail as the log they must search gets longer. |
