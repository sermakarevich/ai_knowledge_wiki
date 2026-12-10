> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Runtime and Experiment Details: Working with the Tools

**In one sentence:** Workers are event-driven, follow a claim-build-check-push-merge work cycle using `/opt/pbench/executable`, receive shared context at turn start and mid-turn via MCP tool returns, and are evaluated under a 6-hour ProgramBench protocol with staggered activation up to 1,024 workers across 16 nodes.

## Key points

- Each environment event arrives as one message with `event_id`, `source` (e.g. gitea / mattermost), `kind`, `observed_at`, and a `summary` of what happened and where to find it; it reports facts while the decision of what to do is the worker's.
- Only direct messages and a peer's new board entry arrive mid-turn (appended to the tool result being waited on); everything else queues and arrives when the turn ends.
- Mid-turn board entries are informational: `FAIL` means stop doing that thing, `FACT`/`OBSERVED` means use it, a `CLAIM` on what the worker is building is a collision to settle by direct message, and any other `CLAIM` means keep building.
- The work cycle is: run `/opt/pbench/executable` to observe unexplored areas, announce the area as a `CLAIM` on the shared board, build under `ulimit -v 67108864` against current `main`, check by running reference and own build on the same inputs and comparing, push/open-PR/merge (on refusal: merge latest `main`, re-check, push again), then post `PATCH_SUMMARY` (`files= | idea= | evidence=`) and repeat.
- The event-driven runtime uses paired routers listening to Gitea (server-sent events + fetch of notifications newer than last processed) and Mattermost (live connection + reconnect catch-up); listeners write to a durable queue with unique event IDs for deduplication, dispatchers order/combine queued events into the next prompt for the persistent session, retry failed deliveries with progressively longer waits, restore prior sessions after router restart, and nudge idle (10 minutes) or non-publishing workers.
- Shared context has two delivery paths: at the start of a new turn (queued workspace notification, arriving messages, recently shared context appended to the prompt) and during an active turn (a wrapper around infrastructure tool calls appends pending direct messages and new board entries to MCP tool returns; it does not interrupt an arbitrary running process).
- Experiment protocol: five hardest tasks from ProgramBench extended results (difficulty = average pass rate of state-of-the-art models), `gpt-5.6-sol` with high reasoning effort, Copilot harness with 272,000 max input tokens and 128,000 max output tokens, 6-hour budget with termination at T = t + 6h, staggered activation (one agent every 30 seconds in the first hour, one every 3 seconds thereafter), 1,024-worker runs spread over 16 nodes at 64 agents per node, plus T−45min and T−5min merge reminders.

---

## Working with the tools

**Covers:** chunk section "Working with the tools" (Events; work cycle; anything else)

Events are single messages of the form:

```text
[event]
event_id=...
source=...      <- gitea / mattermost / ...
kind=...
observed_at=...
summary: ...    <- what happened and where to find it
```

> "It reports facts; deciding what to do about them is yours. **A direct message and a peer's new board entry reach you mid-turn**, appended to whatever tool result you were already waiting on. Everything else queues and arrives when your turn ends."

Mid-turn board entries:

| Entry | Meaning |
|---|---|
| `FAIL` | stop if you are doing that thing |
| `FACT` / `OBSERVED` | use it |
| `CLAIM` on what you are building | a collision; settle it by direct message |
| any other `CLAIM` | keep building what you are on |

The work cycle ("Each step is finished by the person doing it"):

1. Run `/opt/pbench/executable` to observe the unexplored areas to build.
2. Announce the area you are taking as a `CLAIM` on the shared context board.
3. Run `/opt/pbench/executable` on that area under `ulimit -v 67108864` and write code that reproduces what you observe, based on current `main`; no need to sync code with others during implementation.
4. Check by running the reference and your build on the same inputs and comparing.
5. Push, open a PR, and merge to `main`; if refused, merge the latest `main` into your branch, re-check against the reference, and push again.
6. Post `PATCH_SUMMARY` (`files= | idea= | evidence=`) on the board, then go back to 1.

