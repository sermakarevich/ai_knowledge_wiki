> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 9 Evolution, orders, text task, atlas and PandemicEnv
**In one sentence:** Section 9 shows whole-team evolution dropping smaller models' coordinators, coordinator orders crossing districts and bundling many orders per call, and the quantified atlas and natural-collective mechanisms behind NatureSwarm — capped by NatureSwarm leading its coordinators in PandemicEnv at every county count from 16 to 1,024.

## Key points
- Whole-team evolution ran populations of ten team designs, kept the best half and filled the rest with mutants; Supplementary Fig. 25 is titled "Whole-team evolution dropped smaller models' coordinators" and tracks coordinator-genome shares (violet) from start to end, including labels "50→10%" and "50→0%".
- Evolution was tested beyond the training seeds: the mean winner minus the coordinator was evaluated on new seeds over five new populations each of evolution and random search, with a separate 16-drone frontier-model panel (two populations per model) and a 64-drone new-seed panel reporting prompt tokens per drone call.
- With 128 drones in 16 districts across four quadrants, the coordinator's site assignments crossed district boundaries — the shares by distance are labelled 47%, 25% and 28% for same district, next district and two-or-more-away — whereas Neighbour-only NatureSwarm is labelled 75% same-district, and coordinator orders per call grow with team size (axes at 8, 32, 128 and 512 drones) while a NatureSwarm drone "decides for itself alone".
- In the text task, ring agents each answer one theft case from six documents split in pairs between the case's agent and its two neighbours, except in about a quarter of cases where one pair lies *N*/2 − 1 steps away; neighbour exchange passes documents along the ring, evidence-threshold agents read farther until sure, and the board lets every agent read all documents.
- The atlas (Supplementary Fig. 28) scores every design as its score minus the coordinator's under the same condition, models and seeds: Ant design is shown as 8/10 conditions run and Flock design as 8/10, while Wolf-pack, Fish-school, Slime-mould and Firefly designs are each shown as 5/8, with many negative cells alongside positives such as Flock +34.2 and Ant +17.2.
- Supplementary Table 19 quantifies the natural mechanisms behind the designs — quorum sensing +35.1 (95% CI 28.6 to 42.2, lying scouts), response thresholds +37.9 (CI 34.9 to 40.5, 128 drones, smaller models), unloading delay +16.8 (CI 13.0 to 20.6, lost contact, 8 drones) and artificial selection +17.4 (CI 14.2 to 21.0, 64 drones, five generations keeping the better half).
- In PandemicEnv, a recorded day 40 with 256 counties around Dallas (NatureSwarm without general alerts, Gemini 3.1 Flash-Lite, seed 300) has each county with a finding call its commuting partners and pool evidence before its own model places teams, and panel labels list NatureSwarm at 81% (Gemini 3.1 Flash-Lite) and 75% (Gemini 2.5 Flash-Lite) against coordinators at 12% and 52%, a no-model detection program at 80%, a published allocator at 71%, and "sees true infections" at 96%.

---
## Evolution studies — Supplementary Fig. 25

The section opens by collecting "the full figure of the evolution studies (Supplementary Fig. 25), where the coordinator's orders went (Supplementary Fig. 26), the text task (Supplementary Fig. 27), every design set against the coordinator (Supplementary Fig. 28), the mechanisms of natural collectives with what each did for our teams (Supplementary Table 19), and one recorded day of PandemicEnv (Supplementary Fig. 29)".

Supplementary Fig. 25 is titled "**Whole-team evolution dropped smaller models' coordinators.**" Its panels are:

- **a, Search loop:** ten team designs (violet, coordinator; pink, NatureSwarm; grey, other) run the mission; "the best half is kept and mutants fill up".
- **b, Genomes by generation and kind** in each population of ten, also drawn in Fig. 5c — Gemini 2.5 Flash-Lite in three settings and Gemini 3.1 Flash-Lite in one, with NatureSwarm split by relay type; violet shows the share of coordinator genomes at start and end. Figure labels include "50→10%" and "50→0%", the 8-drone Gemini 2.5 Flash-Lite setting is marked "base fails", and the 64-drone Gemini 3.1 Flash-Lite setting is labelled.
- **c, Coordinator genomes with 16 drones,** two populations per model (filled and open markers; dotted line, start).
- **d, Mean winner minus the coordinator on new seeds,** five new populations each of evolution and random search.
- **e, Designs with 64 drones on new seeds** (data of Fig. 5d); dots are drones, the triangle is the base station, and the right side shows prompt tokens per drone call.
- **f, Final frequency of each cooperative gene** in NatureSwarm drones under four kinds of selection, in costless and costly worlds (circles, runs; dotted line, start); hatched diamonds are evolved winners.

Lines are 95% confidence intervals over new seeds (panels **d**, **e**) or runs (panel **f**), "hidden when narrower than a marker".

![Supplementary Fig. 25a — the evolution search loop](images/source-p87-1.png)

## Where the coordinator's orders went — Supplementary Fig. 26

