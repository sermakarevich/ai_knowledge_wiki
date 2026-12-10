# Designed behavior

## Designed behavior

When designing an agent's behavior, there are two separate parts to consider. The first is the core agent harness, which controls how the agent behaves once it is kicked off: how it responds to user requests, manages context, and so on. The second is the infrastructure around the agent, which determines how it gets kicked off and how it is run (from a system perspective).

For simpler chat-based agents, the infrastructure was not complicated. They were started from a chat and usually ran as one or a few LLM calls, so most of the technical complexity was in the harness. Persistent agents can be invoked in many more ways, such as by events and across surfaces, and run over much longer time horizons. That makes the infrastructure just as important as the harness.

One way to picture the split is a doctor and a hospital. Your agent's harness, with the model it runs, is the doctor: skilled at the work itself, able to synthesize a patient's history, learn from past outcomes, coordinate with specialists on a complex treatment plan, and pause for consent before a risky procedure.

Even the best doctor cannot run a practice out of their head. The hospital's operations handle everything else: a front desk to check patients in and book follow-ups, a triage board that puts urgent cases ahead of routine checkups, medical records that preserve every step across outages or a three-day wait for approval, and monitors so anyone can check on the case. Those operations are the agent's runtime.

A hospital also gives its doctors the equipment and facilities to do the work, from stethoscopes and X-ray machines to an operating room. For an agent, that's its environment: the sandboxes, connections, and filesystems it works with. Together, the runtime and the environment make up the infrastructure. A hospital runs all of it under one roof, and LangSmith Managed Agents plays that role for persistent agents, bundling the harness and the infrastructure into one product. We cover each layer below, starting with the harness.





### The harness

An agent can be defined as a model plus its harness. The job of a harness is to get a model the right context at the right time so that it can reliably complete a given task.

For a long time, "context engineering" was hard because models had a relatively small context window. Even if agents were focused on a narrow set of tasks, it was still hard to fit the right context into this window.

The characteristics of persistent agents pose new context engineering challenges for a harness. In this section we'll explore how Deep Agents, our open-source harness, is purpose-built for powering persistent agents. At its core, Deep Agents is very good at assembling context just in time for the given task.

#### Goal-oriented

Persistent agents work toward a goal over hours or days, so their context grows far past what fits in a single window. Deep Agents manages this with two strategies:

Summarization when a thread approaches the context limit

Context offloading of large tool inputs/outputs to the filesystem, which the agent can read back on demand

Goal-oriented agents run with a lot of autonomy. To work on goals that span teams, they need to touch many different systems through tools and APIs, and pull from vast knowledge sources and runbooks stored as skills. That gives them an abundance of tools, skills, knowledge, and data sources that they might need for any given task, and loading all of it up front would overload the context window. With progressive disclosure, the agent sees a short description of each tool and skill and loads or invokes the full resource only when a task calls for it.

💡 Progressive disclosure means giving the agent a short summary of a resource and loading the full thing only when it's needed. Skills work this way by default. The agent reads each skill's name and description at startup, then reads the full workflow only when a task matches it. Tool search does the same for tools, holding back tool schemas until the model searches for the one it needs. The filesystem scales this approach, since skills and offloaded tool results live as files the agent can list, search, and read on demand.

As mentioned above, alignment is a challenge with goal-oriented agents. Deep Agents exposes a primitive called middleware that lets you hook into any point in the agent loop and add deterministic checks or guardrails for your business. This can help to enforce alignment at runtime.

#### Always-on

One core feature that makes persistent agents "proactive" is their ability to organize work (and self-schedule runs). A Deep Agent comes with the option to attach a tool that allows it to schedule its own runs.

Being always-on also means staying available while work is in flight. Deep Agents is designed with support for async subagents, which allow an orchestrator to hand off tasks to background workers so it remains available to the end user.

#### Improves over time

A persistent agent should get better the longer it runs. In Deep Agents, memory is stored as files in a virtual filesystem that the agent reads and edits as it works.

