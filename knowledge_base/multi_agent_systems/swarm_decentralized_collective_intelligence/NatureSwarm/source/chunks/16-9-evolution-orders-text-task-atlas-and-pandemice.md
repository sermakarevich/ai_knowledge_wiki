# **9 Evolution, orders, text task, atlas and PandemicEnv**

## **9 Evolution, orders, text task, atlas and PandemicEnv**


Here we collect the full figure of the evolution studies (Supplementary Fig. 25), where the coordinator’s orders went
(Supplementary Fig. 26), the text task (Supplementary Fig. 27), every design set against the coordinator (Supplementary Fig. 28), the mechanisms of natural collectives with what each did for our teams (Supplementary Table 19), and
one recorded day of PandemicEnv (Supplementary Fig. 29).



**a** The search loop **b** Genomes by generation



![](../images/source-p87-1.png)









64 drones
3.1 Flash-Lite



8 drones, base fails
2.5 Flash-Lite



**c** Frontier model, 16 drones


100





![](../images/source-p87-2.png)







50













Generation



0


|Col1|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
||||||
||||||
||||||
||||||
||||||


|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|
|---|---|---|---|---|---|---|---|---|---|
|||||||||||
|||||||||||
|||||||||||
|||||||||||
|||||||||||
|||||||||||


|Col1|Col2|
|---|---|
|||
|||


|Col1|Col2|Col3|Col4|Col5|Col6|Col7|
|---|---|---|---|---|---|---|
||||||||
||||||||
||||||||
||||||||







50→10%



50→10% 50→0%







![](../images/source-p87-3.png)





















0.58


0.46


0.15


0.55







0 0.5 1













0 0.5 1



0 0.5 1



0 0.5 1



filled dot, mean; circles, runs; 0 0.5 1 0 0.5 1 0 0.5 1
line, 95% interval Final frequency of the cooperative gene (dotted line, start)



**Supplementary Figure 25:** **Whole-team evolution dropped smaller models’ coordinators.** **a**, Search loop: ten team
designs (violet, coordinator; pink, **NatureSwarm** ; grey, other) run the mission; the best half is kept and mutants fill
up. **b**, Genomes by generation and kind in each population of ten, also drawn in Fig. 5c (Gemini 2.5 Flash-Lite in
three settings, Gemini 3.1 Flash-Lite in one; **NatureSwarm** by relay type); violet, share of coordinator genomes at
start and end. **c**, Coordinator genomes with 16 drones, two populations per model (filled and open markers; dotted
line, start). **d**, Mean winner minus the coordinator on new seeds, five new populations each of evolution and random
search. **e**, Designs with 64 drones on new seeds (data of Fig. 5d); dots, drones; triangle, base station; right, prompt
tokens per drone call. **f**, Final frequency of each cooperative gene in **NatureSwarm** drones under four kinds of
selection, in costless and costly worlds (circles, runs; dotted line, start). Hatched diamonds, evolved winners. Lines,
95% confidence intervals over new seeds ( **d**, **e** ) or runs ( **f** ), hidden when narrower than a marker.

**NatureSwarm** 88



**a** Where drones were sent


Coordinator Neighbour-only NatureSwarm


SW


NW


NE


SE



**b** One call, many orders



![](../images/source-p88-1.png)

![](../images/source-p88-2.png)

SW NW NE SE
district of the site



![](../images/source-p88-3.png)

![](../images/source-p88-4.png)

SW NW NE SE
district of the site



Share of site assignments by distance


same district next district two or more away



100


10


1



![](../images/source-p88-5.png)

![](../images/source-p88-6.png)



8 32 128 512
Team size (drones)

|Coordinator 47%|25%|28%|Col4|Col5|
|---|---|---|---|---|
|Neighbour-only NatureSwarm 75%|Neighbour-only NatureSwarm 75%|Neighbour-only NatureSwarm 75%|23%||


matrix cells, 0.03% to 8% (log)


**Supplementary Figure 26:** **The coordinator’s orders crossed districts and came many to a call.** **a**, Site assignments
with 128 drones (16 districts in four quadrants), from each drone’s district to the site’s, and shares by distance, for
the coordinator and **NatureSwarm** with neighbour sharing and no fading (labelled Neighbour-only NatureSwarm).
**b**, Orders per call against team size; a drone decides for itself alone.



