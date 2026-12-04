> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# FAME: QoS-aware Async Service Orchestration for Agentic Workflows — In Plain Language

## What is this about?

AI agents rarely answer from memory alone. They think, call tools, read the results, and repeat.

FAME is a way to run those tool-using agents cheaply and reliably on serverless cloud functions.

The problem it solves is simple to state. Agent work is bursty, conversational, and sometimes very slow:

- Many short tool calls arrive in bursts, then nothing happens for minutes.
- A coding or science tool can run for minutes or hours while the agent just waits.
- Each step depends on what happened before, so the agent needs memory.
- Tool answers can be huge, clogging up the language model's prompt.

Always-on servers handle this by staying switched on, which wastes money during idle time.
Plain serverless functions handle bursts well, but they forget everything between calls and shut down if a wait lasts too long.

FAME sits in the middle. It breaks agent patterns such as ReAct, Reflexion, LLM Compiler, and MLZero into small serverless roles, saves their state outside the function, shrinks tool data, and pauses execution during long waits instead of paying for idle time.

## Why does it matter?

Three everyday failures motivated FAME.

First, forgotten context. Without saved state, the second or third question in a conversation fails because earlier tool results are gone. Or the agent repeats old tool calls, which makes answers slower and prompts bigger.

Second, bloated prompts. Every time a large file, table, or search result is pasted back into the prompt, the model reads more tokens. Input tokens dominate the bill, so prompt bloat is the main cost driver.

Third, timeouts and idle billing. If a training job runs for an hour, a waiting function either keeps billing for doing nothing or gets killed by the platform's time limit. In one test, synchronous orchestration timed out on 3 out of 10 coding steps.

The reported payoff is large:

- Short tasks: infrastructure cost down 8–12x versus virtual machines and 43–106x versus a managed agent service, latency down up to 17x, input tokens down up to 88%, total cost down up to 66%.
- Long coding tasks: every step finishes instead of timing out, at roughly one-quarter to one-eighth the cost of durable-function alternatives.

In short, the same agent logic becomes faster, cheaper, and less likely to crash.

## How does it work?

Think of FAME as three practical tricks combined.

**1. Split the agent into small roles.**

Instead of one big program, each pattern becomes a team of roles. ReAct has a Planner, an Actor, and an Evaluator. Reflexion adds self-reflection. LLM Compiler has a Planner, parallel Executors, and a Joiner. MLZero has Perception, Semantic retrieval, a Coder, and a search optimizer.

Each role is a small serverless function. A serverless orchestrator calls the roles, passes state between them, and decides the next step.

**2. Remember what happened.**

FAME saves two kinds of memory outside the short-lived function:

- Client memory: what the user saw, namely prior questions and answers.
- Agent memory: what actually happened inside, including model messages, tool calls, tool outputs, and compact storage links.

Before a role runs, FAME loads the relevant saved state. After it runs, the Evaluator or Joiner saves the new delta. Later questions can therefore reuse earlier work instead of redoing it.

For repeated reasoning loops, Reflexion also keeps short-term attempt histories and a small window of long-term reflections. MLZero keeps the search tree of tried programs and their scores.

**3. Shrink tool traffic and pause during long waits.**

For fast tools, FAME wraps tool servers as serverless endpoints and applies two savings:

- Pass-by-reference: store a big tool output in cloud storage and pass only a short link through the prompt.
- Caching: reuse the stored answer when the same deterministic tool is called with the same arguments.

Tools that are often used together can also share one function to reduce cold starts.

For slow external tools, FAME does something different. It leaves the heavy tool where it is, for example a code sandbox on a virtual machine. The agent sends the request, saves a checkpoint, and shuts down. When the tool finishes, it calls back and the agent resumes where it left off.

The same pause-and-resume applies one level up: the orchestrator can pause while a long agent role runs, then resume on callback. Cost then depends on a few storage and callback operations, not on how long the external job took.

Only steps that can launch a long external call are checkpointed. Everything else runs normally, which keeps overhead low.

## Where can this be used?

Anywhere an agent mixes conversation, tools, and waiting.

- Research assistants that summarize papers, search files, and answer follow-up questions across turns.
- Coding agents that write, run, test, and revise programs over several iterations.
- Data and table assistants that query datasets, run analysis tools, and refine answers.
- Scientific workflows that launch simulations, model training, or lab-data processing lasting minutes to hours.
- Cloud teams serving bursty users who want low idle cost without managing servers.
- Tool builders who expose many tools and want fewer repeated calls, smaller prompts, and cleaner billing.

Payload-heavy tasks benefit most. Tasks with tiny tool outputs still work, but the savings are smaller.

## Conclusions & takeaways

- Serverless fits bursty agent traffic, but only if memory lives outside the function.
- Most of the money goes to model input tokens, so shrinking prompts beats micro-optimizing compute time.
- Passing storage links plus reusing prior state avoids most repeated work.
- Long external jobs need pause-and-resume at two places: between agent and tool, and between orchestrator and agent.
- Selective checkpoints plus callbacks beat always-on waiting, repeated polling, and checkpoint-everything replay on both cost and timeouts.
- The approach is about running agents better, not about making the agent smarter. Answer quality still depends on prompts, models, and tools.

## Jargon decoder

| Term | Plain definition |
|---|---|
| Agentic workflow | An agent loop that reasons, calls tools, reads results, and repeats until done. |
| ReAct | A loop of thinking, acting with a tool, and observing the result. |
| Reflexion | ReAct plus written self-criticism after failures to guide the next try. |
| LLM Compiler | A pattern that turns a request into a graph of tool tasks, some run in parallel. |
| MLZero | An iterative coding pattern that generates programs, runs them, and searches for better versions. |
| MCP service | A standard way to list and call external tools from an agent. |
| EMCP service | An external tool that runs long or heavy jobs outside serverless, such as a code sandbox. |
| FaaS | Short-lived cloud functions that scale automatically and bill only while running. |
| Agent memory | Saved internal execution history, including tool calls and outputs, restored on later turns. |
| S3 handle passing | Storing a large tool result in storage and passing a short link instead of the full text. |
| Checkpoint and resume | Saving progress, shutting down during a wait, and continuing after a callback. |
| QoS-aware orchestration | Choosing how to run each step to meet latency, cost, and completion goals. |
