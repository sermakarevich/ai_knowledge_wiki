> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Parallel Teams vs Parallel Agents
**In one sentence:** At equal agent budgets, the best of several ten-agent teams beats the best of many independent agents on almost all tasks, and the gap widens because teams keep improving after independent agents saturate.
## Key points
- At a budget of 50 agents, the best of five teams beats the best of 50 agents on 11 of 12 tasks.
- At a budget of 100 agents, the best of ten teams beats the best of 100 agents on 10 of 12 tasks (Table 4).
- Gains are largest where individual agents rarely succeed: on Carleson Formalization the best of 100 agents scores 19.0 out of 100 while the best team scores 54.8.
- Averaged over the 12 tasks, parallel teams score 10% higher than parallel agents at a total budget of 10 agents and 27% higher at 100 agents (Table 4).
- Parallel agents beat parallel teams only on Kimi-Linear Decode and, by a small margin, on Active Learning.
- Parallel agents saturate quickly: at 20 agents, each task has already reached 60% to 94% of the gain that about 100 agents bring.
- From 10 to 20 agents each extra agent adds 1.27% to the score of parallel teams but only 0.64% to the score of parallel agents, so the gap widens as the budget grows.
---
## 3.2 Better than parallel agents
**Covers:** Section 3.2, Figure 2 comparison of parallel agents with parallel teams of ten

Figure 2 compares parallel agents with parallel teams of ten on each task. At a budget of 50 agents, the best of five teams beats the best of 50 agents on 11 of 12 tasks. At 100 agents, the best of ten teams beats the best of 100 agents on 10 of 12 tasks (Table 4).

| Budget | Teams configuration | Teams win rate |
|---|---|---|
| 50 agents | best of five teams vs best of 50 agents | 11 of 12 tasks |
| 100 agents | best of ten teams vs best of 100 agents | 10 of 12 tasks |

The gains are largest where individual agents rarely succeed. On Carleson Formalization the best of 100 agents scores 19.0 out of 100 while the best team scores 54.8.

Averaged over the 12 tasks, parallel teams score 10% higher than parallel agents at a total budget of 10 agents and 27% higher at 100 agents (Table 4).

Parallel agents beat parallel teams only on Kimi-Linear Decode and, by a small margin, on Active Learning.

## 3.3 Slower saturation than parallel agents
**Covers:** Section 3.3, Figure 3b continued improvement

Parallel agents improve monotonically as compute grows because an extra sample can only raise the best score, but they saturate quickly. At 20 agents, each task has already reached 60% to 94% of the gain that about 100 agents bring.

Parallel teams keep improving for longer (Figure 3b). From 10 to 20 agents each extra agent adds 1.27% to the score of parallel teams but only 0.64% to the score of parallel agents. The gap between the two methods therefore widens as the budget grows.
**Covers:** Sections 3.2–3.3 (Figure 2 head-to-head wins and Figure 3b saturation comparison)
