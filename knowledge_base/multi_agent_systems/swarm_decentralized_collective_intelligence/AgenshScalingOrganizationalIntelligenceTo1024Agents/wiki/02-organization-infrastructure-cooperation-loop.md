> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Organization Infrastructure and Cooperation Loop
**In one sentence:** Agensh connects workers' local activity to shared organizational state through a prioritized message interface and typed shared context on top of a single-agent harness, and scaling that organization from 1 to 1,024 agents improves ProgramBench software-reproduction quality and speed with progressively richer self-organized cooperation.
## Key points
- The message interface uses a shared task channel for team announcements plus direct messages for urgent one-to-one messages, with channel messages delivered at the start of each loop iteration and direct messages delivered at the end of each infrastructure tool call.
- Messages are delivered asynchronously with retained conversation history so workers can resolve overlapping claims, negotiate dependencies, and request assistance while peers keep working.
- Shared context stores concise typed entries — `OBSERVED`, `FACT`, `FAIL`, `CLAIM`, and `PATCH_SUMMARY` — in an append-only database with recent memory plus a context grep tool for searching full recorded history.
- New shared-context entries are higher-priority updates forwarded when every other worker's next infrastructure tool call returns, making peer findings visible across the organization.
- Agensh is an organization harness layered above a single-agent harness, with the cooperation loop realized through identical workflow instructions/prompts except for worker ID, connected via lightweight harness-specific adapters (e.g., Claude Code and Copilot).
- On the five hardest ProgramBench tasks under 6h budget, mean final test-pass rate rises from 19.31% (1 agent) to 20.68% (8 agents), 26.52% (32 agents), and 28.78% (128 agents) — a 9.47-point (~49% relative) gain.
- On `pandoc`, scaling extends to 1,024 agents: final test-pass rate rises from 33.89% (1 agent) to 50.94% (128 agents) to 55.06% (1,024 agents), a 4.12-point gain over 128 agents and 21.17-point gain over 1 agent.
- Larger organizations also reach fixed score thresholds earlier — e.g., on `pandoc`, 128 agents exceed 30% at the 30-minute checkpoint versus 60 minutes for 32 agents and 90 minutes for 8 agents — while cooperation progresses from interface coordination (8 agents) to integration management (32), specialization/standardized workflows (128), and organization-scale role specialization (1,024).
---
## Message interface
**Covers:** Section 2 — Message interface

> "The message interface is intended to let workers coordinate their ongoing work through communication, address ownership overlaps, and resolve dependency conflicts."

- Shared task channel carries team announcements; direct messages support urgent one-to-one messages.
- Delivery priority: lower-priority shared-task-channel messages are delivered at the beginning of each loop iteration, while higher-priority direct messages are delivered at the end of each infrastructure tool call.
- Retains conversation history and delivers messages asynchronously.
- Stated functions: workers resolve overlapping claims, negotiate dependencies, and request assistance in a timely manner while peers continue to work.

## Shared context
**Covers:** Section 2 — Shared context

> "The shared context is intended to retain findings that workers can reuse and claims of work across the organization. The idea is adopted from DeLM [14]."

- Workers publish concise, typed entries: `OBSERVED` behavior, confirmed `FACT`s, unsuccessful approaches as `FAIL`, active `CLAIM`s, and `PATCH_SUMMARY` entries describing completed changes.
- Service retains an append-only database with recent memory.
- A context grep tool lets workers search the full recorded history beyond recent memory to support longer task horizons.
- New entries are treated as higher-priority updates forwarded when every other worker's next infrastructure tool call returns.
- Together with messaging, this lets a worker reuse a peer's findings, address sub-task overlapping, and make an integrated contribution within its own cooperation loop.

## Implementation
**Covers:** Section 2.3 — Implementation

> "Agensh is an organization harness layered above a single-agent harness rather than a replacement for it."

- For each worker, the underlying single-agent harness owns the local agentic loop: maintains conversational state, invokes the model, executes tools, and produces the worker's next response.
- Agensh supplies organization-level behavior around that loop, including worker identity and protocols for cooperation, event routing, robust dispatch, shared-workspace access, messaging, shared context, and recovery and liveness mechanisms.
- Interface between the single-agent loop and multi-agent cooperation loop is "intentionally kept minimal and plug-and-play."
- Cooperation loop is realized through workflow instructions in each worker's prompt rather than hard-coding the loop into runtime infrastructure; the complete worker prompt in Appendix A is identical for each worker except worker ID.
- Therefore Agensh can connect to different underlying harnesses, such as Claude Code and Copilot, through lightweight harness-specific adapters without changing the cooperation loop, shared services, or underlying agentic loop.
- Implementation choices stated in chunk: shared workspace with Gitea [15], message interface with Mattermost [16]; shared context follows the core idea of DeLM [14] with adapted tool formats and worker instructions; Appendix B describes delivery of repository events, messages, and shared context.

