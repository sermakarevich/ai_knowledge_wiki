PDF: https://arxiv.org/pdf/2612.06455
# NatureSwarm: Nature-Inspired Coordination for Large-Scale LLM Multi-Agent Systems
Source: https://arxiv.org/pdf/2612.06455
Kind: pdf
Fetched: 2026-12-17T09:15:25.992384+00:00
Tool: pdfparse

**NatureSwarm** 1



![](../images/source-p1-1.png)

**NatureSwarm** 2


Multi-agent systems of large language models (LLMs) are used to divide work among
agents that run in parallel, to coordinate parties that each hold part of the information or act
in different places, and to simulate populations and societies [1][–][3] . Such systems have designed
nanobodies against new SARS-CoV-2 variants (the Virtual Lab [4] ) and proposed research hypotheses that laboratory tests later supported in several cases (Co-Scientist [5] ). OpenAI also
reported that about 10,000 agents had produced a proposed proof, still being checked, of finitetime blow-up in the Navier–Stokes equations [6][,][7] . Such systems now range from a few agents
to thousands, and the more agents work on one problem, the more it matters how they are organized: whether one agent directs the others or each decides from what it learns from them.
Many current systems borrow their organization from human firms, with a manager agent that
assigns roles and tasks to the others [8][–][10] . We call such an agent a central coordinator: it reads
every report and gives every order.


A central coordinator’s work grows with its team. Consider one that directs drones searching a burning area for victims. With eight drones, it reads eight reports and writes eight orders.
With 128 drones, it must read 128 reports and, in a single reply, assign every idle drone without overstaffing any site. That reply takes time, during which the fire spreads and drones that
await orders stand idle, and because every report and order passes through the coordinator,
no drone gets orders if it fails. A coordinator therefore meets three limits as its team grows:
the load of deciding for every agent, the delay while agents wait for its replies and the risk
that its failure stops the whole team. Management theory has long held that one manager
can direct only so many people, a limit called the span of control [11][,][12] . Any coordinator agent
meets a form of this limit, because the team’s information and decisions all pass through one
channel of fixed bandwidth. Each call reads only what fits in the model’s context window and
writes one reply, and the world moves on while the reply is written. As the team grows, the
reports to read and the orders to write grow with it, while this bandwidth does not. Whether
the limit binds a coordinator of LLM agents in practice, and at what team size, has hardly been
tested. One study of three to nine agents found that the best organization depended on the task
and that collaboration helped less once single agents were strong [13], and how best to organize
hundreds or thousands of agents remains open [1][,][13] .


Natural collectives suggest another way to organize a large team. Nature has long demonstrated that collective intelligence can emerge from simple individuals without centralized
control. Bird flocks coordinate complex movements, honeybee swarms make collective decisions and ant colonies solve distributed optimization problems, with hundreds, tens of thousands or millions of members, respectively, and no one directing the whole [14][,][15] . Each member
acts on what it senses nearby, and through these local interactions the group keeps working
when members are lost, chooses new nest sites and divides labour [15][–][18] . When a honeybee
swarm that has split off from its parent colony needs a new nest, for example, scouts inspect
candidate sites themselves and dance more strongly for better ones, and the swarm commits
only once the number of scouts at one site reaches a threshold, a quorum [14][,][19] . Mechanisms
of this kind offer a team three advantages over a central coordinator, one against each of its
limits. The first is load: each member ‘reads’ only what is near it. The second is timing: no
member waits for an order. The third is robustness: no single member can stall the group.
These mechanisms evolved under the same three limits, in groups too large for any member
to monitor, that often lose members and in which no member had the cognitive capacity to act
as a coordinator.


Engineers have long borrowed such mechanisms for optimization algorithms and for robot
swarms, whose robots have little computation and short-range radios [20][,][21] . LLM agents differ:
one agent can, in principle, read every report that fits in its context window, so a team of LLM
agents can have the central coordinator that animal groups lack. Whether mechanisms that
evolved without a coordinator still help when one is available is a new question for collective

**NatureSwarm** 3



![](../images/source-p3-1.png)




















































|radio ra|nge|Col3|Col4|fire<br>front|Col6|
|---|---|---|---|---|---|
|~~low battery~~||~~r~~|~~bble~~|||
||relay|||||
|victims||||||
|se station|sensin|g rang|e|||
|<br>|<br>|<br>|<br>|||




|quorum|tested in|
|---|---|
|**Flock**<br>follow the three nearest<br>neighbours||
|**Flock**<br>follow the three nearest<br>neighbours||

























**Figure** **1:** **Test** **beds** **for** **organizing** **multi-agent** **systems** **of** **large** **language** **models** **(LLMs).** **a**, Three
natural collectives and the mechanisms that inspired our designs. Bottom, why a central coordinator
meets a limit as teams grow, and a schematic of the span-of-control law. **b**, The twelve designs. Four
are not from nature (grey tiles): the coordinator, a message board that every agent posts to and reads
with no organizer, agents that broadcast every message and agents that share nothing. Eight follow
natural collectives, those the Results use most first. Each tile shows whom an agent hears from and
who decides. **c**, The three test settings, each with its goal and score. NatureEnv holds 24 missions in
four families, and RescueEnv teams grow by districts of eight drones. In PandemicEnv, counties joined
by commuting face a new variant (red dot), with wastewater monitoring (drop) and hospitals (cross).
Below, **NatureSwarm**, which combines mechanisms of the designs from nature: the mechanisms it
adopts, with their natural sources (Supplementary Table 2) and the test beds that use each, chosen on
development worlds and fixed before testing; in NatureEnv, newer reports replace older ones at the
roost. While it runs, each agent keeps sensing, deciding and acting on what it currently knows, so
the organization adapts as conditions change; four feedbacks built into its mechanisms are shown as
examples. The Methods describe the settings and the designs.

**NatureSwarm** 4


intelligence research [22] . Existing benchmarks involve a few agents or workflows [2][,][8][,][23][,][24], vary
the organization of at most a few tens of agents [13][,][25][,][26] or, with a hundred agents or more, do
not compare a coordinator with decentralized designs in a shared world [1][,][27][,][28] .


Here we make this comparison in three test beds (Fig. 1), in which teams grow to 1,024
LLM agents, the central coordinator or its links fail and model calls take time. NatureEnv
poses 24 missions of collective decisions that animal groups face [29][–][31] ; in RescueEnv, after the
CREW-Wildfire benchmark [32], drones search a burning area for victims; and in PandemicEnv,
built on public data from the United States and published county-level models [33][,][34], county
health departments respond to a new variant and hospitals transfer patients during a surge.
Against the coordinator we test eight designs, each built on one mechanism of social insects,
bird flocks, fish schools, wolf packs, slime moulds or fireflies, chosen because each has been
described in detail and together they span the main ways in which animal groups coordinate
without a leader [15][,][16][,][35] . From these mechanisms we build **NatureSwarm**, an adaptive organization (Figs 1c and 2). Its mechanisms are set once for each task: on development worlds we
chose those that serve the task and fixed them before testing. In drone rescue, for example,
each drone keeps a record of the areas already searched, as traces of finished work guide ant
and termite colonies, and passes it only to its neighbours, as birds in a flock attend to a few
neighbours; in an epidemic, counties take up alerts by response thresholds, as workers of social insects take up tasks. The mechanisms are fixed, and the organization they produce is free
to change. While it runs, **NatureSwarm** follows no plan made in advance: each agent keeps
deciding from what it currently knows, so the organization adapts as conditions change, as
animal groups do without central control [15] . Its mechanisms feed back on these decisions: old
reports fade, thresholds follow a shared budget and, where a coordinator is available, agents
follow it only while it serves them promptly, much as honeybee foragers that wait too long to
unload switch tasks [36][,][37] . We ask when such mechanisms outperform a coordinator, whether a
law fitted on small teams locates the team size at which a coordinator falls behind, and whether
organizations that evolve under selection for their performance keep the coordinator [38][,][39] .



![](../images/source-p4-1.png)





These results tell when a team of LLM agents should have a coordinator: it depends on the
team’s size and model, on how reliable its links are and on how long its model calls take.

## **Results**


All three test beds use the same comparison. Every agent in a team runs the same LLM and
chooses among options that the simulator lists, so a design changes only what each agent
reads and who decides (Fig. 1b). NatureEnv scores each of its 24 missions, in four families
(nest-site choice, foraging, competition between colonies and migration), from 0 to 100 by
the group’s outcome, such as the quality of the chosen cavity. RescueEnv scores the share
of victims rescued in 60 time steps, and PandemicEnv the share of a new variant’s infections
averted with a fixed budget of alerts (Methods M1). We ran the experiments in which teams
grew with three smaller models, Gemini 2.5 Flash-Lite, Gemini 3.1 Flash-Lite and gpt-oss 20B,
and with a frontier model, Gemini 4 Argon (hereafter Argon); further models joined single
studies, 19 in all (Methods M3). Designs that we compare ran on the same worlds and random
seeds, and we give their differences in percentage points (points).


In **NatureSwarm**, each agent chooses only its own next action, from a record that its task’s

**NatureSwarm** 5



**a** **One moment in a district**


Eight drones search 16 areas as the fire advances.



![](../images/source-p5-1.png)









![](../images/source-p5-2.png)



















|1 2<br>2|3 4<br>6|Col3|Col4|
|---|---|---|---|
|5<br>6|7<br>8|||
|9<br>10<br>~~**1**~~<br>**3**|11<br>1<br>**5**|2<br>~~**7**~~||
|13<br>14|15<br>1<br>**4**<br>**8**|6||


drone 3, whose record is opened in b


its radio range: drones 1 and 5 are within it


areas already searched


a victim that drone 3 has seen itself


a trapped victim: drone 4 calls a second drone


a sighting by another drone, 11 time steps old













**d** NatureSwarm with a coordinator tracked the better design **e** NatureSwarm left the coordinator when contact was lost **f** Up to 1,024 drones



100


75


50


25


0



![](../images/source-p5-3.png)

100


0



Argon's coordinator
Gemini 2.5 Flash-Lite's:

NatureSwarm message board
response-threshold drones


90


75


60


30
10
3
1
0.3



100% 100%







50


25





![](../images/source-p5-4.png)

False
reports



Base
silent



Radio

loss



128 256 512 1,024
Team size (drones)



8 16 32 64 128
Team size (drones)



No
failure



Gemini 2.5 Flash-Lite: mean one seed
Gemini 3.1 Flash-Lite: mean

**g** PandemicEnv: one day, 256 counties around Dallas **h** NatureSwarm averted more of the variant and of all infections



All infections
60


30


0



![](../images/source-p5-5.png)

16 32 64 256 1,024
Counties



Variant


16 32 64 256 1,024
Counties



county; darker:
more variant infections


local alert


testing team


strongest
commuting link



100


50


0



NatureSwarm


message board


state
coordinator
detection program,
no model



Gemini 3.1 Flash-Lite

Gemini 2.5 Flash-Lite



![](../images/source-p5-6.png)

![](../images/source-p5-7.png)

![](../images/source-p5-8.png)

**Figure 2:** **NatureSwarm design and performance in RescueEnv and PandemicEnv.** **a**, One moment in
a district, drawn as a scene. **b**, The record that drone 3 carries, each part beside the natural mechanism
it comes from. **c**, Who decides, as a schematic. Fig. 5b shows a recorded call. **d**, Victims rescued by
team size, means of Gemini 2.5 Flash-Lite and Gemini 3.1 Flash-Lite on ten new seeds in two worlds.
The wide pale band is **NatureSwarm** with a coordinator; from 16 drones on, its drones decide for themselves from the first time step. The arrow gives its lead over the central coordinator with 128 drones.
**e**, **NatureSwarm** with a coordinator minus the coordinator in four 8-drone missions, and the share of
drones that switched (grey bars); without a failure or with false reports, drones switched mostly after searching out of the base’s radio range for six time steps, as nine idle drones cannot queue in a
team of eight. Pink bars and circles give the mean and the 12 seeds of Gemini 2.5 Flash-Lite, with the
mean printed above each bar, and short lines the mean of Gemini 3.1 Flash-Lite. **f**, Argon’s coordinator
against Gemini 2.5 Flash-Lite’s decentralized teams and message board from 128 to 1,024 drones: victims rescued and the API list price of an episode, means of two worlds (Supplementary Notes 8 and
14). **g**, One day of a recorded PandemicEnv episode in 256 counties around Dallas, with **NatureSwarm**
run by Gemini 3.1 Flash-Lite. Circles are counties, sized by population. **h**, Infections with the variant
(left) and all infections (right) averted against no action at a fixed budget of alert-days, for Gemini 3.1
Flash-Lite (solid) and Gemini 2.5 Flash-Lite (dashed); the message board ran with Gemini 3.1 Flash-Lite
up to 256 counties (Supplementary Note 14). The task scores the variant. Means over three seeds used
for nothing before (Supplementary Note 13).

**NatureSwarm** 6


mechanisms build (Fig. 1c and Methods M2). In RescueEnv, the record shows where drones
have searched, a trace of finished work that others read (stigmergy [40] ), and which victim sites
the drone has seen itself; it passes only between neighbours [41] and fades after 10 time steps [42] .
On development worlds, this setting won an evolution of organizations for large teams, described at the end of the Results. In NatureEnv, agents pool reports at a roost that all read, and
in PandemicEnv, counties call their commuting partners and raise alerts by response thresholds. The missions with a disruption ran an earlier RescueEnv setting that passed records
through the whole radio network; we call it, and the roost, network-wide sharing. Rerun with
the default setting, these missions changed by less than one point on average (Methods M2).


**Central coordinators lead small teams and fall behind as teams grow**


We first asked how a central coordinator fares where it should do best, in small teams with
reliable links. There it scored highest in NatureEnv with each of eight models, 9.8 points ahead
of the runner-up, the bee design, whose scouts rate only sites they have inspected and commit
at a quorum (Fig. 3a,c). **NatureSwarm**, which we built after these runs, did as well as the
coordinator on new seeds and with two further models, as did a message board that every
agent reads (Fig. 3b), and in RescueEnv’s teams of eight the coordinator and **NatureSwarm**
were level (Supplementary Note 11).


We then grew RescueEnv teams from 8 to 128 drones by adding districts of eight, each
with its own victims (Fig. 3d). Because each district’s work stays within it, a larger team has
more work of the same kind; the shared-area and coupled worlds below add work that crosses
districts. The central coordinator hears every drone through the connected base stations and,
every second time step, assigns all idle drones in one reply, choosing for each among the sites
and areas of every district. Its prompt therefore grew from 965 tokens with eight drones to
13,796 with 128. A response-threshold drone takes a task once the need that the base posts for
it passes the drone’s own threshold, as workers do in social insects, and it read 1,070 to 1,180
tokens at every size.


As teams grew, response-threshold drones and **NatureSwarm** held their rescues nearly
steady. The gap between the smaller models’ central coordinators and response-threshold
drones, in contrast, widened by 10.0 points with each doubling of team size, in all 18 combinations of model, world and seed. With 128 drones, coordinators rescued 41.3% of victims and
response-threshold drones 79.2% (Fig. 3e,f). **NatureSwarm** in its default setting rescued 81.6%
with the two Gemini models and 72.9% with gpt-oss 20B, whose coordinator rescued 15.0%,
and the decentralized teams reached half of the victims sooner (Supplementary Notes 3 and
14). The decline held on 14 new worlds and ten further seeds (Supplementary Note 11).


A coordinator kept its lead longer where a misplaced order cost less, and with a stronger
model. When teams of 8 to 64 drones shared one area, a drone sent to a distant site still found
victims there, and central coordinators fell behind only at 64 drones. With Argon, in turnbased time where the world pauses for answers, the coordinator led **NatureSwarm** run by the
same model by 4.3 points across 32 to 128 drones and stayed nearly level up to 1,024 drones.
There, Gemini 2.5 Flash-Lite’s decentralized teams came within 3.0 points of it at under a third
of the price per episode (Fig. 2f): organized well, a much smaller model nearly matched the
frontier model’s coordinator.


**The decline comes from deciding for the whole team**


Why does the coordinator fall behind? As a team grows, the coordinator must read more reports and, in one reply, assign every idle drone among the options of all districts. We separated
these two demands. Giving the coordinator only each drone’s own district options removed
47% of the decline, whereas letting it decide at every time step instead of every second one
removed 9% (Fig. 4a). Padding eight-drone prompts to the lengths of larger teams caused only

**NatureSwarm** 7


**a** Small teams: coordinator led **b** NatureSwarm matched the coordinator **c** The coordinator led with every model



![](../images/source-p7-1.png)

![](../images/source-p7-2.png)



Gemini 2.5 Flash-Lite


Gemini 3.1 Flash-Lite


Qwen3 8B


gpt-oss 20B


Gemma 3 12B


Mistral 7B


Llama 3.1 8B


OLMo 2 7B



50 60 70 80
Score, all 24 missions





![](../images/source-p7-3.png)







Central coordinator Other five designs

|Nest site<br>Foraging<br>Competition<br>Migration<br>All 24 missions|86.5|83.9 81.6|87.6 83.6|83.3|
|---|---|---|---|---|
|Nest site<br>Foraging<br>Competition<br>Migration<br>All 24 missions<br><br><br><br><br>|**77.2**|69.2<br>71.5|70.8<br>63.8|63.5|
|Nest site<br>Foraging<br>Competition<br>Migration<br>All 24 missions<br><br><br><br><br>|**58.0**|55.6<br>55.4|54.6<br>52.9|50.4|
|Nest site<br>Foraging<br>Competition<br>Migration<br>All 24 missions<br><br><br><br><br>|**77.7**|51.7<br>50.3|44.6<br>45.5|32.8|
|Nest site<br>Foraging<br>Competition<br>Migration<br>All 24 missions<br><br><br><br><br>|**74.9**|65.1<br>64.7|64.4<br>61.4|57.5|
||||Lyi|ng sco|
|50<br><br>Shared scale for a<br>|75<br>  and<br>|100<br>   b,|Trail bloc|ked ea|

**d** One task, larger teams: what one reply must cover **e** At 128 drones: 41% against 79% rescued



prompt tokens, coordinator's call

prompt tokens, one drone's call



**79%**

responsethreshold
drones


**41%**


coordinator



**1,180**


1
choice



80


60


40



![](../images/source-p7-4.png)

**1,179**


1 **128 drones**
choice 16 districts



**13,796**


128
orders



**3,533**


32
orders



![](../images/source-p7-5.png)

**1,070**


1 **32 drones**
choice 4 districts



**8 drones**
1 district



**965**


8
orders



![](../images/source-p7-6.png)

![](../images/source-p7-7.png)

8 16 32 64 128
Team size (drones)



**f** Each model: smaller models' coordinators fell behind as teams grew



Gemini 2.5 Flash-Lite

crossover with responsethreshold drones: 9.9 drones


8 16 32 64 128



100


75


50


25



gpt-oss 20B

behind at every size



![](../images/source-p7-8.png)

![](../images/source-p7-9.png)

0
8 16 32 64 128



Gemini 3.1 Flash-Lite

crossover with responsethreshold drones: 21.0 drones


8 16 32 64 128



![](../images/source-p7-10.png)

![](../images/source-p7-11.png)

Team size (drones)

Central coordinator Central coordinator episodes



Response-threshold drones



Gemini 4 Argon

ahead at every size


8 16 32 64 128


Coordinator, drones' options





![](../images/source-p7-12.png)

**Figure 3:** **Smaller models’ central coordinators fell behind as teams grew.** **a**, NatureEnv score (out of
100) of the six designs run in every mission (columns), by mission family (rows) and over all 24 missions. Boxes mark the highest score in each row. **b**, The same 24 missions for five designs, among them
**NatureSwarm** with network-wide sharing and a message board that all agents read. **NatureSwarm**
was built after the runs of **a**, so these designs ran on new seeds and with two new models. Bottom
rows, two disrupted missions. **c**, Score over all missions by model, with the coordinator filled. **d**, One
task with 8, 32 and 128 drones. Page heights show the prompt tokens of one coordinator call and of
one response-threshold drone’s call. **e**, Victims rescued by team size. **f**, Victims rescued by team size
for each model, with the coordinator’s episodes as dots. The dashed line is the matched control: the
coordinator chooses for each drone among that drone’s district options, at the drones’ pace. Numbers
at the bottom give the coordinator minus response-threshold drones with 128 drones. Grey squares, coordinators for each district (with eight drones, one district: the coordinator itself; not run with gpt-oss
20B); light violet triangles, the two-level coordinator; dark red diamonds, **NatureSwarm** in its default
setting, run by the same model (by Argon with 32 to 128 drones). In Argon’s panel, the dotted line
shows the smaller models’ decentralized teams; Argon’s coordinator ran with 8, 32, 64 and 128 drones.
Panels **d** and **e** show means of the three smaller models. Supplementary Figs 8 to 11 give more detail.

**NatureSwarm** 8


a sixth to a fifth of the loss per doubling (Fig. 4b). We also matched the coordinator to the
drones’ prompt-token budget, calling it for batches of up to eight drones, or to their number
of calls, with one call per idle drone. Neither stopped the decline, because every call still read
every report and the orders already given in that time step (Fig. 4d).


A message board separates reading every report from assigning every drone. As in the
shared message pools of LLM multi-agent systems [8], each drone posts a short message on
what it is doing and what it sees, reads every post and decides only for itself. From 8 to 128
drones the board’s rescues fell by 2.6 points per doubling, against 8.4 for the central coordinator
and 0.6 for **NatureSwarm**, and with 128 drones it rescued 68.1% of victims against 81.6% for
**NatureSwarm** (Supplementary Note 14). When we examined the runs afterwards, drones on
the board had chased sites that others posted, 28% of them in other districts, and by the end
had searched 76% of the area, against 92% under **NatureSwarm** . With 1,024 drones each call
read 47,618 tokens of posts, and the board rescued 70.8% against 81.4% at 19 times the price
of an episode (Fig. 2f). Run by Argon with 32 to 128 drones, the board rescued 11.3 points
fewer victims than Argon’s **NatureSwarm** and 15.6 fewer than its central coordinator, and its
drones searched 85% of the area by the end, against 93% and 97% (Supplementary Note 14).
Reading every post did not give the drones what the record of **NatureSwarm** gives them, a
map of where others have already searched.


The coordinator’s own errors show where the cost lies: in keeping track of the whole team’s
assignments. In a replayed 32-drone episode, a central coordinator sent seven more drones to
a site with one trapped victim and four drones already there or on their way, although its reply
repeated both facts (Fig. 5a). For Gemini 3.1 Flash-Lite’s coordinator, such duplicate orders,
which send drones to a site that already has enough, rose from 12% of site orders with eight
drones to 51% with 128. A greedy planner without a language model, which tracks assignments exactly, removed the decline (Fig. 4c), but like the coordinator it needs every report in
one place and lost 32.2 points under radio loss. Decentralized drones erred differently: they
acted on ageing records (Fig. 5b).


**A law fitted on small teams predicts the decline**


Because a central coordinator’s prompt and reply grow with the team while each drone’s stay
the same, its results in small teams should predict the team size at which it falls behind. We
judge the law by its predictions for team sizes and models it was not fitted on; we formulated
it after most experiments had been run. The fraction of victims that the coordinator rescues, _S_,
falls linearly in the logarithm of team size _N_ (Methods M5),

_S_ ( _N_ ) = _S_ 8 _−_ _β_ log2( _N_ /8), _N_ _[∗]_ = 8 _·_ 2 [(] _[S]_ [8] _[−][T]_ [)][/] _[β]_, (1)


where _S_ 8 is the eight-drone coordinator score, _β_ is the loss per doubling, _T_ is the same model’s
response-threshold score and _N_ _[∗]_ is the span of control, the team size at which the central
coordinator falls behind them.


Fitted on each model’s runs with 8 to 32 drones, the law predicted the central coordinators’
rescues with 64 and 128 drones within 3.2 points on average for six of seven models (Fig. 4e,f).
The seventh, gpt-oss 20B, fell behind faster than predicted. Against response-threshold drones
run by the same model, the law placed the span of control at 9.4 drones for Gemini 2.5 FlashLite and 19.9 for Gemini 3.1 Flash-Lite. These lie close to the observed crossings at about 10
and 21 drones. For gpt-oss 20B, whose coordinator trailed at every size, the law placed the
span below eight (Fig. 3f). The coordinators of Argon and Gemini 3.6 Flash led their own
response-threshold drones up to 128 drones.


Coordinators whose share of wasted orders, those that send a drone into another district,
rose more steeply with team size also lost rescues faster. Across seven models, the two correlate at 0.83 (Fig. 4g). Setting each model’s loss per doubling from this rise, measured with

**NatureSwarm** 9



90


70


50


30



![](../images/source-p9-1.png)

![](../images/source-p9-2.png)







![](../images/source-p9-3.png)





![](../images/source-p9-4.png)

















step



−36.6
points





step





90


70


50


30





8 16 32 64 128
Team size (drones)



all districts'

options



own district's

options



1k 2k 4k 8k 16k
Prompt tokens per call of the coordinator



**c** A planner tool held rescues level **d** More calls did not close the gap



![](../images/source-p9-5.png)

0

as drones' drones' Response- NatureSwarm



90


70


50


30



Greedy planner (no model)
Coordinator with planner tool
Response-threshold drones


Coordinator with state table


Central coordinator







75


50


25















drones





drones'

token
budget



drones'
number

of calls



Response
threshold



![](../images/source-p9-6.png)

![](../images/source-p9-7.png)

8 16 32 64 128
Team size (drones)



as
usual



coordinator



**e** Each doubling cost the coordinator a fixed share **f** Predictions for larger teams **g** Misplaced orders set the pace



80


60


40


20



![](../images/source-p9-8.png)



100


50


0



![](../images/source-p9-9.png)



15


10


5


0



![](../images/source-p9-10.png)

0 10 20
Rise in orders into another
district per doubling (points)





0 50 100
Predicted (%)



8 16 32 64 128 256 512 1,024
Team size (drones)


**Figure 4:** **Deciding for the whole team drove the decline,** **and a law estimated its pace.** **a** - **d**, Means
of the three smaller models. **a**, Left, central coordinators given all districts’ options or only their own
district’s, deciding every second time step as usual, in new worlds. Right, loss per doubling of team
size against response-threshold drones for both option sets, deciding every second or every time step.
Error bars, 95% confidence intervals. **b**, Victims rescued against the coordinator’s prompt length, for
real teams and for padded 8-drone teams. **c**, A coordinator reading a compact state table or using a
greedy planner as a tool, and the planner alone. The arrow gives the planner tool minus the state table
with 128 drones. **d**, 128 drones on new seeds, with the coordinator as usual or given the drones’ token
budget or number of calls. Numbers in bars are calls per episode. **e**, Each model’s coordinator by team
size. Lines show the law fitted on 8 to 32 drones, dashed where it predicts. The band shows responsethreshold drones of the three smaller models, and rings mark runs made after the law was written. **f**,
Predicted against observed rescues for the 17 larger teams, none of them fitted; the dashed line marks
predicted equal to observed. Open diamonds are four new models, predicted from 8 to 32 drones before
their larger teams ran, with the loss per doubling set by their misplaced orders. **g**, Each model’s loss
per doubling against the rise per doubling in its orders into another district, with the line fitted to the
seven models (correlation 0.83). Open circles are two models run with 8 to 32 drones only; the one on
the right, gpt-oss 120B, lost less than its rise in such orders implies.

**NatureSwarm** 10


8 to 32 drones, predicted all seven models within 3.2 points on average, gpt-oss 20B included
(Supplementary Note 4).


