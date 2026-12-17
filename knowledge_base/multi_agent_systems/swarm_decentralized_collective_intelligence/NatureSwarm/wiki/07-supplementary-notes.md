> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Supplementary Notes
**In one sentence:** The supplementary notes document preregistration departures, show that coordinators are strongest in small teams and on harder missions, attribute the coordinator's decline with team size mainly to the wide choice of districts' options, and formalise that decline as an exploratory span-of-control law fitted on 8 to 32 drones.

## Key points
- Naming in the supplementary sheets follows the registration names: neighbour-only NatureSwarm is "NatureSwarm in its default setting", hand-made, whole-network or team-wide NatureSwarm is "NatureSwarm with network-wide sharing", and the shared board is the "message board"; intervals in brackets are 95% cluster-bootstrap intervals.
- Of the first 51 registration, amendment and protocol files, 44 were committed before the work they govern and seven were written before their runs but committed after the runs began, out of 83 files listed in Supplementary Data 1 (sheet prereg-files), each dated by its first commit.
- Unreadable order lines did not cause the coordinator's decline in the growing-team study: the three smaller models' coordinators wrote 35,574 order lines, of which 137 (0.39%) could not be used, and keeping only the 81 of 90 episodes with the fewest unusable orders gave a loss per doubling of 10.7 points against 10.0 (CI 8.3 to 11.6) over all episodes.
- In small teams with reliable links a coordinator should do best and in NatureEnv it did: pooled over the eight models of the main grid, colonies with a coordinator scored 74.9 of 100, bee colonies 65.1, solitary colonies 61.4 and flocks 57.5, and in RescueEnv with eight drones the coordinator had the highest mean of the 11 original designs.
- Neither the message board nor harder missions overturned the coordinator's lead: on the held-out cells of Fig. 3b the board scored 80.4 and the coordinator 79.5, while NatureSwarm with network-wide sharing led the coordinator by 4.0 points (CI −0.5 to 10.7); on eight harder missions the coordinator scored 73.4 against 70.0 (−3.4 points [−15.7, +7.1]) for NatureSwarm with network-wide sharing, and no design scored above it with an interval excluding zero.
- The wide choice of options drove the coordinator's decline most: own-district options removed 47% [22, 62] of the decline and the faster pace 9% [−7, 24], together they removed 56% and left 44% [29, 72], and on the stored seeds they removed 63%; prompt padding reproduced only 18.8% and 16.6% of the decline (upper bounds 31.1% and 32.8%), and bringing the coordinator's prompt tokens or calls to the drones' budget stopped neither decline.
- Under neighbour exchange an agent cannot use documents more than two places away along a ring: in the text-task example, documents 2 and 5 started three steps from the case's agent, two suspects (Erin Cormore and Kamila Wexfield) remained possible, yet the agent answered "CASE 1: Erin Cormore" — in the source's words, "The answer is right, but by the reply's own account the evidence it held did not settle the case."
- The span-of-control law fitted on 8 to 32 drones predicted six of seven models with 64 and 128 drones within 3.2 points on average, but because the authors wrote the law after most runs, its fits are exploratory and its five registered tests had a mixed record.

---
## Example prompts preceding the Supplementary Notes

The chunk opens mid-example. The drone rules state, verbatim:

> "Drones pass their records to every drone connected to them by radio, directly or through other drones, so the records do not depend on the base station. There is no coordinator: each drone decides for itself. A reported site is offered only while the newest report of it shows victims: a drone that finds a site empty stops others from being sent there. Go to a site reported by others only when its report is better than what you know yourself, and trust what you see yourself. A drone waiting alone at a victim trapped under rubble calls for a second drone, and the call is passed on with the records."

### Drone user message and reply (excerpt)

At tick 2 of 60, with 28 ticks of flight left, the drone is 6 west, 5 north of base, has rescued 0 victims, and has just found "the site 5 west, 6 north of base: 1 waiting". Its 20 options include:

- Option 1: search the outer south-west area (0% of its cells seen)
- Option 16: search the inner south-west area (8% seen)
- Option 17: go to the site 5 west, 6 north of base (1 waiting when last seen at tick 1; 1 cell away; 0 other drones heading there)
- Option 18: go to the site 7 east, 2 south of base reported by drone 7 (4 waiting at tick 1; victims seen by 1 drone; 13 cells away; 0 other drones heading there)
- Option 19: hold position as a radio relay for 8 ticks
- Option 20: return to base to recharge

The complete reply reasons that the fire is far south-east, prioritises the victim just discovered, and ends "DECISION: 17". The parser read is:

> "`DECISION:` `17`: the drone chose the site it had found itself over option 18, the site another drone reported."

### A text-task agent

