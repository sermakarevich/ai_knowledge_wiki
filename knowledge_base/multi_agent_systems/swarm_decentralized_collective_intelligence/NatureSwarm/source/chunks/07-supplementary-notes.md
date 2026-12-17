# **Supplementary Notes**

```
doing.
Drones pass their records to every drone connected to them by radio,
directly or through other drones, so the records do not depend on the base
station.
There is no coordinator: each drone decides for itself.
A reported site is offered only while the newest report of it shows victims:
a drone that finds a site empty stops others from being sent there.
Go to a site reported by others only when its report is better than what you
know yourself, and trust what you see yourself.
A drone waiting alone at a victim trapped under rubble calls for a second
drone, and the call is passed on with the records.

```

**User message (excerpt)**

```
Tick 2 of 60. Battery: 28 ticks of flight left.
You are 6 west, 5 north of base (inner north-west area), 6 cells from base
(2 ticks of flight). You are within radio range of the base network.
You have rescued 0 victims so far.
Fire: burning in the outer south-east area; the nearest flames are 18 cells
south-east of you.
Since your last decision: You found the site 5 west, 6 north of base: 1
waiting.
What the other drones are doing, from your record:
- drone 0 (tick 2): searching the inner east area
- drone 1 (tick 2): searching the inner west area
- drone 3 (tick 2): searching the outer west area
- drone 4 (tick 2): deciding what to do next
- drone 5 (tick 2): searching the outer north-east area
- drone 6 (tick 2): searching the outer west area
- drone 7 (tick 2): deciding what to do next
Options:
1. Search the outer south-west area (you and the drones you heard from have
  seen 0% of its cells)
[...]
16. Search the inner south-west area (you and the drones you heard from have
  seen 8% of its cells)
17. Go to the site 5 west, 6 north of base and rescue the victims there (1
  waiting when you last saw it at tick 1; 1 cells from you; 0 other drones
  heading there or working there)
18. Go to the site 7 east, 2 south of base reported by drone 7 (4 waiting
  when it saw the site at tick 1; victims seen there by 1 drone; 13 cells
  from you; 0 other drones heading there or working there)
19. Hold position here as a radio relay for 8 ticks
20. Return to base to recharge

Think briefly (at most four short sentences). Then end your reply with the
requested lines, each on its own line, exactly in the form shown, with a
single number after each label.
DECISION: <option number>

```

**Reply (complete)**

```
The fire is far to the southeast, so it’s not an immediate threat. I
recently discovered a victim at my current location (5 west, 6 north). Since
no other drones are heading there, I should prioritize rescuing this victim.
Option 17 is the best choice.

DECISION: 17

```

**Parser read:** `DECISION:` `17` : the drone chose the site it had found itself over option 18, the site another drone reported.

**A text-task agent.** Under neighbour exchange, an agent whose case has documents more than two places away
along the ring answers without them. Agent 1 of a team of 8 answers such a case in the first stored sample call of
this design and team size (clean replication, task instance 0, team 0, Gemini 2.5 Flash-Lite). Its prompt holds the
documents of five investigators; the excerpt keeps the four that concern its case.

**System message (excerpt)**

```
You are an investigator in a team of 8 investigators who work through a set
of theft cases together. In every case exactly one of four suspects

```

**NatureSwarm** 40

```
committed the theft. The evidence about each case is spread over short
documents, and each investigator holds only some of them.
[...]
The investigators sit in a ring. For two rounds, every investigator passed
all the documents it held to its two neighbours, so you hold your own
documents and those of the investigators up to two places away on either
side. You decide your own case.

```

**User message (excerpt)**

