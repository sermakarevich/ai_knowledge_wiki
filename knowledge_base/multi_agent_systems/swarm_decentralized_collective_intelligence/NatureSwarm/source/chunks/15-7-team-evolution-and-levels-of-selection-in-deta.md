# **7 Team evolution and levels of selection in detail**

## **7 Team evolution and levels of selection in detail**


Supplementary Fig. 22 shows the evolution of whole drone teams and Supplementary Fig. 23 the levels of selection;
Supplementary Figs 17, 18 and 25 summarize both studies, and Supplementary Note 12 gives their numbers.

**NatureSwarm** 83



**a** Population by generation


Gemini 2.5 Flash-Lite, two lines per condition Gemini 3.1 Flash-Lite, one line



**b** Genes of the final NatureSwarm genomes



R2 base fails


0 1 2 3 4



R1 64 drones


0 1 2 3 4



NatureSwarm

fixed threshold

wolf

bee

solitary

two-level coordinator

coordinator

central genomes,
per line



0 50 100



reports expire (fade)



100


50



R0 8 drones



R0


R1


R2


R1



neighbour-only relay



13/13


5/5


11/17


7/8



Gemini 2.5 Flash-Lite


4/13


5/5


11/17


Gemini 3.1 Flash-Lite


7/8



![](../images/source-p83-1.png)

0
0 1 2 3 4



R1 64 drones


0 1 2 3 4



0 50 100



![](../images/source-p83-2.png)

![](../images/source-p83-3.png)

generation



genomes (%)


**d** R1 winner: relay reverted, most of the gain lost



**c** Victims rescued on held-out seeds



![](../images/source-p83-4.png)

Gemini 2.5 Flash-Lite Gemini 3.1 Flash-Lite (R1 only) shaded rows, a condition's own winners (dark); pale, tested elsewhere coordinator (mean) 95% CI



R0 8 drones

coordinator
two-level coordinator

solitary

bee
fixed threshold

wolf
NatureSwarm (hand-made)


R0 whole-network, fade 20
R0 whole-network, fade 10
R1 neighbour-only, fade 10
R1 threshold, local + areas
R2 whole-network, fade 20
R2 neighbour-only, fade 20

_line winner, Gemini 3.1 Flash-Lite_

R1 neighbour-only, fade 10


40 60 80 100



R1 64 drones


40 60 80 100
victims rescued (%)



![](../images/source-p83-5.png)

40 60 80 100



R2 base fails



evolved winner


whole-network relay


no fade


60 80 100
victims
rescued (%)



2,969


3,071



0 1,500 3,000
input tokens

per call



1,502


1,644



**e** Neighbour-only minus whole-network relay



![](../images/source-p83-6.png)



R0
R1
R2


R1





0 10 20
percentage points



![](../images/source-p83-7.png)

![](../images/source-p83-8.png)

**Supplementary** **Figure** **22:** **Selection** **on** **whole** **drone** **teams** **of** **smaller** **models** **discards** **the** **coordinator** **and,** **in**
**large** **teams,** **favours** **records** **passed** **only** **between** **neighbours.** R0, eight drones; R1, 64 drones in a large tiled
world; R2, eight drones whose base fails for time steps 15 to 44. Two lines of ten genomes per condition for five
generations with Gemini 2.5 Flash-Lite, and one line in R1 with Gemini 3.1 Flash-Lite (open symbols). **a**, Design
families by generation, lines pooled; black lines, share of central genomes (every line started half central). **b**, Final
NatureSwarm genomes with neighbour sharing or with reports that fade after 10 or 20 time steps. **c**, Victims rescued
on held-out seeds by the seven hand-made designs and the line winners, each tested with its own model; shaded
rows, each condition’s own winners; dotted line, the coordinator’s mean. **d**, The R1 line-0 winner with networkwide sharing, no fade or both, with input tokens per call (bars). **e**, Each condition’s evolved NatureSwarm winners
with neighbour sharing minus network-wide sharing, paired by seed. Points, means; lines, 95% confidence intervals
over seeds.

**NatureSwarm** 84



**a** cooperative selfish



**I, individual**



**G, group**



**K, kin (clonal)**



**R, random**



teams of mixed genomes



teams of mixed genomes



clonal teams (one genome)



teams of mixed genomes



each drone's credit:
tournaments among 64 drones



team score:
tournaments among 8 teams



team score:
tournaments among 8 teams



no selection:
random draws



![](../images/source-p84-1.png)

all cooperative


all selfish


coordinator


75 80 85 90
victims rescued on held-out cells (%)


Clonal teams moved both genes

