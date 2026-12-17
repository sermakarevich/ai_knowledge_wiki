> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Argon Coordinator Results in Real Time, Stronger Central Designs, a Classical Auction, and a Fixed NatureSwarm Setting

**In one sentence:** Central coordinators lose points as teams grow and fail when the base is silent or radio range is cut, while decentralized designs — NatureSwarm, response-threshold drones, and a classical auction — hold up, and NatureSwarm's fixed default setting, evolution results, and PandemicEnv test reproduce these patterns on new seeds.

## Key points

- The pipelined coordinator rescued 13.9 points more than the serial one with 64 Argon drones and about the same with 32; the lead list gives Argon 32 Coordinator 10.4 [3.5, 18.1], Argon 32 Pipelined coordinator 9.7 [5.6, 14.6], Argon 64 Coordinator 22.9 [11.8, 36.1], and Argon 64 Pipelined coordinator 9.0 [4.2, 15.3].
- In the real-time worlds (one 35 by 35 area, one base, fixed victims), solitary drones that share nothing and never wait rescued 92.6% to 100.0%, while the coordinator rescued 88.9% (clustered, 32 drones), 94.4% (clustered, 64), 85.2% (wildfire, 32), and 72.2% (wildfire, 64) — measuring the cost of waiting for a coordinator.
- When victims were multiplied by N/8 in the same one area, Argon's NatureSwarm rescued 56.2 points [+50.7, +61.9] more than Argon's coordinator at 32 and 64 drones, and response-threshold drones rescued 46.3 points [+37.0, +55.4] more over 16 to 64 drones.
- With reliable links, a coordinator with a planner tool beat NatureSwarm by 3.8 points in the shared area and 5.9 points in the coupled world, but under a silent base or radio loss NatureSwarm beat each of the three engineered coordinators in both worlds, in all 12 tests.
- District coordinators with the standard prompt matched response-threshold drones at 128 drones and lost 2.0 points per doubling against 8.4 for the single coordinator, but because no district coordinator could send drones into another district they rescued only 58.2% in the coupled world at 64 drones, against 74.0% for NatureSwarm with neighbour sharing.
- A consensus-based auction rescued more victims than NatureSwarm in 10 of 19 conditions and fewer in one, and beat the coordinator by 14.8 to 42.9 points under every silent-base and radio-loss condition.
- NatureSwarm in its fixed default setting (neighbour sharing, reports fading after 10 time steps) rescued within 1.4 points of the earlier per-study settings, beat the coordinator by 21.4 points at 32 and 128 drones (95% CI 19.9 to 23.0), and all six main comparisons held on new seeds.
- Evolution selected against coordinator genomes (4 among 70, where random drift averaged 50.2% in the last generation), random search found designs about as good as evolution's, and in PandemicEnv around Dallas NatureSwarm averted 43.8 points [+35.0, +52.5] more variant infections than state coordinators run by the same two Flash-Lite models.

---
## Argon leads in real time

The chunk opens with a list of leads in real time, in points of victims rescued. The text states that the intervals of the first four rows are bootstrap intervals, and that of the fifth is as in Supplementary Table 14.

> "The pipelined coordinator rescued 13.9 points more than the serial one with 64 drones and about the same with 32."

