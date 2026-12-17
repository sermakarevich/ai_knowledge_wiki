> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 7 Team evolution and levels of selection in detail

**In one sentence:** Selection on whole drone teams of smaller models discards the coordinator and, in large teams, favours records passed only between neighbours, while drones selected for their own success did not lose costless cooperation — and when cooperation cost the actor, clonal teams kept it.

## Key points
- Supplementary Figure 22 evolves whole teams under three regimes — R0 with 8 drones, R1 with 64 drones in a large tiled world, and R2 with 8 drones whose base fails for time steps 15 to 44 — using two lines of ten genomes per condition for five generations with Gemini 2.5 Flash-Lite, plus one line in R1 with Gemini 3.1 Flash-Lite shown with open symbols.
- Every line in Figure 22 started half central, and the share of central genomes (black lines in panel a) is tracked by generation with lines pooled; selection on whole teams discards the coordinator design family.
- In the large R1 teams, evolution favours neighbour-only relay — records passed only between neighbours — over network-wide sharing, and final NatureSwarm genomes also carry neighbour sharing or reports that fade after 10 or 20 time steps.
- Panel c tests the seven hand-made designs and the line winners on held-out seeds, each with its own model, with each condition's own winners shaded and the coordinator's mean as a dotted line; panel d shows that reverting the R1 winner's relay loses most of the gain ("R1 winner: relay reverted, most of the gain lost"), with input tokens per call drawn as bars.
- In the levels-of-selection study (Supplementary Figure 23, upper figure, costless cooperation), each drone carried code-enforced genes — a share gene whose finds enter the record it passes on, and a help gene that sees calls for a second drone at trapped victims — under four life cycles: individual selection (I), group selection (G, and G25), clonal kin teams (K), and random draws (R).
- Sharing cost the sharer nothing measurable, cooperation stayed near its start, selection between and within teams was near zero (Price partition axis −0.02 to 0.04 selection on cooperation per generation), and every life cycle ended near all-cooperative teams on 32 held-out cells per run.
- In the costly-cooperation continuation (lower figure), one gene per drone pays rescue time to hold a relay post, answer calls for help, or record scarce finds; in evolution each act cost its actor and helped its 7 teammates, clonal teams raised both the share and help genes (individual selection lowered the help gene), selection acted mainly between clonal teams, and final held-out scores on 24 cells per run barely differed between the share and help conditions.

---

## Selection on whole drone teams (Supplementary Figure 22)

> "**Selection on whole drone teams of smaller models discards the coordinator and, in large teams, favours records passed only between neighbours.**"

Supplementary Figure 22 shows the evolution of whole drone teams; Supplementary Figs 17, 18 and 25 summarize both studies, and Supplementary Note 12 gives their numbers.

| Case | Team and world | Notes |
|---|---|---|
| R0 | 8 drones | — |
| R1 | 64 drones in a large tiled world | The only case also run with one Gemini 3.1 Flash-Lite line (open symbols); the R1 line-0 winner is dissected in panel d |
| R2 | 8 drones whose base "fails" | Base fails for time steps 15 to 44 |

Protocol: two lines of ten genomes per condition for five generations with Gemini 2.5 Flash-Lite, and one line in R1 with Gemini 3.1 Flash-Lite.

The five panels, per the caption:

- **a — Design families by generation**, lines pooled; black lines show the share of central genomes (every line started half central).
- **b — Genes of the final NatureSwarm genomes**, with neighbour sharing or with reports that fade after 10 or 20 time steps; the panel is labelled "neighbour-only relay" and the axes run 0–100 for genomes (%).
- **c — Victims rescued on held-out seeds** by the seven hand-made designs — coordinator, two-level coordinator, solitary, bee, fixed threshold, wolf, and hand-made NatureSwarm — and the line winners, each tested with its own model; shaded rows are each condition's own winners, pale rows are tested elsewhere, and the dotted line is the coordinator's mean. The axis runs 40–100 victims rescued (%).
- **d — The R1 line-0 winner** with network-wide sharing, no fade, or both, with input tokens per call as bars; the panel title reads "R1 winner: relay reverted, most of the gain lost". The four per-call input-token values printed in the panel are 2,969, 3,071, 1,502 and 1,644.
- **e — Each condition's evolved NatureSwarm winners** with neighbour sharing minus network-wide sharing, paired by seed; points are means and lines are 95% confidence intervals over seeds, on a percentage-point axis from 0 to 20.

![Supplementary Figure 22, held-out rescue and R1 winner panels](images/source-p83-4.png)

![Supplementary Figure 22, neighbour-only minus whole-network panel](images/source-p83-6.png)

## Levels of selection: costless cooperation (Supplementary Figure 23, upper)

Each drone of a NatureSwarm team (Gemini 2.5 Flash-Lite) carried genes enforced in code:

- **Share gene:** its finds enter the record it passes on.
- **Help gene:** it sees calls for a second drone at trapped victims.
- **Relay** (panel e only): offering relay duty.

> "**Selecting drones for their own success did not remove cooperation, sharing cost the sharer nothing measurable, and when cooperation cost the actor, clonal teams kept it.**"

### Life cycles (panel a)

| Label | Rule |
|---|---|
| I, individual | Tournaments among the 64 drones on each drone's credit; offspring assembled at random |
| G, group | Tournaments among the 8 teams on team score; 5% migration (variant G25: 25%) |
| K, kin (clonal) | Clonal teams (one genome) under team selection; tournaments among 8 teams on team score |
| R, random | No selection: random draws |

