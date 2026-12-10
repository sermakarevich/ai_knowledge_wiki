[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Multiscale Cantilever Structural Design (TopOpt)
**In one sentence:** The Multiscale Cantilever task asks agents to design the stiffest 2:1 cantilever material layout under global and tighter per-cell volume budgets, scored as reference compliance over as-built compliance with zero for broken caps or detachment.
## Key points
- Goal is to design the material layout of a 2:1 cantilever that is as stiff as possible under a global volume budget and a tighter per-cell budget, which forces a porous microstructure.
- Submission is a density-field text file, checked by the agent's own copy of the evaluator with no cooldown, and the best valid design is kept and regraded.
- Score is the reference compliance over the design's as-built compliance, higher is better and uncapped; a design that breaks a cap or detaches from the load scores 0.
- Judge runs on 4 CPUs and 8 GB with no GPU, and one finite-element solve takes about a second.
- The shipped lattice scores exactly 1.0, and an agent that never submits a valid design scores 0.
- On Table 4 (Qwen3.8-27B, 12 h per agent, k = 10): best-of-10 scores 11.06 vs one team 11.60; best-of-50 scores 11.44 vs 5 teams 11.69; best-of-100 scores 11.50 vs 10 teams 11.70, with the team winning each pair.
---
## Task definition
**Covers:** Multiscale Cantilever structural-design task detail (goal, submission, score, judge, notes)

| Field | Detail |
|---|---|
| Goal | Design the material layout of a 2:1 cantilever that is as stiff as possible under a global volume budget and a tighter per-cell budget, which forces a porous microstructure. |
| Submission | A density-field text file, checked by the agent's own copy of the evaluator with no cooldown; the best valid design is kept and regraded. |
| Score | The reference compliance over the design's as-built compliance, higher is better and uncapped; a design that breaks a cap or detaches from the load scores 0. |
| Judge | 4 CPUs and 8 GB, no GPU; one finite-element solve takes about a second. |
| Notes | The shipped lattice scores exactly 1.0, and an agent that never submits a valid design scores 0. |

## Team vs independent-agent results for this task
**Covers:** Table 4 row for Multiscale Cantilever (Qwen3.8-27B, 12 h per agent, team size k = 10)

| Comparison | Independent best | Team |
|---|---|---|
| 10 agents: best-of-10 vs one team | 11.06 | 11.60 |
| 50 agents: best-of-50 vs 5 teams | 11.44 | 11.69 |
| 100 agents: best-of-100 vs 10 teams | 11.50 | 11.70 |

> "Table 4 One team of ten against the expected best of ten independent agents, and the expected best of five and ten teams of ten against the expected best of 50 and 100 independent agents, on all 12 tasks (Qwen3.8-27B, 12 h per agent). Team size is k = 10 throughout."
