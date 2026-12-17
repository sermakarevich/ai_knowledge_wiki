> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Gemini 3.6 Flash, the cost of a misplaced order, and Supplementary Notes 5–9
**In one sentence:** The chunk argues that a coordinator's loss per doubling of team size is predicted by the share of orders sent into another district (`β = κg`, with `κ = 0.69`), tests that law in registered out-of-sample tests with mixed success, and then documents NatureSwarm's mechanisms, coordinator-switch variants, behaviour under disruptions and in real time, and its episode price from 128 to 1,024 drones.

## Key points
- In growing-team worlds where districts share no work, an order into another district is wasted; across nine models run at several sizes one slope with a per-model level related the coordinator's score to that share with `κ = 0.69` (within-model `R² = 0.75`; 0.66 to 0.71 with any one model left out).
- The loss per doubling and `g`, the rise of the misplaced-order share per doubling, correlated at 0.83 across seven models, and at 0.55 when Mistral Medium 3.1 and gpt-oss 120B, run only to 32 drones, were included; with `β = κg` the mean error was 3.2 points over all seven models including gpt-oss 20B, a relation found after the runs it describes.
- Of fifteen other forms fitted the same way, none on `D` beat the first form by more than 0.1 points on the 17 larger teams and 15 of 17 held-out points lay inside its 95% interval; on `S` a mechanistic form built on orders into other districts erred least in-sample but more than the law under leave-one-model-out.
- Registered tests were mixed: tests 1 and 4 held, test 2 missed its primary criterion, Argon's projected crossing failed (it still led at 1,024 drones), and test 5 missed its 5-point bar by 0.01 points (mean error 5.01).
- The law assumes a constant loss per doubling with no floor or ceiling and describes teams that grow by districts; Argon's errors grew beyond 128 drones where its misplaced share stopped rising, and in the shared area coordinators with 64 drones fell 19.0 and 13.4 points below the law.
- Removing NatureSwarm's searched-area map cost 6.5 points [4.0, 9.1] at 128 drones, and network-wide sharing instead of neighbours multiplied prompt tokens by 2.8 and cost 5.2 points [2.4, 7.6]; each other mechanism removed changed rescues by about 2 points or less.
- The coordinator-to-NatureSwarm switch replicated with Gemini 3.1 Flash-Lite (+11.6 points [5.1, 19.4] over the coordinator under base silence or radio loss), but neither district leases nor a reversible switch gained over plain NatureSwarm without a coordinator under both registered tests.
- Despite reading 4.5 to 6.3 times as many prompt tokens as Gemini 4 Argon's coordinator, Gemini 2.5 Flash-Lite NatureSwarm cost a fifth to a third as much per episode — US$1.94 against US$7.04 at 1,024 drones — and its real-time lead over coordinators survived pipelining and other tested choices.

---
## Fits and errors by model

The chunk opens with three rows of a fits-and-errors table:

| Model | Values as reported in the chunk |
|---|---|
| Gemini 3.6 Flash | 92.4; 4.2 (0.6 to 6.8); 5.4; 3.7; 2.5; —; 64: +5.4; 128: +5.7; 64: +4.5; 128: +4.3 |
| Gemini 2.5 Flash | 90.2; 5.9 (−0.1 to 13.7); 8.8; 6.0; 5.9; —; 64: −1.3; 128: +0.5; 64: −1.0; 128: +0.8 |
| Llama 4 Maverick | 87.0; 8.0 (4.5 to 11.5); 11.5; 7.9; 7.8; —; 64: +3.2; 128: −0.5; 64: +3.0; 128: −0.7 |

The table caption, verbatim in substance, reads: "_Fits and errors by model. Fitted on 8 to 32 drones: S₈ (%), β (points per doubling) and g, the rise per doubling (points) in the share of site and search orders sent into another district. κg uses κ estimated without the model; β, 8 to 128, the slope up to 128 drones; N*, against the model's response-threshold drones (dashes, none run); errors, observed minus predicted (points)._"

Its footnote states: "_aResponse-threshold drones at two sizes only, too few for a span; the coordinator led at both._"

## The cost of a misplaced order

