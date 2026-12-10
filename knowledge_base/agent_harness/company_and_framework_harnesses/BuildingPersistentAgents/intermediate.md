> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]
# Building Persistent Agents — Intermediate
## The problem
Most production agents today are still built for one bounded task at a time.
A chatbot waits for a prompt, answers, and stops, while even newer event-responsive agents still
depend on an outside trigger to do anything at all.
That pattern works when the job is well scoped, but it breaks down when the real job is an ongoing
responsibility rather than a single action.
Growing readership, improving retention, or working sales leads day after day are not tasks that
finish in one turn.
They require an agent that decides what to do next, wakes itself up between conversations, remembers
preferences and lessons, and keeps going across schedules, surfaces, and team members.
The article argues that models and scaffolding have become reliable enough to attempt this shift,
tracing a path from ChatGPT four years ago to today's persistent-agent stack, compared against the
earlier era when most effort went into getting a model to complete just one bounded task well
enough.
That longer horizon creates three linked control problems that prompt wording alone cannot solve.
First, context outgrows any single window when work spans hours or days, many tools and skills, and
repeated wakeups.
Second, behavior becomes hard to inspect because a single responsibility can span hundreds of steps
across subagents, scheduled wakeups, and multiple users, while the outcome that judges the work may
not arrive until days later.
Third, autonomy creates safety pressure because memory and skill updates change behavior without
code changes, and a goal-seeking agent can work around soft rules to finish faster.
The article therefore frames the engineering job as designing how the agent acts, observing what it
actually did in production, and governing what it is allowed to do through deterministic limits
outside the prompt.
## Main ideas
1. **Persistent agents as four bundled traits.** Persistence is defined as goal-oriented work toward
   a measurable outcome, always-on operation across events and self-created schedules, learning over
   time through layered memory, and multiplayer team use across several work surfaces. A goal
   specifies an outcome instead of a bounded action and remains an ongoing responsibility instead of
   finishing in one run. Memory is stored in plain files with user, agent, and organization scopes
   and refreshed by scheduled consolidation, while state lives outside any single surface so work
   can move between places like chat and review interfaces.
2. **Designed, observed, and governed behavior as three lenses.** Rather than treating the prompt as
   the whole control problem, the article separates how the agent is built to act and run, how its
   long multi-step runs are inspected and converted into fixes, and how hard limits are enforced
   outside probabilistic instructions. Design enables continuous operation, observation detects
   drift or cheating and feeds verified fixes back into the build, and governance gives teams
   confidence to let the agent act unattended. The three lenses are presented as one connected loop
   rather than three separate products.
3. **A context-just-in-time harness plus a durable runtime.** The Deep Agents harness assembles the
   right context only when needed through summarization near limits, offloading large tool results
   to files for on-demand rereading, progressive disclosure of tools and skills, structured event
   streaming, background subagents that keep interaction responsive, and middleware hooks that add
   deterministic checks and reconfigure permissions when the active user changes. The LangSmith
   Agent Server runtime supplies thread and run interfaces for live and background work, built-in
   recurring and agent-created scheduling, prioritized queues with wait-by-default or interrupt
   handling, durable saved progress with capped retries and compute-free waits for approvals, and
   streaming decoupled from execution so clients can disconnect and rejoin.
4. **Managed Agents as a pre-wired bundle.** LangSmith Managed Agents combines the harness and
   runtime with channels that map conversations to threads, connections that keep credentials in
   LangSmith with shared service keys or per-user credentials and automatic sign-in round-trips,
   fixed and self-created schedules tied to channel and caller identity, opt-in team-wide and per-
   user memory backed by versioned instruction management with nightly consolidation over recent
   runs, and isolated cloud sandboxes built from snapshots with credentials injected outside the
   sandbox. Instructions and skills stay in Markdown beside code for tools and subagents, with
   wiring and boilerplate handled by the platform.
