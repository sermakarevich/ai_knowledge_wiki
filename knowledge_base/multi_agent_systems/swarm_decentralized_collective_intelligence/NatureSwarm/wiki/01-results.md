> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Results

**In one sentence:** Central coordinators lead small LLM-agent teams, but as teams grow they fall behind nature-inspired decentralized designs such as NatureSwarm and response-threshold drones, mainly because deciding for the whole team in one reply becomes the bottleneck.

## Key points

- In NatureEnv's small teams, a central coordinator scored highest with each of eight models, 9.8 points ahead of the runner-up bee design; NatureSwarm, built after those runs, matched the coordinator on new seeds and with two further models, as did a message board every agent reads, and in RescueEnv teams of eight the coordinator and NatureSwarm were level.
- In RescueEnv, growing teams from 8 to 128 drones by districts of eight grew the coordinator's prompt from 965 to 13,796 tokens because it had to read every report and assign every idle drone in one reply every second time step, while a response-threshold drone read only 1,070 to 1,180 tokens at every size and made one choice.
- The gap between the smaller models' central coordinators and response-threshold drones widened by 10.0 points with each doubling of team size, in all 18 combinations of model, world and seed; at 128 drones, coordinators rescued 41.3% of victims against 79.2% for response-threshold drones.
- NatureSwarm in its default setting rescued 81.6% with the two Gemini models at 128 drones and 72.9% with gpt-oss 20B, whose coordinator rescued 15.0%; the decentralized teams also reached half of the victims sooner, and the decline held on 14 new worlds and ten further seeds.
- A coordinator kept its lead longer where a misplaced order cost less — in one shared area it fell behind only at 64 drones — and with a stronger model: Argon's coordinator led NatureSwarm run by the same model by 4.3 points across 32 to 128 drones and stayed nearly level up to 1,024 drones, where Gemini 2.5 Flash-Lite's decentralized teams came within 3.0 points of it at under a third of the price per episode.
- Giving the coordinator only each drone's own district options removed 47% of its decline, whereas deciding at every time step instead of every second one removed 9%, separating the burden of deciding for the whole team from the delay between decisions.
- NatureSwarm's mechanisms are chosen per task on development worlds and fixed before testing — in RescueEnv each drone keeps a searched-areas record passed only to neighbours and fading after 10 time steps — while "The mechanisms are fixed, and the organization they produce is free to change" as agents keep deciding from what they currently know.

---
## Why a central coordinator meets three limits

Multi-agent LLM systems divide work among parallel agents, coordinate parties holding different information or acting in different places, and simulate populations and societies. Many borrow their organization from human firms: a manager agent assigns roles and tasks, reads every report and gives every order.

That coordinator's work grows with its team. With eight drones it reads eight reports and writes eight orders; with 128 it must read 128 reports and, in a single reply, assign every idle drone without overstaffing any site. That reply takes time while the fire spreads and drones wait idle, and because every report and order passes through the coordinator, no drone gets orders if it fails. A coordinator therefore meets three limits as its team grows: the load of deciding for every agent, the delay while agents wait for its replies, and the risk that its failure stops the whole team.

Management theory calls the limit on how many people one manager can direct the span of control. Any coordinator agent meets a form of this limit because the team's information and decisions all pass through one channel of fixed bandwidth — each call reads only what fits in the model's context window and writes one reply, while the world moves on. One study of three to nine agents had found the best organization depended on the task, and how best to organize hundreds or thousands of agents remained open.

## Natural collectives as the alternative

Bird flocks, honeybee swarms and ant colonies — with hundreds, tens of thousands or millions of members respectively — coordinate with no one directing the whole. Each member acts on what it senses nearby, and through these local interactions the group keeps working when members are lost, chooses new nest sites and divides labour. A honeybee swarm needing a new nest, for example, commits only once the number of scouts at one site reaches a threshold, a quorum.

Such mechanisms answer each coordinator limit: load, because each member reads only what is near it; timing, because no member waits for an order; and robustness, because no single member can stall the group. The open question for LLM agents is different from robots: one LLM agent can, in principle, read everything that fits in its context window, so a team can have the coordinator animal groups lack. Whether mechanisms that evolved without a coordinator still help when one is available is the comparison this work makes, in three test beds where teams grow to 1,024 LLM agents, the central coordinator or its links fail, and model calls take time.

## Three test beds and twelve designs

Figure 1 compares twelve designs: four not from nature — the coordinator, a message board every agent posts to and reads with no organizer, agents that broadcast every message, and agents that share nothing — and eight following natural collectives, each built on one mechanism of social insects, bird flocks, fish schools, wolf packs, slime moulds or fireflies.

![Figure 1: test beds for organizing multi-agent systems of LLMs](images/source-p3-1.png)

The three settings are:

