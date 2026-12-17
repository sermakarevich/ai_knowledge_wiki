# **Supplementary** **Figure** **14:** **Prompt-padding** **and** **centre-design**

**Supplementary** **Figure** **14:** **Prompt-padding** **and** **centre-design** **tests.** _Upper._ **a**, Prompt-padding (8 drones) and
centre-design setups. **b**, Helpful or harmful planner-proposal changes per 100 orders (three smaller models pooled);
the percentages above the bars are the share of all orders that the model changed, most of them changes that neither
helped nor hurt. **c**, Planner-tool coordinator prompt and reply (Gemini 2.5 Flash-Lite, 128 drones, simple world,
seed 0, time step 2). **d**, Argon raw-report coordinator and response-threshold drones, plus smaller models’ responsethreshold drones and NatureSwarm (shaded). Bars, two-world means; circles, simple; squares, complex.

**NatureSwarm** 68

**a** With 128 drones a state-table call read 3,891 tokens, **b**

a tool-using call 4,730, a raw-report call 13,796

raw-report coordinator

state-table coordinator

per-district coordinators

two-level coordinator

Longer prompts went with fewer good site decisions for all three
inexpensive models, not for Gemini 4 Argon (lines, logistic fits)

response-threshold drones

NatureSwarm, whole-network

NatureSwarm, neighbour-only

bee

solitary

router

board

10,000

3,000

1,000

![](../images/source-p68-1.png)

gpt-oss 20B Gemini 3.1 Flash-Lite
100

70

40

![](../images/source-p68-2.png)

Gemini 2.5 Flash-Lite

1k 4k 16k
prompt tokens per call

![](../images/source-p68-3.png)

8 16 32 64 128
drones

100

70

40

![](../images/source-p68-4.png)

Gemini 4 Argon

1k 4k 16k
prompt tokens per call

raw-report coordinator against
the best decentralized design

raw-report coordinator against
response-threshold drones of
the same model

coordinator with a planner
tool against the best
decentralized design

lines, 95% CI; shaded columns,
behind already with 8 drones
or not behind up to 128

**c**

![](../images/source-p68-5.png)

Breakpoints: the inexpensive raw-report coordinators fell behind from 8.1 (Gemini 2.5), 8.9 (Gemini 3.1) and 8 or fewer (gpt-oss) drones;
with the planner tool, none of the three fell behind up to 128 drones

Gemini 4 Argon

Gemini 2.5 Flash-Lite

Gemini 3.1 Flash-Lite

gpt-oss 20B

![](../images/source-p68-6.png)

8 or
fewer

8 16 32 64 128 beyond

128
team size from which the centre stays behind (drones)

**Supplementary Figure 14:** **Prompt-padding and centre-design tests (continued).** _Lower_ (tiled worlds, Supplementary Fig. 10; language-model arms, three smaller models’ means, seeds 0 to 2; error bars, 95% CIs over world instances). **a**, Prompt tokens per call. **b**, Exploratory: non-duplicate, non-stale assignments versus prompt tokens;
lines, logistic fits. **c**, Exploratory: team size where raw-report (circles, triangles; Argon: 32 and 128 drones, seeds 0
and 1) or planner-tool coordinators (crosses) trail best decentralized or response-threshold designs (shaded, trailing
at 8 or not by 128).

**NatureSwarm** 69

**a** **Setup.** A share c of victims
moves to a hotspot

c = 0 (icons: base station, drones, victims)

|18|18|Col3|18 18|
|---|---|---|---|
|18|18||18<br>18|

c = 0.75

|4|4|Col3|60 4|
|---|---|---|---|
|4|**60**||4<br>4|

hotspot victims moved

**b** **Per design.** Designs bound to their district lose as the work moves

numbers, % rescued; shade, change from c = 0; dash, not run; rows run by a model:
smaller models' mean unless Argon's; NatureSwarm rows in NatureSwarm's colour

Response threshold

District-bound planner

**NatureSwarm, neighbour-only**

Better district-local

Greedy planner

Coordinator, planner tool

**NatureSwarm, whole network**

State-table coordinator

Raw-report coordinator

Coordinator, Gemini 4 Argon

![](../images/source-p69-1.png)

|80|75|71|62|
|---|---|---|---|
|85|82|74|66|
|81|80|76|72|
|82|81|77|73|
|83|81|84|81|
|82|82|81|81|
|71|76|75|75|
|54|58|59|56|
|50|52|54|54|
|87|–|–|86|

