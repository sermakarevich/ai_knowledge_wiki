[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Team-Relative Advantage and Training (Training/Eval, Coordination Scaling, Task Setup, RQ1)
**In one sentence:** The chunk defines the training/evaluation protocol (4 agents, 200 RL updates, held-out N up to 16), formalizes why coordination gets exponentially harder with N while parallel search gets easier, describes the two tasks, and reports that s3 reaches 93% on information aggregation.
## Key points
- Swarms train with 4 agents for 200 RL updates; aggregation uses Qwen3-0.6B and exploration uses Qwen3-1.7B, with exploration learners starting from 50 SFT updates except in the no-SFT ablation.
- Evaluation uses 32 held-out problems, 6 seeds, one attempt per problem per seed, and populations N in {1, 2, 4, 6, 8, 12, 16} without retraining.
- Token efficiency is defined as solve rate divided by the mean fraction of the population's token allowance used, including failed attempts.
- Coordination success is bounded by `Pcoord(N) ≤ min(1, N q^(N−1))` (Eq. 4), which decays exponentially in N at fixed per-transfer reliability q, so larger swarms need increasingly reliable exchange.
- Inbox complexity grows as 2^N − 1 states (8 with 4 agents, 32,768 with 16), and all-broadcast exchange costs N(N−1) deliveries, crowding out reasoning context.
- Independent parallel search succeeds with `Psearch(N) = 1 − (1−p)^N` (Eq. 5), which rises with N, so exploration gains must beat this growing baseline.
- s3 reaches 93% on information aggregation vs 35% for online-SFT and 13% for individual-reward controls (both corrected p < 0.001; dz = 5.72 and 11.15), with s3 agents broadcasting about once each and evenly.
---
## Training and evaluation
**Covers:** Section 3.4

- Fragment on optimization: "The mask mt = 1[0.2 ≤ ρt ≤ 5.0] excludes tokens whose probabilities have changed too much, and is held fixed when differentiating."
- "Appendix A describes the training configuration, baselines, evaluation protocol, and score-centering correction in detail."
- "Information aggregation uses Qwen3-0.6B; decentralized exploration uses Qwen3-1.7B."
- "Swarms train with four agents for 200 RL updates."
- "Exploration learners start from 50 updates of supervised fine-tuning (SFT), except in the ablation without SFT."
- "Solo learners receive the same number of agent trajectories per update and the same per-agent token allowance."
- "We evaluate on 32 held-out problems with six seeds and one attempt per problem per seed, using populations of N ∈ {1, 2, 4, 6, 8, 12, 16} without retraining."
- "Token efficiency is solve rate divided by the mean fraction of the population's token allowance used, including failed attempts."
- "Appendix A gives the full protocol."

## Tasks and why coordination is hard to scale
**Covers:** Section 4 (pp. 3–4)

### Coordination vs. parallel exploration
**Covers:** Section 4.1

- "Communication can help a swarm combine information that its members hold privately or coordinate the search for information they have yet to discover."
- "We train with four agents and evaluate with up to sixteen to test both."
- Information aggregation requires at least one agent to collect and combine distributed information; adding independent agents cannot substitute for exchange.
- Transfer model: each of the N−1 transfers needed by a recipient succeeds independently with probability q < 1 (sending, reading, correctly recording); recipient has all information with probability q^(N−1), giving Eq. (4):

| Quantity | Formula / value |
|---|---|
| Coordination bound (Eq. 4) | Pcoord(N) ≤ min(1, N q^(N−1)) |
| Behavior at fixed q | eventually decays exponentially in N |
| Inbox states | 2^N − 1 (8 with 4 agents; 32,768 with 16) |
| All-broadcast deliveries | N(N−1) total; N−1 received per agent |

- Learned rule needed, e.g. "wait for N − 1 distinct senders" rather than per-state behavior.
- "Each agent receives N − 1 messages, which take up context space and leave less room for its own reasoning and task history (Appendix E)."
- Decentralized exploration: any agent can solve alone, but communication can divide search; best-of-N baseline Eq. (5):

| Quantity | Formula |
|---|---|
| Parallel-search baseline (Eq. 5) | Psearch(N) = 1 − (1−p)^N (rises with N) |

- "Unlike information aggregation, adding agents does not require an independent search policy to manage more incoming information."
- Generalization test: maintain reliable exchange in aggregation; beat independent search via reduced repetition / directing toward discoveries in exploration.

### Task implementations
**Covers:** Section 4.2

Information aggregation:
- "Each of the N agents receives one private integer from 1 to 99, written in English (e.g. 'forty-two')."
- "must return all N numbers in ascending order, keeping equal numbers from different agents as separate entries."
- "It succeeds if any agent submits the full, correct list."
- Challenge is sharing one's own number, reading others, tracking ownership to avoid duplicates from repeated messages, submitting only after hearing from everyone.
- "The shared prompt explains these requirements and gives example message and read calls (Appendix G)."

Decentralized exploration:
- "Each agent explores an unknown tree of rooms. Each junction has b = 3 doors leading deeper into the tree, with corridors requiring ten moves between successive junctions or terminal rooms, down to depth d."
- "One of the b^d deepest terminal rooms is the exit."
- "Room names are random, so they carry no information."
- "Each room lists its doors in an order fixed at generation and shared by all agents, so agents with similar search habits retrace the same paths."
- "Every agent starts at the same room in its own copy of the tree and uses move(room) and look() to observe its current room, its doors, and whether it is a dead end."
- "Moving never moves another agent."
- "The first agent to reach the exit solves the task for the swarm and ends the episode."
- "At depth three, the tree has 391 rooms and 27 terminal rooms; a full depth-first search can take up to 780 moves, usually beyond what a reasoning model can afford within its 8,192-token allowance."
- Agents can claim branches or report exhausted ones but must learn to use messages to coordinate.

## Results — RQ1: aggregating private information
**Covers:** Sections 5–5.1, Figure 3 (p. 4)

- "We first examine whether swarms learn to coordinate in each task, then test generalization to larger numbers of agents and the contribution of each training component."
- "Results use held-out problems and six evaluation seeds."
- "Statistical comparisons use paired, two-sided t tests with Bonferroni correction for multiple comparisons; we report paired effect sizes as dz."
- "Figure 2 shows that s3 learns reliable information aggregation, substantially outperforming both controls."
- Result table:

| Condition | Success |
|---|---|
| s3 | 93% |
| s3: online SFT on successful swarms | 35% |
| s3: individual reward | 13% |

- Comparisons: "both corrected p < 0.001; dz = 5.72 and 11.15, respectively".
- Individual-reward variant: "agents still communicate within a swarm, but each is rewarded only when its own submitted list is correct; helping another agent answer earns no reward."
- "Online SFT instead imitates the actions of successful swarms."
- "Both controls receive the same collection budget as s3, so additional interaction or successful examples alone do not explain its advantage."
- Messaging pattern (Figure 3, top, N = 4): "each s3 agent broadcasts its number about once, and all agents send about equally. The controls send more messages, but a few agents send most of them while the rest send little."
- Figure 3 caption details: "Communication structure in final-policy evaluation episodes at N = 4: information aggregation above, decentralized exploration below. Only conditions with messaging enabled are shown; learner names follow Table 1. The first two columns measure whether a few agents dominate sending and how much communication flows in both directions; the third counts message calls per team. Broadcasts count once as calls and once per recipient as deliveries. Bars show mean ± SE across six seeds."
- RQ2 lead-in present but results cut off in chunk: "Figure 4 shows that communicating swarms also benefit when each agent could solve the task alone. Both swarm and solo policies begin from demonstrations of valid exploration, with messages included only in the swarm demonstrations."
