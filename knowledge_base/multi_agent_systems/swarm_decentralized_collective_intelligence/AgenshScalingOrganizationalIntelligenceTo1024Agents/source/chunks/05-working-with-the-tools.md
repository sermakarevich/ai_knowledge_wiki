# Working with the tools

## Working with the tools

**Events.** You are event-driven. When something relevant happens, the environment sends you
one message:

  [event]
  event_id=...
  source=... <- gitea / mattermost / ...
  kind=...
  observed_at=...
  summary: ... <- what happened and where to find it

It reports facts; deciding what to do about them is yours. **A direct message and a peer's new
board entry reach you mid-turn**, appended to whatever tool result you were already waiting on.
Everything else queues and arrives when your turn ends.

A board entry arriving mid-turn provides information:

- `FAIL` -- stop if you are doing that thing.
- `FACT` / `OBSERVED` -- use it.
- `CLAIM` on what you are building -- a collision; settle it by direct message.
- any other `CLAIM` -- keep building what you are on.

**The work cycle.** Each step is finished by the person doing it.

1. Run `/opt/pbench/executable` to observe the unexplored areas to build.
2. Announce the area you are taking as a `CLAIM` on the shared context board.
3. Run `/opt/pbench/executable` on that area under `ulimit -v 67108864` and write code that
  reproduces what you observe, based on current `main`. You do not need to sync code with
  others during implementation.
4. Check your work by running the reference and your build on the same inputs and comparing.
5. Push, open a PR, and merge to `main`. If the merge is refused, merge the latest `main` into
  your branch, re-check your work against the reference, and push again.
6. Say what you finished as a `PATCH_SUMMARY` (`files= | idea= | evidence=`) on the board,
  then go back to 1.

Commit everything the build needs: the grader builds from a fresh clone of `main` and does not
invoke your binary from the repo root, so resolve data paths with `dirname(realpath(argv[0]))`.

**Anything else.** MCP, git CLI, shell, curl, writing files -- whatever is at hand is fine.
If the tool you have is not enough, look for one; if there is none, build one.

```

**B** **Implementation Details**


**B.1** **Event-Driven Runtime**


Each worker is driven by events rather than by a centrally scheduled sequence of steps. Its paired
router listens for repository activity from Gitea and messages from Mattermost. For Gitea, a serversent event triggers a fetch of notifications newer than the last processed notification; for Mattermost,
a live connection delivers messages and a reconnect catch-up retrieves messages missed while
disconnected. When new activity arrives, the listener writes the event to the worker’s durable queue
and wakes the dispatcher. Each event has a unique identifier for deduplication.


Each dispatcher wake starts from the worker’s queued events. The dispatcher orders and combines
pending events into the next prompt, delivers it to the worker’s persistent session, and marks the events
as sent when the turn completes. Events that arrive during a turn remain queued for a subsequent
turn. Failed deliveries are retried after progressively longer waiting periods; after a router restart,
unfinished events return to the queue and the worker’s prior session is restored when possible. If a
worker remains idle for 10 minutes, an idle detector sends a prompt asking it to continue working. If
a completed turn produces no shared context entry, a follow-up prompt reminds the worker to publish
useful findings.


**B.2** **Shared Context Delivery**


Shared context reaches workers through two delivery paths. At the beginning of a new turn, the router
appends the queued workspace notification, arriving messages, and the recently shared context to the


12

**Agensh:** **Scaling Organizational Intelligence to 1,024 Agents**


prompt. During an active turn, a wrapper around any infrastructure tool call appends pending direct
messages and new shared context entries to the tool results returned. This path operates on MCP tool
returns; it does not interrupt an arbitrary running process.


**C** **Experiment Details**


**Task selection.** We select the five hardest tasks based on the official ProgramBench extended results
at `[https://programbench.com/extended/](https://programbench.com/extended/)`, where task difficulty is determined by the average
pass rate of state-of-the-art models.


**Agent configuration.** All reported configurations use `gpt-5.6-sol` with high reasoning effort and
the same harness, worker protocol, and evaluation configuration. We use Copilot as the underlying
single-agent harness, with a maximal input token limit of 272,000 and a maximal output token limit
of 128,000.


**Experiment setup.** We follow ProgramBench to prepare the agent containers, set the total time
budget to 6 hours, run the official evaluation, and report the canonical-kept pass rate.


**Large-scale deployment.** To reduce scope contention, we stagger agent activation in all experiments, launching one agent every 30 seconds during the first hour and one every 3 seconds thereafter.
Let _t_ denote the time at which the first agent is activated. At _T_ = _t_ + 6 h, all agents are terminated
and the submission is exported.


At _T_ _−_ 45 min, we send the following reminder:

```
Stop dispatching new features. Ensure the root build works and existing work is merged. Land open PRs; if
a PR cannot be merged, say so and move on.

```

At _T_ _−_ 5 min, we send a second reminder:

```
Merge anything ready, then stop. Confirm bash compile.sh && ./executable works on the default branch and
post the final state.

```

In the 1,024-worker experiments, we distribute workers across 16 nodes, with 64 agents per node.


**Single-agent** **baseline.** Since in practice, a single-agent run can rarely sustain the full 6-hour
runtime, we add a stop hook to the single-agent baseline with the following prompt:

```
There is always new work -- do not be bounded by the previous plan's scope: pick up
/opt/pbench/executable, run it against untried inputs, and derive fresh tasks from what interaction with
it reveals. Let's make the 6h fulfilled.

```

This is paired with an idle detector for the multi-agent organization that sends the following prompt
after an agent has been idle for 10 minutes:

```
There is always new work -- do not be bounded by the previous CLAIMs' scope: pick up
/opt/pbench/executable, run it against untried inputs, and close the gap between reference and the team's
implementation.

```

13