Coupling c

−20 −10 0 10 20
Change from c = 0 (points)

**c** **Text task.** One agent per case **d** **Reading.** Wrong answers when the prompt held the deciding documents (% of such cases)

dash, not run; top four rows, one-call coordinators; other rows, smaller models' mean

coordinator prompt, tokens per call

![](../images/source-p69-2.png)

gpt-oss 20B

Gemini 3.1 Flash-Lite

Gemini 2.5 Flash-Lite

Coordinator, Gemini 4 Argon

Board

![](../images/source-p69-3.png)

|1.4k|2.5k|4.8k|9.3k|18.4k|
|---|---|---|---|---|
|23<br>|37<br>|59<br>|84<br>|87<br>|
|3<br>22|8<br>44|21<br>63|42<br>76|53<br>74|
|0|–|–|–|0|
|11|14|19|23|32|
|10|11|11|10|10|
|10|12|11|11|10|

Team size (agents)

Neighbour exchange

Evidence threshold

**Supplementary** **Figure** **15:** **Coupled** **districts** **and** **the** **text** **task.** _Upper:_ **a**, Coupled districts (64 drones; shaded,
hotspots; numbers, simple-world victims per district). **b**, Rescued victims (%) against victim share _c_ moved to
hotspots (shade, change from _c_ = 0; dashes, not run; district-bound planner stays within each drone’s district).
**c**, Ring text task ( _N_ agents and cases; tinted, misleading tip-off). **d**, Wrong answers (%) when prompts held deciding
documents (darker, larger). Means over both worlds ( **a**, **b** ) or six instances ( **c**, **d** ), seeds 0 to 2.

**NatureSwarm** 70

**a** Response-threshold drones almost never left their district **b**

(at most 0.8% of choices at any c and team size)

Text task: no agent can settle its case alone; a quarter of the cases need
documents held far along the ring (one case of an 8-agent team)

**Case 1: the theft of the till's takings from the Copper Lane Bakery on Tuesday at about 6:15 pm.**
**Suspects: Hedda Calfield, Erin Cormore, Kamila Wexfield, Ramona Holfield.**

agent 8, clue (record): The scene report from the Copper Lane Bakery notes that the footprints by the back
door were made by size 44 work boots, and the alarm log puts the break-in at 6:15 pm.

agent 6 (far), inventory (record): Search report: Ramona Holfield and Erin Cormore each own size 44 work
boots. Kamila Wexfield owns size 43 cowboy boots and Hedda Calfield owns size 42 loafers.

agent 8, alibi (record): The night-shift log at the airport cargo depot has Ramona Holfield clocked in from
4:15 pm to 8:15 pm on Tuesday, and the door camera shows nobody leaving in between.

agent 1, alibi (record): Phone records show Hedda Calfield's phone on a video call from Ardmore, far from the
scene, between 4:15 pm and 7 pm on Tuesday.

agent 6 (far), alibi (record): Phone records show Kamila Wexfield's phone on a video call from Marbury, far
from the scene, between 5 pm and 7:15 pm on Tuesday.

_agent 1, accusation (what a person says): A tip-off by email claims Ramona Holfield was seen outside the_
_Copper Lane Bakery at 6:15 pm on Tuesday, and that Erin Cormore is being framed._

Answer: case 1, Erin Cormore. Clue and inventory leave two suspects and the alibis remove the other; two of the
documents sit with agent 6, 3 steps along the ring from the home agent (1). Filled squares, records; open, what
a person says (unreliable).

50

40

30

20

10

0

raw-report coordinator

state-table coordinator

NatureSwarm, whole-network

greedy planner (no model)

NatureSwarm, neighbour-only

response-threshold drones

district-bound planner

![](../images/source-p70-1.png)

![](../images/source-p70-2.png)

0 0.25 0.5 0.75
coupling c

**c** With 64 agents, neighbour exchange solved 82.8% of local **d**

cases and 22.6% of far ones; the coordinator 19.3% and 22.9%

One coordinator call was the cheapest answer: US$0.0032 per 64-case
episode, against US$0.129 for the board

![](../images/source-p70-3.png)

![](../images/source-p70-4.png)

4 8 16 32 64
agents

100

80

60

40

20

0

solid lines, filled marks, local cases; dashed, open, far cases; three models' means

neighbour exchange
threshold

board

solitary

coordinator

8 16 32 64
agents