100


80


60


40


20


0



Argon's coordinator
(4 and 64 agents)

Coordinator,
one call per case

Neighbour exchange
Evidence threshold

Board


Coordinator,
all cases in one call



![](../images/source-p88-7.png)

![](../images/source-p88-8.png)

4 8 16 32 64
Team size (agents)


Single models (thin lines)


Gemini 2.5 Flash-Lite Gemini 3.1 Flash-Lite

gpt-oss 20B Gemini 4 Argon


**Supplementary** **Figure** **27:** **The** **text** **task:** **accuracy** **against** **team** **size.** Agents on a ring each answer one theft
case whose six documents are split in pairs between the case’s agent and its two neighbours, except in about a
quarter of the cases, where one pair lies _N_ /2 _−_ 1 steps away on the ring (Supplementary Note 15 and Supplementary
Section 1.4). Neighbour exchange passes documents along the ring; evidence-threshold agents read farther until
sure; on the board every agent reads all documents. Thick lines, the mean of the three smaller models; thin lines,
single models; Argon ran 4 and 64 agents. Supplementary Table 14 (row 12) compares neighbour exchange with the
coordinators that answered every case in one call, at 64 agents.

**NatureSwarm** 89


**Small, reliable teams** **Larger teams** **Something fails** **Calls take time**



Base
silent

RescueEnv



128 drones,
districts

RescueEnv



Lying
scouts

NatureEnv



Real
time

RescueEnv tested



RescueEnv



32 drones,
one area

RescueEnv



24
missions

NatureEnv



8
drones

RescueEnv



Radio

loss



Slow,
lossy links

RescueEnv



False
reports


RescueEnv



_a program, no model_



![](../images/source-p89-1.png)





**Ants** Ant design −10.2 −14.1 −11.7 **+17.2** +5.6 −1.1 −13.3 +0.8 8/10
_trail marks that fade_


**Birds** Flock design −17.4 −7.8 −6.2 **+34.2** +9.3 +0.4 −3.0 +3.2 8/10
_nearest neighbours_


**Wolves** Wolf-pack design - −6.7 −5.6 - +11.1 +3.7 −1.5 5/8
_hunting pairs_


**Fish** Fish-school design - −13.3 −6.2 - +4.1 +4.1 −8.5 5/8
_move only together_


**Slime moulds** Slime-mould design - −12.2 −11.7 - +10.0 +8.9 −4.4 5/8
_used links thicken_


**Fireflies** Firefly design - −7.0 −5.6 - +7.0 +8.1 −2.2 5/8
_synchronized flashes_



![](../images/source-p89-2.png)



coordinator better design better

95% CI excludes 0 not run                                                   - design not in that test bed

−40 0 +40



**Supplementary Figure 28:** **Where each design beat the coordinator.** Each cell is a design’s score minus the coordinator’s under the same condition, models and seeds, in points of score or of victims rescued; outlined and bold, the
95% confidence interval excludes zero; grey, not run; dash, the design does not exist in that test bed; right, conditions
run of those possible; *, 64 drones; †, Gemini 2.5 Flash-Lite’s drones; ‡, the board at the base station (slow, lossy
links). Rows come from each design’s own study, so models and seeds differ between rows: the RescueEnv cells
of **NatureSwarm** for eight drones, the disruptions and slow links from Supplementary Note 7, the message board’s
other cells from Supplementary Note 14 and, in NatureEnv, Fig. 3b, and the cells of **NatureSwarm** with a coordinator
and in real time (all 20 world instances) from Supplementary Note 11. Supplementary Data 1 (sheet atlas) gives the
other cells’ models, seeds and source.

**NatureSwarm** 90


**Supplementary Table 19: Mechanisms of natural collectives and what each did for teams of LLM agents.** Each row
gives one mechanism, under its name in animal-behaviour research, and the design that carried it; rows are grouped
by the animals it comes from, though most occur in several. The bar gives the design’s effect in points of score or
of victims rescued, with its 95% confidence interval, in the registered test named in grey (for most rows the largest
one): a gain over the coordinator or, for the map of searched areas, the rescues of **NatureSwarm** with the map minus
those without it. The right column gives a test in which the design did not lead. Dots mark the mechanisms that
**NatureSwarm** combines. Supplementary Fig. 28 shows every design under every condition, and Supplementary
Table 14 gives the estimates.



