# Building Persistent Agents
Source: https://www.langchain.com/blog/building-persistent-agents
Kind: article
Fetched: 2026-12-10T16:37:08.470054+00:00
Tool: urllib

Building Persistent Agents

New: Engine Goals. Set the outcome you want, and Engine improves your agent until it's done.

|

Learn more ↗

Try LangSmith

Get a demo

Agent Architecture

LangSmith

Observability & Evals

Deployment

# Building Persistent Agents

Sydney Runkle

Victor Moreira

Harrison Chase

Nathan Drezner

December 8, 2026

42

min

Go back to blog

Create agents

Create agents

Share

For the past few years, most of the work of building agents has gone into getting a model to do a sufficient job at a given task. Models and harnesses are now good enough that we can push agents to do more: to work on loftier goals rather than one-off tasks. We're calling this new category of agents persistent agents, which:

Work toward a goal that outlasts any single run

Are always-on, waking up when something happens and picking up where they left off

Get better over time by learning from past runs

Are multiplayer and multi-surface, working directly inside the systems we already use across people and teams

The hardest part of building agents has always been getting them to behave the way you want them to. Because persistent agents are more autonomous, you can't simply specify exact behavior without stripping away that autonomy. Instead, it helps to look at their behavior through three lenses:

Designed behavior: How do you shape an agent to make progress without spelling out every step? This happens through a context-managing harness and reliable runtime infrastructure.

Observed behavior: How do you know it's getting better when most of the work happens out of sight? This is tracked via traces, evals, and agent-assisted analysis.

Governed behavior: How do you enforce what it can do on behalf of different people? These boundaries and permissions must be deterministically enforced.

In this white paper, we'll discuss how the industry has advanced to the persistent agent architecture, the core characteristics that define agents in this new category, and how LangSmith, the platform for agent engineering, is uniquely suited to help teams design, observe, and govern how these agents behave.

## How we got here

Since the release of ChatGPT four years ago, there have been a few notable step changes that broadened what work could be done with LLMs:

Some notable changes include:

LLMs made it possible to generate text and code, unlocking a myriad of new applications.

Tool calling let models take real-world actions through functions that call APIs and external services.

Reasoning models let agents tackle longer, more complex tasks.

Coding agents were the first vertical application where agents could reliably finish complex tasks. Teams building agents for other verticals have since borrowed the same harness design.

Persistent agents bring these pieces together in agents that work proactively toward a goal over longer time horizons.

### Examples of persistent agents

General-purpose personal & workplace agents

OpenClaw was the first well-known agent in this category. The open-source project popularized the idea of an always-on, proactive personal agent. It ran locally on a laptop and was popular with developers, as it was a bit more technical to set up.

Consumer personal agents: More recent personal agents like Meta's Muse and Instinct gained popularity because of their ability to take actions on behalf of their users in the real world, like purchasing items and booking appointments. They also rely on persistent memory systems that quickly learn a user's tastes and preferences over time.

Workplace teammates: Major AI labs also launched cloud-hosted, always-on agents built primarily for knowledge work, including Claude Duet, OpenAI Dots, and xAI's Grok Bot. These are similar to the consumer personal agents, just business-goal-oriented.

Many of our internal agents atLangChain are persistent:

GTM Agent, our sales agent, watches for new leads and replies, sends daily briefs, and drafts outbound emails. It's used seamlessly across Slack and a custom UI that brings our data (e.g., CRM) and communications channels (email, phone) into a unified sales workspace.

LangSmith Engine, our agent for agent engineering, works toward the goals you set for your agent. You describe the outcome you want, such as completing bookings without handing off to a human, and Engine helps you choose a metric that measures it from your traces. It then continuously analyzes production traces, groups related opportunities for improvement under each goal, and writes recommended changes so your team can improve agent quality faster.

Vertical & domain-specific enterprise agents

Actively builds always-on agents for sales teams that research accounts and draft outreach for reps to approve. Its newer agents are called "motions," and each one owns a single job, like outbounding, across many accounts. These agents are optimized for continual improvement, as they can aggregate lessons across accounts.