> "In the growing-team worlds districts share no work, so an order into another district is wasted."

- Across the nine models run at several sizes, one slope with a separate level per model related the coordinator's score to its share of such orders: `κ = 0.69` (within-model `R² = 0.75`; 0.66 to 0.71 with any one model left out).
- The loss per doubling and `g` correlated at 0.83 across the seven models and at 0.55 with Mistral Medium 3.1 and gpt-oss 120B, run to 32 drones only.
- With `β = κg` the mean error was 3.2 points over all seven models, gpt-oss 20B included, "although we found this relation after the runs it describes."

## Other forms

- The first form, on `D`, predicted about as well as the law (second table).
- Fifteen other forms were fitted the same way and scored on the 17 larger teams (Supplementary Table 4a).
- On `D`, none beat the first form by more than 0.1 points, and 15 of 17 held-out points lay inside its 95% interval.
- On `S`, a mechanistic form built on orders into other districts erred least, but more than the law when each model was left out in turn.

Mean absolute error of the law and of other forms, in points (at 64 and 128 drones; 17 larger teams):

| Form | Six models | Seven models | Fitted on 8 to 32 | One model left out |
|---|---|---|---|---|
| Law on `S`, fitted `β` | 3.2 | 4.7 | 5.8 | 5.8 |
| Law on `S`, `β = κg` | 3.1 | 3.2 | 5.4 | — |
| First form, on `D` | 2.8 | 5.0 | 5.4 | — |
| Mechanistic form on `S` | — | — | 5.2 | 6.3 |
| Form that levels off, on `S` | — | — | 5.6 | 5.8 |
| Straight line in team size, on `S` | — | — | 49.6 | — |

Table note: "_Six models: without gpt-oss 20B. The 17 larger teams are the seven models with 64 and 128 drones and Argon with 256, 512 and 1,024. One model left out: each model's parameters fitted without its larger teams and the shared ones without the model. Dashes, not reported._"

## Registered tests

> "Of the four tests of the first form (third table), two held, one missed its primary criterion, and Argon's coordinator, projected to fall behind, still led with 1,024 drones."

The fifth test set `β = κg` for four models never run as coordinators in RescueEnv, from their runs with 8 to 32 drones, before their larger teams ran; its mean error of 5.01 points "missed the bar of 5 points by 0.01; two of the three further criteria held."

| Test | Registered prediction | Outcome |
|---|---|---|
| 1. Gemini 3.6 Flash | H1, H2 and the breakpoint category; `D`(128) within [−0.254, +0.271] | Held; `D`(128) = +0.022 (sheet law-oos1) |
| 2. Gemini 2.5 Flash and Llama 4 Maverick, chosen from calibration data | Primary: a smaller error than carrying `D`(32) forward and than a slope shared by the models. Also H2, H3 and an interval for Gemini 2.5 Flash's breakpoint | Primary failed: error 0.033, against 0.084 for carrying `D`(32) forward and 0.019 for the shared slope. H2 and H3 held, and Gemini 2.5 Flash's breakpoint, 24.9 drones [22.9, 36.7], lay inside its registered interval (sheet law-oos2) |
| 3. Argon beyond 128 drones | Fitted to 128 drones: a crossing, with `D`(1,024) = −0.071 [−0.186, +0.044] | Crossing failed: `D` was +0.026, +0.016 and +0.030 with 256, 512 and 1,024 drones, the last inside the registered interval (Supplementary Table 5) |
| 4. Argon in real time | With the waiting term, the coordinator trails at every size from 16 to 256 drones (probability 0.990 of a crossing below 16 drones) | Held (Supplementary Table 6) |
| 5. Gemini 3.5 Flash-Lite, Gemini 3.8 Flash, Gemini 4 Carbon and Gemini 4 Hydrogen, 64 and 128 drones | H1: mean absolute error with `β = κg` at most 5 points and below that of carrying the 32-drone score forward. H2: the same with the fitted loss. H3: predicted loss per doubling within 3 points of the observed one. H4: whether the coordinator trails its own response-threshold drones with 128 drones | H1 not met, by 0.01 points: 5.01, against 8.95 for carrying forward. H2 not met: 6.30. H3 held, for 4 of 4 models. H4 held, for 3 of 4: Gemini 4 Hydrogen's coordinator, predicted to keep its lead, trailed by 6.2 points. Seven of the eight observed values lay inside the 95% prediction intervals. Across the eleven models run with 128 drones, `g` and the observed loss per doubling correlate at 0.66 |