Mechanism Design tested, and what its

_•_ in **NatureSwarm** agents do



Effect in points (grey: the test and
its 95% CI)


0 20 40



Where the design did not lead
♦ another design led _[⃝]_ about
level



**Bees:** _scouts inspect sites before a quorum forms; workers take a task when its stimulus passes their threshold; foragers that wait to_
_unload change task_ [3][,][10][,][13][,][18][,][19][,][33][–][35]



1 **Quorum sensing** _•_ Bee design: scouts inspect a
site, then a quorum commits.


2 **Response thresholds** Response-threshold drones:
take a task once the need
posted by the base passes their
threshold.

3 **Unloading delay** _•_ **NatureSwarm** with a
coordinator: drones follow it
only while its orders arrive
promptly and can be used.



+35.1


+37.9


+16.8



lying scouts
CI 28.6 to 42.2


128 drones, smaller models
CI 34.9 to 40.5


lost contact, 8 drones
CI 13.0 to 20.6



**Ants:** _workers coordinate through marks left in their surroundings, and trail pheromones fade_ [12][,][36][,][37]



♦ Coordinator +9.8 over the 24
missions without lying scouts


♦ Frontier model’s coordinator,
at every size to 128 drones


_⃝_ No failure, 8 drones: level

with the coordinator (+0.7)


_⃝_ Eight drones, nothing failing:



4 **Stigmergy** _•_ **NatureSwarm** : a shared map of
the areas already searched.



against no map, 128 drones
CI 4.0 to 9.1



+6.5



the areas already searched. against no map, 128 drones **NatureSwarm** level with the

CI 4.0 to 9.1 coordinator ( _−_ 0.3)

5 **Signal decay** _•_ **NatureSwarm** in NatureEnv: +11.9 _⃝_ Drone rescue: removing
the roost keeps only the four blocked trail fading changed rescues by 0.4
newest reports of each CI 5.1 to 17.9 points
destination, so older reports
drop out.



+11.9



_⃝_ Drone rescue: removing



blocked trail
CI 5.1 to 17.9



fading changed rescues by 0.4
points



**Birds:** _roosts may serve as information centres; flock members track their nearest neighbours_ [8][,][9][,][17]



6 **Information centre** _•_ **NatureSwarm** with
network-wide sharing: every
drone carries and relays the
record.

7 **Nearest neighbours** _•_ **NatureSwarm** : each drone
passes records to its radio
neighbours and decides from
them.



+24.1


+18.9



radio loss, 8 drones
CI 14.8 to 32.4


real time, frontier model
CI 13.4 to 24.3



♦ A rule-based coordinator
program rescued 86.9% with
a silent base


♦ That model’s coordinator +4.3
while time paused


♦ Frontier model’s teams kept
the coordinator (16 drones);
random search close



**Selection:** _organizations kept by their rescues, as in artificial selection_ [38]



8 **Artificial selection** Evolved organizations: scored
by rescues for five generations;
the better half kept.



+17.4



64 drones
CI 14.2 to 21.0

**NatureSwarm** 91



**a** One day in PandemicEnv: 256 counties around Dallas


county; darker: more infections with the variant


local alert testing team strongest commuting link



**b** Who decides


State coordinator: one model reads every

county's reports and gives every order


NatureSwarm: a county with a finding calls its
commuting partners; the pooled evidence raises
the alert, and each county's model places its teams


Score: the variant's infections averted

at a fixed budget of alert-days



**c** NatureSwarm led its coordinators at every size


100

sees true infections 96%


NatureSwarm, Gemini 3.1 FL 81%



75


50


25


0



detection program, no model 80%


NatureSwarm, Gemini 2.5 FL 75%


published allocator, no model 71%


coordinator, Gemini 2.5 FL 52%


coordinator, Gemini 3.1 FL 12%



![](../images/source-p91-1.png)

![](../images/source-p91-2.png)

16 32 64 256 1,024
Counties



![](../images/source-p91-3.png)

![](../images/source-p91-4.png)