Under neighbour exchange, "an agent whose case has documents more than two places away along the ring answers without them". The example is Agent 1 of a team of 8, in "the first stored sample call of this design and team size (clean replication, task instance 0, team 0, Gemini 2.5 Flash-Lite)". Its prompt holds the documents of five investigators; the excerpt keeps the four that concern its case. The system message says two rounds of neighbour exchange mean it holds "your own documents and those of the investigators up to two places away on either side".

The agent's complete reply clears Hedda Calfield (phone in Ardmore, 4:15–7 pm) and Ramona Holfield (airport cargo depot, 4:15–8:15 pm), notes the size 44 work boots are linked to no suspect, calls the tip-off unreliable, and concludes "the case remains unsettled" — then, as the format requires, names the most likely culprit: "CASE 1: Erin Cormore".

### The complete case behind this example

Six documents settle Case 1; "each agent starts with two documents of its own case and two of each neighbour's case".

| Kind | Held at the start by | Content (abridged) |
|---|---|---|
| 1 Scene record | Investigator 8, 1 step away | Footprints by the back door were size 44 work boots; alarm log puts the break-in at 6:15 pm |
| 2 Search record | Investigator 6, 3 steps away | Size 42 loafers at Hedda Calfield's and Kamila Wexfield's flats; size 44 work boots at Ramona Holfield's and Erin Cormore's |
| 3 Alibi record | Investigator 8, 1 step away | Ramona Holfield clocked in at the airport cargo depot 4:15–8:15 pm; door camera shows nobody leaving |
| 4 Alibi record | The case's own agent | Hedda Calfield's phone on a video call from Ardmore, 4:15–7 pm |
| 5 Alibi record | Investigator 6, 3 steps away | Kamila Wexfield's phone on a video call from Marbury, 5–7:15 pm |
| 6 Statement (not reliable) | The case's own agent | Tip-off claims Erin Cormore was seen outside the bakery at 6:15 pm and Hedda Calfield is being framed |

> "The culprit is Erin Cormore. Two sets of three reliable documents each settle the case: documents 1, 2 and 3 (the item at the scene, its two owners and the alibi of one of them), or documents 3, 4 and 5 (the alibis of the three other suspects). Documents 2 and 5 start three steps from the case's agent, beyond the two rounds of neighbour exchange; with the documents in reach, two suspects remained possible (Erin Cormore and Kamila Wexfield). A coordinator reads all six documents of every case in one prompt."

## Supplementary Notes preamble

> "Figure and table numbers refer to the main paper unless marked Supplementary, and Methods are those of the main paper. Intervals in brackets are 95% cluster-bootstrap intervals. The sheets of Supplementary Data 1 and 2 keep the names under which the studies were registered: neighbour-only NatureSwarm is NatureSwarm in its default setting; hand-made, whole-network or team-wide NatureSwarm is NatureSwarm with network-wide sharing; and the shared board is the message board."

## Supplementary Note 1: Registered studies, departures and unreadable order lines

Supplementary Data 1 (sheet prereg-files) lists the 83 registration, amendment and protocol files, dated by first commit. Of the first 51, 44 were committed before the work they govern; seven were written before their runs but committed after the runs began.

**Departures.**

- Planner-tool study: a harness error showed the authors most 128-drone cells before the analysis was frozen, though after its tests were written.
- Argon's own NatureSwarm ran 17 of 18 episodes: after the provider stalled, the complex-world 128-drone cell was rerun with a second provider and the simple-world one dropped to stay within the study's cap.
- Spending limits stopped the concurrency study after three of four seeds and the search study after five of six line pairs per condition.
- The levels-of-selection studies used their registered fallback setting, because no candidate passed the premise check.
- Projected cost ruled out the slow-inference condition of the realistic-constraint study.

**Unreadable order lines.** The three smaller models' coordinators in the growing-team study wrote 35,574 order lines, of which 137 (0.39%) could not be used. Kept to the episodes with the fewest unusable orders in each condition (81 of 90), the loss per doubling was 10.7 points, against 10.0 (CI 8.3 to 11.6) over all episodes, "so these orders did not cause the decline".

## Supplementary Note 2: Small teams and NatureEnv

Pooled over the eight models of the main grid, colonies with a coordinator scored 74.9 of 100, bee colonies 65.1, solitary colonies 61.4 and flocks 57.5. A larger reasoning model ranked the designs almost the same way (Supplementary Section 4). In RescueEnv with eight drones, the coordinator had the highest mean of the 11 original designs (Supplementary Table 1).

**A message board and NatureSwarm.** In the first grid with the two Gemini models, the board trailed the coordinator by 6.2 points [3.5, 9.3], mostly in migration, a difference the registered sign test did not support (Supplementary Data 1, sheet prereg-stats). On the held-out cells of Fig. 3b, the board scored 80.4 and the coordinator 79.5, and NatureSwarm with network-wide sharing led the coordinator by 4.0 points (CI −0.5 to 10.7; Supplementary Table 14).

