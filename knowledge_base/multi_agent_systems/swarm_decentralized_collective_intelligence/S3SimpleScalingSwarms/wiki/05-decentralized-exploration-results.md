[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Decentralized exploration: seven percentage points (corrected)
**In one sentence:** In decentralized exploration s3 beats solo-trained best-of-N by about seven percentage points with communication doing the work (removing messages costs 19 points and doubles room overlap), scaling so that fewer communicating agents match larger independent groups, and succeeding without SFT demonstrations or shared rewards failing in predictable ways.
## Key points
- At six agents s3 exceeds solo-trained best-of-six by seven percentage points (corrected p < 0.05, dz = 1.71), with no statistically detectable decrease in token efficiency after correction.
- Removing messages while retaining the shared reward lowers four-agent success by 19 percentage points (corrected p < 0.01, dz = 2.21).
- Communicating agents explore fewer of the same rooms: their overlap is nearly half that of the communication-disabled control (Appendix Table 9), using discoveries to divide the search rather than adding independent attempts.
- At four agents s3 has higher success than solo-trained best-of-four, significant before Bonferroni correction but not after (Appendix Table 9).
- Communicating swarms reach high success sooner: four agents nearly match six solo-trained agents, and six nearly match eight; at the largest sizes independent search also approaches perfect success, so communication's main benefit is reaching that performance with fewer agents.
- Without SFT demonstrations both swarm and solo learners remain much less successful, and the four-agent swarm has no significant advantage over solo-trained best-of-four (uncorrected p > 0.05, dz = −0.48); RL from the base model raises swarm success only modestly.
- An individual-reward swarm control (each agent rewarded only for reaching the exit itself) performs about as well as shared-reward training in exploration, with no significant success difference (uncorrected p > 0.05, dz = −0.28), and also outperforms solo-trained best-of-four (corrected p < 0.01, dz = 2.21).
---
## Communication ablation at N = 4
**Covers:** Figure 4; four-agent ablation results

| Comparison (N = 4) | Effect | Statistics |
|---|---|---|
| s3 vs solo best-of-four | s3 higher | significant before Bonferroni correction but not after (Appendix Table 9) |
| s3 vs s3 − communication (shared reward kept) | −19 percentage points when messages removed | corrected p < 0.01, dz = 2.21 |
| Room overlap, communicating vs communication-disabled | nearly half the overlap | Appendix Table 9 |
| s3 vs best-of-six at N = 6 | +seven percentage points | corrected p < 0.05, dz = 1.71 |

> "Removing messages while retaining the shared reward lowers four-agent success by 19 percentage points (corrected p < 0.01, dz = 2.21)."
> "their overlap is nearly half that of the communication-disabled control (Appendix Table 9). They use discoveries to divide the search, rather than simply adding more independent attempts."
> "Figure 4. Bars show mean ± SE across six seeds on held-out problems at the training swarm size, N = 4. Higher success is better. Ablations modify s3; solo policies train independently (Table 1)."

## Scaling to larger swarms (RQ3)
**Covers:** Section 5.3, Figure 5 (decentralized exploration panels)

- Same policies evaluated with more agents than the four used in training.
- In decentralized exploration, independent best-of-N already improves as agents are added.
- Communicating swarms reach high success sooner: "four agents nearly match six solo-trained agents, and six nearly match eight."
- The six-agent gain "comes without a statistically detectable decrease in token efficiency after correction. The same is true of the efficiency comparisons at the larger evaluated swarm sizes (Appendix Table 8; Appendix Figure 13)."
- "At the largest sizes, independent search also approaches perfect success, so communication's main benefit is reaching that performance with fewer agents."
- Figure 5 definition: "Token efficiency is solve rate divided by the mean fraction of the population token allowance used, failures included. Points and error bars show mean ± SE across six seeds. Names follow Table 1." Swarms train with four agents (dashed line); solo learners train with one; other sizes test generalization without retraining.

## Do the gains need SFT demonstrations (RQ4)?
**Covers:** Section 5.4, demonstrations ablation

- "Without SFT, both swarm and solo learners remain much less successful, and the four-agent swarm has no significant advantage over solo-trained best-of-four (uncorrected p > 0.05, dz = −0.48)."
- "Starting from the base model, RL raises swarm success only modestly."
- "Demonstrations instead start both swarm and solo policies at much higher success, and RL then keeps improving the swarm (Appendix Figures 12, 8, and 9; Appendix Table 7)."

## Individual reward vs shared reward
**Covers:** Section 5.4, s3: individual reward control

| Comparison | Result |
|---|---|
| Individual-reward swarm vs shared-reward s3 (exploration) | about as well, no significant success difference (uncorrected p > 0.05, dz = −0.28) |
| Individual-reward swarm vs solo-trained best-of-four (exploration) | outperforms (corrected p < 0.01, dz = 2.21) |
| Individual reward in information aggregation | fails (Figure 2); agents learn to stay silent (Section 6) |

> "In decentralized exploration, this control performs about as well as shared-reward training, with no significant success difference (uncorrected p > 0.05, dz = −0.28), and it also outperforms solo-trained best-of-four (corrected p < 0.01, dz = 2.21)."
> "This is expected: any agent can reach the exit alone, so reports from teammates help each agent earn its own reward."
> "Together, the ablations show why the shared objective is useful across tasks. Individual rewards support effective exploration when an agent can earn its own reward by finding the exit, but perform poorly when success depends on teammates sharing private information. Shared rewards support both forms of coordination, so swarms can adapt even when we do not know the structure of a problem in advance."