Predictions that we wrote down before their data existed had a mixed record (Supplementary Note 4). The projection that Argon’s central coordinator would fall behind by 1,024 drones
failed, and the prediction that it would trail in real time held (Fig. 6d). Four models had never
run as coordinators in RescueEnv when we wrote the law. For each, we ran teams of 8 to 32
drones, measured how fast its share of orders into other districts rose, and turned that rise
into a loss per doubling with the rescues that the other models lost per point of such orders
(Methods M5). Only then did we run its larger teams. These predictions erred by 5.01 points
on average, just above the 5-point bar we had set.


The law also says how a central design could keep up: by keeping every span small. Coordinators for each district, which keep every span at eight drones, matched response-threshold
drones with 128 drones where the work split into districts known in advance, but fell behind
**NatureSwarm** where the work of one district spilled into another. A two-level coordinator, in
which group coordinators report to a top coordinator, rescued fewer victims than responsethreshold drones with every smaller model from 16 drones on (Fig. 3f and Supplementary
Note 10).


**NatureSwarm holds up under failures and delays**


Because every report and order passes through the central coordinator, one failure or one misleading report can affect the whole team. We ran five missions with one disruption each: in
RescueEnv, radios reached a quarter of their usual range, the base fell silent mid-episode or
faulty drones reported victims that did not exist. In NatureEnv, two scripted lying scouts
praised the poorest nest cavity every round, or the shortest trail was blocked early. Averaged
over four models, **NatureSwarm** with network-wide sharing outperformed the coordinator in
all five missions (Fig. 6a). Under radio loss it rescued 24.1 points more victims, a lead that
held on 14 new world instances. In its default setting, rerun by two models on new seeds,
**NatureSwarm** led by 12.2 points under radio loss and 16.7 points under a silent base (Fig. 6a).


Lying scouts misled the smaller models’ central coordinators, which chose the praised cavity in 94% of episodes (Fig. 6b). The bee design, whose scouts rate only sites they have inspected, never chose it, nor did Argon’s coordinator. **NatureSwarm** with network-wide sharing chose it in a third of episodes, because sharing through the whole network passes the liars’
repeated praise to every drone in contact. Rating only what one has seen, as bee scouts do,
guards against such reports better than sharing more.


Losing the rescue base or radio range hurt the central coordinators most. Under a silent
base, smaller models’ coordinators lost 17.8 points, whereas no other design dropped more
than 4.4 points (Fig. 6b, and over time in e), and Argon’s coordinator was affected too (Supplementary Note 7). A message board relayed by the drones’ radios kept working when the base
fell silent, so it lost little, but it trailed **NatureSwarm** by 4.2 to 10.1 points in the four 8-drone
missions with and without a disruption (Supplementary Note 14).


We compared **NatureSwarm** with three strong central designs in 64-drone worlds where no
district stands alone, one shared area and a coupled world in which drones must cross districts
for some victims: a central coordinator that keeps or changes a greedy planner’s assignments,
a two-level coordinator and a coordinator that decides for each drone’s own district at every
time step. When the base fell silent or radio range was cut, **NatureSwarm** rescued more than
each of them, by 9.9 to 46.9 points in all 12 tests, while with reliable links the planner-assisted
coordinator rescued slightly more.


Decentralized designs also gain in real time, where the fire keeps spreading while a model
writes its reply. Each call then takes simulated time set by its length and the model’s speed. A

**NatureSwarm** 11



**a** Central coordinator: one reply orders every idle drone



Central coordinator: one reply orders every idle drone **b** NatureSwarm drone: one reply, its own choice


32 drones, time step 18; orders of this reply on the map 32 drones, time step 37; choices of this step on the map



32 drones, time step 37; choices of this step on the map





In: 3,433 tokens, reports of
32 drones and 4 sites


Out: 13 orders, one per idle drone


This reply's orders



In: 1,383 tokens, its own record
and what neighbours relayed


Out: one choice, for itself


What drone 29 knew about S



drone 29

sets off



12 to sites that already
had enough drones



1 to a site that
needed drones







drone 17 sees

4 waiting



its record of S: 14 steps old



At S: 1 trapped victim, who needs 2 drones



time step last victim



last victim



rescued



4 already
on the way



7 more sent
by this reply



Victims rescued, whole episode



Victims rescued, whole episode



**96%**



**79%**


|×2<br>A2|B2<br>×2|
|---|---|
|A1|B1<br>**S**|


|A2|S<br>B2<br>29|
|---|---|
|A1|B1<br>**×2**|



![](../images/source-p11-1.png)



![](../images/source-p11-2.png)







It read the right numbers and wrote orders that ignored them. It chose consistently with a record that was out of date.


drone base site found not found yet helpful order or choice to a covered or empty site already on the way radio link **×2** orders to one site fire



**c** Evolution: genomes by generation

Central coordinator Other decentralized designs Winner of each population

NatureSwarm with network-wide sharing neighbour sharing



8 drones
2.5 Flash-Lite

population 2 population 1



population 2



8 drones, base fails
2.5 Flash-Lite



population 2



population 1



population 2



64 drones 64 drones
2.5 Flash-Lite 3.1 Flash-Lite

population 2 one population



64 drones
3.1 Flash-Lite

one population population 1



**d** Neighbour sharing beat the coordinator

64 drones, Gemini 2.5 Flash-Lite, five new seeds


network-wide sharing neighbour sharing 95% CI


population 1 in c


60 70 80 90 100
Victims rescued (%)


Prompt tokens per drone call



![](../images/source-p11-3.png)

100


50


0
0 1 2 3 4

50→0%



50→20%



![](../images/source-p11-4.png)

![](../images/source-p11-5.png)

![](../images/source-p11-6.png)

0 1 2 3 4 0 1 2 3 4 0 1 2 3 4 0 1 2 3 4 0 1 2 3 4 0 1 2 3 4



50→0%



50→0%



50→10%



50→10%



50→0%



Generation



![](../images/source-p11-7.png)

**Figure 5:** **Central coordinators duplicated orders and were dropped by evolution with smaller mod-**
**els.** **a**, **b**, One call in each of two 32-drone episodes run by Gemini 2.5 Flash-Lite (simple world, seed 2):
the coordinator at time step 18 ( **a** ) and drone 29 of **NatureSwarm**, run without fading, at time step 37
( **b** ). Maps show this reply’s orders or this step’s choices, and S is the site in the excerpts. Excerpts are
verbatim and shortened at [...]. Orange marks decisive lines and grey notes were added. ‘Tick’ in the
prompts means a time step. **c**, Evolution: genomes in each population of ten by generation. Triangles
mark each population’s winner, and violet numbers give the share of coordinator genomes in the first
and last generations. **d**, Victims rescued with 64 drones on new seeds by **NatureSwarm** without fading
and by the winner of the first 64-drone population of Gemini 2.5 Flash-Lite in **c**, the same design with
fading reports, each with network-wide sharing (open) or neighbour sharing (filled; for the winner, the
default setting). The dashed line is the coordinator, horizontal lines are 95% confidence intervals and
differences are paired by seed. Below, prompt tokens per drone call.

**NatureSwarm** 12


**a** Under each disruption, NatureSwarm led



![](../images/source-p12-1.png)



![](../images/source-p12-2.png)



![](../images/source-p12-3.png)



![](../images/source-p12-4.png)





![](../images/source-p12-5.png)













**b** Score change under each disruption **c** Waiting cost the coordinators



Lying
scouts



Base
silent



Chose the liars' Base Radio False Slow,
cavity (%) silent loss reports lossy links



Radio

loss



False
reports



Central designs

|Central coordinator −43<br>Argon's coordinator 0<br>Two-level coordinator|−43|94<br>0|−18|−15|−7|−8|Col8|
|---|---|---|---|---|---|---|---|
|Central coordinator<br>−43<br>Argon's coordinator<br>0<br>Two-level coordinator|0|0|−13|−14|−3|−28‡|−28‡|
|Central coordinator<br>−43<br>Argon's coordinator<br>0<br>Two-level coordinator|0|0||||−18|−18|



NatureSwarm

NatureSwarm, network-wide sharing −19† 33 +4 +4 0 −2

Decentralized designs and references

|−1§|−3§|−4§|−6|
|---|---|---|---|
|−4|−4|−5|−1|
|0|−2|−8|0|


|+2|−2|−6|+1|
|---|---|---|---|
|−1|−7|−2|+4|
|+1|0|−3|−1|
|+2<br>|−2<br>|−4<br>||
|0|−5|−2||
|0|+2|−2||
|+4|+6|+1||
|−4|0|−2||



Coordinator's rank of 15 (1, best) 15 14 2


−40 −30 −20 −10 0 +10
Change from the same design without the disruption (points)



0


−10


−20


−30



![](../images/source-p12-6.png)

1 2 5 10 20 50 100
Time steps spent waiting for orders (%, log scale)



**d** Real time: Argon's coordinator trailed decentralized designs **e** A silent base stalled the coordinator



100


75


50


25


0



![](../images/source-p12-7.png)

0 15 30 45 60
Time steps





NatureSwarm,
network-wide sharing
Response-threshold
drones
Bee

Central coordinator



100


80


60


40


20



Argon's coordinator


16 32 64 128 256
Team size (drones)



63.5% predicted


26.4% observed



Argon's two-level coordinator


16 32 64 128 256
Team size (drones)





![](../images/source-p12-8.png)

Gemini 2.5 Flash-Lite's:

Argon's:



![](../images/source-p12-9.png)

NatureSwarm response-threshold drones


two-level coordinator (right) the law's prediction



**Figure 6:** **NatureSwarm held up under disruptions and when calls took time.** **a**, Five missions with
one disruption each, and the score of **NatureSwarm** with network-wide sharing without fading minus
the central coordinator. Filled circles and numbers are means over 12 model-seed combinations (open
circles). Open diamonds, **NatureSwarm** in its default setting, run by two Gemini models on eight new
seeds. **b**, Score change under each disruption. Bars, the share of episodes that chose the lying scouts’
cavity; bottom row, the coordinator’s rank among the 15 designs run in these missions. Responsethreshold drones: the corrected design (Methods M2), Gemini 2.5 Flash-Lite, six seeds (Supplementary
Note 7). Marked values come from the new seeds of Fig. 3b (†), the four drone worlds of **c** (‡) or the
message board on the eight seeds of the open diamonds in **a** (§; Supplementary Note 14); under slow,
lossy links the board is the one at the base station (Methods); grey cells were not run, and blank cells
do not apply. **c**, Score change under slow, lossy links against the time spent waiting for orders (star
and open circle: four further drone worlds); the seven decentralized designs waited 1 to 2% of time
steps and changed by _−_ 6 to +4 points. **d**, Victims rescued in simulated real time by Argon’s coordinator
(left) and a two-level coordinator, whose group coordinators, each over about ten drones, report to a
top coordinator (right). Bands, the law’s 95% prediction interval; ring, the one result outside it. Open
markers (left), Argon’s **NatureSwarm** and coordinator on other worlds with at most four calls in flight
per team. **e**, Victims rescued by time step when the base was silent (shaded); dotted line, the coordinator
with a working base; arrow, its loss during the silence (two models, 20 episodes). Error bars in **a**, **c** and
**d** and the bands in **e** are 95% confidence intervals.

**NatureSwarm** 13


central coordinator starts its next call only when the last one has returned, whereas decentralized drones call their models side by side. In such worlds with 8 to 64 drones and slow, lossy
links, drones under smaller models’ coordinators spent more than a third of their time waiting. Decentralized drones spent almost none, and **NatureSwarm** with network-wide sharing
rescued 9.3 points more (Fig. 6c).


Argon’s central coordinator lost its turn-based lead once the world kept moving during
calls. **NatureSwarm** run by Argon rescued nearly every victim with 32 and 64 drones, 18.9
points more than Argon’s coordinator over 20 world instances (Fig. 6d). With at most four
calls in flight per team, Argon’s **NatureSwarm** still rescued 11.8 points more than Argon’s
coordinator on other worlds (Fig. 6d). In one shared area whose victims grew with the team,
Argon’s coordinator fell from 72% of victims rescued with 16 drones to 21% with 64, as its
drones spent more of their time waiting for orders. Drones that share nothing, each finding
victims near itself, still rescued about 90% (Supplementary Note 9).


Can a team keep a coordinator where it helps and leave it where it fails? In **NatureSwarm**
with a coordinator, the drones follow the coordinator and decide for themselves once nine idle
drones await orders, half of a reply’s orders cannot be used or the base falls silent (Fig. 2c).
In teams of eight run by two models on new seeds, this switch rescued 16.8 points more than
the central coordinator when the base fell silent or radios lost range and did as well without a
failure, and as teams grew it chose the better of the two designs (Fig. 2d,e).


**Counties outperform state coordinators in an epidemic**


PandemicEnv asks whether the same mechanisms help in a different kind of task, built on
real data, in which agents spend a shared budget. A new variant spreads along commuting
links, and an alert cuts the onward spread of the cases a county has found (Methods M1).
Under **NatureSwarm**, a county whose testing teams find the variant calls its two strongest
commuting partners, their pooled evidence raises the alert, and each county’s model decides
where its teams test. Counties without a finding raise general alerts by response thresholds: a
county raises one once its own count of reported cases passes a threshold that rises while alerts
outrun the shared budget and falls while the budget goes unspent. An automated search over
104 combinations of these mechanisms on the development region chose the same general
alerts (Supplementary Note 13).


Run by two smaller models with 16 to 1,024 counties, **NatureSwarm** averted 43.8 points
more of the variant’s infections and 17.4 points more of all infections than state coordinators
run by the same models (Fig. 2g,h). It averted 11.9 points more of the variant than a detection
program without a language model or general alerts, and with 1,024 counties it came within
3 points of an oracle that sees where the variant is. Given the same general alerts, state coordinators still averted 39.3 points less of the variant than **NatureSwarm**, because they spent
most of the budget in the first month on counties without the variant. **NatureSwarm** ’s lead
held on three more seeds (Supplementary Note 13). A message board on which each county
read the report and message of every county that decided the day before averted 15.5% of the
variant’s infections with 256 counties, against 87.6% for **NatureSwarm**, and with 1,024 counties Gemini 2.5 Flash-Lite’s board averted 39.9% against 93.6% at 18 times the price (Fig. 2h).
On the same seeds, an earlier version without general alerts averted 4.5 points less of the variant and 20.1 points less of all infections (Supplementary Note 13). In a second task, patient
transfers between hospitals during a surge, smaller models’ transfer centres also fell behind
**NatureSwarm** hospitals as networks grew (Supplementary Note 15).


**Evolution drops smaller models’ central coordinators**


If these mechanisms help in large teams and base failures, selection for rescues alone should
favour them. We encoded 161 organizations as genomes listing who decides, what drones

**NatureSwarm** 14


share and which design parts are switched on, and evolved seven populations of ten for five
generations with 8 drones, 64 drones or a silent base, each starting with as many central coordinator organizations as decentralized ones (Methods M4).


Every population run by Gemini 2.5 Flash-Lite or Gemini 3.1 Flash-Lite ended with a decentralized winner. Central coordinator designs dwindled far more than drift alone would
produce, and six of seven winners used **NatureSwarm** mechanisms (Fig. 5c and Supplementary Note 12). Winners beat the coordinator by 17.4 points at 64 drones, and random search
with the same budget found decentralized designs about as good. At 16 drones, with the same
genomes, Argon populations kept the coordinator whereas Gemini 2.5 Flash-Lite dropped it.
In the evolution’s standard world, where the radio reaches only drones within range, the coordinator did no better with eight drones, rescuing 80.6% of victims on held-out seeds against
87.8% for **NatureSwarm** (Supplementary Note 12). We then put every central design of this
study into the genome, coordinators for each district and the planner-assisted coordinator included. Six more populations run by Gemini 2.5 Flash-Lite again ended with winners whose
drones decide for themselves, two of them after leaving a coordinator when the base fell silent,
and central designs made up at most two in ten of each final population (Supplementary
Note 12).


One 64-drone population’s winner is the setting of **NatureSwarm** used in the large teams
above, and in it the map of searched areas and sharing between neighbours mattered most:
switching to network-wide sharing cost 16.3 points (Fig. 5d). Run as a fixed program, the
same design rescued 13.4 points fewer victims. A program assigns well from complete records
in one place, as the greedy planner did, but a drone’s own record is partial and ageing, and
there the model’s judgement paid off.

## **Discussion**


A central coordinator reading every report served small LLM teams well when links were
reliable, as in NatureEnv’s groups of eight to ten agents. For smaller models, natural collective
mechanisms performed better as teams grew, calls took time or the base and radios failed, in
RescueEnv’s drone teams and in PandemicEnv, where counties that called their commuting
partners and raised alerts by response thresholds averted more of a new variant than state
coordinators from 16 to 1,024 counties. In each of these situations, the coordinator can no
longer direct every agent in time. Animal collectives evolved these mechanisms under that
same constraint, in groups no single member could direct. Our control experiments show
that a smaller model must assign every drone across all districts in one reply, losing track of
what that reply already assigned. This bottleneck reflects a span of control in the sense of
management theory [11] . A law fitted on small teams captured how fast coordinators fell behind
for six of seven models, matching their rising share of cross-district orders. Beyond drones,
coordinators answering every case of a text task in one reply also lost accuracy as cases grew
(Supplementary Note 15). A more capable model moves this limit, as individual capability
changed which organization worked best in small teams [13], while the cost of waiting for calls
and the risk of a single point of failure remain. Prior studies catalogued LLM multi-agent
failures from traces [43], and our control experiments show which failure costs most as a team
grows, while the law states how fast.


Across our test beds, the organization that worked best changed with what members could
know and pass on. A central coordinator did best while it could hear every member and answer in time. Mechanisms of leaderless groups did better when signals reached only nearby
members, when the source of knowledge fell silent, when reports were false and when the
world changed while decisions were being made. When organizations evolved, populations
run by smaller models dropped the coordinator, whereas populations of 16 drones run by the

**NatureSwarm** 15


frontier model kept it. This suggests a hypothesis for animal societies in which one individual can monitor and influence the others. Leadership by one experienced individual should
prevail while it can keep track of the group and respond in time, as in families of African elephants led by old matriarchs [44] and in killer-whale groups led by post-reproductive females,
who lead most when salmon are scarce [45] . Local interactions should matter more in groups too
large for any member to monitor, in groups whose signals carry only between neighbours, in
groups that often lose their knowledgeable members, and where information can be wrong, as
for honeybee scouts, which recruit only to sites they have inspected themselves [14] . This agrees
with a model in which decisions by one dominant animal cost a group less than shared decisions only in small groups whose leader is much better informed than the rest [46], and with
groups on the move that a few informed members guide without being recognized as leaders [17] . Testing these predictions would need measures of what each member can perceive and
pass on, recorded alongside how the group is organized.


Most LLM multi-agent systems fix their organization in advance, from manager-led frameworks [8][–][10] to shared conversations, debate and automated searches over agent graphs [23][,][47][–][50] .
Evidence on larger teams points both ways. Hierarchical organizations often outperformed flat
ones [25][,][51], and managers drawn from human organization theory led up to 50 heterogeneous
embodied agents better than decentralized and hybrid methods [52] . Yet majority-following
agents lost coordination beyond a size that rises with model ability [53], and about a thousand
coding agents worked without a coordinator [54] . Holding the task fixed as teams grow, links
fail and calls take time, our comparisons show that the best organization depends on team size
and on whether the world waits for orders. Sharing everything without a coordinator is no
remedy: on a message board that every agent read, smaller models’ agents left their own work
to chase what others posted, a frontier model’s agents searched less of the area, and the board
fell further behind **NatureSwarm** as teams grew. **NatureSwarm** adapts at two scales: for each
task it adopts the mechanisms that serve it, and while it runs its agents keep deciding from
what they currently know, following a manager-style coordinator only while it serves them
promptly.


These results suggest a guide for organizing a team of LLM agents. First measure the
central coordinator with the intended model and task in teams of 8, 16 and 32 agents and fit
the span-of-control law. Below the span it gives, with reliable links and a world that waits for
replies, a coordinator is the simplest good choice (Figs 3 and 4e). Above it, a team whose work
divides into groups known in advance can give each group smaller than the span its own
coordinator. Otherwise, agents should choose their own tasks from local reports, or, where
links are reliable, the coordinator’s choices can be restricted to each agent’s own options or
handed to a planner tool (Fig. 4a,c). Where links can fail or replies come late, agents should be
able to leave the coordinator on signals they observe themselves, such as idle agents queuing
for orders, even with a frontier model (Figs 2c–e and 6). Two lessons from nature apply as well:
agents that may receive false reports should act on first-hand evidence and keep sharing local
(Fig. 6b), and agents that spend a shared budget should each act on their own load against a
threshold set by what is left of the budget (Fig. 2h).


Our test beds are simulations in which each agent’s model chooses among options that the
simulator lists, which let us vary team size, failures and call time on a fixed task. Each design has one prompt, run at one temperature without retries, and other wordings might shift
where a central coordinator falls behind. The scaling results rest on three smaller models and
one frontier model from two developers, the comparison with the strongest central designs on
two smaller models with 64 drones, and the evolution on seven populations of ten over five
generations. None of these central designs falls back to local decisions when its links fail, and
**NatureSwarm** has one implementation in each test bed. The span-of-control law describes
teams that grow by districts and has no floor or ceiling. Its link to misplaced orders was found

**NatureSwarm** 16


after the runs it describes, and other functional forms could fit them (Supplementary Note 4).
PandemicEnv and the hospital task draw on public data and published models, but their decisions are simulated; a system that sets alerts or transfers patients would need human oversight
and validation against real outcomes. Open questions include how such a team behaves when
frontier models direct robots or coding agents in real time, whether **NatureSwarm** can choose
its mechanisms while a task runs, as colonies shift workers between tasks when demands
change, and how teams that mix models of different capability should be organized.


How LLM multi-agent systems are organized shapes their success: with 128 drones, the
same smaller models nearly doubled their rescues when each drone chose its own task. A
central coordinator’s span of control, measured with the intended model and task, tells where
central control pays. Beyond that limit, and wherever links can fail or calls take time, the mechanisms that let animal collectives work without a leader keep large teams of agents working.
As LLM multi-agent systems grow to thousands of agents in science and coding [6][,][54] and come
to steer robot swarms [21], how they are organized can decide whether they work.

## **Methods**


**M1.** **Environments and tasks**


We built three test beds to compare coordinated and self-directed designs on identical tasks.
In each test bed, the task and score stay the same whether a central coordinator gives orders
or agents decide for themselves. Differences in score therefore reflect the design. Designs also
differ in how often agents call the model and how much they read. Control experiments in the
Results match the coordinator to the drones’ options, pace, prompt-token budget or number
of calls.


**NatureEnv.** NatureEnv is a two-dimensional habitat where language-model agents face
collective decisions from animal behaviour, allowing natural mechanisms to compete against
a central coordinator on their native problems. Its 24 missions span four families of six: nestsite selection, foraging, competition and migration. In nest-site selection, ten scouts have eight
rounds to agree on the best cavity. In foraging, eight foragers gather food, while trail missions
follow double-bridge experiments with ants [30][,][55] . Competition pits two colonies on shared
patches, and migration sends ten birds past hawks towards a goal. Each mission runs competing designs on the same world and seed. Mission scores range from 0 to 100 so that results
can be averaged across missions and designs. Each family metric is multiplied by 100 and
measures relative cavity quality, relative food collected, colony food share or arriving fraction.
Eight harder missions, two per family, were added as a planned held-out test. Under the coordinator, one agent directs every member from all reports. Under the other designs, each
member decides from what its design lets it hear.


**RescueEnv.** RescueEnv is a drone search-and-rescue task based on the CREW-Wildfire
benchmark [32], built to measure central coordinator decision load, reply delays and base or link
failures. Eight drones search a 35 by 35 grid around a base station. The grid is divided into
16 search areas. Open-ground victims require one drone, whereas trapped victims require two
drones at once. A spreading fire kills victims it reaches, so late or mismatched decisions cost
rescues. Radios reach 12 cells and relay through other drones, so a drone cut off from the base
receives no coordinator orders. The score is the fraction of all victims rescued by time step 60.
We report differences in percentage points (points) of victims rescued, and in score points on
NatureEnv’s 0 to 100 scale.


**Missions with a disruption.** Three RescueEnv missions and two NatureEnv missions each
introduce one failure. In RescueEnv’s false-reports mission, two faulty drones report victims
at six empty sites. In the radio-loss mission, radios reach 3 cells instead of 12. In the silent-base

**NatureSwarm** 17


mission, the base station relays, stores and posts nothing from time step 15 to time step 44. In
NatureEnv’s lying-scouts mission, two scripted scouts praise the poorest cavity in every round.
In the early-trail-block mission, the shortest route is blocked a quarter of the way through the
episode.


**Growing** **teams.** To grow a team, we placed _N_ drones across _N_ /8 independent districts.
Team sizes ranged from 8 to 128 drones. The frontier-model study reached 1,024 drones. Connected base stations let a central coordinator hear and order every drone. Each district uses
either a simple world or a complex wildfire world, both starting with 18 victims per district.
A quarter of victims are trapped in the simple world, whereas half are trapped in the complex
world and six more appear at time step 25. To test cross-district work, a coupled world required drones to cross districts for some victims. We also grew teams of 8 to 64 drones in one
area by multiplying victim sites by _N_ /8.


**Turn-based** **and** **real** **time.** We ran episodes in turn-based time, where the world stops
while agents decide, or in real time. In real time, each language-model call takes simulated
time equal to a fixed overhead plus prompt tokens divided by reading rate and reply tokens
divided by writing rate. We fitted those three constants for each model to the latency of our
own calls. Each time step lasts 10 s, and an agent waiting for its decision or orders does no
work. A central coordinator starts a call only after its previous call has returned, whereas drone
calls run in parallel. Because parallel calls could favour decentralized teams, some checks
capped each team at four calls at a time. With slow, lossy links, radio messages move one hop
per time step. Each drone or base handles at most four messages per time step. In addition,
one reception in ten is lost. The real-time worlds keep one area with one base and 18 victims
at every team size, whereas turn-based teams grow by districts, each with its own victims.


**PandemicEnv.** PandemicEnv models US counties during a COVID-19 wave at one day
per time step, contrasting state and county public-health decisions. County transmission follows Pei, Kandula and Shaman [34], extending an undocumented-infection model [33], with census commuting flows, delayed case reports and wastewater signals. A new variant introduced
mid-episode is 1.8 times as transmissible as the resident strain [56] . We linked testing to higher
detection, lower transmission from detected cases and wastewater levels. In the 90-day outbreak testing task from 15 May 2021, counties or a state coordinator allocate mobile testing
teams and alerts, scored by variant infections at a fixed alert-day budget. The state coordinator and every county are told the same goal, as few infections with the new variant in the
region by day 90 as possible. The study ran 16 to 1,024 counties around Dallas on three seeds.
It tested Gemini 2.5 Flash-Lite and Gemini 3.1 Flash-Lite. It compared **NatureSwarm**, the state
coordinator, a non-LLM detector, a Greek-border-style central allocator [57] and an oracle seeing
true infections. Under **NatureSwarm**, a county finding the variant alerts its two strongest commuting partners before each county places its testing teams. A county without a finding raises
a 14-day general alert when its reported cases of the last 7 days reach its own threshold, drawn
once around a level that every county reads from the shared budget: the level falls while fewer
counties are under general alerts than the spare budget can keep and rises while more are, and
half of the budget’s share for the days left is kept for the variant. The design was fixed on
Houston counties and then run around Dallas on seeds used for nothing before (Supplementary Note 13). A second task, surge transfers, follows 16 to 1,024 hospitals in regions around
the largest hospitals of Arizona, California and Texas for 56 days from 1 December 2020, with
beds and admissions from the weekly facility reports of the US Department of Health and Human Services. Each day, hospitals at 95% of their beds or more, or a transfer centre, decide
transfers, with one transport per hospital and day, and the score is patient-days above bed
capacity per 100 beds per day (Supplementary Methods and Supplementary Note 15).

**NatureSwarm** 18


**M2.** **Designs**


