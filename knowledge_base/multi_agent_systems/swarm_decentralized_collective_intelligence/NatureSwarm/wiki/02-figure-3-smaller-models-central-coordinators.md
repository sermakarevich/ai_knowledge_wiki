> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Figure 3: Smaller models’ central coordinators fell behind as teams grew
**In one sentence:** As teams grow, smaller models’ central coordinators fall behind because one call that reads every report and assigns every drone accumulates duplicate and misplaced orders — a decline a law fitted on 8–32 drones predicts, and that keeping every span small or sharing a record of searched sites avoids — while NatureSwarm also holds up better than central designs under failures and delays.
## Key points
- Matching the coordinator to the drones’ token budget (batches of up to eight drones) or to their number of calls (one call per idle drone) did not stop its decline, because every call still read every report and the orders already given in that time step.
- A message board, where each drone posts what it is doing and sees and decides only for itself, fell by 2.6 points per doubling of team size from 8 to 128 drones, against 8.4 for the central coordinator and 0.6 for NatureSwarm; at 128 drones it rescued 68.1% of victims against 81.6% for NatureSwarm.
- The coordinator’s cost lies in tracking the whole team’s assignments: for Gemini 3.1 Flash-Lite, duplicate orders rose from 12% of site orders with eight drones to 51% with 128, and one replayed 32-drone reply sent seven more drones to a site with one trapped victim and four drones already there or on their way, although it repeated both facts.
- A greedy planner without a language model, which tracks assignments exactly, removed the decline, but it needs every report in one place and lost 32.2 points under radio loss.
- The fitted law _S_(_N_) = _S_8 − _β_ log2(_N_/8) predicted coordinators’ rescues at 64 and 128 drones within 3.2 points on average for six of seven models when fitted only on 8–32 drones; gpt-oss 20B fell behind faster than predicted.
- The law placed the span of control at 9.4 drones for Gemini 2.5 Flash-Lite and 19.9 for Gemini 3.1 Flash-Lite, close to the observed crossings at about 10 and 21 drones, while Argon’s and Gemini 3.6 Flash’s coordinators led their own response-threshold drones up to 128 drones.
- Across seven models, a coordinator’s loss per doubling correlates at 0.83 with how fast its share of orders into another district rises, and setting the loss from that rise (measured at 8–32 drones) predicted all seven models within 3.2 points on average, gpt-oss 20B included.
- Averaged over four models, NatureSwarm with network-wide sharing outperformed the central coordinator in all five disrupted missions, rescuing 24.1 points more under radio loss, and weaker models’ coordinators lost 17.8 points under a silent base whereas no other design dropped more than 4.4 points.
---
## Figure 3: Smaller models’ central coordinators fell behind as teams grew

**Figure 3** caption, as given in the chunk:

- **a**, NatureEnv score (out of 100) of the six designs run in every mission (columns), by mission family (rows) and over all 24 missions. Boxes mark the highest score in each row.
- **b**, The same 24 missions for five designs, among them **NatureSwarm** with network-wide sharing and a message board that all agents read. **NatureSwarm** was built after the runs of **a**, so these designs ran on new seeds and with two new models. Bottom rows, two disrupted missions.
- **c**, Score over all missions by model, with the coordinator filled.
- **d**, One task with 8, 32 and 128 drones. Page heights show the prompt tokens of one coordinator call and of one response-threshold drone’s call.
- **e**, Victims rescued by team size.
- **f**, Victims rescued by team size for each model, with the coordinator’s episodes as dots. The dashed line is the matched control: the coordinator chooses for each drone among that drone’s district options, at the drones’ pace. Numbers at the bottom give the coordinator minus response-threshold drones with 128 drones.
- Symbols: grey squares are coordinators for each district (with eight drones, one district: the coordinator itself; not run with gpt-oss 20B); light violet triangles are the two-level coordinator; dark red diamonds are **NatureSwarm** in its default setting, run by the same model (by Argon with 32 to 128 drones). In Argon’s panel, the dotted line shows the smaller models’ decentralized teams; Argon’s coordinator ran with 8, 32, 64 and 128 drones.
- Panels **d** and **e** show means of the three smaller models. Supplementary Figs 8 to 11 give more detail.

## A message board separates reading every report from assigning every drone

The chunk opens mid-argument on the coordinator matched to the drones’ budget: “We also matched the coordinator to the drones’ prompt-token budget, calling it for batches of up to eight drones, or to their number of calls, with one call per idle drone. Neither stopped the decline, because every call still read every report and the orders already given in that time step (Fig. 4d).”

As in the shared message pools of LLM multi-agent systems [8], each drone on a board posts a short message on what it is doing and what it sees, reads every post and decides only for itself.

| Measure, 8→128 drones unless stated | Message board | Central coordinator | NatureSwarm |
|---|---|---|---|
| Rescues lost per doubling | 2.6 points | 8.4 points | 0.6 points |
| Victims rescued with 128 drones | 68.1% | — | 81.6% |
| Area searched by the end | 76% | — | 92% |
| With 1,024 drones: tokens read per call | 47,618 tokens of posts | — | — |
| With 1,024 drones: victims rescued | 70.8% | — | 81.4%, at 19 times the price of an episode (Fig. 2f) |

