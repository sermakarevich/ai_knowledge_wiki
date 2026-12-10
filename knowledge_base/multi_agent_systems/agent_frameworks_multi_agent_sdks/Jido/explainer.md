> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# agentjido/jido — In Plain Language
## What is this about?
Jido is a toolkit for building software out of small, independent workers called agents.
It is written in Elixir, a language already good at running many reliable background processes.

Think of it as a set of rules and helpers for teams of software workers.
They do jobs, talk to each other, and keep going when things fail.

The core idea is simple: each agent remembers its own state.
When it receives a task, it returns an updated self plus a short list of requested side effects.
Those side effects are not done by the agent itself.
They are handed to a runtime supervisor that carries them out.

Artificial intelligence is optional here. The base package has no models built in.
Companion packages can add language-model connections later.
But you can use Jido for plain workflows with no AI at all.

In short: Jido turns "a bunch of background jobs" into an organized system.
It pairs testable decision-makers with a reliable executor.

## Why does it matter?
Without a shared pattern, every team reinvents the same machinery.
Message formats, error handling, child-process tracking, and restart logic all get rebuilt by hand.

That hand-built glue is hard to test.
Decisions and side effects end up tangled together in the same function.

Jido matters because it separates the two. The agent decides; the runtime acts.
That split makes the decision part pure and easy to test.
Give an input, check the new state and the requested effects, with no network or database needed.

It also buys reliability for free. Agents run under supervisors.
Crashes are contained, children are tracked, and completion is recorded in state.
Completion is not inferred from "the process died," which is fragile.

For multi-agent work this is a big deal.
You get standard messaging, parent-child teams, scheduling, and persistence instead of one-off code per project.

The project also enforces its own discipline.
Contributions follow strict templates, automated checks, and a spec layer.
That spec layer records what each part promises and how it is verified.

So the value is less code to write and fewer surprises in production.
Newcomers can understand the system because every agent works the same way.

## How does it work?
Everything follows one loop: a signal arrives, an action runs, and the agent returns its new self plus directives.

A signal is just a standard event envelope — "something happened."
It gets routed to the right agent and the right action.

An action is a small reusable job: take some inputs, look at the current state, and return state updates.
It can optionally attach requested effects to that result.

The agent itself never changes in place.
Calling `cmd` with an action returns a brand-new agent with updated state. The old copy is untouched.

If the action already has everything it needs, it just does the work directly and updates state.
If the work should be owned by the outside world, the action returns a directive instead.
Examples are sending a message, starting a child agent, scheduling a timer, or stopping something.

A directive is a plain description like "emit this event" or "spawn that child."
The agent never executes it; the runtime does.

That runtime is called AgentServer.
It is a supervised background process that holds the agent, routes signals, runs the decision, and then carries out each directive in order.

Around this core sit plug-ins: small add-on capabilities such as memory, identity, or conversation threads.
Each plug-in gets its own isolated slice of state, so add-ons cannot corrupt each other.

Strategies control the flow.
Run actions directly for simple cases, or use a state machine when work must move through defined steps.

For scale, agents can be grouped into pods — named teams with a known layout.
Keyed singletons sleep when idle and wake with their saved state.

Durability comes from two pieces: an append-only journal of what happened, and small checkpoints that point back to it.
Storage can be in memory, files, or Redis.

## Where can this be used?
Anywhere work is naturally a set of steps, retries, or cooperating workers.

A classic fit is workflow automation: order processing, onboarding checklists, or data pipelines.
Each step updates shared state and triggers the next step.

Another fit is background job teams.
A parent agent spawns children to fetch data, summarize results, or watch sensors, then collects their answers.

Scheduled and repeating work fits well too.
Agents can request timers and calendar-style recurring jobs that wake them with a signal.

Multi-tenant services can use partitions and named instances.
Each customer then gets an isolated namespace on shared machinery.

Long-running assistants are possible.
Thread and memory plug-ins keep conversation history, while persistence lets an agent hibernate and resume later.

Operations tooling benefits as well.
The same patterns for signals, errors, and telemetry give structured logs, traces, and clean shutdown or retry behavior.

What it is not: it will not write your business rules for you, and it does not include a language model.
You bring the logic; Jido brings the organization, delivery, and fault tolerance.

## Conclusions & takeaways
The big idea is a purity boundary.
Keep decisions pure and testable, and push effects into typed requests the runtime owns.

Once you accept that split, the rest follows naturally.
You get standard events, reusable actions, supervised execution, and durable teams.

For builders, the practical payoff is confidence.
You can test the brain of each agent without standing up infrastructure.
Then you trust the runtime to deliver messages, manage children, and survive crashes.

For teams, the payoff is consistency.
Every agent looks the same, every effect is explicit, and specs plus automated checks record what "correct" means.

If you remember only three things, remember these.
Agents decide but do not act directly. The runtime delivers every requested effect.
And state, not process liveness, tells you when work is done.

Start small with one agent and one or two actions.
Test the decision function first, then add signals, children, schedules, and pods only as the workflow grows.

## Jargon decoder
| Term | What it means in plain language |
| --- | --- |
| Agent | A small worker with its own memory that looks at a task and returns an updated self plus requests. |
| Action | One reusable job an agent can do, such as increment a counter or notify a parent. |
| Signal | A standard event message, like "order paid," routed to the agent that should handle it. |
| Directive | A written request for an outside effect, like "send this message" or "start a child," carried out by the runtime. |
| AgentServer | The supervised background process that hosts an agent, routes its mail, and executes its directives. |
| Plugin | A snap-on capability, such as memory or identity, with its own isolated corner of the agent's state. |
| Strategy | The flow controller: run steps directly, or follow a state machine with defined transitions. |
| Pod | A named team of agents with a known layout that can be started, watched, and updated together. |
| StateOp | A small internal edit instruction, like set or delete a field, applied while the decision runs. |
| Instance | A named running copy of the framework that owns agents, like one workspace per customer or test. |
