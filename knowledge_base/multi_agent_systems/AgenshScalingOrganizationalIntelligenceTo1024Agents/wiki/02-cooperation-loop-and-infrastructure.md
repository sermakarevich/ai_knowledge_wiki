> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Cooperation Loop and Infrastructure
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
---
## Five-step worker cooperation loop
1. **Gather context.** "The worker reads the shared user's goal, current state, peer progress and messages, and accumulated findings to understand what has been accomplished and what remains. It also interacts with the environment to identify and plan its next useful steps."
2. **Claim sub-task.** "The worker proposes a sub-task to do and announces its scope as a CLAIM appended to the shared context. When two workers' claims overlap or conflict, they are encouraged to resolve the issue through direct messages."
3. **Take action.** "The worker works locally to solve the sub-task it proposed by interacting with the environment through available tools. It also reports intermediate progress through the shared context whenever it establishes findings that may help other workers."
4. **Verify results.** "The worker matches its local progress against the sub-task's acceptance criteria. If it does not satisfy those criteria, the worker revises its approach until the criteria are met."
5. **Merge progress.** "The worker makes its contribution available to peers by merging it into the shared workspace. Then it publishes an update describing what is changed, the underlying idea, and verification evidence so that peers can build on the result. If the merge is blocked by a conflict, the worker incorporates the latest peer progress, resolves the conflict, and merges again."

After step 5, "the worker goes back to step 1 and gathers context for its next sub-task again, based on newly integrated work and the latest peer updates."

## Organization infrastructure (Figure 4)
| Component | Contents / role (per Figure 4) |
|---|---|
| Shared workspace | Finished work; on-going work; proposed work |
| Message interface | Share progress; resolve conflict; avoid duplication |
| Shared context | Observations; claims of work; failed trials |

> "The shared workspace holds the organization's ongoing and integrated work, the message interface carries organization-wide announcements and urgent targeted communication, and shared context retains reusable findings and claims of work. Together, these infrastructure components sustain a persistent, self-organized multi-agent organization."

## Implementation (§2.3)
- Agensh is "an organization harness layered above a single-agent harness rather than a replacement for it": the single-agent harness owns the local loop (conversational state, model invocation, tool execution), while Agensh supplies worker identity, cooperation/event-routing/dispatch protocols, shared-workspace access, messaging, shared context, and recovery/liveness.
- The interface is "intentionally kept minimal and plug-and-play": the cooperation loop is realized "through workflow instructions in each worker's prompt rather than hard-coding the loop into the runtime infrastructure," with the complete prompt in Appendix A, "exactly the same for each worker except for the worker ID."
- Concrete stack: shared workspace with Gitea, message interface with Mattermost; shared context follows DeLM's core idea with adapted tool formats and worker instructions.

## Scaling results quoted in this chunk (§3–3.1)
- ProgramBench setup: 6h budget, no Internet, five hardest tasks (FFmpeg, gromacs, pandoc, PHP-src, ctags), spanning multimedia, molecular simulation, document conversion, language interpretation, code indexing; repos hold thousands of files and hundreds of thousands to millions of lines of code.
- Agent count as scaling dimension (GPT-5.6-sol high, Copilot harness, 6h): mean final test-pass rate 19.31% (1 agent) → 20.68% (8) → 26.52% (32) → 28.78% (128); 1→128 gain is 9.47 pp, ~49% relative improvement.
- Latency effect: on pandoc, 128 agents exceed 30% at the 30-minute checkpoint vs 60 min (32 agents) and 90 min (8 agents); single agent stays below 30% through the first two hours.
- To 1,024 agents on pandoc: 33.89% (1) → 50.94% (128) → 55.06% (1,024); +4.12 pp over 128-agent, +21.17 pp over single-agent.

**Covers:** worker cooperation-loop steps 1–5 through §2.2 (organization infrastructure), §2.3 (implementation), and §3–3.1 scaling results (pp. 3–5 of source)