0.1

0.01

0.001

board

threshold
neighbour exchange

solitary

coordinator

![](../images/source-p70-5.png)

![](../images/source-p70-6.png)

**Supplementary Figure** **15:** **Coupled** **districts** **and** **the text** **task (continued).** _Lower_ (tiled worlds of Supplementary
Fig. 10; language-model arms average the three smaller models over seeds 0 to 2; planners use no model): **a**, Crossdistrict drone orders (share, 64 drones). **b** - **d**, First-run text task: **b**, One 8-agent case; **c**, Correct local (solid, filled)
and far (dashed, open) cases (share); **d**, List price per episode.

**NatureSwarm** 71

**a** Migration: bee birds chose better than their own cue **b** In 5 of 6 designs birds followed a
(36.4 degrees); flock birds copied worse headings worse social heading more often
than a better one

bar, own cue; cross, social heading;
dot, chosen heading; dashed, solitary

open, when it was worse;
filled, when it was better

![](../images/source-p71-1.png)

bee

broadcast

flock, global

solitary

ant

flock

flock, no independence

instruction

20 40 60 80
heading error (degrees)

0.5 0.75 1
share of choices toward

the social heading

bee

broadcast

flock, global

ant

flock

flock, no indep.

**c** Audit fixes helped ant and threshold
drones in rescue

filled, supported by both statistical
tests; open, not; bars, 95% CI

bee, NatureEnv

ant, NatureEnv

flock, NatureEnv

ant, rescue

slime mould, rescue

threshold, rescue

0 10 20
fixed minus original (points)

**d** Held-out cells: NatureSwarm scored highest or level in **e** NatureSwarm beat or matched its comparator **f** The router cost at most
4 of 6 missions (score or victims rescued, %) in all 7 primary outcomes 50% of NatureSwarm's price and
at most 3.0 points less

coordi
nator NatureSwarm

solitary bee

board or
broadcast

filled, NatureEnv;
open, drone rescue

0.002 0.005 0.01
list price per episode (US$)

filled, supported by both statistical tests; open, by one;

bars, 95% CI; tick, the margin for no worse

24 standard missions,
minus coordinator
24 standard missions,
minus solitary

lying scouts

early block

base failure

false reports

radio loss

0 20 40
NatureSwarm minus comparator (points)

90

85

80

75

70

65

60

NatureEnv

drone
rescue

lying scouts

early block

reference

false reports

base failure

radio loss

![](../images/source-p71-2.png)

|88|86|78|52|78|
|---|---|---|---|---|
|82<br>|85<br>|89<br>|76<br>|88<br>|
|76|80|82|85|85|
|75|71|76|77|86|
|74|82|80|76|88|
|80|82|74|67|91|

![](../images/source-p71-3.png)

**g** Bee colonies (six foragers): selection on individuals lowered **h** A search over designs in small
sharing to 0.93; group selection kept it at 1.47 colonies converged on the coordinator
(90% and 80% of the final populations)

![](../images/source-p71-4.png)

**i** Team-level evolution: central
genomes fell from 50% to 10% or
less in every regime

R1
64 drones

0 2 4
generation

R2
base fails

0 2 4

2.00

1.75

1.50

1.25

1.00

0.75

0.50

![](../images/source-p71-5.png)

0 1 2 3 4 5
generation

R0
small, benign

100

80

60

40

20

group selection

random selection

individual selection

100

80

60

40

20

0

![](../images/source-p71-6.png)

0 2 4 6 8
generation

0
0 2 4

purple, central genomes; magenta, NatureSwarm;
dashed, NatureSwarm with neighbour-only
relay (Gemini 2.5 Flash-Lite, two lines
pooled)

**Supplementary Figure 16:** **Nature-inspired mechanisms, held-out evaluations, and evolution.** **a**, **b**, Migration decisions (Gemini 2.5 Flash-Lite, 6 missions, 4 seeds). **a**, Mean angular error of own cue (bar), social heading (cross), and
choice (dot); dashed line and band, solitary. Global: all-to-all visibility; no independence: no instruction to keep own
judgement. **b**, Share of social choices when social was worse (open) or better (filled) than own cue ( _≥_ 22.5 _[◦]_ apart;
dashed line, 0.5). **c**, Audited designs (fixed minus original; filled, both tests; open, not). **d**, Fragile and reference
drone held-out scores (third column: message board in NatureEnv, broadcast in rescue). **e**, Primary outcomes: NatureSwarm minus comparator (last 5 rows, coordinator; filled, both tests; open, one; tick, non-inferiority margin). **f**,
Episode price versus score (30 held-out missions; filled, NatureEnv; open, rescue). **g**, Bee temperament (0, never advertises, to 3; 8 colonies, 6 foragers, 10 generations, 3 regimes; thin, replicates; thick, means). **h**, Coordinator genome
share (2 populations, 10 genomes, 6 generations). **i**, Drone team evolution (8, 64, and 8 base-failing drones; 2 lines
pooled). Lines and bars, 95% CIs.

