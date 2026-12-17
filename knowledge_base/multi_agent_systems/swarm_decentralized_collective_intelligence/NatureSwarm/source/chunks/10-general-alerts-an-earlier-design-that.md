# **General** **alerts.** An earlier design that

**General** **alerts.** An earlier design that raised alerts only on evidence of the variant averted more of the variant
than the state coordinator but 10.2 points [7.7, 13.1] less of all infections (last table, second study; Supplementary
Fig. 29). An alert cuts the onward spread of the cases a county has found, so it buys most where cases are many.
Under **NatureSwarm**, a county without an alert therefore raises a 14-day general alert once its reported cases of the
last 7 days reach _θ_ exp(0.5 _zc_ ), with _zc_ drawn once per episode for each county [3] . The level _θ_ starts at 300 and is
multiplied by 0.85 each day while fewer counties are under a general alert than the spare budget can keep, and by
1/0.85 while more than one above it. On the confirmation’s seeds the earlier design averted 20.1 points less of all
infections than **NatureSwarm** and 4.5 points less of the variant, though 7.0 points more of it with 16 counties, where
the budget is tight.

**Control** **experiments.** **NatureSwarm** ’s gain over the detection program could come from its county models or
its general alerts. Given the same alerts, the program averted 0.6 points more of the variant than **NatureSwarm**
(next two tables): the alerts carry the gain, and a central program that reads every county runs them as well. State
coordinators given the alerts still averted 39.3 points [+32.7, +48.4] less of the variant than **NatureSwarm**, because
they spent the budget early on counties without the variant. **NatureSwarm** ’s leads held on three more seeds.

Paired difference (points) Variant All infections

_Seeds 400 to 402, 16 to 1,024 counties (6 units)_
**NatureSwarm** minus state coordinator +43.8 [+35.0, +52.5] +17.4 [+14.8, +19.4]
**NatureSwarm** minus detection program +11.9 [+9.9, +14.2]
**NatureSwarm** minus detection program with general alerts _−_ 0.6 [ _−_ 1.3, _−_ 0.03] _−_ 1.0 [ _−_ 1.4, _−_ 0.5]
**NatureSwarm** minus its mechanisms with teams placed by the detection program +1.3 [+0.3, +2.2] _−_ 1.6 [ _−_ 2.0, _−_ 1.1]
State coordinator with general alerts minus state coordinator +4.5 [ _−_ 1.1, +9.9] +6.4 [+5.4, +7.4]
**NatureSwarm** minus state coordinator with general alerts +39.3 [+32.7, +48.4] +10.9 [+8.0, +13.4]

_Seeds 400 to 405, 16 to 256 counties (12 units)_
**NatureSwarm** minus state coordinator +43.2 [+37.4, +49.1] +15.4 [+13.6, +17.1]
**NatureSwarm** minus detection program +10.1 [+7.7, +12.5]

_Paired differences in infections averted (points), with 95% bootstrap intervals over units of model and seed, each averaged over_
_sizes._ _The first two rows hold the three registered tests (all six units positive in each); the other rows are descriptive._ _Blank, not_
_reported._

**NatureSwarm** 56

Design Variant All Used by

day 30

Variant

under

alert

Alertdays with

evidence

Detection program 66.4 24.1 5 55.7 80.7
Detection program with general alerts 79.0 49.3 27 54.4 41.6
**NatureSwarm** ’s mechanisms, teams placed by the detection program 77.1 49.9 30 34.6 28.0
**NatureSwarm**, Gemini 2.5 Flash-Lite 78.8 48.6 28 34.8 29.9
State coordinator, Gemini 2.5 Flash-Lite 43.0 33.4 66 10.7 5.1
State coordinator with general alerts, Gemini 2.5 Flash-Lite 46.1 40.6 77 3.9 2.1
**NatureSwarm**, Gemini 3.1 Flash-Lite 78.0 48.1 28 33.6 27.9
State coordinator, Gemini 3.1 Flash-Lite 26.2 28.5 89 0.4 0.8
State coordinator with general alerts, Gemini 3.1 Flash-Lite 32.0 34.2 91 0.3 1.4

