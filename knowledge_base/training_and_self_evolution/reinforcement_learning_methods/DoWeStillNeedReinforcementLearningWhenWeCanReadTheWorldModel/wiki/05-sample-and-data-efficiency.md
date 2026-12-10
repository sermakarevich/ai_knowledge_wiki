> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Sample and Data Efficiency
**In one sentence:** PS-RWM reaches the same performance targets with far less experience than model-free and model-based RL online (e.g. >200× fewer steps on MiniGrid DoorKey) and can build an effective offline controller from only 1% of the halfcheetah-medium data.
## Key points
- Online targets are fixed per task for fair comparison: 80% win rate on SMAC, 80% success rate on MiniGrid, and the lowest final-test mean return among three model-free RL runs for MPE and Box2D.
- PS-RWM's interaction cost counts all development steps up to the first 100-episode validation that reaches the target, including failed attempts and earlier policy versions; RL baselines use the earliest periodic or final checkpoint that reaches the target (smoothed training returns for Box2D).
- Online, PS-RWM reaches the target in all three independent runs on 15 of 16 scenarios (Table 4 in the chunk).
- The largest gap is MiniGrid DoorKey (8×8): PS-RWM needs 1,789 steps vs 400,000 for DreamerV3, a reduction of more than 200 times; other MiniGrid tasks show FourRooms 3,651 vs 3,100,000, Dynamic Obstacles 1,643 vs 3,500,000/533,333, Memory 1,221 vs neither baseline reaching target.
- On BipedalWalker PS-RWM reaches target after 529,773 steps vs 633,333 for PPO; on BipedalWalker Hardcore 59,193 vs 666,667 (PPO) / 566,667 (DreamerV3).
- Offline, on four nested subsets (1%–100%) of halfcheetah-medium-v2 with no extra environment interaction during development, PS-RWM builds an effective controller from only 1% of the data (10 trajectories / 10,000 transitions).
- With that 1% budget the coding agent builds a Matérn kernel ridge regression policy predicting actions from states, scoring 41.03 normalized vs 40.886 average of the demonstration trajectories, without added interaction or task-specific RL training.
---
## How efficiency is measured
**Covers:** chunk lines 3–12, 54–55 (protocol paragraph)

Online, a performance target is defined per task. Offline, data efficiency is assessed by varying the amount of previously collected experience, then evaluating the resulting policies under different data budgets without collecting additional environment interactions during development.

> "In online settings, a performance target is defined for each task to enable a consistent comparison of the environment steps required by different methods. Specifically, the targets are set to an 80% win rate for SMAC and an 80% success rate for MiniGrid. For MPE and Box2D, the target is the lowest final-test mean return among the three model-free RL runs."

Counting rules (verbatim):

> "The interaction cost of PS-RWM includes all development steps up to the first 100-episode validation that reaches the target, including unsuccessful attempts and earlier policy versions. For online RL baselines, the required steps are determined by the earliest periodic or final checkpoint evaluation that reaches the target. Since Box2D reports training returns, smoothed training returns are used instead to determine target attainment. RL evaluation interactions and model-generated rollouts are accounted for separately."

## Online: environment steps to reach target
**Covers:** chunk lines 56–62, 89–117 (Table 4)

Summary claim (verbatim):

> "PS-RWM successfully reaches the target in all three independent runs on 15 of the 16 scenarios."

> "This represents a reduction of more than 200 times in environment interactions."

> "For instance, PS-RWM reaches the target on BipedalWalker after 529,773 steps, compared with 633,333 steps for PPO."

Table 4 as given in the chunk (mean steps to first attainment among successful runs; parentheses = successful runs out of three; bold = fewest steps in source; dash = never reached):

