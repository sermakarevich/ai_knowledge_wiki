> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Always-on
**In one sentence:** A persistent agent is always-on because it is event-driven, highly available while background work runs, and proactive through self-scheduling — which lets it orchestrate itself toward its goal instead of waiting for a prompt like a chatbot or ambient agent.
## Key points
- Persistent agents differ from chatbots (which run only when a user sends a message) and ambient agents (which respond to events or a schedule): a persistent agent orchestrates itself, "deciding which events to respond to and what to work on next in service of its goal."
- Always-on has three characteristics: event-driven (starts work on real-world events or schedules without a prompt), highly available (user can reach and steer it while it works in the background), and proactive (schedules its own check-ins to keep progressing with no external trigger).
- Three event sources trigger work: real-world events (e.g., GitHub, email, Slack; GTM Agent responds to Salesforce new-lead events by checking for reasons not to reach out, researching the lead, and sending a Slack draft for approval), developer-set fixed-cadence schedules (e.g., GTM Agent's weekly job compacting each rep's saved style and writing preferences), and agent-configured self-schedules.
- Self-scheduling is what sets a persistent agent apart from an ambient agent: e.g., Harmonic's Scout research agent lets an investor say "every Monday, show me the deals our competitors made last week," then schedules itself on that cadence and delivers the report.
- High availability is implemented by decoupling interaction from background work: DeepSeek's Super-agents split into an orchestrator that talks to users and workers that carry out background tasks, so the orchestrator never waits and users can steer tasks in real time; GTM Agent likewise hands account research to parallel background subagents while reps keep messaging in Slack.
- Proactivity uses two mechanisms: a heartbeat (fixed-interval schedule with general "keep making progress" instructions; OpenClaw wakes on a heartbeat every 30 minutes by default, reads a short checklist, stays quiet if nothing needs attention, and can rewrite that checklist during a heartbeat) and a scheduler (agent schedules its own runs for specific tasks instead of relying on a fixed schedule).
- LangSmith Engine is given as an always-on example: it reviews production traces in batches on a dynamic schedule tuned for cost and performance, groups recurring failures into issues, and proposes a fix for each one.
---
## Always-on — overview
**Covers:** "Always-on" section, intro through three-characteristic list

The first agents were chatbots, which ran only when a user sent a message. In early 2025 the source describes ambient agents, which respond to events or run on a schedule instead of waiting for a prompt.

What sets a persistent agent apart from an ambient agent is self-orchestration:

> deciding which events to respond to and what to work on next in service of its goal.

Example given:

> LangSmith Engine is an example of an always-on agent. It reviews production traces in batches on a dynamic schedule tuned for cost and performance. Each run groups recurring failures into issues and proposes a fix for each one.

Three characteristics make an agent always-on:

| Characteristic | Definition in source |
|---|---|
| Event-driven | Starts work when something in the real world happens or a schedule fires, without waiting for a prompt. |
| Highly available | A user can still reach it and steer it while it's busy with other work in the background. |
| Proactive | It schedules its own check-ins, so it keeps making progress on its goal even when nothing outside it has happened. |

No figures are referenced in the chunk for this section.

## Event-driven
**Covers:** "Event-driven" subsection

The first criterion for an always-on agent is that it is event-driven: it can be triggered by real-world events and scheduled jobs as well as by a human prompt. The source notes Anthropic calls these always-on agents "because they respond in real time to external events," and refers to a diagram showing three types of event sources.

The three event sources:

- **Real-world events:** triggers that fire when something happens in a connected system such as GitHub, email, or Slack. Example: "Our GTM Agent responds to Salesforce events. When a new lead comes in, it first checks for reasons not to reach out, like a recent support ticket or a teammate's email earlier that week. Then it researches the lead and sends the rep a draft in Slack to approve."
- **Developer schedules:** triggers preset by the developer that run on a fixed cadence. Example: "GTM Agent runs a weekly job, set by its developers, that compacts each rep's saved style and writing preferences so it gets better at writing on their behalf over time."
- **Agent schedules:** triggers configured by the agent itself using a tool to schedule its own runs to keep making progress toward its goal, adjusting them in response to feedback like changing the frequency of a report. The source notes that when the agent sets these on its own initiative, it is being proactive (covered below). Example: "Harmonic, a startup discovery platform for venture capitalists, builds self-scheduling into its research agent, Scout. An investor describes a recurring job in plain language, like 'every Monday, show me the deals our competitors made last week,' and Scout schedules itself to run it on that cadence and deliver the corresponding report."

## Highly available
**Covers:** "Highly available" subsection

A persistent agent works on many tasks at once in pursuit of its goal, so ignoring the user until one finishes would be frustrating. Being highly available means it responds promptly whenever a user prompts it, even while background work continues.

Mechanism described:

