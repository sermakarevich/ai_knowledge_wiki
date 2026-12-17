# **Discussion**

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