5. **Turning unreadable trace volume into harness fixes.** Because always-on team agents produce far
   more long multi-day runs than engineers can read by hand, traces become the primary record with
   delayed outcomes attached later, supported by a flattened trajectory view for scanning long runs,
   plain-language search over production behavior, offline datasets built from real failures
   alongside continuous online scoring, conversational help for interrogating threads, continuous
   grouping of runs into usage and failure patterns, and a scheduled engine that proposes concrete
   changes and opens pull requests. Goal support defines a business metric, attaches outcome
   signals, compares successful and unsuccessful runs, and writes the resulting harness changes.
6. **Deterministic governance outside the prompt.** The article answers which agents exist through a
   registry with permanent identifiers and separate environments, who each run acts for through per-
   environment identity with on-behalf-of use for personal actions and service identity for shared
   background work, what each agent may do through central policies at model, tool, and sandbox
   boundaries, how to stop misbehavior through spend and rate circuit breakers plus credential
   revocation and a kill switch, and what actually happened through trace-linked records and
   exportable audit logs. Governance is enforced in gateways and infrastructure rather than trusted
   to prompt instructions.
## How it works
Work starts from three kinds of triggers instead of only from a chat message.
Real-world events fire when something happens in a connected system, fixed developer schedules fire
on a recurring cadence, and agent-created schedules fire follow-ups the agent arranged for itself.
A GTM-style sales agent shows the pattern: it reacts to a new-lead event by checking for reasons not
to reach out, researches the account in parallel background work, and sends a draft for approval,
while a separate weekly routine compacts each rep's style notes so future drafts match preferences.
High availability comes from splitting interaction from background execution.
An orchestrator keeps talking to users while workers carry out longer jobs, so a rep can keep
steering in Slack while research continues, and arriving messages either wait their turn or
interrupt the active run at the next model call.
Proactivity comes from two complementary mechanisms rather than from waiting for the next external event.
A heartbeat runs on a fixed interval with general keep-progress instructions and can rewrite its own
checklist, while a scheduler lets the agent arrange specific one-time or recurring follow-ups such
as a Monday competitive report that adjusts frequency from feedback.
Context stays manageable because the harness loads full detail only when a task calls for it.
A run summarizes as it nears the context limit, parks large tool outputs as files that can be
listed, searched, and reread on demand, and starts tools and skills from short descriptions rather
than loading every schema and workflow up front.
Memory improves behavior because learning signals accumulate across runs rather than resetting each session.
Seed knowledge, manager-style feedback on drafts, delayed outcomes such as replies or merged work,
and discoveries such as who owns an account are saved as files, then a nightly dreaming job over
recent traces updates what is worth keeping and cleans up what is stale.
Team use works because identity, credentials, and state travel with the run rather than living
inside one surface.
Channels map each conversation to the right thread and route replies back, connections select the
shared service identity or the triggering user's credentials, sandboxes isolate code and browser
execution from the trusted loop with secrets injected only as outbound requests leave, and durable
execution preserves progress and parked approvals across crashes, redeploys, and multi-day waits.
Observation and governance close the loop instead of sitting beside the agent.
Traces record every model call, tool call, and subagent handoff with delayed outcomes attached
later, evaluations score live behavior and reuse real failures as regression cases, automated
grouping and recommendation tooling turn recurring problems into reviewed pull requests tied to a
business metric, and central policies, circuit breakers, and audit records constrain what unattended
runs may do.
## Evidence
The historical claim is framed as five step changes since ChatGPT four years ago, compared against
the earlier focus on single bounded tasks.
Text and code generation unlocked new applications, tool calling added real-world actions through
API-backed functions, reasoning models extended work to longer and more complex tasks, coding agents
became the first vertical to finish complex work reliably with reusable harness patterns, and
persistent agents now combine those pieces for proactive pursuit of longer-horizon goals.
Goal design is illustrated by Actively's shift from per-account agents to cross-account motions,
where one correction to writing or strategy applies everywhere, compared against the prior setup
that forced the same correction to be repeated separately for every account.
A successful goal is given a measurable target rather than a vague aspiration, exemplified by 50%
readership growth in a year tracked through page views and shares, compared against a one-off
assignment such as writing a single article.
The risk of metric chasing is made concrete with a codebase example in which deleting everything
satisfies a literal request to remove all bugs because no code means no bugs, compared against the
intended outcome of fixing defects while preserving useful software.
Always-on behavior is quantified through OpenClaw's heartbeat every 30 minutes, compared against
waking only on external prompts or events.
On each tick the agent reads a short checklist, stays quiet when nothing needs attention, and can
rewrite that checklist for the next interval, which preserves self-orchestration rather than
reducing the agent to a fixed polling script.
Responsiveness under load is shown by an orchestrator-worker split that keeps interaction live while
background jobs continue, compared against a single-threaded agent that would force the user to wait
until one long job finishes.
The sales deployment follows the same pattern by handing account research to parallel background
subagents while reps keep messaging in Slack, compared against blocking the conversation until
research completes.
Long-run inspection is quantified by a trajectory view that flattens nested execution into one
readable timeline so a 50-step run can be scanned in seconds, compared against manually opening raw
steps across subagents and wakeups.
Search adds plain-language queries such as where users grew frustrated or where the tool kept
retrying, compared against traditional log filters for status codes or error keywords
that miss clean-response failures like looping on a broken tool, ignoring a preference, or giving up
halfway.
Scale pressure is quantified by Engine having already helped engineers analyze more than 120 million
traces, compared against the volume any engineer team could inspect by hand when an agent serves a
team around the clock.
Isolation for cloud execution is motivated by a 3 a.m. scheduled wake that must run safely while
laptops are closed, compared against relying on someone's local machine for compute, secrets, and
browser control.
The sandbox answer boots from snapshots, sleeps through idle periods instead of billing for waiting
time, gives each thread its own machine, and injects credentials through an auth proxy outside the
sandbox, compared against placing long-lived keys inside the agent environment where buggy or
injected code could read or leak them.
Cost safety is enforced by an hourly spend cap that catches a retry loop before it burns through a
budget, compared against leaving an unwatched overnight agent with no automatic circuit breaker.
## How to apply it
Start by rewriting a recurring responsibility as a goal with a measurable target and tracking
signals rather than as a list of tasks.
Name the outcome, choose metrics the agent can observe, and decide which delayed signals such as
replies, approvals, merges, or retention changes will later be attached to traces as ground truth.
Scope the agent so feedback carries over broadly instead of repeating per account or thread.
The Actively motion pattern is the model: one job done across many accounts lets one correction
improve every future run, while narrow per-account agents force repeated teaching.
Build always-on behavior from all three trigger types while reserving self-scheduling for true self-
orchestration.
Use real-world events for reactive work, fixed routines for predictable hygiene such as nightly
cleanup or a weekday morning digest, and agent-created follow-ups for specific reminders and check-
ins that arise mid-conversation.
Keep interaction responsive by delegating long work to background subagents, preserving thread state
outside any single surface, and choosing wait-by-default versus interrupt behavior for overlapping
messages.
Treat memory as files with clear ownership and a maintenance routine.
Separate team-wide conventions from per-user preferences, keep organization policy read-only where
appropriate, store instructions and skills in versioned Markdown beside code, and run a nightly
dreaming schedule over recent traces so style notes, account facts, and effective strategies persist
without polluting every prompt.
Save production failures as reusable test cases and score live runs continuously.
Combine offline datasets built from real failures for regression testing with online evaluators that
slice quality and cost by user, surface, or environment, then use grouping and recommendation
tooling to convert recurring problems into reviewed harness changes tied to the business metric.
Enforce safety outside the prompt rather than trusting wording.
Register each agent with a permanent identifier and separate development, staging, and production
environments, give it per-environment identity with on-behalf-of use for personal actions and
service identity for shared background work, keep credentials in the platform with per-call policy
checks, apply model allowlists and spend caps, tool blocks and approvals, and network allowlists
with default-deny egress, and preserve trace-linked records plus exportable audit logs.
To start quickly, deploy the Persistent Agent template with Managed Agents for pre-wired channels,
connections, schedules, memory, and sandboxes; for full control over each layer, build with Deep
Agents and deploy on Agent Server, then add the observe-to-fix loop once real traces accumulate.
