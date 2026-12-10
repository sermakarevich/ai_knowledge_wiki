> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Late-Appendix Analysis: Communication, Reports, Demonstrations and Evaluation

**In one sentence:** Fine-tuned s3 teams keep fixed claim/report templates and improve modestly under RL (83% to 89%) while false "exhausted" reports sharply hurt success, and the appendix details the scripted demonstrations, fine-tuning, and evaluation protocol behind those results.

## Key points

- Communicating teams and solo-trained best-of-four stay within 4 and 5 points across search trees: teams spread via claims and independent agents via sampling (36%, 32% and 32% of first moves).
- Without communication, success on search trees with the exit behind the third door rises only from 45% to 52% over training; trained from the base model, teams take the first door on 99.9% of first moves and solve 28% of first-door vs 0.3% of third-door trees.
- Fine-tuned teams keep the two demonstration templates — claim ("I'm checking the branch from R9639 through R4496.") and report ("Branch from R4496 through R1509 is exhausted; no exit.. . . ") — with every agent's first action a claim, 99.9% of messages broadcasts, 98% read, 40% of first four claims duplicated and 14% later.
- After reading a teammate's claim at the same fork, agents choose a different door 58% of the time; base-model teams with no messages fall from 84% to 59%, messages per 100 moves rise 1.5 to 9.8, and messages shorten 97 to 74 characters.
- Fine-tuned s3 improves 83% (updates 1–20) to 89% (updates 101–200); within the same tree (20% sample, updates 1–50 to 151–200) success rises 2.6 ± 2.0 points, moves fall 22 ± 17 (469 to 457), tokens fall 835 ± 623, false-report-reading teams fall 12.0% to 10.0% (−2.2 ± 1.9 points), duplicate claims stay 16–17%; individual-reward teams do not improve (−0.7 ± 2.2 points).
- Claim senders enter the claimed branch 98% of the time; reports after visiting every room (82% of forward reports, 122k reports) are never false, but when the sender saw at most half the branch the exit is still there 13% of the time and 65% of these false reports still claim every onward door was checked.
- In 32% of failed s3 teams some agent had read a false report about the exit's branch, and such teams succeed 61% vs 89% without; without communication 44% of failed teams stop short of 30% of the exit path vs 5.5–8% with messages.

---

## Communication and spread across search trees

**Covers:** pp. 22–23 opening fragment through "Communication over training"

- Search-tree fragment: "and 151–200 correlate 0.46 across search trees."
- "Communicating teams and solo-trained best-of-four stay within 4 and 5 points across search trees: both spread over the first fork's doors, the teams through claims and the independent agents through sampling (36%, 32% and 32% of first moves)."
- "Without communication, success on search trees with the exit behind the third door rises only from 45% to 52% over training."
- "Trained from the base model, teams take the first door on 99.9% of first moves and solve 28% of first-door search trees against 0.3% of third-door search trees."

## Communication over training

**Covers:** p. 22 "Communication over training" paragraph

- "Teams fine-tuned on demonstrations keep the demonstrations' two message templates, a claim ("I'm checking the branch from R9639 through R4496.") and a report ("Branch from R4496 through R1509 is exhausted; no exit.. . . "), and stay constant on every measure in Figure 21."
- "Every agent's first action is a claim, 99.9% of messages are broadcasts, and 98% are read."
- "Because all four agents claim before reading, 40% of the first four claims duplicate a teammate's; later claims duplicate 14% of the time."
- "After reading a teammate's claim at the same fork, agents choose a different door 58% of the time."
- "Trained from the base model, teams with no messages fall from 84% to 59%, messages per 100 moves rise from 1.5 to 9.8, the rate of the fine-tuned teams, and messages shorten from 97 to 74 characters, in free text outside the claim and report templates."
- "Early base-model messages are often fabricated ("The exit is in R. . . . All doors have been checked"); late ones ask for help ("Let's work together to find the exit.")."

## What changes during decentralized exploration RL

**Covers:** p. 22 paragraph "What changes during decentralized exploration RL"

- "Fine-tuned s3 teams improve from 83% success in updates 1–20 to 89% in updates 101–200 (all training episodes)."
- "Within the same search tree, from updates 1–50 to 151–200 in the 20% sample, success rises 2.6 ± 2.0 points, moves per team fall by 22 ± 17 (469 to 457), tokens per team by 835 ± 623, the share of teams in which some agent read a false "exhausted" report falls from 12.0% to 10.0% (−2.2 ± 1.9 points), and duplicate claims stay at 16–17% of claims."
- "Individual-reward teams do not improve over the same updates (−0.7 ± 2.2 points within search tree)."

## Reports

**Covers:** p. 22 paragraph "Reports"

- "The sender of a claim enters the claimed branch 98% of the time."
- "Reports sent after the sender visited every room of the branch (82% of forward reports, 122k reports) are never false."
- "When the sender saw at most half of the branch, the reported branch contains the exit 13% of the time, and 65% of these false reports still state that the sender checked every onward door."
- "In 32% of failed s3 teams some agent had read a false report about the exit's branch, and teams with such a report succeed 61% of the time against 89% without."
- "Without communication, 44% of failed teams stop short of 30% of the exit path, against 5.5–8% with messages."

## What goes with success

**Covers:** p. 22 paragraph "What goes with success" (Figure 22)