_Means over 16 to 1,024 counties and seeds 400 to 402:_ _reductions against no action (%),_ _alert-days used by day 30 (% of the_
_season’s budget), share of variant infections in counties under an alert (%) and share of alert-days in counties with evidence of_
_the variant (%)._

**Automated** **choice** **of** **the** **mechanisms.** Would a search find this design? Without a model, we compared 104
combinations of its alert mechanisms on the Houston region. They varied the calls, to 0, 1, 2 or 4 partners and a
further hop, and the general alerts: off, on cases per 100,000 or on counts of cases, with pacing by the budget and
three reserves. All ten best raised general alerts on counts of cases paced by the budget, like the confirmed design,
which ranked 20.

**Earlier registered studies (last table).** The first study supported none of our predictions on the number of counties, a reporting backlog and weekly reports; when the state’s reports stopped, **NatureSwarm** led the coordinator by
44.3 points [23.2, 65.4].

Variant infections averted (%) All infections averted (%)

Design (counties) 16 32 64 256 1,024 16 32 64 256 1,024

_First study (seeds 200 to 202)_
Oracle (sees true infections) 51 85 91 94 94 29 46 38 37 18
Detection program 31 61 70 77 79 14 28 26 23 18
Eva-style allocator 23 46 50 64 66 9 16 12 8 5
Threshold program 0 8 5 18 20 4 11 28 35 37
EARS program 6 13 10 9 22 4 7 7 5 10
State coordinator, Gemini 2.5 Flash-Lite 28 33 37 61 35 30 36 37 40 30
**NatureSwarm**, alerts decided by the county 36 47 56 55 60 17 21 16 11 8
models, Gemini 2.5 Flash-Lite

State coordinator with **NatureSwarm** ’s evidence
mechanism, Gemini 2.5 Flash-Lite

47 64 59 54 53 21 26 14 11 6

Partners’ board, Gemini 2.5 Flash-Lite 13 34 18 21 13 25 31 27 35 36
State coordinator, Gemini 3.1 Flash-Lite 18 16 _−_ 10 23 _−_ 13 26 23 30 33 27
**NatureSwarm**, alerts decided by the county 40 64 58 70 63 23 29 17 17 12
models, Gemini 3.1 Flash-Lite

State coordinator with **NatureSwarm** ’s evidence
mechanism, Gemini 3.1 Flash-Lite

43 66 63 55 62 20 30 20 11 7

State coordinator, Gemini 4 Argon 80 89 36 39

_Second study (seeds 300 to 302)_
Oracle (sees true infections) 50 80 95 96 96 26 40 34 32 15
Detection program 31 52 76 80 80 11 21 26 23 15
Eva-style allocator 15 24 48 58 71 5 6 10 8 5
**NatureSwarm** without general alerts, Gemini 2.5 45 66 79 78 75 25 27 28 22 13
Flash-Lite

State coordinator, Gemini 2.5 Flash-Lite 38 25 48 66 52 33 33 38 41 33
**NatureSwarm** without general alerts, Gemini 3.1 56 69 74 82 81 27 26 25 22 14
Flash-Lite

State coordinator, Gemini 3.1 Flash-Lite 4 4 57 48 12 21 24 40 37 31

_Earlier_ _studies,_ _Dallas_ _region:_ _reductions_ _against_ _no_ _action,_ _means_ _over_ _seeds_ _(first_ _study’s_ _Eva-style_ _allocator:_ _seeds_ _200_ _to_
_205);_ _blank,_ _not_ _run._ _Evidence_ _mechanism:_ _alerts_ _take_ _effect_ _only_ _on_ _a_ _county’s_ _own_ _findings_ _or_ _a_ _quorum_ _of_ _two_ _commuting_
_partners._ _Partners’_ _board:_ _a_ _county_ _reads_ _only_ _its_ _commuting_ _partners’_ _reports_ _of_ _the_ _day_ _before._ _EARS:_ _US_ _health_ _agencies’_
_aberration alarms_ _[4]_ _._

**NatureSwarm** 57

**Supplementary Note 14:** **A message board without a central organizer**

