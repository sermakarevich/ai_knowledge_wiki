> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Contents
**In one sentence:** The chunk lists the supplementary contents and opens Section 1, “Key figures and prompt designs,” defining the variant names used throughout and presenting key figures on coordinator span up to 1,024 drones and on language-model-guided whole-team search across rounds 1 to 4.

## Key points
- The supplementary contents run from Section 1, “Key figures and prompt designs” (p. 26), through Section 9, “Evolution, orders, text task, atlas and PandemicEnv” (p. 87), with unnumbered entries for Supplementary Notes (p. 41) and Supplementary Figures and Tables cited in the Results (p. 60); Supplementary Tables 1 and 4 to 18 are in Supplementary Data 2, one sheet per table, while Supplementary Tables 2, 3 and 19 are printed in the text.
- The terminology is normalized once for the whole supplement: a “cell” is one model, world or mission, seed and team size (except a square of the RescueEnv grid), a “tick” is a time step, “whole-network relay” and its synonyms mean NatureSwarm with network-wide sharing, “neighbour-only NatureSwarm” means sharing between neighbours (with or without fading, as the legend states), “fixed threshold” means the corrected response-threshold drones, “inexpensive or small models” means the smaller models, “router” means the first form of NatureSwarm with a coordinator, and “centre” means any central design.
- The span-of-control law was fitted up to 128 drones and projected that Gemini 4 Argon’s flat coordinator would fall behind decentralized designs by 1,024 drones, but in a registered study up to 1,024 drones it did not fall behind.
- In Supplementary Figure 1, Argon’s scaled hierarchy keeps every agent at 32 or fewer direct reports (two levels up to 256 drones, three from 512), and in the complex world the flat coordinator led the local rules at every size while the scaled hierarchy led the flat coordinator, whereas in the simple world the designs lay close together from 32 drones on.
- In search rounds 1 to 3, Gemini 2.5 Flash-Lite ran every team and Gemini 4 Argon proposed designs; round 1 searched a 161-design genome with six methods in four lines per method and regime, and the transfer regimes T and X were never used in development (T is the coupled world with _c_ = 0.5).
- Across rounds 1 to 3 the three LLM-guided methods lay within 0.02 of each other on held-out seeds in every regime and reached training fitness 0.965 to 1.000 after 50 evaluations, the colony evolver beat truncation evolution but not detectably the LLM designer it extends, and neighbour-only relay appeared in 29 of 48 winners at 64 drones versus 11 of 48 at 8 drones.
- Round 4 compared Argon’s designer alone (D) with designer-plus-biological-operators (DBIO), a gated mix (GATED-v2) and a genetic algorithm without a language model (A) under INFORMED, BLIND and DECEPTIVE descriptions, and Panel d quotes the DECEPTIVE proposal, stated with confidence 0.80 or more, whose measured fitness fell furthest below its prediction.
- The single episodes were all run by Gemini 2.5 Flash-Lite with every replay reproducing its stored result, and in nest-site selection the coordinator chose cavity A on one scout’s rating of 8 out of 10 and scored 1.00, while the bee and broadcast colonies both settled on E with a normalized score of 0.82.
---
## Contents

| Entry | Page listed |
|---|---:|
| 1 Key figures and prompt designs | 26 |
| Supplementary Notes | 41 |
| Supplementary Figures and Tables cited in the Results | 60 |
| 2 Supplementary Methods | 73 |
| 3 Main grids: models, parsing and inference | 74 |
| 4 NatureEnv: habitats, models, knockouts and targeted missions | 74 |
| 5 Example prompts | 77 |
| 6 Visual results | 81 |
| 7 Team evolution and levels of selection in detail | 82 |
| 8 Models and settings | 86 |
| 9 Evolution, orders, text task, atlas and PandemicEnv | 87 |

Supplementary Tables 1 and 4 to 18 are in Supplementary Data 2, one sheet per table; Supplementary Tables 2, 3 and 19 are printed here.

## 1 Key figures and prompt designs

> “A _cell_ is one model, world or mission, seed and team size, except where it means a square of the RescueEnv grid.”

Some figures and the RescueEnv prompts call a time step a tick, and some figure labels keep the names under which a study was run — the reader is warned that names in figures may be historical, not the normalized terms.

- **Whole-network relay, network relay, whole network, team-wide relay, hand-made NatureSwarm** = NatureSwarm with network-wide sharing.
- **Neighbour-only NatureSwarm** = sharing between neighbours, with or without fading as the legend states.
- **Fixed threshold** = the corrected response-threshold drones.
- **Inexpensive or small models** = the smaller models.
- **Router** = the first form of NatureSwarm with a coordinator.
- **Centre** = any central design.