Drones on the board had chased sites that others posted, 28% of them in other districts. Run by Argon with 32 to 128 drones, the board rescued 11.3 points fewer victims than Argon’s **NatureSwarm** and 15.6 fewer than its central coordinator, and its drones searched 85% of the area by the end, against 93% and 97% (Supplementary Note 14).

> “Reading every post did not give the drones what the record of NatureSwarm gives them, a map of where others have already searched.”

## The coordinator’s own errors show where the cost lies: in keeping track of the whole team’s assignments

- In a replayed 32-drone episode, a central coordinator sent seven more drones to a site with one trapped victim and four drones already there or on their way, although its reply repeated both facts (Fig. 5a).
- For Gemini 3.1 Flash-Lite’s coordinator, duplicate orders — which send drones to a site that already has enough — rose from 12% of site orders with eight drones to 51% with 128.
- A greedy planner without a language model, which tracks assignments exactly, removed the decline (Fig. 4c), but like the coordinator it needs every report in one place and lost 32.2 points under radio loss.
- Decentralized drones erred differently: they acted on ageing records (Fig. 5b).

Figure 5 shows one call in each of two 32-drone episodes run by Gemini 2.5 Flash-Lite (simple world, seed 2): the coordinator at time step 18 (**a**) and drone 29 of **NatureSwarm**, run without fading, at time step 37 (**b**). The chunk’s summaries of the two excerpts are:

> “It read the right numbers and wrote orders that ignored them.”

> “It chose consistently with a record that was out of date.”

![Figure 5a–b: one coordinator call and one NatureSwarm drone choice in 32-drone episodes](images/source-p11-1.png)

![Figure 5a–b: maps of the orders or choices of a single reply or step](images/source-p11-2.png)

## A law fitted on small teams predicts the decline

Because a central coordinator’s prompt and reply grow with the team while each drone’s stay the same, its results in small teams should predict the team size at which it falls behind. The fraction of victims the coordinator rescues, _S_, falls linearly in the logarithm of team size _N_ (Methods M5):

_S_(_N_) = _S_8 − _β_ log2(_N_/8), &nbsp; _N_\* = 8 · 2^[(_S_8 − _T_)/_β_] &nbsp; (1)

where _S_8 is the eight-drone coordinator score, _β_ is the loss per doubling, _T_ is the same model’s response-threshold score and _N_\* is the span of control, the team size at which the central coordinator falls behind them. The law is judged by its predictions for team sizes and models it was not fitted on, and was formulated after most experiments had been run.

| Model | Fitted-law span of control _N_\* | Observed crossing / behaviour |
|---|---|---|
| Gemini 2.5 Flash-Lite | 9.4 drones | about 10 drones |
| Gemini 3.1 Flash-Lite | 19.9 drones | about 21 drones |
| gpt-oss 20B | below eight | coordinator trailed at every size, and fell behind faster than predicted at 64–128 drones |
| Argon; Gemini 3.6 Flash | — | coordinators led their own response-threshold drones up to 128 drones |

Fitted on each model’s runs with 8 to 32 drones, the law predicted the central coordinators’ rescues with 64 and 128 drones within 3.2 points on average for six of seven models (Fig. 4e,f). Figure 4f compares predicted against observed rescues for the 17 larger teams, none of them fitted.

Coordinators whose share of wasted orders — those that send a drone into another district — rose more steeply with team size also lost rescues faster. Across seven models, the two correlate at 0.83 (Fig. 4g). Setting each model’s loss per doubling from this rise, measured with 8 to 32 drones, predicted all seven models within 3.2 points on average, gpt-oss 20B included (Supplementary Note 4). In Figure 4g, gpt-oss 120B (run with 8 to 32 drones only) lost less than its rise in such orders implies.

![Figure 4g: each model’s loss per doubling against the rise in its orders into another district](images/source-p9-10.png)

Predictions written down before their data existed had a mixed record (Supplementary Note 4):

- The projection that Argon’s central coordinator would fall behind by 1,024 drones failed, and the prediction that it would trail in real time held (Fig. 6d).
- Four models had never run as coordinators in RescueEnv when the law was written. For each, teams of 8 to 32 drones were run, the rise in orders into other districts was measured and turned into a loss per doubling, and only then were larger teams run. These predictions erred by 5.01 points on average, just above the 5-point bar set.

The law also says how a central design could keep up: by keeping every span small. Coordinators for each district, which keep every span at eight drones, matched response-threshold drones with 128 drones where the work split into districts known in advance, but fell behind **NatureSwarm** where the work of one district spilled into another. A two-level coordinator, in which group coordinators report to a top coordinator, rescued fewer victims than response-threshold drones with every smaller model from 16 drones on (Fig. 3f and Supplementary Note 10).

## NatureSwarm holds up under failures and delays