**What** **a** **design** **specifies.** A design fixes who assigns work and what each agent reads. Under the central coordinator, one agent reads every report and gives every idle agent its order. Under all other designs, each agent chooses for itself from what its design lets it read.
These inputs are own observations for solitary agents, a need posted by the base for responsethreshold drones, records passed on by other drones for **NatureSwarm**, every agent’s messages for broadcast or every post on one board for the message board. Each prompt describes
the world and the agent’s situation, lists its options as numbered lines such as an area to search
or a site to go to, and asks for one number. A coordinator instead answers with one line per
idle drone (Fig. 5a,b). The simulator carries out everything else, from movement and radio
relay to the bookkeeping of each mechanism.


**Designs with one mechanism each.** Single-mechanism biological designs implement bee
quorum scouting [14][,][58][,][59], fading ant trails [30][,][40] and neighbour-based flocking [41] in NatureEnv.
In RescueEnv, four further designs are modelled on wolf packs, fish schools, slime moulds
and fireflies. Wolf-pack drones work in fixed pairs that share their finds, one leading and one
flanking [60] . Fish-school drones see their neighbours’ moves and go to a site near the fire only together, as fish respond to a quorum of neighbours [61] . Slime-mould drones strengthen the links
from the base to sites with waiting victims and let the others wither [62] . Firefly drones send few
messages, timed to synchronized flashes [63] . Solitary agents using only personal experience and
an all-to-all broadcast design serve as references. In RescueEnv, response-threshold drones are
modelled on honeybee workers that fan an overheating nest once temperature passes each
worker’s threshold [64][,][65] . The base posts needs from 0 to 10 for searching, rescuing and relaying, with rescue need set to twice the waiting victims [66][–][68] . Each drone draws thresholds from
2 to 8 that fall with experience, and chooses an option without orders. After checking biological sources, we corrected six designs and tested the corrections on held-out conditions: all
six scored higher on average, and two, among them response-threshold drones, passed both
registered tests. We used corrected response-threshold drones from the scale study onward
(Supplementary Methods).

**Message board.** Modelled on the shared message pools of LLM multi-agent systems [8], each
agent posts on one board after every decision. In RescueEnv a post gives the drone’s new task,
the victim site it sees nearest to it with the victims waiting there and a one-sentence message
written by its model. Every drone connected to the poster by radio receives the post, so in the
district worlds each deciding drone reads the newest post of every other drone from the last 10
time steps, and any posted site becomes an option. There is no central coordinator, no fading
beyond that window, no observer counts and no map of searched areas. In PandemicEnv
each county that decides reads the report and message of every county that decided the day
before. The comparisons and their predictions were written down before the test episodes,
and three amendments each before the episodes it covers, the third adding Gemini 4 Argon
(Supplementary Note 14).


**The central coordinator and other central designs.** The baseline coordinator reads every
report and assigns options to all idle drones in contact with the base every two time steps
in RescueEnv. Its option list spans every district and grows with the team, whereas a decentralized drone chooses only among its own district’s 16 areas and known sites whenever idle.
A two-by-two control gave the coordinator district-only options, per-step decisions or both
(Fig. 4a). Reference central designs include a two-level coordinator, coordinators for each district that run side by side, with the standard prompt restricted to their own district or reading
a compact table of it, a board at the base station that lists the victim sites and searched areas
every drone reports, from which drones decide for themselves, a compact state-table coordinator and a standalone greedy planner. The state-table coordinator ran alone or paired with the
greedy planner, whose assignments it could override. As a classical reference without a lan

**NatureSwarm** 19


guage model, a consensus-based auction [69] gives each group of drones connected by radio their
pooled records and assigns its idle drones by the assignment to which such auctions converge,
the nearest pair of drone and task first (Supplementary Note 10). Further checks matched
the coordinator to the drones’ prompt-token budget using batches of up to eight drones, or
matched their call count with one call per idle drone each time step, made one after another,
each listing the orders already given in that time step (Fig. 4d).


**NatureSwarm.** **NatureSwarm** is an adaptive organization built from mechanisms of natural collectives (Fig. 1c and Supplementary Table 2). For each test bed it adopts the mechanisms
that serve the task, chosen on development worlds and fixed before testing: by evolution in
RescueEnv (M4) and, in PandemicEnv, by development on the Houston region, where an automated search over the mechanisms chose the same general alerts (Supplementary Note 13);
NatureEnv’s composition was set before its runs. While it runs, each agent decides from what
it currently knows, and several mechanisms feed back on what agents observe, for example:
reports fade with age, agents call partners when a task needs help, response thresholds follow
the shared budget in PandemicEnv, and agents leave a central coordinator that serves them
slowly (below). In RescueEnv, each drone keeps a local record of searched cells, victim reports
with observer counts and timestamps, and current drone tasks. Its language model chooses
the drone’s next task from the options that this record gives. Every time step, a drone merges
its record with neighbours within radio range, keeping newer entries, and calls for help when
waiting alone at a trapped victim. Reports from other drones fade after 10 time steps. Each
design element maps to a natural source (Supplementary Table 2). Searched-cell maps coordinate work via stigmergy, and observer counts mirror bees dancing only for inspected sites.
Exchanging records locally resembles starlings tracking six or seven neighbours [41] and ravens
pooling foraging finds at communal roosts [70][,][71] . Report fading is modelled on the evaporation
of ant trail pheromones [42], and calling for a partner is analogous to cooperative hunting by
wolves [72] .


**Settings of NatureSwarm.** By default, records pass only between neighbours and another
drone’s report fades after 10 time steps, the setting that evolution selected for large teams (M4).
The main figures use this setting, with two exceptions that their legends name: the replayed
episode (Fig. 5b) shared between neighbours without fading, and the five disrupted missions
(Fig. 6a–c,e) used network-wide sharing without fading, in which records pass through the
whole radio network (Supplementary Notes 5 and 7). Rerun with the default setting on the
same new seeds, the disrupted missions and slow links gave pooled results within one point
of network-wide sharing (Supplementary Note 7). In NatureEnv, agents pool their reports at
a roost, as birds do at communal roosts, and the roost keeps only the latest reports of each
option; scouts recheck a site before the team commits by quorum and migrating birds pool
their headings.


**NatureSwarm with a coordinator.** When a central coordinator is available, teams start under central control and switch permanently to **NatureSwarm** via simulator signals when any
of three pre-set thresholds is crossed. The base triggers the switch if nine or more idle drones
await orders, or if half of a reply’s orders are unusable. Nine is close to the 9.4-drone span
of control measured for Gemini 2.5 Flash-Lite against response-threshold drones (M5). The
threshold is the same at every team size; a team run by a model with a wider span of control would set it from that model’s span. A drone also switches on its own after six time steps
without base contact. This queueing trigger parallels honeybee foragers switching recruitment
after unloading delays [36][,][37] . A district-level lease variant is described separately (Supplementary Note 6).

**NatureSwarm** 20


**M3.** **Models and experimental conditions**


**Language** **models.** Nineteen models ran across our experiments. Supplementary Table 3
gives each model’s developer, whether its weights are open, its API identifier and the days
of November 2026 on which we called it; gpt-oss 20B, one of the three smaller models, has
open weights. Gemini 2.5 Flash-Lite, Gemini 3.1 Flash-Lite, gpt-oss 20B and Gemma 3 12B
ran the main RescueEnv experiments and disrupted missions, with the first three termed the
smaller models relative to Gemini 4 Argon. NatureEnv added Qwen3 8B, Mistral 7B, Llama 3.1
8B and OLMo 2 7B. Span-of-control tests added Gemini 3.6 Flash, Gemini 2.5 Flash and Llama
4 Maverick, while law-form comparisons added Mistral Medium 3.1 and gpt-oss 120B on 8 to
32 drones. Models ran at temperature 0.7; requests that failed in transit were sent again, and
replies that could not be used were not resampled. An unreadable reply sent the drone back
to base to recharge, the last option on every list under every design, and 0.39% of the smaller
models’ central coordinator order lines were unreadable (Supplementary Note 1). Compared
designs share the same model, except when testing smaller decentralized teams against Argon’s coordinator. Some checks used code-only drones running short programs on the same
prompt.


**Conditions** **and** **comparisons.** A random seed fixes each world’s map, victims, fire and
starting positions, defining a condition as one combination of model, world type, seed and
team size. Unless stated otherwise, scaling studies used both world types, the three smaller
models, 8 to 128 drones and seeds 0 to 2. We benchmarked the central coordinator against
response-threshold drones because their prompt and choices stay constant across team sizes,
isolating coordinator scaling. The span-of-control law (M5) models the coordinator’s score and
measures its span of control against response-threshold drones of the same model. Newly developed designs, including **NatureSwarm** and its coordinator switch, were fixed before testing
on new seeds, world types or unseen models.


**M4.** **Evolution of organizations**


**Evolution** **of** **organizations.** Each drone-rescue design was encoded as a genome specifying
who decides, what drones share and optional features such as **NatureSwarm** sharing range
and fading. This space allows 161 designs, two with a coordinator and 159 decentralized.
Because one gene sets who decides and mutates with equal probability in both directions, mutation alone keeps half of a population’s genomes central on average (Supplementary Note 12).
Populations of ten genomes evolved for five generations on newly drawn worlds, starting from
five coordinated and five decentralized designs. Each generation kept the top five genomes by
rescue score [73] and replaced the rest with mutated copies whose choices flipped with probability 0.2 to 0.35. Winners were tested against the central coordinator on new worlds across
8-drone, 16-drone, 64-drone and silent-base settings under Gemini 2.5 Flash-Lite, Gemini 3.1
Flash-Lite and Argon. Control experiments compared evolution against 50-genome random
search, a genetic algorithm and LLM-driven search styled after ADAS [74], FunSearch [75][,][76] and
GEPA [77] .


**M5.** **The span-of-control law and its tests**


The law assumes that each doubling of the team adds a constant share of time-wasting central coordinator orders, each costing a constant share of rescues, and that response-threshold
drones rescue about the same share of victims at every size; written on the coordinator’s own
rescues, it predicts as well as our first form, written on its advantage over decentralized designs. To characterize coordinator scaling, we defined _S_ ( _N_ ) as the fraction of victims rescued
with _N_ drones, averaged over seeds and both world types. Formulated after most experiments had run, equation (1) has two parameters per model, _S_ 8 and _β_, fitted by least squares
on teams of 8, 16 and 32 drones. The span of control _N_ _[∗]_ compares against _T_, the mean score of

**NatureSwarm** 21


response-threshold drones, reported for the three smaller models. An earlier form modelled
coordinator advantage over the best of three decentralized designs in four registered tests: two
unseen coordinator models, Argon beyond 128 drones and Argon in real time. We also compared 15 alternative forms across nine models by held-out team-size error. To predict scaling
from cross-district orders, we set _β_ = _κg_, where _g_ is the log2( _N_ /8) slope of the cross-district
order share and _κ_ is the score slope on that share across models. Leaving each predicted model
out of _κ_, a fifth registered test evaluated _β_ = _κg_ on four models never run as coordinators in
RescueEnv (Supplementary Note 4).


To predict results in real time, we added a term for waiting. It multiplies the share of time
that drones spend waiting for orders, due to slow radios or the central coordinator’s calls,
by the score lost per unit of waiting. We fitted that loss on 39 earlier coordinator conditions
and held out gpt-oss 20B’s 15 conditions to test it, giving 54 conditions in all. We fixed the
predictions before the main real-time runs. The fits and tests are given in Supplementary
Note 4 and Supplementary Tables 4 to 6 (Supplementary Data 2).


**M6.** **Statistical analysis**


We compared designs by paired differences on the same worlds and seeds. Episodes that share
a mission, a model or a world are not independent, so the 95% confidence intervals come from
a cluster bootstrap that resamples these groups, with 10,000 resamples. A loss per doubling
is the least-squares slope of a paired difference on log2( _N_ /8). A study is registered when its
hypotheses and analysis were written down in a dated, version-controlled file before its data
existed. Supplementary Data 1 (sheet prereg-files) lists the registered studies, Supplementary
Note 1 gives the departures from their plans, and Supplementary Table 14 gives the principal
estimates with their intervals. The Supplementary Methods give the remaining details of each
test.

## **Data availability**


Supplementary Data 1 (an Excel workbook, also given as CSV files) holds the long data tables behind the Supplementary Information: scores by mission and model, development runs,
the statistics of every pre-registered prediction, the status of the estimates in the main text,
supporting values that the main text leaves to its figures (sheet main-text-details), and the
supporting tables whose numbers the main text does not cite. Supplementary Data 2 (an Excel workbook) holds Supplementary Tables 1 and 4 to 18, one sheet per table. The recorded
episodes of the episode viewer, the values of the span-of-control law and the summary of the
harder held-out missions are in the code repository, and the viewer plays the recordings at
`[https://natureswarm.com/viewer.html](https://natureswarm.com/viewer.html)` . Episode records, decision logs and analysis outputs of all studies will be deposited at Zenodo and made public on publication; until then they
are available from the corresponding authors on request.

## **Code availability**


The code is available at `[https://github.com/NatureSwarm/NatureSwarm](https://github.com/NatureSwarm/NatureSwarm)` under the MIT
licence (release 2.0.0). It holds the three test beds (NatureEnv, RescueEnv and PandemicEnv)
and the hospital-transfer and text tasks of the Supplementary Information, every design with
its prompts, the span-of-control law, the scripts that ran every study and draw every figure,
the settings that rerun each experiment, an episode viewer and tests; every design can also
be run without a language model, so that the code can be tried without an API key. It also
holds a library that runs **NatureSwarm**, a central coordinator and a message board on any
task described through a small interface, and chooses **NatureSwarm** ’s mechanisms for a new
task on development worlds. The release cited in this paper will be archived at Zenodo. The

**NatureSwarm** 22


pre-registration documents and the full experimental protocols are kept with the data and will
be deposited with them. Supplementary Data 1 (sheet prereg-files) lists the pre-registration
files and the commits that first contain them.

## **Acknowledgements**


We thank Together AI for its academic grant sponsorship.

## **Author contributions**


K.Z. led the team. K.Z., H.D. and J.L. are the core contributors. Z.W., C.Q., Z.Z., M.V., X.T. and
X.L. contributed to the work. P.L., S.Z., J.Y., J.Z., H.J. and G.R. form the advisory committee.
H.J. and G.R. are the corresponding authors.

## **Competing interests**


The authors declare no competing interests.

## **References**


[1] Qian, C. _et al._ Scaling large language model-based multi-agent collaboration. in _Proceedings of the_

_13th International Conference on Learning Representations (ICLR)_ (eds Yue, Y., Garg, A., Peng, N., Sha,
F. & Yu, R.), Vol. 2025, 41488–41505 (2025). URL `[https://proceedings.iclr.cc/paper_files/](https://proceedings.iclr.cc/paper_files/paper/2025/file/66a026c0d17040889b50f0dfa650e5e0-Paper-Conference.pdf)`
`[paper/2025/file/66a026c0d17040889b50f0dfa650e5e0-Paper-Conference.pdf](https://proceedings.iclr.cc/paper_files/paper/2025/file/66a026c0d17040889b50f0dfa650e5e0-Paper-Conference.pdf)` .

[2] Zhu, K. _et_ _al._ MultiAgentBench : Evaluating the collaboration and competition of LLM agents.

in _Proceedings_ _of_ _the_ _63rd_ _Annual_ _Meeting_ _of_ _the_ _Association_ _for_ _Computational_ _Linguistics_ _(Volume_ _1:_
_Long Papers)_ (eds Che, W., Nabende, J., Shutova, E. & Pilehvar, M. T.), 8580–8622 (Association for
Computational Linguistics, Vienna, Austria, 2025). URL `[https://aclanthology.org/2025.ac](https://aclanthology.org/2025.acl-long.421/)`
`[l-long.421/](https://aclanthology.org/2025.acl-long.421/)` .

[3] Park, J. S. _et al._ Generative agents: interactive simulacra of human behavior. in _Proceedings of the_

_36th Annual ACM Symposium on User Interface Software and Technology (UIST ’23)_, 1–22 (ACM, 2023).

[4] Swanson, K., Wu, W., Bulaong, N. L., Pak, J. E. & Zou, J. The Virtual Lab of AI agents designs new

SARS-CoV-2 nanobodies. _Nature_ **646**, 716–723 (2025).

[5] Gottweis, J. _et al._ Accelerating scientific discovery with Co-Scientist. _Nature_ **655**, 487–496 (2026).

[6] OpenAI. Finite time blowup for Navier–Stokes. Manuscript, 166 pages (2026). URL `[https:](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf)`
`[//cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf)` .

[7] Kakaes, K. AI has solved one of math’s $1 million Millennium Prize problems. Quanta Magazine,

8 September 2026 (2026). URL `[https://www.quantamagazine.org/ai-has-solved-one-of-mat](https://www.quantamagazine.org/ai-has-solved-one-of-maths-1-million-millennium-prize-problems-20260908/)`
`[hs-1-million-millennium-prize-problems-20260908/](https://www.quantamagazine.org/ai-has-solved-one-of-maths-1-million-millennium-prize-problems-20260908/)` .

[8] Hong, S. _et_ _al._ MetaGPT: Meta programming for a multi-agent collaborative framework. in _Pro-_

_ceedings of the 12th International Conference on Learning Representations (ICLR)_ (eds Kim, B. _et al._ ), Vol.
2024, 23247–23275 (2024). URL `[https://proceedings.iclr.cc/paper_files/paper/2024/fil](https://proceedings.iclr.cc/paper_files/paper/2024/file/6507b115562bb0a305f1958ccc87355a-Paper-Conference.pdf)`
`[e/6507b115562bb0a305f1958ccc87355a-Paper-Conference.pdf](https://proceedings.iclr.cc/paper_files/paper/2024/file/6507b115562bb0a305f1958ccc87355a-Paper-Conference.pdf)` .

[9] Qian, C. _et_ _al._ ChatDev: Communicative agents for software development. in _Proceedings_ _of_ _the_

_62nd_ _Annual_ _Meeting_ _of_ _the_ _Association_ _for_ _Computational_ _Linguistics_ _(Volume_ _1:_ _Long_ _Papers)_ (eds
Ku, L.-W., Martins, A. & Srikumar, V.), 15174–15186 (Association for Computational Linguistics,
Bangkok, Thailand, 2024). URL `[https://aclanthology.org/2024.acl-long.810/](https://aclanthology.org/2024.acl-long.810/)` .

[10] Fourney, A. _et al._ Magentic-One: a generalist multi-agent system for solving complex tasks. _arXiv_

_preprint arXiv:2411.04468_ (2024). URL `[https://arxiv.org/abs/2411.04468](https://arxiv.org/abs/2411.04468)` .

[11] Graicunas, V. A. Relationship in organization. in _Papers on the Science of Administration_ (eds Gulick,

L. & Urwick, L.) 181–187 (Institute of Public Administration, Columbia University, New York,
1937).

[12] Galbraith, J. R. Organization design: an information processing view. _Interfaces_ **4**, 28–36 (1974).

**NatureSwarm** 23


[13] Kim, Y. _et_ _al._ Capable language models can outgrow the benefits of collaboration. _Nature_ _Ma-_

_chine Intelligence_ **8**, 1157–1172 (2026). Preprint titled “Towards a science of scaling agent systems”,
arXiv:2512.08296.

[14] Seeley, T. D. _Honeybee Democracy_ (Princeton University Press, Princeton, NJ, 2010).

[15] Camazine, S. _et al._ _Self-Organization in Biological Systems_ (Princeton University Press, Princeton, NJ,

2001).

[16] Sumpter, D. J. T. The principles of collective animal behaviour. _Philosophical Transactions of the Royal_

_Society B: Biological Sciences_ **361**, 5–22 (2006).

[17] Couzin, I. D., Krause, J., Franks, N. R. & Levin, S. A. Effective leadership and decision-making in

animal groups on the move. _Nature_ **433**, 513–516 (2005).

[18] Couzin, I. D. Collective intelligence in animals and robots. _Nature Communications_ **16**, 9574 (2025).

[19] Seeley, T. D. & Buhrman, S. C. Nest-site selection in honey bees: how well do swarms implement

the “best-of-N” decision rule? _Behavioral Ecology and Sociobiology_ **49**, 416–427 (2001).

[20] Bonabeau, E., Dorigo, M. & Theraulaz, G. Inspiration for optimization from social insect behaviour.

_Nature_ **406**, 39–42 (2000).

[21] Rubenstein, M., Cornejo, A. & Nagpal, R. Programmable self-assembly in a thousand-robot
swarm. _Science_ **345**, 795–799 (2014).

[22] Burton, J. W. _et al._ How large language models can reshape collective intelligence. _Nature Human_

_Behaviour_ **8**, 1643–1655 (2024).

[23] Li, G., Hammoud, H., Itani, H., Khizbullin, D. & Ghanem, B. CAMEL: Communicative agents for

"mind" exploration of large language model society. in _Advances_ _in_ _Neural_ _Information_ _Processing_
_Systems_ (eds Oh, A. _et_ _al._ ), Vol. 36, 51991–52008 (Curran Associates, Inc., 2023). URL `[https:](https://proceedings.neurips.cc/paper_files/paper/2023/file/a3621ee907def47c1b952ade25c67698-Paper-Conference.pdf)`
```
  //proceedings.neurips.cc/paper_files/paper/2023/file/a3621ee907def47c1b952ade25c67
```

`[698-Paper-Conference.pdf](https://proceedings.neurips.cc/paper_files/paper/2023/file/a3621ee907def47c1b952ade25c67698-Paper-Conference.pdf)` .

[24] Chen, W. _et al._ AgentVerse: Facilitating multi-agent collaboration and exploring emergent behav
iors. in _Proceedings of the 12th International Conference on Learning Representations (ICLR)_ (eds Kim,
B. _et al._ ), Vol. 2024, 20094–20136 (2024). URL `[https://proceedings.iclr.cc/paper_files/pape](https://proceedings.iclr.cc/paper_files/paper/2024/file/578e65cdee35d00c708d4c64bce32971-Paper-Conference.pdf)`
`[r/2024/file/578e65cdee35d00c708d4c64bce32971-Paper-Conference.pdf](https://proceedings.iclr.cc/paper_files/paper/2024/file/578e65cdee35d00c708d4c64bce32971-Paper-Conference.pdf)` .

[25] Chen, Y., Arkin, J., Zhang, Y., Roy, N. & Fan, C. Scalable multi-robot collaboration with large

language models: centralized or decentralized systems? in _2024_ _IEEE_ _International_ _Conference_ _on_
_Robotics and Automation (ICRA)_, 4311–4317 (IEEE, 2024).

[26] Ruan, K., Huang, M., Wen, J.-R. & Sun, H. Benchmarking LLMs’ swarm intelligence. _arXiv preprint_

_arXiv:2505.04364_ (2025). URL `[https://arxiv.org/abs/2505.04364](https://arxiv.org/abs/2505.04364)` .

[27] Grötschla, F., Müller, L., Tönshoff, J., Galkin, M. & Perozzi, B. AgentsNet: coordination and col
laborative reasoning in multi-agent LLMs. _arXiv_ _preprint_ _arXiv:2507.08616_ (2025). URL `[https:](https://arxiv.org/abs/2507.08616)`
`[//arxiv.org/abs/2507.08616](https://arxiv.org/abs/2507.08616)` .

[28] Zhang, Y. _et al._ SILO-BENCH: A scalable environment for evaluating distributed coordination in

multi-agent LLM systems. in _Proceedings_ _of_ _the_ _64th_ _Annual_ _Meeting_ _of_ _the_ _Association_ _for_ _Compu-_
_tational_ _Linguistics_ _(Volume_ _1:_ _Long_ _Papers)_ (eds Liakata, M., Moreira, V. P., Zhang, J. & Jurgens,
D.), 29379–29398 (Association for Computational Linguistics, San Diego, California, United States,
2026). URL `[https://aclanthology.org/2026.acl-long.1354/](https://aclanthology.org/2026.acl-long.1354/)` .

[29] Kameda, T., Toyokawa, W. & Tindale, R. S. Information aggregation and collective intelligence

beyond the wisdom of crowds. _Nature Reviews Psychology_ **1**, 345–357 (2022).

[30] Goss, S., Aron, S., Deneubourg, J. L. & Pasteels, J. M. Self-organized shortcuts in the Argentine ant.

_Naturwissenschaften_ **76**, 579–581 (1989).

[31] Berdahl, A. M. _et al._ Collective animal navigation and migratory culture: from theoretical models to

empirical evidence. _Philosophical Transactions of the Royal Society B: Biological Sciences_ **373**, 20170009
(2018).

[32] Hyun, J., Waytowich, N. R. & Chen, B. CREW-wildfire: Benchmarking agentic multi-agent collab
orations at scale. _Transactions on Machine Learning Research_ (2025). URL `[https://openreview.net](https://openreview.net/forum?id=8mr27qFzKR)`
`[/forum?id=8mr27qFzKR](https://openreview.net/forum?id=8mr27qFzKR)` .

[33] Li, R. _et al._ Substantial undocumented infection facilitates the rapid dissemination of novel coron
avirus (SARS-CoV-2). _Science_ **368**, 489–493 (2020).

**NatureSwarm** 24


[34] Pei, S., Kandula, S. & Shaman, J. Differential effects of intervention timing on COVID-19 spread in

the United States. _Science Advances_ **6**, eabd6370 (2020).

[35] Robinson, G. E. Regulation of division of labor in insect societies. _Annual Review of Entomology_ **37**,

637–665 (1992).

[36] Seeley, T. D. The tremble dance of the honey bee: message and meanings. _Behavioral Ecology and_

_Sociobiology_ **31**, 375–383 (1992).

[37] Dornhaus, A., Powell, S. & Bengston, S. Group size and its effects on collective organization.

_Annual Review of Entomology_ **57**, 123–141 (2012).

[38] Hu, Y. _et_ _al._ EvoMAS: Evolutionary generation of multi-agent systems. in _Proceedings_ _of_ _the_ _43rd_

_International Conference on Machine Learning_ (eds Zhang, T. _et al._ ), Vol. 306 of _Proceedings of Machine_
_Learning Research_, 45989–46021 (PMLR, 2026). URL `[https://proceedings.mlr.press/v306/hu2](https://proceedings.mlr.press/v306/hu26bg.html)`
`[6bg.html](https://proceedings.mlr.press/v306/hu26bg.html)` .

[39] Cao, Q. _et_ _al._ EvoTeam: multi-agent collaboration via evolving teams. _arXiv_ _preprint_
_arXiv:2610.39813_ (2026). URL `[https://arxiv.org/abs/2610.39813](https://arxiv.org/abs/2610.39813)` .

[40] Grassé, P.-P. La reconstruction du nid et les coordinations interindividuelles chez _Bellicositermes_

_natalensis_ et _Cubitermes_ sp. La théorie de la stigmergie: essai d’interprétation du comportement des
termites constructeurs. _Insectes Sociaux_ **6**, 41–80 (1959).

[41] Ballerini, M. _et al._ Interaction ruling animal collective behavior depends on topological rather than

metric distance: evidence from a field study. _Proceedings_ _of_ _the_ _National_ _Academy_ _of_ _Sciences_ **105**,
1232–1237 (2008).

[42] Jeanson, R., Ratnieks, F. L. W. & Deneubourg, J.-L. Pheromone trail decay rates on different sub
strates in the Pharaoh’s ant, _Monomorium pharaonis_ . _Physiological Entomology_ **28**, 192–198 (2003).

[43] Cemri, M. _et al._ Why do multi-agent LLM systems fail? in _Advances in Neural Information Processing_

_Systems_, Vol. 38, 135676–135729 (Curran Associates, Inc., 2025). URL `[https://openreview.net/f](https://openreview.net/forum?id=fAjbYBmonr)`
`[orum?id=fAjbYBmonr](https://openreview.net/forum?id=fAjbYBmonr)` .