**Supplementary Figure 29:** **PandemicEnv:** **one recorded day and the registered study of the earlier design.** **a**, Day
40 of one episode with 256 counties around Dallas ( **NatureSwarm** without general alerts, Gemini 3.1 Flash-Lite, seed
300): counties sized by population and shaded by infections with the variant, each county’s strongest commuting
link, testing teams and local alerts. **b**, Who decides. **c**, Infections with the variant averted against no action, by
number of counties (means over seeds 300 to 302; Supplementary Note 13).





## **Supplementary References**


[1] Choi, H.-L., Brunet, L. & How, J. P. Consensus-based decentralized auctions for robust task allocation. _IEEE_

_Transactions on Robotics_ **25**, 912–926 (2009).

[2] Bastani, H. _et al._ Efficient and targeted COVID-19 border testing via reinforcement learning. _Nature_ **599**, 108–113

(2021).

[3] Bonabeau, E., Theraulaz, G. & Deneubourg, J.-L. Quantitative study of the fixed threshold model for the regula
tion of division of labour in insect societies. _Proceedings of the Royal Society of London. Series B: Biological Sciences_
**263**, 1565–1569 (1996).

[4] Hutwagner, L., Thompson, W., Seeman, G. M. & Treadwell, T. The bioterrorism preparedness and response

Early Aberration Reporting System (EARS). _Journal of Urban Health_ **80**, i89–i96 (2003).

[5] Hyun, J., Waytowich, N. R. & Chen, B. CREW-wildfire: Benchmarking agentic multi-agent collaborations at

scale. _Transactions on Machine Learning Research_ (2025). URL `[https://openreview.net/forum?id=8mr27qFzKR](https://openreview.net/forum?id=8mr27qFzKR)` .

[6] Ji, Z., Hyun, J. & Chen, B. Organizational principles enable collective intelligence in embodied AI. _arXiv preprint_

_arXiv:2609.11737_ (2026). URL `[https://arxiv.org/abs/2609.11737](https://arxiv.org/abs/2609.11737)` .

[7] Grassé, P.-P. La reconstruction du nid et les coordinations interindividuelles chez _Bellicositermes_ _natalensis_ et

_Cubitermes_ sp. La théorie de la stigmergie: essai d’interprétation du comportement des termites constructeurs.
_Insectes Sociaux_ **6**, 41–80 (1959).

[8] Ward, P. & Zahavi, A. The importance of certain assemblages of birds as “information-centres” for food-finding.

_Ibis_ **115**, 517–534 (1973).

[9] Marzluff, J. M., Heinrich, B. & Marzluff, C. S. Raven roosts are mobile information centres. _Animal Behaviour_ **51**,

89–103 (1996).

[10] Seeley, T. D. _Honeybee Democracy_ (Princeton University Press, Princeton, NJ, 2010).

[11] Laland, K. N. Social learning strategies. _Learning & Behavior_ **32**, 4–14 (2004).

[12] Jeanson, R., Ratnieks, F. L. W. & Deneubourg, J.-L. Pheromone trail decay rates on different substrates in the

Pharaoh’s ant, _Monomorium pharaonis_ . _Physiological Entomology_ **28**, 192–198 (2003).

[13] Seeley, T. D. & Buhrman, S. C. Nest-site selection in honey bees: how well do swarms implement the “best-of-N”

decision rule? _Behavioral Ecology and Sociobiology_ **49**, 416–427 (2001).

**NatureSwarm** 92


[14] Bonabeau, E., Dorigo, M. & Theraulaz, G. Inspiration for optimization from social insect behaviour. _Nature_ **406**,

39–42 (2000).

[15] MacNulty, D. R., Tallian, A., Stahler, D. R. & Smith, D. W. Influence of group size on the success of wolves

hunting bison. _PLoS ONE_ **9**, e112884 (2014).

[16] Muro, C., Escobedo, R., Spector, L. & Coppinger, R. P. Wolf-pack (Canis lupus) hunting strategies emerge from

simple rules in computational simulations. _Behavioural Processes_ **88**, 192–197 (2011).

[17] Ballerini, M. _et al._ Interaction ruling animal collective behavior depends on topological rather than metric dis
tance: evidence from a field study. _Proceedings of the National Academy of Sciences_ **105**, 1232–1237 (2008).

