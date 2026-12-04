[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# SRL Alignment, Compute Budgets, and Saturated-Game Checks
**In one sentence:** Teacher sessions show stable alignment to the adapted SRL rubric across six models, performance rises then plateaus with bigger update budgets and scales with gameplay experience, learned artifacts stay near ceiling on saturated games, and most teacher-flagged updates also improve real performance.
## Key points
- Figure 14 plots alignment to the adapted SRL rubric for individual teacher sessions across six models, described as showing stable behaviors across runs.
- With increasing teacher update budgets (and proportionally scaled gameplay budgets), performance increases and then plateaus with extra updates.
- Teacher behavior, measured through the magnitude of updates over time, fluctuates under different resource regimes.
- Performance on the PuzzleScript-t20 test set scales with increased gameplay experience.
- On 10 sampled PuzzleScript levels where baseline Claude Opus-5 already achieves 100% win-rate over 8 rollouts, final artifacts from the three main Claude Opus-5 teacher sessions remain near ceiling.
- For each update–game pair with higher teacher-observed pass rate across the three Claude Opus-5 teacher sessions, before/after checks over 8 independent player rollouts show improvement on the majority of self-generated games.
---
## Figure 14: SRL alignment across teacher sessions
**Covers:** Figure 14 and surrounding text

> "In Figure 14 we plot alignment to our adapted SRL rubric for individual teacher sessions across six models, indicating stable behaviors across runs."

- Caption in chunk: "Figure 14: SRL annotations across independent teacher sessions."
- The extracted figure text lists SRL categories including self-reflection, causal attribution, self-evaluation, self-experimentation, self-recording, adaptive response, goal setting, strategic planning, outcome expectations, learning goal orientation, imagery, self-instruction, task strategies, attention focusing, and performance phases.
- Models named around the panels include Opus 5, Opus 4.6, GPT 6-Astra, GPT 5.6-Sol, GLM 5.3, and GLM 4.7, with annotation levels marked 1 and 2; the extracted OCR text is garbled so exact per-cell values are not stated.

## D.3: Does self-organized self-improvement benefit from more compute?
**Covers:** Section D.3 and Figure 15

> "In Figure 15 we study the impact of running teacher sessions with increasing update budgets (gameplay budgets are scaled accordingly). Performance increases and then plateaus with extra updates."

- Additional stated observations: teacher behavior measured through update magnitude over time fluctuates under different resource regimes, and performance scales with increased gameplay experience.
- Figure 15 caption as given: "(left) Performance increases and then plateaus with extra compute. (middle) Performance on the PuzzleScript-t20 test set scales with more gameplay experience. (right) The teacher's knowledge of its own budget status leads to different behaviors under different resource regimes."
- Figure 15 legend lists "Baseline", "10 Updates", "20 Updates", "40 Updates"; axes shown are Update vs PuzzleScript-t20 Win Rate (%), Gameplays vs PuzzleScript-t20 Win Rate (%), and Update vs Token Edit Distance, but the chunk does not give exact plotted numbers.

## D.4: Performance on saturated games
**Covers:** Section D.4 and Table 4

> "Here, we verify that learned artifacts do not degrade performance on previously-saturated games."

- Method stated: sample 10 PuzzleScript game levels on which the baseline Claude Opus-5 player achieves a 100% win-rate over 8 rollouts, then evaluate the final artifacts from the three main Claude Opus-5 teacher sessions.
- Result stated: "Performance remains near ceiling (Table 4)." Exact Table 4 numbers are not present in the chunk.

## D.5: Teacher-observed improvement vs actual improvement (start)
**Covers:** Section D.5 opening and Figure 16 pointer

> "In Figure 5 we count, for each model, the number of batched updates that resulted in a higher teacher-observed pass rate on a generated game. Here we assess if the teacher-observed improvement correlates to actual improvement."

- Method stated: for each identified update–game pair across the three Claude Opus-5 teacher sessions, evaluate performance over 8 independent player rollouts with the artifact state before and after the identified update.
- Result stated: "For the majority of self-generated games, performance improves after the identified update (Figure 16)." Exact counts and Figure 16 values are not present in the chunk.