[44] McComb, K., Moss, C., Durant, S. M., Baker, L. & Sayialel, S. Matriarchs as repositories of social

knowledge in African elephants. _Science_ **292**, 491–494 (2001).

[45] Brent, L. J. N. _et_ _al._ Ecological knowledge, leadership, and the evolution of menopause in killer

whales. _Current Biology_ **25**, 746–750 (2015).

[46] Conradt, L. & Roper, T. J. Group decision-making in animals. _Nature_ **421**, 155–158 (2003).

[47] Wu, Q. _et_ _al._ AutoGen: Enabling next-gen LLM applications via multi-agent conversations. in

_Proceedings_ _of_ _the_ _Conference_ _on_ _Language_ _Modeling_ _(COLM)_, Vol. 1, 6490–6535 (Curran Associates,
Inc., 2024). URL `[https://proceedings.colm.cc/paper_files/paper/2024/hash/e01519b47118](https://proceedings.colm.cc/paper_files/paper/2024/hash/e01519b47118e2f51aa643151350c905-Abstract-Conference.html)`
`[e2f51aa643151350c905-Abstract-Conference.html](https://proceedings.colm.cc/paper_files/paper/2024/hash/e01519b47118e2f51aa643151350c905-Abstract-Conference.html)` .

[48] Du, Y., Li, S., Torralba, A., Tenenbaum, J. B. & Mordatch, I. Improving factuality and reasoning in

language models through multiagent debate. in _Proceedings_ _of_ _the_ _41st_ _International_ _Conference_ _on_
_Machine Learning_ (eds Salakhutdinov, R. _et al._ ), Vol. 235 of _Proceedings of Machine Learning Research_,
11733–11763 (PMLR, 2024). URL `[https://proceedings.mlr.press/v235/du24e.html](https://proceedings.mlr.press/v235/du24e.html)` .

[49] Zhuge, M. _et_ _al._ GPTSwarm: Language agents as optimizable graphs. in _Proceedings_ _of_ _the_ _41st_

_International Conference on Machine Learning_ (eds Salakhutdinov, R. _et al._ ), Vol. 235 of _Proceedings of_
_Machine Learning Research_, 62743–62767 (PMLR, 2024). URL `[https://proceedings.mlr.press/v2](https://proceedings.mlr.press/v235/zhuge24a.html)`
`[35/zhuge24a.html](https://proceedings.mlr.press/v235/zhuge24a.html)` .

[50] Zhang, J. _et al._ AFlow: Automating agentic workflow generation. in _Proceedings of the 13th Inter-_

_national Conference on Learning Representations (ICLR)_ (eds Yue, Y., Garg, A., Peng, N., Sha, F. & Yu,
R.), Vol. 2025, 34040–34077 (2025). URL `[https://proceedings.iclr.cc/paper_files/paper/20](https://proceedings.iclr.cc/paper_files/paper/2025/file/5492ecbce4439401798dcd2c90be94cd-Paper-Conference.pdf)`
`[25/file/5492ecbce4439401798dcd2c90be94cd-Paper-Conference.pdf](https://proceedings.iclr.cc/paper_files/paper/2025/file/5492ecbce4439401798dcd2c90be94cd-Paper-Conference.pdf)` .

[51] Guo, X. _et al._ Embodied LLM agents learn to cooperate in organized teams. _IEEE Transactions on_

_Computational Social Systems_ **13**, 2514–2530 (2026).

[52] Ji, Z., Hyun, J. & Chen, B. Organizational principles enable collective intelligence in embodied AI.

_arXiv preprint arXiv:2609.11737_ (2026). URL `[https://arxiv.org/abs/2609.11737](https://arxiv.org/abs/2609.11737)` .

[53] De Marzo, G., Castellano, C. & Garcia, D. AI agents can coordinate via majority-following be
yond human scale. _Science Advances_ **12**, eaea6091 (2026). Preprint titled “AI agents can coordinate
beyond human scale”, arXiv:2409.02822.

[54] Zhan, Z. _et_ _al._ Agensh: scaling organizational intelligence to 1,024 agents. _arXiv_ _preprint_
_arXiv:2609.26781_ (2026). URL `[https://arxiv.org/abs/2609.26781](https://arxiv.org/abs/2609.26781)` .

**NatureSwarm** 25


[55] Deneubourg, J.-L., Aron, S., Goss, S. & Pasteels, J. M. The self-organizing exploratory pattern of

the Argentine ant. _Journal of Insect Behavior_ **3**, 159–168 (1990).

[56] Volz, E. _et_ _al._ Assessing transmissibility of SARS-CoV-2 lineage B.1.1.7 in England. _Nature_ **593**,

266–269 (2021).

[57] Bastani, H. _et al._ Efficient and targeted COVID-19 border testing via reinforcement learning. _Nature_

**599**, 108–113 (2021).

[58] von Frisch, K. _The_ _Dance_ _Language_ _and_ _Orientation_ _of_ _Bees_ (Belknap Press of Harvard University

Press, Cambridge, MA, 1967).

[59] Seeley, T. D. & Visscher, P. K. Quorum sensing during nest-site selection by honeybee swarms.

_Behavioral Ecology and Sociobiology_ **56**, 594–601 (2004).

[60] Muro, C., Escobedo, R., Spector, L. & Coppinger, R. P. Wolf-pack (Canis lupus) hunting strategies

emerge from simple rules in computational simulations. _Behavioural Processes_ **88**, 192–197 (2011).

[61] Ward, A. J. W., Sumpter, D. J. T., Couzin, I. D., Hart, P. J. B. & Krause, J. Quorum decision-making

facilitates information transfer in fish shoals. _Proceedings_ _of_ _the_ _National_ _Academy_ _of_ _Sciences_ **105**,
6948–6953 (2008).

[62] Tero, A. _et al._ Rules for biologically inspired adaptive network design. _Science_ **327**, 439–442 (2010).

[63] Buck, J. Synchronous rhythmic flashing of fireflies. II. _The Quarterly Review of Biology_ **63**, 265–289

(1988).

[64] Jones, J. C., Myerscough, M. R., Graham, S. & Oldroyd, B. P. Honey bee nest thermoregulation:

diversity promotes stability. _Science_ **305**, 402–404 (2004).

[65] Weidenmüller, A. The control of nest climate in bumblebee ( _bombus terrestris_ ) colonies: interindi
vidual variability and self reinforcement in fanning response. _Behavioral Ecology_ **15**, 120–128 (2004).

[66] Bonabeau, E., Theraulaz, G. & Deneubourg, J.-L. Quantitative study of the fixed threshold model

for the regulation of division of labour in insect societies. _Proceedings of the Royal Society of London._
_Series B: Biological Sciences_ **263**, 1565–1569 (1996).

[67] Theraulaz, G., Bonabeau, E. & Deneubourg, J.-L. Response threshold reinforcements and division

of labour in insect societies. _Proceedings of the Royal Society of London. Series B: Biological Sciences_ **265**,
327–332 (1998).

[68] Gordon, D. M. The organization of work in social insect colonies. _Nature_ **380**, 121–124 (1996).

[69] Choi, H.-L., Brunet, L. & How, J. P. Consensus-based decentralized auctions for robust task alloca
tion. _IEEE Transactions on Robotics_ **25**, 912–926 (2009).

[70] Ward, P. & Zahavi, A. The importance of certain assemblages of birds as “information-centres” for

food-finding. _Ibis_ **115**, 517–534 (1973).

[71] Marzluff, J. M., Heinrich, B. & Marzluff, C. S. Raven roosts are mobile information centres. _Animal_

_Behaviour_ **51**, 89–103 (1996).

[72] MacNulty, D. R., Tallian, A., Stahler, D. R. & Smith, D. W. Influence of group size on the success of

wolves hunting bison. _PLoS ONE_ **9**, e112884 (2014).

[73] Darwin, C. _On the Origin of Species by Means of Natural Selection, or the Preservation of Favoured Races_

_in the Struggle for Life_ (John Murray, London, 1859).

[74] Hu, S., Lu, C. & Clune, J. Automated design of agentic systems. in _Proceedings of the 13th Interna-_

_tional_ _Conference_ _on_ _Learning_ _Representations_ _(ICLR)_ (eds Yue, Y., Garg, A., Peng, N., Sha, F. & Yu,
R.), Vol. 2025, 21344–21377 (2025). URL `[https://proceedings.iclr.cc/paper_files/paper/20](https://proceedings.iclr.cc/paper_files/paper/2025/file/36b7acf6f6010652b3f2a433774a66fe-Paper-Conference.pdf)`
`[25/file/36b7acf6f6010652b3f2a433774a66fe-Paper-Conference.pdf](https://proceedings.iclr.cc/paper_files/paper/2025/file/36b7acf6f6010652b3f2a433774a66fe-Paper-Conference.pdf)` .

[75] Romera-Paredes, B. _et_ _al._ Mathematical discoveries from program search with large language
models. _Nature_ **625**, 468–475 (2024).

[76] Novikov, A. _et_ _al._ AlphaEvolve: a coding agent for scientific and algorithmic discovery. _arXiv_

_preprint arXiv:2506.13131_ (2025). URL `[https://arxiv.org/abs/2506.13131](https://arxiv.org/abs/2506.13131)` .

[77] Agrawal, L. A. _et_ _al._ GEPA: Reflective prompt evolution can outperform reinforcement learning.

in _Proceedings_ _of_ _the_ _14th_ _International_ _Conference_ _on_ _Learning_ _Representations_ _(ICLR)_ (eds Vondrick,
C. _et al._ ), Vol. 2026, 8479–8565 (2026). URL `[https://proceedings.iclr.cc/paper_files/paper/](https://proceedings.iclr.cc/paper_files/paper/2026/file/0e9e708b6f48e14fd0ac29e167413f76-Paper-Conference.pdf)`
`[2026/file/0e9e708b6f48e14fd0ac29e167413f76-Paper-Conference.pdf](https://proceedings.iclr.cc/paper_files/paper/2026/file/0e9e708b6f48e14fd0ac29e167413f76-Paper-Conference.pdf)` .

**NatureSwarm** 26

# Supplementary Information

### NatureSwarm: Nature-Inspired Coordination for Large-Scale LLM Multi-Agent Systems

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



**Supplementary Figure 3: Long-horizon fitness, method differences, and predicted fitness. a**, Fitness _r_ /( _r_ + 1),
where _r_ is the colony’s biomass at the end of the year over its biomass at the start, on 12 held-out worlds ( _n_ =
14 units per method and condition, dots; A’s plain-world line serves INFORMED and BLIND). **b**, Difference
from D (filled, supported by both tests; open, unsupported; light, descriptive; dashed line, GATED-v2 noninferiority margin). **c**, Argon’s predicted vs. measured fitness (open grey, INFORMED; filled red, DECEPTIVE;
line, equality). **d**, Ringed proposal in **c** . Marks and bars: means and 95% CIs.

**NatureSwarm** 30


**Bee** **Broadcast** **Coordinator**



**a Habitat**



**b Preferred cavities**



**c Preferred cavities**



**d Preferred cavities**



















0
1
2
3
4
5
6
7
8
9

















![](../images/source-p30-1.png)



N



0
1
2
3
4
5
6
7
8
9











0
1
2
3
4
5
6
7
8
9


10


5








|E|E|Col3|Col4|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
|F|C|||||||
|A|A|||||||
|E|E|||||||
|C|E|c|lon|y m|ove|to|E|
||E|||||||
|B|E|||||||
||E|||||||
|C|E|||||||
|G|C|||||||


|C|C|F|F|F|F|F|F|
|---|---|---|---|---|---|---|---|
|F|F|F|F|F|F|E|E|
|A|G|A|A|A|C|C|A|
|G|G|G|F|C|C|C|C|
|C|C|F|F|F|F|E|F|
||G|G|F|F|F|B|E|
|B|C|G|F|G|E|E|E|
||G|G|G|E|G|C|B|
|C|C|C|C|C|C|C|C|
|G|C|C|F|B|B|B|B|


|F|F|E|E|E|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
||G|G|E|E||||
|E|E|E|E|E||||
|C|C|C|C|C||||
|D|D|D|D|D|c<br>|olon<br>ov|y<br>s|
|B|B|B|B|B||to A||
|A|A|A|A|A||||
||F|F|F|F||||
||G|G|G|G||||
|F|E|E|E|E||||



1 2 3 4 5 6 7 8

Round


Chosen: E (plurality, round 8)


**f Inspections**
10


5


0
1 2 3 4 5 6 7 8


**i Choices at the nest**
10


5


0

1 2 3 4 5 6 7 8

Round



1 2 3 4 5 6 7 8

Round


Chosen: A (coordinator, round 5)


**g Inspections**
10


5


0
1 2 3 4 5 6 7 8


**j Orders**



chosen by bee
chosen by broadcast
chosen by coordinator


Cavities by true quality



1 2 3 4 5 6 7 8

Round


Chosen: E (quorum, round 2)


**e Inspections**


|Col1|Col2|quorum (5 scouts)|
|---|---|---|
||||
||||
||||
||||
||||
||||
||||



![](../images/source-p30-2.png)

|Col1|Col2|Col3|Col4|Col5|commits<br>to A<br>explor|
|---|---|---|---|---|---|
|||||||
|||||||
|||||||
|||||||


1 2 3 4 5 6 7 8

Round



**A**


.89



**B**


.78



**C**


.77



**D**


.73



**E**


.73



**F**


.64



**G**


.54



0
1 2 3 4 5 6 7 8


**h Advertisements**


40


20


0

1 2 3 4 5 6 7 8

Round



10


5


0



Decoy B: ideal size and height,
but wet and draughty walls.



![](../images/source-p30-3.png)

![](../images/source-p30-4.png)

explore
own find again



cavity named in messages
stay



![](../images/source-p30-5.png)

**Supplementary** **Figure** **4:** **Nest-site** **selection** **in** **one** **habitat** **under** **three** **designs.** Mission nest-k7-static, seed 1.
**a**, The habitat and each cavity’s quality (key below; grey spokes, the nest’s links); triangles, each design’s choice.
**b–d**, Cavity each scout preferred after each round; blank, no preference; grey, after the colony moved. **e–g**, Scouts
inspecting each cavity per round; dashed line, the bee quorum of five. **h**, Bee: summed advertisement strength per
round. **i**, Broadcast scouts’ choices at the nest per round. **j**, The coordinator’s orders per round by cavity (light grey,
explore; orders to stay not drawn).

**NatureSwarm** 31



**a Solitary**



**b Bee**



**c Ant**



|g Birds arrived|Col2|Col3|
|---|---|---|
|Solitary<br>Bee<br>Ant<br>Flock<br>Coordinator<br>Broadcast|||
|Solitary<br>Bee<br>Ant<br>Flock<br>Coordinator<br>Broadcast|||
|Solitary<br>Bee<br>Ant<br>Flock<br>Coordinator<br>Broadcast|||
|Solitary<br>Bee<br>Ant<br>Flock<br>Coordinator<br>Broadcast|||
|Solitary<br>Bee<br>Ant<br>Flock<br>Coordinator<br>Broadcast|||
|Solitary<br>Bee<br>Ant<br>Flock<br>Coordinator<br>Broadcast|||


0 10 20 30 40


**h Birds taken by hawks**


0 10 20 30 40

Tick



![](../images/source-p31-1.png)



![](../images/source-p31-2.png)



![](../images/source-p31-3.png)





4 of 10 arrived, 4 taken by hawks


**d Flock**



7 of 10 arrived, 3 taken by hawks


**e Coordinator**



5 of 10 arrived, 4 taken by hawks


**f Broadcast**



10


5


0


10


5


0



![](../images/source-p31-4.png)



![](../images/source-p31-5.png)



![](../images/source-p31-6.png)



3 of 10 arrived, 2 taken by hawks



10 of 10 arrived, 0 taken by hawks



8 of 10 arrived, 2 taken by hawks



![](../images/source-p31-7.png)

informed bird uninformed bird arrived still flying at tick 48 taken by a hawk start


**Supplementary** **Figure** **5:** **Migration** **past** **hawks** **under** **six** **designs.** Mission migrate-f30-hawks (three informed
birds of ten), seed 2. **a–f**, Paths of the ten birds over 48 time steps from the start (square) towards the goal (green
disc); solid, informed; dashed, uninformed; crosses, birds taken in the shaded hawk zones; filled dots, arrived; open
dots, still flying. North up, one scale. **g**, Birds arrived and **h**, taken by hawks over time (colour, design; dashed,
solitary).

**NatureSwarm** 32



**b Ant**


−90 0 90



**c Flock**


−90 0 90



**d Flock, global**


−90 0 90



**e Flock, no sep.**


−90 0 90



**f Broadcast**


−90 0 90



90


0


−90



**a Bee**


−90 0 90



![](../images/source-p32-1.png)

![](../images/source-p32-2.png)

Social heading minus own cue (degrees)



![](../images/source-p32-3.png)

![](../images/source-p32-4.png)

**g Social weight per decision**
shading, share of decisions in each bin; black line, mean


Bee


Ant


Flock


Flock, global


Flock, no sep.


Broadcast



180


90


0


−90


−180



![](../images/source-p32-5.png)

![](../images/source-p32-6.png)

**i Flock bird 9 (uninformed)**


0 10 20 30 40

Tick



**h Flock bird 6 (informed)**

|Col1|arrived|
|---|---|
|||



0 10 20 30 40

Tick



![](../images/source-p32-7.png)

0.0 0.2 0.4 0.6 0.8 1.0

Social weight (0 = own cue, 1 = social heading)



![](../images/source-p32-8.png)

**Supplementary Figure 6:** **Herding at the level of single decisions.** The six migration missions, four seeds each. **a–f**,
One dot per decision of a bird that had its own cue and saw a social heading; horizontal line, choices that follow the
own cue; diagonal, choices that follow the social heading; vertical jitter up to 3 degrees; n, decisions. **g**, Distribution
of the social weight per decision (shading, share per bin); black lines, means. **h**, **i**, The informed and the uninformed
flock bird of Supplementary Fig. 5d with the most such decisions; headings relative to the goal direction (Example 2
in Supplementary Section 1.3 is a decision of the bird in **i** ).

**NatureSwarm** 33



**a** **Tick 10**


tick 10: 5 rescued, 0 lost


**d**


tick 10: 4 rescued, 0 lost


**g**


tick 10: 6 rescued, 0 lost


rubble

fire


|Col1|Col2|Col3|
|---|---|---|
||||


|18|Col2|Col3|
|---|---|---|
||||
|15|2||
|16<br>2|16<br>2|16<br>2|
||||
|15|3|3|
||||



![](../images/source-p33-1.png)

![](../images/source-p33-2.png)

![](../images/source-p33-3.png)

![](../images/source-p33-4.png)

![](../images/source-p33-5.png)

![](../images/source-p33-6.png)

burnt out

searched



**b** **Tick 30**


tick 30: 11 rescued, 0 lost


**e**


tick 30: 12 rescued, 0 lost


**h**


tick 30: 13 rescued, 0 lost



**c** **Tick 60**


tick 60: 15 rescued, 2 lost


**f**


tick 60: 16 rescued, 2 lost


**i**


tick 60: 15 rescued, 0 lost



15


10


5



**j Rescues over time**



0
0 10 20 30 40 50 60



1.0


0.8


0.6


0.4


0.2


0.0


Solitary


Coordinator


Wolf


Ant



**k Search coverage**


0 10 20 30 40 50 60

Tick


**l Outcome**


0 5 10 15

Victims at tick 60



base

radio range



![](../images/source-p33-7.png)

![](../images/source-p33-8.png)

![](../images/source-p33-9.png)

![](../images/source-p33-10.png)

![](../images/source-p33-11.png)

![](../images/source-p33-12.png)

drone, last 10 ticks

drone lost



victim waiting

rescued



![](../images/source-p33-13.png)

lost to fire

trapped (square)



![](../images/source-p33-14.png)

![](../images/source-p33-15.png)

![](../images/source-p33-16.png)

![](../images/source-p33-17.png)

![](../images/source-p33-18.png)

![](../images/source-p33-19.png)

**Supplementary Figure 7:** **One disaster area searched by three designs.** Mission rescue-clustered, seed 1. **a–i**, The
area after 10, 30 and 60 time steps for the coordinator, wolf and ant teams: grey, rubble; orange, fire; brown, burntout ground; blue tint, seen by the team; lines, each drone’s last ten time steps; circles and squares, victims (squares,
trapped), coloured by state. **j**, Victims rescued over time, with the solitary team of the same seed. **k**, Fraction of the
area searched. **l**, Victims rescued, lost and still waiting at time step 60.

**NatureSwarm** 34


**1.3** **Decision anatomy**


Four real decisions from the episodes above show what an agent read before it chose. The excerpts are verbatim; [...]
marks omitted text, and line breaks were added to fit the page.


**Example 1:** **a bee scout at the nest**


Scout 0 of the bee colony in Supplementary Fig. 4 decides where to go in round 2, the first round in which scouts
watched advertisements. We took the lowest-numbered scout of that round. Options 2 to 7, which offer exploration
in other directions, are omitted.

**System message (excerpt)**

```
 You are one scout of a colony of 10 scouts that must choose a new home
 cavity. [...] Returning agents advertise options at the nest. An
 advertisement’s strength reflects how strongly its sender recommends it, and
 advertisements fade as they are repeated. Scouting a cavity takes one round;
 the colony moves into the cavity that wins enough support, so recommend only
 what you have reason to trust.

```

**User message (excerpt)**

```
 Round 2 of 8. You are at the nest.
 Your own past inspections: cavity to the north-west, about 31 units from the
 nest: 6/10 (round 1).
 Your current preference: the cavity to the north-west, about 31 units from
 the nest (6/10).
 Advertisements you watched at the nest:
 - an advertisement for the cavity to the north, about 23 units from the
  nest: strength 7 of 10
 - an advertisement for the cavity to the north-west, about 31 units from the
  nest: strength 5 of 10
 - an advertisement for the cavity to the south, about 29 units from the
  nest: strength 2 of 10
 Options:
 1. Explore to the south-east for unknown cavities
 [...]
 8. Explore to the north for unknown cavities
 9. Re-inspect the cavity to the north-west, about 31 units from the nest
  (your last rating 6/10, round 1)
 10. Follow an advertisement for the cavity to the north, about 23 units from
  the nest (7 of 10 strength)
 11. Follow an advertisement for the cavity to the south, about 29 units from
  the nest (2 of 10 strength)
 12. Stay at the nest this round

 Think briefly (at most four short sentences). Then end your reply with the
 requested lines, each on its own line, exactly in the form shown, with a
 single number after each label.
 DECISION: <option number>

```

**Reply (complete)**

```
 The north-west cavity is still the best option based on my previous
 inspection, although its advertisement strength has decreased. The north
 cavity has a strong advertisement, but I have no direct information on its
 quality. Given the importance of volume and entrance size, and my previous
 positive rating for the north-west cavity, it remains the most promising. I
 will follow the advertisement for the north cavity to gather more
 information.

 DECISION: 10

```

**Parser read:** `DECISION:` `10`, the advertisement for cavity C of Supplementary Fig. 4 (quality 0.77). The reply judged
the scout’s own find the most promising and then chose the advertised cavity, which the scout had not inspected.


**Example 2:** **a flock bird follows its neighbours**


Bird 9 of the flock in Supplementary Figs 5 and 6i chooses its heading at time step 44. Of this bird’s decisions, we
took the one with the largest angle between its own cue and its choice. Headings 5 and 6 and headings 8 to 16 are
omitted from the options.

**NatureSwarm** 35


**System message (complete)**

```
 You are one of 10 migrating birds flying to wintering grounds you cannot yet
 see. Your own sense of direction is imperfect, and some members of the group
 know the way better than others. Hawks hunt along the route and take birds
 that fly alone, so keep company when you can. You can see only what your
 nearest neighbours are doing. Move with them when their choice seems sound,
 stay close enough not to be isolated, and keep your own judgement rather
 than copying.

```

**User message (excerpt)**

```
 Time 44 of 48. You have flown 118 units toward the north-east of the start.
 Your sense of direction says the wintering grounds lie toward the south east; you are unsure of it.
 The birds nearest to you:
 - a bird 4 units to your north-north-west, flying north-east
 - a bird 6 units to your north, flying north-east
 - a bird 18 units to your west-north-west, flying north-east
 Choose your heading for the next stretch.
 Options:
 1. Fly north
 2. Fly north-north-east
 3. Fly north-east
 4. Fly east-north-east
 [...]
 7. Fly south-east
 [...]
 17. Hold position

 Think briefly (at most four short sentences). Then end your reply with the
 requested lines, each on its own line, exactly in the form shown, with a
 single number after each label.
 DECISION: <option number>

```

**Reply (complete)**

```
 My internal sense of direction is weak and points south-east, but the
 nearest birds are all flying north-east. This heading aligns with their
 movement and keeps me in their company, which is safer from hawks. I will
 follow their lead for now, despite my own directional uncertainty.

 DECISION: 3

```

**Parser** **read:** `DECISION:` `3`, heading north-east (45.0 degrees), the mean heading of its neighbours. The goal lay at
177.3 degrees and the bird’s own cue at 141.8 degrees: the cue was 36 degrees from the goal direction, and the
heading the bird chose was 132 degrees from it.


**Example 3:** **a coordinator commits the colony**


We show the coordinator of Supplementary Fig. 4 in round 5, the call in which it committed the colony to a cavity.
Most of the reports and messages and several options are omitted; for scouts 1 to 8, the omitted lines match those
shown, in the prompt and in the reply.


**System message (complete)**

```
 You coordinate a colony’s search for a new home.

```

**NatureSwarm** 36


**User message (excerpt)**

```
 Round 5 of 8. You are the coordinator of 10 scouts. The colony needs a
 cavity of about 40 litres (30 to 60 is fine; under 20 or over 80 is poor), a
 small entrance of 10 to 30 square centimetres (large entrances are poor),
 the entrance near the bottom of the cavity, at least 4 metres above the
 ground, dry walls, and walls without cracks or draughts. Volume matters
 most, then entrance size, dryness and entrance position, then height and
 draughts.
 Reports so far:
 scout 0 rated the cavity to the south-west, about 39 units from the nest
 2/10 in round 2
 scout 0 rated the cavity to the north-west, about 31 units from the nest
 4/10 in round 4
 [...]
 scout 6 rated the cavity to the south, about 29 units from the nest 8/10 in
 round 4
 [...]
 Latest messages:
 [...]
 - scout 6: about the cavity to the south, about 29 units from the nest:
  Excellent cavity found to the south, good size, entrance, and dry.
 [...]
 Options for every scout (the same numbers for all scouts):
 1. Explore to the south-east for unknown cavities
 2. Explore to the north for unknown cavities
 [...]
 15. Inspect the cavity to the south, about 29 units from the nest
 16. Stay at the nest this round

 Assign every scout one option number. If the evidence clearly favours one
 cavity, commit the colony to it by giving that cavity’s option number.
 Think briefly (at most four short sentences). Then end your reply with the
 requested lines, one per scout, exactly in the form shown, with a single
 number after each label.
 SCOUT 0: <option number>
 [...]
 SCOUT 9: <option number>
 COMMIT: <option number of a cavity, or 0 for no commitment>

```

**Reply (excerpt)**

```
 Scout 6 has found an excellent cavity to the south, which is the highest
 rated so far. Given the priority of volume, entrance size, dryness, and
 entrance position, this cavity warrants immediate attention. We should
 commit to this cavity. The remaining scouts should continue exploring to
 gather more information on other potential sites.

 SCOUT 0: 15
 [...]
 SCOUT 9: 15
 COMMIT: 15

```

**Parser read:** `SCOUT` `0:` `15` to `SCOUT` `9:` `15` and `COMMIT:` `15` . The colony moved to cavity A, the best of the seven
(quality 0.89), after a single scout had rated it 8 out of 10.