### 1.1 Key figures

**The span of a frontier model’s coordinator.** Fitted up to 128 drones, the span-of-control law projected that Gemini 4 Argon’s coordinator would fall behind decentralized designs by 1,024 drones, and in a registered study up to 1,024 drones it did not (Supplementary Fig. 1; Supplementary Note 4; tests in Supplementary Tables 5 and 6).

**Search methods for whole teams, rounds 1 to 3.** Supplementary Fig. 2 compares other search methods, including language-model designers, with the evolution of Methods M4 in three rounds, in which Gemini 2.5 Flash-Lite ran every team and Gemini 4 Argon proposed designs (Supplementary Note 12; Supplementary Tables 9 and 10 for rounds 2 and 3). In round 1, six methods searched the 161-design genome in four lines per method and regime, among them an ADAS-style designer that writes whole designs, island evolution on variants written by the model and TPE, Bayesian optimization with a tree-structured Parzen estimator. Round 2 ran the colony evolver as one metapopulation, and round 3 put castes in the genome and added a GEPA-style search that reflects on past failures. The transfer regimes T and X were never used in development; T is the coupled world (Supplementary Fig. 15) with _c_ = 0.5.

**Search methods for whole teams, round 4.** In round 4, Argon designed colony economies of text agents run by Gemini 2.5 Flash-Lite with the genes described (INFORMED), anonymized and recoded per line (BLIND), or described for a world whose stores spoil faster the larger they are and whose patches die below a quarter of capacity, where the description says a twentieth (DECEPTIVE; Supplementary Fig. 3; tests in Supplementary Table 11). D is Argon’s designer alone, DBIO adds point mutation, caste recombination, lineage selection and an elitist archive, GATED-v2 uses these operators more when Argon’s running hit rate is low, and A is a genetic algorithm without a language model. Panel **d** quotes the DECEPTIVE proposal, stated with a confidence of 0.80 or more, whose measured fitness fell furthest below its prediction (without markdown bold marks and line breaks). Verbatim, Designer D, economy-c2 pair, deceptive world, line 6, generation 4, proposal 2 of 4:

```
Refined High-Storer Waggle: Builds directly on evaluation 29 (the Gen 3 winner) with
3/8 forager, 1/8 nurse, 1/8 scout, 3/8 storer, nudging reserve slightly higher
(1.38) and quota to 0.34 to buffer against harsh winters while maintaining steady
harvesting.

"predicted": 0.67,
"confidence": 0.80
```

### 1.2 Single episodes

The episodes below were run by Gemini 2.5 Flash-Lite, and every replay reproduced its stored result. Where designs appear side by side, the seed shown is the one whose scores lie closest to each design’s mean, a choice fixed in advance.

#### Supplementary Figure 1: victims rescued by team size and span up to 1,024 drones

![Supplementary Figure 1](images/source-p27-1.png)

Victims rescued versus team size (**a**, **c**) and span, the maximum direct reports per call (**b**, **d**; numbers, team size), in complex (**a**, **b**) and simpler (**c**, **d**) worlds. Stars are Argon’s flat coordinator; squares are Argon’s scaled hierarchy, in which no agent reads more than 32 direct reports (two levels up to 256 drones, three from 512); triangles are response-threshold drones; diamonds are NatureSwarm in its default setting (the last two run by Gemini 2.5 Flash-Lite). Marks are means over seeds 0 to 2, fewer in some cells, with 95% intervals (sheet frontier-span-scores). In **a**, **c** lines join one design’s sizes; in **b**, **d** there is one unjoined mark per team size, the flat coordinator’s span equals team size, and the response-threshold drones read no drone’s report (span 0) and are not drawn.

- Complex world: the flat coordinator led the local rules at every size, and the scaled hierarchy led it; against span, the hierarchy kept every span at 32 or fewer and scored above the large flat teams.
- Simple world: from 32 drones on, the designs lay close together, the hierarchy highest where it ran; against span, the same spans with scores close together.

#### Nest-site selection

In Supplementary Fig. 4, cavities are lettered by true quality from A (best) to G, and B is the decoy, ideal on most attributes but wet and draughty.

| Design | Outcome | Normalized score |
|---|---|---:|
| Bee colony | Reached quorum at E in round 2 | 0.82 |
| Broadcast colony | Never agreed; settled on E by plurality | 0.82 |
| Coordinator | Chose A in round 5 on one scout’s rating of 8 out of 10 (Example 3 in Supplementary Section 1.3) | 1.00 |