| Benchmark | Scenario | Target | Model-Free RL | Model-Based RL | PS-RWM |
|---|---|---|---|---|---|
| SMAC (vs QMIX / MBVD) | 3s_vs_5z | 80 | 1,617,569 (3/3) | 1,821,847 (3/3) | 19,409 (3/3) |
| SMAC | 8m_vs_9m | 80 | 490,910 (3/3) | 320,452 (3/3) | 27,413 (2/3) |
| SMAC | 3s5z_vs_3s6z | 80 | — (0/3) | 972,874 (1/3) | 70,711 (3/3) |
| SMAC | corridor | 80 | — (0/3) | 2,002,383 (1/3) | 47,744 (3/3) |
| MPE (vs MAPPO / SeqWM) | Spread (3 agents) | −81.78 | 2,900,000 (3/3) | 166,667 (3/3) | 2,500 (3/3) |
| MPE | Reference | −10.34 | 6,066,667 (3/3) | 10,000,000 (3/3) | 2,583 (3/3) |
| MPE | Speaker–Listener | −8.53 | 2,533,333 (3/3) | 533,333 (3/3) | 9,667 (3/3) |
| MPE | Spread (5 agents) | −188.63 | 3,066,667 (3/3) | 2,433,333 (3/3) | 3,158 (3/3) |
| MiniGrid (vs DQN / DreamerV3) | DoorKey (8 × 8) | 80 | — (0/3) | 400,000 (3/3) | 1,789 (3/3) |
| MiniGrid | FourRooms | 80 | — (0/3) | 3,100,000 (3/3) | 3,651 (3/3) |
| MiniGrid | Dynamic Obstacles (8 × 8) | 80 | 533,333 (3/3) | 3,500,000 (1/3) | 1,643 (3/3) |
| MiniGrid | Memory (S17, random) | 80 | — (0/3) | — (0/3) | 1,221 (3/3) |
| Box2D (vs PPO / DreamerV3) | LunarLander (no wind) | 210.72 | 2,133,333 (3/3) | 1,100,000 (3/3) | 20,316 (3/3) |
| Box2D | LunarLander (wind) | 120.27 | 2,566,667 (3/3) | 700,000 (3/3) | 50,630 (3/3) |
| Box2D | BipedalWalker | 170.72 | 633,333 (3/3) | 2,166,667 (3/3) | 529,773 (3/3) |
| Box2D | BipedalWalker Hardcore | −99.03 | 666,667 (3/3) | 566,667 (3/3) | 59,193 (3/3) |

Overall conclusion (verbatim):

> "Overall, these results suggest that reasoning over readable world models can substantially reduce the experience required to obtain competitive policies."

## Offline: learning from limited data
**Covers:** chunk lines 63–71

Setup: four nested subsets of halfcheetah-medium-v2, from 1% to 100% of the original dataset (Table 5 referenced but not contained in this chunk extract).

> "PS-RWM can construct an effective controller using only 1% of the data, corresponding to 10 trajectories and 10,000 transitions."

Mechanism and score (verbatim):

> "With this limited experience, the coding agent constructs a policy based on Matérn kernel ridge regression to predict control actions from observed states."

> "The resulting policy achieves a D4RL normalized score of 41.03, comparable to the average score of 40.886 obtained by the demonstration trajectories."

> "Notably, this policy is constructed without additional environment interaction or task-specific RL training."

Interpretation (verbatim):

> "These results suggest that PS-RWM can extract useful control strategies from limited offline experience by combining readable world models with conventional statistical learning methods."

## Closing transition in the chunk
**Covers:** chunk lines 119–126

> "The above results demonstrate that readable world models can substantially reduce the experience required for effective policy development. PS-RWM achieves competitive performance with fewer environment interactions in online settings and constructs effective policies from limited data in offline settings. To better understand these findings, we next examine the decision-making mechanisms and evolution of the synthesized policies."

Note: this chunk extract also contains full Table 2 (D4RL) and Table 3 (BabyAI) bodies spanning the page break; those performance numbers belong to the overall-results page, so they are not repeated here beyond this note.