- **NatureEnv** — 24 missions of collective decisions animal groups face, in four families (nest-site choice, foraging, competition between colonies and migration), scored 0 to 100 by the group's outcome, such as the quality of the chosen cavity.
- **RescueEnv** — after the CREW-Wildfire benchmark, drones search a burning area for victims; teams grow by districts of eight drones, each with its own victims. Scored by the share of victims rescued in 60 time steps.
- **PandemicEnv** — built on public United States data and published county-level models; county health departments respond to a new variant and hospitals transfer patients during a surge. Scored by the share of a new variant's infections averted with a fixed budget of alerts.

## Results setup

All three test beds use the same comparison: every agent in a team runs the same LLM and chooses among options the simulator lists, so a design changes only what each agent reads and who decides. Designs ran on the same worlds and random seeds, and differences are given in percentage points.

The team-growth experiments used three smaller models — Gemini 2.5 Flash-Lite, Gemini 3.1 Flash-Lite and gpt-oss 20B — and a frontier model, Gemini 4 Argon (hereafter Argon); further models joined single studies, 19 in all.

## NatureSwarm's mechanisms

In NatureSwarm each agent chooses only its own next action, from a record its task's mechanisms build:

- **RescueEnv:** the record shows where drones have searched — a trace of finished work others read (stigmergy) — and which victim sites the drone has seen itself. It passes only between neighbours and fades after 10 time steps. On development worlds this setting won an evolution of organizations for large teams.
- **NatureEnv:** agents pool reports at a roost that all read; newer reports replace older ones at the roost.
- **PandemicEnv:** counties call their commuting partners and raise alerts by response thresholds.

The missions with a disruption ran an earlier RescueEnv setting that passed records through the whole radio network, called here, with the roost, network-wide sharing; rerun with the default setting, these missions changed by less than one point on average.

> "These results tell when a team of LLM agents should have a coordinator: it depends on the team's size and model, on how reliable its links are and on how long its model calls take."

## Central coordinators lead small teams and fall behind as teams grow

Where a coordinator should do best — small teams with reliable links — it scored highest in NatureEnv with each of eight models, 9.8 points ahead of the runner-up bee design, whose scouts rate only sites they have inspected and commit at a quorum. NatureSwarm matched the coordinator on new seeds and with two further models, as did a message board, and in RescueEnv teams of eight coordinator and NatureSwarm were level.

Growing RescueEnv from 8 to 128 drones by adding districts of eight: the coordinator hears every drone through the connected base stations and, every second time step, assigns all idle drones in one reply, choosing for each among the sites and areas of every district.

| Team size | Districts | Coordinator prompt | Orders in one reply |
| --- | --- | --- | --- |
| 8 drones | 1 | 965 tokens | 8 |
| 32 drones | 4 | 3,533 tokens | 32 |
| 128 drones | 16 | 13,796 tokens | 128 |

A response-threshold drone instead takes a task once the need the base posts for it passes the drone's own threshold, as workers do in social insects, and read 1,070 to 1,180 tokens at every size.

As teams grew, response-threshold drones and NatureSwarm held their rescues nearly steady, while the smaller models' coordinators fell behind by 10.0 points per doubling, in all 18 combinations of model, world and seed:

| Design at 128 drones in RescueEnv | Victims rescued |
| --- | --- |
| Central coordinators (smaller models) | 41.3% |
| Response-threshold drones | 79.2% |
| NatureSwarm, two Gemini models | 81.6% |
| NatureSwarm, gpt-oss 20B | 72.9% |
| Coordinator, gpt-oss 20B | 15.0% |

The Figure 3f crossovers against response-threshold drones are 9.9 drones for Gemini 2.5 Flash-Lite and 21.0 drones for Gemini 3.1 Flash-Lite; gpt-oss 20B's coordinator was behind at every size, while Gemini 4 Argon's was ahead at every size. The decline held on 14 new worlds and ten further seeds.

Two things delayed the fall. Where a misplaced order cost less — teams of 8 to 64 drones sharing one area, so a drone sent to a distant site still found victims there — coordinators fell behind only at 64 drones. And with Argon, in turn-based time where the world pauses for answers, the coordinator led NatureSwarm run by the same model by 4.3 points across 32 to 128 drones and stayed nearly level up to 1,024 drones; there Gemini 2.5 Flash-Lite's decentralized teams came within 3.0 points of it at under a third of the price per episode.

## The decline comes from deciding for the whole team

As a team grows, the coordinator must read more reports and, in one reply, assign every idle drone among the options of all districts. Separating these demands:

- Giving the coordinator only each drone's own district options removed **47%** of the decline.
- Letting it decide at every time step instead of every second one removed **9%** of the decline.

The chunk then begins a prompt-padding control — "Padding eight-drone prompts to the lengths of larger teams caused only" — and ends there, so its outcome is not reported on this page.

**Covers:** Chunk 01-results — preamble (pp. 1–4) and Results through Figure 3 (pp. 5–7): three test beds, central coordinator vs nature-inspired decentralized designs, and NatureSwarm performance as team size grows.