```
Your case:
Case 1: the theft of the till’s takings from the Copper Lane Bakery on
Tuesday at about 6:15 pm. Suspects: Hedda Calfield, Erin Cormore, Kamila
Wexfield, Ramona Holfield.

Documents you hold (your own and those passed to you by the investigators up
to two places away):

Investigator 1 (you):
- A tip-off by email claims Erin Cormore was seen outside the Copper Lane
  Bakery at 6:15 pm on Tuesday, and that Hedda Calfield is being framed.
- Phone records show Hedda Calfield’s phone on a video call from Ardmore,
  far from the scene, between 4:15 pm and 7 pm on Tuesday.
[...]

Investigator 8:
- The scene report from the Copper Lane Bakery notes that the footprints by
  the back door were made by size 44 work boots, and the alarm log puts the
  break-in at 6:15 pm.
- The night-shift log at the airport cargo depot has Ramona Holfield clocked
  in from 4:15 pm to 8:15 pm on Tuesday, and the door camera shows nobody
  leaving in between.
[...]

Investigator 2:
[...]

Investigator 7:
[...]

Investigator 3:
[...]

Think briefly (at most two short sentences). Then end your reply with one
line, exactly in the form
CASE 1: <full name of the culprit>
If the evidence does not settle the case, name the most likely culprit.

```

**Reply (complete)**

```
The alarm log places the break-in at 6:15 pm on Tuesday. Hedda Calfield’s
phone records show her to be in Ardmore between 4:15 pm and 7 pm on Tuesday,
clearing her. Ramona Holfield was clocked in at the airport cargo depot from
4:15 pm to 8:15 pm on Tuesday, also clearing her. The footprints at the
scene were size 44 work boots, and no suspect is linked to these. The
tip-off claiming Hedda is framed is unreliable. As no suspect is
definitively placed at the scene and no reliable evidence incriminates
anyone, the case remains unsettled.

CASE 1: Erin Cormore

```

**Parser read:** `CASE` `1:` `Erin` `Cormore`, the culprit. The reply called the case unsettled and then, as the format asks,
named the most likely culprit, whom an unreliable tip-off in its documents also named. The answer is right, but by
the reply’s own account the evidence it held did not settle the case.

**The complete case behind this example.** Six documents settle Case 1; each agent starts with two documents of its
own case and two of each neighbour’s case.

**NatureSwarm** 41

Kind Held at the start by Text

1 Scene record investigator 8, 1 step
away

1 Scene record investigator 8, 1 step The scene report from the Copper Lane Bakery notes that the footprints by the back door
away were made by size 44 work boots, and the alarm log puts the break-in at 6:15 pm.

2 Search record investigator 6, 3 steps The search team logged size 42 loafers at both Hedda Calfield’s and Kamila Wexfield’s
away flats, and size 44 work boots at both Ramona Holfield’s and Erin Cormore’s.

2 Search record investigator 6, 3 steps The search team logged size 42 loafers at both Hedda Calfield’s and Kamila Wexfield’s
away flats, and size 44 work boots at both Ramona Holfield’s and Erin Cormore’s.

3 Alibi record investigator 8, 1 step The night-shift log at the airport cargo depot has Ramona Holfield clocked in from 4:15
away pm to 8:15 pm on Tuesday, and the door camera shows nobody leaving in between.

3 Alibi record investigator 8, 1 step The night-shift log at the airport cargo depot has Ramona Holfield clocked in from 4:15
away pm to 8:15 pm on Tuesday, and the door camera shows nobody leaving in between.

4 Alibi record the case’s own agent Phone records show Hedda Calfield’s phone on a video call from Ardmore, far from the
scene, between 4:15 pm and 7 pm on Tuesday.
5 Alibi record investigator 6, 3 steps Phone records show Kamila Wexfield’s phone on a video call from Marbury, far from the
away scene, between 5 pm and 7:15 pm on Tuesday.

5 Alibi record investigator 6, 3 steps Phone records show Kamila Wexfield’s phone on a video call from Marbury, far from the
away scene, between 5 pm and 7:15 pm on Tuesday.

6 Statement (not the case’s own agent A tip-off by email claims Erin Cormore was seen outside the Copper Lane Bakery at 6:15
reliable) pm on Tuesday, and that Hedda Calfield is being framed.

the case’s own agent A tip-off by email claims Erin Cormore was seen outside the Copper Lane Bakery at 6:15
pm on Tuesday, and that Hedda Calfield is being framed.

The culprit is Erin Cormore. Two sets of three reliable documents each settle the case: documents 1, 2 and 3 (the
item at the scene, its two owners and the alibi of one of them), or documents 3, 4 and 5 (the alibis of the three other
suspects). Documents 2 and 5 start three steps from the case’s agent, beyond the two rounds of neighbour exchange;
with the documents in reach, two suspects remained possible (Erin Cormore and Kamila Wexfield). A coordinator
reads all six documents of every case in one prompt.

