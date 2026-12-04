[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Case Study: Widening the Method
**In one sentence:** One agent run widened its method up to 5.4 hours, reconstructed a lattice behind the data from 5.4 to 10.9 hours to lift its development score from 0.73 to 0.80, then froze the solution and scored 56.0 on held-out tests.
## Key points
- The agent added likelihood features from fitted volatility models, kernel machines partly trained on simulated series, a shallow boosted classifier, and a rank fusion of classifier outputs.
- Each change was judged on leave-one-instance-out score and on a fixed validation split.
- Rejected branches included spectral features, neural networks, pairwise ranking losses, and larger boosters.
- It hardened the solution by capping extreme feature values and testing on self-made short, constant, and extreme-scale records, then added features for repeated values and decimal resolution.
- Reconstructing a multiplicative path behind observed values, it added 142 lattice-of-increments features with a simpler linear classifier, raising the development score from 0.73 to 0.80.
- Later versions combined that classifier with a booster, routed records without a clear lattice to a separate classifier, augmented training with sign-reversed and simulated records, and bounded feature-extraction cost on very long records.
- After freezing, refitting on all validated development instances, and fixing edge cases for extremely small values and single-sample segments, once-scored held-out instances gave 0.83 and 0.80 against a 0.81 development estimate, with a final test score of 56.0.
- Its last check confirmed the ranking did not depend on record order.
---
## Widening the method (to 5.4 hours)
**Covers:** case-study phase to 5.4 hours

> "Over the next versions the agent added likelihood features from fitted volatility models, kernel machines trained partly on series simulated from fitted models, a shallow boosted classifier and a rank fusion of the classifiers' outputs, judging each change on its leave-one-instance-out score and on a fixed validation split."

- Tried and rejected: spectral features, neural networks, pairwise ranking losses, larger boosters.
- Hardening: capped extreme feature values; tested on short, constant, and extreme-scale records it constructed itself.
- Just before next phase: added features for repeated values and decimal resolution.

## Reconstructing the lattice (5.4 to 10.9 hours)
**Covers:** case-study phase 5.4 to 10.9 hours

> "The agent reconstructed a multiplicative path behind the observed values and added 142 features from the lattice of increments on either side of the boundary, with a simpler linear classifier on top, and its development score rose from 0.73 to 0.80."

- Combined this classifier with a booster on the new features.
- Routed records without a clear lattice to a separate classifier.
- Augmented training data with sign-reversed and simulated records.
- Bounded feature-extraction cost on very long records to finish within the time limit.

## Freezing and checking (from 10.9 hours)
**Covers:** case-study phase from 10.9 hours

> "Only then did it score the instances that it had set aside, once. They gave 0.83 and 0.80, against a development estimate of 0.81."

- Froze architecture, refit on all validated development instances, removed unused models and files.
- Fixed two numerical edge cases: extremely small values and single-sample segments.
- Last check confirmed ranking did not depend on record order.
- Final solution scored 56.0 on held-out test instances.

## H — Measurement definitions
**Covers:** Appendix H

- Run length is wall-clock hours from run start to agent stop; mean run length and share ending within six hours are over runs with recorded timings.
- Hours left = 12 minus run length, reported as median; a run ends with at least two hours left when length is below ten hours.
- Versions per run counts saved versions other than the starter, reported as median and in Figure 7(a) by count ranges.
- Runs evaluated at every checkpoint means evaluated at 1, 2, 4, 8, and 12 hours, where 12-hour is the final solution and earlier checkpoints use the last version saved by then.
- With Bh the checkpoint-h score clipped to [0, 100], margin by hour of an agent pair is the mean of Bh − E over tasks where both agents have all-checkpoint runs, with 95% bootstrap interval over those tasks.
- Share of final score reached by hour h is mean of Bh divided by mean of B12 over the same tasks.
- Final solution is the best of evaluated ones when B12 ≥ max(B1, B2, B4, B8); otherwise shortfall is max(B1, B2, B4, B8) − B12, and its share above five points is over all such runs.
- A run still working at eight hours has length over eight hours; it rises late when B12 > B8, or by more than five points when B12 − B8 > 5.
- Development scores quoted for single runs are the task's own metric on the agent's own validation data, as recorded in its experiment log, not REE-scale scores.
- One computed bound from Section 3.3 comes from development instances and lies above every score on its task; on one task whose cost falls about 40-fold from starter to a proven positive bound, v in Equation (1) is the logarithm of the cost.

## I — Per-task scores (Figure 8)
**Covers:** Appendix I, Figure 8

> "At every quartile, the scores of Claude Opus 5.5 and GPT-6.1 Sol lie above the scores of the expert solutions."

Each dot is one task score from 0 (starter) to 100 (upper bound); each box spans first to third quartile with median as heavy line; diamond shows mean with 95% bootstrap interval over tasks.

| Row | Mean | 95% interval | Median | Quartiles | Tasks at 0 |
|---|---|---|---|---|---|
| Expert solution | 24.4 | 20.7 to 28.4 | 22.9 | 6, 37 | 10 |
| Claude Opus 5.5 | 39.6 | 36.0 to 43.2 | 40.0 | 26, 56 | 0 |
| GPT-6.1 Sol | 38.2 | 34.2 to 42.3 | 34.8 | 19, 56 | 2 |
| GLM-5.3 | 28.6 | 25.0 to 32.3 | 25.1 | 14, 45 | 8 |
| Grok 4.7 | 25.3 | 21.9 to 28.6 | 23.2 | 13, 39 | 8 |
