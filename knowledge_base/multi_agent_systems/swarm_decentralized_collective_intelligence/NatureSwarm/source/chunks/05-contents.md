# **Contents**

## **Contents**


1 Key figures and prompt designs . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 26
Supplementary Notes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 41
Supplementary Figures and Tables cited in the Results . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 60
2 Supplementary Methods . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 73
3 Main grids: models, parsing and inference . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 74
4 NatureEnv: habitats, models, knockouts and targeted missions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 74
5 Example prompts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 77
6 Visual results . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 81
7 Team evolution and levels of selection in detail . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 82
8 Models and settings . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 86
9 Evolution, orders, text task, atlas and PandemicEnv . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 87


Supplementary Tables 1 and 4 to 18 are in Supplementary Data 2, one sheet per table; Supplementary Tables 2, 3
and 19 are printed here.





## **1 Key figures and prompt designs**

A _cell_ is one model, world or mission, seed and team size, except where it means a square of the RescueEnv grid.
Some figures and the RescueEnv prompts call a time step a tick, and some figure labels keep the names under which a
study was run. Whole-network relay, network relay, whole network, team-wide relay and hand-made NatureSwarm
mean NatureSwarm with network-wide sharing, and neighbour-only NatureSwarm means sharing between neighbours, with or without fading as the legend states. Fixed threshold means the corrected response-threshold drones,
inexpensive or small models the smaller models, router the first form of NatureSwarm with a coordinator, and centre
any central design.

**1.1** **Key figures**

**The span of a frontier model’s coordinator.** Fitted up to 128 drones, the span-of-control law projected that Gemini 4
Argon’s coordinator would fall behind decentralized designs by 1,024 drones, and in a registered study up to 1,024
drones it did not (Supplementary Fig. 1; Supplementary Note 4; tests in Supplementary Tables 5 and 6).

**Search methods for whole teams, rounds 1 to 3.** Supplementary Fig. 2 compares other search methods, including
language-model designers, with the evolution of Methods M4 in three rounds, in which Gemini 2.5 Flash-Lite ran
every team and Gemini 4 Argon proposed designs (Supplementary Note 12; Supplementary Tables 9 and 10 for
rounds 2 and 3). In round 1, six methods searched the 161-design genome in four lines per method and regime,
among them an ADAS-style designer that writes whole designs, island evolution on variants written by the model
and TPE, Bayesian optimization with a tree-structured Parzen estimator. Round 2 ran the colony evolver as one
metapopulation, and round 3 put castes in the genome and added a GEPA-style search that reflects on past failures.
The transfer regimes T and X were never used in development; T is the coupled world (Supplementary Fig. 15) with
_c_ = 0.5.

**Search** **methods** **for** **whole** **teams,** **round** **4.** In round 4, Argon designed colony economies of text agents run
by Gemini 2.5 Flash-Lite with the genes described (INFORMED), anonymized and recoded per line (BLIND), or
described for a world whose stores spoil faster the larger they are and whose patches die below a quarter of capacity,
where the description says a twentieth (DECEPTIVE; Supplementary Fig. 3; tests in Supplementary Table 11). D
is Argon’s designer alone, DBIO adds point mutation, caste recombination, lineage selection and an elitist archive,
GATED-v2 uses these operators more when Argon’s running hit rate is low, and A is a genetic algorithm without a
language model. Panel **d** quotes the DECEPTIVE proposal, stated with a confidence of 0.80 or more, whose measured
fitness fell furthest below its prediction (without markdown bold marks and line breaks).

**1.2** **Single episodes**

The episodes below were run by Gemini 2.5 Flash-Lite, and every replay reproduced its stored result. Where designs
appear side by side, we show the seed whose scores lie closest to each design’s mean, a choice fixed in advance.

**NatureSwarm** 27

![](../images/source-p27-1.png)

![](../images/source-p27-2.png)

Marks, means over seeds 0 to 2, fewer in some cells; bars, 95% intervals
a, c: lines join one design's sizes. b, d: one unjoined mark per team size;
flat coordinator: span = team size; numbers beside hierarchy marks, team size;
response-threshold drones read no drone's report (span 0): not drawn in b, d

**a**

**c**

Complex world: the flat coordinator led local rules at
every size, and the scaled hierarchy led it

100

90

80

70

60

50

8 16 32 64 128 256 512 1,024
Team size (drones)

Simple world: from 32 drones on the designs lay close
together, the hierarchy highest where it ran

