# **Results**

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
