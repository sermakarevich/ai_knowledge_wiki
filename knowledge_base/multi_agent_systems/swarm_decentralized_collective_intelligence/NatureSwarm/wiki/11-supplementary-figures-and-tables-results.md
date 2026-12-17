> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Supplementary Figures and Tables Cited in the Results
**In one sentence:** The supplementary evidence maps each NatureSwarm module to a natural-collective behaviour, then shows a central coordinator leading at small team sizes but losing ground as teams, prompts, and disruptions grow, while neighbour-only sharing in NatureSwarm gains with scale.

## Key points
- Supplementary Table 2 maps 12 module rows to nature: only the two marked "(evolved)" — relay only to neighbours and reports fade — were chosen by evolving whole teams (Supplementary Fig. 25) and are absent from NatureSwarm with network-wide sharing, which "drops a report only when a newer one replaces it."
- In the small-team main grids (Supplementary Fig. 8), the coordinator gained 13.4 points [6.3, 21.9] in NatureEnv, led or tied in 3 of 4 mission families in both NatureEnv and drone rescue, and scored best in 40.6% of NatureEnv cells.
- Rule-based drones reading the same prompts also rescued most with a coordinator (94.9%), but the gains of the two kinds correlated only weakly (ρ = 0.41, P = 0.24).
- As drone teams grew from 8 to 128, the coordinator lost 10.4 points per doubling in the simple world [9.6, 11.1] and 11.1 points per doubling in the complex world [7.3, 15.8], falling 8.5 points [7.2, 9.6] further behind the best decentralized design per doubling (Supplementary Fig. 10).
- The coordinator remained the cheapest design at every size, but with 128 drones NatureSwarm cost 13 times as much; a two-level coordinator gained 8.1 points per doubling [5.4, 11.1] over a single coordinator.
- Neighbour-only relay gained 3.2 points [2.0, 4.3] per doubling over whole-network relay with every model, rescuing 7.9 points [5.6, 10.6] more at 128 drones, with fewer duplicate (28.1% against 53.1%) but more stale (22.9% against 4.5%) choices (Supplementary Fig. 11).
- Under slow, lossy links the frontier coordinator fell to 71.8% while NatureSwarm kept 98.7%, and waiting for slow coordinator calls was the mechanism: rescues fell as the extra share of time waited rose (Supplementary Fig. 12).
- Two lying scouts cost the coordinator 43.4 points in nest-site selection, 41.2 points [32.9, 49.9] more than bee colonies lost, and in drone rescue the coordinator ranked last or next to last among 15 designs in 2 of 3 disruptions (Supplementary Fig. 13).

---
## Supplementary Table 2: How NatureSwarm borrows from natural collectives

The chunk introduces the table as: "Each module of NatureSwarm, the behaviour in nature it copies and what it does in an LLM multi-agent system." The last row is how modules were switched during a mission (Supplementary Note 6).

| Module | Source in nature | In the multi-agent system |
|---|---|---|
| Map of finished work | Ant and termite colonies coordinate through traces of finished work that others meet (stigmergy) [7] | Each record marks the cells already searched, so drones can search where no drone has been; in PandemicEnv a shared map of recent tests keeps a team from a county that holds one or was tested in the last 7 days without a finding |
| Shared record, own decision | Communal roosts can serve as information centres, as shown for ravens [8][9], and each bird decides for itself | Every agent reads the team's reports and chooses its own action; no agent gives orders |
| Reports carry evidence | Honeybee scouts dance only for sites they have inspected, more strongly for better ones [10] | Each report says who saw what and when: sites with victims, sites found empty, cells searched |
| Switch only to better-supported options | Animals often copy others when those others do better [11] | An agent is told to take a reported option only when its reports beat its own best option |
| Only the newest report counts | Ant trail pheromones evaporate [12] | Newer reports replace older ones, and a site is offered only while its newest report shows victims |
| Recheck, then commit by quorum | Recruits inspect a site before dancing for it, and a swarm moves once enough scouts are at one site [13] | A scout inspects again when newer reports rate its site lower, and the colony commits when enough scouts agree on one site |
| No central store | Insect colonies keep no central record [14] | Every drone carries the record and relays it; nothing is stored at the base |
| Calls to partners | Wolves need several hunters to take large prey such as bison [15], and their coordinated pursuit needs no leader [16]; a honeybee scout that has inspected a site recruits nestmates to it [10] | A drone waiting alone at a trapped victim calls for a second drone; the call travels with the records for two time steps and no pair is assigned. In PandemicEnv a county whose own teams find the variant calls its two strongest commuting partners |
| Relay only to neighbours (evolved) | Signals pass between nearby individuals in insects and flocks [17] | Records pass only between drones in radio range, one hop per time step |
| Reports fade (evolved) | Ant trail pheromones evaporate [12] | Another drone's report is ignored once it is 10 or 20 time steps old, so a stale site stops being offered |
| Response thresholds | Workers of social insects take up a task once its stimulus passes their own threshold [3][18] | In PandemicEnv a county without a finding raises a general alert once its reported cases pass its own threshold, whose level follows the shared budget of alerts |
| Drop a slow coordinator (NatureSwarm with a coordinator) | Honeybee foragers that wait too long to unload switch tasks [19][20] | The coordinator hands the team to NatureSwarm, or a drone switches on its own, when observable signals say pooling is fragile; in the earlier setting of Supplementary Note 6, NatureSwarm with a coordinator also picked relay and fading by team size |