100

95

90

85

80

8 16 32 64 128 256 512 1,024
Team size (drones)

Flat coordinator, Gemini 4 Argon
Scaled hierarchy, Gemini 4 Argon
Response threshold, Gemini 2.5 Flash-Lite
Neighbour-only NatureSwarm, Gemini 2.5 Flash-Lite

**b**

100

90

80

70

60

50

**d** Simple world: the same spans, scores close together

100

Complex world: the hierarchy kept every span at 32 or
fewer and scored above the large flat teams

8 16 32 64 128 256 512 1,024
Span: most direct reports one agent read or ordered

95

90

85

80

8 16 32 64 128 256 512 1,024
Span: most direct reports one agent read or ordered

![](../images/source-p27-3.png)

![](../images/source-p27-4.png)

![](../images/source-p27-5.png)

![](../images/source-p27-6.png)

**Supplementary Figure 1:** **Victims rescued by team size and span up to 1,024 drones.** Victims rescued versus
team size ( **a**, **c** ) and span, the maximum direct reports per call ( **b**, **d** ; numbers, team size), in complex ( **a**, **b** ) and
simpler ( **c**, **d** ) worlds. Stars, Argon’s flat coordinator; squares, Argon’s scaled hierarchy, in which no agent reads
more than 32 direct reports (two levels up to 256 drones, three from 512); triangles, response-threshold drones;
diamonds, NatureSwarm in its default setting (the last two run by Gemini 2.5 Flash-Lite). Means over seeds 0
to 2 with 95% confidence intervals (sheet frontier-span-scores).

**Nest-site selection**

In Supplementary Fig. 4, cavities are lettered by true quality from A (best) to G, and B is the decoy, ideal on most
attributes but wet and draughty. The bee colony reached its quorum at E in round 2, and the broadcast colony never
agreed and settled on E by plurality; both had a normalized score of 0.82. The coordinator chose A in round 5 on one
scout’s rating of 8 out of 10 (Example 3 in Supplementary Section 1.3), a single report that here was right, and scored
1.00.

**Migration past hawks**

In Supplementary Fig. 5, the coordinator kept all ten birds together and brought every bird home; the solitary and
flock designs lost four and two birds, and the bee and broadcast flocks brought seven and eight home.

**Herding at the level of single decisions**

In Supplementary Fig. 6, a decision’s social weight is 0 when the choice follows the bird’s own cue, the continuous
estimate behind the prompt’s compass point, and 1 when it follows the social heading, the weighted circular mean of
the headings the bird was shown. In the flock, 0.61 of choices lay within 11.25 degrees of the social heading and 0.32
within 11.25 degrees of the own cue; against the compass point shown, social weights are lower (sheet migrationdecisions).

**Drone search and rescue**

In Supplementary Fig. 7, the coordinator, wolf and ant teams rescued 15, 16 and 15 of the 18 victims, and the solitary
team all 18.

**NatureSwarm** 28

**a** On held-out seeds the three LLM-guided methods lay within 0.02 of each other in every regime; only in the transfer regime did every
method score above every hand-made anchor

1.0

0.9

0.8

0.7

R0: 8 drones R1: 64 drones R2: 8 drones, base fails T: coupled districts, 64 drones (transfer)

![](../images/source-p28-1.png)

hand-made
NatureSwarm

response threshold

coordinator

![](../images/source-p28-2.png)

hand-made
NatureSwarm

response threshold

coordinator

**c** The colony evolver beat truncation evolution but not the
LLM designer it extends; the LLM-guided methods tied

Diamonds, the colony evolver's comparisons (c, f): filled, supported by both
statistical tests (bold value); light, by one; open, by neither. Lines, 95% CI.

**Colony evolver against three methods**

**b** Each LLM-guided method ended above every other method in
every regime (training fitness 0.965 to 1.000 after 50 evaluations)

response threshold

coordinator
hand-made
NatureSwarm

T (transfer)

R0

1.00

0.95

0.90

0.85

10 30 50

![](../images/source-p28-3.png)

![](../images/source-p28-4.png)

![](../images/source-p28-5.png)

10 30 50 10 30 50 10 30
Evaluations (the first 10 are the shared stratified start)

R1

10 30 50

R2

colony evolver − LLM designer,

![](../images/source-p28-6.png)

colony evolver − truncation evolution,

colony evolver − LLM designer,

10 30 50

