> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# General alerts and the earlier design they replaced

**In one sentence:** NatureSwarm's PandemicEnv gain is carried by budget-paced 14-day general alerts rather than its county models or team placement, and decentralized neighbourhood designs hold up better than a central message board or coordinator as teams grow across RescueEnv, a text task, and hospital transfers.

## Key points
- An earlier design that raised alerts only on evidence of the variant averted more of the variant than the state coordinator but 10.2 points [7.7, 13.1] less of all infections (last table, second study; Supplementary Fig. 29).
- Under NatureSwarm, a county without an alert raises a 14-day general alert once its reported cases of the last 7 days reach θ exp(0.5 *z_c*), with *z_c* drawn once per episode for each county; θ starts at 300, is multiplied by 0.85 each day while fewer counties are under a general alert than the spare budget can keep, and by 1/0.85 while more than one county is above it.
- On the confirmation's seeds the earlier design averted 20.1 points less of all infections than NatureSwarm and 4.5 points less of the variant, though 7.0 points more of it with 16 counties, where the budget is tight.
- Given the same alerts, the detection program averted 0.6 points more of the variant than NatureSwarm (−0.6 [−1.3, −0.03] for NatureSwarm minus detection program with general alerts, and −1.0 [−1.4, −0.5] for all infections), so the alerts carry the gain and a central program reading every county runs them as well.
- State coordinators given the alerts still averted 39.3 points [+32.7, +48.4] less of the variant than NatureSwarm, because they spent the budget early on counties without the variant; NatureSwarm's leads held on three more seeds.
- Without a model, a search over 104 combinations of alert mechanisms on the Houston region found all ten best raised general alerts on counts of cases paced by the budget, like the confirmed design, which ranked 20.
- In Supplementary Note 14, a message board's rescues fell by 2.6 points per doubling [0.9, 4.0], against 8.4 for the central coordinator and 0.6 for NatureSwarm; with 128 drones the board rescued 68.1% of victims and NatureSwarm 81.6% (means of the two models), a paired difference of 13.6 points [10.4, 17.2].
- In Supplementary Note 15, a coordinator answering every text case in one reply fell from 84.0% correct with 4 agents to 28.7% with 64 agents (14.8 points per doubling, 95% CI 13.4 to 16.2), while neighbour exchange stayed near 78% from 8 agents on; for hospital transfers, the centre's overflow minus NatureSwarm's rose by +0.187 patient-days per 100 beds per day per doubling (95% CI +0.084 to +0.298).

---
## General alerts

An earlier design raised alerts only on evidence of the variant. It

> "averted more of the variant than the state coordinator but 10.2 points [7.7, 13.1] less of all infections (last table, second study; Supplementary Fig. 29). An alert cuts the onward spread of the cases a county has found, so it buys most where cases are many."

Under NatureSwarm, a county without an alert raises a **14-day general alert** once its reported cases of the last 7 days reach θ exp(0.5 *z_c*), with *z_c* drawn once per episode for each county [3]. The level θ:

- starts at **300**;
- is multiplied by **0.85 each day** while fewer counties are under a general alert than the spare budget can keep;
- is multiplied by **1/0.85** while more than one county is above that number.

On the confirmation's seeds, the earlier design averted **20.1 points less of all infections** than NatureSwarm and **4.5 points less of the variant**, though **7.0 points more** of the variant with 16 counties, where the budget is tight.

## Control experiments

Given the same alerts, the detection program averted 0.6 points more of the variant than NatureSwarm: "the alerts carry the gain, and a central program that reads every county runs them as well." State coordinators given the alerts still averted 39.3 points [+32.7, +48.4] less of the variant than NatureSwarm, because they spent the budget early on counties without the variant. NatureSwarm's leads held on three more seeds.

Paired differences in infections averted (points), with 95% bootstrap intervals over units of model and seed, each averaged over sizes. The first two rows hold the three registered tests (all six units positive in each); the other rows are descriptive. Blank, not reported.

| Seeds 400 to 402, 16 to 1,024 counties (6 units) | Variant | All infections |
|---|---|---|
| NatureSwarm minus state coordinator | +43.8 [+35.0, +52.5] | +17.4 [+14.8, +19.4] |
| NatureSwarm minus detection program | +11.9 [+9.9, +14.2] | |
| NatureSwarm minus detection program with general alerts | −0.6 [−1.3, −0.03] | −1.0 [−1.4, −0.5] |
| NatureSwarm minus its mechanisms with teams placed by the detection program | +1.3 [+0.3, +2.2] | −1.6 [−2.0, −1.1] |
| State coordinator with general alerts minus state coordinator | +4.5 [−1.1, +9.9] | +6.4 [+5.4, +7.4] |
| NatureSwarm minus state coordinator with general alerts | +39.3 [+32.7, +48.4] | +10.9 [+8.0, +13.4] |