A message board that every agent posts to and reads, with no central organizer, is common in LLM multi-agent
systems (Methods M2). Such a board tests whether reading every report is enough when each agent decides for itself.
We registered the comparisons and predictions before the test episodes; NatureEnv’s board is in Supplementary
Note 2.

**Team** **size.** A board drone’s prompt grew 6.1-fold from 8 to 128 drones, short of the eightfold we had predicted. The board’s rescues fell by 2.6 points per doubling [0.9, 4.0], against 8.4 for the central coordinator and 0.6 for
**NatureSwarm** (table below). With 128 drones the board rescued 68.1% of victims and **NatureSwarm** 81.6% (means
of the two models), a paired difference of 13.6 points [10.4, 17.2].

Design (drones) 8 16 32 64 128 256 512 1,024 1,024 [a]

_Victims rescued (%), Gemini 2.5 Flash-Lite_
Message board 80.6 81.8 74.1 69.4 73.5 75.3 75.3 66.0 70.8
Message board, 30 newest posts 65.5 75.4 69.0
**NatureSwarm** 77.3 87.5 80.3 83.5 82.5 83.6 82.1 75.5 81.4
**NatureSwarm**, network-wide sharing 83.8 77.3 78.8 68.4 68.7
Response-threshold drones 81.5 83.9 81.4 84.3 82.5 81.2 81.2 75.4
Central coordinator 87.7 69.8 67.8 58.3 50.9

_Victims rescued (%), Gemini 3.1 Flash-Lite_
Message board 71.8 70.4 63.7 62.9 62.6
**NatureSwarm** 86.6 84.8 80.6 78.6 80.8
**NatureSwarm**, network-wide sharing 87.7 85.8 80.6 72.5 71.9
Response-threshold drones 77.8 79.7 79.7 79.1 78.4
Central coordinator 88.2 85.2 71.4 63.0 58.0

_Victims rescued (%), gpt-oss 20B_
**NatureSwarm** 78.9 80.4 76.3 73.2 72.9
Response-threshold drones 87.5 79.2 76.9 75.9 76.7
Central coordinator 74.3 63.9 51.9 27.6 15.0

_Prompt tokens per call, Gemini 2.5 Flash-Lite_
Message board 1,041 6,358 11,972 23,524 48,458 47,618
Message board, 30 newest posts 2,622 2,622 2,761
**NatureSwarm** 1,214 1,580 1,587 1,607 1,614
Response-threshold drones 1,188 1,194 1,193 1,204

_List price of an episode (US$), Gemini 2.5 Flash-Lite_
Message board 0.73 2.66 9.61 37.68 37.62
Message board, 30 newest posts 0.31 0.64 2.47
**NatureSwarm** 0.24 0.48 0.97 1.83 1.94
Response-threshold drones 0.17 0.34 0.71 1.34

_Means over the simple and the complex district world and seeds 0 to 2 (1,024 drones:_ _simple world, seed 0 only; cells are means_
_over_ _episodes)._ _[a]_ _Mean_ _of_ _the_ _two_ _worlds,_ _as_ _in_ _Fig._ _2f._ _Board_ _with_ _the_ _30_ _newest_ _posts:_ _drones_ _read_ _only_ _these_ _(128_ _drones:_
_complex world only)._ _gpt-oss 20B ran no board; its rows are those of Fig. 3f._ _Blank, not run or not reported._

**Disruptions** **and** **Gemini** **4** **Argon.** Relayed by the drones’ radios, the board kept working when the base fell
silent and lost little, yet it trailed **NatureSwarm** by 4.2 to 10.1 points in the four 8-drone missions, with and without
a disruption (table below). Run by Gemini 4 Argon with 32 to 128 drones, it rescued 11.3 points [2.2, 21.9] fewer than
Argon’s **NatureSwarm** and 15.6 points [7.6, 25.6] fewer than its central coordinator, averaged over sizes.

