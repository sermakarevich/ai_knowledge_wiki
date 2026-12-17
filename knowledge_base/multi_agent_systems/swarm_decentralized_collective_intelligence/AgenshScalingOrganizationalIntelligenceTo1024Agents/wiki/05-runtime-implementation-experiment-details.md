> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Runtime Implementation and Experiment Details
**In one sentence:** Workers operate event-driven through queued Gitea/Mattermost events and two-path shared-context delivery, following a claim-build-check-merge work cycle under a 6-hour ProgramBench experiment setup with staggered activation up to 1,024 agents.
## Key points
- Workers are event-driven: each environment event arrives as one message with `event_id`, `source` (e.g. gitea / mattermost), `kind`, `observed_at`, and a `summary` of what happened and where to find it; only a direct message and a peer's new board entry arrive mid-turn, everything else queues until the turn ends.
- A board entry arriving mid-turn is an information rule: `FAIL` means stop if doing that thing, `FACT` / `OBSERVED` means use it, a `CLAIM` on what you are building means a collision to settle by direct message, and any other `CLAIM` means keep building.
- The work cycle is finished by the person doing it: observe unexplored areas with `/opt/pbench/executable`, announce the taken area as a `CLAIM`, rebuild it under `ulimit -v 67108864` from current `main`, check it by running reference and build on the same inputs and comparing, push/open-PR/merge to `main` (on refusal, merge latest `main` in, re-check, push again), then publish a `PATCH_SUMMARY` (`files= | idea= | evidence=`) and repeat.
- The runtime pairs each worker with a router: Gitea server-sent events trigger a fetch of notifications newer than the last processed one, Mattermost live connections deliver messages with reconnect catch-up, each event has a unique deduplication identifier, and the dispatcher orders/combines queued events into the next prompt for the worker's persistent session.
- Delivery is robust: failed deliveries retry after progressively longer waits, router restarts return unfinished events to the queue with prior-session restore when possible, 10-minute idleness triggers a continue-working prompt, and a turn producing no shared-context entry triggers a publish-findings reminder.
- Shared context reaches workers by two paths: queued workspace notifications, arriving messages, and recent shared context are appended at the start of a new turn, while pending direct messages and new shared-context entries are appended to infrastructure tool-call results during an active turn via an MCP-tool-return wrapper that does not interrupt arbitrary running processes.
- Experiments use the five hardest tasks from official ProgramBench extended results (difficulty by average pass rate of state-of-the-art models), all with `gpt-5.6-sol` at high reasoning effort, Copilot harness with 272,000 max input and 128,000 max output tokens, 6-hour budget, and canonical-kept pass rate.
- Large-scale runs stagger activation (one agent every 30 seconds in the first hour, one every 3 seconds thereafter), terminate all agents at _T_ = _t_ + 6 h, distribute 1,024 workers as 64 agents per node across 16 nodes, and use T−45 min / T−5 min merge reminders plus anti-idle prompts for single- and multi-agent runs.
---
## Working with the tools: events
**Covers:** Working with the tools — Events

> "It reports facts; deciding what to do about them is yours."

- Event format is one message:

```
[event]
event_id=...
source=... <- gitea / mattermost / ...
kind=...
observed_at=...
summary: ... <- what happened and where to find it
```

- Delivery timing: "A direct message and a peer's new board entry reach you mid-turn", appended to whatever tool result you were already waiting on; everything else queues and arrives when the turn ends.
- Mid-turn board-entry rule:
  - `FAIL` — stop if you are doing that thing.
  - `FACT` / `OBSERVED` — use it.
  - `CLAIM` on what you are building — a collision; settle it by direct message.
  - any other `CLAIM` — keep building what you are on.

## Working with the tools: work cycle
**Covers:** Working with the tools — The work cycle

> "Each step is finished by the person doing it."

1. Run `/opt/pbench/executable` to observe the unexplored areas to build.
2. Announce the area you are taking as a `CLAIM` on the shared context board.
3. Run `/opt/pbench/executable` on that area under `ulimit -v 67108864` and write code that reproduces what you observe, based on current `main`. You do not need to sync code with others during implementation.
4. Check your work by running the reference and your build on the same inputs and comparing.
5. Push, open a PR, and merge to `main`. If the merge is refused, merge the latest `main` into your branch, re-check your work against the reference, and push again.
6. Say what you finished as a `PATCH_SUMMARY` (`files= | idea= | evidence=`) on the board, then go back to 1.

