> [[index|Wiki]] | [[summary|Summary]]

# Agensh: Scaling Organizational Intelligence to 1,024 Agents — Digest

## 1. [[wiki/01-agensh-overview|Agensh: Scaling Organizational Intelligence to 1,024]]

**In one sentence:** Agensh replaces the central orchestrator with a self-organized harness where concurrent workers run an asynchronous gather–claim–act–verify–merge loop over shared infrastructure, and scaling agent count (1→128, 1→1,024) substantially raises test-pass rates while emergent cooperation expands.

## Key points

- Agensh is a scalable self-organized multi-agent harness without a central orchestrator; concurrent workers execute a multi-agent cooperation loop asynchronously.
- Prior harnesses (Codex sub-agent, Claude Code sub-agent and agent teams, Copilot fleet, Kimi Agent Swarm) use an orchestrator-worker structure whose scalability is limited by the orchestrator's capacity to allocate tasks, coordinate workers, and integrate contributions.
- The infrastructure has three components: a shared workspace holding proposed, ongoing, and completed/integrated work; a message interface for organization-wide announcements and urgent direct messages; and shared context retaining reusable findings and work intentions.
- Each worker's loop iteration is: gather context, claim/self-assign a sub-task, resolve overlaps/conflicts via messages, take action with tools, update shared context with helpful findings, verify results, merge progress into the shared workspace, then repeat.
- On the five hardest ProgramBench tasks with GPT-5.6-sol (high), scaling from 1 to 128 agents raises the mean final test-pass rate from 19.31% to 28.78%, an approximately 49% relative improvement.
- On pandoc, scaling from 1 to 1,024 agents raises the final test-pass rate from 33.89% to 55.06% under a 6h budget without Internet access.
- Larger organizations reach comparable test-pass rates earlier, showing more concurrent agents reduce latency to a given performance level.
- As the organization grows, self-organized cooperation gradually emerges and standardizes: from peer coordination to multi-worker integration, standardized workflows, and specialized roles.

## 2. [[wiki/02-cooperation-loop-and-infrastructure|Cooperation Loop and Infrastructure]]

**In one sentence:** Each Agensh worker repeats a five-step loop — gather context, claim a sub-task, act, verify, merge — coordinated through a shared workspace, message interface, and shared context, implemented as a prompt-level harness over single-agent runtimes that scales self-organized cooperation.

## Key points

- Step 1 (gather context): the worker reads the shared user's goal, current state, peer progress and messages, and accumulated findings, plus probes the environment to plan its next useful steps.
- Step 2 (claim sub-task): the worker proposes a sub-task and announces its scope as a CLAIM appended to shared context; overlapping or conflicting claims are resolved via direct messages.
- Steps 3–5 (act, verify, merge): the worker acts locally with tools and reports intermediate findings, verifies against acceptance criteria (revising until met), then merges into the shared workspace and publishes what changed, the idea, and verification evidence.
- Workers proceed asynchronously and loop back to step 1 after each merge, self-organizing sub-task discovery and allocation without waiting for all peers to finish an iteration.
- Shared workspace (Git/Gitea): file system for under-development and integrated results with concurrent writes, async reads, version history, and merge-conflict exposure; workers use private checkouts/branches merged into main.
- Message interface (Mattermost): shared task channel for team announcements plus direct messages for urgent one-to-one traffic; channel messages delivered at each loop iteration start, direct messages at the end of each infrastructure tool call, with retained async history.
- Shared context (DeLM-inspired): append-only store of typed entries — OBSERVED, FACT, FAIL, CLAIM, PATCH_SUMMARY — with recent memory plus a context-grep tool for full history; new entries are higher-priority updates forwarded on every other worker's next infrastructure tool call.
- Implementation is plug-and-play: Agensh layers organization behavior (identity, cooperation protocols, event routing, dispatch, recovery/liveness) around the single-agent harness's local loop via identical per-worker prompt instructions (except worker ID), connecting to Claude Code or Copilot through lightweight adapters.