Supplementary Fig. 26 is titled "**The coordinator's orders crossed districts and came many to a call.**"

- **a, Where drones were sent:** site assignments with 128 drones (16 districts in four quadrants — SW, NW, NE, SE), from each drone's district to the site's, and shares by distance ("same district", "next district", "two or more away"), for the coordinator and for NatureSwarm with neighbour sharing and no fading, labelled "Neighbour-only NatureSwarm". The district-share labels shown are Coordinator 47%, 25%, 28% and Neighbour-only NatureSwarm 75% (with 23% also shown), on matrix cells ranging from 0.03% to 8% (log scale).
- **b, One call, many orders:** orders per call against team size (8, 32, 128, 512 drones); "a drone decides for itself alone" in NatureSwarm.

![Supplementary Fig. 26a — where drones were sent, by district](images/source-p88-1.png)

## The text task — Supplementary Fig. 27

Supplementary Fig. 27 is titled "**The text task: accuracy against team size.**" Agents on a ring each answer one theft case whose six documents are split in pairs between the case's agent and its two neighbours, "except in about a quarter of the cases, where one pair lies *N* /2 − 1 steps away on the ring (Supplementary Note 15 and Supplementary Section 1.4)".

The designs compared across team sizes of 4, 8, 16, 32 and 64 agents are:

- **Argon's coordinator** (4 and 64 agents);
- **Coordinator, one call per case**, and **Coordinator, all cases in one call**;
- **Neighbour exchange** — passes documents along the ring;
- **Evidence threshold** — agents read farther until sure;
- **Board** — every agent reads all documents.

Thick lines are "the mean of the three smaller models"; thin lines are single models (the labels shown include Gemini 2.5 Flash-Lite, Gemini 3.1 Flash-Lite and gpt-oss 20B). Supplementary Table 14 (row 12) compares neighbour exchange with the coordinators that answered every case in one call, at 64 agents.

## The atlas: every design set against the coordinator — Supplementary Fig. 28

Supplementary Fig. 28 is titled "**Where each design beat the coordinator.**" Each cell is a design's score minus the coordinator's "under the same condition, models and seeds, in points of score or of victims rescued; outlined and bold, the 95% confidence interval excludes zero; grey, not run; dash, the design does not exist in that test bed; right, conditions run of those possible". The condition groups are headed "Small, reliable teams", "Larger teams", "Something fails" and "Calls take time", and the markers are: \* 64 drones; † Gemini 2.5 Flash-Lite's drones; ‡ the board at the base station (slow, lossy links).

Rows come from each design's own study, "so models and seeds differ between rows": the RescueEnv cells of NatureSwarm for eight drones, the disruptions and slow links from Supplementary Note 7, the message board's other cells from Supplementary Note 14 and, in NatureEnv, Fig. 3b, and the cells of NatureSwarm with a coordinator and in real time (all 20 world instances) from Supplementary Note 11. Supplementary Data 1 (sheet atlas) gives the other cells' models, seeds and source.

The animal-design rows are shown left-to-right as follows (points versus the coordinator; "—" = the design does not exist in that test bed):

| Design (mechanism) | Values shown, left to right | Conditions run |
|---|---|---|
| Ants — Ant design, "trail marks that fade" | −10.2, −14.1, −11.7, **+17.2**, +5.6, −1.1, −13.3, +0.8 | 8/10 |
| Birds — Flock design, "nearest neighbours" | −17.4, −7.8, −6.2, **+34.2**, +9.3, +0.4, −3.0, +3.2 | 8/10 |
| Wolves — Wolf-pack design, "hunting pairs" | —, −6.7, −5.6, —, +11.1, +3.7, −1.5 | 5/8 |
| Fish — Fish-school design, "move only together" | —, −13.3, −6.2, —, +4.1, +4.1, −8.5 | 5/8 |
| Slime moulds — Slime-mould design, "used links thicken" | —, −12.2, −11.7, —, +10.0, +8.9, −4.4 | 5/8 |
| Fireflies — Firefly design, "synchronized flashes" | —, −7.0, −5.6, —, +7.0, +8.1, −2.2 | 5/8 |

The fragmented condition labels in the figure include "Base silent" (annotated "*a program, no model*"), "128 drones, districts", "Lying scouts", "Real time", "32 drones, one area", "24 missions", "8 drones", "Radio loss", "Slow, lossy links" and "False reports", across RescueEnv and NatureEnv columns. The signed scale shown is "coordinator better — design better" over −40 to +40.

![Supplementary Fig. 28 — the atlas heatmap of every design against the coordinator](images/source-p89-1.png)

## Mechanisms of natural collectives — Supplementary Table 19

Supplementary Table 19 is titled "**Mechanisms of natural collectives and what each did for teams of LLM agents.**" Each row "gives one mechanism, under its name in animal-behaviour research, and the design that carried it; rows are grouped by the animals it comes from, though most occur in several". The bar gives the design's effect in points of score or of victims rescued, with its 95% confidence interval, in the registered test named in grey (for most rows the largest one): a gain over the coordinator or, for the map of searched areas, the rescues of NatureSwarm with the map minus those without it. "The right column gives a test in which the design did not lead. Dots mark the mechanisms that NatureSwarm combines." Here ◆ means another design led and ⃝ means about level. Supplementary Fig. 28 shows every design under every condition, and Supplementary Table 14 gives the estimates.

