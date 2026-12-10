> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# LangSmith Managed Agents
**In one sentence:** LangSmith Managed Agents tightly bundles the Deep Agents harness and the Agent Server runtime into one product with pre-wired channels, connections, schedules, managed memory, and sandboxes so persistent agents are available, durable, steerable, and observable.
## Key points
- Managed Agents combines the Deep Agents harness (context management) and the Agent Server runtime (availability, durability, steerability) with persistent-agent building blocks out of the box, including schedules, memory, and access to where people work.
- Everything lives in one project folder with plain-Markdown `instructions.md` and a `skills/` folder next to Python or TypeScript code for custom tools, subagents, and logic, with Managed Agents handling wiring and boilerplate.
- Channels remove messaging glue code: prebuilt (e.g., Slack) or custom webhook channels auto-start/continue the right thread, route replies back, steer the active run at its next model call on a same-person follow-up, and queue teammates' messages for their turn.
- Connections keep credentials in LangSmith with two modes — agent-owned (one shared key/service account) and user-owned (uses whoever triggered the run, so Alice sees only Alice's docs) — and for OAuth automatically pause the run, send an authorization link (built in for Slack and LangSmith Studio), and resume after approval.
- Scheduling covers both fixed recurring schedules declared in the project folder (e.g., weekday morning digest, nightly cleanup, provisioned on deploy) and agent self-scheduling via `runtime.schedules` wrapped in tools; schedules created from a Slack thread inherit channel and caller identity and post back into the same conversation.
- Managed memory is opt-in, Context Hub-backed, with two independent layers — agent memory (team-wide conventions) and user memory (per-user preferences) — plus version-controlled, environment-aware instructions/skills management and nightly "dreaming" over recent traces to update memory.
- Sandboxes split the "brain" (agent loop) from the "hands" (code/browser execution): isolated cloud computers that sleep when idle, boot from snapshots built from a `sandbox/` folder setup script on deploy, give each thread its own sandbox, and use an auth proxy to inject credentials onto outbound requests so agent-written code cannot read or leak API keys.
---
## Managed Agents overview
**Covers:** LangSmith Managed Agents offering — harness + runtime bundle, project layout, hospital/operating-room analogy

Deep Agents and Agent Server provide a harness that manages context and the runtime that keeps the agent available, durable, and steerable, with schedules, memory, and a way into the places people work.

LangSmith Managed Agents tightly bundles the Deep Agents harness and the Agent Server runtime into one product, along with the higher-level building blocks persistent agents need out of the box.

> In the hospital analogy, Managed Agents is the hospital itself. Along with the doctor and the hospital's operations, it supplies the equipment and facilities, like an operating room: a safe, isolated space for tests and high-risk procedures. For an agent, that's its environment: the sandboxes, connections, and filesystems it works with.

Project layout claim:

- One clean project folder; Managed Agents handles wiring and boilerplate.
- Instructions and skills stay in plain Markdown (`instructions.md` and a `skills/` folder) so anyone who knows the workflow can iterate alongside engineers.
- Python or TypeScript code sits alongside for custom tools, subagents, and logic.

Combining harness and infrastructure in one product unlocks capabilities that require both layers together (channels, connections, schedules, memory, sandboxes below).

## Channels
**Covers:** Channels — living where the team works

A persistent agent needs to live where the team already works. Wiring an agent into a messaging app normally means writing glue code for:

- verifying incoming webhooks
- mapping each conversation to the right agent thread
- identifying who sent each message
- routing replies back to the right place

A channel handles all of that, either through a prebuilt integration like Slack or a custom channel for any service that sends webhooks:

- Messages automatically start or continue the right thread.
- Replies go back to the same conversation.
- If the same person sends a follow-up while the agent is still working, it steers the active run at its next model call.
- Messages from teammates wait their turn.

## Connections
**Covers:** Connections — acting on each person's behalf

Problem stated in chunk: when a whole team shares one persistent agent, giving every user the same API key breaks down — either everyone sees each other's private data, or you must build an OAuth backend (callback routes, token storage, refresh logic, sign-in screens).

A connection links the agent to external services like GitHub, Notion, or remote MCP servers while keeping credentials in LangSmith instead of the codebase:

| Mode | Meaning in chunk |
|---|---|
| Agent-owned | One shared key or service account for team-wide tools |
| User-owned | Automatically uses the credentials of whoever triggered the run, so "Alice only sees Alice's docs and Bob only sees Bob's" |

OAuth behavior:

- Managed Agents runs the whole sign-in round-trip automatically.
- If a teammate has not connected their account yet, the run pauses, sends them an authorization link (built in for Slack and LangSmith Studio), and picks right back up once they approve.

## Schedules and self-scheduling tools
**Covers:** Schedules — fixed routines plus agent-created follow-ups

An always-on agent needs both predictable routines and the ability to follow up on its own work:

- Fixed recurring schedules: declared inside the project folder (examples given: weekday morning digest, nightly cleanup) and provisioned automatically on deploy, building on Agent Server's scheduling API.
- Runtime self-scheduling: a runtime scheduling API (`runtime.schedules`) that can be wrapped in tools, letting the agent create its own one-time or recurring schedules mid-conversation for reminders or progress check-ins.

Identity/channel linkage:

> Because Managed Agents connects schedules with channels and caller identity, a schedule created from a Slack thread automatically inherits both, running in that person's context and posting its follow-up right back into the same conversation when it fires.

## Managed memory
**Covers:** Managed memory — agent vs. user layers, Context Hub, dreaming

Because the runtime knows who is calling on every run, Managed Agents lets you opt into durable, Context Hub-backed memory across two independent layers:

- Agent memory for team-wide conventions everyone benefits from.
- User memory scoped to each user so personal preferences never bleed across teammates.

Additional claims:

- LangSmith Context Hub provides version-controlled, environment-aware management of the instructions and skills agents use in production.
- Pair user memory with a nightly schedule and the agent can run "dreaming" over each person's recent traces to learn from previous interactions.

## Sandboxes
**Covers:** Sandboxes — isolated cloud computers for agent-written code

Premise:

- A harness running on a laptop already has a computer to write code, install packages, and run scripts.
- An always-on agent cannot rely on anyone's local machine: it wakes at 3 a.m. on a schedule, serves teammates across Slack, and keeps working after laptops are closed.
- Persistent agents run in the cloud, so they need a sandbox: a remote, isolated computer where the agent can safely run code or drive a browser without putting production systems at risk.

Brain/hands separation:

- Modern agent platforms keep the agent loop separate from the sandbox where agent-written code runs, described as Anthropic's splitting the "brain" from the "hands".
- Named followers of this boundary: Ramp's Laminar, OpenAI's persistent agents, and Deep Agents.
- Stated benefits of separation: a sandbox crash never wipes durable state; untrusted code stays isolated from the trusted harness; the lightweight agent loop stays compute-efficient because heavy work (running builds, handling large file uploads, driving a browser) runs in the sandbox instead of the main agent process.

LangSmith Sandboxes mechanics:

- Spin up isolated environments on demand and sleep through idle periods so you are not paying for compute while an agent waits between runs.
- Boot quickly from saved snapshots (reusable images with packages and tools already installed).
- An auth proxy injects credentials onto outbound requests from outside the sandbox so agent-written code can never read or leak API keys.
- In Managed Agents, adding a sandbox takes a `sandbox/` folder in the project; each thread gets its own LangSmith Sandbox, cloned from a snapshot built from the setup script on deploy.

## How Managed Agents enables persistent agents
**Covers:** Mapping of Managed Agents features to persistent-agent pillars

The chunk states you can assemble these layers yourself with Deep Agents and Agent Server, but in Managed Agents every pillar comes pre-wired out of the box:

| Pillar | How the chunk says Managed Agents supplies it |
|---|---|
| Goal-oriented | Deep Agents harness plans and delegates multi-day work, plus self-scheduling tools to follow up until done; sandboxes serve as safe environments for complex jobs requiring code execution |
| Always-on | Project-level and agent-created schedules fire durable Agent Server runs without a human prompt, backed by a managed sandbox that sleeps when idle |
| Learns over time | Shared agent memory, private per-user memory, and Markdown skills carry learning across runs; a nightly schedule can run dreaming over recent traces to keep memory up to date |
| Multiplayer and multi-surface | Channels bring the agent into Slack and webhook surfaces with per-person steering; user-owned connections let a team share one agent while respecting each person's permissions |

Closing claims in chunk: "You can start building with Managed Agents, or deploy our Persistent Agent template in a few clicks."

## Observed behavior
**Covers:** Why observation matters; traces and evals as included in this chunk body

Building a persistent agent is only part of the job. Per the chunk, persistent agents can run for hours or days, mostly on schedules and events with nobody watching live, and behavior shifts as memory and skills evolve; without observing production behavior, you cannot tell improvement from quiet regression.

Observation is harder than tracing a single-turn chatbot because:

- A single task can span hundreds of steps across subagents, scheduled wakeups, and multiple users.
- The outcome (merged pull request, customer reply, approved draft) may not arrive until days later.
- Reading traces by hand breaks down; naive input-to-output evals miss the path.
- Stated LangSmith scope: from inspecting one sprawling run to turning millions of traces into validated fixes.

### Traces
**Covers:** Trace record, trajectory view, AI Search

- A trace is a step-by-step record of every model call, tool call, and subagent run, and is the primary record when most runs start from a schedule or webhook with nobody watching.
- LangSmith traces every run across the agent and its subagents, and lets you attach delayed outcomes (user feedback, edited email draft, merged pull request) even days later.
- Trajectory view flattens the nested tree into one readable timeline of messages, tool calls, and subagent handoffs in order; the chunk claims you can scan a 50-step run in seconds, spot the derailing decision, and drill into raw steps only when needed.
- AI Search searches production traces by behavior in plain English (examples: "where did the user get frustrated?", "where did the agent keep retrying the same tool?"), reading traces and surfacing matching runs, including failure modes never tagged ahead of time; contrasted with traditional log filters that look for status codes or keywords like HTTP 500, which miss background failures with clean responses (looping on a broken tool, ignoring a preference, giving up halfway).

### Evals
**Covers:** Offline vs. online evals for persistent agents

- In traditional software, unit tests check fixed input to exact output; for agents, evaluations (evals) test whether behavior was good using code checks, human reviews, or another LLM as judge.
- Persistent agents make evals harder in two stated ways: checking only the final reply misses the path (unnecessary tool calls, risky shortcuts), so the path across intermediate steps and multiple turns must be evaluated; and memory/skill updates mean the same request can behave differently without code changes.
- Teams combine two kinds:
  - Offline evals (before shipping): save production traces, especially failures, as reusable test cases in a dataset; on prompt/skill/code changes, run against that dataset to verify fixes and catch regressions.
  - Online evals (in production): automated evaluators continuously score live traces and multi-turn conversations, with metadata tags to slice quality and cost by user, surface, or environment to catch drift early.

**Covers:** Chunk `04-langsmith-managed-agents.md`: LangSmith Managed Agents (channels, connections, schedules, managed memory, sandboxes, persistent-agent mapping) plus the Observed behavior / Traces / Evals passage included in the chunk body.
