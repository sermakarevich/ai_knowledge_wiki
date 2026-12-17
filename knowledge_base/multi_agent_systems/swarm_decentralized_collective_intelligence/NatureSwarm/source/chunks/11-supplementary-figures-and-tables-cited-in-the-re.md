# **Supplementary Figures and Tables cited in the Results**

## **Supplementary Figures and Tables cited in the Results**

This section holds the table of how NatureSwarm borrows from natural collectives and the figures that support the
Results.
**Supplementary Table 2:** **How NatureSwarm borrows from natural collectives.** Each module of NatureSwarm, the
behaviour in nature it copies and what it does in an LLM multi-agent system. The two modules marked evolved
were chosen by evolving whole teams (Supplementary Fig. 25) and are absent from NatureSwarm with networkwide sharing, which drops a report only when a newer one replaces it. The last row is how modules were switched
during a mission (Supplementary Note 6).

Module Source in nature In the multi-agent system

Map of finished work Ant and termite colonies coordinate
through traces of finished work that
others meet (stigmergy) [7]

Map of finished work Ant and termite colonies coordinate Each record marks the cells already searched,
through traces of finished work that so drones can search where no drone has been;
others meet (stigmergy) [7] in PandemicEnv a shared map of recent tests

keeps a team from a county that holds one or
was tested in the last 7 days without a finding
Shared record, own Communal roosts can serve as Every agent reads the team’s reports and
decision information centres, as shown for chooses its own action; no agent gives orders

Communal roosts can serve as
information centres, as shown for
ravens [8][,][9], and each bird decides for
itself

Every agent reads the team’s reports and
chooses its own action; no agent gives orders

Reports carry evidence Honeybee scouts dance only for sites
they have inspected, more strongly
for better ones [10]

Reports carry evidence Honeybee scouts dance only for sites Each report says who saw what and when:
they have inspected, more strongly sites with victims, sites found empty, cells
for better ones [10] searched

Switch only to Animals often copy others when An agent is told to take a reported option only
better-supported options those others do better [11] when its reports beat its own best option

Switch only to Animals often copy others when An agent is told to take a reported option only
better-supported options those others do better [11] when its reports beat its own best option

Only the newest report Ant trail pheromones evaporate [12] Newer reports replace older ones, and a site is
counts offered only while its newest report shows

Animals often copy others when
those others do better [11]

Only the newest report Ant trail pheromones evaporate [12] Newer reports replace older ones, and a site is
counts offered only while its newest report shows

victims
Recheck, then commit by Recruits inspect a site before dancing A scout inspects again when newer reports
quorum for it, and a swarm moves once rate its site lower, and the colony commits

Recheck, then commit by Recruits inspect a site before dancing A scout inspects again when newer reports
quorum for it, and a swarm moves once rate its site lower, and the colony commits

enough scouts are at one site [13] when enough scouts agree on one site

No central store Insect colonies keep no central Every drone carries the record and relays it;
record [14] nothing is stored at the base

Recruits inspect a site before dancing
for it, and a swarm moves once
enough scouts are at one site [13]

No central store Insect colonies keep no central Every drone carries the record and relays it;
record [14] nothing is stored at the base

Calls to partners Wolves need several hunters to take A drone waiting alone at a trapped victim
large prey such as bison [15], and their calls for a second drone; the call travels with
coordinated pursuit needs no the records for two time steps and no pair is
leader [16] ; a honeybee scout that has assigned. In PandemicEnv a county whose
inspected a site recruits nestmates to own teams find the variant calls its two
it [10] strongest commuting partners

Calls to partners Wolves need several hunters to take A drone waiting alone at a trapped victim
large prey such as bison [15], and their calls for a second drone; the call travels with
coordinated pursuit needs no the records for two time steps and no pair is
leader [16] ; a honeybee scout that has assigned. In PandemicEnv a county whose
inspected a site recruits nestmates to own teams find the variant calls its two
it [10] strongest commuting partners

Relay only to neighbours Signals pass between nearby Records pass only between drones in radio
(evolved) individuals in insects and flocks [17] range, one hop per time step