## Supplementary Figure 8: Small-team performance across communication designs

Left: NatureEnv (eight models, 24 missions, seeds 0 to 2; 576 cells/design). Right: drone rescue (eight drones, four models, eight missions, seeds 0 to 2; 96 cells/design). Filled symbols are supported by both tests; open symbols are not; ticks are per-model means; the shaded row is the coordinator.

![Small-team gains over solitary designs in NatureEnv and drone rescue](images/source-p61-1.png)

- **a** (NatureEnv main grid, 8 models, 24 missions, 3 seeds): "The coordinator gained 13.4 points [6.3, 21.9]; flocks lost" — the flock figure is cut off in this chunk.
- **b** (Drone rescue main grid, 4 models, 8 missions, 3 seeds): "Every design's gain over solitary drones depended on the model."
- **c**: "The coordinator led in 3 of 4 mission families; broadcast colonies in nest-site selection."
- **d**: "The coordinator led or tied in 3 of 4 families; flock teams in the change family."
- **e**: "The coordinator scored best in 40.6% of cells" (576 cells, ties split; dashed line: 1/6).
- **f**: "Rule-based drones reading the same prompts also rescued most with a coordinator (94.9%); gains of the two kinds correlated weakly (ρ = 0.41, P = 0.24)" — Spearman correlation of solitary-baseline gains across ten designs; language-model teams are marks (96 episodes), rule-based drones are bars (80 episodes, seeds 0 to 9).

Mission-family means (**c**, **d**): foraging includes trails; victims is placement; hazard is fire; limits is shorter battery or radio range; change is six late victims.

## Supplementary Figure 9: Setup, cost, and order distribution for growing teams

![Growing drone teams by districts of eight, and victims rescued against list price at 128 drones](images/source-p62-1.png)

- **a Setup:** "Drone teams grow by adding districts of eight drones" — a base station and eight drones per district; outlines show teams of 8, 32 and 128 drones. Prompt tokens per call are shown for the coordinator and response-threshold drones at 8 and 128 drones.
- **b Cost:** Victims rescued against API list price per episode with 128 drones (US$; markers are two-world means; lines join the two worlds).
- **c Mechanism:** "The coordinator sent drones across districts, and response-threshold drones stayed home." Own-district site-assignment shares: coordinator with Gemini 4 Argon 76%; coordinator with the smaller models 47%; NatureSwarm with whole-network relay 57%; response threshold 99.7%. The coordinator reply shown is Gemini 2.5 Flash-Lite, simple world, seed 0, time step 6 (Supplementary Section 1.4); "smaller model" is the three-model mean across both worlds (seeds 0 to 2).

## Supplementary Figure 10: Span-of-control study results

Drone rescue with 8 to 128 drones in simple and complex worlds (three smaller models, seeds 0 to 2).

