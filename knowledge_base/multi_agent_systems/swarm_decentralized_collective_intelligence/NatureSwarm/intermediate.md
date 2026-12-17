> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# NatureSwarm: Nature-Inspired Coordination for Large-Scale LLM Multi-Agent Systems — Intermediate

## The problem

Most large multi-agent systems for language models borrow their organisation from a human firm: one manager agent reads every
report and assigns every other agent. That works while the team is small, because the manager can hold the team in one prompt
and still answer one order per agent. As the team grows, that one reply must read more reports and write more orders, agents
wait idle while the world moves on, and every report and order passing through the manager means one failure can stop the whole
team. Management theory calls the limit on how many members one manager can direct the span of control. The question is whether
mechanisms from animal collectives — bees, ants, bird flocks, fish schools, wolf packs, slime moulds and fireflies, which work
with nobody directing the whole — still help language-model agents, for whom a coordinator is in principle available because one
agent can read everything that fits in its context window.

NatureSwarm is tested against that manager design, and against ten other designs, in three simulated test beds with the task,
simulator options and scoring held fixed within each comparison: NatureEnv, collective decisions such as nest-site choice;
RescueEnv, drone search and rescue scored by victims rescued before a spreading fire arrives; and PandemicEnv, county epidemic
alerts and hospital transfers scored under a shared budget. Every agent in a comparison runs the same model and chooses among
options the simulator lists, so a design changes only who decides and what each agent reads. Team size, link failure, false
reports and model-call time all vary, which makes the conclusion conditional — central control pays below a measurable span and
under reliable, paused conditions, and local control pays beyond it or when those conditions break.

## Main ideas

1. **Span-of-control law.** A coordinator's score falls by a model-specific amount with each doubling of team size, written
   S(N) = S8 − β log2(N/8), where S8 is that coordinator's score with the smallest tested team compared against its scores at
   the larger sizes being predicted. Its span of control is the team size where that falling line crosses
   response-threshold agents run by the same model, so the span always compares that coordinator with a local baseline for
   the exact model, never a universal headcount. A companion form sets the loss per doubling, β, from g, the rise per
   doubling in orders sent into another district, scaled by κ estimated across models, tying the decline to misplaced
   orders rather than to prompt length alone.

2. **Local shared record with fading reports.** In NatureSwarm no agent gives orders: each agent chooses only its own next
   action from a record it carries and merges with nearby agents. That record notes where work is finished, who saw what and
   when, observer counts, sites found empty and what teammates are doing. Other agents' reports fade after a fixed age
   rather than staying valid indefinitely, so stale sites stop being offered, while an agent trusts its own sightings over
   reported ones. The record is partial and ageing by design, and the model's judgement over that partial record is part of
   the mechanism, not a defect.

3. **Mechanisms chosen per task and fixed before testing.** NatureSwarm is not one fixed organisation but mechanisms selected
   for each task on development worlds and then held fixed, after which the organisation agents produce stays free to change
   as they decide from what they currently know. RescueEnv selection came from evolving whole organisations, PandemicEnv
   selection from an automated search over many alert-mechanism combinations on a development region, and NatureEnv from
   composition before its runs. Fixing mechanisms before testing is what makes the held-out results below meaningful: the
   tested teams were not the teams used to choose the design.

4. **Response thresholds and budget-paced alerts.** From social-insect task allocation, a response-threshold agent takes a
   task once posted need passes its own threshold, so its prompt stays nearly constant as the team grows around it, unlike a
   coordinator prompt that grows with the team. In PandemicEnv the same idea paces a shared budget: a county with no
   finding raises a general alert when recent cases reach its own threshold, and that threshold falls while alerts underuse
   the spare budget and rises while they overuse it. Local agents regulate shared resources against what remains, instead of
   one coordinator spending early in the wrong places.