**Where** **drones** **went.** The herding we had predicted, onto sites that already had enough drones on the way,
appeared only with Gemini 3.1 Flash-Lite. Afterwards we found that board drones chased sites that others posted,
28% of them in other districts against 14% for **NatureSwarm** . By the end they had searched 76% of the area against
92%, and Argon’s board drones 85% against 93% for its **NatureSwarm** and 97% for its central coordinator.

**NatureSwarm** 58

Message board Central coordinator **NatureSwarm**

_Victims rescued (%), eight drones, means of Gemini 2.5 Flash-Lite and Gemini 3.1 Flash-Lite_
No failure 81.6 89.6 89.2
Base silent 80.6 74.0 90.6
Radio loss 78.8 70.8 83.0
False reports 77.8 81.9 83.3

_Victims rescued (%), Gemini 4 Argon, with the list price of an episode (US$) in brackets_
Simple world, 32 drones 68.5 (1.98) 97.7 (0.30) 95.4 (1.66)
Simple world, 64 drones 70.1 (6.07) 96.8 (0.49) 94.4 (3.56)
Simple world, 128 drones 75.9 (21.27) 95.0 (0.89) 90.8 (7.00)
Complex world, 32 drones 68.4 (2.24) 75.3 (0.31) 72.9 (1.61)
Complex world, 64 drones 69.4 (6.59) 76.4 (0.51) 68.9 (3.31)
Complex world, 128 drones 71.1 (24.14) 76.1 (0.98) 69.4 (6.50)

_Choices of sites whose victims already had enough drones on the way (%), 128 drones_
Gemini 2.5 Flash-Lite 31 33 33
Gemini 3.1 Flash-Lite 40 51 30

_Analyses made after the runs (%):_ _128 drones, means of the two Flash-Lite models_
Choices of sites in other districts 28 14
Area searched by the end 76 92

_Analyses made after the runs (%):_ _Gemini 4 Argon, means over worlds and sizes_
Choices of sites in other districts 5 16 7
Area searched by the end 85 97 93

_Eight-drone missions:_ _those of Fig. 6a on seeds 710 to 717, from which the values marked § in Fig. 6b derive._ _Argon:_ _simple and_
_complex district worlds, seeds 0 to 2 (two seeds for its_ _**NatureSwarm**_ _in the simple world with 128 drones)._ _Choices:_ _shares of_
_site choices or, for the central coordinator, of orders._ _Blank, not reported._

**PandemicEnv.** With 256 counties **NatureSwarm** averted 72.0 points [66.0, 78.6] more of the variant’s infections
than the board, and with 1,024 counties, run by Gemini 2.5 Flash-Lite only, 53.8 points [49.6, 56.7] more. After the
runs we found that with 256 counties 92% of the board’s alerts went to counties without the variant, against 48%
under **NatureSwarm** .

Model Design 16 32 64 256 1,024

Gemini 2.5 Flash-Lite Message board 34.9 35.0 35.3 18.9 39.9
**NatureSwarm** 55.6 72.2 85.2 87.2 93.6
State coordinator 21.4 43.1 44.5 60.0 45.9
Gemini 3.1 Flash-Lite Message board 37.2 33.7 40.2 12.2
**NatureSwarm** 50.5 73.2 84.0 87.9 94.4
State coordinator 11.1 32.2 41.2 20.0 26.4
No model Detection program 32.0 66.7 75.4 76.9 81.2

_PandemicEnv by number of counties:_ _infections with the variant averted against no action (%), Dallas region, seeds 400 to 402_
_(the confirmation of Supplementary Note 13; Fig. 2h)._ _Blank, not run:_ _Gemini 3.1 Flash-Lite’s board ran up to 256 counties._

**Supplementary Note 15:** **A text task and hospital transfers**

The coordinator’s decline might be peculiar to drones searching an area. In two tasks without drones, a centre
deciding for every agent in one reply also fell behind agents deciding for themselves as their number grew.

**Text task.** Agents sit on a ring ( _N_ = 4 to 64), and each answers one theft case among four suspects. Without the
generator’s cues, a coordinator answering every case in one reply fell from 84.0% correct with 4 agents to 28.7% with
64 (means of the three smaller models; Supplementary Figs 15 and 27), or 14.8 points per doubling (95% CI 13.4 to
16.2). Neighbour exchange, in which code passes every document two steps along the ring, stayed near 78% from
8 agents on and with 64 agents answered 49.0 points more cases correctly (CI 43.4 to 54.0; Supplementary Table 14,
row 12).