**NatureSwarm** 72

**a** **Setup.** Evolution acts on whole team designs **b** **Search methods.** Classical evolution beat the designer
in a misleading world

lines, 95% confidence intervals; 0, the LLM designer's best design

**Gene meanings shown**

Classical evolution, no LLM
Designer + biological operators
Designer + gated operators

**Genes anonymized**

Classical evolution, no LLM
Designer + biological operators
Designer + gated operators

**Misleading dynamics**

Classical evolution, no LLM
Designer + biological operators
Designer + gated operators

![](../images/source-p72-1.png)

−2 −1 0 +1 +2 +3
Minus the LLM designer (fitness points)

![](../images/source-p72-2.png)

**Supplementary Figure 17:** **Evolution and search methods.** **a**, Evolutionary loop (see Supplementary Fig. 25a). Tiles
(coloured by design) show genomes encoding whole-team designs. **b**, Fourth search-method round (colony economy; data as in Supplementary Fig. 3): held-out fitness difference between each search line’s best design and the
Argon designer’s (for Gemini 2.5 Flash-Lite colonies) under shown or anonymized gene meanings and contradictory
hidden dynamics. Gated operators: biology-inspired variation increased after designer failure. Lines: 95% confidence intervals ( _n_ = 14 search lines across two world pairs).

**a** **Setup.** Four life cycles (8 teams of 8 drones, 8 generations)

cooperative gene (shares or helps) selfish

**b** **Dilemma.** Costly worlds created a social dilemma

lines, 95% intervals; filled, costly worlds; open, costless;
labels, world and gene

![](../images/source-p72-3.png)

1.0

0.8

0.6

0.4

0.2

0.0

|Costly:<br>help<br>Social dilemma|Costly:<br>share<br>Costless:<br>share|
|---|---|
|||

ringed, a team or drone copied; crossed, a team removed; not every drone or team is drawn

**c** **Team scores.** Held-out scores differed by at most 2.6 points
across levels

large marker and line, mean and 95% interval; small dots, runs; shaded, NatureSwarm

**d** **Selection law.** A rank law predicted final gene frequencies

NatureSwarm teams of Gemini 2.5 Flash-Lite drones (Supplementary Fig. 25f)

Individual (I)

−0.6 −0.4 −0.2 0.0 0.2 0.4
Own gene: effect on the actor's

credit (victims rescued)

Costless: both genes

Costly: share

Costly: help

1.00

0.75

0.50

0.25

0.00

![](../images/source-p72-4.png)

Individual (I)

Group (G)

Kin (K)

Random (R)

**All cooperative (NatureSwarm)**

All selfish

Coordinator

Group (G)

Group, 25%
migration

Kin (K)

filled: rank law
MAE 0.067

open: linear law
MAE 0.073

line: one cell's
two predictions

predicted =
observed

no selection
(not drawn)
MAE 0.139

50 70 90

50 70 90 50
Held-out victims rescued (%)

50 70 90

0.00 0.25 0.50 0.75 1.00
Predicted final frequency
(coefficients from separate teams)

**Supplementary Figure 18:** **Levels of selection.** **a**, Four life cycles (8 teams, 8 NatureSwarm drones, 8 generations):
individual (I), group with 5% migration (G), kin on clonal teams (K), and random copying (R). **b**, Own-gene versus
teammate-gene effects on credit (rescued victims; shaded, actor cost and teammate benefit). **c**, Held-out team scores
for final populations and reference teams (all cooperative/NatureSwarm, all selfish, coordinator). **d**, Predicted final
gene frequencies from tournament ranks (filled) or fitness differences (open) versus observed means ( _n_ = 14 combinations, including G with 25% migration). Model: Gemini 2.5 Flash-Lite. Lines ( **b**, **c** ): 95% intervals.

**NatureSwarm** 73