Relay only to neighbours Signals pass between nearby Records pass only between drones in radio
(evolved) individuals in insects and flocks [17] range, one hop per time step

Reports fade (evolved) Ant trail pheromones evaporate [12] Another drone’s report is ignored once it is 10
or 20 time steps old, so a stale site stops being
offered
Response thresholds Workers of social insects take up a In PandemicEnv a county without a finding
task once its stimulus passes their raises a general alert once its reported cases
own threshold [3][,][18] pass its own threshold, whose level follows

Signals pass between nearby
individuals in insects and flocks [17]

Response thresholds Workers of social insects take up a In PandemicEnv a county without a finding
task once its stimulus passes their raises a general alert once its reported cases
own threshold [3][,][18] pass its own threshold, whose level follows

the shared budget of alerts
Drop a slow coordinator Honeybee foragers that wait too The coordinator hands the team to
(NatureSwarm with a long to unload switch tasks [19][,][20] NatureSwarm, or a drone switches on its own,
coordinator) when observable signals say pooling is fragile;

Honeybee foragers that wait too
long to unload switch tasks [19][,][20]

The coordinator hands the team to
NatureSwarm, or a drone switches on its own,
when observable signals say pooling is fragile;
in the earlier setting of Supplementary Note 6,
NatureSwarm with a coordinator also picked
relay and fading by team size

**NatureSwarm** 61

**NatureEnv main grid (8 models, 24 missions, 3 seeds)** **Drone rescue main grid (4 models, 8 missions, 3 seeds)**

**a** The coordinator gained 13.4 points [6.3, 21.9]; flocks lost **b** Every design's gain over solitary drones depended on the model

![](../images/source-p61-1.png)

coordinator

wolf

bee

threshold

flock

school

slime mould

broadcast

firefly

ant

−20 −10 0 10 20 30
gain over solitary drones (percentage points)

**d** The coordinator led or tied in 3 of 4 families;
flock teams in the change family

mark and bar, mean and 95% CI; open, not supported by both statistical tests;

ticks, each model's mean

coordinator

bee

ant

broadcast

flock

mark and bar, mean and 95% CI; filled, supported by both statistical tests;

open, not; ticks, each model's mean; shaded row, the coordinator

−10 0 10 20 30
gain over the solitary colony (points)

![](../images/source-p61-2.png)

**c** The coordinator led in 3 of 4 mission families;
broadcast colonies in nest-site selection

nest site foraging competition migration

90

60

coordinator

wolf

bee

threshold

flock

school

slime mould

broadcast

firefly

ant

solitary

victims hazard limits change

|86|77|58|78|
|---|---|---|---|
|84|69|56|52|
|82|72|55|50|
|88|71|55|45|
|83|64|50|33|
|84|64|53|46|

![](../images/source-p61-3.png)

55

95

75

coordinator

bee

ant

broadcast

flock

solitary

![](../images/source-p61-4.png)

30

|80|88 84 8|
|---|---|
|80|76<br>79<br>8|
|78|80<br>76<br>8|
|78|77<br>78<br>8|
|75|78<br>74<br>8|
|71|77<br>73<br>7|
|71<br>|73<br>72<br>8<br><br><br>|
|73|70<br>71<br>|
|72|69<br>72<br>6|
|63|68<br>68<br>7|
|73|71<br>72<br>7|

**e** The coordinator scored best in 40.6% of cells **f** Rule-based drones reading the same prompts also rescued most with a
coordinator (94.9%); gains of the two kinds correlated weakly (ρ = 0.41, P = 0.24)

marks and lines, language-model teams (mean, 95% CI); black bars, rule-based drones (mean)

coordinator

wolf

slime mould

bee

firefly

ant

solitary

flock

broadcast

school

threshold

60 70 80 90 100
victims rescued (%)

coordinator

broadcast

bee

ant

flock

solitary

![](../images/source-p61-5.png)

0 10 20 30 40
cells in which the design scored best (%; 576 cells, ties split)