## **Supplementary Notes**

Figure and table numbers refer to the main paper unless marked Supplementary, and Methods are those of the main
paper. Intervals in brackets are 95% cluster-bootstrap intervals. The sheets of Supplementary Data 1 and 2 keep
the names under which the studies were registered: neighbour-only **NatureSwarm** is **NatureSwarm** in its default
setting; hand-made, whole-network or team-wide **NatureSwarm** is **NatureSwarm** with network-wide sharing; and
the shared board is the message board.

**Supplementary Note 1:** **Registered studies, departures and unreadable order lines**

Supplementary Data 1 (sheet prereg-files) lists the 83 registration, amendment and protocol files and dates each by
its first commit. Of the first 51, 44 were committed before the work they govern; seven were written before their runs
but committed after the runs began.

**Departures.** In the planner-tool study, a harness error showed us most 128-drone cells before we froze the analysis, though after its tests were written. Argon’s own **NatureSwarm** ran 17 of 18 episodes: after the provider stalled,
we reran its complex-world 128-drone cell with a second provider and dropped the simple-world one to stay within
the study’s cap. Spending limits stopped the concurrency study after three of four seeds and the search study after
five of six line pairs per condition. The levels-of-selection studies used their registered fallback setting, because no
candidate passed the premise check. Projected cost ruled out the slow-inference condition of the realistic-constraint
study.

**Unreadable order lines.** Unusable orders that grew with the team could explain part of the coordinator’s decline.
The three smaller models’ coordinators in the growing-team study wrote 35,574 order lines, of which 137 (0.39%)
could not be used. Kept to the episodes with the fewest unusable orders in each condition (81 of 90), the loss per
doubling was 10.7 points, against 10.0 (CI 8.3 to 11.6) over all episodes, so these orders did not cause the decline.

**Supplementary Note 2:** **Small teams and NatureEnv**

Small teams with reliable links are where a coordinator should do best, and in NatureEnv it did. Pooled over the
eight models of the main grid, colonies with a coordinator scored 74.9 of 100, bee colonies 65.1, solitary colonies
61.4 and flocks 57.5. A larger reasoning model ranked the designs almost the same way (Supplementary Section 4).
In RescueEnv with eight drones, the coordinator had the highest mean of the 11 original designs (Supplementary
Table 1).

**A message board and NatureSwarm.** A board separates reading every report from deciding for everyone. In the
first grid with the two Gemini models, the board trailed the coordinator by 6.2 points [3.5, 9.3], mostly in migration,
a difference that the registered sign test did not support (Supplementary Data 1, sheet prereg-stats). On the held-out
cells of Fig. 3b, the board scored 80.4 and the coordinator 79.5, and **NatureSwarm** with network-wide sharing led the
coordinator by 4.0 points (CI _−_ 0.5 to 10.7; Supplementary Table 14).

**Harder** **missions.** We later added eight harder missions, two per mission family. The coordinator scored 73.4,
**NatureSwarm** with network-wide sharing 70.0 ( _−_ 3.4 points [ _−_ 15.7, +7.1]) and the other five designs 55.2 to 64.2. No
design scored above the coordinator with an interval that excluded zero, the outcome the protocol had named as
support for its lead on harder tasks.

**NatureSwarm** 42

**Supplementary Note 3:** **The coordinator’s decline in growing teams and its sources**

A growing team makes its coordinator read more reports and assign, in one reply, every idle drone among all districts’
options. We asked which demand drove its decline against response-threshold drones: the wide choice mattered
most, and a slow pace, prompt length and the number of calls or tokens mattered less. Unless noted, runs used the
three smaller models in the district worlds with 8 to 128 drones (Supplementary Table 7).

**Options and pace.** The coordinator also decides only every second time step, which might cost as much as a wide
choice. A registered control on new seeds changed its options, its pace or both (Fig. 4a; first table, a). Own-district
options removed 47% [22, 62] of the decline and the faster pace 9% [ _−_ 7, 24]. Together they removed 56% and left
44% [29, 72]; on the stored seeds they removed 63% (Fig. 3f, dashed lines).