| # | Mechanism — design tested | Effect (points, test, 95% CI) | Where the design did not lead |
|---|---|---|---|
| 1 | **Bees — Quorum sensing** • Bee design: scouts inspect a site, then a quorum commits | **+35.1**, lying scouts, CI 28.6 to 42.2 | ◆ Coordinator +9.8 over the 24 missions without lying scouts |
| 2 | **Response thresholds** — Response-threshold drones take a task once the need posted by the base passes their threshold | **+37.9**, 128 drones, smaller models, CI 34.9 to 40.5 | ◆ Frontier model's coordinator, at every size to 128 drones |
| 3 | **Unloading delay** • NatureSwarm with a coordinator: drones follow it only while its orders arrive promptly and can be used | **+16.8**, lost contact, 8 drones, CI 13.0 to 20.6 | ⃝ No failure, 8 drones: level with the coordinator (+0.7) |
| 4 | **Ants — Stigmergy** • NatureSwarm: a shared map of the areas already searched | **+6.5** against no map, 128 drones, CI 4.0 to 9.1 | ⃝ Eight drones, nothing failing: NatureSwarm level with the coordinator (−0.3) |
| 5 | **Signal decay** • NatureSwarm in NatureEnv: the roost keeps only the four newest reports of each destination, so older reports drop out | **+11.9**, blocked trail, CI 5.1 to 17.9 | ⃝ Drone rescue: removing trail fading changed rescues by 0.4 points |
| 6 | **Birds — Information centre** • NatureSwarm with network-wide sharing: every drone carries and relays the record | **+24.1**, radio loss, 8 drones, CI 14.8 to 32.4 | ◆ A rule-based coordinator program rescued 86.9% with a silent base |
| 7 | **Nearest neighbours** • NatureSwarm: each drone passes records to its radio neighbours and decides from them | **+18.9**, real time, frontier model, CI 13.4 to 24.3 | ◆ That model's coordinator +4.3 while time paused |
| 8 | **Selection — Artificial selection**: Evolved organizations scored by rescues for five generations; the better half kept | **+17.4**, 64 drones, CI 14.2 to 21.0 | ◆ Frontier model's teams kept the coordinator (16 drones); random search close |

The animal groupings are introduced verbatim as: bees — "scouts inspect sites before a quorum forms; workers take a task when its stimulus passes their threshold; foragers that wait to unload change task"; ants — "workers coordinate through marks left in their surroundings, and trail pheromones fade"; birds — "roosts may serve as information centres; flock members track their nearest neighbours"; selection — "organizations kept by their rescues, as in artificial selection".

## PandemicEnv: one recorded day — Supplementary Fig. 29

Supplementary Fig. 29 is titled "**PandemicEnv: one recorded day and the registered study of the earlier design.**"

- **a, "One day in PandemicEnv: 256 counties around Dallas":** day 40 of one episode with 256 counties around Dallas (NatureSwarm without general alerts, Gemini 3.1 Flash-Lite, seed 300); counties are sized by population and shaded by infections with the variant (darker: more infections), with each county's strongest commuting link, testing teams and local alerts shown.
- **b, Who decides:** the "State coordinator: one model reads every county's reports and gives every order" versus NatureSwarm, where "a county with a finding calls its commuting partners; the pooled evidence raises the alert, and each county's model places its teams". The score is "the variant's infections averted at a fixed budget of alert-days".
- **c, "NatureSwarm led its coordinators at every size":** infections with the variant averted against no action, by number of counties (16, 32, 64, 256, 1,024; means over seeds 300 to 302; Supplementary Note 13). The panel labels shown are: sees true infections 96%; NatureSwarm, Gemini 3.1 FL 81%; detection program, no model 80%; NatureSwarm, Gemini 2.5 FL 75%; published allocator, no model 71%; coordinator, Gemini 2.5 FL 52%; coordinator, Gemini 3.1 FL 12%.

![Supplementary Fig. 29a — one recorded day in PandemicEnv, 256 counties around Dallas](images/source-p91-1.png)

## Supplementary References (appended)

The chunk closes with the Supplementary References list, entries [1]–[38], running from Choi *et al.* on consensus-based decentralized auctions (reference [1]) through the animal-behaviour sources behind Table 19 — for example Bonabeau *et al.* on the fixed threshold model [3], Seeley on honeybee quorum and task allocation [10][13][19], Grassé on stigmergy [7], Ward & Zahavi and Marzluff *et al.* on birds as information centres [8][9], and Ballerini *et al.* on nearest-neighbour interaction [17] — to Darwin's *On the Origin of Species* [38].

**Covers:** Section 9 — Supplementary Figs. 25–29, Supplementary Table 19, and the appended Supplementary References [1]–[38]
