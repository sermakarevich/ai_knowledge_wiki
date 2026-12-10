# LangSmith Managed Agents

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
