> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Game-Level Baseline vs Learned Results
**In one sentence:** On ten saturated game levels the baseline holds 100.0% overall while the learned policy reaches 98.8%, teacher-observed gains on Opus-5 generated games correlate on average with measured 8-rollout gains, newer models generate longer-solution games, and Opus-5 teacher timelines record gameplay/update sequences under a 20-turn, 25k-token setting.
## Key points
- Table 4 reports win rate (%) on ten saturated game levels, with error as ±1 std over three Claude Opus-5 teacher seeds.
- Baseline is 100.0 on every listed level and 100.0 overall; Learned overall is 98.8 ± 0.0.
- Eight of ten levels have Learned at 100.0 ± 0.0; the two exceptions are Philosophy (L61) at 91.7 ± 7.2 and Sokofun Clone (L0) at 95.8 ± 7.2.
- Figure 16 measures performance gains on Claude Opus-5 teacher-generated games, and states: "Teacher-observed improvement correlates on average to empirically measured improvement over 8 rollouts."
- Optimal solution lengths are computed with a BFS solver, each histogram averaged over three teacher seeds per model; newer models in each family produce longer solution lengths.
- Separation is described as "especially strong for Claude Opus-5 and GPT 6-Astra," with some teacher sessions writing "procedural game generators and used BFS solvers to calibrate generated games to longer solution lengths."
- Teacher sessions use "PuzzleScript gameplay with a 20-turn horizon and 25k full-game token budget," with three independent sessions per model; timelines show "gameplay and update actions" including "A/B testing, regression testing, and seeking games that induce failures."
---
## Table 4 — Win rate on saturated game levels
**Covers:** Table 4: Win rate (%) on saturated game levels

| Game level | Baseline | Learned |
|---|---|---|
| Bricks and Hammer (L10) | 100.0 | 100.0 ± 0.0 |
| Lights Out (L0) | 100.0 | 100.0 ± 0.0 |
| Philosophy (L61) | 100.0 | 91.7 ± 7.2 |
| Power Problems (L0) | 100.0 | 100.0 ± 0.0 |
| Puzzle Script Tutorial (L15) | 100.0 | 100.0 ± 0.0 |
| STUCK IN A HOLE (L10) | 100.0 | 100.0 ± 0.0 |
| STUCK IN A HOLE (L7) | 100.0 | 100.0 ± 0.0 |
| Sokofun Clone (L0) | 100.0 | 95.8 ± 7.2 |
| Spacekoban (L0) | 100.0 | 100.0 ± 0.0 |
| Sweet Hints (L0) | 100.0 | 100.0 ± 0.0 |
| Overall | 100.0 | 98.8 ± 0.0 |

Verbatim caption: "Table 4: Win rate (%) on saturated game levels. Error is ± 1 std over three Claude Opus-5 teacher seeds."

## Figure 16 — Gains on Opus-5 generated games
**Covers:** Figure 16: Measured performance gains on Claude Opus-5 teacher-generated games

- Y-axis: "8-Rollout Win Rate (%)" from 0 to 100.
- X-axis entries include paint (seed 1), pull (seed 1) ×3, g12 (seed 2), g19 (seed 2), hard (seed 3), pull (seed 3) ×3, lights (seed 3) ×2, pull (seed 3), plus Average.
- Grouping labels: "Opus 5 Generated Games", "Before update" and "After update".
- Verbatim caption: "Figure 16: Measured performance gains on Claude Opus-5 teacher-generated games. Teacher-observed improvement correlates on average to empirically measured improvement over 8 rollouts."

## D.6 Optimal solution length of generated games
**Covers:** Section D.6 and Figure 17

- "In Figure 17 we plot histograms over optimal solution lengths for teacher-generated games. Optimal solution lengths are computed with a BFS solver. Each histogram is averaged over the three teacher seeds for that model."
- "Newer models in each family produce games with longer solution lengths. While this is not a perfect proxy for game complexity, it provides one indicator."
- "Separation is especially strong for Claude Opus-5 and GPT 6-Astra. For both models, some teacher sessions wrote procedural game generators and used BFS solvers to calibrate generated games to longer solution lengths (Figure 8, Section E), likely contributing to the depicted difference versus older models of the same family."
- Figure 17 compares, by "Optimal Solution Length" (0–40) vs "Generated Games (%)" (0–40): Opus 4.6 vs Opus 5; GPT 5.6-Sol vs GPT 6-Astra; GLM 4.7 vs GLM 5.3.
- Verbatim caption: "Figure 17: Optimal solution lengths of teacher-generated games, averaged over three teacher seeds per model."

## D.7 Teacher Session Timelines (Opus 5, seeds 1–3)
**Covers:** Section D.7 and Figures 18–20

- "In Figures 18–34 we show full timelines for each teacher session in our experiments across model families in Section 4.1. We run three independent teacher sessions per model, using our canonical setting of PuzzleScript gameplay with a 20-turn horizon and 25k full-game token budget."
- "Timelines show the sequence of teacher gameplay and update actions, enabling visualization of teacher behaviors such as A/B testing, regression testing, and seeking games that induce failures."
- "Note that we only show two timelines for GLM 4.7, as one teacher session did not use any gameplays."
- Legend categories: Win, Loss, No Artifacts, Artifacts, Update; x-axis is Gameplay count.
- Figure 18 (Opus 5, seed 1) lists per-game total win rates including: sokoban 100%, grow 100%, lock 100%, hazard 100%, hard 73%, hard2 100%, ice 100%, coins (v1) 0%, coins (v2) 100%, chase 100%, pull 50%, lights 83%, bomb 100%, slide 100%.
- Figure 19 (Opus 5, seed 2) lists: g1 (v1) 0%, g3 100%, g2 (v1) 0%, g1 (v2) 100%, g2 (v2) 100%, g4 (v1) 0%, g4 (v2) 71%, g5–g11 100%, g12 83%, g13–g16 100%, g17 83%, g18 100%, g19 71%, g20 100%.
- Figure 20 (Opus 5, seed 3) lists: sokoban 100%, keys 100%, ice (v1) 0%, ice (v2) 100%, pull 54%, sok2 100%, paint 71%, grav 100%, hazard 100%, color 100%, trap 100%, twin 100%, swap 100%, tight 100%, turtle_dbg 100%, mirror 100%, death 100%, bridge 100%, patrol 100%, dig 100%, hard3 100%, extra 100%, maze 0%, maze2 100%, exit 100%.