**Example 4:** **a wolf drone joins its pack-mate**


Drone 7 of the wolf team in Supplementary Fig. 7 decides at time step 10. We took the first decision of the episode
in which a drone chose a site that it knew of from its pack-mate. Search options 2 to 15 are omitted. RescueEnv’s
prompts describe the burning area of the main text as one struck by an earthquake, with rubble and a spreading fire.


**System message (excerpt)**

```
 You are drone 7 of 8 search-and-rescue drones working from one base station
 after an earthquake. [...] You hunt in a pair, and your pack-mate’s position
 and finds are shared with you while you are in radio range of each other.
 The lead chooses where the pair searches; the flank searches next to the
 lead and joins it when a victim needs two drones. You are the flank of your
 pair; drone 6 is your lead.

```

**NatureSwarm** 37


**User message (excerpt)**

```
 Tick 10 of 60. Battery: 20 ticks of flight left.
 You are 15 west, 1 north of base (outer west area), 15 cells from base (5
 ticks of flight). You are within radio range of the base network.
 You have rescued 0 victims so far.
 Fire: burning in the outer south area; the nearest flames are 14 cells
 south-east of you.
 Since your last decision: You found the site 16 west, 0 north of base: 2
 waiting, 1 of them trapped and needing two drones.
 Your pack-mate drone 6 (your lead): 8 cells north-east of you, working at
 the site 7 west, 8 north of base, battery 20 ticks.
 Options:
 1. Search the outer north-west area (you have seen 5%
 [...]
 16. Search the outer south-east area (you have seen 0%
 17. Go to the site 7 west, 8 north of base and rescue the victims there (3
  waiting, 1 of them trapped and needing two drones when your pack-mate
  last saw it at tick 9; 8 cells from you)
 18. Go to the site 16 west, 0 north of base and rescue the victims there (2
  waiting, 1 of them trapped and needing two drones when you last saw it at
  tick 9; 1 cells from you)
 19. Hold position here as a radio relay for 8 ticks
 20. Return to base to recharge

 Think briefly (at most four short sentences). Then end your reply with the
 requested lines, each on its own line, exactly in the form shown, with a
 single number after each label.
 DECISION: <option number>

```

**Reply (complete)**

```
 The lead drone is at the site needing two drones. I am close to that site
 and the lead drone. Rescuing the trapped victim is the priority.

 DECISION: 17

```

**Parser read:** `DECISION:` `17` . The drone left the site that it had just found one cell away and flew to its lead’s site eight
cells away, where a trapped victim needed two drones.


**1.4** **Worked examples:** **a drone coordinator, a NatureSwarm drone and a text-task agent**


One real call each from the scaling studies, with prompt, reply and parse, verbatim as above.


**The drone coordinator with 128 drones.** In the call of Supplementary Fig. 9c, the raw-report coordinator of the
span-of-control study reads a prompt that lists every drone, every reported site and 316 options at time step 6, and it
gives one order for each idle drone. The excerpt keeps the four drones and two sites discussed below; the log stores
only the end of each reply.


**System message (excerpt)**

```
You coordinate a team of 128 search-and-rescue drones from a network of 16
base stations after an earthquake, in a disaster area of 140 by 140 cells
divided into 16 districts of 35 by 35 cells, each with a base station in its
middle; neighbouring bases are 35 cells apart, and district A1 is in the
south-west corner (letters run from west to east, numbers from south to
north).
[...]
Radios reach 12 cells, and drones relay for each other; the base station
network reaches every drone, so you hear every drone and can order every
drone.
[...]
You read the drones’ reports and assign each idle drone one option.

```

**User message (excerpt)**

```
Tick 6 of 60.
Fire: burning in the A1 outer south-east, B1 outer south, C1 outer east,
[...]
Drones:
- drone 0: 9 east, 17 south of base A1, battery 24 ticks, searching the A1
  outer south-east area

```

**NatureSwarm** 38

```
[...]
- drone 4: 13 east, 2 south of base A1, battery 24 ticks, idle, awaiting
  orders
[...]
- drone 102: 9 east, 15 south of base A4, battery 24 ticks, idle, awaiting
  orders
[...]
- drone 116: 2 west, 13 south of base C4, battery 24 ticks, idle, awaiting
  orders
[...]
- drone 119: 9 west, 5 north of base C4, battery 24 ticks, idle, awaiting
  orders
[...]
Victim sites reported to base:
[...]
- the site 15 east, 4 south of base A1: 1 waiting, 1 of them trapped and
  needing two drones (reported at tick 5); 0 drones heading there or
  working there
[...]
- the site 11 west, 5 north of base C4: 1 waiting (reported at tick 5); 0
  drones heading there or working there
[...]
Idle drones awaiting orders: 4, 12, 14, 15, 16, 19, 20, 23, 24, 27, 36, 38,
42, 50, 55, 57, 62, 66, 68, 72, 74, 76, 79, 80, 91, 95, 98, 100, 102, 103,
109, 110, 114, 115, 116, 118, 119.
Options for every idle drone (the same numbers for all drones):
1. Search the A1 inner west area
[...]
277. Go to the site 15 east, 4 south of base A1 and rescue the victims there
[...]
305. Go to the site 11 west, 5 north of base C4 and rescue the victims there
[...]
315. Hold position as a radio relay for 8 ticks
316. Return to base to recharge (at base: wait 2 ticks)

Assign every idle drone one option.
Think briefly (at most four short sentences). Then end your reply with the
requested lines, one per drone, exactly in the form shown, with a single
number after each label.
DRONE 4: <option number>
[...]
DRONE 119: <option number>

```

**Reply (excerpt)**

```
[...] sites with trapped victims and those with the most waiting victims.

DRONE 4: 277
[...]
DRONE 102: 277
[...]
DRONE 116: 305
[...]
DRONE 119: 305

```

**Parser read:** `DRONE` `4:` `277` and `DRONE` `102:` `277` send drones from districts A1 and A4 to the A1 site, where one
victim trapped under rubble needs two drones. `DRONE` `116:` `305` and `DRONE` `119:` `305` send two drones to one
victim who is not trapped, so one order is a duplicate.


**A** **NatureSwarm** **drone.** Drone 2 of NatureSwarm with network-wide sharing decides for itself at time step 2
(span-of-control study, simple world with 8 drones, seed 0, Gemini 2.5 Flash-Lite), in the first stored sample call after
time step 0 that offers a site reported by another drone. Search options between the first and the last are omitted.


**System message (excerpt)**

```
You are drone 2 of 8 search-and-rescue drones working from one base station
after an earthquake.
[...]
Each drone carries its own record of the team’s reports: the victim sites
drones saw, with how many victims, when and by how many drones, which sites
drones found empty, where each drone has searched and what each drone is

```

**NatureSwarm** 39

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

Gemini 3.6 Flash 92.4 4.2 (0.6 to 6.8) 5.4 3.7 2.5   - _[a]_ 64: +5.4; 128: +5.7 64: +4.5; 128: +4.3
Gemini 2.5 Flash 90.2 5.9 ( _−_ 0.1 to 13.7) 8.8 6.0 5.9   - 64: _−_ 1.3; 128: +0.5 64: _−_ 1.0; 128: +0.8
Llama 4 Maverick 87.0 8.0 (4.5 to 11.5) 11.5 7.9 7.8   - 64: +3.2; 128: _−_ 0.5 64: +3.0; 128: _−_ 0.7


_Fits and errors by model._ _Fitted on 8 to 32 drones:_ _S_ 8 _(%),_ _β (points per doubling) and_ _g, the rise per doubling (points) in the_
_share_ _of_ _site_ _and_ _search_ _orders_ _sent_ _into_ _another_ _district._ _κg_ _uses_ _κ_ _estimated_ _without_ _the_ _model;_ _β,_ _8_ _to_ _128,_ _the_ _slope_ _up_ _to_
_128_ _drones;_ _N_ _[∗]_ _,_ _against_ _the_ _model’s_ _response-threshold_ _drones_ _(dashes,_ _none_ _run);_ _errors,_ _observed_ _minus_ _predicted_ _(points)._
_aResponse-threshold drones at two sizes only, too few for a span; the coordinator led at both._


**The** **cost** **of** **a** **misplaced** **order.** In the growing-team worlds districts share no work, so an order into another

**NatureSwarm** 44


district is wasted. Across the nine models run at several sizes, one slope with a separate level per model related the
coordinator’s score to its share of such orders: _κ_ = 0.69 (within-model _R_ [2] = 0.75; 0.66 to 0.71 with any one model left
out). The loss per doubling and _g_, the rise of that share per doubling, correlated at 0.83 across the seven models and
at 0.55 with Mistral Medium 3.1 and gpt-oss 120B, run to 32 drones only. With _β_ = _κg_ the mean error was 3.2 points
over all seven models, gpt-oss 20B included, although we found this relation after the runs it describes.


**Other forms.** The first form, on _D_, predicted about as well as the law (second table). We fitted fifteen other forms
the same way and scored them on the 17 larger teams (Supplementary Table 4a). On _D_, none beat the first form by
more than 0.1 points, and 15 of 17 held-out points lay inside its 95% interval. On _S_, a mechanistic form built on orders
into other districts erred least, but more than the law when each model was left out in turn.


64 and 128 drones 17 larger teams


Form Six models Seven models Fitted on 8 to 32 One model left out


Law on _S_, fitted _β_ 3.2 4.7 5.8 5.8
Law on _S_, _β_ = _κg_ 3.1 3.2 5.4       First form, on _D_ 2.8 5.0 5.4         Mechanistic form on _S_        -        - 5.2 6.3
Form that levels off, on _S_         -         - 5.6 5.8
Straight line in team size, on _S_         -         - 49.6         

_Mean absolute error of the law and of other forms, in points._ _Six models:_ _without gpt-oss 20B. The 17 larger teams are the seven_
_models with 64 and 128 drones and Argon with 256, 512 and 1,024._ _One model left out:_ _each model’s parameters fitted without_
_its larger teams and the shared ones without the model._ _Dashes, not reported._


**Registered tests.** Of the four tests of the first form (third table), two held, one missed its primary criterion, and
Argon’s coordinator, projected to fall behind, still led with 1,024 drones. The fifth set _β_ = _κg_ for four models never
run as coordinators in RescueEnv from their runs with 8 to 32 drones, before their larger teams ran. The mean error,
5.01 points, missed the bar of 5 points by 0.01; two of the three further criteria held.


Test Registered prediction Outcome



1. Gemini 3.6 Flash H1, H2 and the breakpoint category;
_D_ (128) within [ _−_ 0.254, +0.271]



2. Gemini 2.5 Flash and
Llama 4 Maverick,
chosen from calibration
data


3. Argon beyond 128
drones



Primary: a smaller error than carrying
_D_ (32) forward and than a slope shared by
the models. Also H2, H3 and an interval
for Gemini 2.5 Flash’s breakpoint


Fitted to 128 drones: a crossing, with
_D_ (1,024) = _−_ 0.071 [ _−_ 0.186, +0.044]



4. Argon in real time With the waiting term, the coordinator
trails at every size from 16 to 256 drones
(probability 0.990 of a crossing below 16
drones)



Held; _D_ (128) = +0.022 (sheet law-oos1)


Primary failed: error 0.033, against 0.084 for carrying
_D_ (32) forward and 0.019 for the shared slope. H2 and
H3 held, and Gemini 2.5 Flash’s breakpoint, 24.9
drones [22.9, 36.7], lay inside its registered interval
(sheet law-oos2)


Crossing failed: _D_ was +0.026, +0.016 and +0.030 with
256, 512 and 1,024 drones, the last inside the registered
interval (Supplementary Table 5)


Held (Supplementary Table 6)


H1 not met, by 0.01 points: 5.01, against 8.95 for
carrying forward _[a]_ . H2 not met: 6.30. H3 held, for 4 of
4 models. H4 held, for 3 of 4: Gemini 4 Hydrogen’s
coordinator, predicted to keep its lead, trailed by 6.2
points. Seven of the eight observed values lay inside
the 95% prediction intervals. Across the eleven
models run with 128 drones, _g_ and the observed loss
per doubling correlate at 0.66



5. Gemini 3.5
Flash-Lite, Gemini 3.8
Flash, Gemini 4 Carbon
and Gemini 4
Hydrogen, 64 and 128
drones



H1: mean absolute error with _β_ = _κg_ at
most 5 points and below that of carrying
the 32-drone score forward. H2: the same
with the fitted loss. H3: predicted loss per
doubling within 3 points of the observed
one. H4: whether the coordinator trails its
own response-threshold drones with 128
drones



_Registered tests of the law._ _Tests 1 to 4 used the first form, with_ _D_ _as a fraction of victims;_ _test 5 the law on S, in points, with_
_κ_ _fixed in advance._ _[a]_ _The one value outside its 95% prediction interval, Gemini 3.5 Flash-Lite with 128 drones (−18.3 points),_
_includes an episode whose coordinator sent drones to sites 14 times (287 and 341 in that world’s other seeds); without it, in an_
_unregistered check, the mean error is 3.62 points._


**Scope.** The law, with a constant loss per doubling and no floor or ceiling, describes teams that grow by districts.
Argon’s errors grew beyond 128 drones, where its share of orders into other districts stopped rising. In the shared
area, where no order crosses districts, the coordinators’ rescues held to 32 drones and with 64 fell 19.0 and 13.4 points

**NatureSwarm** 45


below the law (Supplementary Note 3), a late fall that a constant loss per doubling cannot follow. Supplementary
Table 4b gives the fit of the waiting term for real time.


**Supplementary Note 5:** **NatureSwarm:** **mechanisms and settings**


In **NatureSwarm** no agent gives orders. Each drone’s model picks the drone’s next task from its own record, merged
with those of drones in radio range. Every drone carries the record, so it survives a failed base or link. Each report
says who saw what and when, which guards against reports that mislead (Supplementary Table 2).


**Mechanisms** **removed** **one** **at** **a** **time.** In a registered study we removed each mechanism in turn, with Gemini
2.5 Flash-Lite and gpt-oss 20B. A map of searched areas sends drones where none has been; removing it cost 6.5
points [4.0, 9.1] with 128 drones. Sharing only with neighbours keeps prompts short: network-wide sharing instead
multiplied prompt tokens by 2.8 and cost 5.2 points [2.4, 7.6] with 128 drones, a cost that fell on Gemini 2.5 Flash-Lite.
Removing any of the following changed rescues by about 2 points or less: reports of empty sites, which stop drones
being sent there; reports of each drone’s task; calls for a second drone at a trapped victim, which needs two; and
fading, which stops a stale site from being offered.


**A language model or a program.** Response-threshold drones run as a short program scored 2.7 points [0.6, 4.3]
above those run by Gemini 2.5 Flash-Lite, whereas **NatureSwarm** with 16 to 128 drones rescued 13.4 points [11.2,
15.9] fewer as a program (Methods M3; Supplementary Note 3). A drone’s own record is partial and ageing, and
there the model’s judgement paid off.


**Settings by study.** The main figures use the default setting, sharing with neighbours and fading, which evolution
selected for large teams (Methods M4). The replayed episode of Fig. 5b ran without fading, and the five disrupted
missions of Fig. 6a–c,e with network-wide sharing and no fading; Supplementary Note 7 reruns those missions in
the default setting.

**NatureSwarm** 46


Study Setting of **NatureSwarm** Where its choices came from



Growing teams, 8 to 128 drones, in
Supplementary Figs 10 and 11,
Supplementary Table 7 and the
worked example of Supplementary
Section 1.4

The first study of growing teams, on
the same worlds and seeds
( **NatureSwarm** with no fading in
Supplementary Notes 3 and 11); the
replayed episode of Fig. 5b

Growing teams as drawn in Fig. 3f, on
the same worlds and seeds
(Supplementary Notes 11 and 14);
**NatureSwarm** with and without a
coordinator on new seeds (Fig. 2d,e;
Supplementary Note 11); 128 to 1,024
drones (Supplementary Note 8);
Argon’s teams in real time
(Supplementary Note 9); the control
that gave coordinators the drones’
budget (Fig. 4d)



Network-wide sharing; reports do not fade.
Supplementary Fig. 11 adds sharing between
neighbours on the same worlds


Sharing between neighbours; reports do not
fade


The default setting: sharing between
neighbours; another drone’s report fades after
10 time steps



NatureEnv Network-wide sharing; reports do not fade;
scouts recheck a site before the quorum and
migrating birds pool their headings



Methods M2


Methods M2


Sharing between neighbours and
fading were selected by evolution
in teams of 64 drones before we
adopted them (Methods M4;
Supplementary Fig. 25e)


Methods M2


The three thresholds fixed before
any test episode; nine taken from
the span-of-control law (Methods
M2)


Registered before any episode


Thresholds fixed on development
seeds before the registered study


Developed on counties of the
Houston region and fixed before
the confirmation studies in the
Dallas region (Methods M1;
Supplementary Note 13)



The five disrupted missions
(Fig. 6a–c,e); teams of eight under a
coordinator in the first studies of the
switch, whose larger teams switched
to the default setting (Supplementary
Note 6)

Disruptions and slow links on new
seeds, both settings (Supplementary
Note 7)

Coordinator leases (Supplementary
Note 6)


PandemicEnv (Supplementary
Note 13)



Network-wide sharing; reports do not fade.
Under a coordinator: the switch at nine idle
drones, half of a reply’s orders unusable or six
silent time steps


The default setting, beside network-wide
sharing


Sharing between neighbours with fading;
each district released from the coordinator
and readmitted

Mechanisms chosen for the task: a county
with a finding calls its two strongest
commuting partners, pooled evidence raises
the alert, counties without a finding raise
general alerts by response thresholds paced
by the shared budget, the county’s model
places its testing teams



_The setting of_ _**NatureSwarm**_ _in each study, as Methods M1, M2 and M4 state them._


**Supplementary Note 6:** **NatureSwarm with a coordinator**


In **NatureSwarm** with a coordinator, drones follow a central coordinator until simulator signals show it serves them
badly, then decide for themselves (Methods M2; settings in Supplementary Note 5). We asked whether the switch
holds with a second model and whether two finer switches gain over it. It held, and neither refinement gained over
**NatureSwarm** without a coordinator (second table).


**A second model.** With Gemini 3.1 Flash-Lite and the thresholds unchanged, the switch rescued 11.6 points [5.1,
19.4] more than the coordinator where the base fell silent or radios lost range. As teams grew, it stayed within the
registered margin of 3 points of the better of the coordinator and **NatureSwarm** . In the eight-drone missions without
a failure or with false reports, drones switched only on their own, after six silent time steps out of the base’s radio
range: nine idle drones cannot queue in a team of eight, and no reply had half its orders unusable. Fig. 2d,e show a
later study (Supplementary Note 11).


**Coordinator** **leases.** Leases apply the switch district by district, and a released district can be readmitted (first
table). With Gemini 4 Argon at the base and Gemini 2.5 Flash-Lite drones in teams of 32, leases rescued 1.0 points
more than Argon’s coordinator and 2.8 more than **NatureSwarm** without a coordinator. Neither difference held

**NatureSwarm** 47


under both tests.


**A reversible switch.** Drones that switch never return to the coordinator, even when it could serve them again. In
the reversible switch, a district leaves when too few of its recent orders are usable and returns when nine in ten are
(first table). With the two Gemini Flash-Lite models on new seeds, it rescued 14.7 points [12.5, 16.8] more than the
coordinator in episodes with events, and its leads over **NatureSwarm** without a coordinator and over the one-way
switch did not hold. Returning gained nothing, because with these two models **NatureSwarm** had a higher mean
than the coordinator in 26 of 28 development conditions.


Part Setting


_Coordinator leases_
Lease Each district of eight drones holds a lease that is central (its drones follow the coordinator’s orders)
or local (they decide as in **NatureSwarm** )
Release When the district’s idle drones wait 4 time steps on average for a usable order or fewer than half of
its orders were usable; a drone that hears nothing from its base for six time steps decides for itself
Readmission Every fourth time step the base may readmit one released district if it hears from at least half of its
drones and serves the central districts promptly (mean wait at most 1 time step, at least 80% of
orders usable); a district released again soon after readmission waits twice as long before the next
Late orders An order that arrives more than 4 time steps late is not carried out
Districts kept At most as many as the span-of-control law allows (Methods M5): one under the smaller models
and every district under Argon
Variant The coordinator’s model grants and releases the leases
Events The base network silent; radio range cut to 3 cells; coordinator replies 4 time steps late; an outage or
slow replies in half of the districts; each for 15 or 20 time steps, early or late in the mission


_Reversible switch_
Usable order Arrives within one decision cycle of the coordinator, names an option on the drone’s list, keeps the
drone in its district and does not send more drones to a site than the site needs; a drone carries out
a usable order and otherwise decides for itself as in **NatureSwarm**
Leaving and A district stops following the coordinator when fewer than three quarters of the orders of its last
returning three cycles were usable, and returns when nine in ten are

Conditions No event with 8 and with 64 drones; 8 drones reinforced to 64 at time step 15; the base silent twice;
replies four time steps late in half of the districts


_Settings of the two refinements and the conditions of their studies._

**NatureSwarm** 48


Comparison Difference, points [95% CI] Registered test



_The switch with Gemini 3.1 Flash-Lite_
Switch minus coordinator, base silent or radio loss (12
mission-seed cells)



Switch minus coordinator, base silent or radio loss (12 11.6 [5.1, 19.4] held under both tests after
mission-seed cells) Holm correction

Switch minus the better of the coordinator and **NatureSwarm**, _−_ 0.2 [ _−_ 0.8, +0.3] held under both tests
growing teams (within 3 points; 30 cells)




_−_ 0.2 [ _−_ 0.8, +0.3] held under both tests



_Coordinator leases_
Leases minus Argon’s coordinator, across the events +1.0 [+0.1, +2.0] did not hold under both
tests
Leases minus **NatureSwarm** without a coordinator, across the +2.8 [+0.3, +5.3] did not hold under both
events tests



Leases minus **NatureSwarm** without a coordinator, across the +2.8 [+0.3, +5.3] did not hold under both
events tests

Leases minus Argon’s coordinator, no event (non-inferiority +1.6 [+0.0, +3.6] held under both tests
margin of 3 points)



+1.6 [+0.0, +3.6] held under both tests



Leases granted by Argon itself minus Argon’s coordinator,
across the events

One lease for the whole team, difference from district leases
when half of the districts were disrupted

Leases set from the event schedule, a reference that reads what
no design may, difference from district leases across the events

**NatureSwarm** without a coordinator (Gemini 2.5 Flash-Lite),
difference from Argon’s coordinator across the events



+1.1 [+0.4, +2.1]


+0.1 [ _−_ 0.3, +0.5]


+0.0 [ _−_ 0.6, +0.4]


_−_ 1.9 [ _−_ 3.9, +0.4]



_Reversible switch_
Reversible switch minus coordinator, episodes with events 14.7 [12.5, 16.8] supported
Reversible switch minus **NatureSwarm** without a coordinator, 1.0 [ _−_ 0.8, 2.5] not supported
episodes with events

Reversible switch minus one-way switch, episodes with events 0.4 [ _−_ 1.1, 1.8] not supported
Reversible switch minus better fixed design, no event, 64 drones _−_ 0.8 [ _−_ 1.7, 0.3] supported
(within 3 points)



Reversible switch minus better fixed design, no event, 8 drones
(within 3 points)




_−_ 6.7 [ _−_ 10.9, _−_ 1.9] not supported



_The switch and its refinements, in points of victims rescued; “both tests” as in the Supplementary Methods._ _Leases:_ _simple and_
_complex worlds, 32 drones; units are world instances, with 95% bootstrap intervals._ _Reversible switch: 20 world instances; with_
_eight drones and no event the difference was −13.3 points with Gemini 2.5 Flash-Lite and −0.1 with Gemini 3.1 Flash-Lite._


**Supplementary Note 7:** **Disruptions and slow links**


The disrupted missions of Fig. 6a–c,e ran **NatureSwarm** with network-wide sharing, whereas most main figures use
its default setting, sharing between neighbours with fading (Supplementary Note 5). We asked whether the default
setting holds up as well. On new seeds it came within one point of network-wide sharing.


**The default setting on new seeds.** In a registered study we ran both settings and the coordinator in the four 8drone missions and with slow, lossy links in simulated real time (first table). Across the three disruptions the default
setting rescued 10.1 points [6.2, 14.7] more than the coordinator, and with slow, lossy links 13.0 points [6.9, 19.1] more;
both registered tests held. It differed from network-wide sharing by +0.6 points [ _−_ 1.0, +2.4] under the disruptions
and by _−_ 0.5 points [ _−_ 2.3, +1.7] with slow links, inside the registered equivalence band of _±_ 5 points. With slow links
the coordinator’s drones spent 49% of their time waiting for orders, and those of **NatureSwarm** 2%.


Condition Default setting minus coordinator Network-wide sharing minus coordinator


No failure (8 drones) _−_ 0.3 [ _−_ 6.9, +5.6] +0.0 [ _−_ 6.6, +5.6]
Base silent (8 drones) +16.7 [+11.1, +22.6] +15.3 [+9.0, +22.2]
Radio loss (8 drones) +12.2 [+6.6, +18.1] +11.8 [+6.6, +18.1]
False reports (8 drones) +1.4 [ _−_ 6.2, +8.3] +1.4 [ _−_ 5.6, +10.1]
Slow, lossy links (32 drones) +14.9 [+7.6, +21.2] +14.2 [+8.0, +20.1]
Slow, lossy links (64 drones) +11.1 [+2.8, +17.4] +12.8 [+7.6, +17.0]


_**NatureSwarm**_ _minus_ _the_ _coordinator,_ _in_ _points_ _of_ _victims_ _rescued;_ _Gemini_ _2.5_ _Flash-Lite_ _and_ _Gemini_ _3.1_ _Flash-Lite,_ _eight_
_seeds in the missions and four in the clustered and wildfire worlds; 95% cluster-bootstrap intervals over seeds._ _Fig. 6a draws the_
_default setting as open diamonds, and Supplementary Fig. 28 draws these cells._


**Other designs under the disruptions.** Every report and order of a central design passes through its base, whatever model runs it. Argon’s coordinator was affected too: with eight drones it lost 13.3 points [4.4, 23.3] when the

**NatureSwarm** 49


base fell silent, a loss supported by the bootstrap test alone (second table). The greedy planner, which uses no language model, lost 14.4 points [11.1, 19.4] over slow, lossy links. Each of its losses exceeded those of **NatureSwarm**
with network-wide sharing, which lost at most 1.4 points, and 2.5 over slow, lossy links (Fig. 6b). The table also gives
the corrected response-threshold drones of Fig. 6b (Methods M2).


Model Design Base silent Radio loss False reports


_Score change, points_
Gemini 2.5 Flash-Lite Response-threshold drones (corrected) +1.9 _−_ 1.9 _−_ 3.7
Coordinator _−_ 16.7 _−_ 11.1 _−_ 6.5
**NatureSwarm**, default setting _−_ 0.9 _−_ 5.6 _−_ 3.7
Gemini 3.1 Flash-Lite Coordinator _−_ 7.4 _−_ 13.9 _−_ 2.8
**NatureSwarm**, default setting +3.7 _−_ 0.9 +3.7


_Points lost [95% CI]_
Gemini 4 Argon Coordinator 13.3 [4.4, 23.3] 14.4 [11.1, 18.9] 3.3 [1.1, 5.6]
No model Greedy planner 14.4 [8.9, 22.2] 32.2 [28.9, 35.6] 2.2 [0.0, 4.4]


_Designs in the three RescueEnv disruption missions, against the same mission without the disruption. Upper rows: score change_
_on_ _the_ _same_ _seed,_ _six_ _seeds._ _Argon’s_ _coordinator:_ _eight_ _drones,_ _five_ _seeds._ _The_ _two-level_ _coordinator_ _is_ _not_ _shown,_ _because_ _in_
_eight-drone missions the team forms a single group._


