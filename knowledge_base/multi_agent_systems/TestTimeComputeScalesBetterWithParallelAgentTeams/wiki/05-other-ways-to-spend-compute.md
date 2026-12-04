> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Other Ways to Spend Compute
**In one sentence:** At equal cost, doubling an agent's session length barely raises its mean score and loses to best-of-N, while a team of two raises the mean enough to win — and switching models only changes how much headroom teams have left.
## Key points
- Equation 4 applies to any way of producing a sample, so it can judge longer sessions and different models, not just teams vs. agents.
- A 12-hour agent costs as much as a team of two agents that each work 6 hours (Figure 8, Appendix G).
- On Graph Node Classification, extending one agent from 6 hours to 12 hours raises mean score only from 52.0 to 52.7, consistent with the slowdown of long agent sessions (Liu et al., 2026).
- By Equation 4, doubling the cost at this budget pays off only if the mean rises by about 3.4 points, so the 0.7-point gain from longer sessions fails the test.
- The 12-hour agents therefore lose even to plain best-of-N over 6-hour agents.
- A team of two spends the same hours on two approaches, raises the mean by 5.4 points, and beats both longer agents and best-of-N.
- With DeepSeek V4.1 Flash (Figure 9; Appendix H shows all eight tasks), a different model changes the mean and standard deviation of every way of producing a sample.
- On tasks easy for the model the single agent already has high mean and small standard deviation, so best-of-N reaches the top quickly and teams add little; on tasks still hard for the model, teams raise the mean a lot and parallel teams beat parallel agents clearly.
---
## Longer sessions
**Covers:** Section 5, "Longer sessions" comparison

Instead of forming a team, each agent can work longer:

> "A 12-hour agent costs as much as a team of two agents that each work 6 hours (Figure 8, Appendix G). Longer sessions barely raise the mean."

| Comparison (Graph Node Classification) | Mean score | Needed by Equation 4 |
|---|---|---|
| 6-hour agent | 52.0 | — |
| 12-hour agent (double cost) | 52.7 (+0.7) | about +3.4 points to pay off |
| Team of two 6-hour agents (same cost) | +5.4 points over baseline | beats both |

The 12-hour agents "therefore lose even to plain best-of-N over 6-hour agents. A team of two spends the same hours on two approaches, raises the mean by 5.4 points and beats both."

## A different model
**Covers:** Section 5, "A different model" comparison

> "A different model changes the mean and standard deviation of every way of producing a sample. Figure 9 repeats the comparison with DeepSeek V4.1 Flash (Appendix H shows all eight tasks)."

- Easy-for-the-model tasks: "A single agent already has a high mean and a small standard deviation on tasks that are easy for the model. Its best-of-N curve then reaches the top score quickly and leaves a team little room to add."
- Hard-for-the-model tasks: "On tasks that are still hard for the model, a team raises the mean a lot and parallel teams beat parallel agents clearly."