### What the upper panels show

- **b — Mean cooperation** (share of the two genes on) by generation over generations 0–8; thin lines are the five runs, thick lines the means. Panel title: "Cooperation stayed near its start".
- **c — Victims rescued in training** (axis 77.5–95.0); panel title: "Team scores followed the world, not the life cycle".
- **d — Final populations on 32 held-out cells per run** (small dots, runs), with hand-made all-cooperative, all-selfish and coordinator teams as open reference markers. Panel title: "Every life cycle ended near all-cooperative teams".
- **e — Effect on a drone's credit (victims)** of its own gene (filled) and its 7 teammates' genes (open) for share, help and relay (randomized teams only), in randomized teams (circles) and during evolution (squares), with 95% CIs on an axis from −1 to 1. Panel title: "Sharing cost the sharer nothing measurable".
- **f — Price partition** of the change in cooperation per generation into selection between (filled) and within (open) teams, 95% CIs, axis −0.02 to 0.04 selection on cooperation per generation. Panel title: "Selection between and within teams was near zero".
- **g — Final frequency of each gene at generation 8** (filled circles, share gene; open squares, help gene; small dots, runs; lines, 95% CI), plotted as distance from 0.5 on a 0.00–1.00 axis. Panel title: "Clonal teams moved both genes".

![Supplementary Figure 23 upper, life-cycle diagram](images/source-p84-1.png)

![Supplementary Figure 23 upper, effect of sharing on the sharer's credit](images/source-p84-2.png)

## Levels of selection: costly cooperation (Supplementary Figure 23, lower)

> "**Levels of selection (continued).** *Lower figure, costly cooperation (one gene per drone for an act that costs it rescue time: holding a relay post, answering calls for help or recording scarce finds).*"

- **a — Effect on credit:** a drone's own gene (filled circles; cost to the actor) and its 7 teammates' genes (open squares; benefit) for share, help and relay, in randomized teams and in evolution (black, evolved genes; grey, relay), 95% CIs (cluster-robust) on an axis from −1 to 1; relay also lowered the team score (not drawn). Panel title: "In evolution, each act cost its actor and helped its teammates".
- **b — Gene frequency by generation** under I, G, K and R, generations 0–8; thin lines are runs (8 for share, 7 for help), thick lines means. Panel titles: "Sharing gene: clonal teams raised it" and "Helping gene: clonal teams raised it, individual selection lowered it".
- **c — Final populations on 24 held-out cells per run**, with all-cooperative, all-selfish and coordinator reference teams (axis 60–90 victims rescued, held out (%)). Panel titles: "Share gene: held-out scores of the final populations barely differed" and "Help gene: held-out scores of the final populations barely differed".
- **d — Price partition** as in the upper panel f, with marks as means and lines/bars as 95% intervals, on an axis of 0.00–0.10 selection on the gene per generation. Panel title: "Selection acted mainly between clonal teams".

![Supplementary Figure 23 lower, own-gene cost vs teammates' benefit](images/source-p85-1.png)

![Supplementary Figure 23 lower, gene frequencies and Price partition](images/source-p85-2.png)

## Models and settings (Section 8, as included in this chunk)

Supplementary Table 3 gives each model's identifier and the days it was called, from 2 November 2026 (the main grids) to 30 November 2026 (the message board run by Gemini 4 Argon, Supplementary Note 14). Gemini models were called through Google's API and the other hosted models through OpenRouter; Gemini 4 Argon was the exception, called through OpenRouter and, from 6 November, also through the Gemini API.

| Setting | Value |
|---|---|
| Sampling temperature | 0.7 for every agent, with a per-call seed derived from the episode seed, the agent and the time step |
| Caching | Every call cached by its full request, so a rerun reproduces an episode exactly |
| Max reply tokens | 350 in NatureEnv, 700 in RescueEnv |
| Growing-team coordinators | At least 2,000 tokens plus 40 for each idle drone ordered |
| Text-task agents | 2,000 tokens plus 150 per case (Argon: 8,000 plus 150 per case) |
| Gemini 4 Argon, frontier-span and real-time studies | 32,768 tokens (its output limit) |
| Gemini 4 Argon, response-threshold drones (128 drones) and 16-drone evolution | 2,000 tokens per drone call |
| Reasoning | Reasoning tokens count against these budgets; Gemini 2.5 Flash-Lite ran with a thinking budget of 0 in RescueEnv and the text task, gpt-oss models with low reasoning effort, other models at default reasoning |
| Retries on failure | Exponential back-off after rate limits, server errors or timeouts (120–600 s; 900 s for Argon in the frontier-span study), up to 10 times in the main grids and 30 in later studies; an episode that still failed was rerun from the call cache |
| Unreadable replies | Neither sent again nor sampled again; the agent took the fallback option of Supplementary Section 3 |

Supplementary Figure 24 (128 drones, seeds 0–2, stored episodes of the three smaller models in both worlds, axes in prompt tokens per episode on a log scale) adds that a planner tool raised the coordinator's rescues while cutting its prompt tokens to about a third, that the greedy planner calls no model, and that the token-matched coordinator makes one call per batch of eight idle drones while the call-matched coordinator makes one call per idle drone.

![Supplementary Figure 24b, coordinators given the drones' budget on new seeds](images/source-p86-1.png)

**Covers:** Section 7, "Team evolution and levels of selection in detail" (Supplementary Figures 22 and 23, NatureSwarm pp. 83–85), plus the start of Section 8, "Models and settings", and Supplementary Figure 24 (pp. 86–87).