Memory can be scoped at the following levels:

User-scoped memory holds an individual's preferences, like how they want a report formatted, and stays isolated to them.

Agent-scoped memory is shared across every user, so the agent builds up knowledge about its own work with each conversation.

Organization-scoped memory, such as company policies, is typically read-only and can be shared across agents.

Deep Agents treats memory as first-class and supports loading memory up front in the system prompt, or via progressive disclosure through the virtual filesystem.

#### Multiplayer and multi-surface

Persistent agents serve many people across surfaces like Slack and email. Each run can come from a different user, with different permissions and data sources, so the harness has to prepare the right context just in time. In Deep Agents, middleware can reconfigure the agent's prompt, tools, and skills mid-thread, so it only has access to what the current user is allowed to use, even when permissions change partway through a conversation.

Streaming keeps the experience consistent across those surfaces. As the agent works on a run, the harness emits structured events for tokens, tool calls, state updates, and subagent progress. Any client can subscribe to the thread's stream. That means someone can start a task in Slack and watch it progress live in a web app while the agent is still running.





### The runtime

We built LangSmith Agent Server to be the runtime for persistent agents. Returning to the hospital analogy, your harness is the doctor and LangSmith Agent Server runs the hospital's operations around them. Its APIs are the front desk that checks patients in, and schedules book their follow-ups. Queues work like a triage board that puts urgent cases ahead of routine checkups. Durable execution is the medical records that keep every step through outages and long waits, and streaming is the monitors anyone can check.

Below are the parts of the runtime that matter most for persistent agents.

#### Agent Server APIs

Agent Server acts as the always-on front door for your agent, like a hospital's front desk. It exposes an API to create new threads (conversations or sessions) and submit new runs on those threads, so any frontend, channel, or event can reach the agent even when it is idle.

Callers can invoke a run live for an interactive chat, or kick off a background run that returns immediately while the server finishes the work asynchronously. External events, like a Slack message, a GitHub webhook, or a finished subagent, call this same API to start work on the right thread.

#### Schedules

Persistent agents also need to wake up on their own, without anyone calling in. Agent Server includes a built-in scheduling (cron) API that fires runs automatically on a recurring schedule, or lets an agent schedule its own follow-ups. A scheduled run can start a fresh thread or pick up an existing one, so a daily check remembers what it found the day before.

#### Queues and steering

When a persistent agent serves many people across multiple surfaces while background jobs fire on schedules, there is a lot of work coming from different surfaces. You need a queue in order to organize that work and decide which gets done first. Agent Server lets you prioritize runs so urgent work, like interactive chat, starts ahead of background work, like scheduled jobs, even during a spike in traffic.

Users also send messages while an agent is already mid-run. Double texting on Agent Server decides what happens next. By default the new message waits its turn, and you can choose to interrupt the active run instead. Agent Server queues up work reliably, and the harness decides how the agent responds to it.

#### Durable execution and state

An agent working toward a goal over days will live through crashes and redeploys along the way. Agent Server provides durable execution (the same pattern workflow engines like Temporal brought to long-running backend jobs), built directly into the agent runtime. It saves the agent's progress and any pending approvals outside the running process, so work survives crashes and redeploys. If the machine running the agent goes down, another one picks up the work from the last saved step instead of starting over, and retries are capped so a run that keeps failing does not loop forever.

Waiting works the same way. When an agent pauses for human approval, it parks and holds no active compute, only persisted state, and picks up where it left off when the decision arrives hours or days later.

#### Streaming

For a persistent agent, streaming has to be decoupled from execution. Someone might kick off a task on their laptop, close the tab the agent was running in, and check back on their phone ten minutes later while a teammate watches the same thread. Agent Server separates the running agent from any single client connection: a client can disconnect without stopping the run and rejoin later from any surface, catching up on persisted thread state and recent stream events before resuming live updates.