![](../images/source-p28-7.png)

**d** Neighbour-only relay was in 29 of 48 winners with 64 drones and 11 of 48 with 8;
fading reports were in 11 to 14 of 24 winners in every regime

fading reports

R0 R1 R2 T

truncation evolution

random search

TPE

LLM designer

LLM island evolution

colony evolver

neighbour-only relay

|2|3|
|---|---|
|0|1|
|2|4|
|1|4|
|1|2|
|1|4|

R0 R1 R2 T

![](../images/source-p28-8.png)

![](../images/source-p28-9.png)

number, winners of 4 carrying the mechanism

**e** Round 2, harder regimes (2 lines per method): the colony evolver again beat truncation
evolution, but not detectably the LLM designer

H2: 16 drones,

three failures

X: wildfire, base

silent (transfer)

**Every pair of methods,**
**pooled R0 to R2 (grey)**

_truncation evolution −_

_random search −_

_TPE −_

_LLM designer −_

_LLM island evolution −_

−0.05 0 +0.05
Difference in fraction rescued

(first minus second)

**f** Round 3, castes and heredity: no detectable gain over
three rivals, a gain over truncation evolution

_colony evolver −_
island evolution, K1 to K3
reflective search, K1 to K3
version without heredity, K1 to K3
island evolution, transfer regime Z

truncation evolution (grey)

−0.05 0 +0.05
Difference in fraction rescued

H3: complex world,

32 drones

0.90

0.84

H1: coupled districts,

32 drones

|Col1|Col2|0|
|---|---|---|
||0|0|

dashed lines, hand-made NatureSwarm; small points, line winners

**Supplementary Figure 2:** **Language-model-guided search, truncation evolution, and biological mechanisms**
**across three rounds.** **a** - **d**, Round 1; key above **a** applies to **a**, **b**, **e** . **a**, Held-out fraction rescued per line winner
(open points), method mean (bar), and hand-made anchors (grey lines). **b**, Mean best training fitness across
lines. **c**, Colony evolver versus three methods (diamonds: bold filled, both tests; light, one test; open, neither)
and R0 to R2 pooled pairwise differences (grey dots, uncorrected). **d**, Winners per mechanism. **e**, Round 2
( _n_ = 2 lines per method; _c_ = 0.75 in H1, H3; Supplementary Table 9). **f**, Round 3 ( _n_ = 4 lines per method, _n_ = 2
truncation evolution, 12 held-out worlds; K1 to K3, training regimes; Z, transfer; diamonds as in **c** ; grey dot,
versus truncation evolution; Supplementary Table 10). Intervals, 95% CIs over held-out seeds or worlds.

**NatureSwarm** 29

Small dots, line winners (one per world pair and line); mark and bar, mean and 95% CI

**b**

**a**
INFORMED

BLIND

DECEPTIVE

designer (D)

designer with biological

operators (DBIO)

gated mix (GATED-v2)

genetic algorithm (A)

DBIO

GATED-v2
A

DBIO

GATED-v2
A

DBIO

GATED-v2
A

Filled, a tested difference supported by both statistical tests; open, tested and not
supported; light, descriptive. Dashed line, the margin for GATED-v2 to count as no worse

−0.02 0 +0.02 +0.04
minus the designer D (same world pair and line)

![](../images/source-p29-1.png)

0.80 0.85 0.90

![](../images/source-p29-2.png)

![](../images/source-p29-3.png)

0.90 0.80 0.85 0.90

held-out fitness of the line winners

0.60 0.65 0.70

**c** One point per design offspring of D, DBIO and GATED-v2;
grey line, predicted equals measured

INFORMED DECEPTIVE

**d**

![](../images/source-p29-4.png)

Designer D, economy-c2 pair, deceptive world, line 6, generation 4: proposal 2 of 4

```
 Refined High-Storer Waggle: Builds directly on evaluation 29 (the Gen 3 winner) with
 3/8 forager, 1/8 nurse, 1/8 scout, 3/8 storer, nudging reserve slightly higher
 (1.38) and quota to 0.34 to buffer against harsh winters while maintaining steady
 harvesting.

 "predicted": 0.67,
 "confidence": 0.80

```

![](../images/source-p29-5.png)

0.5 0.6 0.7 0.8 0.9
fitness predicted by Gemini 4 Argon

stated confidence

predicted fitness

measured fitness, mean of its

two training worlds

0 0.25 0.5 0.75 1