**Supplementary Figure 8:** **Small-team performance across communication designs.** Left: NatureEnv (eight models,
24 missions, seeds 0 to 2; 576 cells/design). Right: drone rescue (eight drones, four models, eight missions, seeds 0
to 2; 96 cells/design). **a**, **b**, Gain over the solitary design (normalized-score points or percentage points rescued; see
Supplementary Fig. 19). Filled symbols: supported by both tests; open: not. Ticks: per-model means; shaded row:
coordinator. **c**, **d**, Mission-family means (foraging includes trails; victims: placement; hazard: fire; limits: shorter
battery or radio range; change: six late victims). **e**, Highest-scoring share across NatureEnv cells (ties split; dashed
line: 1/6). **f**, Victims rescued by language-model teams (markers; 96 episodes) and rule-based drones (bars; 80
episodes, seeds 0 to 9); _ρ_, _P_ : Spearman correlation of solitary-baseline gains across ten designs. Error bars/lines: 95%
CIs.

**NatureSwarm** 62

**a** **Setup.** Drone teams grow by adding districts of eight drones **b** **Cost.** Victims rescued against list
price per episode, 128 drones

![](../images/source-p62-1.png)

fire

markers, two-world means; lines join the two worlds;
smaller model, mean of the three smaller models

0.03 0.1 0.3 1
List price per episode, 128 drones (US$)

|Col1|Col2|Col3|128|
|---|---|---|---|
||**32**|||
|** drones**||||

a base station and eight drones per district;
outlines: teams of 8, 32 and 128 drones

**Who reads what: prompt tokens per call, 8 and 128 drones**

![](../images/source-p62-2.png)

![](../images/source-p62-3.png)

mean of the three smaller models

100

80

60

40

20

**c** **Mechanism.** The coordinator sent drones across districts, and response-threshold drones stayed home

|Coordinator,<br>Gemini 4 Argon|Col2|Col3|Col4|
|---|---|---|---|
|||||
|||||

SW NW NE SE

**own district 76%**

|NatureSwarm, whole-<br>network relay|Col2|Col3|Col4|
|---|---|---|---|
|||||
|||||

SW NW NE SE

**own district 57%**

|Response<br>threshold|Col2|Col3|Col4|
|---|---|---|---|
|||||
|||||

SW NW NE SE

**own district 99.7%**

![](../images/source-p62-4.png)

|Coordinator,<br>smaller model|Col2|Col3|Col4|
|---|---|---|---|
|||||
|||||

SW NW NE SE

**own district 47%**

SW

NW

NE

SE

3%

1%

0.3%

0.1%

![](../images/source-p62-5.png)

![](../images/source-p62-6.png)

![](../images/source-p62-7.png)

![](../images/source-p62-8.png)

columns: district of the site (128 drones, 16 districts in four quadrants);
outlined blocks, the drone's own quadrant; bar beside a title, the design's colour

**Supplementary** **Figure** **9:** **Setup,** **cost,** **and** **order** **distribution** **for** **growing** **teams.** **a**, District layout and prompt
tokens per call for the coordinator and response-threshold drones (8 and 128 drones). **b**, Victims rescued with 128
drones versus API list price per episode (US$; markers, two-world means; lines join the two worlds). **c**, Coordinator
reply (Gemini 2.5 Flash-Lite, simple world, seed 0, time step 6; Supplementary Section 1.4) and district-to-district site
assignment shares (outlined, drone’s quadrant). ‘Smaller model’, three-model mean across both worlds (seeds 0 to
2).

**NatureSwarm** 63

**a** Simple world: the coordinator lost 10.4 points **b** Complex world: the coordinator lost 11.1 points
per doubling [9.6, 11.1] per doubling [7.3, 15.8]

**c** Per doubling it fell 8.5 points [7.2, 9.6]
further behind the best decentralized design

filled, simple world; open, complex;
bars, 95% CI

0

−10

−20

−30

−40

8 16 32 64 128
drones

100

75

50

25

means of three models and seeds 0 to 2

8 16 32 64 128
drones (one district per 8)

100

75

50

25

means of three models and seeds 0 to 2

8 16 32 64 128
drones (one district per 8)