**g** farthest from 0.5


filled circles, share gene; open squares, help gene;
small dots, runs; lines, 95% CI

|I<br>G|Col2|Col3|
|---|---|---|
|K<br>R<br>5|||



0.00 0.25 0.50 0.75 1.00
gene frequency, generation 8



copied clonal teams


Team scores followed the world,
not the life cycle


means of the runs;
line style, life cycle as in b



**b**


0.9


0.8


0.7


0.6


0.5


0.4


0.3


0.2


**e**


share, own


share, teammates


help, own


help, teammates


relay, own


relay, teammates



offspring drones,
assembled at random


Cooperation stayed
near its start


thin lines, runs; thick, means;
grey line, the start


0 2 4 6 8
generation


Sharing cost the sharer
nothing measurable



![](../images/source-p84-2.png)

black circles, randomized teams; grey squares, evolution;
filled, own gene; open, teammates'; lines, 95% CI


−1 0 1
effect on a drone's credit (victims)



**d**



offspring drones,
assembled at random


Every life cycle ended near
all-cooperative teams


mark and line, mean and 95% CI; small dots, runs;
open, hand-made reference teams


I


G


K


R


G25





copied teams,
5% of drones migrate


**c**


95.0


92.5


90.0


87.5


85.0


82.5


80.0


77.5



**f**



![](../images/source-p84-3.png)

0 2 4 6
generation (even: clustered, odd: wildfire)


Selection between and within
teams was near zero


Price partition; filled, between teams;
open, within; lines, 95% CI


I, between


I, within


G, between


G, within


K, between


K, within


R, between


R, within


G25, between


G25, within


−0.02 0.00 0.02 0.04
selection on cooperation per generation



![](../images/source-p84-4.png)

![](../images/source-p84-5.png)

**Supplementary** **Figure** **23:** **Selecting** **drones** **for** **their** **own** **success** **did** **not** **remove** **cooperation,** **sharing** **cost** **the**
**sharer** **nothing** **measurable,** **and** **when** **cooperation** **cost** **the** **actor,** **clonal** **teams** **kept** **it.** Each drone of a NatureSwarm team (Gemini 2.5 Flash-Lite) carried genes enforced in code. _Upper_ _figure,_ _costless_ _cooperation_ (a share
gene: its finds enter the record it passes on; a help gene: it sees calls for a second drone at trapped victims). **a**, Life
cycles: I, tournaments among the 64 drones on credit, offspring assembled at random; G, tournaments among the
8 teams on team score, 5% migration (G25, 25%); K, clonal teams under team selection; R, random draws. **b**, Mean
cooperation (share of the two genes on) by generation; thin lines, the five runs; thick lines, means. **c**, Victims rescued
in training. **d**, Final populations on 32 held-out cells per run (small dots, runs), with all-cooperative, all-selfish and
coordinator teams (open markers). **e**, Effect of a drone’s own gene (filled) and its 7 teammates’ genes (open) on its
credit, for share, help and relay (offering relay duty; randomized teams only), in randomized teams (circles) and during evolution (squares). **f**, Price partition of the change in cooperation per generation into selection between (filled)
and within (open) teams. **g**, Final frequency of each gene (circles, share; squares, help).

**NatureSwarm** 85



0.8


0.6


0.4


0.2


0.0


I


G


K


R



![](../images/source-p85-1.png)

0 2 4 6 8
generation


Help gene: held-out scores of the
final populations barely differed



**a**



1.0


0.8


0.6


0.4


0.2


0.0



Helping gene: clonal teams raised it,
individual selection lowered it


thin lines, runs; thick, means;
line style and label, life cycle


0 2 4 6 8
generation


Selection acted mainly between
clonal teams


Price partition; filled, between teams;
open, within; lines, 95% CI



relay, randomized: own


relay, randomized: teammates


help, randomized: own


help, randomized: teammates


help, evolution: own


help, evolution: teammates


share, randomized: own


share, randomized: teammates


share, evolution: own


share, evolution: teammates



In evolution, each act cost its actor
and helped its teammates


filled circles, own gene; open squares, teammates';
black, the evolved genes; grey, relay; lines, 95% CI


−1 0 1
effect on a drone's credit (victims)



**b**
Sharing gene: clonal teams raised it


thin lines, runs; thick, means;
line style and label, life cycle


1.0



mark and line, mean and 95% CI; small dots,
runs; open, hand-made reference teams


share I, between

share I, within
share G, between

share G, within
share K, between

share K, within
share R, between

share R, within


help I, between

help I, within
help G, between

help G, within
help K, between

help K, within
help R, between