5. **A coordinator switch that agents can leave.** NatureSwarm with a coordinator starts under central control and switches
   permanently to local decisions on signals agents or the simulator observe themselves, such as idle agents queueing for
   orders, many orders in one reply being unusable, or prolonged loss of base contact, each instead of the normal
   promptly-served case. This mirrors honeybee foragers switching after unloading delays. The design is conditional control:
   keep the coordinator while it serves promptly, and leave it on local evidence when it stops doing so, rather than fixing
   one organisation for all sizes and link conditions.

## How it works

A central coordinator reads every report and, in a single reply, assigns every idle agent among all options in all districts; a
NatureSwarm agent reads only its own record and answers with one choice for itself. In RescueEnv, a drone's record contains a
searched-area map passed only between radio neighbours, so coverage spreads hop by hop without the base; victim reports with
observer counts and timestamps; empty sites; and teammates' current tasks. The drone calls for a second drone when waiting alone
at a trapped victim, treats a site found empty as empty, and takes a reported site only when the report beats its own knowledge.
In NatureEnv, agents pool reports at a roost keeping only the newest report of each option, recheck sites before committing by
quorum, and pool headings in migration. In PandemicEnv, a county finding the variant calls its strongest commuting partners,
pooled evidence can raise an alert, and each county's model still places its testing teams. The pattern is constant: neighbours
supply the information, thresholds supply the pacing, and each agent still decides for itself.

Mechanisms were ablated and evolved, not just asserted. Removing the searched-area map cost 6.5 points at the largest tested
RescueEnv size compared with intact NatureSwarm at that size, while switching the evolved 64-drone setting from neighbours to
network-wide sharing cost 16.3 points compared with the neighbour default at that size. Running that same evolved design as a
fixed program cost 13.4 points compared with the language model judging a partial, ageing record at that size, because a program
assigns well from a complete central record but not from a drone's own. Evolution of 161 organisations in seven populations of
ten over five generations each ended with a decentralised winner in every population run by the smaller models compared with the
mixed starting populations, and six of the seven winners used NatureSwarm mechanisms compared with the coordinator designs they
displaced. District leases and a reversible return to the coordinator did not gain over plain NatureSwarm under both of their
registered tests against NatureSwarm without a coordinator, so the retained switch is the simple one-way exit described above.

## Evidence

Central control wins small. In NatureEnv, the coordinator scored 74.9 of 100 pooled across its models against 65.1 of 100 for
the runner-up bee colonies, a lead of 9.8 points over that runner-up, and on eight harder held-out missions its 73.4 against
NatureSwarm's 70.0 left no design above it with an interval excluding zero against the coordinator. With the smallest RescueEnv
teams, coordinator and NatureSwarm were level against each other. Past the span, the picture reverses: growing RescueEnv teams
grew the coordinator prompt from 965 tokens with the smallest team to 13,796 tokens with the largest growth-study team, each for
one reply assigning every idle drone, against response-threshold drones reading roughly 1,070 to 1,180 tokens at every size
compared with that growing coordinator prompt. Smaller models' coordinators fell behind response-threshold drones by 10.0 points
per doubling in all 18 model, world and seed combinations compared with those drones, rescuing 41.3% of victims at the largest
size against 79.2% for response-threshold drones and 81.6% for NatureSwarm run by the two Gemini models at that size, while
gpt-oss 20B's coordinator rescued 15.0% against 72.9% for its own NatureSwarm at that size. Duplicate site orders for one
coordinator rose from 12% of its site orders with the smallest teams to 51% with the largest compared with its own smaller-team
rate. Giving the coordinator only each drone's own district options removed 47% of its decline compared with the unrestricted
coordinator, deciding at twice the pace removed only 9% of that decline compared with the slower pace, and matching its token
budget or its call count to the drones' stopped neither decline compared with the unmatched coordinator — so deciding for the
whole team, not prompt length, call count or pace, drives the fall.