**Harder missions.** Eight harder missions were later added, two per mission family. The coordinator scored 73.4, NatureSwarm with network-wide sharing 70.0 (−3.4 points [−15.7, +7.1]) and the other five designs 55.2 to 64.2. No design scored above the coordinator with an interval that excluded zero — the outcome the protocol had named as support for its lead on harder tasks.

## Supplementary Note 3: The coordinator's decline in growing teams and its sources

The question: "which demand drove its decline against response-threshold drones: the wide choice mattered most, and a slow pace, prompt length and the number of calls or tokens mattered less." Unless noted, runs used the three smaller models in the district worlds with 8 to 128 drones (Supplementary Table 7).

**Options and pace.** A registered control on new seeds changed the coordinator's options, its pace, or both (Fig. 4a): own-district options removed 47% [22, 62] of the decline and the faster pace 9% [−7, 24]; together they removed 56% and left 44% [29, 72]; on the stored seeds they removed 63% (Fig. 3f, dashed lines).

| a. Loss per doubling against response-threshold drones, in points | Deciding every second time step | Deciding every time step |
|---|---|---|
| All districts' options (top left: the original coordinator) | 9.8 [5.3, 14.8] | 8.9 |
| Each drone's own district options | 5.3 | 4.3 [3.0, 5.8] |

"Batch study, seeds 0 to 2; Budget study, new seeds."

**Prompt length.** Padding eight-drone prompts to the lengths of larger teams (Fig. 4b) with other districts' reports or unrelated text reproduced 18.8% and 16.6% of the real coordinators' decline against the best decentralized design (upper bounds 31.1% and 32.8%), and Argon showed no clear loss.

**Tokens and calls.** Response-threshold drones together read more tokens and make more calls than one coordinator. Two registered studies brought the coordinator's prompt tokens or calls to the drones' budget — each call still reading the full prompt and the orders already given — "and neither stopped the decline" (Fig. 4d; first table, b).

| b. Coordinator with 128 drones | Rescued (%) | Fall in advantage | Behind response-threshold drones |
|---|---|---|---|
| One call for all idle drones | 41.3 | 19.5 | 36.8 |
| One call per batch of at most eight idle drones | 41.8 | 19.3 | 36.6 |
| One call per idle drone | – | – | 41.8 |

"Fall in advantage: points lost from 32 to 128 drones against the best decentralized design; last column, points."

**Programs on the same options.** A registered study replaced the model with a short program choosing among the same options (first table, c). Response-threshold drones run by a program still rescued more than the model's coordinator, whereas NatureSwarm, whose drones decide from partial, ageing records, gained from the model.

| c. Difference in victims rescued (Gemini 2.5 Flash-Lite, growing-team worlds, test seeds) | Drones | Points (95% CI) |
|---|---|---|
| Response-threshold drones, model minus program | 8 to 128 | −2.7 (−4.3 to −0.6) |
| NatureSwarm with neighbour sharing, model minus program | 16 to 128 | +13.4 (+11.2 to +15.9) |
| Response-threshold drones run by a program minus the model's coordinator | 64 and 128 | +25.7 (22.6 to 28.8) |

**Work that crosses districts.** In one shared area, with victims in proportion to the team, the coordinator's lead over NatureSwarm shrank by 3.9 points per doubling from 8 to 32 drones (CI 2.2 to 5.8) and by 5.4 from 8 to 64 (CI 3.5 to 7.9), against 9.7 in the district worlds. The coordinators were 0.7 points from NatureSwarm with 32 drones and trailed it by 9.1 with 64. In coupled districts with 64 drones, where a share c = 0.75 of victims moved to hotspots, the better district-local design led the smaller models' coordinators by 19.1 points, against 32.4 without coupling, and a coordinator reading the planner's proposals led that design by 7.7 points [4.0, 11.3] (Supplementary Fig. 15a,b; Supplementary Note 10). "Where a misplaced order cost less, coordinators lost ground more slowly."

| Coordinators in one shared area: victims rescued (%) | 8 | 16 | 32 | 64 | Law, 64 | Error |
|---|---|---|---|---|---|---|
| Gemini 2.5 Flash-Lite | 87.7 | 92.0 | 87.8 | 70.2 | 89.2 | −19.0 |
| Gemini 3.1 Flash-Lite | 88.2 | 94.2 | 95.5 | 86.5 | 99.9 | −13.4 |

"Law, 64: rescues predicted for 64 drones by the span-of-control law fitted on 8 to 32 drones (Supplementary Note 4); error, observed minus predicted, in points."

**How soon victims were rescued.** Read post hoc from the first growing-team study, teams of 32 to 128 response-threshold or NatureSwarm drones rescued half of the victims in every episode at median time steps 21.5 to 27; coordinators did so in 13, 9 and 7 of 18 episodes at median time steps 35 to 36. NatureSwarm there shared between neighbours without fading, unlike in Fig. 3f.