- "Within the same search tree and 10-update bin (Figure 22), duplicate claims go with −10.4 and −10.9 points per SD under s3 and individual reward, unequal sending across agents with −5.4, and the share of messages read with +2.9 and +7.5."
- "A higher share of claims and a lower share of reports go with success (+7.6 and +9.0), partly because reports accumulate as a search exhausts dead ends."
- "For teams trained from the base model, the message rate and the number of agents that send have associations within ±1 point of zero."

## L. Exploration demonstrations

**Covers:** p. 22–23 Appendix L: Scripted explorers and Data

Scripted explorers:

- "The demonstrations are generated by a script, not by a model."
- "Four scripted explorers act in a random, non-synchronized order on the real exploration environment, and messages pass through a simulated mailbox with the same format as training."
- "Each explorer runs depth-first search over its own observations. Its state is built only from its own observations and the text of messages it has read; it never sees the search tree layout."
- "At a junction, it announces the branch it will take and prefers branches no teammate has claimed:"
- Verbatim claim template: "I'm checking the branch from R1203 through R4410."
- Verbatim report template: "Branch from R1203 through R4410 is exhausted; no exit. I followed it and checked every onward door before backtracking."
- "After every door below a branch has been checked, it reports the branch, stating whether the conclusion rests on its own search alone or also on teammates' reports."
- "It reads whenever it has unread messages, skips branches teammates have reported as exhausted, and backs out of a branch if a teammate reports it exhausted while it is inside, explaining why in a short reasoning line ("agent_9 reported R1203 through R4410 exhausted. I am inside that branch; backtrack toward its entry.")."
- "Every message is a broadcast. The independent explorers used for the solo learner's demonstrations run the same search with no messages."

Data:

- "We generate demonstrations on depth-2 training search trees and keep an episode only if the team reached the exit, every agent's supervised tokens fit within the 8,193-token allowance, and every history fits in the 32,768-token context."
- "We keep 512 training and 16 validation episodes."
- "Each agent's private history becomes one training example rendered in the Qwen3 chat format with thinking on, and only the agent's own actions and reasoning lines are supervised."
- "The solo data use the same 512 search trees and the same random seeds, with four independent explorers per search tree."

Fine-tuning:

- "Each fine-tuning stage runs for 50 updates, each on 8 sequences of up to 32,768 tokens packed from these histories, with AdamW, learning rate 10−5, and no weight decay."
- "The goal is valid tool use and exploration while retaining room for improvement on the larger RL search trees."

## M. Evaluation and metrics

**Covers:** pp. 23–24 Appendix M: Protocol, Statistics, Token efficiency, Message graphs

| Item | Detail from chunk |
|---|---|
| Eval problems | 32 held-out evaluation problems at each N ∈ {1, 2, 4, 6, 8, 12, 16} |
| Policies | Starting policies and final policies after 200 updates; starting policies include the base model and the corresponding SFT policy for demonstration-tuned conditions |
| Attempts | One independent attempt per problem for each of six evaluation seeds; eval seeds distinct from training seeds; names resampled every episode |
| Allowance/context | Each agent gets the training allowance and context |
| Temperature | 0.7 for decentralized exploration, 1.0 for information aggregation |
| Team vs solo eval | Communicating policies run as teams; solo-trained, initial-solo, SFT-solo, and no-communication policies run without messaging, population succeeds if any agent succeeds |
| Servers/records | Each inference server bound to exact checkpoint, can serve multiple eval sizes; native histories, messages, reads, failure records saved |
| Statistics | Per seed: solve rate and mean population tokens over 32 problems, counting task failures; reported as mean over six seed means and its standard error |
| Token efficiency | Per seed, eff = SR · N L/T̄, where SR is solve rate, N L team total allowance, T̄ mean tokens generated; solving every problem while spending whole allowance = 1, half as much doubles it |

Message graphs:

- "From each episode we build a directed graph with an edge from i to j if i sent at least one message that reached j; a broadcast adds edges to every teammate."
- Centralization with kj in-degree of agent j and k∗ = maxj kj: "j (k∗ − kj)/(N − 1)2, which is 0 when every agent receives from the same number of teammates and 1 when a single agent receives from everyone and no one else receives anything."
- "Reciprocity is the fraction of edges whose reverse edge also exists."
- "For decentralized exploration, room overlap is (V − U)/V, where V counts the distinct rooms each agent visited apart from the shared start, and U counts the distinct rooms the team visited. It is 0 when no two agents visit the same room and approaches 1 when all agents follow the same path."
- "It includes corridors that several agents must share to reach different branches, so it is not a pure measure of wasted effort."

## Figure 14 fragment (garbled chart text, no claims sourced)

**Covers:** pp. 24–25 Figure 14 caption and chart-label fragment

- Caption (verbatim): "Figure 14. Average information aggregation communication graph per learner (rows) and training phase (columns). Within each team, agents are ranked by the number of messages they send (#1 sends most). Arrow width is the mean number of direct messages per team from one rank to another; node area is the mean number of broadcasts sent, and node colour marks the learner. "Silent" is the share of teams in which that agent sends nothing."
- The chunk also contains garbled chart labels (message counts per team, e.g. 5.4/9.0/4.2 and "Silent" percentages, plus a truncated axis fragment "Teammate Numbers ... Direct Replies ... Send Inequality"); no additional factual claims are sourced from that fragment.