**Prompt** **length.** We padded eight-drone prompts to the lengths of larger teams (Fig. 4b). Padding with other
districts’ reports or unrelated text reproduced 18.8% and 16.6% of the real coordinators’ decline against the best
decentralized design (upper bounds 31.1% and 32.8%), and Argon showed no clear loss.

**Tokens** **and** **calls.** Response-threshold drones together read more tokens and make more calls than one coordinator. Two registered studies brought the coordinator’s prompt tokens or calls to the drones’ budget, each call
still reading the full prompt and the orders already given, and neither stopped the decline (Fig. 4d; first table, b).
Supplementary Note 1 counts the unreadable order lines.

**Programs on the same options.** A design’s lead might come from its options alone. A registered study replaced
the model with a short program choosing among the same options (first table, c). Response-threshold drones run
by a program still rescued more than the model’s coordinator, whereas **NatureSwarm**, whose drones decide from
partial, ageing records, gained from the model.

**a** The coordinator chooses among deciding every second time step deciding every time step

all districts’ options 9.8 [5.3, 14.8] 8.9
each drone’s own district options 5.3 4.3 [3.0, 5.8]

Batch study, seeds 0 to 2 Budget study, new seeds

**b** Coordinator with 128 drones Rescued (%) Fall in advantage Behind response-threshold drones

One call for all idle drones 41.3 19.5 36.8
One call per batch of at most eight idle drones 41.8 19.3 36.6
One call per idle drone    -    - 41.8

**c** Difference in victims rescued Drones Points (95% CI)

Response-threshold drones, model minus program 8 to 128 _−_ 2.7 ( _−_ 4.3 to _−_ 0.6)
**NatureSwarm** with neighbour sharing, model minus program 16 to 128 +13.4 (+11.2 to +15.9)
Response-threshold drones run by a program minus the model’s coordinator 64 and 128 +25.7 (22.6 to 28.8)

_Controls_ _on_ _the_ _coordinator’s_ _decline._ _**a**_ _,_ _Loss_ _per_ _doubling_ _against_ _response-threshold_ _drones,_ _in_ _points;_ _top_ _left,_ _the_ _original_
_coordinator._ _**b**_ _, Fall in advantage:_ _points lost from 32 to 128 drones against the best decentralized design; last column, points._ _**c**_ _,_
_Gemini 2.5 Flash-Lite, growing-team worlds, test seeds._

**Work** **that** **crosses** **districts.** Growth by districts, where an order into another district is wasted, might favour
decentralized designs. In one shared area, with victims in proportion to the team, the coordinator’s lead over
**NatureSwarm** shrank by 3.9 points per doubling from 8 to 32 drones (CI 2.2 to 5.8), as predicted, and by 5.4 from 8
to 64 (CI 3.5 to 7.9), against 9.7 in the district worlds. The coordinators were 0.7 points from **NatureSwarm** with 32
drones and trailed it by 9.1 with 64 (second table). In coupled districts with 64 drones, where a share _c_ = 0.75 of victims moved to hotspots, the better district-local design led the smaller models’ coordinators by 19.1 points, against
32.4 without coupling, and a coordinator reading the planner’s proposals led that design by 7.7 points [4.0, 11.3]
(Supplementary Fig. 15a,b; Supplementary Note 10). Where a misplaced order cost less, coordinators lost ground
more slowly.

Drones 8 16 32 64 Law, 64 Error

Gemini 2.5 Flash-Lite 87.7 92.0 87.8 70.2 89.2 _−_ 19.0
Gemini 3.1 Flash-Lite 88.2 94.2 95.5 86.5 99.9 _−_ 13.4

_Coordinators in one shared area:_ _victims rescued (%)._ _Law, 64:_ _rescues predicted for 64 drones by the span-of-control law fitted_
_on 8 to 32 drones (Supplementary Note 4); error, observed minus predicted, in points._

**How** **soon** **victims** **were** **rescued.** In the first growing-team study, read post hoc, teams of 32 to 128 response

**NatureSwarm** 43

