# Always-on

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