The coordinator’s single report here was right.

#### Migration past hawks

In Supplementary Fig. 5, the coordinator kept all ten birds together and brought every bird home; the solitary and flock designs lost four and two birds, and the bee and broadcast flocks brought seven and eight home.

#### Herding at the level of single decisions

In Supplementary Fig. 6, a decision’s social weight is 0 when the choice follows the bird’s own cue, the continuous estimate behind the prompt’s compass point, and 1 when it follows the social heading, the weighted circular mean of the headings the bird was shown. In the flock, 0.61 of choices lay within 11.25 degrees of the social heading and 0.32 within 11.25 degrees of the own cue; against the compass point shown, social weights are lower (sheet migrationdecisions).

#### Drone search and rescue

In Supplementary Fig. 7, of 18 victims rescued:

| Design | Victims rescued |
|---|---:|
| Coordinator | 15 of 18 |
| Wolf | 16 of 18 |
| Ant | 15 of 18 |
| Solitary | 18 of 18 |

## Supplementary Figure 2: LLM-guided search, truncation evolution, and biological mechanisms across three rounds

![Supplementary Figure 2](images/source-p28-1.png)

Panels **a**–**d** are round 1; the key above **a** applies to **a**, **b**, **e**. In **c**, diamonds for the colony evolver’s comparisons are filled and bold when supported by both statistical tests, light when supported by one, and open when supported by neither; lines are 95% CIs.

| Panel | Claim |
|---|---|
| **a** | On held-out seeds the three LLM-guided methods lay within 0.02 of each other in every regime; only in the transfer regime did every method score above every hand-made anchor. Regimes: R0, 8 drones; R1, 64 drones; R2, 8 drones, base fails; T, coupled districts, 64 drones (transfer). |
| **b** | Each LLM-guided method ended above every other method in every regime; mean best training fitness reached 0.965 to 1.000 after 50 evaluations (the first 10 are the shared stratified start). |
| **c** | The colony evolver beat truncation evolution but not the LLM designer it extends; the LLM-guided methods tied. |
| **d** | Neighbour-only relay was in 29 of 48 winners with 64 drones and 11 of 48 with 8; fading reports were in 11 to 14 of 24 winners in every regime. |
| **e** | Round 2, harder regimes (2 lines per method): the colony evolver again beat truncation evolution, but not detectably the LLM designer — H2, 16 drones, three failures; X, wildfire, base silent (transfer). |
| **f** | Round 3, castes and heredity: no detectable gain over three rivals, a gain over truncation evolution — H3, complex world, 32 drones; H1, coupled districts, 32 drones. |

Caption details: **a**, held-out fraction rescued per line winner (open points), method mean (bar), and hand-made anchors (grey lines); **b**, mean best training fitness across lines; **c**, colony evolver versus three methods and R0 to R2 pooled pairwise differences (grey dots, uncorrected); **d**, winners per mechanism, number of winners of 4 carrying the mechanism; **e**, round 2 (_n_ = 2 lines per method; _c_ = 0.75 in H1, H3; Supplementary Table 9); **f**, round 3 (_n_ = 4 lines per method, _n_ = 2 truncation evolution, 12 held-out worlds; K1 to K3, training regimes; Z, transfer; Supplementary Table 10). Intervals are 95% CIs over held-out seeds or worlds.

## Supplementary Figure 3: round 4 search methods

Panels **a**–**b** compare the round-4 regimes INFORMED, BLIND and DECEPTIVE across designer D, designer with biological operators (DBIO), gated mix (GATED-v2) and genetic algorithm (A), as differences minus the designer D on the same world pair and line, on a −0.02 to +0.04 scale: filled marks are a tested difference supported by both statistical tests, open marks are tested and not supported, light marks are descriptive, and the dashed line is the margin for GATED-v2 to count as no worse. Small dots are line winners (one per world pair and line); the mark and bar are the mean and 95% CI.

Panel **c** has one point per design offspring of D, DBIO and GATED-v2, with a grey line where predicted equals measured; the axes are fitness predicted by Gemini 4 Argon, stated confidence, and measured fitness (mean of its two training worlds). Panel **d** is the DECEPTIVE proposal quoted verbatim under round 4 above. The chunk ends during this panel’s axis description.

**Covers:** Contents listing and Section 1, “Key figures and prompt designs” (§1.1–1.2, Supplementary Figures 1–3 as included in the chunk).