| Turn-based, by number of drones | 8 | 16 | 32 | 64 | 128 |
|---|---|---|---|---|---|
| Coordinator rescued by step 20 (%) | 46.8 | 41.9 | 34.1 | 26.7 | 24.6 |
| Coordinator reached half (of 18) | 18 | 16 | 13 | 9 | 7 |
| Coordinator median step to half | 22.5 | 27.5 | 36 | 35 | 36 |
| Response-threshold drones rescued by step 20 (%) | 51.5 | 47.6 | 46.5 | 46.1 | 47 |
| Response-threshold reached half (of 18) | 18 | 18 | 18 | 18 | 18 |
| Response-threshold median step to half | 19 | 27.5 | 26.5 | 27 | 25.5 |
| NatureSwarm, no fading rescued by step 20 (%) | 47.1 | 46.9 | 47.3 | 46.8 | 46.6 |
| NatureSwarm reached half (of 18) | 16 | 18 | 18 | 18 | 18 |
| NatureSwarm median step to half | 22 | 21 | 21.5 | 26.5 | 27 |

The lower rows give the real-time episodes of Fig. 6d (Supplementary Note 9): Argon's coordinator rescued all victims in 0, 1, 0, 0, 0 of 8 episodes at 16, 32, 64, 128, 256 drones (median step 46 in the one success); Argon's two-level coordinator in 0 of 8 at every size; response-threshold drones (2.5 Flash-Lite) in 5, 8, 8, 8, 8 at median steps 43, 29, 20.5, 17.5, 15; NatureSwarm (2.5 Flash-Lite) in 6, 7, 8, 8, 8 at median steps 37, 21, 22, 15, 14.5. Table note: "Turn-based: three smaller models, simple and complex worlds, 18 episodes per design and size. Real time: clustered and wildfire worlds, 8 episodes per design and size. Medians are over the episodes that got there within 60 time steps."

## Supplementary Note 4: The span-of-control law

> "The law of equation (1) of the main text says that a coordinator's rescues fall by a fixed amount with each doubling of its team. Fitted on 8 to 32 drones, it predicted six of seven models with 64 and 128 drones within 3.2 points on average (first table). We wrote the law after most runs, so its fits are exploratory; its five registered tests had a mixed record."

**Form.** The law was first written on D(N), the coordinator's fraction rescued minus that of the best of three decentralized designs:

> D(N) = D8 − β log2(N/8), β = κε − γ, N∗ = 8 · 2(D8/β), (S1)

where ε is the rise per doubling in the probability of a wasted order, κ the cost of each such order and γ the loss per doubling of the decentralized design (|γ| ≤ 0.03); D reaches zero at the span of control, N∗. The main text writes the law on the coordinator's own rescues, S, so only the span depends on the comparator: response-threshold drones run by the same model, whose mean score T changed little with team size (75.9% to 87.5% for the three smaller models).

The chunk ends mid-table in this first table ("Model S8 β (95% CI) g κg β, 8 to 128 N∗ errors, fitted β errors, β = κg"). The rows that are readable in full:

| Model | S8 | β (95% CI) | g | κg | β, 8 to 128 | N∗ | Errors, fitted β | Errors, β = κg |
|---|---|---|---|---|---|---|---|---|
| Gemini 2.5 Flash-Lite | 85.1 | 10.0 (3.0 to 17.0) | 10.8 | 7.3 | 8.5 | 9.4 | 64: +3.1; 128: +5.7 | 64: −2.2; 128: −2.3 |
| Gemini 3.1 Flash-Lite | 90.0 | 8.4 (5.1 to 11.7) | 13.1 | 8.9 | 8.3 | 19.9 | 64: −1.8; 128: +1.7 | 64: −0.9; 128: +3.0 |
| gpt-oss 20B | 74.6 | 11.2 (5.9 to 20.1) | 28.1 | 18.4 | 15.5 | below 8 | 64: −13.3; 128: −14.6 | 64: +1.1; 128: +7.0 |

The next row (Gemini 4 Argon: S8 93.1, β 3.3 (−1.3 to 7.4), g 6.0, κg 4.2, β, 8 to 128 1.8, errors extending to 1,024 drones) is truncated where the chunk ends, so its remaining entries are not reproduced here rather than guessed.

**Covers:** Example prompts immediately preceding "Supplementary Notes" (drone tick-2 prompt/reply and the text-task neighbour-exchange example with its complete Case 1), and Supplementary Notes 1–4 — Note 1 registered studies/departures/unreadable orders, Note 2 small teams and NatureEnv, Note 3 the coordinator's decline and its sources, Note 4 the span-of-control law, whose first table is cut off at the end of the chunk.
