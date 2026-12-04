> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Selection Ablation Results (Table 3)
**In one sentence:** Across six fixtures (q1–q3 workflow-skills, q4–q6 tool-skills) routing accuracy was 5/6 under Default, 6/6 under All-on and 4/6 under All-off, with mean cost tied between Default (201 s / 10.2 calls) and All-on (200 s / 10.7 calls) but ~1.8× higher under All-off (357 s / 25.0 calls), and q3 failing only under Default.
## Key points
- Fixture design splits q1–q3 (workflow-skills) versus q4–q6 (tool-skills), with ✓/✗ marking whether the agent invoked the gold skill.
- Canonical deliverable was produced in every ✓ cell and in no ✗ cell, tying routing correctness to task success.
- Per-condition accuracy was 5/6 Default, 6/6 All-on, 4/6 All-off; with n=6 per condition the 95% binomial CI spans ±0.30 (Default 5/6 = 0.833±0.298), so Default-vs-All-on is not statistically significant in isolation.
- Mean wall-clock was 201 s Default, 200 s All-on, 357 s All-off (~1.8× higher under All-off); mean tool calls were 10.2, 10.7 and 25.0 respectively.
- The All-off premium is driven by filesystem search for skill scripts when no skill body is in the prompt, with surviving All-off cells paying a 35–170% wall-clock premium.
- q5/All-off is the extreme cost cell at 1038 s / 83 tool calls, escalating to subagent-delegation over raw cached describe-JSON files.
- q3 is the non-monotonic cell: it fails under Default (✗ 231/13) but recovers under both All-on (✓ 157/13) and All-off (✓ 192/12).
- All-off fails outright in two qualitatively different ways: q2 produces no deliverable after searching seven disk locations and asking the user to manually run `/skills:sales-coaching`, while q5 bypasses the gold tool entirely.
---
## Table 3: tool selection per fixture
**Covers:** Covers six-task ablation design, Table 3 routing accuracy, and wall-clock plus tool-call costs.

Table definition from the chunk: "✓/✗ indicates whether the agent invoked the gold skill; the canonical deliverable was produced in every ✓ cell and in no ✗ cell. wall-seconds/tool-calls follows. q1–q3 target workflow-skills, q4–q6 target tool-skills."

| Task | Default | All-on | All-off |
|---|---|---|---|
| q1 | ✓ 194/6 | ✓ 201/7 | ✓ 262/11 |
| q2 | ✓ 223/7 | ✓ 206/10 | ✗ 58/7 |
| q3 | ✗ 231/13 | ✓ 157/13 | ✓ 192/12 |
| q4 | ✓ 93/7 | ✓ 101/5 | ✓ 147/14 |
| q5 | ✓ 298/24 | ✓ 277/16 | ✗ 1038/83 |
| q6 | ✓ 168/4 | ✓ 261/13 | ✓ 447/23 |
| correct | 5/6 | 6/6 | 4/6 |
| mean s | 201 | 200 | 357 |
| mean calls | 10.2 | 10.7 | 25.0 |

## Cost interpretation
Mean cost is "tied between Default and All-on but ∼1.8× higher under All-off, driven by the agent's need to filesystem-search for skill scripts when no skill body is in the prompt; q5/All-off in particular escalated to subagent-delegation over raw cached describe-JSON files, costing 17 minutes and 83 tool calls."

The chunk states the autoload knob's role on the routing axis "is therefore less about raising the capability ceiling than about reducing the variance of how the agent gets there."

## q3 non-monotonicity and statistical caveat
"q3 is the most informative cell: it fails under Default but recovers under both All-on and All-off, indicating the autoload knob is not monotonic in helpfulness on the routing axis (Section 6)."

Statistical caveat verbatim: "With 𝑛=6 per condition, the 95% binomial CI on per-condition routing accuracy spans ±0.30 (e.g., Default's 5/6 = 0.833±0.298); the Default-vs-All-on difference is not statistically significant in isolation, and we rely on the qualitative q3 mechanism evidence in Section 6 to interpret it."

## Failure modes under All-off
"Two of the six All-off cells fail outright in qualitatively different ways. Q2 produces no deliverable: after searching seven plausible skill locations on disk, the agent asks the user to manually run /skills:sales-coaching. Q5 bypasses the gold tool entirely, escalating to subagent-delegation over cached describe-JSON files at 17 minutes and 83 tool calls. The other All-off cells succeed but pay a 35–170% wall-clock premium for filesystem search."