help R, within



![](../images/source-p85-2.png)

**c** Share gene: held-out scores of the
final populations barely differed


mark and line, mean and 95% CI; small dots,
runs; open, hand-made reference teams


I


G


K


R


all cooperative


all selfish


coordinator


60 70 80 90
victims rescued, held out (%)



![](../images/source-p85-3.png)

60 70 80
victims rescued, held out (%)



**d**



all cooperative


all selfish


coordinator



![](../images/source-p85-4.png)

0.00 0.05 0.10
selection on the gene per generation



![](../images/source-p85-5.png)

**Supplementary** **Figure** **23:** **Levels** **of** **selection** **(continued).** _Lower_ _figure,_ _costly_ _cooperation_ (one gene per drone for
an act that costs it rescue time: holding a relay post, answering calls for help or recording scarce finds). **a**, Effect of
a drone’s own gene (filled; cost to the actor) and of its 7 teammates’ genes (open; benefit) on its credit; relay also
lowered the team score (not drawn). **b**, Gene frequency by generation under I, G, K and R; thin lines, runs (8 for
share, 7 for help). **c**, Final populations on 24 held-out cells per run. **d**, Price partition as in the upper **f** . Marks, means;
lines and bars, 95% intervals (cluster-robust for the effects on credit).

**NatureSwarm** 86





## **8 Models and settings**


**Models** **and** **access** **dates.** Supplementary Table 3 gives each model’s identifier and the days on which we called
it, from 2 November 2026 (the main grids) to 30 November 2026 (the message board run by Gemini 4 Argon, Supplementary Note 14). We called the Gemini models through Google’s API and the other hosted models through
OpenRouter. Gemini 4 Argon was the exception: we called it through OpenRouter and, from 6 November, also
through the Gemini API.


**Sampling settings.** Every agent sampled at temperature 0.7 with a per-call seed derived from the episode seed,
the agent and the time step. We cached every call by its full request, so a rerun reproduces an episode exactly. Replies
could use up to 350 tokens in NatureEnv and 700 in RescueEnv. Coordinators of growing teams received at least
2,000 tokens plus 40 for each idle drone they ordered, and text-task agents 2,000 tokens plus 150 per case (Argon,
8,000 plus 150 per case). Gemini 4 Argon received 32,768 tokens, its output limit, in the frontier-span and real-time
studies, and 2,000 tokens per drone call when it ran response-threshold drones (with 128 drones) and in the 16-drone
evolution study. Reasoning tokens count against these budgets. Gemini 2.5 Flash-Lite ran with a thinking budget of
0 in RescueEnv and the text task, gpt-oss models with low reasoning effort and the other models with their default
reasoning. When a request failed through a rate limit, a server error or a timeout (120 to 600 s, and 900 s for Argon
in the frontier-span study), we retried it with exponential back-off, up to 10 times in the main grids and 30 in later
studies; an episode that still failed was rerun from the call cache. A reply that arrived but could not be read was
neither sent again nor sampled again, and the agent took the fallback option of Supplementary Section 3.





**b** **Coordinators given the drones' budget, new seeds**


90



90


80


70


60


50


40


30







![](../images/source-p86-1.png)









80


70


60


50


40


30














|Stored|span-study designs, seeds 0 to 2|
|---|---|
|Greed|y planner|
|<br>(no mo|<br>Response-threshold<br>drones<br>Neighbour-onl<br>~~NatureSwarm~~<br> <br> del call)|
||~~Coordinator with~~<br>planner tool<br>|
||Matched control<br>Per-district<br>coordinators<br>Hand-made<br>NatureSwarm|
||Two-level<br>coordinator|
||State-table<br>coordinator|
||Coordinator|
|||



0 100,000 1 million
Prompt tokens per episode (log scale)



1 million 10 million
Prompt tokens per episode (log scale)



**Supplementary Figure 24:** **Victims rescued against prompt tokens per episode with 128 drones.** Stored episodes of
the three smaller models in both worlds; each marker is a mean per episode, and the horizontal axes are logarithmic.
**a**, Designs of the growing-team study on seeds 0 to 2 (values of Supplementary Table 13b); a planner tool raised the
coordinator’s rescues while cutting its prompt tokens to about a third. The greedy planner calls no model and is
drawn left of the dashed line. **b**, The study that gave coordinators the drones’ budget, on new seeds: the coordinator, a token-matched coordinator (one call per batch of eight idle drones), a call-matched coordinator (one call per
idle drone), response-threshold drones and NatureSwarm, each labelled with its calls per episode (Supplementary
Note 3).

**NatureSwarm** 87