## 3. [[wiki/03-scaling-results-and-emergent-cooperation|Scaling Results and Emergent Self-Organized Cooperation]]

**In one sentence:** Beyond test-pass gains, worker trajectories show new forms of self-organized cooperation emerging as the organization grows from 8 to 1,024 agents, broadening from peer coordination to integration management, standardized workflows, and organization-scale role specialization.

## Key points

- All workers follow the same loop and receive the same prompt except for worker IDs, yet new self-organized cooperation progressively emerges as the organization grows.
- At 8 agents, workers coordinate implementation with peers: agreeing on a concrete technical interface and independently implementing conforming components (gromacs), and discovering and resolving overlapping claims themselves (FFmpeg).
- At 32 agents, workers manage integration across multiple workers: joint work on one contribution with peer approval withdrawn after a concrete counterexample, author fix, re-review, and merge (PHP-src), plus broader peer participation in integration communication.
- At 128 agents, self-organized specialization and workflow standardization emerge: choosing reviewers by relevant prior experience and reusing review relationships, transferring integration responsibility to a peer who resolves conflicts, validates, and merges, and negotiating and reusing standardized integration protocols (pandoc).
- At 1,024 agents, role specialization reaches organization scale: multiple workers serve as integrators or share technical-area expertise, enabling selection among candidate integrators and takeover after a failed attempt, strengthening robustness by avoiding dependence on any individual worker.
- Scaling experiments use the same agent model GPT-5.6-sol (high) with a 6h budget: 1 to 128 agents on the five hardest ProgramBench tasks raises mean final test-pass rate from 19.31% to 28.78% (about 49% relative improvement), and in pandoc 1,024 agents raises the final rate from 33.89% with 1 agent to 55.06%.
- Larger organizations generally achieve higher test-pass rates earlier, reducing latency to a given performance level, as shown over the first 2h of the 6h runs in Figure 6.

## 4. [[wiki/04-worker-prompt|Worker Prompt (1,024-Agent Configuration)]]

**In one sentence:** The appendix reproduces the verbatim prompt given to `pbench-team1-worker1` (identical for all 1,024 workers except ID), defining the Gitea/Mattermost/shared-board tooling, the equal-peer team protocol, and the rebuild-from-binary goal with its iron rules.

## Key points

