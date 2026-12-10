[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Domain Breakdown: Language, Society & Culture
**In one sentence:** The Language, Society & Culture area holds 24 tasks led by Linguistics (8), while Claude Opus 5.5 and GPT-6.1 Sol are the top scorers in every area and beat the 24.4-point expert baseline by 15.2 and 13.8 points.
## Key points
- Language, Society & Culture contains 24 tasks: Linguistics 8, Science of science 4, Information & knowledge systems 4, Stylometry & media studies 4, Economics, finance & education 2, Music 2.
- Claude Opus 5.5 and GPT-6.1 Sol are "the two highest-scoring agents in every area" and improve on the starter solution in all 23 domains.
- Scores use scale B where 0 = starter solution and 100 = upper bound, reported as mean scores per row with number of tasks beside each name.
- Efficiency differs sharply: the median GPT-6.1 Sol run uses about five times as many tokens as the median Claude Opus 5.5 run, in output and total tokens, each counted by its own tokenizer.
- Within-agent score vs output tokens is only weakly correlated, with Spearman correlations between 0.20 and 0.31.
- Expert baseline mean is 24.4; Claude Opus 5.5 exceeds it by 15.2 points and GPT-6.1 Sol by 13.8 points, both intervals excluding zero, with 10.4–20.1 point margins across the five areas.
- Win rates are 86% and 81% above the expert baseline (72% and 69% by more than five points), at least 67% in each of the five areas, versus 67% and 61% for GLM-5.3 and Grok 4.7.
---
## Language, Society & Culture composition
**Covers:** domain breakdown rows including Language, Society and Culture

| Domain | Tasks |
|---|---|
| Language, Society & Culture | 24 |
| Linguistics | 8 |
| Science of science | 4 |
| Information & knowledge systems | 4 |
| Stylometry & media studies | 4 |
| Economics, finance & education | 2 |
| Music | 2 |

> "Figure 3 Claude Opus 5.5 and GPT-6.1 Sol are the two highest-scoring agents in every area and improve on the starter solution in all 23 domains."

Figure 3 context in chunk: "Each row gives the mean scores B of the four agents and of the expert solutions, on the scale from the starter solution (0) to the upper bound (100). The rows cover all tasks, each area (shaded), and each domain, with the number of tasks beside each name. A grey line spans the agents of a row." Axis note: "Mean score B    0 = starter solution, 100 = upper bound" over "tasks 0 10 20 30 40 50 60 70 80 90 100".

## Efficiency
**Covers:** efficiency paragraph and Figure 4(a) score vs token use

> "The two leading agents reach similar scores with very different token use (Figure 4(a)). The median run of GPT-6.1 Sol uses about five times as many tokens as the median run of Claude Opus 5.5, in output tokens and in total tokens alike, with each model's tokens counted by its own tokenizer (Table 6 in Section E)."

> "For each agent, the score of a run is only weakly correlated with its output tokens, with Spearman correlations between 0.20 and 0.31."

Figure 4(a) values in chunk (mean score at median output tokens):

| Agent | Mean score B | Median output tokens |
|---|---|---|
| Claude Opus 5.5 | 39.6 | 148k |
| GPT-6.1 Sol | 38.2 | 768k |
| GLM-5.3 | 28.6 | 268k |
| Grok 4.7 | 25.3 | 101k |
| Expert baseline | 24.4 | — |

Figure 4 caption: "Claude Opus 5.5 and GPT-6.1 Sol reach similar scores with about a fivefold difference in output tokens per run (a), and their mean margins are positive by hour 2, with intervals clear of zero by hour 4 (b)."

## Comparison with Expert Solutions — Margin
**Covers:** Section 5.2 Margin and Figure 4(b)

> "The expert solutions reach a mean score of 24.4 (Table 3). Claude Opus 5.5 and GPT-6.1 Sol exceed this expert baseline by mean margins of 15.2 and 13.8 points, and both intervals exclude zero."

> "For both agents the margin is positive in each of the five areas, where it lies between 10.4 and 20.1 points (Table 5 in Section E)."

> "It also holds on the tasks whose expert solution was developed for the problem itself, with margins of 12.2 points [8.7, 15.9] and 12.3 points [8.2, 16.4]."

> "The other two agents, in contrast, are close to the expert baseline, with mean margins of 4.2 points for GLM-5.3 and 0.9 for Grok 4.7, whose interval includes zero."

Figure 4(b) context: "Each agent's mean margin B − E at the five checkpoints, with 95% bootstrap intervals over tasks, each pair of agents on the tasks where both runs are evaluated at every checkpoint."

## Comparison with Expert Solutions — Win rate
**Covers:** Section 5.2 Win rate and Figure 5

> "Claude Opus 5.5 and GPT-6.1 Sol score above the expert baseline on 86% and 81% of tasks, and by more than five points on 72% and 69% (Table 3)."

> "As with the margin, the result holds across groups of tasks: the win rate of both agents is at least 67% in each of the five areas, and it is 83% and 82% on the tasks whose expert solution was developed for the problem itself."

> "The other two agents win less often: GLM-5.3 and Grok 4.7 score above the expert baseline on 67% and 61% of tasks, and by more than five points on 56% and 44%."

Figure 5 summary in chunk:

| Agent | Win rate | Mean margin |
|---|---|---|
| Claude Opus 5.5 | 86% | +15.2 |
| GPT-6.1 Sol | 81% | +13.8 |
| GLM-5.3 | 67% | +4.2 |
| Grok 4.7 | 61% | +0.9 |

> "Figure 5 Task by task, Claude Opus 5.5 and GPT-6.1 Sol score above the expert baseline on 86 and 81 of the 100 tasks."

Figure 5 detail: "Each panel shows one agent, and each point is one task, with the agent's score B against the expert baseline E. Above the dashed line the agent's final solution scores higher than the expert solution. Open markers are tasks where either score is clipped at 0, at or below the starter solution."

## Case Study lead-in
**Covers:** Section 5.3 opening lines

> "To see how the leading agents arrive at these results, we follow Claude Opus 5.5 and GPT-6.1 Sol through their runs. We begin with one run in detail and then examine, over all of their runs, how progress develops"