**Hospital transfers.** In PandemicEnv’s second task (Methods M1), a transfer centre reads every hospital’s report
of the day before and the requests of hospitals at 95% of their beds or more, and orders all transfers in one call.
Under **NatureSwarm**, each such hospital decides from records that its six nearest hospitals pass on each evening,
and records older than four days fade; on a message board, it reads the reports of every hospital within range. As
predicted, the centre’s overflow minus that of **NatureSwarm** rose by +0.187 patient-days per 100 beds per day with

**NatureSwarm** 59

each doubling of the network (95% CI +0.084 to +0.298), positive in all six combinations of region and model (table
below). Argon’s transfer centre kept up, with as little overflow as the smaller models’ designs or less (last column).

Linear Gemini 2.5 Flash-Lite Gemini 3.1 Flash-Lite Argon
Region, hospitals None Nearest program Centre Board **NatureSwarm** Centre **NatureSwarm** centre

AZ 16 4.61 1.71 2.22 2.71 2.08 1.89 1.90 1.85     AZ 64 5.19 1.37 1.69 2.03 2.07 1.89 1.73 0.99     AZ 256 5.97 4.17 1.94 5.06 2.97 2.97 2.37 1.43 1.26
AZ 1,024 3.96 0.51 0.26 3.36 0.77 0.93 1.22 0.58 0.28
CA 16 1.76 0.00 0.01 0.14 0.01 0.01 0.01 0.02     CA 64 4.80 0.94 0.89 1.61 1.40 1.49 0.93 0.70     CA 256 5.03 1.15 0.87 3.80 1.88 2.00 1.01 0.53 0.32
CA 1,024 3.25 0.33 0.28 2.52 0.33 0.41 0.66 0.29 0.29
TX 16 13.36 11.67 11.69 12.19 11.67 11.55 11.58 11.48     TX 64 13.07 11.11 10.24 10.49 10.49 10.32 10.20 10.16     TX 256 7.28 5.12 3.44 6.42 4.26 4.56 4.45 3.99     TX 1,024 3.69 2.01 0.98 3.01 1.26 1.50 1.58 1.46      

_Overflow:_ _patient-days_ _above_ _bed_ _capacity_ _per_ _100_ _beds_ _per_ _day_ _(lower_ _is_ _better),_ _for_ _hospitals_ _around_ _the_ _largest_ _hospital_ _of_
_Arizona (AZ),_ _California_ _(CA)_ _and_ _Texas_ _(TX)._ _The_ _three_ _columns without a_ _model are means_ _of seeds 0_ _to 2;_ _designs_ _run by_
_models used seed 0._

**Supplementary Note 16:** **Scope of the study and existing benchmarks**

We built our own test beds because none of the eleven benchmarks we checked combines teams of hundreds of
agents, a switch between a coordinator and neighbour-only designs, a coordinator or links that fail during an episode
and a clock that runs during model calls (Supplementary Table 16). RescueEnv takes its setting, drones that search
for victims as a fire spreads, from CREW-Wildfire [5] and its extension by ORCH [6] .

**Tasks.** The test beds are simulated, PandemicEnv on public data and published models, and the text task is synthetic; no physical robots were flown. Every agent of an episode used the same model, except under the coordinator
leases (Supplementary Note 6). The main scaling grids favour district-local designs, because each district’s work
stays within it; the shared-area and coupled worlds add work that crosses districts (Supplementary Notes 3 and 10).

**Budgets.** Calls and tokens per episode were not equalized across designs (Supplementary Table 13b), except in a
128-drone control that gave the coordinator the drones’ budget (Supplementary Note 3).

**Real time.** The real-time simulation lets all of a team’s calls run at once, which could favour decentralized teams;
with at most four calls in flight per team, **NatureSwarm** still led (Fig. 6d, open markers; Supplementary Note 9).

**NatureSwarm** 60
