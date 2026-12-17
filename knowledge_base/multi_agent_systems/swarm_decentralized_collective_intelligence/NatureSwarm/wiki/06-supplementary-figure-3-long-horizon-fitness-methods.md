> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Supplementary Figure 3: Long-horizon fitness, method differences, and predicted fitness
**In one sentence:** Supplementary Figure 3 measures long-horizon colony fitness as *r*/(*r* + 1) on 12 held-out worlds, benchmarks every method against D against a GATED-v2 noninferiority margin, and checks Argon's predicted fitness against measured fitness under INFORMED and DECEPTIVE conditions.
## Key points
- Fitness in panel **a** is *r*/(*r* + 1), where *r* is the colony's biomass at the end of the year divided by its biomass at the start, so fitness is a bounded transform of the year-end/start-of-year biomass ratio.
- Panel **a** is computed on 12 held-out worlds with *n* = 14 units per method and condition shown as dots, and A's plain-world line serves both the INFORMED and BLIND conditions.
- Panel **b** plots each method's difference from D, encoding filled marks as supported by both tests, open marks as unsupported, and light marks as descriptive, with a dashed GATED-v2 noninferiority margin.
- Panel **c** plots Argon's predicted versus measured fitness with open grey marks for INFORMED, filled red marks for DECEPTIVE, and a line for equality, and panel **d** shows the ringed proposal in **c**.
- Across the figure, marks and bars are means and 95% CIs.
- The same chunk continues with Supplementary Figure 4 (mission `nest-k7-static`, seed 1), where cavity true qualities run from A = 0.89 down to G = 0.54 and cavity B is described as a decoy with ideal size and height but wet and draughty walls.
- The chunk's §1.3 decision-anatomy examples show agents acting on social information even against their own evidence: a bee scout chose an advertised cavity it had not inspected, and a flock bird chose a neighbour heading 132 degrees from the goal direction.
- In §1.4, a 128-drone coordinator sent two drones to a trapped victim needing two drones and also sent two drones to a single untrapped victim, making one of those orders a duplicate.
---
## Supplementary Figure 3 caption (verbatim)

> **Supplementary Figure 3: Long-horizon fitness, method differences, and predicted fitness. a**, Fitness *r* /(*r* + 1), where *r* is the colony's biomass at the end of the year over its biomass at the start, on 12 held-out worlds (*n* = 14 units per method and condition, dots; A's plain-world line serves INFORMED and BLIND). **b**, Difference from D (filled, supported by both tests; open, unsupported; light, descriptive; dashed line, GATED-v2 noninferiority margin). **c**, Argon's predicted vs. measured fitness (open grey, INFORMED; filled red, DECEPTIVE; line, equality). **d**, Ringed proposal in **c**. Marks and bars: means and 95% CIs.

| Panel | What it shows | Encoding defined in the caption |
|---|---|---|
| **a** | Long-horizon fitness *r*/(*r* + 1) | 12 held-out worlds; *n* = 14 units per method and condition, dots; A's plain-world line serves INFORMED and BLIND |
| **b** | Difference from D | Filled = supported by both tests; open = unsupported; light = descriptive; dashed line = GATED-v2 noninferiority margin |
| **c** | Argon's predicted vs. measured fitness | Open grey = INFORMED; filled red = DECEPTIVE; line = equality |
| **d** | The ringed proposal in **c** | Identified by the ring in panel **c** |

The caption text in this chunk does not give the numeric value of the GATED-v2 noninferiority margin, does not name the two tests behind panel **b**, and does not list per-method fitness values; those values would be read from the figure itself, which is not reproduced in this chunk.

## Remainder of this chunk: Supplementary Figure 4 — nest-site selection

Supplementary Figure 4 ("Nest-site selection in one habitat under three designs", mission `nest-k7-static`, seed 1) reports: **a**, the habitat and each cavity's quality, with grey spokes for the nest's links and triangles for each design's choice; **b–d**, the cavity each scout preferred after each round (blank = no preference; grey = after the colony moved); **e–g**, scouts inspecting each cavity per round, with a dashed line at the bee quorum of five; **h**, the Bee design's summed advertisement strength per round; **i**, Broadcast scouts' choices at the nest per round; and **j**, the coordinator's orders per round by cavity (light grey = explore; orders to stay not drawn).

| Cavity | True quality (as printed) |
|---|---|
| A | 0.89 |
| B | 0.78 |
| C | 0.77 |
| D | 0.73 |
| E | 0.73 |
| F | 0.64 |
| G | 0.54 |

The chunk also prints "Decoy B: ideal size and height, but wet and draughty walls", and choice annotations "Chosen: E (plurality, round 8)", "Chosen: A (coordinator, round 5)", and "Chosen: E (quorum, round 2)". Section 1.3 (below) confirms the coordinator's round-5 commitment to cavity A.

## Remainder of this chunk: Supplementary Figures 5–7

**Supplementary Figure 5 — migration past hawks.** Mission `migrate-f30-hawks` (three informed birds of ten), seed 2. Panels **a–f** show the paths of ten birds over 48 time steps from the start (square) toward the goal (green disc): solid = informed, dashed = uninformed, crosses = birds taken in the shaded hawk zones, filled dots = arrived, open dots = still flying, north up, one scale. Panels **g** and **h** show birds arrived and birds taken by hawks over time (colour = design; dashed = solitary).