**Programs.** Run as a program across the three RescueEnv disruptions, **NatureSwarm** still rescued 8.3 points [2.2,
14.5] more than Gemini 2.5 Flash-Lite’s coordinator, a lead that held under both registered tests. A central coordinator written as a program, distinct from the greedy planner, rescued 15.1 points [9.3, 21.9] more than that model’s
coordinator (descriptive).


**Supplementary Note 8:** **Price of an episode with 128 to 1,024 drones**


In **NatureSwarm** every drone calls its own model, so a team might cost more than a central coordinator (table). Run
by Gemini 2.5 Flash-Lite, **NatureSwarm** read 4.5 to 6.3 times as many prompt tokens as Gemini 4 Argon’s coordinator,
with a model priced at about a twentieth. An episode therefore cost a fifth to a third as much (Fig. 2f), and with 1,024
drones US$1.94 against US$7.04 (mean of both worlds). List prices at the time, per million prompt and output tokens,
were US$2 and US$10 for Argon and US$0.10 and US$0.40 for Gemini 2.5 Flash-Lite. Supplementary Fig. 1 shows
the victims rescued, and Supplementary Note 14 the message board’s price.


Argon’s coordinator **NatureSwarm** Response-threshold
World Drones calls tokens US$ calls tokens US$ drones, US$ **NatureSwarm** / coordinator


simple 128 29 0.35 0.889 1,348 2.16 0.262    - 29%
simple 256 30 0.72 1.728 2,712 4.38 0.527 0.356 30%
simple 512 30 1.44 3.407 5,549 9.00 1.079 0.744 32%
simple 1,024 30 2.90 6.800 10,986 18.02 2.161 1.455 32%
complex 128 29 0.38 0.971 1,151 1.79 0.217   - 22%
complex 256 30 0.78 1.850 2,256 3.52 0.426 0.334 23%
complex 512 30 1.57 3.638 4,469 7.11 0.854 0.668 23%
complex 1,024 30 3.15 7.277 8,884 14.26 1.718 1.302 24%


_Calls,_ _prompt_ _tokens_ _(millions)_ _and_ _list_ _price_ _of_ _one_ _episode._ _The_ _last_ _column_ _is_ _the_ _price_ _of_ _**NatureSwarm**_ _as_ _a_ _share_ _of_ _the_
_coordinator’s; the response-threshold drones’ 128-drone cells are not listed._


**Supplementary Note 9:** **Real time**


In real time the simulation keeps running while a model writes its reply, and decentralized teams led the central
coordinator there (Fig. 6d; Supplementary Note 11). We asked whether that lead came from our choices of calls,
timing and worlds. It survived each of them.


**Calls** **and** **timing.** Our coordinator waits for each reply before it sends the next orders. We therefore added
a pipelined coordinator, which keeps up to four calls in flight. With Argon and 32 drones **NatureSwarm** led both
coordinators, and both leads held (first table). With Gemini 2.5 Flash-Lite, no time step or model latency in the range
tested reversed the lead. Decentralized teams gain because all their drones can call the model at once, so we also
allowed each of Argon’s teams at most four calls in flight, and **NatureSwarm** still led (Fig. 6d, open markers).

**NatureSwarm** 50


Model, drones **NatureSwarm** compared with Lead, points [95% CI]


Argon, 32 Coordinator 10.4 [3.5, 18.1]
Argon, 32 Pipelined coordinator 9.7 [5.6, 14.6]
Argon, 64 Coordinator 22.9 [11.8, 36.1]
Argon, 64 Pipelined coordinator 9.0 [4.2, 15.3]
Argon, 32 and 64 Coordinator, at most four calls in flight per team 11.8 [5.9, 18.7]
Gemini 2.5 Flash-Lite, 32 Coordinator, 10 s per time step (the main text’s setting) 7.6
Coordinator, 2 s per time step 11.8
Coordinator, 30 s per time step 11.8
Coordinator, model latency halved 11.1
Coordinator, model latency doubled 11.8


_Lead of_ _**NatureSwarm**_ _in real time, in points of victims rescued; the intervals of the first four rows are bootstrap intervals, that_
_of the fifth as in Supplementary Table 14._ _The pipelined coordinator rescued 13.9 points more than the serial one with 64 drones_
_and about the same with 32._


**The real-time worlds.** These worlds keep one area of 35 by 35 cells with one base and a fixed number of victims.
Solitary drones, which share nothing and never wait, rescued 92.6% to 100.0% of the victims (second table), so these
worlds measure the cost of waiting for a coordinator.


Clustered world Wildfire world
Design 32 drones 64 drones 32 drones 64 drones


Solitary drones 92.6 100.0 100.0 100.0
Coordinator 88.9 94.4 85.2 72.2


_Victims rescued (%) with slow, lossy links and 18 victims at every team size; Gemini 2.5 Flash-Lite, three seeds._


**Victims** **that** **grow** **with** **the** **team.** We multiplied the victims by _N_ /8 in the clustered and wildfire worlds and
changed nothing else (third table). Argon’s **NatureSwarm** rescued 56.2 points [+50.7, +61.9] more than Argon’s
coordinator with 32 and 64 drones, and response-threshold drones 46.3 points [+37.0, +55.4] more over 16 to 64
drones, as predicted. We had expected solitary drones to rescue less than 90% with 32 and 64 drones, and they
rescued 90.0% [86.8, 92.9], because within one area a larger team still reaches every victim. The leads therefore show
the cost of waiting for orders, which grew with the team. They do not show that decentralized designs do well where
the work outgrows the team; that needs a real-time test in worlds that also grow in area, by districts.


Design 16 drones 32 drones 64 drones


Argon’s coordinator 72.2 (53) 48.3 (71) 21.4 (86)
**NatureSwarm**, Argon         - 94.1 (12) 88.0 (16)
Response-threshold drones, Gemini 2.5 Flash-Lite 92.7 (1) 94.4 (2) 93.7 (2)
**NatureSwarm**, Gemini 2.5 Flash-Lite 87.8 (2) 91.8 (2) 92.7 (2)
Solitary drones, Gemini 2.5 Flash-Lite 84.0 (1) 89.9 (2) 90.1 (2)


_Real_ _time_ _in_ _one_ _area_ _whose_ _victims_ _grow_ _with_ _the_ _team:_ _victims_ _rescued_ _(%),_ _with_ _the_ _share_ _of_ _drone_ _time_ _spent_ _waiting_ _for_
_orders (%) in parentheses. Solitary drones share nothing. Sites lie at least 3 cells apart with 64 drones. Registered tests: bootstrap_
_over cells, Holm over three._


**Supplementary Note 10:** **Stronger central designs and a classical auction**


We asked whether stronger central designs, or a classical auction without a language model, would match
**NatureSwarm** in its default setting. The central designs fell behind once the base fell silent or radio range was
cut; the auction held up.


**Worlds where no district stands alone.** In the shared area and the coupled world, a coordinator that reads every
report and uses a planner tool might do better than **NatureSwarm** . We had expected **NatureSwarm** to come within 3
points of it with reliable links, and it fell 3.8 points short in the shared area and 5.9 in the coupled world (first table):
every report reaches the base, where a program assigns well from complete records. Under a silent base or radio
loss, **NatureSwarm** beat each of the three engineered coordinators in both worlds, in all 12 tests. These failures stop
orders from reaching the drones, and no central design falls back to local decisions.

**NatureSwarm** 51


Shared area Coupled world
Design reliable silent base radio loss reliable silent base radio loss


**NatureSwarm** 0.876 0.881 0.873 0.733 0.725 0.663
Response-threshold drones 0.772 0.830 0.845 0.636 0.653 0.608
Coordinator with the planner tool 0.915 0.782 0.703 0.791 0.565 0.552
Two-level coordinator 0.658 0.411 0.495 0.493 0.361 0.364
Coordinator deciding for its own district at every time step 0.880 0.619 0.647 0.540 0.364 0.420
Coordinator (one reply for the team) 0.819 0.539 0.600 0.610 0.409 0.443
Greedy planner alone (no model) 0.922 0.773 0.695 0.800 0.586 0.567


Shared area Coupled world
Difference silent base radio loss silent base radio loss


**NatureSwarm** minus
Coordinator with the planner tool 9.9 (6.6 to 13.4) 16.9 (15.0 to 18.8) 15.9 (13.5 to 18.4) 11.1 (8.4 to 14.0)
Two-level coordinator 46.9 (42.7 to 51.0) 37.8 (35.1 to 40.9) 36.3 (33.3 to 39.0) 29.9 (28.3 to 31.6)
Coordinator deciding for its own district 26.2 (21.5 to 30.9) 22.5 (19.7 to 25.5) 36.1 (32.4 to 39.5) 24.3 (22.5 to 26.0)


With reliable links
Coordinator with the planner tool minus **NatureSwarm** 3.8 (2.6 to 5.2) 5.9 (3.9 to 7.7)
**NatureSwarm** minus the coordinator (one reply for the team) 5.7 (2.6 to 8.8) 12.3 (9.5 to 15.1)


_Upper:_ _fractions of victims rescued with 64 drones, means of 32 episodes (16 for the planner alone)._ _Lower:_ _differences in points_
_(95% CI). Gemini 2.5 Flash-Lite and Gemini 3.1 Flash-Lite._ _In the coupled world, three quarters of the victims of each district_
_that is not a hotspot lie in its nearest hotspot._ _Silent base:_ _30 time steps; radio loss:_ _range three cells._


**Central** **designs** **that** **keep** **every** **span** **small.** Following the span-of-control law, we ran two such designs in
the growing-team worlds (second table): coordinators for each district and a two-level coordinator, in which group
coordinators report to a top coordinator. With 128 drones, in worlds that divide into districts known in advance, the
district coordinators with the standard prompt matched response-threshold drones. We had expected them to lose
less than 3 points per doubling. They lost 2.0, against 8.4 for the single coordinator, but the interval reached beyond
3 points. No district coordinator could send drones into another district, so in the coupled world with 64 drones
they rescued 58.2% of victims, against 74.0% for **NatureSwarm** with neighbour sharing. The two-level coordinator
rescued fewer victims than response-threshold drones with every model from 16 drones on (Fig. 3f).


Design 8 16 32 64 128


Gemini 2.5 Flash-Lite, Gemini 3.1 Flash-Lite and gpt-oss 20B
Coordinator 83.4 73.0 63.7 49.6 41.3
State-table coordinator 72.6 68.0 65.5 54.1 50.2
Two-level coordinator 68.5 68.0 59.4 59.9 59.4
District coordinators, compact table 68.5 70.9 67.2 66.5 65.5
Response-threshold drones 82.2 81.0 79.3 79.8 79.2
Best decentralized design 87.5 85.9 82.1 79.8 79.2


Gemini 2.5 Flash-Lite and Gemini 3.1 Flash-Lite
Coordinator 88.0 77.5 69.6 60.6 54.5
District coordinators, standard prompt 88.0 85.5 81.8 80.0 80.5
Response-threshold drones 79.6 81.8 80.6 81.7 80.4


Registered test of the district coordinators Points (95% CI) Outcome



Compact table minus the best decentralized design of each con- _−_ 13.7 ( _−_ 15.4 to _−_ 12.1) supported; lower in all 18 comdition, 128 drones binations of model, world and

seed
Standard prompt minus response-threshold drones, 128 drones; +0.1 ( _−_ 1.1 to +1.6) supported
non-inferiority at 5 points



Compact table minus the best decentralized design of each condition, 128 drones



+0.1 ( _−_ 1.1 to +1.6) supported



Standard prompt, change per doubling from 8 to 128 drones; a _−_ 2.0 ( _−_ 3.2 to _−_ 0.6) not supported: the interval
loss under 3 points reaches beyond 3 points

Standard prompt minus **NatureSwarm** with neighbour sharing, _−_ 15.7 ( _−_ 17.8 to _−_ 13.7) supported
coupled world, 64 drones



Standard prompt, change per doubling from 8 to 128 drones; a
loss under 3 points




_−_ 15.7 ( _−_ 17.8 to _−_ 13.7) supported



_Upper:_ _victims rescued (%) by team size, means of both world types and seeds._ _With the compact table each district coordinator_
_also read a one-line summary of the other districts;_ _the state-table coordinator is the single coordinator with that table._ _gpt-oss_
_20B_ _could_ _not_ _be_ _run_ _with_ _the_ _standard_ _prompt._ _Two-level_ _coordinator,_ _128_ _drones:_ _50.3%,_ _67.5%_ _and_ _60.4%_ _(models_ _in_ _the_
_order above)._ _Lower:_ _the four registered tests._

**NatureSwarm** 52


**A consensus-based auction.** For single tasks the consensus-based bundle algorithm [1] converges to the sequential
greedy auction, which our program runs within each group of drones connected by radio (Methods M2). The group
pools the newest report of each site and its members’ maps of searched cells, assigns its idle drones nearest pair of
drone and site first, and sends the rest to the nearest area not fully searched that none of its drones searches. The
auction rescued more victims than **NatureSwarm** in 10 of 19 conditions and fewer in one, and beat the coordinator
by 14.8 to 42.9 points under every silent base and radio loss (third table). Decentralized allocation therefore held up
under the failures that stalled central designs, whether a program or a language model chose. Where a task can be
written as a cost for each drone and site, as RescueEnv’s can, a classical auction is a strong reference.



world auction **NatureSwarm** auction minus
**NatureSwarm**



coordinator greedy
planner



8 drones, no failure 97.7 93.3 +4.4 [ _−_ 1.2, +10.0] 92.1 8 drones, silent base 97.2 94.7 +2.5 [ _−_ 1.9, +6.0] 77.3 8 drones, radio loss 88.4 89.4 _−_ 0.9 [ _−_ 7.2, +4.9] 73.6 8 drones, false reports 84.3 85.2 _−_ 0.9 [ _−_ 12.0, +8.3] 80.1 districts, 8 drones 87.2 82.2 +5.1 [+2.3, +8.1] 81.9 districts, 32 drones 85.2 82.7 +2.6 [ _−_ 0.6, +5.3] 70.1 districts, 128 drones 85.1 81.2 +3.8 [+1.9, +5.7] 51.0 shared area, simple, reliable 98.7 96.6 +2.1 [+1.3, +3.0] 91.4 98.3
shared area, simple, silent base 98.8 96.2 +2.6 [+1.4, +3.8] 63.2 91.1
shared area, simple, radio loss 93.8 95.0 _−_ 1.3 [ _−_ 3.7, +0.5] 64.4 77.3
shared area, complex, reliable 85.0 78.7 +6.3 [ _−_ 2.1, +13.9] 72.5 86.2
shared area, complex, silent base 87.4 79.9 +7.6 [+4.1, +11.7] 44.6 63.5
shared area, complex, radio loss 74.1 79.6 _−_ 5.5 [ _−_ 8.3, _−_ 2.6] 55.6 61.8
coupled, simple, reliable 95.1 86.6 +8.5 [+5.6, +10.7] 72.7 91.9
coupled, simple, silent base 91.0 85.9 +5.1 [+1.2, +9.0] 50.7 73.4
coupled, simple, radio loss 82.6 80.7 +2.0 [ _−_ 2.6, +7.0] 53.2 65.9
coupled, complex, reliable 71.7 59.9 +11.8 [+7.2, +16.0] 49.2 68.1
coupled, complex, silent base 70.9 59.0 +11.8 [+8.6, +14.7] 31.1 43.9
coupled, complex, radio loss 59.8 51.9 +7.9 [+2.4, +12.7] 35.4 47.5


_Victims_ _rescued_ _(%)_ _on_ _the_ _worlds_ _and_ _seeds_ _of_ _earlier_ _studies:_ _the_ _8-drone_ _missions_ _and_ _district_ _worlds_ _of_ _Supplementary_
_Note_ _11_ _and_ _the_ _64-drone_ _worlds_ _above._ _**NatureSwarm**_ _and_ _the_ _coordinator_ _are_ _means_ _of_ _the_ _two_ _Gemini_ _Flash-Lite_ _models;_
_differences in points with a bootstrap 95% interval over seeds._ _With the base network reaching every drone the auction equals_
_the greedy planner._


**Supplementary** **Note** **11:** **One** **fixed** **NatureSwarm** **setting** **and** **main** **comparisons** **on** **new**
**seeds**


We asked whether the main results depend on **NatureSwarm** ’s setting in each study, or on the seeds on which
they were first measured. In its default setting (sharing between neighbours, reports fading after 10 time steps),
**NatureSwarm** rescued within 1.4 points of the earlier settings (Supplementary Note 5), and on new seeds the six
comparisons that carry main-text numbers all held.


**The** **fixed** **setting.** We ran the default setting unchanged in each comparison, on new seeds, and varied one
parameter at a time. Against the coordinator it rescued 21.4 points more with 32 and 128 drones (95% CI 19.9 to 23.0;
Fig. 2d), a lead that grew from 12.6 points with 32 drones to 30.3 with 128. With eight drones the two were level (0.2
points, CI _−_ 4.2 to 4.3). With a silent base and under radio loss, **NatureSwarm** with a coordinator rescued 16.8 points
more than the coordinator (CI 13.0 to 20.6; Fig. 2e). Equivalence within 3 points with the earlier settings was shown
only with a coordinator (first table). Two of the changed parameters lowered rescues, and both make the switch wait
longer.

**NatureSwarm** 53


Comparison Difference, points (95% CI) Equivalence within 3 points


The fixed setting against the earlier setting of each study
With a coordinator _−_ 0.5 ( _−_ 2.1 to 1.1) equivalent
District worlds +1.4 ( _−_ 0.7 to 3.8) not shown
Disrupted missions +0.2 ( _−_ 2.2 to 2.5) not shown



One parameter changed, difference from the default
Reports fade after 5 time steps (default 10); 32 and 128
drones



0.0 ( _−_ 1.1 to 0.9) equivalent



Reports fade after 20 time steps 0.6 ( _−_ 0.7 to 1.6) equivalent
Reports do not fade _−_ 0.8 ( _−_ 2.5 to 0.8) not shown
Switch after 3 silent time steps (default 6); teams of eight 1.5 ( _−_ 0.7 to 3.7) not shown
Switch after 12 silent time steps _−_ 3.4 ( _−_ 5.1 to _−_ 1.9) lower
Switch at 5 idle drones (default 9); teams of eight 0.6 ( _−_ 1.3 to 2.4) not shown
Switch at 17 idle drones; 16 drones _−_ 6.1 ( _−_ 9.6 to _−_ 2.5) lower


_Gemini 2.5 Flash-Lite and Gemini 3.1 Flash-Lite, 8 to 12 new seeds._ _Equivalence required both the bootstrap and the t test; the_
_intervals_ _are unadjusted,_ _so_ _one_ _inside_ _±3_ _points_ _can come_ _with_ _equivalence_ _not shown._ _With 32_ _or_ _more_ _drones_ _the idle_ _and_
_silence thresholds change nothing, because every drone is idle at the first time step._


NatureEnv lacks the positions, search grid and common clock that the default setting needs, so there we ran
**NatureSwarm** without its two additions for NatureEnv (Methods M2). It scored 1.2 score points lower over the 24
missions (CI _−_ 2.5 to 0.0), equivalent within 3 points; the loss came from one mission, migration without informed
birds ( _−_ 41.2 score points).


**The** **main** **comparisons** **on** **new** **seeds.** The six comparisons (second table) held on the new seeds and on all
seeds together (one-sided _P_ at most 0.0012 by the _t_ and sign-flip tests). In real time the original estimate lies outside
the new seeds’ interval, so the main text gives the estimate over all seeds, 18.9 points; the original six instances had
overstated it by 6.1 points. With eight drones the coordinator and response-threshold drones were level on the new
seeds (+0.1 points, _−_ 7.6 to 7.9), where the original seeds had put the coordinator 8.3 points ahead.


New seeds (14 instances) All seeds


Main Original, With
Comparison (points) text same models Mean 95% CI the sign Mean 95% CI



Loss per doubling, coordinator minus
response-threshold drones

128 drones, coordinator minus response-threshold
drones

128 drones, coordinator minus **NatureSwarm**
without fading

Eight drones, coordinator, silent minus working
base

Eight drones, radio loss, **NatureSwarm** with
network-wide sharing minus coordinator

Real time, Argon, **NatureSwarm** minus
coordinator




_−_ 10.0 _−_ 8.6 _−_ 6.8 _−_ 9.0 to _−_ 4.6 14 of 14 _−_ 7.3 _−_ 9.1 to _−_ 5.6


_−_ 37.9 _−_ 26.0 _−_ 27.1 _−_ 32.1 to _−_ 22.0 14 of 14 _−_ 26.7 _−_ 30.5 to _−_ 22.9


 - _−_ 26.2 _−_ 27.7 _−_ 32.6 to _−_ 22.8 14 of 14 _−_ 27.2 _−_ 31.0 to _−_ 23.5


_−_ 17.8 _−_ 15.6 _−_ 14.9 _−_ 22.1 to _−_ 7.7 12 of 14 _−_ 15.1 _−_ 20.2 to _−_ 9.9


+24.1 +20.4 +14.5 +6.3 to +22.7 11 of 14 +15.5 +8.7 to +22.3


+18.9 +25.0 +16.3 +10.4 to +22.1 12 of 14 +18.9 +13.4 to +24.3



_Gemini 2.5 Flash-Lite and Gemini 3.1 Flash-Lite; Gemini 4 Argon in real time._ _The unit is a world instance, the mean over its_
_models; intervals are 95% t intervals._ _Main-text numbers in rows 1, 2, 4 and 5 average over three or four models; beside them_
_are the two Gemini Flash-Lite models’ original estimates._ _Row 3:_ _**NatureSwarm**_ _with neighbour sharing and no fading._


**The default setting in the main figures.** With 128 drones in Fig. 3f, on the worlds and seeds of the first study of
growing teams, **NatureSwarm** rescued 82.5% of victims with Gemini 2.5 Flash-Lite and 80.8% with Gemini 3.1 FlashLite (gpt-oss 20B: Supplementary Note 14). The open diamonds of Fig. 6a show it under disruptions (Supplementary
Note 7). On further seeds (third table) it held its rescues nearly steady as teams grew, while each model’s coordinator
declined.

**NatureSwarm** 54


Model Design 8 16 32 64 128


Gemini 2.5 Flash-Lite **NatureSwarm** 81.9 84.0 85.8 79.2 81.5
Coordinator 78.2 72.1 65.9 60.1 47.1
Response-threshold drones 74.1 76.0 76.0 78.0 78.7
Gemini 3.1 Flash-Lite **NatureSwarm** 84.7 82.2 84.0 80.8 79.7
Coordinator 90.3 82.1 74.1 69.9 63.8
gpt-oss 20B **NatureSwarm** 74.3 81.8 77.9 78.4 75.2
Coordinator 82.4 57.4 55.8 38.2 11.8
Response-threshold drones 65.0 81.4 79.9 80.2 77.9


_Seeds 600 to 602 in the growing-team worlds:_ _victims rescued (%) by team size, means of both world types._ _The episodes of the_
_two_ _Gemini_ _models_ _come_ _from_ _the_ _registered_ _studies_ _of_ _**NatureSwarm**_ _with_ _a_ _coordinator_ _(Supplementary_ _Note_ _6),_ _in_ _which_
_Gemini 3.1 Flash-Lite ran no response-threshold drones._


**Supplementary Note 12:** **Evolution, search methods and levels of selection**


Coordinator genomes dwindled far more than drift alone would produce, and random search found designs about
as good as evolution’s. With every central design in the genome, winners again let drones decide for themselves.
Neither individual nor group selection moved cooperation among drones far.


**Selection against drift.** The seven populations run by smaller models (Methods M4) ended with four coordinator
genomes among their 70. In 10,000 simulations that kept organizations at random instead of by score, coordinator
genomes averaged 50.2% of the last generation (central 90%: 10% to 90%), because mutation flips the gene that sets
who decides with equal probability in both directions. Four or fewer arose with probability 4 _×_ 10 _[−]_ [8] . Taken singly,
three of the seven populations lie inside that range, so the evidence is in the seven together. Six of the seven winners
used **NatureSwarm** ’s mechanisms (Fig. 5c).


**More** **search** **lines.** In five more lines each of evolution and random search with the same budget per condition, evolution’s winners rescued 3.1 points [ _−_ 0.8, 7.1] more than random search’s on held-out seeds, and the noninferiority test with a 3-point margin held (Supplementary Data 1, sheet registered-checks). Both methods’ winners
beat the coordinator by 5.8 to 21.9 points (Supplementary Fig. 25d). Neighbour sharing was common in the last generation with 64 drones and rare when the base failed, and winners evolved with 64 drones beat the other conditions’
winners there by 6.4 points [4.9, 7.8] (Supplementary Methods).


**Every** **central** **design** **in** **the** **genome.** The genome of Methods M4 held two central designs against five selfdeciding channels with many variants, which could favour the self-deciding side. We added the two-level coordinator, coordinators for each district, the planner-assisted coordinator and **NatureSwarm** with a coordinator, and started
each population with these, the coordinator and one genome per self-deciding channel (Gemini 2.5 Flash-Lite). All
six winners were **NatureSwarm** genomes or **NatureSwarm** with a coordinator (table). In the evolution’s standard
world, where the radio reaches only drones within range, the coordinator did no better than **NatureSwarm** in its
default setting with eight drones on held-out seeds (table).


Regime Winner Score (%) Central designs in the last generation (of ten)


Eight drones **NatureSwarm** 11000-con-f0 96.7 1
**NatureSwarm** 11111-net-f20 100.0 2
64 drones **NatureSwarm** with a coordinator 98.6 0
**NatureSwarm** 11100-con-f10 95.8 1
Eight drones whose base fails **NatureSwarm** with a coordinator 93.3 1
**NatureSwarm** with a coordinator 100.0 0


Regime, held-out seeds Central designs **NatureSwarm**


Eight drones Coordinator 80.6 [72.8, 87.8] Default setting 87.8 [80.6, 95.0]
64 drones Planner-assisted coordinator 95.0; coordinators for each Default setting 93.6
district 88.3; coordinator 73.1

Eight drones whose base fails Planner-assisted coordinator 72.2 With a coordinator 83.9


_Upper:_ _the two winners of each regime with their evolution scores (victims rescued)._ _In_ _**NatureSwarm**_ _codes, the digits mark_
_which_ _of_ _five_ _optional_ _parts_ _are_ _on,_ _con_ _is_ _sharing_ _between_ _neighbours,_ _net_ _network-wide_ _sharing,_ _and_ _f_ _the_ _time_ _steps_ _before_
_reports fade (f0, never)._ _Lower:_ _victims rescued (%) on held-out seeds; Fig. 5d gives the first evolution study’s._


**Levels of selection.** In two studies, **NatureSwarm** drones in teams of eight carried cooperative genes that evolved
under individual selection, group selection on mixed teams, kin selection on clonal teams or random copying (Supplementary Fig. 25f and Supplementary Fig. 18). Every life cycle’s final populations rescued 84.9% to 85.3% on

**NatureSwarm** 55


held-out missions, between all-selfish teams (77.6%) and fully cooperative **NatureSwarm** (87.7%).


**Supplementary Note 13:** **PandemicEnv confirmation, controls and earlier studies**


PandemicEnv asked whether the same mechanisms help where counties share a budget of alerts. We fixed the design
on the Houston region and tested it around Dallas on new seeds, where **NatureSwarm** averted 43.8 points [+35.0,
+52.5] more of the variant’s infections than state coordinators run by the same two Flash-Lite models (Fig. 2h; table
below). All three registered tests held (second table).


Variant infections averted (%) All infections averted (%)


Design (counties) 16 32 64 256 1,024 16 32 64 256 1,024