| Seeds 400 to 405, 16 to 256 counties (12 units) | Variant | All infections |
|---|---|---|
| NatureSwarm minus state coordinator | +43.2 [+37.4, +49.1] | +15.4 [+13.6, +17.1] |
| NatureSwarm minus detection program | +10.1 [+7.7, +12.5] | |

Means over 16 to 1,024 counties and seeds 400 to 402: reductions against no action (%), alert-days used by day 30 (% of the season's budget), share of variant infections in counties under an alert (%) and share of alert-days in counties with evidence of the variant (%).

| Design | Variant | All | Used by day 30 | Variant under alert | Alert-days with evidence |
|---|---|---|---|---|---|
| Detection program | 66.4 | 24.1 | 5 | 55.7 | 80.7 |
| Detection program with general alerts | 79.0 | 49.3 | 27 | 54.4 | 41.6 |
| NatureSwarm's mechanisms, teams placed by the detection program | 77.1 | 49.9 | 30 | 34.6 | 28.0 |
| NatureSwarm, Gemini 2.5 Flash-Lite | 78.8 | 48.6 | 28 | 34.8 | 29.9 |
| State coordinator, Gemini 2.5 Flash-Lite | 43.0 | 33.4 | 66 | 10.7 | 5.1 |
| State coordinator with general alerts, Gemini 2.5 Flash-Lite | 46.1 | 40.6 | 77 | 3.9 | 2.1 |
| NatureSwarm, Gemini 3.1 Flash-Lite | 78.0 | 48.1 | 28 | 33.6 | 27.9 |
| State coordinator, Gemini 3.1 Flash-Lite | 26.2 | 28.5 | 89 | 0.4 | 0.8 |
| State coordinator with general alerts, Gemini 3.1 Flash-Lite | 32.0 | 34.2 | 91 | 0.3 | 1.4 |

## Automated choice of the mechanisms

Would a search find this design? Without a model, the authors compared **104 combinations** of its alert mechanisms on the Houston region. They varied:

- the calls, to 0, 1, 2 or 4 partners and a further hop;
- the general alerts: off, on cases per 100,000 or on counts of cases, with pacing by the budget and three reserves.

All ten best raised general alerts on counts of cases paced by the budget, like the confirmed design, which ranked **20**.

## Earlier registered studies (last table)

The first study supported none of the predictions on the number of counties, a reporting backlog and weekly reports; when the state's reports stopped, NatureSwarm led the coordinator by **44.3 points [23.2, 65.4]**.

The Dallas-region tables report reductions against no action, means over seeds (first study's Eva-style allocator: seeds 200 to 205); blank, not run. In the first study (seeds 200 to 202), for example, variant infections averted at 16 / 32 / 64 / 256 / 1,024 counties were: Oracle (sees true infections) 51 / 85 / 91 / 94 / 94; Detection program 31 / 61 / 70 / 77 / 79; NatureSwarm (alerts decided by the county models, Gemini 2.5 Flash-Lite) 36 / 47 / 56 / 55 / 60; NatureSwarm, Gemini 3.1 Flash-Lite 40 / 64 / 58 / 70 / 63. In the second study (seeds 300 to 302), NatureSwarm without general alerts averted, for Gemini 2.5 Flash-Lite, 45 / 66 / 79 / 78 / 75 of the variant and 25 / 27 / 28 / 22 / 13 of all infections, and for Gemini 3.1 Flash-Lite, 56 / 69 / 74 / 82 / 81 of the variant and 27 / 26 / 25 / 22 / 14 of all infections.

Definitions given under that table: evidence mechanism — alerts take effect only on a county's own findings or a quorum of two commuting partners; partners' board — a county reads only its commuting partners' reports of the day before; EARS — US health agencies' aberration alarms [4].

## Supplementary Note 14: A message board without a central organizer

A message board that every agent posts to and reads, with no central organizer, is common in LLM multi-agent systems (Methods M2). It tests whether reading every report is enough when each agent decides for itself. The comparisons and predictions were registered before the test episodes; NatureEnv's board is in Supplementary Note 2.

### Team size

A board drone's prompt grew **6.1-fold** from 8 to 128 drones, short of the eightfold predicted. The board's rescues fell by **2.6 points per doubling [0.9, 4.0]**, against **8.4** for the central coordinator and **0.6** for NatureSwarm. With 128 drones the board rescued **68.1%** of victims and NatureSwarm **81.6%** (means of the two models), a paired difference of **13.6 points [10.4, 17.2]**.

Selected victims rescued (%) and prompt tokens (Gemini 2.5 Flash-Lite unless noted). Means over the simple and the complex district world and seeds 0 to 2 (1,024 drones: simple world, seed 0 only); [a] mean of the two worlds, as in Fig. 2f; blank, not run or not reported. gpt-oss 20B ran no board.

| Design (drones) | 8 | 16 | 32 | 64 | 128 | 256 | 512 | 1,024 | 1,024 [a] |
|---|---|---|---|---|---|---|---|---|---|
| Message board, Gemini 2.5 Flash-Lite | 80.6 | 81.8 | 74.1 | 69.4 | 73.5 | 75.3 | 75.3 | 66.0 | 70.8 |
| NatureSwarm, Gemini 2.5 Flash-Lite | 77.3 | 87.5 | 80.3 | 83.5 | 82.5 | 83.6 | 82.1 | 75.5 | 81.4 |
| Central coordinator, Gemini 2.5 Flash-Lite | 87.7 | 69.8 | 67.8 | 58.3 | 50.9 | | | | |
| Message board, Gemini 3.1 Flash-Lite | 71.8 | 70.4 | 63.7 | 62.9 | 62.6 | | | | |
| NatureSwarm, Gemini 3.1 Flash-Lite | 86.6 | 84.8 | 80.6 | 78.6 | 80.8 | | | | |
| Central coordinator, Gemini 3.1 Flash-Lite | 88.2 | 85.2 | 71.4 | 63.0 | 58.0 | | | | |
| Central coordinator, gpt-oss 20B | 74.3 | 63.9 | 51.9 | 27.6 | 15.0 | | | | |

Prompt tokens per call (Gemini 2.5 Flash-Lite) grew from 1,041 for the message board at 8 drones to 48,458 at 128 drones, against 1,214 to 1,614 for NatureSwarm over the same sizes. List price of an episode (US$, Gemini 2.5 Flash-Lite) at 8 / 32 / 128 drones was $0.73 / $9.61 / $37.62 for the board and $0.24 / $0.97 / $1.94 for NatureSwarm.

### Disruptions and Gemini 4 Argon

Relayed by the drones' radios, the board kept working when the base fell silent and lost little, yet it trailed NatureSwarm by **4.2 to 10.1 points** in the four 8-drone missions, with and without a disruption. Run by Gemini 4 Argon with 32 to 128 drones, it rescued **11.3 points [2.2, 21.9] fewer** than Argon's NatureSwarm and **15.6 points [7.6, 25.6] fewer** than its central coordinator, averaged over sizes.

Victims rescued (%), eight drones, means of Gemini 2.5 Flash-Lite and Gemini 3.1 Flash-Lite:

| Design | Message board | Central coordinator | NatureSwarm |
|---|---|---|---|
| No failure | 81.6 | 89.6 | 89.2 |
| Base silent | 80.6 | 74.0 | 90.6 |
| Radio loss | 78.8 | 70.8 | 83.0 |
| False reports | 77.8 | 81.9 | 83.3 |

With Gemini 4 Argon, victims rescued (%) with episode list price (US$) in brackets — simple world, 32 drones: board 68.5 ($1.98), central coordinator 97.7 ($0.30), NatureSwarm 95.4 ($1.66); simple world, 128 drones: board 75.9 ($21.27), central coordinator 95.0 ($0.89), NatureSwarm 90.8 ($7.00); complex world, 128 drones: board 71.1 ($24.14), central coordinator 76.1 ($0.98), NatureSwarm 69.4 ($6.50).

### Where drones went

The herding predicted — onto sites that already had enough drones on the way — appeared only with Gemini 3.1 Flash-Lite (at 128 drones, choices of such sites: board 40%, central coordinator 51%, NatureSwarm 30%; Gemini 2.5 Flash-Lite: 31 / 33 / 33).

Afterwards, board drones chased sites that others posted, **28%** of them in other districts against **14%** for NatureSwarm (128 drones, means of the two Flash-Lite models). By the end they had searched **76%** of the area against **92%**; Argon's board drones searched **85%** against **93%** for its NatureSwarm and **97%** for its central coordinator.

### PandemicEnv

With 256 counties NatureSwarm averted **72.0 points [66.0, 78.6]** more of the variant's infections than the board, and with 1,024 counties, run by Gemini 2.5 Flash-Lite only, **53.8 points [49.6, 56.7]** more. After the runs, with 256 counties **92%** of the board's alerts went to counties without the variant, against **48%** under NatureSwarm.

PandemicEnv, Dallas region, seeds 400 to 402 (confirmation of Supplementary Note 13; Fig. 2h): variant infections averted against no action (%).

| Model | Design | 16 | 32 | 64 | 256 | 1,024 |
|---|---|---|---|---|---|---|
| Gemini 2.5 Flash-Lite | Message board | 34.9 | 35.0 | 35.3 | 18.9 | 39.9 |
| Gemini 2.5 Flash-Lite | NatureSwarm | 55.6 | 72.2 | 85.2 | 87.2 | 93.6 |
| Gemini 2.5 Flash-Lite | State coordinator | 21.4 | 43.1 | 44.5 | 60.0 | 45.9 |
| Gemini 3.1 Flash-Lite | Message board | 37.2 | 33.7 | 40.2 | 12.2 | |
| Gemini 3.1 Flash-Lite | NatureSwarm | 50.5 | 73.2 | 84.0 | 87.9 | 94.4 |
| Gemini 3.1 Flash-Lite | State coordinator | 11.1 | 32.2 | 41.2 | 20.0 | 26.4 |
| No model | Detection program | 32.0 | 66.7 | 75.4 | 76.9 | 81.2 |

## Supplementary Note 15: A text task and hospital transfers

The coordinator's decline might be peculiar to drones searching an area. In two tasks without drones, a centre deciding for every agent in one reply also fell behind agents deciding for themselves as their number grew.

### Text task

Agents sit on a ring (*N* = 4 to 64), and each answers one theft case among four suspects. Without the generator's cues, a coordinator answering every case in one reply fell from **84.0% correct with 4 agents to 28.7% with 64** (means of the three smaller models; Supplementary Figs 15 and 27), or **14.8 points per doubling (95% CI 13.4 to 16.2)**. Neighbour exchange, in which code passes every document two steps along the ring, stayed near **78% from 8 agents on** and with 64 agents answered **49.0 points more cases correctly (CI 43.4 to 54.0**; Supplementary Table 14, row 12).

### Hospital transfers

In PandemicEnv's second task (Methods M1), a transfer centre reads every hospital's report of the day before and the requests of hospitals at 95% of their beds or more, and orders all transfers in one call. Under NatureSwarm, each such hospital decides from records that its six nearest hospitals pass on each evening, and records older than four days fade; on a message board, it reads the reports of every hospital within range.

As predicted, the centre's overflow minus that of NatureSwarm rose by **+0.187 patient-days per 100 beds per day with each doubling of the network (95% CI +0.084 to +0.298)**, positive in all six combinations of region and model. Argon's transfer centre kept up, with as little overflow as the smaller models' designs or less (last column of the source table). Overflow is patient-days above bed capacity per 100 beds per day (lower is better), for hospitals around the largest hospital of Arizona (AZ), California (CA) and Texas (TX); no-model columns are means of seeds 0 to 2, model-run designs used seed 0.

## Supplementary Note 16: Scope of the study and existing benchmarks

The authors built their own test beds because none of the eleven benchmarks checked combines teams of hundreds of agents, a switch between a coordinator and neighbour-only designs, a coordinator or links that fail during an episode and a clock that runs during model calls (Supplementary Table 16). RescueEnv takes its setting, drones that search for victims as a fire spreads, from CREW-Wildfire [5] and its extension by ORCH [6].

**Tasks.** The test beds are simulated, PandemicEnv on public data and published models, and the text task is synthetic; no physical robots were flown. Every agent of an episode used the same model, except under the coordinator leases (Supplementary Note 6). The main scaling grids favour district-local designs, because each district's work stays within it; the shared-area and coupled worlds add work that crosses districts (Supplementary Notes 3 and 10).

**Budgets.** Calls and tokens per episode were not equalized across designs (Supplementary Table 13b), except in a 128-drone control that gave the coordinator the drones' budget (Supplementary Note 3).

**Real time.** The real-time simulation lets all of a team's calls run at once, which could favour decentralized teams; with at most four calls in flight per team, NatureSwarm still led (Fig. 6d, open markers; Supplementary Note 9).

**Covers:** General alerts and control experiments (PandemicEnv confirmation, seeds 400–402 and 400–405), automated choice of mechanisms, earlier registered studies (Dallas region), Supplementary Note 14 (message board without a central organizer: team size, disruptions and Gemini 4 Argon, where drones went, PandemicEnv), Supplementary Note 15 (text task and hospital transfers), and Supplementary Note 16 (scope of the study and existing benchmarks) — NatureSwarm pp. 56–60.