- Build requirement: "Commit everything the build needs: the grader builds from a fresh clone of `main` and does not invoke your binary from the repo root, so resolve data paths with `dirname(realpath(argv[0]))`."

## Working with the tools: anything else
**Covers:** Working with the tools — Anything else

> "MCP, git CLI, shell, curl, writing files -- whatever is at hand is fine."

- "If the tool you have is not enough, look for one; if there is none, build one."

## Event-driven runtime
**Covers:** Appendix B.1 — Event-Driven Runtime

> "Each worker is driven by events rather than by a centrally scheduled sequence of steps."

- Its paired router listens for repository activity from Gitea and messages from Mattermost.
- For Gitea, a server-sent event triggers a fetch of notifications newer than the last processed notification; for Mattermost, a live connection delivers messages and a reconnect catch-up retrieves messages missed while disconnected.
- When new activity arrives, the listener writes the event to the worker's durable queue and wakes the dispatcher.
- Each event has a unique identifier for deduplication.
- Each dispatcher wake starts from the worker's queued events; the dispatcher orders and combines pending events into the next prompt, delivers it to the worker's persistent session, and marks the events as sent when the turn completes.
- Events that arrive during a turn remain queued for a subsequent turn.
- Failed deliveries are retried after progressively longer waiting periods; after a router restart, unfinished events return to the queue and the worker's prior session is restored when possible.
- If a worker remains idle for 10 minutes, an idle detector sends a prompt asking it to continue working.
- If a completed turn produces no shared context entry, a follow-up prompt reminds the worker to publish useful findings.

## Shared context delivery
**Covers:** Appendix B.2 — Shared Context Delivery

> "Shared context reaches workers through two delivery paths."

- At the beginning of a new turn, the router appends the queued workspace notification, arriving messages, and the recently shared context to the prompt.
- During an active turn, a wrapper around any infrastructure tool call appends pending direct messages and new shared context entries to the tool results returned.
- "This path operates on MCP tool returns; it does not interrupt an arbitrary running process."

## Experiment details
**Covers:** Appendix C — Experiment Details

> "We select the five hardest tasks based on the official ProgramBench extended results at https://programbench.com/extended/, where task difficulty is determined by the average pass rate of state-of-the-art models."

| Setting | Value |
|---|---|
| Agent model | `gpt-5.6-sol` with high reasoning effort |
| Harness / protocol / evaluation | Same harness, worker protocol, and evaluation configuration for all reported configurations |
| Underlying single-agent harness | Copilot |
| Max input tokens | 272,000 |
| Max output tokens | 128,000 |
| Total time budget | 6 hours |
| Evaluation | Follow ProgramBench to prepare agent containers, run the official evaluation, and report the canonical-kept pass rate |

- Large-scale deployment staggering: "we stagger agent activation in all experiments, launching one agent every 30 seconds during the first hour and one every 3 seconds thereafter."
- Let _t_ denote the time at which the first agent is activated; at _T_ = _t_ + 6 h, all agents are terminated and the submission is exported.
- At _T_ − 45 min reminder:

```
Stop dispatching new features. Ensure the root build works and existing work is merged. Land open PRs; if a PR cannot be merged, say so and move on.
```

- At _T_ − 5 min reminder:

```
Merge anything ready, then stop. Confirm bash compile.sh && ./executable works on the default branch and post the final state.
```

- 1,024-worker layout: workers distributed across 16 nodes, with 64 agents per node.
- Single-agent baseline stop hook (because "in practice, a single-agent run can rarely sustain the full 6-hour runtime"):

```
There is always new work -- do not be bounded by the previous plan's scope: pick up /opt/pbench/executable, run it against untried inputs, and derive fresh tasks from what interaction with it reveals. Let's make the 6h fulfilled.
```

- Paired multi-agent idle-detector prompt after 10 minutes idle:

```
There is always new work -- do not be bounded by the previous CLAIMs' scope: pick up /opt/pbench/executable, run it against untried inputs, and close the gap between reference and the team's implementation.
```