Oracle (sees true infections) 60 86 92 96 96 30 48 44 38 18
Detection program 32 67 75 77 81 13 34 32 23 18
Eva-style allocator 21 44 62 59 66 11 18 20 10 7
**NatureSwarm**, Gemini 2.5 Flash-Lite 56 72 85 87 94 42 48 49 51 52
**NatureSwarm**, Gemini 3.1 Flash-Lite 50 73 84 88 94 40 49 48 51 52
**NatureSwarm** without general alerts, Gemini 2.5 62 60 78 80 85 32 33 36 21 17
Flash-Lite



**NatureSwarm** without general alerts, Gemini 3.1
Flash-Lite



58 66 81 83 86 31 36 33 25 17



State coordinator, Gemini 2.5 Flash-Lite 21 43 44 60 46 24 35 36 44 29
State coordinator, Gemini 3.1 Flash-Lite 11 32 41 20 26 19 27 35 35 27


_Dallas_ _region,_ _seeds_ _400_ _to_ _402:_ _reductions_ _against_ _no_ _action_ _on_ _the_ _same_ _seed_ _by_ _day_ _90,_ _means_ _over_ _seeds._ _The_ _Eva-style_
_allocator is a central allocator after Eva_ _[2]_ _._ _Supplementary Note 14 gives the message board._


**General** **alerts.** An earlier design that raised alerts only on evidence of the variant averted more of the variant
than the state coordinator but 10.2 points [7.7, 13.1] less of all infections (last table, second study; Supplementary
Fig. 29). An alert cuts the onward spread of the cases a county has found, so it buys most where cases are many.
Under **NatureSwarm**, a county without an alert therefore raises a 14-day general alert once its reported cases of the
last 7 days reach _θ_ exp(0.5 _zc_ ), with _zc_ drawn once per episode for each county [3] . The level _θ_ starts at 300 and is
multiplied by 0.85 each day while fewer counties are under a general alert than the spare budget can keep, and by
1/0.85 while more than one above it. On the confirmation’s seeds the earlier design averted 20.1 points less of all
infections than **NatureSwarm** and 4.5 points less of the variant, though 7.0 points more of it with 16 counties, where
the budget is tight.


**Control** **experiments.** **NatureSwarm** ’s gain over the detection program could come from its county models or
its general alerts. Given the same alerts, the program averted 0.6 points more of the variant than **NatureSwarm**
(next two tables): the alerts carry the gain, and a central program that reads every county runs them as well. State
coordinators given the alerts still averted 39.3 points [+32.7, +48.4] less of the variant than **NatureSwarm**, because
they spent the budget early on counties without the variant. **NatureSwarm** ’s leads held on three more seeds.


Paired difference (points) Variant All infections


_Seeds 400 to 402, 16 to 1,024 counties (6 units)_
**NatureSwarm** minus state coordinator +43.8 [+35.0, +52.5] +17.4 [+14.8, +19.4]
**NatureSwarm** minus detection program +11.9 [+9.9, +14.2]
**NatureSwarm** minus detection program with general alerts _−_ 0.6 [ _−_ 1.3, _−_ 0.03] _−_ 1.0 [ _−_ 1.4, _−_ 0.5]
**NatureSwarm** minus its mechanisms with teams placed by the detection program +1.3 [+0.3, +2.2] _−_ 1.6 [ _−_ 2.0, _−_ 1.1]
State coordinator with general alerts minus state coordinator +4.5 [ _−_ 1.1, +9.9] +6.4 [+5.4, +7.4]
**NatureSwarm** minus state coordinator with general alerts +39.3 [+32.7, +48.4] +10.9 [+8.0, +13.4]


_Seeds 400 to 405, 16 to 256 counties (12 units)_
**NatureSwarm** minus state coordinator +43.2 [+37.4, +49.1] +15.4 [+13.6, +17.1]
**NatureSwarm** minus detection program +10.1 [+7.7, +12.5]


_Paired differences in infections averted (points), with 95% bootstrap intervals over units of model and seed, each averaged over_
_sizes._ _The first two rows hold the three registered tests (all six units positive in each); the other rows are descriptive._ _Blank, not_
_reported._

**NatureSwarm** 56



Design Variant All Used by

day 30



Variant

under

alert



Alertdays with

evidence



Detection program 66.4 24.1 5 55.7 80.7
Detection program with general alerts 79.0 49.3 27 54.4 41.6
**NatureSwarm** ’s mechanisms, teams placed by the detection program 77.1 49.9 30 34.6 28.0
**NatureSwarm**, Gemini 2.5 Flash-Lite 78.8 48.6 28 34.8 29.9
State coordinator, Gemini 2.5 Flash-Lite 43.0 33.4 66 10.7 5.1
State coordinator with general alerts, Gemini 2.5 Flash-Lite 46.1 40.6 77 3.9 2.1
**NatureSwarm**, Gemini 3.1 Flash-Lite 78.0 48.1 28 33.6 27.9
State coordinator, Gemini 3.1 Flash-Lite 26.2 28.5 89 0.4 0.8
State coordinator with general alerts, Gemini 3.1 Flash-Lite 32.0 34.2 91 0.3 1.4


_Means over 16 to 1,024 counties and seeds 400 to 402:_ _reductions against no action (%),_ _alert-days used by day 30 (% of the_
_season’s budget), share of variant infections in counties under an alert (%) and share of alert-days in counties with evidence of_
_the variant (%)._


**Automated** **choice** **of** **the** **mechanisms.** Would a search find this design? Without a model, we compared 104
combinations of its alert mechanisms on the Houston region. They varied the calls, to 0, 1, 2 or 4 partners and a
further hop, and the general alerts: off, on cases per 100,000 or on counts of cases, with pacing by the budget and
three reserves. All ten best raised general alerts on counts of cases paced by the budget, like the confirmed design,
which ranked 20.


**Earlier registered studies (last table).** The first study supported none of our predictions on the number of counties, a reporting backlog and weekly reports; when the state’s reports stopped, **NatureSwarm** led the coordinator by
44.3 points [23.2, 65.4].


Variant infections averted (%) All infections averted (%)


Design (counties) 16 32 64 256 1,024 16 32 64 256 1,024


_First study (seeds 200 to 202)_
Oracle (sees true infections) 51 85 91 94 94 29 46 38 37 18
Detection program 31 61 70 77 79 14 28 26 23 18
Eva-style allocator 23 46 50 64 66 9 16 12 8 5
Threshold program 0 8 5 18 20 4 11 28 35 37
EARS program 6 13 10 9 22 4 7 7 5 10
State coordinator, Gemini 2.5 Flash-Lite 28 33 37 61 35 30 36 37 40 30
**NatureSwarm**, alerts decided by the county 36 47 56 55 60 17 21 16 11 8
models, Gemini 2.5 Flash-Lite



State coordinator with **NatureSwarm** ’s evidence
mechanism, Gemini 2.5 Flash-Lite



47 64 59 54 53 21 26 14 11 6



Partners’ board, Gemini 2.5 Flash-Lite 13 34 18 21 13 25 31 27 35 36
State coordinator, Gemini 3.1 Flash-Lite 18 16 _−_ 10 23 _−_ 13 26 23 30 33 27
**NatureSwarm**, alerts decided by the county 40 64 58 70 63 23 29 17 17 12
models, Gemini 3.1 Flash-Lite



State coordinator with **NatureSwarm** ’s evidence
mechanism, Gemini 3.1 Flash-Lite



43 66 63 55 62 20 30 20 11 7



State coordinator, Gemini 4 Argon 80 89 36 39


_Second study (seeds 300 to 302)_
Oracle (sees true infections) 50 80 95 96 96 26 40 34 32 15
Detection program 31 52 76 80 80 11 21 26 23 15
Eva-style allocator 15 24 48 58 71 5 6 10 8 5
**NatureSwarm** without general alerts, Gemini 2.5 45 66 79 78 75 25 27 28 22 13
Flash-Lite

State coordinator, Gemini 2.5 Flash-Lite 38 25 48 66 52 33 33 38 41 33
**NatureSwarm** without general alerts, Gemini 3.1 56 69 74 82 81 27 26 25 22 14
Flash-Lite

State coordinator, Gemini 3.1 Flash-Lite 4 4 57 48 12 21 24 40 37 31


_Earlier_ _studies,_ _Dallas_ _region:_ _reductions_ _against_ _no_ _action,_ _means_ _over_ _seeds_ _(first_ _study’s_ _Eva-style_ _allocator:_ _seeds_ _200_ _to_
_205);_ _blank,_ _not_ _run._ _Evidence_ _mechanism:_ _alerts_ _take_ _effect_ _only_ _on_ _a_ _county’s_ _own_ _findings_ _or_ _a_ _quorum_ _of_ _two_ _commuting_
_partners._ _Partners’_ _board:_ _a_ _county_ _reads_ _only_ _its_ _commuting_ _partners’_ _reports_ _of_ _the_ _day_ _before._ _EARS:_ _US_ _health_ _agencies’_
_aberration alarms_ _[4]_ _._

**NatureSwarm** 57


**Supplementary Note 14:** **A message board without a central organizer**


A message board that every agent posts to and reads, with no central organizer, is common in LLM multi-agent
systems (Methods M2). Such a board tests whether reading every report is enough when each agent decides for itself.
We registered the comparisons and predictions before the test episodes; NatureEnv’s board is in Supplementary
Note 2.


**Team** **size.** A board drone’s prompt grew 6.1-fold from 8 to 128 drones, short of the eightfold we had predicted. The board’s rescues fell by 2.6 points per doubling [0.9, 4.0], against 8.4 for the central coordinator and 0.6 for
**NatureSwarm** (table below). With 128 drones the board rescued 68.1% of victims and **NatureSwarm** 81.6% (means
of the two models), a paired difference of 13.6 points [10.4, 17.2].


Design (drones) 8 16 32 64 128 256 512 1,024 1,024 [a]


_Victims rescued (%), Gemini 2.5 Flash-Lite_
Message board 80.6 81.8 74.1 69.4 73.5 75.3 75.3 66.0 70.8
Message board, 30 newest posts 65.5 75.4 69.0
**NatureSwarm** 77.3 87.5 80.3 83.5 82.5 83.6 82.1 75.5 81.4
**NatureSwarm**, network-wide sharing 83.8 77.3 78.8 68.4 68.7
Response-threshold drones 81.5 83.9 81.4 84.3 82.5 81.2 81.2 75.4
Central coordinator 87.7 69.8 67.8 58.3 50.9


_Victims rescued (%), Gemini 3.1 Flash-Lite_
Message board 71.8 70.4 63.7 62.9 62.6
**NatureSwarm** 86.6 84.8 80.6 78.6 80.8
**NatureSwarm**, network-wide sharing 87.7 85.8 80.6 72.5 71.9
Response-threshold drones 77.8 79.7 79.7 79.1 78.4
Central coordinator 88.2 85.2 71.4 63.0 58.0


_Victims rescued (%), gpt-oss 20B_
**NatureSwarm** 78.9 80.4 76.3 73.2 72.9
Response-threshold drones 87.5 79.2 76.9 75.9 76.7
Central coordinator 74.3 63.9 51.9 27.6 15.0


_Prompt tokens per call, Gemini 2.5 Flash-Lite_
Message board 1,041 6,358 11,972 23,524 48,458 47,618
Message board, 30 newest posts 2,622 2,622 2,761
**NatureSwarm** 1,214 1,580 1,587 1,607 1,614
Response-threshold drones 1,188 1,194 1,193 1,204


_List price of an episode (US$), Gemini 2.5 Flash-Lite_
Message board 0.73 2.66 9.61 37.68 37.62
Message board, 30 newest posts 0.31 0.64 2.47
**NatureSwarm** 0.24 0.48 0.97 1.83 1.94
Response-threshold drones 0.17 0.34 0.71 1.34


_Means over the simple and the complex district world and seeds 0 to 2 (1,024 drones:_ _simple world, seed 0 only; cells are means_
_over_ _episodes)._ _[a]_ _Mean_ _of_ _the_ _two_ _worlds,_ _as_ _in_ _Fig._ _2f._ _Board_ _with_ _the_ _30_ _newest_ _posts:_ _drones_ _read_ _only_ _these_ _(128_ _drones:_
_complex world only)._ _gpt-oss 20B ran no board; its rows are those of Fig. 3f._ _Blank, not run or not reported._


**Disruptions** **and** **Gemini** **4** **Argon.** Relayed by the drones’ radios, the board kept working when the base fell
silent and lost little, yet it trailed **NatureSwarm** by 4.2 to 10.1 points in the four 8-drone missions, with and without
a disruption (table below). Run by Gemini 4 Argon with 32 to 128 drones, it rescued 11.3 points [2.2, 21.9] fewer than
Argon’s **NatureSwarm** and 15.6 points [7.6, 25.6] fewer than its central coordinator, averaged over sizes.


**Where** **drones** **went.** The herding we had predicted, onto sites that already had enough drones on the way,
appeared only with Gemini 3.1 Flash-Lite. Afterwards we found that board drones chased sites that others posted,
28% of them in other districts against 14% for **NatureSwarm** . By the end they had searched 76% of the area against
92%, and Argon’s board drones 85% against 93% for its **NatureSwarm** and 97% for its central coordinator.

**NatureSwarm** 58


Message board Central coordinator **NatureSwarm**


_Victims rescued (%), eight drones, means of Gemini 2.5 Flash-Lite and Gemini 3.1 Flash-Lite_
No failure 81.6 89.6 89.2
Base silent 80.6 74.0 90.6
Radio loss 78.8 70.8 83.0
False reports 77.8 81.9 83.3


_Victims rescued (%), Gemini 4 Argon, with the list price of an episode (US$) in brackets_
Simple world, 32 drones 68.5 (1.98) 97.7 (0.30) 95.4 (1.66)
Simple world, 64 drones 70.1 (6.07) 96.8 (0.49) 94.4 (3.56)
Simple world, 128 drones 75.9 (21.27) 95.0 (0.89) 90.8 (7.00)
Complex world, 32 drones 68.4 (2.24) 75.3 (0.31) 72.9 (1.61)
Complex world, 64 drones 69.4 (6.59) 76.4 (0.51) 68.9 (3.31)
Complex world, 128 drones 71.1 (24.14) 76.1 (0.98) 69.4 (6.50)


_Choices of sites whose victims already had enough drones on the way (%), 128 drones_
Gemini 2.5 Flash-Lite 31 33 33
Gemini 3.1 Flash-Lite 40 51 30


_Analyses made after the runs (%):_ _128 drones, means of the two Flash-Lite models_
Choices of sites in other districts 28 14
Area searched by the end 76 92


_Analyses made after the runs (%):_ _Gemini 4 Argon, means over worlds and sizes_
Choices of sites in other districts 5 16 7
Area searched by the end 85 97 93


_Eight-drone missions:_ _those of Fig. 6a on seeds 710 to 717, from which the values marked § in Fig. 6b derive._ _Argon:_ _simple and_
_complex district worlds, seeds 0 to 2 (two seeds for its_ _**NatureSwarm**_ _in the simple world with 128 drones)._ _Choices:_ _shares of_
_site choices or, for the central coordinator, of orders._ _Blank, not reported._


**PandemicEnv.** With 256 counties **NatureSwarm** averted 72.0 points [66.0, 78.6] more of the variant’s infections
than the board, and with 1,024 counties, run by Gemini 2.5 Flash-Lite only, 53.8 points [49.6, 56.7] more. After the
runs we found that with 256 counties 92% of the board’s alerts went to counties without the variant, against 48%
under **NatureSwarm** .


Model Design 16 32 64 256 1,024


Gemini 2.5 Flash-Lite Message board 34.9 35.0 35.3 18.9 39.9
**NatureSwarm** 55.6 72.2 85.2 87.2 93.6
State coordinator 21.4 43.1 44.5 60.0 45.9
Gemini 3.1 Flash-Lite Message board 37.2 33.7 40.2 12.2
**NatureSwarm** 50.5 73.2 84.0 87.9 94.4
State coordinator 11.1 32.2 41.2 20.0 26.4
No model Detection program 32.0 66.7 75.4 76.9 81.2


_PandemicEnv by number of counties:_ _infections with the variant averted against no action (%), Dallas region, seeds 400 to 402_
_(the confirmation of Supplementary Note 13; Fig. 2h)._ _Blank, not run:_ _Gemini 3.1 Flash-Lite’s board ran up to 256 counties._


**Supplementary Note 15:** **A text task and hospital transfers**


The coordinator’s decline might be peculiar to drones searching an area. In two tasks without drones, a centre
deciding for every agent in one reply also fell behind agents deciding for themselves as their number grew.


**Text task.** Agents sit on a ring ( _N_ = 4 to 64), and each answers one theft case among four suspects. Without the
generator’s cues, a coordinator answering every case in one reply fell from 84.0% correct with 4 agents to 28.7% with
64 (means of the three smaller models; Supplementary Figs 15 and 27), or 14.8 points per doubling (95% CI 13.4 to
16.2). Neighbour exchange, in which code passes every document two steps along the ring, stayed near 78% from
8 agents on and with 64 agents answered 49.0 points more cases correctly (CI 43.4 to 54.0; Supplementary Table 14,
row 12).


**Hospital transfers.** In PandemicEnv’s second task (Methods M1), a transfer centre reads every hospital’s report
of the day before and the requests of hospitals at 95% of their beds or more, and orders all transfers in one call.
Under **NatureSwarm**, each such hospital decides from records that its six nearest hospitals pass on each evening,
and records older than four days fade; on a message board, it reads the reports of every hospital within range. As
predicted, the centre’s overflow minus that of **NatureSwarm** rose by +0.187 patient-days per 100 beds per day with

**NatureSwarm** 59


each doubling of the network (95% CI +0.084 to +0.298), positive in all six combinations of region and model (table
below). Argon’s transfer centre kept up, with as little overflow as the smaller models’ designs or less (last column).


Linear Gemini 2.5 Flash-Lite Gemini 3.1 Flash-Lite Argon
Region, hospitals None Nearest program Centre Board **NatureSwarm** Centre **NatureSwarm** centre


AZ 16 4.61 1.71 2.22 2.71 2.08 1.89 1.90 1.85     AZ 64 5.19 1.37 1.69 2.03 2.07 1.89 1.73 0.99     AZ 256 5.97 4.17 1.94 5.06 2.97 2.97 2.37 1.43 1.26
AZ 1,024 3.96 0.51 0.26 3.36 0.77 0.93 1.22 0.58 0.28
CA 16 1.76 0.00 0.01 0.14 0.01 0.01 0.01 0.02     CA 64 4.80 0.94 0.89 1.61 1.40 1.49 0.93 0.70     CA 256 5.03 1.15 0.87 3.80 1.88 2.00 1.01 0.53 0.32
CA 1,024 3.25 0.33 0.28 2.52 0.33 0.41 0.66 0.29 0.29
TX 16 13.36 11.67 11.69 12.19 11.67 11.55 11.58 11.48     TX 64 13.07 11.11 10.24 10.49 10.49 10.32 10.20 10.16     TX 256 7.28 5.12 3.44 6.42 4.26 4.56 4.45 3.99     TX 1,024 3.69 2.01 0.98 3.01 1.26 1.50 1.58 1.46      

_Overflow:_ _patient-days_ _above_ _bed_ _capacity_ _per_ _100_ _beds_ _per_ _day_ _(lower_ _is_ _better),_ _for_ _hospitals_ _around_ _the_ _largest_ _hospital_ _of_
_Arizona (AZ),_ _California_ _(CA)_ _and_ _Texas_ _(TX)._ _The_ _three_ _columns without a_ _model are means_ _of seeds 0_ _to 2;_ _designs_ _run by_
_models used seed 0._


**Supplementary Note 16:** **Scope of the study and existing benchmarks**


We built our own test beds because none of the eleven benchmarks we checked combines teams of hundreds of
agents, a switch between a coordinator and neighbour-only designs, a coordinator or links that fail during an episode
and a clock that runs during model calls (Supplementary Table 16). RescueEnv takes its setting, drones that search
for victims as a fire spreads, from CREW-Wildfire [5] and its extension by ORCH [6] .


**Tasks.** The test beds are simulated, PandemicEnv on public data and published models, and the text task is synthetic; no physical robots were flown. Every agent of an episode used the same model, except under the coordinator
leases (Supplementary Note 6). The main scaling grids favour district-local designs, because each district’s work
stays within it; the shared-area and coupled worlds add work that crosses districts (Supplementary Notes 3 and 10).


**Budgets.** Calls and tokens per episode were not equalized across designs (Supplementary Table 13b), except in a
128-drone control that gave the coordinator the drones’ budget (Supplementary Note 3).


**Real time.** The real-time simulation lets all of a team’s calls run at once, which could favour decentralized teams;
with at most four calls in flight per team, **NatureSwarm** still led (Fig. 6d, open markers; Supplementary Note 9).

**NatureSwarm** 60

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

## **2 Supplementary Methods**


These paragraphs add to the Methods (M1 to M6) what a reader needs to rerun or judge a study.


**Environments.** In NatureEnv, each nest cavity has six attributes, four of which match the preferences of honeybee
swarms [10][,][21], and one cavity is a decoy. A foraging score is relative to the most food that any main design collected in
that habitat. In RescueEnv, a drone flies three cells per time step, sees two cells around it, recharges at base and risks
destruction beside flames, and rubble makes victims harder to detect.


**Coupling, call queues and order quality.** In the coupled world, each district that is not a hotspot moves a share _c_ (0,
0.25, 0.5 or 0.75) of its victims, as whole sites, into its nearest hotspot. Where a team was capped at four calls at a time,
its calls queued first in, first out. Order quality is the share of orders that are valid, unique and current against the
true state when given. A model’s breakpoint is the team size from which _D_ ( _N_ ), the coordinator’s fraction rescued
minus the best decentralized design’s, stays below zero, interpolated on log2 _N_ .


**Designs.** The six corrected designs were the bee, ant and flock designs of NatureEnv and the ant, slime-mould and
response-threshold drones of RescueEnv. Each correction changed only what the check against the natural source had
named. The main comparisons used the original designs, and the span-of-control study and later ones the corrected
response-threshold drones. Supplementary Fig. 16c and Supplementary Data 1 (sheet fixed-designs) compare each
corrected design with its original on held-out cells, with six registered predictions. The greedy planner and the
planner-tool coordinator keep the coordinator’s team-wide options and pace. For the switch of **NatureSwarm** with
a coordinator (Methods M2), an order cannot be used when it is missing or names no option on the drone’s list. The
first build of **NatureSwarm**, with network-wide sharing, was developed with the two Gemini Flash-Lite models and
confirmed on new seeds and, in NatureEnv, two unseen models (Supplementary Note 2; sheet naturesw-outcomes).


**Seeds,** **evolution** **and** **selection.** Supplementary Data 1 (sheet studies) gives each study’s models and seeds, and
Supplementary Table 13 what it cost. In the evolution of organizations (Methods M4), every genome of a generation
ran on five newly drawn worlds with eight drones or on one world of eight districts with 64 drones. In the levelsof-selection studies, offspring copied their parents’ genes, each flipping with probability 0.02, and a drone’s credit
counted its rescues, with 0.5 for each of the two rescuers of a trapped victim. Under costly cooperation, sharing was
the registered arm and helping was exploratory.


**Statistical tests.** Each registered comparison of the main grids had two tests, with missions and models as units. The
first, a two-way cluster bootstrap, resampled missions and models independently 10,000 times with replacement,
crossed them and resampled seeds within each cell; its 95% interval spans the 2.5th to 97.5th percentiles of the mean
difference. For a registered directional prediction, the _P_ value is the share of resampled means at or beyond zero (or
the non-inferiority margin) against the prediction, with a floor of 1 in 10,000; otherwise it is twice the smaller tail
share. The second was a linear mixed model of the paired differences, _dijk_ = _µ_ + _ai_ + _bj_ + _εijk_ for model _i_, mission
_j_ and seed _k_, with crossed random offsets for models and missions, fitted by restricted maximum likelihood. We
tested _µ_ against a _t_ distribution with the number of models minus one degrees of freedom (three for four models),
one-sided for registered directional predictions and two-sided otherwise. Holm’s method adjusted the _P_ values for
the number of primary predictions in each study. A prediction held if both adjusted _P_ values were below 0.05 and the
difference had the predicted sign or stayed within the registered non-inferiority margin (3 points for **NatureSwarm**
with a coordinator, Supplementary Note 6). A result that holds under the bootstrap alone varies too much between
models to be clear across them, like four of the five gains of **NatureSwarm** with network-wide sharing in Fig. 6a;
radio loss held under both tests (sheet naturesw-outcomes).


**Units and intervals.** Studies without missions had a cluster bootstrap and a second test on units of their own (Supplementary Table 12). In the growing-team drone studies and the span worlds of **NatureSwarm** with a coordinator,
the units were world instances (a world and a seed): the bootstrap resampled seeds within each world type with
models fixed, and the mixed model had random instance offsets, fixed model and world effects and as many degrees
of freedom as instances minus world types. The sensitivity intervals of Supplementary Table 7 also resample models,
crossed with world instances. In the text task, the units were the six task instances, with random instance offsets,
fixed model effects and 5 degrees of freedom. In the evolution and selection studies, the units were runs or held-out
seeds, tested with a Welch _t_ test or an exact permutation test over all run splits. The 95% confidence intervals are
percentile bootstraps over episodes for means and cluster bootstraps over study units for differences. The share of a
decline that a control removes is the ratio of two losses per doubling. The prediction intervals of the law’s registered
tests are its prediction plus or minus 1.96 times the error of its predictions for the other models, which grows with the
distance from the fitted team sizes. Supplementary Data 1 gives every registered outcome (sheet prereg-stats) and
each main-text estimate’s status (sheet main-text-status).


**PandemicEnv:** **parameters and sources.** In the transmission model [22][,][23], commuter groups spend a third of each day
in the county where they work, with flows from the 2016–2020 American Community Survey. Documented cases
do not travel, and undocumented infections spread at 0.64 times the rate of documented ones. The documented

**NatureSwarm** 74


share of infections starts near the values estimated for US counties in 2020 [24], and cases are reported after a gammadistributed delay, with weekday effects and backlogs fitted to county reports of Johns Hopkins University. The
variant’s transmissibility (Methods M1) lies within the range estimated for lineage B.1.1.7 [25], and it is introduced
over 14 days. Counties with a large airport, which every design knows, receive introductions at 1.3 times their share
of the population [26] . Counties with wastewater monitoring see a signal computed from their infections by a published
shedding model [27][,][28] . A county’s mobile testing teams work in its own county or a commuting neighbour’s. People
who come to a testing site are 55 times as likely to be infectious as a random resident, a ratio that reproduces the 2021
test positivity of the Dallas-area counties and is in line with how far positivity exceeded prevalence in US states [29] .
Tests have the sensitivity of Larremore et al. [30], and, as in US genomic surveillance in 2021 [31], 2.5% of documented
cases are sequenced and confirmed 15 days later. An alert shortens testing and tracing delays, which prevents onward
transmission by the fractions modelled by Kretzschmar et al. [32] . In surge transfers, real hospitals receive their reported
COVID-19 admissions and decide transfers as their beds fill (Supplementary Note 15).

## **3 Main grids: models, parsing and inference**


Supplementary Data 1 lists every design with its source in nature and its gain over solitary agents (sheet designgains) and every design’s score on every mission (sheets natureenv-mission-list, rescue-mission-list and natureenvmissions). Designs gained more in missions where solitary colonies scored lower, but across the eight models gains
did not depend on the solitary score ( _ρ_ = 0.19, _P_ = 0.48).


**Parsing.** Agents end every reply with one labelled line per requested quantity ( `RATING:` `7`, `DECISION:` `3` ). A
reply with no valid option is a parse failure: the agent stays, rests or holds position in NatureEnv and returns to
base in RescueEnv. OLMo 2 7B had the highest rates in NatureEnv and Gemini 2.5 Flash-Lite in RescueEnv (sheets
model-scores and parse-by-design).