| Setting | Lead (points) |
|---|---:|
| Argon, 32 Coordinator | 10.4 [3.5, 18.1] |
| Argon, 32 Pipelined coordinator | 9.7 [5.6, 14.6] |
| Argon, 64 Coordinator | 22.9 [11.8, 36.1] |
| Argon, 64 Pipelined coordinator | 9.0 [4.2, 15.3] |
| Argon, 32 and 64 Coordinator, at most four calls in flight per team | 11.8 [5.9, 18.7] |
| Gemini 2.5 Flash-Lite, 32 Coordinator, 10 s per time step (the main text's setting) | 7.6 |
| Coordinator, 2 s per time step | 11.8 |
| Coordinator, 30 s per time step | 11.8 |
| Coordinator, model latency halved | 11.1 |
| Coordinator, model latency doubled | 11.8 |

## The real-time worlds

> "These worlds keep one area of 35 by 35 cells with one base and a fixed number of victims. Solitary drones, which share nothing and never wait, rescued 92.6% to 100.0% of the victims (second table), so these worlds measure the cost of waiting for a coordinator."

Victims rescued (%) with slow, lossy links and 18 victims at every team size; Gemini 2.5 Flash-Lite, three seeds.

| Design | Clustered, 32 drones | Clustered, 64 drones | Wildfire, 32 drones | Wildfire, 64 drones |
|---|---:|---:|---:|---:|
| Solitary drones | 92.6 | 100.0 | 100.0 | 100.0 |
| Coordinator | 88.9 | 94.4 | 85.2 | 72.2 |

## Victims that grow with the team

The victims were multiplied by N/8 in the clustered and wildfire worlds and nothing else was changed. The text adds a stated limitation:

> "They do not show that decentralized designs do well where the work outgrows the team; that needs a real-time test in worlds that also grow in area, by districts."

Real time in one area whose victims grow with the team: victims rescued (%), with the share of drone time spent waiting for orders (%) in parentheses. Solitary drones share nothing. Sites lie at least 3 cells apart with 64 drones. Registered tests: bootstrap over cells, Holm over three.

| Design | 16 drones | 32 drones | 64 drones |
|---|---:|---:|---:|
| Argon's coordinator | 72.2 (53) | 48.3 (71) | 21.4 (86) |
| **NatureSwarm**, Argon | - | 94.1 (12) | 88.0 (16) |
| Response-threshold drones, Gemini 2.5 Flash-Lite | 92.7 (1) | 94.4 (2) | 93.7 (2) |
| **NatureSwarm**, Gemini 2.5 Flash-Lite | 87.8 (2) | 91.8 (2) | 92.7 (2) |
| Solitary drones, Gemini 2.5 Flash-Lite | 84.0 (1) | 89.9 (2) | 90.1 (2) |

The authors state they had expected solitary drones to rescue less than 90% with 32 and 64 drones, and they rescued 90.0% [86.8, 92.9], because within one area a larger team still reaches every victim.

## Supplementary Note 10: Stronger central designs and a classical auction

> "We asked whether stronger central designs, or a classical auction without a language model, would match **NatureSwarm** in its default setting. The central designs fell behind once the base fell silent or radio range was cut; the auction held up."

### Worlds where no district stands alone

In the shared area and the coupled world, the expected within-3-points gap with reliable links did not hold: NatureSwarm "fell 3.8 points short in the shared area and 5.9 in the coupled world", because every report reaches the base, where a program assigns well from complete records.

> "These failures stop orders from reaching the drones, and no central design falls back to local decisions."

Fractions of victims rescued with 64 drones, means of 32 episodes (16 for the planner alone). Gemini 2.5 Flash-Lite and Gemini 3.1 Flash-Lite. In the coupled world, three quarters of the victims of each district that is not a hotspot lie in its nearest hotspot. Silent base: 30 time steps; radio loss: range three cells.

| Design | Shared, reliable | Shared, silent base | Shared, radio loss | Coupled, reliable | Coupled, silent base | Coupled, radio loss |
|---|---:|---:|---:|---:|---:|---:|
| **NatureSwarm** | 0.876 | 0.881 | 0.873 | 0.733 | 0.725 | 0.663 |
| Response-threshold drones | 0.772 | 0.830 | 0.845 | 0.636 | 0.653 | 0.608 |
| Coordinator with the planner tool | 0.915 | 0.782 | 0.703 | 0.791 | 0.565 | 0.552 |
| Two-level coordinator | 0.658 | 0.411 | 0.495 | 0.493 | 0.361 | 0.364 |
| Coordinator deciding for its own district at every time step | 0.880 | 0.619 | 0.647 | 0.540 | 0.364 | 0.420 |
| Coordinator (one reply for the team) | 0.819 | 0.539 | 0.600 | 0.610 | 0.409 | 0.443 |
| Greedy planner alone (no model) | 0.922 | 0.773 | 0.695 | 0.800 | 0.586 | 0.567 |

Differences in points (95% CI):

| Difference | Shared, silent base | Shared, radio loss | Coupled, silent base | Coupled, radio loss |
|---|---:|---:|---:|---:|
| **NatureSwarm** minus Coordinator with the planner tool | 9.9 (6.6 to 13.4) | 16.9 (15.0 to 18.8) | 15.9 (13.5 to 18.4) | 11.1 (8.4 to 14.0) |
| **NatureSwarm** minus Two-level coordinator | 46.9 (42.7 to 51.0) | 37.8 (35.1 to 40.9) | 36.3 (33.3 to 39.0) | 29.9 (28.3 to 31.6) |
| **NatureSwarm** minus Coordinator deciding for its own district | 26.2 (21.5 to 30.9) | 22.5 (19.7 to 25.5) | 36.1 (32.4 to 39.5) | 24.3 (22.5 to 26.0) |

With reliable links: Coordinator with the planner tool minus **NatureSwarm** was 3.8 (2.6 to 5.2) in the shared area and 5.9 (3.9 to 7.7) in the coupled world; **NatureSwarm** minus the coordinator (one reply for the team) was 5.7 (2.6 to 8.8) and 12.3 (9.5 to 15.1).

### Central designs that keep every span small

Two such designs were run in the growing-team worlds: coordinators for each district and a two-level coordinator, in which group coordinators report to a top coordinator. The two-level coordinator "rescued fewer victims than response-threshold drones with every model from 16 drones on (Fig. 3f)".

Victims rescued (%) by team size, means of both world types and seeds. With the compact table each district coordinator also read a one-line summary of the other districts; the state-table coordinator is the single coordinator with that table. gpt-oss 20B could not be run with the standard prompt.

| Design | 8 | 16 | 32 | 64 | 128 |
|---|---:|---:|---:|---:|---:|
| **Gemini 2.5 Flash-Lite, Gemini 3.1 Flash-Lite and gpt-oss 20B group** | | | | | |
| Coordinator | 83.4 | 73.0 | 63.7 | 49.6 | 41.3 |
| State-table coordinator | 72.6 | 68.0 | 65.5 | 54.1 | 50.2 |
| Two-level coordinator | 68.5 | 68.0 | 59.4 | 59.9 | 59.4 |
| District coordinators, compact table | 68.5 | 70.9 | 67.2 | 66.5 | 65.5 |
| Response-threshold drones | 82.2 | 81.0 | 79.3 | 79.8 | 79.2 |
| Best decentralized design | 87.5 | 85.9 | 82.1 | 79.8 | 79.2 |
| **Gemini 2.5 Flash-Lite and Gemini 3.1 Flash-Lite group** | | | | | |
| Coordinator | 88.0 | 77.5 | 69.6 | 60.6 | 54.5 |
| District coordinators, standard prompt | 88.0 | 85.5 | 81.8 | 80.0 | 80.5 |
| Response-threshold drones | 79.6 | 81.8 | 80.6 | 81.7 | 80.4 |

Registered tests stated in the chunk: compact table minus the best decentralized design of each condition at 128 drones was −13.7 (−15.4 to −12.1), "supported; lower in all 18 combinations of model, world and seed"; standard prompt minus response-threshold drones at 128 drones was +0.1 (−1.1 to +1.6), "supported; non-inferiority at 5 points"; the standard-prompt change per doubling from 8 to 128 drones was −2.0 (−3.2 to −0.6), "not supported: the interval reaches beyond 3 points" for the expectation of losing less than 3 points per doubling. Two-level coordinator at 128 drones rescued 50.3%, 67.5% and 60.4% for the three models in the order listed.

### A consensus-based auction

For single tasks the consensus-based bundle algorithm converges to the sequential greedy auction, which the program runs within each group of drones connected by radio. The group pools the newest report of each site and its members' maps of searched cells, assigns its idle drones nearest pair of drone and site first, and sends the rest to the nearest area not fully searched that none of its drones searches.

> "Decentralized allocation therefore held up under the failures that stalled central designs, whether a program or a language model chose. Where a task can be written as a cost for each drone and site, as RescueEnv's can, a classical auction is a strong reference."

Victims rescued (%) on the worlds and seeds of earlier studies. **NatureSwarm** and the coordinator are means of the two Gemini Flash-Lite models; differences in points with a bootstrap 95% interval over seeds. With the base network reaching every drone the auction equals the greedy planner.

| World | Auction | **NatureSwarm** | Auction minus **NatureSwarm** | Coordinator | Greedy planner |
|---|---:|---:|---:|---:|---:|
| 8 drones, no failure | 97.7 | 93.3 | +4.4 [−1.2, +10.0] | 92.1 | - |
| 8 drones, silent base | 97.2 | 94.7 | +2.5 [−1.9, +6.0] | 77.3 | - |
| 8 drones, radio loss | 88.4 | 89.4 | −0.9 [−7.2, +4.9] | 73.6 | - |
| 8 drones, false reports | 84.3 | 85.2 | −0.9 [−12.0, +8.3] | 80.1 | - |
| districts, 8 drones | 87.2 | 82.2 | +5.1 [+2.3, +8.1] | 81.9 | - |
| districts, 32 drones | 85.2 | 82.7 | +2.6 [−0.6, +5.3] | 70.1 | - |
| districts, 128 drones | 85.1 | 81.2 | +3.8 [+1.9, +5.7] | 51.0 | - |
| shared area, simple, reliable | 98.7 | 96.6 | +2.1 [+1.3, +3.0] | 91.4 | 98.3 |
| shared area, simple, silent base | 98.8 | 96.2 | +2.6 [+1.4, +3.8] | 63.2 | 91.1 |
| shared area, simple, radio loss | 93.8 | 95.0 | −1.3 [−3.7, +0.5] | 64.4 | 77.3 |
| shared area, complex, reliable | 85.0 | 78.7 | +6.3 [−2.1, +13.9] | 72.5 | 86.2 |
| shared area, complex, silent base | 87.4 | 79.9 | +7.6 [+4.1, +11.7] | 44.6 | 63.5 |
| shared area, complex, radio loss | 74.1 | 79.6 | −5.5 [−8.3, −2.6] | 55.6 | 61.8 |
| coupled, simple, reliable | 95.1 | 86.6 | +8.5 [+5.6, +10.7] | 72.7 | 91.9 |
| coupled, simple, silent base | 91.0 | 85.9 | +5.1 [+1.2, +9.0] | 50.7 | 73.4 |
| coupled, simple, radio loss | 82.6 | 80.7 | +2.0 [−2.6, +7.0] | 53.2 | 65.9 |
| coupled, complex, reliable | 71.7 | 59.9 | +11.8 [+7.2, +16.0] | 49.2 | 68.1 |
| coupled, complex, silent base | 70.9 | 59.0 | +11.8 [+8.6, +14.7] | 31.1 | 43.9 |
| coupled, complex, radio loss | 59.8 | 51.9 | +7.9 [+2.4, +12.7] | 35.4 | 47.5 |

## Supplementary Note 11: One fixed NatureSwarm setting and main comparisons on new seeds

> "In its default setting (sharing between neighbours, reports fading after 10 time steps), **NatureSwarm** rescued within 1.4 points of the earlier settings (Supplementary Note 5), and on new seeds the six comparisons that carry main-text numbers all held."

Against the coordinator it rescued 21.4 points more with 32 and 128 drones (95% CI 19.9 to 23.0; Fig. 2d), a lead that grew from 12.6 points with 32 drones to 30.3 with 128. With eight drones the two were level (0.2 points, CI −4.2 to 4.3). With a silent base and under radio loss, **NatureSwarm** with a coordinator rescued 16.8 points more than the coordinator (CI 13.0 to 20.6; Fig. 2e). Equivalence within 3 points with the earlier settings was shown only with a coordinator. Two of the changed parameters lowered rescues, and both make the switch wait longer.

Gemini 2.5 Flash-Lite and Gemini 3.1 Flash-Lite, 8 to 12 new seeds. Equivalence required both the bootstrap and the t test; the intervals are unadjusted, so one inside ±3 points can come with equivalence not shown. With 32 or more drones the idle and silence thresholds change nothing, because every drone is idle at the first time step.

| Comparison | Difference, points (95% CI) | Equivalence within 3 points |
|---|---|---|
| The fixed setting against the earlier setting: With a coordinator | −0.5 (−2.1 to 1.1) | equivalent |
| District worlds | +1.4 (−0.7 to 3.8) | not shown |
| Disrupted missions | +0.2 (−2.2 to 2.5) | not shown |
| Reports fade after 5 time steps (default 10); 32 and 128 drones | 0.0 (−1.1 to 0.9) | equivalent |
| Reports fade after 20 time steps | 0.6 (−0.7 to 1.6) | equivalent |
| Reports do not fade | −0.8 (−2.5 to 0.8) | not shown |
| Switch after 3 silent time steps (default 6); teams of eight | 1.5 (−0.7 to 3.7) | not shown |
| Switch after 12 silent time steps | −3.4 (−5.1 to −1.9) | lower |
| Switch at 5 idle drones (default 9); teams of eight | 0.6 (−1.3 to 2.4) | not shown |
| Switch at 17 idle drones; 16 drones | −6.1 (−9.6 to −2.5) | lower |

NatureEnv lacks the positions, search grid and common clock that the default setting needs, so there NatureSwarm ran without its two additions for NatureEnv. It scored 1.2 score points lower over the 24 missions (CI −2.5 to 0.0), equivalent within 3 points; the loss came from one mission, migration without informed birds (−41.2 score points).

### The main comparisons on new seeds

The six comparisons held on the new seeds and on all seeds together (one-sided P at most 0.0012 by the t and sign-flip tests). In real time the original estimate lies outside the new seeds' interval, so the main text gives the estimate over all seeds, 18.9 points; the original six instances had overstated it by 6.1 points. With eight drones the coordinator and response-threshold drones were level on the new seeds (+0.1 points, −7.6 to 7.9), where the original seeds had put the coordinator 8.3 points ahead.

Rows as listed in the chunk (new seeds, 14 instances; then all seeds). Unit is a world instance, the mean over its models; intervals are 95% t intervals:

| Comparison | New seeds | All seeds mean | All seeds 95% CI | Sign |
|---|---:|---:|---:|---|
| Loss per doubling, coordinator minus response-threshold drones | −10.0 | −7.3 | −9.1 to −5.6 | 14 of 14 |
| 128 drones, coordinator minus response-threshold drones | −37.9 | −26.7 | −30.5 to −22.9 | 14 of 14 |
| 128 drones, coordinator minus **NatureSwarm** without fading | - | −27.2 | −31.0 to −23.5 | 14 of 14 |
| Eight drones, coordinator, silent minus working base | −17.8 | −15.1 | −20.2 to −9.9 | 12 of 14 |
| Eight drones, radio loss, **NatureSwarm** with network-wide sharing minus coordinator | +24.1 | +15.5 | +8.7 to +22.3 | 11 of 14 |
| Real time, Argon, **NatureSwarm** minus coordinator | +18.9 | +18.9 | +13.4 to +24.3 | 12 of 14 |

### The default setting in the main figures

With 128 drones in Fig. 3f, **NatureSwarm** rescued 82.5% of victims with Gemini 2.5 Flash-Lite and 80.8% with Gemini 3.1 Flash-Lite. On further seeds (third table) it held its rescues nearly steady as teams grew, while each model's coordinator declined.

Seeds 600 to 602 in the growing-team worlds: victims rescued (%) by team size, means of both world types.

| Model | Design | 8 | 16 | 32 | 64 | 128 |
|---|---|---:|---:|---:|---:|---:|
| Gemini 2.5 Flash-Lite | **NatureSwarm** | 81.9 | 84.0 | 85.8 | 79.2 | 81.5 |
| Gemini 2.5 Flash-Lite | Coordinator | 78.2 | 72.1 | 65.9 | 60.1 | 47.1 |
| Gemini 2.5 Flash-Lite | Response-threshold drones | 74.1 | 76.0 | 76.0 | 78.0 | 78.7 |
| Gemini 3.1 Flash-Lite | **NatureSwarm** | 84.7 | 82.2 | 84.0 | 80.8 | 79.7 |
| Gemini 3.1 Flash-Lite | Coordinator | 90.3 | 82.1 | 74.1 | 69.9 | 63.8 |
| gpt-oss 20B | **NatureSwarm** | 74.3 | 81.8 | 77.9 | 78.4 | 75.2 |
| gpt-oss 20B | Coordinator | 82.4 | 57.4 | 55.8 | 38.2 | 11.8 |
| gpt-oss 20B | Response-threshold drones | 65.0 | 81.4 | 79.9 | 80.2 | 77.9 |

## Supplementary Note 12: Evolution, search methods and levels of selection

> "Coordinator genomes dwindled far more than drift alone would produce, and random search found designs about as good as evolution's. With every central design in the genome, winners again let drones decide for themselves. Neither individual nor group selection moved cooperation among drones far."

### Selection against drift

The seven populations run by smaller models ended with four coordinator genomes among their 70. In 10,000 simulations that kept organizations at random instead of by score, coordinator genomes averaged 50.2% of the last generation (central 90%: 10% to 90%), because mutation flips the gene that sets who decides with equal probability in both directions. Four or fewer arose with probability 4 × 10^−8. Taken singly, three of the seven populations lie inside that range, so the evidence is in the seven together. Six of the seven winners used **NatureSwarm**'s mechanisms (Fig. 5c).

### More search lines

In five more lines each of evolution and random search with the same budget per condition, evolution's winners rescued 3.1 points [−0.8, 7.1] more than random search's on held-out seeds, and the noninferiority test with a 3-point margin held. Both methods' winners beat the coordinator by 5.8 to 21.9 points (Supplementary Fig. 25d). Neighbour sharing was common in the last generation with 64 drones and rare when the base failed, and winners evolved with 64 drones beat the other conditions' winners there by 6.4 points [4.9, 7.8].

### Every central design in the genome

The genome of Methods M4 held two central designs against five self-deciding channels with many variants. The authors added the two-level coordinator, coordinators for each district, the planner-assisted coordinator and **NatureSwarm** with a coordinator, and started each population with these, the coordinator and one genome per self-deciding channel (Gemini 2.5 Flash-Lite). All six winners were **NatureSwarm** genomes or **NatureSwarm** with a coordinator.

| Regime | Winner | Score (%) | Central designs in the last generation (of ten) |
|---|---|---:|---:|
| Eight drones | **NatureSwarm** 11000-con-f0 | 96.7 | 1 |
| Eight drones | **NatureSwarm** 11111-net-f20 | 100.0 | 2 |
| 64 drones | **NatureSwarm** with a coordinator | 98.6 | 0 |
| 64 drones | **NatureSwarm** 11100-con-f10 | 95.8 | 1 |
| Eight drones whose base fails | **NatureSwarm** with a coordinator | 93.3 | 1 |
| Eight drones whose base fails | **NatureSwarm** with a coordinator | 100.0 | 0 |

Victims rescued (%) on held-out seeds: eight drones — Coordinator 80.6 [72.8, 87.8] against **NatureSwarm** default setting 87.8 [80.6, 95.0]; 64 drones — Planner-assisted coordinator 95.0, coordinators for each district 88.3, coordinator 73.1, against **NatureSwarm** default setting 93.6; eight drones whose base fails — Planner-assisted coordinator 72.2 against **NatureSwarm** with a coordinator 83.9.

In **NatureSwarm** codes, the digits mark which of five optional parts are on, con is sharing between neighbours, net is network-wide sharing, and f is the time steps before reports fade (f0, never).

### Levels of selection

In two studies, **NatureSwarm** drones in teams of eight carried cooperative genes that evolved under individual selection, group selection on mixed teams, kin selection on clonal teams or random copying. Every life cycle's final populations rescued 84.9% to 85.3% on held-out missions, between all-selfish teams (77.6%) and fully cooperative **NatureSwarm** (87.7%).

## Supplementary Note 13: PandemicEnv confirmation, controls and earlier studies

PandemicEnv asked whether the same mechanisms help where counties share a budget of alerts. The design was fixed on the Houston region and tested around Dallas on new seeds, where **NatureSwarm** averted 43.8 points [+35.0, +52.5] more of the variant's infections than state coordinators run by the same two Flash-Lite models (Fig. 2h). All three registered tests held (second table, not included in this chunk).

Dallas region, seeds 400 to 402: reductions against no action on the same seed by day 90, means over seeds. The Eva-style allocator is a central allocator after Eva [2].

| Design (counties) | Variant, 16 | 32 | 64 | 256 | 1,024 | All infections, 16 | 32 | 64 | 256 | 1,024 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Oracle (sees true infections) | 60 | 86 | 92 | 96 | 96 | 30 | 48 | 44 | 38 | 18 |
| Detection program | 32 | 67 | 75 | 77 | 81 | 13 | 34 | 32 | 23 | 18 |
| Eva-style allocator | 21 | 44 | 62 | 59 | 66 | 11 | 18 | 20 | 10 | 7 |
| **NatureSwarm**, Gemini 2.5 Flash-Lite | 56 | 72 | 85 | 87 | 94 | 42 | 48 | 49 | 51 | 52 |
| **NatureSwarm**, Gemini 3.1 Flash-Lite | 50 | 73 | 84 | 88 | 94 | 40 | 49 | 48 | 51 | 52 |
| **NatureSwarm** without general alerts, Gemini 2.5 Flash-Lite | 62 | 60 | 78 | 80 | 85 | 32 | 33 | 36 | 21 | 17 |
| **NatureSwarm** without general alerts, Gemini 3.1 Flash-Lite | 58 | 66 | 81 | 83 | 86 | 31 | 36 | 33 | 25 | 17 |
| State coordinator, Gemini 2.5 Flash-Lite | 21 | 43 | 44 | 60 | 46 | 24 | 35 | 36 | 44 | 29 |
| State coordinator, Gemini 3.1 Flash-Lite | 11 | 32 | 41 | 20 | 26 | 19 | 27 | 35 | 35 | 27 |

**Covers:** Opening Argon real-time lead list; real-time worlds and victims growing with the team; Supplementary Note 10 (stronger central designs and a classical auction), Supplementary Note 11 (one fixed NatureSwarm setting and main comparisons on new seeds), Supplementary Note 12 (evolution, search methods and levels of selection), and the start of Supplementary Note 13 (PandemicEnv confirmation, Dallas table) — chunk pages marked NatureSwarm 51–55.