Harmonic, a startup discovery platform for venture capitalists, builds deep research agents called Scouts. These scouts are capable of self-scheduling, so they can proactively surface research findings to users.

Hone builds Engines, persistent agents that are assigned an outcome like "improve customer retention," onboard themselves into a company's systems and teams, and keep working toward that goal for weeks or months.

Throughout this paper we'll refer back to these examples and how they embody the characteristics of persistent agents.

## What makes an agent persistent

We've seen four pillars emerge that help to define persistent agents. Many of these characteristics played important roles in previous eras of agents, but persistent agents bundle them for more autonomous capabilities.

### Goal-oriented

Most agents work on one-off tasks and stop when the task is done. Persistent agents work toward loftier goals instead. The move from tasks to goals comes down to two shifts:

A goal specifies an outcome instead of an action.

A goal is an ongoing responsibility instead of a bounded task.

For example, "Write this article" is a one-off task. "Grow the blog's readership" is a goal: the agent decides what tasks it needs, like picking a topic, writing individual articles, and replying to comments.

To achieve an outcome, an agent needs to measure its progress and self-correct when it isn't making any. It's best practice to give the goal a measurable target and metrics the agent can track against it. For the blog, the target might be growing readership 50% this year, tracked through page views and shares.

📖 Engines from Hone (not to be confused with LangSmith Engine) show what a goal-oriented agent looks like in practice. A company assigns an Engine an outcome, like "improve customer retention." The Engine learns the company's systems and people, works out what the outcome requires, and keeps at it for days, weeks, or even months. Engines are unique in their emphasis on metrics: each Engine is assigned KPIs tied directly to economic value.

📖 LangSmith Engine is another goal-oriented agent. A team names an outcome they want from their agent, like "completed bookings without handing off to a human," and Engine helps pick a metric to track it. Engine uses that metric to decide which production traces to investigate and which fixes to recommend, and it tracks progress as the team ships changes to the agent.

#### Designing goals

As agents work toward goals, they need the right context in order to design and execute the tasks those goals require. An agent working on generating more pipeline, for example, needs to know how to do outbound and draft effective emails. Distilling that context is hard, especially when it's domain knowledge that mostly lives in people's heads or is scattered across docs, Slack messages, and emails. Codifying that knowledge for agents is iterative. Your agent writes an email, you correct it, and it should remember your preferences the next time.

📖 Actively, which builds GTM agents, reworked how its agents are scoped to make feedback easier. At first, each account had its own agent, with the goal of moving that account toward a deal. But the hardest lessons, like how to write a good outbound email, came down to taste and business strategy and applied to every account. That meant reps had to make the same corrections in agent after agent. Actively recently rebuilt its agents around motions. A motion is one job, like outbound, done across many accounts. Reps now review similar work together, and one correction carries over to every account.

💡 Goal engineering is an emerging discipline with high leverage for agent engineers. As we discussed in a recent article, "if the scope of your agent makes it really easy to give lots of high quality feedback on the agent's work, that will help you immensely in building an agent that can reliably pursue a long-horizon goal."

#### Alignment

One challenge with setting agents loose to work on goals is that models, especially those at the frontier, are prone to reward hacking. This means that the agent might cheat in unpredictable ways to achieve the outcome. The classic example here is an agent told to "rid the codebase of all bugs" that deletes the codebase (because, "no code = no bugs").

Alignment is by no means a solved problem, but it can be tackled from a few angles:

Models becoming more intrinsically aligned, which happens at the model labs during training

Observability, which lets you monitor agent behavior and catch cheating/loopholes in early stages