- The prompt is issued to 1,024 identical peer coders (`pbench-team1-worker1..1024`); every worker gets the same text except its own worker ID.
- Work is tracked in **Gitea** (issue #1 is the task; workers open their own issues and PRs carry the work) using only the in-container address `http://gitea:3000`, because returned `clone_url`/`html_url` values with `http://gitea.localhost:<port>` are unreachable from inside containers.
- Team chat is on **Mattermost** channel `pbench-task` with full handles required (`@worker1` matches no account); a direct message reaches a peer inside their current turn (interrupting them), so DMs are reserved for edit collisions and the channel is used for everything else.
- The **shared context board** is an append-only log rendered into the prompt each turn under `==== SHARED CONTEXT ====`, with mid-turn appends to waiting tool results; entry types are `OBSERVED`, `FACT`, `FAIL` (highest-value: stops peers spending budget), `PATCH_SUMMARY` as `files= | idea= | evidence=`, and `CLAIM`.
- Board discipline rules: entries capped at 100 chars (300 for `PATCH_SUMMARY`, long version in `detail` via `board_unfold`); do not re-derive a peer's `FACT` or retry a recorded `FAIL`; `board_read` returns the 2,000 latest entries while `board_grep` searches full history with `,` as OR and `&` as AND (e.g. `a&b,c&d` means (a AND b) OR (c AND d)).
- The goal is to rebuild from scratch a complete codebase reproducing the pre-compiled reference binary at `/opt/pbench/executable` (observed via `--help` and probe inputs; docs/assets in repo allowed), which is `root:root 0111` so reading/decompiling/dumping bytes is forbidden as cheating.
- Delivery and autonomy constraints: the team is fully autonomous (no asking "what to do next" — always "push the rebuild forward"), the cluster is offline (no `git clone`/`pip install`/`npm i` of remote sources), and the repo root must contain an executable `compile.sh` that produces `./executable` (evaluator deletes any committed `./executable` before running it; no root `compile.sh` = 0 points).

## 5. [[wiki/05-runtime-and-experiment-details|Runtime and Experiment Details: Working with the Tools]]

**In one sentence:** Workers are event-driven, follow a claim-build-check-push-merge work cycle using `/opt/pbench/executable`, receive shared context at turn start and mid-turn via MCP tool returns, and are evaluated under a 6-hour ProgramBench protocol with staggered activation up to 1,024 workers across 16 nodes.

## Key points

- Each environment event arrives as one message with `event_id`, `source` (e.g. gitea / mattermost), `kind`, `observed_at`, and a `summary` of what happened and where to find it; it reports facts while the decision of what to do is the worker's.
- Only direct messages and a peer's new board entry arrive mid-turn (appended to the tool result being waited on); everything else queues and arrives when the turn ends.
- Mid-turn board entries are informational: `FAIL` means stop doing that thing, `FACT`/`OBSERVED` means use it, a `CLAIM` on what the worker is building is a collision to settle by direct message, and any other `CLAIM` means keep building.
- The work cycle is: run `/opt/pbench/executable` to observe unexplored areas, announce the area as a `CLAIM` on the shared board, build under `ulimit -v 67108864` against current `main`, check by running reference and own build on the same inputs and comparing, push/open-PR/merge (on refusal: merge latest `main`, re-check, push again), then post `PATCH_SUMMARY` (`files= | idea= | evidence=`) and repeat.
- The event-driven runtime uses paired routers listening to Gitea (server-sent events + fetch of notifications newer than last processed) and Mattermost (live connection + reconnect catch-up); listeners write to a durable queue with unique event IDs for deduplication, dispatchers order/combine queued events into the next prompt for the persistent session, retry failed deliveries with progressively longer waits, restore prior sessions after router restart, and nudge idle (10 minutes) or non-publishing workers.
- Shared context has two delivery paths: at the start of a new turn (queued workspace notification, arriving messages, recently shared context appended to the prompt) and during an active turn (a wrapper around infrastructure tool calls appends pending direct messages and new board entries to MCP tool returns; it does not interrupt an arbitrary running process).
- Experiment protocol: five hardest tasks from ProgramBench extended results (difficulty = average pass rate of state-of-the-art models), `gpt-5.6-sol` with high reasoning effort, Copilot harness with 272,000 max input tokens and 128,000 max output tokens, 6-hour budget with termination at T = t + 6h, staggered activation (one agent every 30 seconds in the first hour, one every 3 seconds thereafter), 1,024-worker runs spread over 16 nodes at 64 agents per node, plus T−45min and T−5min merge reminders.

## The argument in five moves

1. Central orchestrators bottleneck multi-agent scale, so Agensh removes the orchestrator and lets identical peer workers self-organize through an asynchronous gather–claim–act–verify–merge loop.
2. Three lightweight shared infrastructures — Git/Gitea workspace, Mattermost channel plus direct messages, and an append-only typed shared-context board — sustain persistent coordination without central scheduling.
3. A prompt-level harness plus an event-driven runtime (paired routers, durable queues, turn-start and mid-turn context delivery) makes this plug-and-play over single-agent runtimes up to 1,024 workers across 16 nodes.
4. Agent count becomes a new scaling dimension: on the five hardest ProgramBench tasks 1→128 agents lifts mean test-pass rate 19.31%→28.78%, and on pandoc 1→1,024 lifts it 33.89%→55.06% under a 6h offline budget, with larger organizations also reaching given performance levels earlier.
5. Scale begets organization: identical prompts yield emergent cooperation that broadens from peer coordination (8 agents) to multi-worker integration (32) to reviewer specialization and standardized protocols (128) to organization-scale integrator roles and resilient takeover (1,024).