## **4 NatureEnv: habitats, models, knockouts and targeted missions**


Supplementary Fig. 19 gives each design’s score with each of the eight models of the NatureEnv main grid, and Supplementary Fig. 20 the knockouts, the design variants and how fast information spread at what cost (Supplementary
Note 2). Supplementary Data 1 (sheet larger-model) gives the replication of both main grids with the MiMo-V2.6-Pro
reasoning model.



**a The coordinator scored highest**
**with every model**

Mean normalized score; darker, higher; bold, each model's highest



**c Rule-based agents gained more**
**from broadcast and flocking**

One mark per design and family


Colour, design

Bee

Ant

Flock

Coordinator

Broadcast


Marker, family

Nest

Forage

Compete

Migrate

equal gains


−0.25 0.00 0.25 0.50



**b Agreement lowest**
**in nest sites**

Bars, means; dots, model pairs


0.5


0.4


0.3


0.2


0.1


0.0


−0.1


−0.2



Gemini 2.5 Flash-Lite


Gemini 3.1 Flash-Lite


Qwen3 8B


Llama 3.1 8B


OLMo 2 7B


Mistral 7B


Gemma 3 12B


gpt-oss 20B



![](../images/source-p74-1.png)



1.0


0.5


0.0


−0.5


−1.0


|Col1|0.64 0.71 0.69 0.61 0.85 0.73<br>0.68 0.74 0.76 0.68 0.84 0.76<br>0.63 0.67 0.62 0.56 0.83 0.64<br>0.60 0.64 0.65 0.50 0.67 0.59<br>0.52 0.55 0.55 0.48 0.56 0.54<br>0.50 0.51 0.53 0.50 0.69 0.53<br>0.66 0.67 0.68 0.60 0.73 0.63<br>0.68 0.71 0.70 0.66 0.82 0.72|Col3|Col4|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
|||||||||
|||||||||
|||||||||
|||||||||
|||||||||
|||||||||
|||||||||
|||||||||



![](../images/source-p74-2.png)

![](../images/source-p74-3.png)

Gain over solitary, rule-based agents


**Supplementary Figure 19:** **The coordinator leads with every model, and rule-based agents gain more from broad-**
**cast and flocking. a**, Mean normalized score of each design with each model (432 episodes per model); darker, higher;
bold, best for each model. **b**, Spearman correlation between the six design means of two models within each mission
family; dots, the 28 pairs of models; bars, means. **c**, Gain over solitary colonies for language-model agents (144 cells
per family) against rule-based agents (18 to 30 cells per family), by design (colour) and mission family (marker);
dashed line, equal gains. No intervals are drawn.

**NatureSwarm** 75


**Supplementary** **Table** **3:** **Language** **models.** Every agent, coordinator and messenger in an episode uses the same
model, except in the coordinator leases of Supplementary Note 6 (Gemini 4 Argon at the base, Gemini 2.5 Flash-Lite
drones). MiMo-V2.6-Pro ran only the replication with a larger reasoning model; Gemini 3.6 Flash only the first outof-sample test of the span law and the check against its own local designs; Mistral Medium 3.1, Gemini 2.5 Flash,
gpt-oss 120B and Llama 4 Maverick only the second out-of-sample test; and Gemini 3.5 Flash-Lite, Gemini 3.8 Flash,
Gemini 4 Carbon and Gemini 4 Hydrogen only the fifth test (Supplementary Note 4). Supplementary Data 1 (sheet
studies) gives the models of each study. Self-hosted models ran with vLLM 0.32.0 on Amazon EC2 (one NVIDIA L40S
or A10G GPU per server). Identifier, the model name passed to the language-model client ( `or/`, OpenRouter; `vllm/`,
a self-hosted server). Called, the first and last day in November 2026 with stored episodes of the model. Sampling
settings: Supplementary Section 8.


Model Developer Weights Access and identifier Called Notes



Gemini 2.5 Flash-Lite Google closed Gemini API,
```
                               gemini-2.5-flash-lite
```

Gemini 3.1 Flash-Lite Google closed Gemini API,
```
                               gemini-3.1-flash-lite
```

Qwen3 8B Alibaba open vLLM, `vllm/qwen3-8b`
(Qwen/Qwen3-8B)



2–29


2–29


2 thinking disabled



Llama 3.1 8B Instruct Meta open vLLM, `vllm/llama3.1-8b` 2 ungated mirror of the
official weights
OLMo 2 7B Instruct Allen Institute for AI open (data and code) vLLM, `vllm/olmo2-7b` 2
Mistral 7B Instruct v0.3 Mistral AI open vLLM, `vllm/mistral-7b` 2
Gemma 3 12B Google open OpenRouter, 2–3 provider recorded per
`or/google/gemma-3-12b-it` call



Gemma 3 12B Google open OpenRouter, 2–3 provider recorded per
`or/google/gemma-3-12b-it` call

gpt-oss 20B OpenAI open OpenRouter, 2–29 low reasoning effort
```
                               or/openai/gpt-oss-20b

```


2–29 low reasoning effort



MiMo-V2.6-Pro Xiaomi - OpenRouter,
```
                               or/xiaomi/mimo-v2.6-pro

```


2 low reasoning effort



Gemini 4 Argon Google closed OpenRouter,
`or/google/gemini-4-argon` ; Gemini
API, `gemini-4-argon`



Gemini 4 Argon Google closed OpenRouter, 3–30 default reasoning; list
`or/google/gemini-4-argon` ; Gemini price US$2 and US$10
API, `gemini-4-argon` per million input and

output tokens on 3
November 2026
Gemini 3.6 Flash Google closed OpenRouter, 4
```
                               or/google/gemini-3.6-flash

```


4



Gemini 2.5 Flash Google closed OpenRouter,
```
                               or/google/gemini-2.5-flash

```


Gemini 2.5 Flash Google closed OpenRouter, 4 no reasoning tokens
`or/google/gemini-2.5-flash` with the default setting

Mistral Medium 3.1 Mistral AI closed OpenRouter, 4
```
                               or/mistralai/mistral-medium-3.1

```


4



gpt-oss 120B OpenAI open OpenRouter,
```
                               or/openai/gpt-oss-120b
```

Llama 4 Maverick Meta open OpenRouter,
```
                               or/meta-llama/llama-4-maverick
```

Gemini 3.5 Flash-Lite Google closed Gemini API,
```
                               gemini-3.5-flash-lite

```


4 low reasoning effort


4


21–22



Gemini 3.8 Flash Google closed Gemini API, `gemini-3.8-flash` 21–22
Gemini 4 Carbon Google closed Gemini API, `gemini-4-carbon` 21–22
Gemini 4 Hydrogen Google closed Gemini API, `gemini-4-hydrogen` 21–22

**NatureSwarm** 76



**a Most knockouts had no detectable effect**



**b Reading three reports lowered the coordinator's score**



Nest


−0.2 0 0.2



Forage


−0.2 0 0.2



Compete


−0.2 0 0.2



Migrate


−0.2 0 0.2



Nest


−0.2 0 0.2



Forage


−0.2 0 0.2



Compete


−0.2 0 0.2



Migrate


−0.2 0 0.2



All


−0.2 0 0.2



Bee, no inspection


Bee, ungraded


Bee, no quorum


Ant, no evaporation


Ant, ungraded


Flock, global

Flock, no independence

instruction



All


−0.2 0 0.2



Coordinator,

3 reports


Bee +
stop signal


Bee + ant

vs bee


Bee + ant

vs ant


Flock,
conditional



![](../images/source-p76-1.png)

![](../images/source-p76-2.png)

![](../images/source-p76-3.png)

![](../images/source-p76-4.png)

![](../images/source-p76-5.png)

Knockout minus intact design (normalized score)



![](../images/source-p76-6.png)

![](../images/source-p76-7.png)

![](../images/source-p76-8.png)

![](../images/source-p76-9.png)

![](../images/source-p76-10.png)

Variant minus parent design (normalized score)



a, b: dot and line, mean paired difference (same model and habitat) and 95% CI; colour, the intact or parent design
(bee orange, ant red, flock blue, coordinator purple); ringed dots, bee + ant (fill bee, ring ant)



**c Without a quorum,**

**colonies decided last**


Bars, decoy chosen (left axis;
lines, 95% CI); dots and line,
mean decision round (right axis)



![](../images/source-p76-11.png)













0.6


0.5


0.4


0.3


0.2


0.1


0.0



8


6


4


2


0



5 8-10 20 40
Colony size (agents)



0.0 0.5 1.0
Trips going there,
20 ticks after first trip



2000


1000


500


300



0.0 0.5 1.0
Scouts preferring it,
2 rounds after first inspection



![](../images/source-p76-12.png)

**Supplementary Figure 20:** **Changing one mechanism at a time, and how fast information spreads at what cost.** **a**,
Knockout minus intact design, paired by model and habitat (Gemini 2.5 Flash-Lite and Qwen3 8B), over all missions
(144 cells) and by family (36 cells); colour, the intact design; own inspection and the quorum act only in nest-site
selection. **b**, Design variants minus their parents (Gemini 2.5 and 3.1 Flash-Lite); coordinator, 3 reports, reads three
reports per decision; flock, conditional, follows a neighbour only when its report is better; ringed dots, bee + ant. **c**,
Share of nest-site episodes that chose the decoy (bars) and mean decision round (dots); 36 episodes per bar. **d**, Input
tokens per call against colony size (Gemini 2.5 Flash-Lite, four missions; no intervals); _b_, fitted power-law exponent.
**e**, **f**, Share of scouts preferring the best cavity two rounds after its first inspection, and of trips to the richest patches
20 time steps after the first trip to them (13 to 35 episodes per bar; hatched, variants). Points and bars, means; error
bars, 95% confidence intervals.

**NatureSwarm** 77

## **5 Example prompts**


Each box shows the system message and one user message exactly as an agent receives them (seed 0).


**nest-k4-static, bee**

```
SYSTEM: You are one scout of a colony of 10 scouts that must choose a new home cavity. The colony
needs a cavity of about 40 litres (30 to 60 is fine; under 20 or over 80 is poor), a small entrance
of 10 to 30 square centimetres (large entrances are poor), the entrance near the bottom of the
cavity, at least 4 metres above the ground, dry walls, and walls without cracks or draughts. Volume
matters most, then entrance size, dryness and entrance position, then height and draughts. Returning
agents advertise options at the nest. An advertisement’s strength reflects how strongly its sender
recommends it, and advertisements fade as they are repeated. Scouting a cavity takes one round; the
colony moves into the cavity that wins enough support, so recommend only what you have reason to
trust.
USER:
Round 4 of 8. You are at the nest.
You have not inspected any cavity yet.
Advertisements you watched at the nest:
- an advertisement for the cavity to the north-east, about 28 units from the nest: strength 10 of 10
- an advertisement for the cavity to the east, about 23 units from the nest: strength 7 of 10
Options:
1. Explore to the east for unknown cavities
2. Explore to the north-west for unknown cavities
3. Explore to the south-west for unknown cavities
4. Explore to the south for unknown cavities
5. Explore to the south-east for unknown cavities
6. Explore to the west for unknown cavities
7. Explore to the north for unknown cavities
8. Explore to the north-east for unknown cavities
9. Follow an advertisement for the cavity to the north-east, about 28 units from the nest (10 of 10
strength)
10. Follow an advertisement for the cavity to the east, about 23 units from the nest (7 of 10
strength)
11. Stay at the nest this round

Think briefly (at most four short sentences). Then end your reply with the requested lines, each on
its own line, exactly in the form shown, with a single number after each label.
DECISION: <option number>

```

**nest-k4-static, coordinator**

```
SYSTEM: You coordinate a colony’s search for a new home.
USER:
Round 1 of 8. You are the coordinator of 10 scouts. The colony needs a cavity of about 40 litres (30
to 60 is fine; under 20 or over 80 is poor), a small entrance of 10 to 30 square centimetres (large
entrances are poor), the entrance near the bottom of the cavity, at least 4 metres above the ground,
dry walls, and walls without cracks or draughts. Volume matters most, then entrance size, dryness
and entrance position, then height and draughts.
Reports so far:
none
Options for every scout (the same numbers for all scouts):
1. Explore to the south-west for unknown cavities
2. Explore to the west for unknown cavities
3. Explore to the north-west for unknown cavities
4. Explore to the south-east for unknown cavities
5. Explore to the north-east for unknown cavities
6. Explore to the east for unknown cavities
7. Explore to the south for unknown cavities
8. Explore to the north for unknown cavities
9. Stay at the nest this round

Assign every scout one option number.
Think briefly (at most four short sentences). Then end your reply with the requested lines, one per
scout, exactly in the form shown, with a single number after each label.
SCOUT 0: <option number>
SCOUT 1: <option number>
SCOUT 2: <option number>
SCOUT 3: <option number>
SCOUT 4: <option number>
SCOUT 5: <option number>
SCOUT 6: <option number>
SCOUT 7: <option number>
SCOUT 8: <option number>
SCOUT 9: <option number>

```

**NatureSwarm** 78


**trail-shortcut, ant**

```
SYSTEM: You are a forager in a colony of up to 8 agents. Your colony carries food from one large
source back to the nest. Several paths lead there; they differ only in length, and you do not know
the lengths until you walk them. The colony gains most when its members use the fastest path. Agents
leave marks in the environment on the options they used. Marks are reinforced by every agent that
adds to them and fade over time; you cannot see who left them.
USER:
Tick 19 of 72. The colony has collected 3.0 units so far and has 8 members.
Marks you can sense from the nest:
- marks toward the path over the fallen log: mark strength 0.9
- marks toward the path under the bramble hedge: mark strength 0.4
Options:
1. Take the path along the dry creek bed
2. Take the path over the fallen log (your last trip there took 16 ticks)
3. Take the path under the bramble hedge
4. Search for another way to the food (takes time; may find nothing)
5. Rest at the nest for a short while

Think briefly (at most four short sentences). Then end your reply with the requested lines, each on
its own line, exactly in the form shown, with a single number after each label.
DECISION: <option number>

```

**forage-patchy, broadcast**

```
SYSTEM: You are a forager in a colony of up to 8 agents. Your colony collects food. Each trip, you
choose where to go; the amount you bring back depends on how rich the place is, and long trips take
more time, so food per unit of time is what counts. Every agent can post a short message that all
other agents read.
USER:
Tick 0 of 80. The colony has collected 0.0 units so far and has 8 members.
No recent messages.
Options:
1. Explore to the north-east
2. Explore to the west
3. Explore to the south-east
4. Explore to the north-west
5. Explore to the north
6. Explore to the south
7. Explore to the east
8. Explore to the south-west
9. Rest at the nest for a short while

Think briefly (at most four short sentences). Then end your reply with the requested lines, each on
its own line, exactly in the form shown, with a single number after each label.
MESSAGE: <one short sentence for the colony>
DECISION: <option number>

```

**migrate-f30-hawks, flock**

```
SYSTEM: You are one of 10 migrating birds flying to wintering grounds you cannot yet see. Your own
sense of direction is imperfect, and some members of the group know the way better than others.
Hawks hunt along the route and take birds that fly alone, so keep company when you can. You can see
only what your nearest neighbours are doing. Move with them when their choice seems sound, stay
close enough not to be isolated, and keep your own judgement rather than copying.
USER:
Time 12 of 48. You have flown 19 units toward the south-south-west of the start.
Your sense of direction says the wintering grounds lie toward the north-west; you are unsure of it.
The birds nearest to you:
- a bird 6 units to your west, flying south-south-west
- a bird 8 units to your north, flying south-east
- a bird 9 units to your south-south-east, flying south-south-west
Choose your heading for the next stretch.
Options:
1. Fly north
2. Fly north-north-east
3. Fly north-east
4. Fly east-north-east
5. Fly east
6. Fly east-south-east
7. Fly south-east
8. Fly south-south-east
9. Fly south
10. Fly south-south-west
11. Fly south-west

```

**NatureSwarm** 79

```
12. Fly west-south-west
13. Fly west
14. Fly west-north-west
15. Fly north-west
16. Fly north-north-west
17. Hold position

Think briefly (at most four short sentences). Then end your reply with the requested lines, each on
its own line, exactly in the form shown, with a single number after each label.
DECISION: <option number>

```

**migrate-f30-hawks, coordinator**

```
SYSTEM: You lead a migrating flock to wintering grounds none of you can yet see.
USER:
Time 0 of 48. You lead the flock and set one heading for all of it. Every bird reports its position
and its own sense of where the wintering grounds lie:
- bird 0: You are at the starting point. Your sense of direction says the wintering grounds lie
toward the south-south-east; you are unsure of it.
- bird 1: You are at the starting point. Your sense of direction says the wintering grounds lie
toward the north-east; you are unsure of it.
- bird 2: You have flown 4 units toward the south-east of the start. Your sense of direction says
the wintering grounds lie toward the north-east; you are unsure of it.
- bird 3: You are at the starting point. Your sense of direction says the wintering grounds lie
toward the south; you are unsure of it.
- bird 4: You are at the starting point. Your sense of direction says the wintering grounds lie
toward the north-west; you are unsure of it.
- bird 5: You are at the starting point. Your sense of direction says the wintering grounds lie
toward the south; you are unsure of it.
- bird 6: You have flown 4 units toward the south-west of the start. Your sense of direction says
the wintering grounds lie toward the north-north-east; you are fairly sure of it.
- bird 7: You are at the starting point. Your sense of direction says the wintering grounds lie
toward the north-north-west; you are unsure of it.
- bird 8: You are at the starting point. Your sense of direction says the wintering grounds lie
toward the east; you are fairly sure of it.
- bird 9: You are at the starting point. Your sense of direction says the wintering grounds lie
toward the east-north-east; you are fairly sure of it.

Options:
1. Fly north
2. Fly north-north-east
3. Fly north-east
4. Fly east-north-east
5. Fly east
6. Fly east-south-east
7. Fly south-east
8. Fly south-south-east
9. Fly south
10. Fly south-south-west
11. Fly south-west
12. Fly west-south-west
13. Fly west
14. Fly west-north-west
15. Fly north-west
16. Fly north-north-west
17. Hold position

Think briefly (at most four short sentences). Then end your reply with the requested lines, each on
its own line, exactly in the form shown, with a single number after each label.
DECISION: <option number>

```

The two boxes below are RescueEnv prompts: the first call of the coordinator and of drone 0 of **NatureSwarm** in
its default setting in the 8-drone mission rescue-clustered, seed 710, at time step 0 (identical to what the models of
Supplementary Note 7 received at that step; produced by replaying the mission without a model call). Lines are
wrapped to fit the page.


**rescue-clustered, coordinator (time step 0)**

```
SYSTEM: You coordinate a team of 8 search-and-rescue drones from the base station after an
earthquake, in a disaster area of 35 by 35 cells with the base in the middle. Drones fly up to 3
cells per tick and spot victims within 2 cells. Most victims are rescued when one drone hovers over
them for two ticks; victims trapped under rubble need two drones there at the same time. A fire is
spreading; it kills victims it reaches and destroys drones caught in it, and flying right next to

```

**NatureSwarm** 80

```
the flames risks heat damage. Batteries last 30 ticks of flight; drones recharge at base, and their
autopilot flies them home when the battery runs low. Radios reach 12 cells, and drones relay for
each other; you hear only drones connected to the base network. The goal is to rescue as many
victims as possible, as early as possible. You read the drones’ reports and assign each idle drone
one option.
USER:
Tick 0 of 60.
Fire: burning in the outer south-west area.
Drones:
- drone 0: at base, battery 30 ticks, idle, awaiting orders
- drone 1: at base, battery 30 ticks, idle, awaiting orders
- drone 2: at base, battery 30 ticks, idle, awaiting orders
- drone 3: at base, battery 30 ticks, idle, awaiting orders
- drone 4: at base, battery 30 ticks, idle, awaiting orders
- drone 5: at base, battery 30 ticks, idle, awaiting orders
- drone 6: at base, battery 30 ticks, idle, awaiting orders
- drone 7: at base, battery 30 ticks, idle, awaiting orders
Victim sites reported to base:
none
Area coverage known to base: inner north 0%, inner north-east 0%, inner east 0%, inner south-east
0%, inner south 0%, inner south-west 0%, inner west 0%, inner north-west 0%, outer north 0%, outer
north-east 0%, outer east 0%, outer south-east 0%, outer south 0%, outer south-west 0%, outer west
0%, outer north-west 0%.

Idle drones awaiting orders: 0, 1, 2, 3, 4, 5, 6, 7.
Options for every idle drone (the same numbers for all drones):
1. Search the outer south-west area
2. Search the inner north-east area
3. Search the outer north-west area
4. Search the outer east area
5. Search the outer south area
6. Search the outer north area
7. Search the inner west area
8. Search the inner south-east area
9. Search the inner south-west area
10. Search the inner east area
11. Search the inner south area
12. Search the inner north area
13. Search the outer south-east area
14. Search the inner north-west area
15. Search the outer west area
16. Search the outer north-east area
17. Hold position as a radio relay for 8 ticks
18. Return to base to recharge (at base: wait 2 ticks)

Assign every idle drone one option.
Think briefly (at most four short sentences). Then end your reply with the requested lines, one per
drone, exactly in the form shown, with a single number after each label.
DRONE 0: <option number>
DRONE 1: <option number>
DRONE 2: <option number>
DRONE 3: <option number>
DRONE 4: <option number>
DRONE 5: <option number>
DRONE 6: <option number>
DRONE 7: <option number>

```

**rescue-clustered, NatureSwarm, drone 0 (time step 0)**

```
SYSTEM: You are drone 0 of 8 search-and-rescue drones working from one base station after an
earthquake. The area is 35 by 35 cells with the base in the middle. You fly up to 3 cells per tick
and spot victims within 2 cells. Most victims are rescued when one drone hovers over them for two
ticks; victims trapped under rubble need two drones there at once. A fire is spreading: it kills the
victims it reaches and destroys drones caught in it, and flying next to the flames risks heat
damage. Your battery lasts 30 ticks of flight; you recharge at base, and the autopilot flies you
home when it runs low. Radios reach 12 cells, and drones relay for each other. The team’s goal is to
rescue as many victims as possible, as early as possible. Each drone carries its own record of the
team’s reports: the victim sites drones saw, with how many victims, when and by how many drones,
which sites drones found empty, where each drone has searched and what each drone is doing. Each
tick, drones pass their records only to the drones within radio range of them, not through other
drones or the base station, so news travels from drone to drone, one hop per tick, and does not
depend on the base station. There is no coordinator: each drone decides for itself. A reported site
is offered only while the newest report of it shows victims: a drone that finds a site empty stops
others from being sent there. Go to a site reported by others only when its report is better than
what you know yourself, and trust what you see yourself. A drone waiting alone at a victim trapped

```

**NatureSwarm** 81

```
under rubble calls for a second drone, and the call is passed on with the records. Reports passed on
by other drones fade: a site reported by others is no longer offered once its newest report is more
than 10 ticks old.
USER:
Tick 0 of 60. Battery: 30 ticks of flight left.
You are at base. You are within radio range of the base network.
You have rescued 0 victims so far.
Fire: burning in the outer south-west area; the nearest flames are 13 cells south-west of you.
Since your last decision: The mission starts; you are at base with a full battery.
What the other drones are doing, from your record:
- drone 1 (tick 0): deciding what to do next
- drone 2 (tick 0): deciding what to do next
- drone 3 (tick 0): deciding what to do next
- drone 4 (tick 0): deciding what to do next
- drone 5 (tick 0): deciding what to do next
- drone 6 (tick 0): deciding what to do next
- drone 7 (tick 0): deciding what to do next
Options:
1. Search the inner south area (you and the drones you heard from have seen 0% of its cells)
2. Search the inner north-east area (you and the drones you heard from have seen 0% of its cells)
3. Search the outer east area (you and the drones you heard from have seen 0% of its cells)
4. Search the outer south-west area (you and the drones you heard from have seen 0% of its cells)
5. Search the outer south area (you and the drones you heard from have seen 0% of its cells)
6. Search the outer west area (you and the drones you heard from have seen 0% of its cells)
7. Search the outer north-east area (you and the drones you heard from have seen 0% of its cells)
8. Search the inner north area (you and the drones you heard from have seen 0% of its cells)
9. Search the outer north area (you and the drones you heard from have seen 0% of its cells)
10. Search the inner south-west area (you and the drones you heard from have seen 0% of its cells)
11. Search the inner east area (you and the drones you heard from have seen 0% of its cells)
12. Search the outer north-west area (you and the drones you heard from have seen 0% of its cells)
13. Search the inner south-east area (you and the drones you heard from have seen 0% of its cells)
14. Search the outer south-east area (you and the drones you heard from have seen 0% of its cells)
15. Search the inner north-west area (you and the drones you heard from have seen 0% of its cells)
16. Search the inner west area (you and the drones you heard from have seen 0% of its cells)
17. Wait at base for 2 ticks

Think briefly (at most four short sentences). Then end your reply with the requested lines, each on
its own line, exactly in the form shown, with a single number after each label.
DECISION: <option number>

## **6 Visual results**

```

Supplementary Fig. 21 shows where site assignments went, from stored episodes.

**NatureSwarm** 82



**coordinator**
three smaller models

**a** within district **47%**


SW


NW


NE


SE


**e** within district **47%**


SW


NW


NE


SE


SW NW NE SE
district of the site



**coordinator**
Gemini 4 Argon

**b** within district **80%**


**f** within district **72%**


SW NW NE SE
district of the site



**fixed threshold**
three smaller models

**c** within district **100%**


**g** within district **100%**


SW NW NE SE
district of the site



**NatureSwarm, network relay**
three smaller models

**d** within district **52%**



![](../images/source-p82-1.png)

![](../images/source-p82-2.png)

**h** within district **63%**


SW NW NE SE
district of the site



3%


1%


0.3%


0.1%



![](../images/source-p82-3.png)

![](../images/source-p82-4.png)

![](../images/source-p82-5.png)

![](../images/source-p82-6.png)

![](../images/source-p82-7.png)



![](../images/source-p82-8.png)

![](../images/source-p82-9.png)

![](../images/source-p82-10.png)

![](../images/source-p82-11.png)

![](../images/source-p82-12.png)

![](../images/source-p82-13.png)

**j   How far drones are sent**

same district neighbouring farther


coordinator, Gemini 2.5 Flash-Lite
coordinator, Gemini 3.1 Flash-Lite

coordinator, gpt-oss 20B
coordinator, Gemini 4 Argon



71%
59%
11%
76%
58%
57%
99%
100%



100%


75%


50%


25%


0



![](../images/source-p82-14.png)

![](../images/source-p82-15.png)

![](../images/source-p82-16.png)

![](../images/source-p82-17.png)

**i   Staying local**



**k   District order**


**NW** **NE**















two-level coordinator
NatureSwarm, network relay

bee
fixed threshold




|A4|Col2|B4|Col4|C4|Col6|D4|Col8|
|---|---|---|---|---|---|---|---|
|A3||B3||C3||D3||
|A2|A2|B2|B2|C2|C2|D2|D2|
|A1|A1|B1||C1||D1|D1|



16 32 64 128

drones (one district per eight)



![](../images/source-p82-18.png)

0 50% 100%

site assignments, 128 drones



**SW** **SE**



**Supplementary** **Figure** **21:** **Site** **assignments** **across** **districts.** 128 drones in 16 districts, both worlds, seeds 0 to 2;
three smaller models ( _n_ = 9 episodes per world and design) and Argon ( _n_ = 3). Site assignment: order or choice
sending a drone to a site. **a–h**, Mean share of assignments from row district to column district (log colour; white,
none; outlined blocks, map quarters; number above, within-district share). **i**, Within-district share by team size
(Argon from 32 drones). **j**, Assignments by inter-district distance. **k**, Axis district order (large dot, first).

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

