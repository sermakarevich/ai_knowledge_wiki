> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Designed behavior
**In one sentence:** Persistent agents need both a behavior harness that assembles the right context just in time and infrastructure (runtime plus environment) that invokes, schedules, preserves, and monitors work over long horizons, bundled together in the chunk as LangSmith Managed Agents.
## Key points
- Behavior splits into two parts: the core agent harness (how the agent acts once kicked off — responding, managing context) and the surrounding infrastructure (how it gets kicked off and run).
- Simple chat agents ran as one or a few LLM calls from chat, so complexity sat in the harness; persistent agents are invoked by events across surfaces and run for hours or days, making infrastructure just as important.
- The chunk's analogy casts the harness plus model as the doctor (synthesizes history, learns from outcomes, coordinates specialists, pauses for consent) and the runtime as hospital operations (front desk, triage board, medical records, monitors), with sandboxes, connections, and filesystems as the equipment/environment.
- Deep Agents, the open-source harness, is described as purpose-built to assemble context just in time, using summarization near the context limit, filesystem offloading of large tool inputs/outputs for on-demand reread, and progressive disclosure of tools/skills.
- Alignment and multi-user control use middleware hooks into the agent loop: deterministic checks/guardrails for business rules, plus mid-thread reconfiguration of prompt, tools, and skills when the current user's permissions change.
- Always-on and improvement mechanisms are explicit tools/files: an attached scheduling tool for self-scheduled runs, async subagents so the orchestrator stays available, and memory stored as files in a virtual filesystem with user-scoped, agent-scoped, and organization-scoped (typically read-only) levels.
- The LangSmith Agent Server runtime provides thread/run APIs with live or background runs, built-in cron/scheduling, prioritized queues with double-texting (wait-by-default or interrupt), durable execution with capped retries and compute-free parked approvals, and execution-decoupled streaming any client can rejoin.
---
## Harness vs. infrastructure
**Covers:** Designed behavior — harness vs. infrastructure; doctor/hospital analogy

When designing an agent's behavior, the chunk distinguishes:

| Layer | Role |
|---|---|
| Core agent harness | Controls how the agent behaves once kicked off: how it responds to user requests, manages context, and so on |
| Infrastructure around the agent | Determines how it gets kicked off and how it is run (from a system perspective), split into runtime plus environment |

> "Even the best doctor cannot run a practice out of their head. The hospital's operations handle everything else: a front desk to check patients in and book follow-ups, a triage board that puts urgent cases ahead of routine checkups, medical records that preserve every step across outages or a three-day wait for approval, and monitors so anyone can check on the case. Those operations are the agent's runtime."

Environment is defined as "the sandboxes, connections, and filesystems it works with." Together, "the runtime and the environment make up the infrastructure." The chunk states: "LangSmith Managed Agents plays that role for persistent agents, bundling the harness and the infrastructure into one product."

## The harness
**Covers:** The harness — Deep Agents; goal-oriented, always-on, improves over time, multiplayer and multi-surface

> "An agent can be defined as a model plus its harness. The job of a harness is to get a model the right context at the right time so that it can reliably complete a given task."

"Context engineering" was historically hard because of small context windows; persistent agents add new challenges, and "Deep Agents, our open-source harness, is purpose-built for powering persistent agents" with the core strength of "assembling context just in time for the given task."

### Goal-oriented
Persistent agents work toward a goal over hours or days, so context grows past one window. Deep Agents manages this with:

- Summarization when a thread approaches the context limit
- Context offloading of large tool inputs/outputs to the filesystem, which the agent can read back on demand
- Progressive disclosure: the agent sees a short description of each tool and skill and loads or invokes the full resource only when a task calls for it, avoiding up-front overload from many tools, skills, knowledge sources, and runbooks

> "Progressive disclosure means giving the agent a short summary of a resource and loading the full thing only when it's needed. Skills work this way by default. The agent reads each skill's name and description at startup, then reads the full workflow only when a task matches it. Tool search does the same for tools, holding back tool schemas until the model searches for the one it needs. The filesystem scales this approach, since skills and offloaded tool results live as files the agent can list, search, and read on demand."

For alignment, "Deep Agents exposes a primitive called middleware that lets you hook into any point in the agent loop and add deterministic checks or guardrails for your business."

### Always-on
- A Deep Agent can attach a tool that allows it to schedule its own runs, supporting proactive self-scheduling.
- Deep Agents supports async subagents: "an orchestrator to hand off tasks to background workers so it remains available to the end user."

### Improves over time
"In Deep Agents, memory is stored as files in a virtual filesystem that the agent reads and edits as it works," scoped as:

| Scope | Content and sharing |
|---|---|
| User-scoped | An individual's preferences, e.g. report formatting; isolated to them |
| Agent-scoped | Shared across every user; the agent builds up knowledge about its own work with each conversation |
| Organization-scoped | E.g. company policies; typically read-only and shareable across agents |

"Deep Agents treats memory as first-class and supports loading memory up front in the system prompt, or via progressive disclosure through the virtual filesystem."

### Multiplayer and multi-surface
Persistent agents serve many people across surfaces like Slack and email, with different permissions and data sources per run. Per the chunk, "middleware can reconfigure the agent's prompt, tools, and skills mid-thread, so it only has access to what the current user is allowed to use, even when permissions change partway through a conversation."

Streaming keeps surfaces consistent: "the harness emits structured events for tokens, tool calls, state updates, and subagent progress. Any client can subscribe to the thread's stream," so a task started in Slack can be watched live in a web app while still running.

## The runtime
**Covers:** The runtime — LangSmith Agent Server; APIs, schedules, queues and steering, durable execution and state, streaming

"We built LangSmith Agent Server to be the runtime for persistent agents," with "APIs are the front desk," "Queues work like a triage board," "Durable execution is the medical records," and "streaming is the monitors."

### Agent Server APIs
"Agent Server acts as the always-on front door for your agent," exposing an API to create new threads (conversations or sessions) and submit new runs, reachable by any frontend, channel, or event while idle. Callers can invoke a run live for interactive chat or kick off a background run that returns immediately while work finishes asynchronously; external events "like a Slack message, a GitHub webhook, or a finished subagent, call this same API to start work on the right thread."

### Schedules
"Agent Server includes a built-in scheduling (cron) API that fires runs automatically on a recurring schedule, or lets an agent schedule its own follow-ups." A scheduled run can start a fresh thread or continue an existing one, "so a daily check remembers what it found the day before."

### Queues and steering
With work arriving from many surfaces plus scheduled background jobs, "Agent Server lets you prioritize runs so urgent work, like interactive chat, starts ahead of background work, like scheduled jobs, even during a spike in traffic." For messages arriving mid-run, "Double texting on Agent Server decides what happens next. By default the new message waits its turn, and you can choose to interrupt the active run instead." The chunk summarizes: "Agent Server queues up work reliably, and the harness decides how the agent responds to it."

### Durable execution and state
"Agent Server provides durable execution (the same pattern workflow engines like Temporal brought to long-running backend jobs), built directly into the agent runtime." It saves progress and pending approvals outside the running process so work survives crashes and redeploys; another machine picks up "from the last saved step instead of starting over, and retries are capped so a run that keeps failing does not loop forever." Approval waits park with "no active compute, only persisted state," resuming hours or days later.

### Streaming
"For a persistent agent, streaming has to be decoupled from execution." Agent Server separates the running agent from any single client connection: "a client can disconnect without stopping the run and rejoin later from any surface, catching up on persisted thread state and recent stream events before resuming live updates."