![](../images/source-p63-1.png)

![](../images/source-p63-2.png)

**d** Two levels gained 8.1 points per doubling

[5.4, 11.1] on one coordinator

![](../images/source-p63-3.png)

![](../images/source-p63-4.png)

![](../images/source-p63-5.png)

**e** Nest sites: with 28 cavities the coordinator lost **f** Order quality fell 4.4 points per doubling of
13.7 points [10.2, 18.1] more the prompt [3.6, 5.2]

number and dot area, calls in the bin

![](../images/source-p63-6.png)

![](../images/source-p63-7.png)

1k 3k 10k 30k
prompt tokens per coordinator call

30

20

10

0

−10

−20

−30

filled, simple world; open, complex; bars, 95% CI

8 16 32 64 128
drones

10

0

−10

−20

−30

![](../images/source-p63-8.png)

10 30 100
scouts

95

90

85

80

75

70

65

60

55

![](../images/source-p63-9.png)

**g** The coordinator was the cheapest design at every size;
with 128 drones NatureSwarm cost 13 times as much

**h** A group coordinator reads one district: **i** Gemini 3.1 Flash-Lite's good orders fell
1,340 tokens per call with 128 drones from 93.8% to 46.3%; the others'
moved 4.0 points or less

1

0.1

0.01

8 16 32 64 128
drones

10,000

3,000

1,000

filled, simple world; open, complex

![](../images/source-p63-10.png)

8 16 32 64 128
drones

![](../images/source-p63-11.png)

8 16 32 64 128
drones

100

80

60

40

![](../images/source-p63-12.png)

![](../images/source-p63-13.png)

**Supplementary Figure 10:** **Span-of-control study results.** Drone rescue with 8 to 128 drones in simple and complex
worlds (three smaller models, seeds 0 to 2). **a**, **b**, Mean victims rescued by team size and design; titles, coordinator slope per doubling (95% interval). **c**, Coordinator minus best of bee, NatureSwarm with network-wide sharing
(labelled NatureSwarm) and corrected response-threshold drones. **d**, Two-level minus single coordinator (purple circles); NatureSwarm minus two-level coordinator (crimson diamonds). **e**, Nest-site selection (7 filled, 28 open cavities;
10, 30, 100 scouts): coordinator minus bee and NatureSwarm mean (100 scouts: Gemini 2.5 Flash-Lite, gpt-oss 20B
only). **f**, Coordinator order quality by prompt tokens; marker area and number, calls per bin. **g**, Episode list price.
**h**, Prompt tokens per call (numbers, team-size exponents in the simple world; over both worlds the coordinator’s is
0.95, as in Supplementary Fig. 11c). **i**, Order quality by model. Filled and open marks: designs ( **a**, **b**, **g** ) or simple and
complex worlds ( **c**, **d**, **h** ). Bars ( **c**, **d** ): 95% confidence intervals.

**NatureSwarm** 64

**a** Neighbour-only relay gained 3.2 points [2.0, 4.3] per doubling **b** With 128 drones it rescued 7.9 points [5.6, 10.6] more,
over whole-network relay with every model

15

10

5

0

−5

−10

−15

filled, simple world; open, complex; bars, 95% CI; 9 cells per point

8 16 32 64 128
drones (one district per 8)

mark and bar, mean and 95% CI over cells (6 per model, 18 for the three)

0 5 10 15 20
neighbour-only minus whole-network relay,

128 drones, both worlds (points)

complex world

simple world

Gemini 2.5 Flash-Lite

Gemini 3.1 Flash-Lite

gpt-oss 20B

**three models**

![](../images/source-p64-1.png)

![](../images/source-p64-2.png)

**c** Its prompts grew with team size to the power 0.13; **d** With 128 drones, fewer duplicate (28.1% against 53.1%) and
whole-network relay's to 0.51 cross-district choices, more stale ones (22.9% against 4.5%)

stale

8 32 128
drones

cross-district

8 32 128

duplicate

10,000

3,000

1,000

number, exponent of prompt tokens in team size

60

40

20

![](../images/source-p64-3.png)

![](../images/source-p64-4.png)