> DeepSeek calls this trait being productive and applies it to its persistent agents, which it calls Super-agents. It built this capability by splitting the agent in two: an orchestrator that talks to users, and workers that carry out tasks in the background. Since the orchestrator never waits on that work, it's always available to users, who can ask for something new or steer a task in real time while it runs.

The source adds that availability also depends on where an agent can be reached, covered in the multi-surface section.

Example: "Our GTM Agent hands account research to subagents that run in the background in parallel. Reps can keep messaging the agent in real time in Slack while that research runs."

## Proactive
**Covers:** "Proactive" subsection

A proactive agent schedules its own runs to keep making progress toward its goal, building on the agent schedules described under event-driven. Persistent agents generally do this through two mechanisms:

- **Heartbeat:** a special case of a schedule that runs on a fixed interval, with general instructions to keep making progress toward the agent's goal. Example: "OpenClaw wakes on a heartbeat every 30 minutes by default. On each heartbeat it reads a short checklist and decides whether anything needs your attention. If nothing does, it stays quiet. During a heartbeat it can also rewrite that checklist, which changes what it checks on the next one."
- **Scheduler:** lets the agent schedule its own runs for specific tasks so it doesn't have to rely on a fixed schedule.

The source states: "Self-scheduling is how a persistent agent orchestrates itself, and that's what sets it apart from an ambient agent."

## Improves over time
**Covers:** "Improves over time" section as present in chunk

Persistent agents learn and improve over time through memory, defined as "just information learned over time" — like humans saving what they learn in one session and using it in the next. The source states: "The better the memory, the faster an agent can achieve a goal."

Learning signals listed (framed as what a new teammate learns from):

- A seed of existing knowledge (e.g., onboarding docs read in the first week)
- Feedback on work (e.g., a manager's notes on a first draft or pull request)
- Outcomes of actions, often arriving later (e.g., whether a launch hit its targets)
- Discovery of information along the way (e.g., learning which teammate owns which accounts)

GTM Agent example in chunk: it researches new leads and drafts outbound emails, learning via seed (org knowledge written with subject-matter experts), feedback (rep edits compared to drafts to record style notes reused before the next email), outcomes (replies or lack thereof tied back to drafts to learn effective writing strategies), and discovery (an account status change found while researching shapes the next draft).

### Memory infrastructure
**Covers:** "Memory infrastructure" subsection as present in chunk

Storing memory is described as the easy part — usually as simple as a file, which models read and edit effectively and humans can review and audit. The hard part is keeping memory useful as it grows: deciding what's worth keeping and cleaning up stale or contradictory entries.

One management method is dreaming: "a scheduled background run that reads the agent's recent traces and updates its memory before the next run." GTM Agent's version is the weekly job compacting each rep's style notes. The source notes dreaming is an event-driven job on a developer-set schedule, so the agent manages it as one more task in service of its goal.

## Multiplayer and multi-surface
**Covers:** "Multiplayer and multi-surface" section as present in chunk

Persistent agents can work like teammates by working in team settings (multiplayer) and where teams work (multi-surface).

### Multiplayer
**Covers:** "Multiplayer" subsection as present in chunk

A multiplayer agent is one that can be invoked by many different users in a single session. The source states all LangChain agents are multiplayer, accessible in Slack DMs and in channels enabling multiplayer experiences. Permissions are hard because every message can come from a different person, so the agent must work out accessible tooling and credentials from context and participants.

Example: "Our GTM Agent started with the sales team and spread across the company. Engineers use it to check product usage, and customer success pulls support history before renewal calls. Tools that act as one person, like email, only work in a DM with the agent. In shared channels they're switched off, so nobody in the thread can reach a teammate's inbox through it."

### Multi-surface
**Covers:** "Multi-surface" subsection as present in chunk

A multi-surface agent can be reached from and respond in more than one place because different work suits different platforms. Example: "Our GTM Agent works in both Slack and a web app. In Slack, reps can approve one-off Gmail drafts as they come in," while bulk review uses a custom review UI because the Slack UX wasn't sustainable for bulk work.

Managing this is hard because UIs differ in capabilities and expectations (Slack: send/receive messages and files; email: edit agent-generated content directly), so agent state must live outside all surfaces to let an activity begin in one place and continue in another.

## How the pillars tie together
**Covers:** "How the pillars tie together" section

The source states the four pillars are intertwined:

- "A goal-oriented agent depends on being event-driven, since it has to wake itself up to keep making progress between conversations."
- "Staying aligned with a goal depends on improving over time, because user feedback is critical for driving progress towards and remaining aligned with a goal (like in Actively's case)."
- "Being multi-surface helps an agent feel always-on, as long as the experience is consistent across every surface people reach it from."

It closes by saying building persistent agents with these qualities needs a platform for designing behavior, observing what the agent does, and governing what it is allowed to do, with the next three sections covering how LangSmith supports each one.
