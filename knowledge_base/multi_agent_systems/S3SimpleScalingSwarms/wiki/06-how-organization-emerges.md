> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# How Organization Emerges in Decentralized Swarms
**In one sentence:** Training traces show s3 swarms learn organization from RL alone — converging on one broadcast per agent shared before reading, while shared reward resolves the sharing dilemma and messages are used to split search branches evenly.
## Key points
- In information aggregation, early training has about half of swarms with an agent that never sends its number and most of the rest using direct messages; by the end about 80% settle on one broadcast per agent, via an intermediate stage of repeated broadcasts (Figure 6a).
- Learners start from the base model without demonstrations so the broadcast exchange emerges from RL; the prompt only shows an example broadcast.
- Agents learn to share before they read: the share of s3 agents that check their inbox before sending their own number falls to nearly zero (Figure 6b).
- Early in training, swarms using one broadcast per agent succeed about 30 percentage points more often than direct-message swarms on the same problem with the same policy, so the shared reward favors this exchange (Appendix Figure 18).
- Under individual rewards (each agent rewarded only for its own answer), agents move the other way: more read teammates' numbers before sending their own and many eventually never send at all — a social dilemma like a public goods game where each agent is better off waiting, so no one shares.
- A shared reward removes the dilemma because an agent gains whenever any teammate answers correctly; decentralized exploration has no such conflict, which is why individual-reward swarms still do well there.
- In decentralized exploration every agent sees a room's doors listed in the same order, so similar habits lead them down the same first door; communication-disabled swarms succeed less often when the exit is behind the second door and much less often when behind the third, while s3 swarms succeed at about the same rate wherever the exit is because agents claim different branches and report finished ones.
---
## Information aggregation: learn to share once and share early
**Covers:** Section 6, information-aggregation training traces (Figure 6a, 6b)

Each information aggregation swarm is grouped by how its agents message one another and these groups are followed over training (Figure 6a). Early on, about half of swarms include an agent that never sends its number, and most of the rest exchange direct messages. Partway through training, swarms switch to broadcasts, at first repeating them, and by the end about 80% settle on one broadcast per agent.

> "These learners start from the base model without demonstrations, so this exchange emerges from RL; the prompt only shows an example broadcast."

Agents also learn to share before they read: the share of s3 agents that check their inbox before sending their own number falls to nearly zero (Figure 6b).

| Stage | Messaging pattern |
|---|---|
| Early | ~50% of swarms have ≥1 agent that never sends; most of rest use direct messages |
| Middle | Switch to broadcasts, at first repeated |
| Late | ~80% settle on one broadcast per agent |

Early-training advantage (same problem, same policy):

| Comparison | Result |
|---|---|
| One broadcast per agent vs. direct-message conversation | One-broadcast swarms succeed about 30 percentage points more often |

The shared reward therefore favors this exchange as training continues (Appendix Figure 18).

## Under individual rewards, agents stop sharing
**Covers:** Section 6, individual-reward swarms from RQ4 (Figure 6b)

Under individual rewards, where each agent is rewarded only for its own answer, agents move the other way: more and more of them read their teammates' numbers before sending their own, and many eventually never send at all (Figure 6b).

> "This is a social dilemma, much like a public goods game: every agent would have a better chance of answering correctly if all of them shared, but an agent's own number only helps its teammates, so each one is better off waiting for the others to share first. When every agent waits, no one shares."

A shared reward removes the dilemma, because an agent gains whenever any teammate answers correctly. Decentralized exploration has no such conflict, which is why individual-reward swarms still do well there.

## Communicating explorers split up the search
**Covers:** Section 6, decentralized-exploration branch-splitting test (Figure 6c)

In decentralized exploration, every agent sees a room's doors listed in the same order, so agents with similar habits tend to take the same first door. If they all start down the same branch, they find the exit quickly only when it lies down that branch.

Test: sort the held-out search trees by whether the exit lies behind the first, second, or third door listed at the first junction, and compare success across these three groups (Figure 6c).

| Exit location | No-communication swarms | s3 swarms |
|---|---|---|
| Behind 1st door | Highest success | About the same rate |
| Behind 2nd door | Succeed less often | About the same rate |
| Behind 3rd door | Succeed much less often | About the same rate |

s3 swarms succeed at about the same rate wherever the exit is, because agents claim different branches and report the ones they have finished. These findings suggest that s3 trains swarms to use messages to divide the search effectively, rather than to communicate arbitrarily (Appendix Figures 20 and 21).

## Figure 6: how coordination changes during training
**Covers:** Figure 6a–6c and caption

Figure 6 caption (verbatim summary): "(a) Information aggregation: swarms progress from incomplete information sharing, through repeated broadcasts, toward one broadcast per agent. Categories distinguish incomplete participation (at least one agent never sends) from swarms where everyone sends: with direct messages, with broadcasts only but some repeated, or with one broadcast per agent. (b) Agents that read incoming messages before sharing their own information. (c) Decentralized exploration: success according to which branch at the first junction contains the exit. Communication-disabled agents favor the first-listed branch; communicating swarms succeed more consistently across exit locations. Bands and bars show mean ± SE across groups of attempts on the same problem in ten-update bins (a, b) or across search trees (c)."

Analysis detail: Appendix K describes the data, sampling, and statistical analysis in more detail.

**Covers:** Section 6 "How organization emerges in decentralized swarms" and Figure 6 (panels a–c), pp. 6–7 region of chunk