8 16 32 64 128
drones

![](../images/source-p64-5.png)

0
8 32 128

![](../images/source-p64-6.png)

![](../images/source-p64-7.png)

**Supplementary Figure 11:** **Neighbour sharing versus network-wide sharing in NatureSwarm.** Tiled worlds from
Supplementary Fig. 10 (8 to 128 drones; three smaller models, seeds 0 to 2). **a**, Difference in victims rescued (neighbour sharing minus network-wide sharing, labelled neighbour-only and whole-network relay) in simple (filled) and
complex (open) worlds ( _n_ = 9 cells per point). **b**, Difference with 128 drones by model ( _n_ = 6 cells) and pooled
( _n_ = 18 cells). **c**, Log-scale prompt tokens per call for both variants, bee, response-threshold, and coordinator drones;
numbers indicate team-size exponents. **d**, Pooled percentages of duplicate, stale, or other-district site choices. Marks,
means; bars, 95% confidence intervals over world instances ( **b**, over cells). Both statistical tests applied (Supplementary Methods).

**NatureSwarm** 65

**a** **Setup.** Five disruptions of the kind a real team meets

![](../images/source-p65-1.png)

**b** **Mechanism.** The coordinator heard the dissent, then followed the lie **c** **Slow links.** The frontier coordinator fell to 71.8%
and NatureSwarm kept 98.7%

![](../images/source-p65-2.png)

Coordinator, smaller models

Flock

Ant

Bee

NatureSwarm

rows below Argon's: the smaller models' mean
on the same four drone worlds

slow, lossy links ideal links

waiting

![](../images/source-p65-3.png)

48%

2%

2%

2%

2%

**d** **Waiting term.** Slow calls made drones wait, and rescues fell with waiting

Gemini 2.5 Flash-Lite Gemini 3.1 Flash-Lite gpt-oss 20B Gemini 4 Argon
left: filled, slow mesh radio; open, ideal radio right: group mean; gpt-oss 20B not fitted

1

0.8

0.6

0.4

0.2

0

![](../images/source-p65-4.png)

0 1 2 3
Coordinator call time
(ticks of 10 s per call)

0

−0.2

−0.4

−0.6

−0.8

−1

![](../images/source-p65-5.png)

0 25 50 75 100
Victims rescued (%)

0 0.2 0.4 0.6 0.8
Extra share of time waited

(slow minus ideal links)

**Supplementary** **Figure** **12:** **Disruptions** **and** **waiting.** **a**, Five disruptions from Fig. 6b. **b**, Gemini 2.5 Flash-Lite
reasoning under lying scouts (ellipses, cuts; tints, dissent and praise). **c**, Rescues and waiting share under slow, lossy
and ideal links in four real-time worlds (clustered and wildfire, 32 and 64 drones, seeds 0 to 2): Gemini 4 Argon’s
coordinator and, below it, means of the smaller models’ stored episodes of these worlds, not paired by model or
seed (the coordinators of the three smaller models, Gemini 3.1 Flash-Lite’s in three of the worlds; the other designs
of the two Gemini Flash-Lite models; NatureSwarm with network-wide sharing). Fig. 6c and Supplementary Note 7
give paired comparisons with the coordinator under slow, lossy links. **d**, Left: waiting share versus call time (54
conditions; filled, slow mesh; open, ideal). Right: rescue change versus extra waiting (39 fitted conditions; crosses,
group means; 15 unfitted gpt-oss 20B conditions; Supplementary Note 4).

**NatureSwarm** 66

**a** Lying scouts cost the coordinator 43.4 points;
it lost 41.2 [32.9, 49.9] more than bee colonies

small dots, cells (three models, six seeds); mark and bar, mean and 95% CI

**b** Drone rescue: the coordinator ranked last or next to last among 15
designs in 2 of 3 disruptions (rank shown under each condition)

small dots, cells (three models, five seeds); mark and bar, mean and 95% CI

radios reach 3 cells, not 12

rank 14 of 15

false reports
rank 2 of 15

base silent, ticks 15 to 44

rank 15 of 15

solitary