Table note: "_Tests 1 to 4 used the first form, with D as a fraction of victims; test 5 the law on S, in points, with κ fixed in advance._"

Footnote [a] to test 5: the one value outside its 95% prediction interval, Gemini 3.5 Flash-Lite with 128 drones (−18.3 points), includes an episode whose coordinator sent drones to sites 14 times (287 and 341 in that world's other seeds); without it, in an unregistered check, the mean error is 3.62 points.

## Scope

> "The law, with a constant loss per doubling and no floor or ceiling, describes teams that grow by districts."

- Argon's errors grew beyond 128 drones, where its share of orders into other districts stopped rising.
- In the shared area, where no order crosses districts, the coordinators' rescues held to 32 drones and with 64 fell 19.0 and 13.4 points below the law (Supplementary Note 3), "a late fall that a constant loss per doubling cannot follow."
- Supplementary Table 4b gives the fit of the waiting term for real time.

## Supplementary Note 5: NatureSwarm: mechanisms and settings

> "In NatureSwarm no agent gives orders. Each drone's model picks the drone's next task from its own record, merged with those of drones in radio range. Every drone carries the record, so it survives a failed base or link. Each report says who saw what and when, which guards against reports that mislead (Supplementary Table 2)."

### Mechanisms removed one at a time

In a registered study each mechanism was removed in turn, with Gemini 2.5 Flash-Lite and gpt-oss 20B:

- A map of searched areas sends drones where none has been; removing it cost 6.5 points [4.0, 9.1] with 128 drones.
- Sharing only with neighbours keeps prompts short: network-wide sharing instead multiplied prompt tokens by 2.8 and cost 5.2 points [2.4, 7.6] with 128 drones, a cost that fell on Gemini 2.5 Flash-Lite.
- Removing any of the following changed rescues by about 2 points or less: reports of empty sites, which stop drones being sent there; reports of each drone's task; calls for a second drone at a trapped victim, which needs two; and fading, which stops a stale site from being offered.

### A language model or a program

- Response-threshold drones run as a short program scored 2.7 points [0.6, 4.3] above those run by Gemini 2.5 Flash-Lite.
- NatureSwarm with 16 to 128 drones rescued 13.4 points [11.2, 15.9] fewer as a program (Methods M3; Supplementary Note 3).
- Reason given: "A drone's own record is partial and ageing, and there the model's judgement paid off."

### Settings by study

- The main figures use the default setting, sharing with neighbours and fading, which evolution selected for large teams (Methods M4).
- The replayed episode of Fig. 5b ran without fading.
- The five disrupted missions of Fig. 6a–c,e ran with network-wide sharing and no fading; Supplementary Note 7 reruns those missions in the default setting.
- The settings table also records, among others: NatureEnv with network-wide sharing, no fading, scouts rechecking a site before the quorum and migrating birds pooling headings (Methods M2); and the default setting beside network-wide sharing for disruptions and slow links on new seeds (Supplementary Note 7), with sharing between neighbours and fading selected by evolution in teams of 64 drones before adoption (Methods M4; Supplementary Fig. 25e).

## Supplementary Note 6: NatureSwarm with a coordinator

In NatureSwarm with a coordinator, drones follow a central coordinator until simulator signals show it serves them badly, then decide for themselves (Methods M2; settings in Supplementary Note 5). The chunk asks whether the switch holds with a second model and whether two finer switches gain over it, and reports: "It held, and neither refinement gained over NatureSwarm without a coordinator."

### A second model

- With Gemini 3.1 Flash-Lite and the thresholds unchanged, the switch rescued 11.6 points [5.1, 19.4] more than the coordinator where the base fell silent or radios lost range.
- As teams grew, it stayed within the registered margin of 3 points of the better of the coordinator and NatureSwarm.
- In the eight-drone missions without a failure or with false reports, drones switched only on their own, after six silent time steps out of the base's radio range: nine idle drones cannot queue in a team of eight, and no reply had half its orders unusable.
- Fig. 2d,e show a later study (Supplementary Note 11).

### Coordinator leases

Leases apply the switch district by district, and a released district can be readmitted. With Gemini 4 Argon at the base and Gemini 2.5 Flash-Lite drones in teams of 32, leases rescued 1.0 points more than Argon's coordinator and 2.8 more than NatureSwarm without a coordinator; neither difference held under both tests.

Lease settings from the table:

- Each district of eight drones holds a lease that is central (its drones follow the coordinator's orders) or local (they decide as in NatureSwarm).
- Release when the district's idle drones wait 4 time steps on average for a usable order or fewer than half of its orders were usable; a drone that hears nothing from its base for six time steps decides for itself.
- Readmission: every fourth time step the base may readmit one released district if it hears from at least half of its drones and serves the central districts promptly (mean wait at most 1 time step, at least 80% of orders usable); a district released again soon after readmission waits twice as long before the next readmission.
- Late orders: an order that arrives more than 4 time steps late is not carried out.
- Districts kept: at most as many as the span-of-control law allows (Methods M5): one under the smaller models and every district under Argon.
- Variant: the coordinator's model grants and releases the leases.
- Events: base network silent; radio range cut to 3 cells; coordinator replies 4 time steps late; an outage or slow replies in half of the districts; each for 15 or 20 time steps, early or late in the mission.

### A reversible switch

> "Drones that switch never return to the coordinator, even when it could serve them again."

- In the reversible switch a district leaves when too few of its recent orders are usable and returns when nine in ten are.
- With the two Gemini Flash-Lite models on new seeds, it rescued 14.7 points [12.5, 16.8] more than the coordinator in episodes with events, and its leads over NatureSwarm without a coordinator and over the one-way switch did not hold.
- Returning gained nothing, "because with these two models NatureSwarm had a higher mean than the coordinator in 26 of 28 development conditions."

Reversible-switch settings from the table:

- A usable order arrives within one decision cycle of the coordinator, names an option on the drone's list, keeps the drone in its district and does not send more drones to a site than the site needs; a drone carries out a usable order and otherwise decides for itself as in NatureSwarm.
- A district stops following the coordinator when fewer than three quarters of the orders of its last three cycles were usable, and returns when nine in ten are.
- Conditions: no event with 8 and with 64 drones; 8 drones reinforced to 64 at time step 15; the base silent twice; replies four time steps late in half of the districts.

### The switch and its refinements, in numbers

Differences in points of victims rescued, with 95% intervals and registered-test outcomes:

| Comparison | Difference [95% CI] | Registered test |
|---|---|---|
| Switch (Gemini 3.1 Flash-Lite) minus coordinator, base silent or radio loss (12 mission-seed cells) | 11.6 [5.1, 19.4] | Held under both tests after Holm correction |
| Switch minus the better of the coordinator and NatureSwarm, growing teams (within 3 points; 30 cells) | −0.2 [−0.8, +0.3] | Held under both tests |
| Leases minus Argon's coordinator, across the events | +1.0 [+0.1, +2.0] | Did not hold under both tests |
| Leases minus NatureSwarm without a coordinator, across the events | +2.8 [+0.3, +5.3] | Did not hold under both tests |
| Leases minus Argon's coordinator, no event (non-inferiority margin of 3 points) | +1.6 [+0.0, +3.6] | Held under both tests |
| Reversible switch minus coordinator, episodes with events | 14.7 [12.5, 16.8] | Supported |
| Reversible switch minus NatureSwarm without a coordinator, episodes with events | 1.0 [−0.8, 2.5] | Not supported |
| Reversible switch minus one-way switch, episodes with events | 0.4 [−1.1, 1.8] | Not supported |
| Reversible switch minus better fixed design, no event, 64 drones (within 3 points) | −0.8 [−1.7, 0.3] | Supported |
| Reversible switch minus better fixed design, no event, 8 drones (within 3 points) | −6.7 [−10.9, −1.9] | Not supported |

Table notes: leases in simple and complex worlds with 32 drones, units are world instances with 95% bootstrap intervals; the reversible switch used 20 world instances, and with eight drones and no event the difference was −13.3 points with Gemini 2.5 Flash-Lite and −0.1 with Gemini 3.1 Flash-Lite.

## Supplementary Note 7: Disruptions and slow links

The disrupted missions of Fig. 6a–c,e ran NatureSwarm with network-wide sharing, whereas most main figures use its default setting, sharing between neighbours with fading (Supplementary Note 5). On new seeds the default setting came within one point of network-wide sharing.

### The default setting on new seeds

In a registered study both settings and the coordinator were run in the four 8-drone missions and with slow, lossy links in simulated real time:

- Across the three disruptions the default setting rescued 10.1 points [6.2, 14.7] more than the coordinator, and with slow, lossy links 13.0 points [6.9, 19.1] more; both registered tests held.
- It differed from network-wide sharing by +0.6 points [−1.0, +2.4] under the disruptions and by −0.5 points [−2.3, +1.7] with slow links, inside the registered equivalence band of ±5 points.
- With slow links the coordinator's drones spent 49% of their time waiting for orders, and those of NatureSwarm 2%.

| Condition | Default setting minus coordinator | Network-wide sharing minus coordinator |
|---|---|---|
| No failure (8 drones) | −0.3 [−6.9, +5.6] | +0.0 [−6.6, +5.6] |
| Base silent (8 drones) | +16.7 [+11.1, +22.6] | +15.3 [+9.0, +22.2] |
| Radio loss (8 drones) | +12.2 [+6.6, +18.1] | +11.8 [+6.6, +18.1] |
| False reports (8 drones) | +1.4 [−6.2, +8.3] | +1.4 [−5.6, +10.1] |
| Slow, lossy links (32 drones) | +14.9 [+7.6, +21.2] | +14.2 [+8.0, +20.1] |
| Slow, lossy links (64 drones) | +11.1 [+2.8, +17.4] | +12.8 [+7.6, +17.0] |

Table note: NatureSwarm minus the coordinator in points of victims rescued; Gemini 2.5 Flash-Lite and Gemini 3.1 Flash-Lite, eight seeds in the missions and four in the clustered and wildfire worlds; 95% cluster-bootstrap intervals over seeds.

### Other designs under the disruptions

- Every report and order of a central design passes through its base, whatever model runs it.
- Argon's coordinator, with eight drones, lost 13.3 points [4.4, 23.3] when the base fell silent, a loss supported by the bootstrap test alone.
- The greedy planner, which uses no language model, lost 14.4 points [11.1, 19.4] over slow, lossy links.
- Each of these losses exceeded those of NatureSwarm with network-wide sharing, which lost at most 1.4 points, and 2.5 over slow, lossy links (Fig. 6b).

| Model | Design | Base silent | Radio loss | False reports |
|---|---|---|---|---|
| Gemini 2.5 Flash-Lite | Response-threshold drones (corrected) | +1.9 | −1.9 | −3.7 |
| Gemini 2.5 Flash-Lite | Coordinator | −16.7 | −11.1 | −6.5 |
| Gemini 2.5 Flash-Lite | NatureSwarm, default setting | −0.9 | −5.6 | −3.7 |
| Gemini 3.1 Flash-Lite | Coordinator | −7.4 | −13.9 | −2.8 |
| Gemini 3.1 Flash-Lite | NatureSwarm, default setting | +3.7 | −0.9 | +3.7 |
| Gemini 4 Argon | Coordinator (points lost [95% CI]) | 13.3 [4.4, 23.3] | 14.4 [11.1, 18.9] | 3.3 [1.1, 5.6] |
| No model | Greedy planner (points lost [95% CI]) | 14.4 [8.9, 22.2] | 32.2 [28.9, 35.6] | 2.2 [0.0, 4.4] |

Table note: designs in the three RescueEnv disruption missions, against the same mission without the disruption; upper rows are score change on the same seed, six seeds; Argon's coordinator eight drones, five seeds; the two-level coordinator is not shown because in eight-drone missions the team forms a single group.

### Programs

- Run as a program across the three RescueEnv disruptions, NatureSwarm still rescued 8.3 points [2.2, 14.5] more than Gemini 2.5 Flash-Lite's coordinator, a lead that held under both registered tests.
- A central coordinator written as a program, distinct from the greedy planner, rescued 15.1 points [9.3, 21.9] more than that model's coordinator (descriptive).

## Supplementary Note 8: Price of an episode with 128 to 1,024 drones

In NatureSwarm every drone calls its own model, so a team might cost more than a central coordinator. Run by Gemini 2.5 Flash-Lite, NatureSwarm read 4.5 to 6.3 times as many prompt tokens as Gemini 4 Argon's coordinator, with a model priced at about a twentieth. An episode therefore cost a fifth to a third as much (Fig. 2f), and with 1,024 drones US$1.94 against US$7.04 (mean of both worlds).

List prices at the time, per million prompt and output tokens: US$2 and US$10 for Argon; US$0.10 and US$0.40 for Gemini 2.5 Flash-Lite. Supplementary Fig. 1 shows the victims rescued, and Supplementary Note 14 the message board's price.

Calls, prompt tokens (millions) and list price of one episode; the last column is NatureSwarm's price as a share of the coordinator's; the response-threshold drones' 128-drone cells are not listed:

| World | Drones | Argon coordinator calls | Argon tokens | Argon US$ | NatureSwarm calls | NatureSwarm tokens | NatureSwarm US$ | Response-threshold drones US$ | NatureSwarm / coordinator |
|---|---|---|---|---|---|---|---|---|---|
| simple | 128 | 29 | 0.35 | 0.889 | 1,348 | 2.16 | 0.262 | — | 29% |
| simple | 256 | 30 | 0.72 | 1.728 | 2,712 | 4.38 | 0.527 | 0.356 | 30% |
| simple | 512 | 30 | 1.44 | 3.407 | 5,549 | 9.00 | 1.079 | 0.744 | 32% |
| simple | 1,024 | 30 | 2.90 | 6.800 | 10,986 | 18.02 | 2.161 | 1.455 | 32% |
| complex | 128 | 29 | 0.38 | 0.971 | 1,151 | 1.79 | 0.217 | — | 22% |
| complex | 256 | 30 | 0.78 | 1.850 | 2,256 | 3.52 | 0.426 | 0.334 | 23% |
| complex | 512 | 30 | 1.57 | 3.638 | 4,469 | 7.11 | 0.854 | 0.668 | 23% |
| complex | 1,024 | 30 | 3.15 | 7.277 | 8,884 | 14.26 | 1.718 | 1.302 | 24% |

## Supplementary Note 9: Real time

> "In real time the simulation keeps running while a model writes its reply, and decentralized teams led the central coordinator there (Fig. 6d; Supplementary Note 11). We asked whether that lead came from our choices of calls, timing and worlds. It survived each of them."

### Calls and timing

- The tested coordinator waits for each reply before it sends the next orders, so a pipelined coordinator was added that keeps up to four calls in flight.
- With Argon and 32 drones, NatureSwarm led both coordinators, and both leads held (first table).
- With Gemini 2.5 Flash-Lite, no time step or model latency in the range tested reversed the lead.
- Decentralized teams gain because all their drones can call the model at once, so each of Argon's teams was also allowed at most four calls in flight, and NatureSwarm still led (Fig. 6d, open markers).

The chunk ends at the header of this note's first table ("Model, drones — NatureSwarm compared with — Lead, points [95% CI]"), so no rows from that table are reproduced here.

**Covers:** Fits-and-errors table rows for Gemini 3.6 Flash, Gemini 2.5 Flash and Llama 4 Maverick; the cost of a misplaced order, other fitted forms, registered tests 1–5, and scope of the span-of-control law (NatureSwarm pp. 44–45); Supplementary Note 5, mechanisms and settings (pp. 45–46); Supplementary Note 6, NatureSwarm with a coordinator, including leases and the reversible switch (pp. 46–48); Supplementary Note 7, disruptions and slow links (pp. 48–49); Supplementary Note 8, price of an episode with 128 to 1,024 drones (p. 49); Supplementary Note 9, real time, prose only as the chunk ends mid-table (pp. 49–50).