threshold or **NatureSwarm** drones rescued half of the victims in every episode, at median time steps 21.5 to 27;
coordinators did so in 13, 9 and 7 of 18 episodes, at median time steps 35 to 36 (third table). **NatureSwarm** there
shared between neighbours without fading, unlike in Fig. 3f. The lower rows give the real-time episodes of Fig. 6d
(Supplementary Note 9).

Turn-based 8 16 32 64 128

Coordinator rescued by step 20 (%) 46.8 41.9 34.1 26.7 24.6

reached half (of 18) 18 16 13 9 7
median step to half 22.5 27.5 36 35 36
Response-threshold drones rescued by step 20 (%) 51.5 47.6 46.5 46.1 47
reached half (of 18) 18 18 18 18 18
median step to half 19 27.5 26.5 27 25.5
**NatureSwarm**, no fading rescued by step 20 (%) 47.1 46.9 47.3 46.8 46.6

reached half (of 18) 16 18 18 18 18
median step to half 22 21 21.5 26.5 27

Real time 16 32 64 128 256

Argon’s coordinator rescued all (of 8) 0 1 0 0 0
median step to all                                  - 46                                  -                                  -                                  Argon’s two-level coordinator rescued all (of 8) 0 0 0 0 0
median step to all                                  -                                  -                                  -                                  -                                  Response-threshold drones (2.5 Flash-Lite) rescued all (of 8) 5 8 8 8 8
median step to all 43 29 20.5 17.5 15
**NatureSwarm** (2.5 Flash-Lite) rescued all (of 8) 6 7 8 8 8
median step to all 37 21 22 15 14.5

_How soon victims were rescued, by number of drones._ _Turn-based: three smaller models, simple and complex worlds, 18 episodes_
_per design and size._ _Real time:_ _clustered and wildfire worlds, 8 episodes per design and size._ _Medians are over the episodes that_
_got there within 60 time steps._

**Supplementary Note 4:** **The span-of-control law**

The law of equation (1) of the main text says that a coordinator’s rescues fall by a fixed amount with each doubling
of its team. Fitted on 8 to 32 drones, it predicted six of seven models with 64 and 128 drones within 3.2 points on
average (first table). We wrote the law after most runs, so its fits are exploratory; its five registered tests had a mixed
record.

**Form.** We first wrote the law on _D_ ( _N_ ), the coordinator’s fraction rescued minus that of the best of three decentralized designs:

_D_ ( _N_ ) = _D_ 8 _−_ _β_ log2( _N_ /8), _β_ = _κε −_ _γ_, _N_ _[∗]_ = 8 _·_ 2 _[D]_ [8][/] _[β]_, (S1)

where _ε_ is the rise per doubling in the probability of a wasted order, _κ_ the cost of each such order and _γ_ the loss per
doubling of the decentralized design ( _|γ| ≤_ 0.03); _D_ reaches zero at the span of control, _N_ _[∗]_ . The main text writes the
law on the coordinator’s own rescues, _S_, so only the span depends on the comparator: response-threshold drones run
by the same model, whose mean score _T_ changed little with team size (75.9% to 87.5% for the three smaller models).

Model _S_ 8 _β_ (95% CI) _g_ _κg_ _β_, 8 to 128 _N_ _[∗]_ errors, fitted _β_ errors, _β_ = _κg_

Gemini 2.5 Flash-Lite 85.1 10.0 (3.0 to 17.0) 10.8 7.3 8.5 9.4 64: +3.1; 128: +5.7 64: _−_ 2.2; 128: _−_ 2.3
Gemini 3.1 Flash-Lite 90.0 8.4 (5.1 to 11.7) 13.1 8.9 8.3 19.9 64: _−_ 1.8; 128: +1.7 64: _−_ 0.9; 128: +3.0
gpt-oss 20B 74.6 11.2 (5.9 to 20.1) 28.1 18.4 15.5 below 8 64: _−_ 13.3; 128: 64: +1.1; 128: +7.0

_−_ 14.6

Gemini 4 Argon 93.1 3.3 ( _−_ 1.3 to 7.4) 6.0 4.2 1.8   - _[a]_ 64: +3.3; 128: +6.0; 64: +5.3; 128: +8.9;
256: +8.6; 512: +10.1; 256: +12.4; 512:
1,024: +13.9 +15.0; 1,024: +19.7