bee

ant

flock

coordinator

broadcast

bee, no own inspection

6

0

22

22

61

44

94

solitary

bee

ant

flock

coordinator

broadcast

original threshold

wolf

school

slime mould

firefly

![](../images/source-p66-1.png)

−60 −30 0 30
change in score with
two lying scouts (points)

0 50 100
chose the promoted

cavity (%)

![](../images/source-p66-2.png)

−30 0 30

![](../images/source-p66-3.png)

![](../images/source-p66-4.png)

30 −30 0 30 −30

change in victims rescued from the

reference mission (points)

−30 0 30

**c** Latency, bandwidth and continuous time cost the coordinator **d** Under the constraints the coordinator's lead shrank: NatureSwarm
8.3 points [3.0, 15.6] and the two-level coordinator 17.7 scored above it on average, against none when idealized

−40 −20 0 20
design minus coordinator (points)

ideal cavity appears late round

8.0

3.3

8.0

8.0

4.3

8.0

0 0.5 1
episodes choosing it

solitary

bee

ant

flock

NatureSwarm

board

broadcast

coordinator

two-level coordinator

small dots, drone-rescue cells; small triangles, migration cells; mark and bar, mean and 95% CI

solitary

bee

ant

flock

NatureSwarm

board

broadcast

two-level coordinator

![](../images/source-p66-5.png)

−40 −20 0 20
realistic minus idealized (points)

**e** Habitat change (Gemini 2.5 Flash-Lite): once a path was blocked the coordinator still sent 49% of trips
along it, against 56% before; most colonies missed the shortcut and the late ideal cavity

shortcut opens at tick 24 found

4/6

1/6

0/6

0/6

1/6

1/6

0 0.5 1
share of trips on

the shortcut

solitary

bee

ant

flock

coordinator

broadcast

path blocked at tick 18

0 0.5 1
share of trips on the

blocked path

bars, before
the block;
markers, from
tick 46

![](../images/source-p66-6.png)

**Supplementary Figure 13:** **Performance under failures, realistic constraints and habitat change.** **a**, Nest-site score
change with two unreliable scouts, and share of episodes choosing the poorest cavity (18 cells, 3 models, 6 seeds).
Shaded rows, coordinator; open squares, recruits rating without own inspection. **b**, Rescued victims change under
silent base (time steps 15 to 44), 3-cell vs 12-cell radio range, and two faulty drones, plus coordinator rank among 15
designs (11 shown; 15 cells, 3 models, 5 seeds). **c**, Realistic minus idealized score (32 and 64 drones, dots; 50 birds,
triangles; Gemini 2.5 and 3.1 Flash-Lite, seeds 0 to 2, 27 cells per design). **d**, Design minus coordinator score (open,
idealized; filled, realistic). **e**, Habitat change (Gemini 2.5 Flash-Lite, 6 seeds): blocked-path trips after (markers) and
before (bars) news arrival; trips along the shortcut opened at time step 24 and discovery episodes; round-3 ideal
cavity choice and mean decision round. Small dots, cells; marks, means; lines, 95% CIs over cells ( **a** - **d** ) or episodes
( **e** ).

**NatureSwarm** 67

**a** **Setup.** Two ways to separate reading from bookkeeping **b** **Edits.** Across team sizes, edits hurt
more often than they helped

![](../images/source-p67-1.png)

three smaller models pooled; percentages,
share of orders changed

helped (proposal bad, order good)
hurt (proposal good, order bad)

![](../images/source-p67-2.png)

8 16 32 64 128
Team size (drones)

2.0

1.5

1.0

0.5

0.0

**c** **Mechanism.** The model's own edits were few and more often wrong **d** **Capability.** Argon's coordinator scored highest at both team sizes

![](../images/source-p67-3.png)

bars, two-world means (number at the base); circle, simple world;
square, complex world; shaded, NatureSwarm

100

75

50

25

Argon, raw-report coordinator
Argon, response threshold

Smaller models, response threshold
Smaller models, neighbour-only NatureSwarm

![](../images/source-p67-4.png)

0
32 drones 128 drones