A law fitted on small teams predicted that fall. Fitted on teams from eight to thirty-two drones, it placed the span at 9.4
drones for Gemini 2.5 Flash-Lite against an observed crossing near 10 drones for that model, and at 19.9 drones for Gemini 3.1
Flash-Lite against an observed crossing near 21 drones for that model, each against response-threshold drones run by the same
model. That fitted law predicted rescues at the next two larger sizes within 3.2 points on average for six of seven models
compared with their observed rescues, with gpt-oss 20B falling faster than its fitted line; setting loss per doubling from the
rise in cross-district orders, with κ = 0.69 estimated across models, predicted all seven models within that same 3.2-point
average error compared with observed rescues, with a correlation of 0.83 across those seven models between loss per doubling and
the rising cross-district share. A frontier model moves the span without abolishing it: Argon's coordinator led NatureSwarm run
by the same model by 4.3 points across mid-sized teams in turn-based time compared with that NatureSwarm, and stayed nearly
level with decentralised teams at 1,024 drones compared with the smaller models falling behind by then.

Sharing everything is not the remedy, and failures favour local control. A message board fell by 2.6 points per doubling
compared with 8.4 points per doubling for the central coordinator and 0.6 points per doubling for NatureSwarm over the same
growth, rescuing 68.1% of victims at the largest size against NatureSwarm's 81.6% at that size while searching 76% of the area
against NatureSwarm's 92%. Under disruption NatureSwarm led the coordinator in all five disrupted missions averaged over four
models compared with the coordinator in each mission, rescuing 24.1 points more under radio loss than the coordinator under that
loss; weaker models' coordinators lost 17.8 points under a silent base compared with their own working-base results, while no
other design dropped more than 4.4 points compared with its own undisturbed result. Smaller coordinators chose the cavity
praised by two lying scouts in 94% of episodes compared with bee colonies that never chose it by rating only inspected sites,
while network-wide NatureSwarm chose it in a third of episodes compared with the coordinator's 94% because repeated praise
reached every drone in contact. In real time, where fire spreads while a model writes, coordinator drones spent more than a
third of their time waiting compared with almost none for decentralised drones, and NatureSwarm rescued 9.3 points more under
slow, lossy links compared with the coordinator under those links; Argon's NatureSwarm rescued 18.9 points more than Argon's
coordinator over twenty world instances in real time compared with that coordinator, reversing Argon's 4.3-point turn-based lead
for its coordinator compared with the same-model NatureSwarm, despite a pipelined coordinator and capped concurrency against
NatureSwarm. The switch rescued 16.8 points more than the central coordinator when the base fell silent or radios lost range
compared with that coordinator under the same failure, and matched it without a failure compared with the same coordinator
working normally. Price does not decide it: Gemini 2.5 Flash-Lite's NatureSwarm read 4.5 to 6.3 times as many prompt tokens as
Argon's coordinator compared with that coordinator per episode, yet cost a fifth to a third as much per episode compared with
it, US$1.94 against US$7.04 at 1,024 drones for the two model-and-design combinations.

The pattern repeats beyond drones, and stronger central designs only partly escape it. In PandemicEnv, NatureSwarm run by two
smaller models averted 43.8 points more of the variant's infections and 17.4 points more of all infections than state
coordinators run by the same models across county networks tested from 16 to 1,024 counties compared with those coordinators,
coming within 3 points of an oracle that sees the variant at 1,024 counties compared with that oracle. A message board averted
only 15.5% of the variant's infections at 256 counties compared with NatureSwarm's 87.6% at that county count. A detection
program given the same general alerts averted 0.6 points more of the variant than NatureSwarm with the same alerts compared with
NatureSwarm, so budget pacing carries the gain, while state coordinators given those same alerts still averted 39.3 points less
of the variant than NatureSwarm with them compared with NatureSwarm, because they spent most of the budget early on counties
without the variant. A coordinator answering every text case in one reply fell from 84.0% correct with four agents to 28.7% with
64 agents compared with its own smaller-team accuracy, at 14.8 points per doubling, while neighbour exchange stayed near 78%
from eight agents onward compared with that coordinator at the same sizes; a hospital transfer centre's overflow disadvantage
against NatureSwarm hospitals rose by 0.187 patient-days per 100 beds per day with each doubling compared with NatureSwarm,
positive in all six region-and-model combinations compared with NatureSwarm. A greedy planner without a language model removed
the scaling decline compared with the language-model coordinator, but lost 32.2 points under radio loss compared with its own
reliable-link result because it still needs every report centrally. District coordinators keeping every span at the smallest
tested size matched response-threshold drones at the largest size where districts stood alone compared with those drones, but
fell behind NatureSwarm where work crossed districts, rescuing 58.2% in a coupled world at 64 drones compared with NatureSwarm's
74.0% in the same coupled world at that size. A planner-assisted coordinator beat NatureSwarm by 3.8 to 5.9 points with reliable
links compared with NatureSwarm in the shared and coupled worlds, yet lost to it by 9.9 to 46.9 points in all twelve silent-base
and radio-loss tests compared with NatureSwarm under those failures. A classical consensus auction pooling records within
radio-connected groups beat NatureSwarm in 10 of 19 conditions compared with NatureSwarm and held up under failures that stalled
central designs compared with those designs, showing decentralised allocation helps whether a program or a language model
chooses.