- **a Simple world:** "the coordinator lost 10.4 points per doubling [9.6, 11.1]"
- **b Complex world:** "the coordinator lost 11.1 points per doubling [7.3, 15.8]"
- **c:** "Per doubling it fell 8.5 points [7.2, 9.6] further behind the best decentralized design" (coordinator minus best of bee, NatureSwarm with network-wide sharing, and corrected response-threshold).
- **d:** "Two levels gained 8.1 points per doubling [5.4, 11.1] on one coordinator" (two-level minus single coordinator; NatureSwarm minus two-level coordinator also plotted).
- **e Nest sites** (7 filled, 28 open cavities; 10, 30, 100 scouts): "with 28 cavities the coordinator lost 13.7 points [10.2, 18.1] more" (coordinator minus bee and NatureSwarm mean; at 100 scouts: Gemini 2.5 Flash-Lite, gpt-oss 20B only).
- **f:** "Order quality fell 4.4 points per doubling of the prompt [3.6, 5.2]" (coordinator order quality by prompt tokens, 1k to 30k; marker area and number give calls per bin).
- **g:** "The coordinator was the cheapest design at every size; with 128 drones NatureSwarm cost 13 times as much" (episode list price).
- **h:** "A group coordinator reads one district: 1,340 tokens per call with 128 drones" (prompt tokens per call; over both worlds the coordinator's team-size exponent is 0.95, as in Supplementary Fig. 11c).
- **i:** "Gemini 3.1 Flash-Lite's good orders fell from 93.8% to 46.3%; the others' moved 4.0 points or less" (order quality by model).

## Supplementary Figure 11: Neighbour sharing versus network-wide sharing in NatureSwarm

Tiled worlds from Supplementary Fig. 10 (8 to 128 drones; three smaller models, seeds 0 to 2). Marks are means; bars are 95% confidence intervals.

![Neighbour-only versus whole-network relay: gains per doubling and at 128 drones](images/source-p64-1.png)

- **a:** "Neighbour-only relay gained 3.2 points [2.0, 4.3] per doubling over whole-network relay with every model" (simple filled, complex open; n = 9 cells per point).
- **b:** "With 128 drones it rescued 7.9 points [5.6, 10.6] more" (by model n = 6 cells; pooled three models n = 18 cells).
- **c:** "Its prompts grew with team size to the power 0.13; whole-network relay's to 0.51" (log-scale prompt tokens per call for both variants, bee, response-threshold, and coordinator drones).
- **d:** "With 128 drones, fewer duplicate (28.1% against 53.1%) and cross-district choices, more stale ones (22.9% against 4.5%)" (pooled percentages of duplicate, stale, or other-district site choices).

## Supplementary Figure 12: Disruptions and waiting

- **a Setup:** "Five disruptions of the kind a real team meets" (from Fig. 6b).
- **b Mechanism:** "The coordinator heard the dissent, then followed the lie" — Gemini 2.5 Flash-Lite reasoning under lying scouts (ellipses are cuts; tints are dissent and praise).
- **c Slow links:** "The frontier coordinator fell to 71.8% and NatureSwarm kept 98.7%" — rescues and waiting share under slow, lossy and ideal links in four real-time worlds (clustered and wildfire, 32 and 64 drones, seeds 0 to 2): Gemini 4 Argon's coordinator and, below it, the means of the smaller models' stored episodes of the same worlds, not paired by model or seed. Fig. 6c and Supplementary Note 7 give paired comparisons with the coordinator under slow, lossy links.
- **d Waiting term:** "Slow calls made drones wait, and rescues fell with waiting." Left: waiting share versus coordinator call time (54 conditions; filled, slow mesh radio; open, ideal radio). Right: rescue change versus extra waiting (39 fitted conditions; crosses are group means; 15 unfitted gpt-oss 20B conditions).

## Supplementary Figure 13: Performance under failures, realistic constraints and habitat change

![Lying scouts: nest-site score change and share choosing the promoted cavity](images/source-p66-1.png)

- **a Lying scouts:** "Lying scouts cost the coordinator 43.4 points; it lost 41.2 [32.9, 49.9] more than bee colonies" — nest-site score change with two unreliable scouts, and share of episodes choosing the poorest cavity (18 cells, 3 models, 6 seeds; shaded rows are the coordinator; open squares are recruits rating without own inspection).
- **b Drone rescue disruptions:** "the coordinator ranked last or next to last among 15 designs in 2 of 3 disruptions" — rescued-victims change under silent base (time steps 15 to 44), radio range 3 cells rather than 12, and two faulty drones, plus coordinator rank among 15 designs (11 shown; 15 cells, 3 models, 5 seeds).
- **c Realistic constraints:** "Latency, bandwidth and continuous time cost the coordinator 8.3 points [3.0, 15.6] and the two-level coordinator 17.7" — realistic minus idealized score (32 and 64 drones as dots; 50 birds as triangles; Gemini 2.5 and 3.1 Flash-Lite, seeds 0 to 2, 27 cells per design).
- **d:** "Under the constraints the coordinator's lead shrank: NatureSwarm scored above it on average, against none when idealized" (design minus coordinator; open is idealized, filled is realistic).
- **e Habitat change** (Gemini 2.5 Flash-Lite, 6 seeds): "once a path was blocked the coordinator still sent 49% of trips along it, against 56% before; most colonies missed the shortcut and the late ideal cavity" — blocked-path trips after news arrival (markers) and before (bars); the shortcut opened at tick 24; round-3 ideal-cavity choice and mean decision round are also shown.

## Continuation fragment (chunk ends mid-figure, p. 67)

The chunk ends partway through the next figure, whose caption is not included. Its panel titles as given are: **a Setup** — "Two ways to separate reading from bookkeeping"; **b Edits** — "Across team sizes, edits hurt more often than they helped" (three smaller models pooled; percentages are the share of orders changed, helped versus hurt); **c Mechanism** — "The model's own edits were few and more often wrong"; **d Capability** — "Argon's coordinator scored highest at both team sizes" (32 and 128 drones; bars are two-world means, circle is the simple world, square is the complex world, shaded is NatureSwarm). No further numbers or caption text are present in this chunk.

**Covers:** Supplementary Table 2 and Supplementary Figures 8–13, plus the opening panels of the following figure (pp. 61–67 of the source chunk).
