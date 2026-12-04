[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix G: Longer Sessions vs Forming a Team
**In one sentence:** On Graph Node Classification at equal agent-hours, letting one agent work 12 hours instead of 6 adds almost nothing (52.0 to 52.7), so a team of two for 6 hours beats a single 12-hour agent (57.4 vs 52.7) mostly by providing a second attempt rather than by sharing.
## Key points
- Equal-cost comparison on Graph Node Classification: one agent for 12 hours uses the same 12 agent-hours as a team of two for 6 hours, or as two independent agents for 6 hours each.
- No separate 6-hour experiments were run: every run behind Figure 8 was scheduled for 12 hours, and scores were read at hour 6 and hour 12, so the 6-hour agents were working to a 12-hour plan.
- The second six hours add little: the same agents improve from 52.0 to 52.7 on average.
- At every budget, 12-hour agents lose to plain best-of-N over 6-hour agents, which get twice as many attempts for the same hours.
- A team of two beats a single 12-hour agent at the same cost, 57.4 against 52.7 on average.
- At team size two the gain comes mostly from having a second attempt: the better of two independent 6-hour agents scores about the same, 57.6.
- Teams of two pull ahead of 6-hour agents at about 60 agent-hours and lead by 4.1 points at 120 (75.5 against 71.4), but this rests on only ten team runs where the 120-hour point is the best of all ten.
---
## Equal-cost setup
**Covers:** Appendix G, equal-cost design and read-off method

> "Forming a team is one way to spend more compute on each attempt. The simplest alternative is to let one agent work longer. Section 5 compares the two on Graph Node Classification at equal cost: one agent for 12 hours uses the same 12 agent-hours as a team of two for 6 hours, or as two independent agents for 6 hours each."

> "We did not run separate 6-hour experiments. Every run behind Figure 8 was scheduled for 12 hours, and we read each run's best verified score at hour 6 and at hour 12. The 6-hour and 12-hour agents are the same 101 runs seen at two times, and the ten teams of two are forum runs read at hour 6. So our 6-hour agents were working to a 12-hour plan. An agent told it had only 6 hours might pace itself differently."

## The second six hours add little
**Covers:** Appendix G, 6-hour vs 12-hour single-agent scores

> "The second six hours add little. The same agents improve from 52.0 to 52.7 on average, so at every budget 12-hour agents lose to plain best-of-N over 6-hour agents, which get twice as many attempts for the same hours."

| Condition (equal cost) | Mean best verified score |
|---|---|
| Single agent, 6 hours | 52.0 |
| Single agent, 12 hours | 52.7 |

## Team of two beats a single long agent
**Covers:** Appendix G, team-of-two vs 12-hour agent vs best-of-two-independents

> "A team of two beats a single 12-hour agent at the same cost, 57.4 against 52.7 on average. At this size the gain comes mostly from having a second attempt rather than from sharing: the better of two independent 6-hour agents scores about the same, 57.6."

| Condition (same cost, 12 agent-hours) | Mean score |
|---|---|
| One agent for 12 hours | 52.7 |
| Team of two for 6 hours | 57.4 |
| Better of two independent 6-hour agents | 57.6 |

## How far teams lead at large budgets is the least certain part
**Covers:** Appendix G, large-budget team lead and normal-fit caveat

> "The least certain part is how far teams of two lead 6-hour agents at large budgets. In our runs they pull ahead at about 60 agent-hours and lead by 4.1 points at 120, 75.5 against 71.4. But there are only ten team runs, and at 120 agent-hours the team curve is simply the best of all ten. The normal fits in Figure 8b give teams a smaller spread, 8.1 against 10.5 points, and predict a close race there, 69.8 for teams against 71.6 for 6-hour agents."

| Budget | Teams of two | 6-hour agents (best-of-N) |
|---|---|---|
| ~60 agent-hours | pull ahead (observed) | — |
| 120 agent-hours (observed best) | 75.5 | 71.4 (gap 4.1) |
| 120 agent-hours (normal-fit prediction) | 69.8 | 71.6 |
| Fitted spread | 8.1 points | 10.5 points |
