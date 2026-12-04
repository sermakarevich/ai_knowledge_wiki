[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Additional Results Tables (Sorting, Mazes, RL Gains, Team-vs-Solo)
**In one sentence:** This chunk reports start-vs-end training metrics, start-vs-final RL gains, and team-vs-solo comparisons showing s3's large aggregation gain (+90.3 pp sorting-style row / +91.7 pp aggregation) with the biggest decentralized-exploration team edge at N=4 (+9.4 pp) and N=6 (+7.3 pp).
## Key points
- The Sorting row for s3 (Ours) reports `0.027 ± 0.005`, `0.926 ± 0.002`, `3.0 ± 0.5`, `93.3 ± 0.3`, `+90.3`, `0.09 ± 0.02`, `29.61 ± 1.83`, versus `s3: individual reward` at `0.007 ± 0.001` / `0.018 ± 0.001` / `+5.4` and `s3: online SFT` at `0.025 ± 0.003` / `0.262 ± 0.012` / `+25.9`.
- The Mazes block reports s3 (Ours) at `0.745 ± 0.009` → `0.793 ± 0.005`, `84.0 ± 0.9` → `89.4 ± 0.5`, `+5.4`, versus Solo (SFT+RL) `0.318 ± 0.013` → `0.342 ± 0.003` / `+2.7` and Solo RL (no SFT) `0.041 ± 0.004` → `0.066 ± 0.008` / `+2.8`.
- Table 6 is defined as "Training metrics at the start and end of training for every learner. Start and end are means over epochs 1–20 and 181–200", with "mean ± SE over four consecutive five-update block means within each window" and "∆ is the change in success rate in percentage points."
- Table 7 (N=4, same 32 held-out problems, six seeds) reports Aggregation s3 (Ours) rising `1.6 ± 1.1%` → `93.2 ± 2.0%` for a gain of `91.7 ± 1.9 pp`, versus individual reward `1.6 ± 1.1%` → `12.5 ± 1.8%` (`+10.9 ± 2.4 pp`) and online SFT `1.6 ± 1.1%` → `34.9 ± 3.2%` (`+33.3 ± 2.8 pp`).
- Table 7 Exploration rows report s3 (Ours) `84.9 ± 1.9%` → `89.6 ± 1.5%` (`+4.7 ± 1.3 pp`), Solo (SFT+RL) `81.8 ± 1.9%` → `80.2 ± 2.1%` (`−1.6 ± 1.3 pp`), s3 − communication `69.8 ± 2.6%` → `70.3 ± 2.4%` (`+0.5 ± 2.0 pp`), and s3 − SFT `2.6 ± 1.3%` → `13.5 ± 1.0%` (`+10.9 ± 0.7 pp`).
- Table 8 paired team-vs-solo differences state: "Positive differences favor the team. The largest decentralized exploration success-rate gains occur at four and six agents, before independent search reaches its success ceiling," with s3 (Ours) gains of `+9.4 ± 3.1 pp` at N=4 and `+7.3 ± 1.7 pp` at N=6, falling to `−8.3 ± 1.9 pp` at N=1 and `0.0 ± 0.0 pp` at N=16.
- Figure 10 / Figure 11 are described as training communication (direct messages vs broadcasts per team; dashed line at four broadcasts per team, "one per agent") and held-out swarm-size generalization where "All swarm policies were trained with four agents (dashed line)" and token efficiency is "solve rate divided by the mean fraction of the population's token allowance used."
---
## Sorting rows
**Covers:** chunk lines 1–6 (Sorting table rows)

| Learner | Reported values (as in chunk, column order not labeled in chunk) |
|---|---|
| s3 (Ours) | 0.027 ± 0.005; 0.926 ± 0.002; 3.0 ± 0.5; 93.3 ± 0.3; +90.3; 0.09 ± 0.02; 29.61 ± 1.83 |
| s3: individual reward | 0.007 ± 0.001; 0.018 ± 0.001; 3.1 ± 0.2; 8.5 ± 0.5; +5.4; 0.09 ± 0.01; 0.11 ± 0.01 |
| s3: online SFT | 0.025 ± 0.003; 0.262 ± 0.012; 2.8 ± 0.3; 28.7 ± 1.3; +25.9; 0.08 ± 0.01; 0.82 ± 0.05 |

## Mazes rows and Table 6 definition
**Covers:** chunk lines 8–18 (Mazes rows + Table 6 caption)

| Learner | Reported values (as in chunk) |
|---|---|
| s3 (Ours) | 0.745 ± 0.009; 0.793 ± 0.005; 84.0 ± 0.9; 89.4 ± 0.5; +5.4; 1.60 ± 0.04; 1.78 ± 0.02 |
| s3 − communication | 0.643 ± 0.004; 0.694 ± 0.017; 70.9 ± 0.5; 75.8 ± 1.8; +4.9; 1.34 ± 0.02; 1.59 ± 0.08 |
| s3: individual reward | 0.187 ± 0.001; 0.198 ± 0.001; 84.6 ± 0.4; 89.3 ± 0.5; +4.7; 1.62 ± 0.03; 1.82 ± 0.02 |
| s3 − SFT | 0.051 ± 0.003; 0.141 ± 0.016; 5.7 ± 0.3; 17.1 ± 2.0; +11.4; 0.11 ± 0.01; 0.27 ± 0.03 |
| Solo (SFT+RL) | 0.318 ± 0.013; 0.342 ± 0.003; 36.0 ± 1.5; 38.7 ± 0.3; +2.7; 0.46 ± 0.02; 0.50 ± 0.01 |
| Solo RL (no SFT) | 0.041 ± 0.004; 0.066 ± 0.008; 4.6 ± 0.4; 7.4 ± 0.9; +2.8; 0.08 ± 0.01; 0.10 ± 0.01 |

Verbatim Table 6 caption in chunk:

> "Table 6. Training metrics at the start and end of training for every learner. Start and end are means over epochs 1–20 and 181–200. Values are mean ± SE over four consecutive five-update block means within each window; these SEs describe variation within one training trajectory. ∆ is the change in success rate in percentage points. Higher is better for all three metrics. Reward uses each condition's reward signal; efficiency is solve rate divided by the mean fraction of the token allowance consumed."

## Training communication (Figure 10)
**Covers:** chunk lines 26–58 (Figure 10 caption and axis fragments)

Verbatim caption in chunk:

> "Figure 10. Training communication in information aggregation (top) and decentralized exploration (bottom): mean direct-message calls per team (left) and broadcasts per team (right). In information aggregation, the horizontal dashed line marks four broadcasts per team, one per agent; s3 approaches this symmetric protocol as direct messages disappear. Light dashed curves show individual updates; solid curves show trailing five-update averages. Learner names follow Table 1."

## RL gains: starting vs final policy (Table 7)
**Covers:** chunk lines 20–75 (Section J / Table 7)

Verbatim context in chunk:

> "Table 7 isolates the change produced by training from each learner's actual starting policy. The starting checkpoint is the corresponding SFT policy or base model, evaluated on the same held-out evaluation problems as the final policy. Each value averages 32 problems within seed and then reports mean ± SE across six seeds."

| Learner | Start success (%) | Final success (%) | Gain (pp) |
|---|---|---|---|
| Exploration: s3 (Ours) | 84.9 ± 1.9 | 89.6 ± 1.5 | 4.7 ± 1.3 |
| Exploration: Solo (SFT+RL) | 81.8 ± 1.9 | 80.2 ± 2.1 | −1.6 ± 1.3 |
| Exploration: s3 − communication | 69.8 ± 2.6 | 70.3 ± 2.4 | 0.5 ± 2.0 |
| Exploration: s3: individual reward | 84.9 ± 1.9 | 90.6 ± 1.4 | 5.7 ± 2.0 |
| Exploration: s3 − SFT | 2.6 ± 1.3 | 13.5 ± 1.0 | 10.9 ± 0.7 |
| Exploration: Solo RL (no SFT) | 12.0 ± 1.0 | 15.1 ± 1.3 | 3.1 ± 1.1 |
| Aggregation: s3 (Ours) | 1.6 ± 1.1 | 93.2 ± 2.0 | 91.7 ± 1.9 |
| Aggregation: s3: individual reward | 1.6 ± 1.1 | 12.5 ± 1.8 | 10.9 ± 2.4 |
| Aggregation: s3: online SFT | 1.6 ± 1.1 | 34.9 ± 3.2 | 33.3 ± 2.8 |

Note in chunk: "Table 7. Starting versus final policy at N = 4, evaluated on the same 32 held-out evaluation problems and six seeds. Means ± SE across seed means; gain uses paired seed differences. Starting policies are the corresponding SFT checkpoints or initial base models."

## Team vs solo best-of-N (Table 8)
**Covers:** chunk lines 77–102 (Figure 13 / Table 8 region)

Verbatim context in chunk:

> "Figure 13 and Table 8 show where the social team improves on matched solo-trained best-of-N. The team fine-tuned on demonstrations is paired with the solo learner fine-tuned on matched demonstrations, and the team trained without SFT with the solo learner trained without SFT. Positive differences favor the team. The largest decentralized exploration success-rate gains occur at four and six agents, before independent search reaches its success ceiling."

| Team learner | N | Success gain (pp) | Efficiency gain |
|---|---|---|---|
| s3 (Ours) | 1 | −8.3 ± 1.9 | −0.13 ± 0.03 |
| s3 (Ours) | 2 | 4.7 ± 3.2 | −0.00 ± 0.08 |
| s3 (Ours) | 4 | 9.4 ± 3.1 | 0.09 ± 0.17 |
| s3 (Ours) | 6 | 7.3 ± 1.7 | 0.00 ± 0.22 |
| s3 (Ours) | 8 | 0.5 ± 1.9 | −0.60 ± 0.35 |
| s3 (Ours) | 12 | −1.6 ± 0.7 | −0.67 ± 0.25 |
| s3 (Ours) | 16 | 0.0 ± 0.0 | −0.78 ± 0.47 |
| s3 − SFT | 1 | −1.0 ± 2.1 | 0.00 ± 0.03 |
| s3 − SFT | 2 | 1.0 ± 0.7 | −0.00 ± 0.01 |
| s3 − SFT | 4 | −1.6 ± 1.3 | −0.03 ± 0.02 |
| s3 − SFT | 6 | −2.1 ± 1.0 | −0.04 ± 0.01 |
| s3 − SFT | 8 | −2.6 ± 1.9 | −0.05 ± 0.02 |
| s3 − SFT | 12 | −3.1 ± 1.6 | −0.05 ± 0.02 |
| s3 − SFT | 16 | −3.1 ± 1.6 | −0.05 ± 0.02 |

Note in chunk: "Table 8. Paired decentralized exploration comparisons against solo-trained best-of-N: s3 versus Solo (SFT+RL), and s3 − SFT versus Solo RL (no SFT). Means ± SE of six within-seed success differences and efficiency differences. Positive differences favor the team."

## Swarm-size generalization (Figure 11)
**Covers:** chunk lines 104–148 (Figure 11 caption and axis fragments)

Verbatim caption in chunk:

> "Figure 11. Held-out evaluation across swarm sizes: information aggregation above, decentralized exploration below. All swarm policies were trained with four agents (dashed line); solo policies were trained one agent at a time. Other sizes test generalization without retraining. Columns show success, token efficiency, and total generated tokens per episode, failures included. Token efficiency is solve rate divided by the mean fraction of the population's token allowance used. Higher success and efficiency are better; lower token use is cheaper. Points and bars show mean ± SE across six evaluation seeds. Learner names follow Table 1; Appendix Table 7 compares starting and final policies."