## Scaling to 1,024 agents: setup and main results
**Covers:** Section 3–3.1 — Scaling Multi-Agent Organization to 1,024 Agents; Main Results (Figures 1 and 5)

- Testbed: ProgramBench [13] — reconstruct reference software behavior from scratch under 6h budget with Internet access disabled; five demanding systems selected as the hardest of 200 instances by mean test-pass rate of state-of-the-art models.
- Systems span multimedia processing, molecular simulation, document conversion, language interpretation, and code indexing; reference repositories contain thousands of files and hundreds of thousands to millions of lines of code (Table 1).

| Task | Commit | Files | Lines of code | Code size (MB) |
|---|---|---:|---:|---:|
| `FFmpeg` [17] | `360a402` | 10,090 | 1,549,005 | 75.51 |
| `gromacs` [18] | `665ea4c` | 8,982 | 815,539 | 47.30 |
| `pandoc` [1] | `5caad90` | 2,767 | 104,336 | 4.86 |
| `PHP-src` [19] | `c891263` | 26,266 | 2,812,757 | 119.76 |
| `ctags` [20] | `243595e` | 7,313 | 246,228 | 9.15 |

- Figure 5 condition (same agent model GPT-5.6-sol (high), harness Copilot, 6h budget): mean final test-pass rate across five tasks increases from 19.31% (1 agent) to 20.68%, 26.52%, and 28.78% with 8, 32, and 128 agents; 1→128 gain is 9.47 percentage points (~49% relative improvement); final scores show generally increasing trend with organization size.

![Scaling from 1 to 128 agents on the five hardest ProgramBench tasks under 6h budget](images/source-p5-1.png)

![Scaling results supporting Figure 5](images/source-p5-2.png)

- Latency effect (Figure 6, first 2h of 6h runs): larger organizations reach comparable rates earlier; on `pandoc`, 128 agents exceed 30% at the 30-minute checkpoint, versus 60 minutes (32 agents) and 90 minutes (8 agents); single-agent run stays below 30% through the first two hours.

![Test-pass rates over time, part 1](images/source-p7-1.png)

![Test-pass rates over time, part 2](images/source-p7-2.png)

![Test-pass rates over time, part 3](images/source-p7-3.png)

![Test-pass rates over time, part 4](images/source-p7-4.png)

![Test-pass rates over time, part 5](images/source-p7-5.png)

![Test-pass rates over time, part 6](images/source-p7-6.png)

- Extension to 1,024 agents on `pandoc` (Figure 1, same 6h budget): 33.89% (1 agent) → 50.94% (128 agents) → 55.06% (1,024 agents); largest organization improves on 128-agent result by 4.12 points and on single-agent result by 21.17 points.
- Chunk's stated conclusion: with model and harness fixed, more workers improve both quality and speed; gains plus 1,024-agent extension support agent count as a new scaling dimension and organizational intelligence growing through scaled self-organized cooperation.

## Self-organized cooperation emerges at scale
**Covers:** Section 3.2 — Self-Organized Cooperation Emerges at Scale

- Premise: all workers follow the same loop and receive the same prompt except worker IDs, but new self-organized cooperation progressively emerges as the organization grows, broadening from implementation coordination to integration management, workflow standardization, and role specialization.
- 8 agents — coordinating implementation with peers: agree on a concrete technical interface and independently implement conforming components (e.g., `gromacs` module interface and command modules); discover and resolve overlapping claims (e.g., `FFmpeg` worker changed scope to complementary work after peer discussion).
- 32 agents — managing integration across multiple workers: multiple workers jointly work on a contribution (e.g., `PHP-src` peers approved, then withdrew approval after a concrete counterexample, author fixed, peers re-reviewed, peer merged); more active integration management with broader peer participation.
- 128 agents — self-organized specialization and workflow standardization: choosing reviewers by relevant prior experience and reusing review relationships; transferring integration responsibility to a peer who resolves conflicts, validates combined work, and merges; in `pandoc`, two workers established a standardized integration protocol (author updates/tests branch, sends commit hash for peer validation/merge), later reused by others, then revised so the peer performs the full update-test-check-merge cycle after failures.
- 1,024 agents — role specialization at organization scale: multiple workers take the same specialized roles or same-area expertise; in `pandoc`, multiple integrators let a worker contact several candidates, select the first valid responder, cancel other requests, and hand over code only after selection; same-area specialists recover and take over after another worker's failed attempt, avoiding dependence on any individual worker.
