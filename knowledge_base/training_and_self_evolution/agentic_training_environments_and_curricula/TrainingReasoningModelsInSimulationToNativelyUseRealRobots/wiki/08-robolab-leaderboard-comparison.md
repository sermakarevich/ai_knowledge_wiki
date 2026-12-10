> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# RoboLab Leaderboard Comparison (Figure 5c)
**In one sentence:** The LIBERO-only model scores 22.1% on the RoboLab leaderboard (NVIDIA, 2026c) (Figure 5c), while further RL in simulation lifts RoboDojo and real-robot performance without real-robot data.
## Key points
- The LIBERO-only model succeeds in 22.1% on the RoboLab leaderboard (NVIDIA, 2026c) shown in Figure 5c.
- Results split by task difficulty are reported in Section D.
- Starting from the LIBERO-only model, RL on two RoboDojo tasks entirely in simulation raises training success from about 25% to about 70% in 115 steps.
- Evaluated in RoboDojo, the final model reaches 71.2% on general pickup episodes and 78.8% on align blocks episodes, up from 39.9% and 17.0% before this stage.
- Tested zero-shot on a real dual-arm YAM robot that no model was trained on, the final model succeeds in 18 of 30 trials with no real-robot data, versus 0 for the base model and 7 of 30 for the LIBERO-only model.
- Successful trials of the final model take between 7 and 24 rounds and use between 23k and 132k tokens of context.
- Reasoning tasks with no training counterpart depend on deciding what to do rather than a trained motion, for example drawing a simple line version of The Starry Night and choosing phenolphthalein because it turns pink in an alkaline solution.
---
## RoboLab leaderboard (Figure 5c)
**Covers:** RoboLab leaderboard (NVIDIA, 2026c) (Figure 5c) fragment

> "RoboLab leaderboard (NVIDIA, 2026c) (Figure 5c). The LIBERO-only model succeeds in 22.1%. Section D reports the results by task difficulty."

| Model | RoboLab leaderboard success |
|---|---|
| LIBERO-only model | 22.1% |

## Sim-to-real transfer
**Covers:** Section 4.4 Sim-to-real transfer (Figures 6a, 6b, 7a and 7b)

Starting from the LIBERO-only model, training continues with RL on two RoboDojo tasks, entirely in simulation. The chunk states RL works here as on LIBERO, on a different simulator and a dual-arm robot.

| Stage | Metric | Numbers |
|---|---|---|
| RL on two RoboDojo tasks | Training success rate | from about 25% to about 70% in 115 steps (Figure 6a) |
| RoboDojo evaluation, final model | General pickup episodes | 71.2%, up from 39.9% before this stage (Figure 6b) |
| RoboDojo evaluation, final model | Align blocks episodes | 78.8%, up from 17.0% before this stage (Figure 6b) |
| Zero-shot real dual-arm YAM, no real-robot data | Final model | 18 of 30 trials |
| Zero-shot real dual-arm YAM | Base model | 0 of 30 trials |
| Zero-shot real dual-arm YAM | LIBERO-only model, seen neither these tasks nor this robot | 7 of 30 trials (Figure 7a and b) |

## Reasoning tasks and trial cost
**Covers:** Reasoning tasks fragment (Figure 7c), Sections 5 and G

- The trials repeat the two tasks on which the final model was trained in RoboDojo, plus two reasoning tasks defined as tasks with no counterpart in training that depend on reasoning about what to do rather than on a trained motion (Figure 7c).
- For such tasks, the prompt describes the robot and the task in detail (Section 5).
- Example 1: given a picture of The Starry Night, the final model draws a simple line version of the painting on a whiteboard.
- Example 2: to test whether a solution is alkaline, it selects phenolphthalein rather than iodine or ethanol because phenolphthalein turns pink in an alkaline solution, and the solution turns pink once the reagent is added.
- The chunk states such tasks require world knowledge and reasoning ability, which stem from the foundation model.
- The successful trials of the final model take between 7 and 24 rounds and use between 23k and 132k tokens of context; Section G lists every trial and the cause of each failure.

## General-capability fragment in this chunk
**Covers:** Change-after-RL table fragment

| Benchmark | Change | Delta |
|---|---|---|
| AIME | 98.3→98.5 | +0.2 |
| GPQA | 89.6→89.7 | +0.1 |
