# **Figure 3:** **Smaller models’ central coordinators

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