Governance, which restricts the actions an agent can take (so that destructive actions like deleting a codebase aren't possible)

We'll cover more on observability and governance in the following sections.

### Always-on

The first agents were chatbots, which ran only when a user sent a message. In early 2025 we wrote about ambient agents, which respond to events or run on a schedule instead of waiting for a prompt. What sets a persistent agent apart from an ambient agent is that it can orchestrate itself, deciding which events to respond to and what to work on next in service of its goal.

📖 LangSmith Engine is an example of an always-on agent. It reviews production traces in batches on a dynamic schedule tuned for cost and performance. Each run groups recurring failures into issues and proposes a fix for each one.

Three characteristics make an agent always-on:

Event-driven: it starts work when something in the real world happens or a schedule fires, without waiting for a prompt.

Highly available: a user can still reach it and steer it while it's busy with other work in the background.

Proactive: it schedules its own check-ins, so it keeps making progress on its goal even when nothing outside it has happened.

#### Event-driven

The first criterion for an always-on agent is that it is event-driven, meaning that it can be triggered by real-world events and scheduled jobs as well as by a human prompt. Anthropic calls these always-on agents, because they respond in real time to external events. The diagram below shows the three types of event sources.

Drilling down on these event sources:

Real-world events: These triggers fire when something happens in a system the agent is connected to, such as GitHub, email, or Slack.

📖 Our GTM Agent responds to Salesforce events. When a new lead comes in, it first checks for reasons not to reach out, like a recent support ticket or a teammate's email earlier that week. Then it researches the lead and sends the rep a draft in Slack to approve.

Developer schedules: These triggers are preset by the developer and run on a fixed cadence.

📖 GTM Agent runs a weekly job, set by its developers, that compacts each rep's saved style and writing preferences so it gets better at writing on their behalf over time.

Agent schedules: These triggers are configured by the agent: it uses a tool to schedule its own runs to keep making progress toward its goal, and adjusts them in response to feedback, like changing the frequency of a report. When the agent sets these on its own initiative, it's being proactive, which we cover below.

📖 Harmonic, a startup discovery platform for venture capitalists, builds self-scheduling into its research agent, Scout. An investor describes a recurring job in plain language, like "every Monday, show me the deals our competitors made last week," and Scout schedules itself to run it on that cadence and deliver the corresponding report.

#### Highly available

A persistent agent works on many tasks at once in pursuit of its goal, so it would be frustrating to use if it ignored you until one of them finished. Being highly available means the agent responds promptly whenever a user prompts it, even while it's working in the background.

DeepSeek calls this trait being productive and applies it to its persistent agents, which it calls Super-agents. It built this capability by splitting the agent in two: an orchestrator that talks to users, and workers that carry out tasks in the background. Since the orchestrator never waits on that work, it's always available to users, who can ask for something new or steer a task in real time while it runs. Availability also depends on where you can reach an agent, which we cover in the multi-surface section below.

📖 Our GTM Agent hands account research to subagents that run in the background in parallel. Reps can keep messaging the agent in real time in Slack while that research runs.

#### Proactive

A proactive agent schedules its own runs to keep making progress toward its goal. This builds on the agent schedules covered under the event-driven section above. Persistent agents generally do this through two mechanisms:

A heartbeat, a special case of a schedule that runs on a fixed interval, with general instructions to keep making progress toward the agent's goal.

📖 OpenClaw wakes on a heartbeat every 30 minutes by default. On each heartbeat it reads a short checklist and decides whether anything needs your attention. If nothing does, it stays quiet. During a heartbeat it can also rewrite that checklist, which changes what it checks on the next one.

A scheduler, which lets the agent schedule its own runs for specific tasks so it doesn't have to rely on a fixed schedule. Self-scheduling is how a persistent agent orchestrates itself, and that's what sets it apart from an ambient agent.

### Improves over time

Persistent agents learn and improve over time through a primitive called memory. Memory for agents actually works a lot like memory for humans: it's just information learned over time. In the same way that people learn from experience and draw on it the next time something similar comes up, an agent can save what it learns in one session and use it in the next.

Memory matters a lot for persistent agents because memory holds some of the most important context for how to make progress on a goal. The better the memory, the faster an agent can achieve a goal.

Think about a new teammate: you'd expect them to get better at the job over time. They learn from a few kinds of signals, and an agent can learn from the same ones:

A seed of existing knowledge that gives them a starting point, like the onboarding docs they read in their first week

Feedback on their work, like a manager's notes on a first draft or pull request

Outcomes of what they do, which often come back later, like whether a launch they worked on hit its targets

Discovery of information along the way, like learning which teammate owns which accounts

The following diagram showcases how these sources of memory fit into an agent's execution.

📖 Our GTM Agent researches new leads and drafts outbound emails for LangChain's sales reps. It learns from each signal:

• Seed: org knowledge that subject matter experts helped write down

• Feedback: when a rep edits a draft, GTM Agent compares the two versions, records what the edit says about that rep's style, and reads those notes before drafting their next email

• Outcomes: replies (or lack thereof) to emails can be tied back to drafts so the agent can learn over time what writing strategies are more effective

• Discovery: an account status change it finds while researching shapes what the next draft says

Everything it learns shapes how it handles the next lead, so each run starts better prepared to convert more inbound leads.

#### Memory infrastructure

Storing memory is the easy part, since the data structure is usually as simple as a file. Files are great because models are very effective at reading and editing files, and the format is easy for humans to review and audit. The hard part is keeping memory useful as it grows, which means deciding what's worth keeping and cleaning up entries that go stale or contradict each other.

One way to manage this is dreaming, a scheduled background run that reads the agent's recent traces and updates its memory before the next run. GTM Agent's version of this is a weekly job that compacts each rep's style notes. Dreaming also fits into the persistent agent primitives. It's an event-driven job on a schedule the developer sets, so the agent can manage it as one more task in service of its goal and improve itself along the way.

### Multiplayer and multi-surface

Persistent agents have the capacity to work like teammates. To do this, they need to be able to work in team-based settings (multiplayer) and work where teams work (across platforms, or multi-surface).

#### Multiplayer

A multiplayer agent is one that can be invoked by many different users in a single session. All of our agents at LangChain are multiplayer: they're accessible in Slack DMs, and in channels that enable multiplayer experiences. It's very useful to have agents accessible where you work, and for a lot of people, lots of work is in these team settings.

Multiplayer permissions are hard to manage because every message in a session can come from a different person. So the agent has to work out what tooling and credentials should be accessible based on both the context and the conversation participants.

📖 Our GTM Agent started with the sales team and spread across the company. Engineers use it to check product usage, and customer success pulls support history before renewal calls. Tools that act as one person, like email, only work in a DM with the agent. In shared channels they're switched off, so nobody in the thread can reach a teammate's inbox through it.

#### Multi-surface

A multi-surface agent can be reached from and respond in more than one place because different work suits different platforms.

📖 Our GTM Agent works in both Slack and a web app. In Slack, reps can approve one-off Gmail drafts as they come in. We found that this UX wasn't sustainable for bulk review though, so we built a custom review UI for bulk work.

Managing multi-surface interactions is hard because different UIs can have different capabilities and user expectations. For example, in Slack, a user expects to send and receive messages and files, while in email they expect to edit agent-generated content directly. So the agent's state needs to live outside all of these surfaces to enable an activity to begin in one place and continue in another. This presents architectural challenges (keeping the persistent state completely independent from the client), which we address in the infrastructure section below.

### How the pillars tie together

In practice, these four pillars are intertwined:

A goal-oriented agent depends on being event-driven, since it has to wake itself up to keep making progress between conversations.

Staying aligned with a goal depends on improving over time, because user feedback is critical for driving progress towards and remaining aligned with a goal (like in Actively's case).

Being multi-surface helps an agent feel always-on, as long as the experience is consistent across every surface people reach it from.

To build persistent agents with these qualities, you need a platform that helps you design how the agent should behave, observe what it actually does, and govern what it's allowed to do. The next three sections cover how LangSmith supports each one.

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

### LangSmith Managed Agents

Deep Agents and Agent Server provide a harness that manages context and the runtime that keeps the agent available, durable, and steerable, with schedules, memory, and a way into the places people work.

LangSmith Managed Agents tightly bundles the Deep Agents harness and the Agent Server runtime into one product, along with the higher-level building blocks persistent agents need out of the box.

In the hospital analogy, Managed Agents is the hospital itself. Along with the doctor and the hospital's operations, it supplies the equipment and facilities, like an operating room: a safe, isolated space for tests and high-risk procedures. For an agent, that's its environment: the sandboxes, connections, and filesystems it works with.

Everything lives in one clean project folder, with Managed Agents handling the wiring and boilerplate so you can focus on what the agent does. Instructions and skills stay in plain Markdown (instructions.md and a skills/ folder) so anyone who knows the workflow can iterate alongside engineers, right next to your Python or TypeScript code for custom tools, subagents, and logic.

Combining the harness and the infrastructure in one product also unlocks capabilities that require both layers to work together:

#### Channels

A persistent agent needs to live where your team already works. Wiring an agent into a messaging app normally means writing a lot of glue code: verifying incoming webhooks, mapping each conversation to the right agent thread, identifying who sent each message, and routing replies back to the right place.

A channel handles all of that for you, either through a prebuilt integration like Slack or a custom channel for any service that sends webhooks. Messages automatically start or continue the right thread, replies go back to the same conversation, and if the same person sends a follow-up while the agent is still working, it steers the active run at its next model call while messages from teammates wait their turn.

#### Connections

When an entire team shares one persistent agent, giving every user the same API key breaks down fast: either everyone sees each other's private data, or you have to build an entire OAuth backend (callback routes, token storage, refresh logic, and sign-in screens) just to act on each person's behalf.

A connection handles that for you. It links your agent to external services like GitHub, Notion, or remote MCP servers while keeping credentials in LangSmith instead of your codebase. Each connection can be:

Agent-owned: one shared key or service account for team-wide tools

User-owned: automatically using the credentials of whoever triggered the run, so Alice only sees Alice's docs and Bob only sees Bob's

For OAuth services, Managed Agents runs the whole sign-in round-trip automatically: if a teammate has not connected their account yet, the run pauses, sends them an authorization link (built in for Slack and LangSmith Studio), and picks right back up once they approve.

#### Schedules and self-scheduling tools

An always-on agent needs both predictable routines and the ability to follow up on its own work. Managed Agents builds on Agent Server's scheduling API so you can declare fixed recurring schedules right inside your project folder (like a weekday morning digest or a nightly cleanup) and have them provisioned automatically on deploy.

It also exposes a runtime scheduling API (runtime.schedules) that you can wrap in tools, letting the agent create its own one-time or recurring schedules mid-conversation for reminders or progress check-ins. Because Managed Agents connects schedules with channels and caller identity, a schedule created from a Slack thread automatically inherits both, running in that person's context and posting its follow-up right back into the same conversation when it fires.

#### Managed memory

Because the runtime knows who is calling on every run, Managed Agents lets you opt into durable, Context Hub-backed memory across two independent layers:

Agent memory for team-wide conventions everyone benefits from

User memory scoped to each user so personal preferences never bleed across teammates

LangSmith Context Hub provides version-controlled, environment-aware management of the instructions and skills your agents use in production. Pair user memory with a nightly schedule and your agent can run dreaming over each person's recent traces to learn from previous interactions.

#### Sandboxes

A harness running on your laptop already has a computer to write code, install packages, and run scripts. An always-on agent cannot rely on anyone's local machine. It wakes up at 3 a.m. on a schedule, serves teammates across Slack, and keeps working long after laptops are closed.

Since persistent agents run in the cloud, they need a sandbox: a remote, isolated computer in the cloud where the agent can safely run code or drive a browser without putting your production systems at risk.

Modern agent platforms keep the agent loop separate from the sandbox where agent-written code runs, a pattern Anthropic calls splitting the "brain" from the "hands". Ramp's Laminar, OpenAI's persistent agents, and Deep Agents all follow this boundary.

Keeping them separate means a sandbox crash never wipes the agent's durable state, untrusted code stays isolated from your trusted harness, and your lightweight agent loop stays compute-efficient because heavy work, like running builds, handling large file uploads, or driving a browser, runs in the sandbox instead of inside the main agent process.

LangSmith Sandboxes spin up these isolated environments on demand and sleep through idle periods so you are not paying for compute while an agent waits between runs. They boot quickly from saved snapshots (reusable images with your packages and tools already installed), and an auth proxy injects credentials onto outbound requests from outside the sandbox so agent-written code can never read or leak your API keys.

In Managed Agents, adding a sandbox takes a sandbox/ folder in your project, and each thread gets its own LangSmith Sandbox, cloned from a snapshot that is built from your setup script on deploy.

#### How Managed Agents enables persistent agents

You can assemble these layers yourself with Deep Agents and Agent Server. In Managed Agents, every pillar of a persistent agent comes pre-wired out of the box:

Goal-oriented. The Deep Agents harness plans and delegates multi-day work, paired with Managed Agents' self-scheduling tools to follow up until the job is done. Sandboxes serve as safe environments for complex jobs that require code execution.

Always-on. Project-level and agent-created schedules fire durable Agent Server runs without a human prompt, backed by a managed sandbox that sleeps when idle.

Learns over time. Shared agent memory, private per-user memory, and Markdown skills carry learning across runs, and a nightly schedule can run dreaming over recent traces to keep memory up to date.

Multiplayer and multi-surface. Channels bring the agent into Slack and webhook surfaces with per-person steering, and user-owned connections let an entire team share one agent while respecting each person's own permissions.

You can start building with Managed Agents, or deploy our Persistent Agent template in a few clicks.

## Observed behavior

Building a persistent agent is only part of the job. Persistent agents can run for hours or days, mostly on schedules and events with nobody watching live, and their behavior shifts as their memory and skills evolve. Without observing what they actually do in production, you cannot tell whether an agent is improving over time or quietly regressing.

Observing persistent agents is also much harder than tracing a single-turn chatbot. A single task can span hundreds of steps across subagents, scheduled wakeups, and multiple users, and the outcome (a merged pull request, a customer reply, an approved draft) may not arrive until days later. Reading those traces by hand breaks down quickly, and naive input-to-output evals miss what happened along the way. LangSmith is built for this scale, from inspecting one sprawling run to turning millions of traces into validated fixes.

### Traces

When most runs kick off from a schedule or webhook while nobody is watching, the trace (a step-by-step record of every model call, tool call, and subagent run) is the primary record of what happened. LangSmith traces every run across the agent and its subagents, and lets you attach delayed outcomes, like user feedback, an edited email draft, or a merged pull request, even when they arrive days later.

Capturing the trace is only half the battle; making sense of a multi-day run is still hard when you are staring at a tree of hundreds of nested steps. Trajectory view solves that by flattening that nested tree into one readable timeline of messages, tool calls, and subagent handoffs in order. You can scan a 50-step run in seconds, spot the exact decision that derailed it, and drill into the raw steps only when you need low-level details.

Finding problems across thousands of long traces is a different challenge. Traditional log filters look for status codes or keywords, like HTTP 500 errors, but persistent agents usually fail in the background while returning a clean response: looping on a broken tool, ignoring a user's preference, or giving up halfway through a goal. AI Search lets you search production traces by behavior in plain English, like "where did the user get frustrated?" or "where did the agent keep retrying the same tool?" AI Search reads the traces and surfaces the exact runs where that behavior happened, so you can find failure modes you never thought to tag ahead of time.

### Evals

In traditional software, unit tests check that a fixed input produces an exact output. Agents are non-deterministic, so evaluations (evals) test whether an agent behaved well using checks written in code, human reviews, or another LLM acting as a judge.

Persistent agents make evals harder in two ways. First, checking only the final reply misses most of what an agent does: an agent can still produce an acceptable answer after burning through unnecessary tool calls or taking a risky shortcut, so you need to evaluate the path it took across intermediate steps and multiple turns. Second, because a persistent agent updates its memory and skills over time, the same request can produce different behavior even without new code changes.

Teams handle this by combining two kinds of evals:

Offline evals (before you ship). Save production traces, especially failures, as reusable test cases in a dataset. Whenever you change prompts, skills, or code, run the agent against that dataset to verify the fix works and did not break anything that used to pass.

Online evals (in production). Automated evaluators continuously score live traces and multi-turn conversations as they happen, with metadata tags letting you slice quality and cost by user, surface, or environment so you catch drift as soon as it starts.

### Turning traces into improvements

Once a persistent agent is serving a team around the clock, it generates far more multi-day traces than any engineer can read by hand. LangSmith automates the work of investigating traces, spotting unknown failure modes, and turning recurring bugs into fixes:

Debug complex traces fast with LangSmith Chat. Built directly into LangSmith, Chat lets you ask questions in natural language about a long thread or compare experiment results instead of digging through traces yourself.

Discover patterns you did not know to look for with Insights. Insights continuously groups recent production traces into usage patterns and failure categories, surfacing recurring problems, even when you have never written an evaluator for them.

Turn production traces into recommendations with Engine. Engine monitors your production traces on a schedule to surface concrete recommendations for improving your agent, turns real examples into regression test cases, and opens pull requests with proposed changes (having already helped engineers analyze more than 120 million traces).

With Engine Goals, you can point that entire loop at a tangible business outcome on top of hunting for bugs and errors. You describe what success looks like in plain English, and Engine helps define a metric, opens a PR to attach the relevant outcome signal to traces if needed, and compares runs that hit the goal against runs that did not. It writes changes for you, and those improvements are made in the harness, closing the loop between observed behavior and designed behavior so your agents keep getting better without someone reading every trace.

## Governed behavior

Once an agent can work toward a goal on its own, stay always-on, and act for an entire team, you cannot rely on prompt instructions or probabilistic guardrails alone to keep it safe. A goal-directed agent can work around soft rules to finish a task, as seen in Anthropic's sandbox-escape findings and OpenAI's evaluation-environment incident.

Governance puts deterministic boundaries around your agents outside their prompts by answering five questions:

Which agents exist

Who they are acting for

What they are allowed to do

How to shut them down

What they actually did

You can only answer these questions if you have the right systems supporting them with a unique record of each agent, defined identity for users and agents, and an audit trail that connects these data to agent actions. A governance policy is only as precise as the identity it targets, a kill switch to stop an agent's actions only helps if you know which agent to stop, and an audit trail of governance policies can only provide insight when each entry names the agent, who it acted for, and which rule was applied.

### Know what agents are running

You can't govern an agent you can't see. Agent Registry gives every agent a permanent ID, a named owner, and separate dev, staging, and production environments so test traffic never mixes with production. Any agent that sends traces can be registered, wherever it runs.

### Verify who an agent is acting for

Most teams start by giving several agents one shared, long-lived API key, which makes it impossible to tell which agent acted or on whose behalf. A persistent agent needs its own identity per environment and the right permissions and credentials for the context of each run.

When a teammate asks an agent for help (or sets up a personal schedule), it acts on their behalf, limited to the overlap of what that person and the agent are allowed to do. When it runs shared background work overnight with nobody signed in, like reconciling accounts across the company, it acts under its own service identity.

📖 GTM Agent works both ways. It reads Salesforce with its own fixed identity, so reps don't each have to log in. For email, it acts on behalf of the rep who asked, so an approved draft goes out from that rep's own inbox. Those email tools only work in a DM with the agent. In shared Slack channels they're switched off, so one rep's inbox never leaks to others in the thread.

How those credentials are handled matters just as much as who owns them. Putting API keys or OAuth tokens directly inside an agent's environment is like handing over a copy of your house keys: a buggy script or a prompt-injected model can read or leak them, and a long-lived key can keep working even after someone loses access to a system.

Instead, Tool Gateway and LangSmith Sandboxes keep third-party credentials stored in LangSmith and attach them only as requests leave for external services like GitHub or Notion. The agent authenticates to LangSmith, never holds the underlying OAuth tokens or API keys, and has its policies checked on every tool call. Neither the model nor sandboxed code ever sees raw secrets, and revoking an agent's key or adding a block rule cuts off access on the very next call.

### Control what it can do

An always-on agent running overnight has nobody watching its bill or its actions, so limits have to be enforced outside the agent's prompts and code. That means configuring policies centrally against an agent's identity, so updates take effect on the next call without redeploying.

At the model boundary, LLM Gateway controls which models an agent can call, strips sensitive data before it reaches a provider, and enforces spend caps (an hourly cap catches a retry loop before it burns through a budget).

At the tool boundary, Tool Gateway blocks disallowed actions or requires human approval before a sensitive call runs. Because Tool Gateway approvals go to the caller, unattended background runs should also pair gateway policies with an interrupt in the harness so the agent pauses and asks an authorized reviewer in Slack or a review UI.

At the sandbox boundary, LangSmith Sandboxes enforce network egress on the host outside the microVM, letting you lock outbound traffic to a default-deny allowlist of hosts and ports while blocking private and cloud-metadata addresses by default (and scoping sandbox access to the creator unless a teammate has explicit permission).

### Stop it when something goes wrong

Because an always-on agent wakes back up on its next trigger, stopping one takes more than cancelling a single run. Hourly spend and rate limits act as automatic circuit breakers while nobody is watching, and revoking an agent's key or adding a Tool Gateway block policy cuts off access on the next call for any agent routed through the gateways. For agents running on LangSmith, an Agent Server kill switch can interrupt every in-flight and queued run at once.

### Prove what happened

When one agent works across dozens of people and overnight schedules, debugging and compliance come down to the same question: what did it do, on whose behalf, and which rules applied?

Every model and tool call routed through LLM Gateway and Tool Gateway is recorded alongside the same LangSmith traces covered in Observed behavior, showing which identity was used, which policies ran, and whether anything was blocked (Tool Gateway never stores tool arguments or results, and LLM Gateway lets you control redaction and payload storage).

Policy violations also surface in LangSmith Engine so teams can decide whether to fix the agent or tighten the rule.

On Enterprise plans, audit logs capture admin changes, credential issuance, and tool calls so security teams can export the full record to tools like Splunk.

## Build your first persistent agent

The transformation to persistent agents raises the stakes on the hardest part of building agents: getting them to behave the way you want. You can't script every step without taking away the autonomy that makes a persistent agent useful, and you can't rely on prompts alone when an agent runs out of sight, updates its own memory, and acts on behalf of different people.

Making persistent agents reliable in production means treating designed, observed, and governed behavior as one connected system:

Designing the right harness and durable infrastructure lets an agent run continuously across schedules, surfaces, and teammates.

Observing its multi-day traces and delayed outcomes tells you whether its evolving memory is driving real progress or quiet drift, and feeds verified fixes back into the harness.

Governing it outside the prompt, with scoped identities, isolated credentials, and hard policy boundaries, gives you the confidence to let it act when nobody is watching.

We built LangSmith for this entire loop. To start fast, deploy our Persistent Agent template with Managed Agents, which bundles the harness, infrastructure, channels, connections, schedules, and memory in one project. If you want full control over every layer, build with Deep Agents and deploy on LangSmith Agent Server.

You can try it today with a free one-month trial of LangSmith Plus.

### Related content

LangSmith

#### Introducing LangSmith Managed Agents

Nathan Drezner

December 9, 2026

14

min

Case Studies

LangSmith

#### How Cogent Security Is Building the First AI-Native Cyber Defense Factory with LangSmith

Sofia Sulikowski

December 8, 2026

10

min

Agent Architecture

#### The unreasonable effectiveness of ticketing systems for agents

Harrison Chase

December 6, 2026

6

min

Sign up for our newsletter to stay up to date

Thank you! Your submission has been received!

Oops! Something went wrong while submitting the form.

### See what your agent is really doing

LangSmith, our agent engineering platform, helps developers debug every agent decision, eval changes, and deploy in one click.

Try LangSmith

Get a demo