Because every report and order passes through the central coordinator, one failure or one misleading report can affect the whole team. Five missions each had one disruption: in RescueEnv, radios reached a quarter of their usual range, the base fell silent mid-episode, or faulty drones reported victims that did not exist; in NatureEnv, two scripted lying scouts praised the poorest nest cavity every round, or the shortest trail was blocked early. Averaged over four models, **NatureSwarm** with network-wide sharing outperformed the coordinator in all five missions (Fig. 6a). Figure 6a’s means are over 12 model-seed combinations, and its open diamonds are **NatureSwarm** in its default setting, run by two Gemini models on eight new seeds.

| Disruption (defence) | Exact result in the chunk |
|---|---|
| Radio loss (quarter range) | **NatureSwarm** (network-wide sharing) rescued 24.1 points more than the coordinator, a lead held on 14 new world instances; in its default setting rerun by two models on new seeds, it led by 12.2 points |
| Silent base | Default-setting **NatureSwarm** led by 16.7 points on new seeds; smaller models’ coordinators lost 17.8 points, whereas no other design dropped more than 4.4 points; Argon’s coordinator was affected too (Supplementary Note 7) |
| Lying scouts | Smaller models’ coordinators chose the praised cavity in 94% of episodes (Fig. 6b); the bee design and Argon’s coordinator never chose it; **NatureSwarm** with network-wide sharing chose it in a third of episodes |
| Message board, silent base | A board relayed by the drones’ radios kept working and lost little, but trailed **NatureSwarm** by 4.2 to 10.1 points in the four 8-drone missions with and without a disruption (Supplementary Note 14) |

> “Rating only what one has seen, as bee scouts do, guards against such reports better than sharing more.”

Network-wide sharing chose the liars’ cavity in a third of episodes because sharing through the whole network passes the liars’ repeated praise to every drone in contact.

Against three strong central designs — a coordinator that keeps or changes a greedy planner’s assignments, a two-level coordinator, and a coordinator that decides for each drone’s own district at every time step — in 64-drone worlds where no district stands alone (one shared area, and a coupled world in which drones must cross districts for some victims): when the base fell silent or radio range was cut, **NatureSwarm** rescued more than each of them, by 9.9 to 46.9 points in all 12 tests, while with reliable links the planner-assisted coordinator rescued slightly more.

**Real time.** Decentralized designs also gain where the fire keeps spreading while a model writes its reply; each call takes simulated time set by its length and the model’s speed, a central coordinator starts its next call only when the last has returned, whereas decentralized drones call their models side by side. In worlds with 8 to 64 drones and slow, lossy links, drones under smaller models’ coordinators spent more than a third of their time waiting for orders, decentralized drones almost none, and **NatureSwarm** with network-wide sharing rescued 9.3 points more (Fig. 6c). The seven decentralized designs in Figure 6c waited 1 to 2% of time steps and changed by −6 to +4 points.

![Figure 6c: score change under slow, lossy links against time spent waiting for orders](images/source-p12-6.png)

Argon’s central coordinator lost its turn-based lead once the world kept moving during calls: **NatureSwarm** run by Argon rescued nearly every victim with 32 and 64 drones, 18.9 points more than Argon’s coordinator over 20 world instances (Fig. 6d), and still rescued 11.8 points more with at most four calls in flight per team on other worlds. In one shared area whose victims grew with the team, Argon’s coordinator fell from 72% of victims rescued with 16 drones to 21% with 64, as its drones spent more time waiting; drones that share nothing, each finding victims near itself, still rescued about 90% (Supplementary Note 9).

**Hybrid switch.** Can a team keep a coordinator where it helps and leave it where it fails? In **NatureSwarm** with a coordinator, the drones follow the coordinator and decide for themselves once nine idle drones await orders, half of a reply’s orders cannot be used, or the base falls silent (Fig. 2c). In teams of eight run by two models on new seeds, this switch rescued 16.8 points more than the central coordinator when the base fell silent or radios lost range and did as well without a failure, and as teams grew it chose the better of the two designs (Fig. 2d,e).

## Counties outperform state coordinators in an epidemic

This section heading and its opening passage end the chunk. PandemicEnv asks whether the same mechanisms help in a different kind of task, built on real data, in which agents spend a shared budget. A new variant spreads along commuting links, and an alert cuts the onward spread of the cases a county has found (Methods M1). Under **NatureSwarm**, a county whose testing teams find the variant calls its two strongest commuting partners, their pooled evidence raises the alert, and each county’s model decides where its teams test. Counties without a finding raise general alerts by response thresholds: a county raises one once its own count of reported cases passes a threshold that rises while alerts outrun the shared budget and falls while the budget goes unspent. An automated search over 104 combinations of these mechanisms on the development region chose the same general alerts (Supplementary Note 13).

**Covers:** Figure 3 caption (“Smaller models’ central coordinators fell behind as teams grew”); the message-board and coordinator-errors passage (p. 8); “A law fitted on small teams predicts the decline” including Figure 4 (pp. 9–10); “NatureSwarm holds up under failures and delays” including Figures 5 and 6, the real-time passage and the hybrid coordinator switch (pp. 10–13); and the opening of “Counties outperform state coordinators in an epidemic” (p. 13).