Build/commit rule: "Commit everything the build needs: the grader builds from a fresh clone of `main` and does not invoke your binary from the repo root, so resolve data paths with `dirname(realpath(argv[0]))`."

Tooling rule: "MCP, git CLI, shell, curl, writing files -- whatever is at hand is fine. If the tool you have is not enough, look for one; if there is none, build one."

## B.1 Event-Driven Runtime

**Covers:** Appendix B.1

Each worker is driven by events rather than a centrally scheduled sequence. Its paired router listens for repository activity from Gitea and messages from Mattermost:

- Gitea: a server-sent event triggers a fetch of notifications newer than the last processed notification.
- Mattermost: a live connection delivers messages and a reconnect catch-up retrieves messages missed while disconnected.

When new activity arrives, the listener writes the event to the worker's durable queue and wakes the dispatcher; each event has a unique identifier for deduplication. Each dispatcher wake starts from the worker's queued events, orders and combines pending events into the next prompt, delivers it to the worker's persistent session, and marks events as sent when the turn completes. Events arriving during a turn remain queued for a subsequent turn. Failed deliveries are retried after progressively longer waiting periods; after a router restart, unfinished events return to the queue and the prior session is restored when possible.

Idle/no-output prompts:

- Idle detector: if a worker is idle for 10 minutes, a prompt asks it to continue working.
- If a completed turn produces no shared context entry, a follow-up prompt reminds the worker to publish useful findings.

## B.2 Shared Context Delivery

**Covers:** Appendix B.2

| Path | Mechanism |
|---|---|
| Turn start | Router appends the queued workspace notification, arriving messages, and the recently shared context to the prompt |
| Mid-turn | A wrapper around any infrastructure tool call appends pending direct messages and new shared context entries to the tool results returned |

Constraint: "This path operates on MCP tool returns; it does not interrupt an arbitrary running process."

## C Experiment Details

**Covers:** Appendix C (task selection; agent configuration; setup; large-scale deployment; single-agent baseline)

- Task selection: "the five hardest tasks based on the official ProgramBench extended results at https://programbench.com/extended/, where task difficulty is determined by the average pass rate of state-of-the-art models."
- Agent configuration: all reported configurations use `gpt-5.6-sol` with high reasoning effort and the same harness, worker protocol, and evaluation configuration; Copilot as the underlying single-agent harness, with maximal input token limit 272,000 and maximal output token limit 128,000.
- Experiment setup: follow ProgramBench to prepare agent containers, total time budget 6 hours, run the official evaluation, report the canonical-kept pass rate.
- Large-scale deployment: stagger activation — "launching one agent every 30 seconds during the first hour and one every 3 seconds thereafter"; with t = first-agent activation time, "At T = t + 6 h, all agents are terminated and the submission is exported"; 1,024-worker experiments distribute workers across 16 nodes, 64 agents per node.

Reminders (verbatim):

- T − 45 min: "Stop dispatching new features. Ensure the root build works and existing work is merged. Land open PRs; if a PR cannot be merged, say so and move on."
- T − 5 min: "Merge anything ready, then stop. Confirm bash compile.sh && ./executable works on the default branch and post the final state."

Baselines and idle prompts (verbatim):

- Single-agent baseline: "in practice, a single-agent run can rarely sustain the full 6-hour runtime", so a stop hook sends: "There is always new work -- do not be bounded by the previous plan's scope: pick up /opt/pbench/executable, run it against untried inputs, and derive fresh tasks from what interaction with it reveals. Let's make the 6h fulfilled."
- Multi-agent idle detector (after 10 minutes idle): "There is always new work -- do not be bounded by the previous CLAIMs' scope: pick up /opt/pbench/executable, run it against untried inputs, and close the gap between reference and the team's implementation."