[18] Theraulaz, G., Bonabeau, E. & Deneubourg, J.-L. Response threshold reinforcements and division of labour in

insect societies. _Proceedings of the Royal Society of London. Series B: Biological Sciences_ **265**, 327–332 (1998).

[19] Seeley, T. D. The tremble dance of the honey bee: message and meanings. _Behavioral Ecology and Sociobiology_ **31**,

375–383 (1992).

[20] Dornhaus, A., Powell, S. & Bengston, S. Group size and its effects on collective organization. _Annual Review of_

_Entomology_ **57**, 123–141 (2012).

[21] Seeley, T. D. & Morse, R. A. Nest site selection by the honey bee, _Apis_ _mellifera_ . _Insectes_ _Sociaux_ **25**, 323–337

(1978).

[22] Pei, S., Kandula, S. & Shaman, J. Differential effects of intervention timing on COVID-19 spread in the United

States. _Science Advances_ **6**, eabd6370 (2020).

[23] Li, R. _et al._ Substantial undocumented infection facilitates the rapid dissemination of novel coronavirus (SARS
CoV-2). _Science_ **368**, 489–493 (2020).

[24] Pei, S., Yamana, T. K., Kandula, S., Galanti, M. & Shaman, J. Burden and characteristics of COVID-19 in the

United States during 2020. _Nature_ **598**, 338–341 (2021).

[25] Volz, E. _et al._ Assessing transmissibility of SARS-CoV-2 lineage B.1.1.7 in England. _Nature_ **593**, 266–269 (2021).

[26] Tsui, J. L.-H. _et al._ Genomic assessment of invasion dynamics of SARS-CoV-2 Omicron BA.1. _Science_ **381**, 336–343

(2023).

[27] Huisman, J. S. _et al._ Wastewater-based estimation of the effective reproductive number of SARS-CoV-2. _Environ-_

_mental Health Perspectives_ **130**, 057011 (2022).

[28] Peccia, J. _et al._ Measurement of SARS-CoV-2 RNA in wastewater tracks community infection dynamics. _Nature_

_Biotechnology_ **38**, 1164–1167 (2020).

[29] Chiu, W. A. & Ndeffo-Mbah, M. L. Using test positivity and reported case rates to estimate state-level COVID-19

prevalence and seroprevalence in the United States. _PLOS Computational Biology_ **17**, e1009374 (2021).

[30] Larremore, D. B. _et al._ Test sensitivity is secondary to frequency and turnaround time for COVID-19 screening.

_Science Advances_ **7**, eabd5393 (2021).

[31] Paul, P. _et al._ Genomic surveillance for SARS-CoV-2 variants circulating in the United States, December 2020–

May 2021. _MMWR. Morbidity and Mortality Weekly Report_ **70**, 846–850 (2021).

[32] Kretzschmar, M. E. _et_ _al._ Impact of delays on effectiveness of contact tracing strategies for COVID-19: a mod
elling study. _The Lancet Public Health_ **5**, e452–e459 (2020).

[33] Seeley, T. D. & Visscher, P. K. Quorum sensing during nest-site selection by honeybee swarms. _Behavioral Ecology_

_and Sociobiology_ **56**, 594–601 (2004).

[34] Jones, J. C., Myerscough, M. R., Graham, S. & Oldroyd, B. P. Honey bee nest thermoregulation: diversity
promotes stability. _Science_ **305**, 402–404 (2004).

[35] Weidenmüller, A. The control of nest climate in bumblebee ( _bombus terrestris_ ) colonies: interindividual variabil
ity and self reinforcement in fanning response. _Behavioral Ecology_ **15**, 120–128 (2004).

[36] Goss, S., Aron, S., Deneubourg, J. L. & Pasteels, J. M. Self-organized shortcuts in the Argentine ant. _Naturwis-_

_senschaften_ **76**, 579–581 (1989).

[37] Gordon, D. M. The organization of work in social insect colonies. _Nature_ **380**, 121–124 (1996).

[38] Darwin, C. _On the Origin of Species by Means of Natural Selection, or the Preservation of Favoured Races in the Struggle_

_for Life_ (John Murray, London, 1859).