**Supplementary Figure 6 — herding at the level of single decisions.** The six migration missions, four seeds each. Panels **a–f**: one dot per decision of a bird that had its own cue and saw a social heading; horizontal line = choices that follow the own cue; diagonal = choices that follow the social heading; vertical jitter up to 3 degrees; *n* = decisions. Panel **g** is the distribution of social weight per decision (shading = share of decisions in each bin; black lines = means), with social weight 0 = own cue and 1 = social heading. Panels **h** and **i** show the informed and uninformed flock birds of Supplementary Fig. 5d with the most such decisions, with headings relative to the goal direction; Example 2 in §1.3 is a decision of the bird in **i**.

**Supplementary Figure 7 — one disaster area searched by three teams.** Mission `rescue-clustered`, seed 1. Panels **a–i** show the area after 10, 30 and 60 time steps for the coordinator, wolf and ant teams (grey = rubble; orange = fire; brown = burnt-out ground; blue tint = seen by the team; lines = each drone's last ten time steps; circles and squares = victims, squares = trapped, coloured by state). Panel **j** is victims rescued over time with the solitary team of the same seed, **k** is the fraction of the area searched, and **l** is victims rescued, lost and still waiting at time step 60. The printed per-panel counts at ticks 10/30/60 are:

| Tick | Panel a/b/c column | Panel d/e/f column | Panel g/h/i column |
|---|---|---|---|
| 10 | 5 rescued, 0 lost (a) | 4 rescued, 0 lost (d) | 6 rescued, 0 lost (g) |
| 30 | 11 rescued, 0 lost (b) | 12 rescued, 0 lost (e) | 13 rescued, 0 lost (h) |
| 60 | 15 rescued, 2 lost (c) | 16 rescued, 2 lost (f) | 15 rescued, 0 lost (i) |

## 1.3 Decision anatomy

The section presents four real decisions from the episodes above, stating: "The excerpts are verbatim; [...] marks omitted text, and line breaks were added to fit the page."

- **Example 1 — a bee scout at the nest (Supplementary Fig. 4).** Scout 0 decides in round 2, the first round in which scouts watched advertisements. Its own record was the north-west cavity about 31 units from the nest, rated 6/10 in round 1, and the advertisements it watched were: north cavity about 23 units, strength 7 of 10; north-west cavity about 31 units, strength 5 of 10; south cavity about 29 units, strength 2 of 10. Its reply judged its own find most promising — "it remains the most promising" — and then chose `DECISION: 10`, following the north advertisement. The parser read this as cavity C (quality 0.77), which the scout had not inspected.
- **Example 2 — a flock bird follows its neighbours (Supplementary Figs 5 and 6i).** Bird 9 chooses its heading at time step 44, the decision of this bird with the largest angle between its own cue and its choice. Its own cue pointed south-east and it was unsure of it, while its three nearest birds (4, 6 and 18 units away) were all flying north-east; it chose `DECISION: 3`, heading north-east (45.0 degrees). The parser read: the goal lay at 177.3 degrees and the bird's own cue at 141.8 degrees, so the cue was 36 degrees from the goal direction and the chosen heading was 132 degrees from it.
- **Example 3 — a coordinator commits the colony (Supplementary Fig. 4).** In round 5 of 8, coordinating 10 scouts, the coordinator read scout 6's 8/10 rating of the south cavity about 29 units away and its message "Excellent cavity found to the south, good size, entrance, and dry." It assigned `SCOUT 0: 15` through `SCOUT 9: 15` and `COMMIT: 15`. The parser read coincided with the colony moving to cavity A, the best of the seven (quality 0.89), after a single scout had rated it 8 out of 10.
- **Example 4 — a wolf drone joins its pack-mate (Supplementary Fig. 7).** Drone 7, flank to lead drone 6, decides at tick 10 of 60. Its own find one cell away (16 west, 0 north of base: 2 waiting, 1 trapped needing two drones) competed with the lead's site 8 cells away (7 west, 8 north of base: 3 waiting, 1 trapped needing two drones). It chose `DECISION: 17`, the lead's site, leaving the site it had just found one cell away and flying eight cells to where a trapped victim needed two drones. The system excerpt states the pair rule: "The lead chooses where the pair searches; the flank searches next to the lead and joins it when a victim needs two drones."

## 1.4 Worked examples

This section gives "one real call each from the scaling studies, with prompt, reply and parse, verbatim as above".

- **The drone coordinator with 128 drones (Supplementary Fig. 9c).** The raw-report coordinator reads reports for 128 drones across 16 base stations in a 140 by 140 cell disaster area divided into 16 districts of 35 by 35 cells, with radios reaching 12 cells and the base-station network reaching every drone. At tick 6 its prompt lists every drone and every reported site with 316 options, and it gives one order for each idle drone. The parser read: `DRONE 4: 277` and `DRONE 102: 277` send drones from districts A1 and A4 to the A1 site (15 east, 4 south of base A1: 1 waiting, 1 trapped needing two drones, reported at tick 5), while `DRONE 116: 305` and `DRONE 119: 305` send two drones to one untrapped victim (11 west, 5 north of base C4), so one order is a duplicate. The chunk notes that the excerpt keeps only the drones and sites discussed and that "the log stores only the end of each reply".
- **A NatureSwarm drone.** Drone 2 of NatureSwarm with network-wide sharing decides for itself at time step 2 (span-of-control study, simple world with 8 drones, seed 0, Gemini 2.5 Flash-Lite), in the first stored sample call after time step 0 that offers a site reported by another drone. This chunk ends mid-way through its system-message excerpt (page 39), so its decision and outcome are not in this chunk.

**Covers:** Supplementary Figure 3 caption at the start of the chunk (before the p. 30 marker), continuing through Supplementary Figures 4–7 (pp. 30–34), §1.3 Decision anatomy (pp. 34–37), and §1.4 Worked examples (pp. 37–39, truncated mid-example).
