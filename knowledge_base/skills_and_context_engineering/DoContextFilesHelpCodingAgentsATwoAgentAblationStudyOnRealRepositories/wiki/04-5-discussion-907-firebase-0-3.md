[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Discussion: Why the Null Holds — Skill, Not Knowledge (firebase 907)
**In one sentence:** Context files do not help because the near-miss failures gate on implementation skill rather than missing repository-private facts, and the real, unmodified AGENTS.md never flips a near-miss to a pass in a 36-cell probe.
## Key points
- Near-miss failures (1–4 failing gold tests) — the tasks most likely to flip with one more fact — fail on engineering precision and pattern choice, not on a knowable-fact gap an AGENTS.md could fill.
- Task 907 (firebase) required proactive auth-token refresh but the agent implemented reactive retry; the gap is architectural pattern choice, not secret knowledge.
- Task 510 (opshin) built the whole union-expansion optimization pass but introduced a correctness bug; task 554 knew the V3 rule from code but miswired the V2-argument rejection check; task 593 required deep type-system reasoning via isinstance + assert.
- Manipulation-validity probe re-ran the two convention-closest near-misses (opshin 554, firebase 907) under all three strategies × 3 repeats × both agents (36 cells) to test whether the real AGENTS.md can flip a near-miss to a pass.
- No helpful flip anywhere: Codex fails 18/18 regardless of strategy, and task 907's NONE near-miss of 109 pass / 1 fail never crosses; task 554 is Claude-floored, another instance of agent-specific difficulty.
- On the one task with cross-agent range (907, Codex-hard but Claude-borderline), Claude passes 2/3 under NONE, 1/3 under ALWAYS ON, 0/3 under SELECTIVE — a clearly non-positive trend at n=3 repeats, with no general downward effect claimed.
- The manipulation is not inert — it can perturb behavior and the files rate Good/Excellent on the authors' own rubric (not a third-party audit) — but it "simply does not supply the implementation skill that gates these tasks."
---
## 5.1 Why the Null Holds: Skill, Not Knowledge
**Covers:** §5.1 failure-mode triage (tasks 510, 907, 554, 593)

The failure-mode triage inspects the near-miss failures (1–4 failing gold tests) — the tasks most likely to flip with one additional piece of information:

| Task | Requirement | What the agent did | Gap |
|---|---|---|---|
| 510 (opshin) | Subtle union-expansion optimization | Built the entire optimization pass but introduced a correctness bug | Engineering precision, not a missing fact |
| 907 (firebase) | Proactive auth-token refresh | Implemented reactive retry instead | Architectural pattern choice, not secret knowledge |
| 554 (opshin) | Rejecting V2 validator arguments | Knew the V3 rule (from the code) but miswired the check | Exact behavioral specification |
| 593 (opshin) | Type-narrowing through isinstance + assert | — | Deep type-system reasoning |

> "None of these failures isolate a knowable-fact gap that an AGENTS.md could fill. They fail on implementation skill—feature design, pattern selection, exact wiring—not on missing repository-private knowledge."

## 5.2 Manipulation-Validity Probe
**Covers:** §5.2 re-run of opshin 554 and firebase 907 (all three strategies, 3 repeats, both agents, 36 cells; Table 4)

Design: re-ran the two convention-closest near-misses (opshin 554, firebase 907) under all three strategies, 3 repeats, on both agents (36 cells), to test whether the real, unmodified AGENTS.md can flip a near-miss to a pass.

| Finding | Exact result from chunk |
|---|---|
| (1) No helpful flip anywhere | Real AGENTS.md never rescues a near-miss: Codex fails 18/18 regardless of strategy; task 907's NONE near-miss of 109 pass / 1 fail never crosses |
| (2) More context did not help where range existed | Task 907 is Codex-hard but Claude-borderline; Claude passes 2/3 under NONE, 1/3 under ALWAYS ON, 0/3 under SELECTIVE; authors state "We do not claim a general downward effect—this is a single task at n=3 repeats—but the trend is clearly non-positive, and no condition on either agent produced a flip toward passing" |
| (3) Agent-specific difficulty | Task 554 is Claude-floored, another instance of agent-specific difficulty (§4.3) |

Quality caveat stated in chunk: "not low-quality files. This is our own rubric assessment, not a third-party audit" — files rate Good/Excellent on the authors' quality rubric.

> "The probe is a stronger answer to 'did your manipulation do anything?' than a bare null: across both agents the real AGENTS.md never converts a near-miss to a pass. The manipulation is not inert (it can perturb behavior, and our files rate Good/Excellent on our quality rubric); it simply does not supply the implementation skill that gates these tasks."

Per-chunk score line (as printed): Discussion 907 (firebase) 0/3 · 0/3 · 0/3 / 2/3 · 1/3 · 0/3; 554 (opshin) 0/3 · 0/3 · 0/3 / 0/3 · 0/3 · 0/3.

## 5.3 Reconciling Prior Work
**Covers:** §5.3 heading only in this chunk (no body text present)

Section heading only; no claims present in this chunk.

**Covers:** §5–§5.3 (Discussion incl. firebase 907 fragment; Table 4 referenced)