## How to apply it

Measure first, with the intended model and task. Run the central coordinator at a small team size, then at double that size,
then at double again, so each larger team is compared directly with the previous smaller one under the same model and task, and
fit the span-of-control law against a local baseline run by the same model. Track wasted assignments as you scale — duplicates
and orders crossing district or group boundaries — because their rise per doubling predicted loss per doubling across models
compared with fitting the fall alone. Below the span it gives, with reliable links and a world that waits for replies, keep the
coordinator, since small-team evidence favours it compared with the nature-inspired alternatives tested beside it.

Above the span, match the escape to the failure. If work divides into groups known in advance, give each group a coordinator
kept below its span compared with one coordinator spanning the whole team. If work crosses those groups, let agents choose their
own tasks from local reports compared with subgroup coordinators that cannot move work across boundaries. If links are reliable,
restrict the coordinator to each agent's own options or hand assignments to a planner tool, because restricting wide choice
removed the largest share of the decline compared with the unrestricted coordinator. If links can fail or replies arrive late,
add a self-triggered exit on locally observed signals — idle agents queueing, unusable orders accumulating, or lost contact —
compared with permanent central control, even with a frontier model, because a stronger model widens the span without removing
waiting or single-point failure compared with its own turn-based results.

Copy the two budget and evidence lessons wherever they fit. Where false reports are possible, act on first-hand evidence and
keep sharing between neighbours compared with network-wide repetition of others' claims, since repeated praise fooled even
decentralised teams compared with their local-record results. Where agents spend a shared budget, let each agent act on its own
load against a threshold set by what remains of the budget compared with a coordinator spending early in wrong places, copying
the pacing even if a central program runs the alerts because pacing carried the epidemic gain compared with the same alerts run
centrally. Where a task can be written as a cost for each agent and option, run a classical auction within each connected group
as a strong reference compared with the language-model team, and expect decentralised allocation to hold up under failures
compared with central designs that cannot fall back.

Bound the claim before deploying it. The evidence comes from simulations in which each agent's model chooses among options the
simulator lists compared with open-ended real tasks, with one prompt per design at one temperature and no retries for unusable
replies compared with that single-prompt setup, and scaling rests on three smaller models and one frontier model from two
developers compared with the wider variety a deployment might use. The span law assumes constant loss per doubling with no floor
or ceiling for teams growing by districts compared with the district growth it was fitted on, was fitted after most runs
compared with those runs, and its five registered tests had a mixed record compared with their pre-stated predictions, including
the frontier coordinator still leading NatureSwarm at 1,024 drones compared with its projected crossing by then. So test local
decisions, subgroup coordinators, restricted choices, planner tools and the exit switch against your own coordinator at your own
sizes, and keep human oversight where simulated decisions would set real epidemic alerts or move real patients, because the
epidemic and hospital tasks use public data and published models but their decisions here are simulated compared with those
models, not validated against real outcomes.
