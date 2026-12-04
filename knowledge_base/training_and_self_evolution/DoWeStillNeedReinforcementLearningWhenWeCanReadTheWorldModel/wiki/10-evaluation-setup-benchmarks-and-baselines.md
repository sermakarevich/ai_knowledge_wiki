[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Partial Observability: PS-RWM Under Varying Observation Scopes
**In one sentence:** PS-RWM keeps strong success under restricted observations by writing explicit memory and state-inference rules into code, and a single interaction-free source-guided revision restores near-perfect MiniGrid performance when observation size changes, while SMAC adaptation is task-dependent.
## Key points
- Section 7.2 frames partial observability as a fundamental challenge where single observations do not reveal full state, worse in multi-agent coordination on limited local information.
- Online MiniGrid: PS-RWM reaches 100% on all four tasks under the original 7x7 view, while DQN struggles on history-dependent tasks and QMIX varies strongly with sight radius.
- Online transfer: moving a 7x7 policy to full or 5x5 views degrades it sharply from observation-handling mismatch, but one source-guided revision without environment interaction restores ~98-100% success.
- Online SMAC: larger sight radius keeps PS-RWM strong and above QMIX; smaller radius is task-dependent, and one interaction-free revision helps some scenarios but can hurt previously good strategies.
- Offline BabyAI (7x7, 5x5, 3x3 on the same trajectories via spatial cropping, 100 shared seeds): PS-RWM stays at ~91-100% success while baselines (BC, TD3+BC, IQL, CQL, BEAR, DT) are much lower on hard tasks.
- Restricted views mainly cost steps, not success, for PS-RWM: e.g. GoToSeq stays 100% at 7x7 and 3x3 but mean length rises from 60.2 to 135.8 steps.
- Mechanism stated in the chunk: generated policies explicitly keep memory — GoToRedBall builds a relative map from history, PutNextLocal remembers object locations and past actions, Memory keeps past cues, FourRooms infers unobserved map structure.
---
## 7.2 Partial Observability — framing
**Covers:** Section 7.2 opening paragraphs

> "Partial observability poses a fundamental challenge to sequential decision-making, as individual observations may not fully reveal the underlying environment state [76]. This challenge becomes more pronounced in multi-agent environments, where agents must coordinate their actions based on limited local information [77]."

- The chunk investigates PS-RWM under varying observation scopes in both online and offline settings.
- Online setting compares PS-RWM with conventional RL under different observations in MiniGrid and SMAC.
- Stated RL finding: "broader observations do not necessarily lead to better RL performance. DQN struggles on several MiniGrid tasks requiring historical information, while QMIX exhibits considerable performance variations across different sight radii."

## Online — MiniGrid (Table 10: Original Policy vs One-Round Revision)
**Covers:** Section 7.2 Online, MiniGrid rows of Table 10

Table columns in the chunk: Benchmark / Scenario / Observation / Original Policy / One-Round Revision. Values are success (%) as `mean ± std`. The `—` entries appear under One-Round Revision for the original 7x7 rows (no revision needed).

| Scenario | Obs | Original Policy | One-Round Revision |
|---|---|---|---|
| DoorKey (8x8) | Full | 0.00 ± 0.00 | 100.00 ± 0.00 |
| DoorKey (8x8) | 7x7 | 0.00 ± 0.00 / 100.00 ± 0.00 (two reported cells) | — |
| DoorKey (8x8) | 5x5 | 0.00 ± 0.00 | 100.00 ± 0.00 |
| FourRooms | Full | 2.67 ± 2.31 / 11.33 ± 0.58 (two reported cells) | 100.00 ± 0.00 |
| FourRooms | 7x7 | 1.33 ± 1.15 / 100.00 ± 0.00 (two reported cells) | — |
| FourRooms | 5x5 | 3.33 ± 3.06 / 1.00 ± 1.00 (two reported cells) | 98.67 ± 1.53 |
| Dynamic Obstacles (8x8) | Full | 4.67 ± 8.08 / 1.33 ± 2.31 (two reported cells) | 100.00 ± 0.00 |
| Dynamic Obstacles (8x8) | 7x7 | 90.67 ± 4.16 / 100.00 ± 0.00 (two reported cells) | — |
| Dynamic Obstacles (8x8) | 5x5 | 87.33 ± 3.06 / 0.00 ± 0.00 (two reported cells) | 100.00 ± 0.00 |
| Memory (S17, random) | Full | 40.00 ± 24.25 / 0.00 ± 0.00 (two reported cells) | 100.00 ± 0.00 |
| Memory (S17, random) | 7x7 | 22.00 ± 19.08 / 100.00 ± 0.00 (two reported cells) | — |
| Memory (S17, random) | 5x5 | 49.33 ± 5.03 / 0.00 ± 0.00 (two reported cells) | 100.00 ± 0.00 |

Chunk claims for MiniGrid:
- "PS-RWM achieves perfect success across all four MiniGrid tasks under the original 7 × 7 observation setting."
- "The generated policies explicitly incorporate memory and state inference to compensate for incomplete observations. For example, the Memory policy retains previously observed cues, while the FourRooms policy infers unobserved map structures from accumulated information."
- "Directly transferring these policies to different observation dimensions leads to substantial degradation due to mismatches in observation handling."
- "However, a single source-guided revision without additional environment interaction restores nearly perfect success under both full and 5 × 5 observations."

## Online — SMAC sight-radius adaptation (Table 10 SMAC rows)
**Covers:** Section 7.2 Online, SMAC rows of Table 10

| Scenario | Obs | Original Policy (reported cells) | One-Round Revision |
|---|---|---|---|
| 3s_vs_5z | 15s | 66.00 ± 43.35 / 100.00 ± 0.00 | 100.00 ± 0.00 |
| 3s_vs_5z | 9s | 69.79 ± 28.36 / 100.00 ± 0.00 | — |
| 3s_vs_5z | 5s | 83.67 ± 25.70 / 93.33 ± 0.58 | 96.33 ± 1.53 |
| 8m_vs_9m | 15s | 96.67 ± 2.52 / 97.67 ± 1.15 | 71.33 ± 3.51 |
| 8m_vs_9m | 9s | 94.79 ± 6.51 / 85.33 ± 18.18 | — |
| 8m_vs_9m | 5s | 95.33 ± 1.53 / 4.00 ± 1.73 | 1.67 ± 1.15 |
| 3s5z_vs_3s6z | 15s | 21.67 ± 36.67 / 100.00 ± 0.00 | 100.00 ± 0.00 |
| 3s5z_vs_3s6z | 9s | 6.25 ± 5.41 / 100.00 ± 0.00 | — |
| 3s5z_vs_3s6z | 5s | 31.00 ± 53.69 / 5.67 ± 1.53 | 34.00 ± 6.08 |

Chunk claims for SMAC:
- "Unlike MiniGrid, changing the sight radius preserves the observation vector format, allowing direct execution of the original policies."
- "With expanded visibility, PS-RWM maintains strong performance and outperforms QMIX across the evaluated scenarios."
- "Under restricted visibility, however, the results become more task-dependent. Some policies remain competitive, while others suffer substantial degradation because their decision rules rely on information about nearby units."
- "A single interaction-free revision improves performance in certain scenarios but can also weaken previously effective strategies."
- Summary sentence: "These results suggest that explicit decision rules can support adaptation to changing visibility, although their effectiveness depends on the information available during execution."

## Offline — BabyAI under 7x7 / 5x5 / 3x3 (Table 11)
**Covers:** Section 7.2 Offline + Table 11: Offline BabyAI success rates (%) and mean episode lengths (steps) under different view sizes

Setup from the chunk: six BabyAI instruction-following tasks; same offline trajectories across settings with smaller views by consistent spatial cropping; each policy independently constructed and evaluated on the same 100 environment seeds.

| Task | Method | 7x7 Success / Length | 5x5 Success / Length | 3x3 Success / Length |
|---|---|---|---|---|
| GoToRedBall | PS-RWM | 100.0 / 5.4 | 100.0 / 6.0 | 100.0 / 9.0 |
| GoToRedBall | BC | 94.3 / 9.3 | 94.7 / 10.6 | 89.7 / 17.1 |
| GoToRedBall | TD3+BC | 91.7 / 11.0 | 92.7 / 11.0 | 91.3 / 15.9 |
| GoToRedBall | IQL | 93.0 / 10.3 | 92.7 / 11.8 | 87.0 / 19.1 |
| GoToRedBall | CQL | 96.3 / 8.5 | 95.3 / 9.5 | 97.0 / 13.7 |
| GoToRedBall | BEAR | 90.3 / 11.8 | 89.7 / 12.8 | 85.3 / 20.2 |
| GoToRedBall | DT | 98.7 / 8.4 | 99.0 / 9.7 | 98.0 / 13.7 |
| GoToLocal | PS-RWM | 100.0 / 4.9 | 100.0 / 5.5 | 100.0 / 8.3 |
| GoToLocal | BC | 73.7 / 30.9 | 74.3 / 30.6 | 75.0 / 31.0 |
| GoToLocal | TD3+BC | 75.7 / 29.5 | 73.3 / 29.4 | 73.7 / 30.8 |
| GoToLocal | IQL | 74.0 / 30.2 | 73.3 / 31.1 | 71.7 / 32.4 |
| GoToLocal | CQL | 76.3 / 29.4 | 75.0 / 29.2 | 69.7 / 32.1 |
| GoToLocal | BEAR | 73.0 / 29.5 | 70.0 / 30.8 | 71.0 / 31.5 |
| GoToLocal | DT | 80.3 / 26.2 | 79.0 / 26.8 | 82.7 / 28.3 |
| GoToSeq | PS-RWM | 100.0 / 60.2 | 98.3 / 134.3 | 100.0 / 135.8 |
| GoToSeq | BC | 52.0 / 668.4 | 50.3 / 685.6 | 41.7 / 781.3 |
| GoToSeq | TD3+BC | 41.0 / 735.0 | 40.3 / 764.2 | 34.3 / 814.1 |
| GoToSeq | IQL | 53.3 / 662.4 | 51.7 / 668.7 | 47.0 / 735.8 |
| GoToSeq | CQL | 55.0 / 640.2 | 49.7 / 687.0 | 42.3 / 785.2 |
| GoToSeq | BEAR | 56.7 / 642.3 | 34.7 / 830.7 | 26.0 / 891.3 |
| GoToSeq | DT | 70.3 / 577.1 | 71.3 / 577.7 | 73.3 / 558.2 |
| PutNextLocal | PS-RWM | 100.0 / 12.2 | 100.0 / 12.8 | 100.0 / 18.3 |
| PutNextLocal | BC | 11.7 / 121.1 | 12.7 / 119.5 | 11.0 / 120.6 |
| PutNextLocal | TD3+BC | 13.7 / 119.6 | 10.0 / 120.9 | 14.3 / 118.8 |
| PutNextLocal | IQL | 9.3 / 121.3 | 14.3 / 116.6 | 14.3 / 119.2 |
| PutNextLocal | CQL | 19.0 / 116.2 | 15.3 / 117.9 | 18.7 / 116.3 |
| PutNextLocal | BEAR | 14.3 / 117.6 | 16.7 / 116.6 | 14.3 / 120.2 |
| PutNextLocal | DT | 12.7 / 119.1 | 13.0 / 118.2 | 15.7 / 116.8 |
| UnlockLocalDist | PS-RWM | 100.0 / 16.1 | 100.0 / 19.0 | 100.0 / 26.8 |
| UnlockLocalDist | BC | 53.7 / 294.1 | 62.0 / 269.9 | 49.0 / 338.7 |
| UnlockLocalDist | TD3+BC | 38.3 / 364.6 | 36.7 / 376.3 | 47.3 / 340.0 |
| UnlockLocalDist | IQL | 58.0 / 276.1 | 50.0 / 316.3 | 61.3 / 308.1 |
| UnlockLocalDist | CQL | 50.7 / 297.1 | 47.7 / 316.2 | 47.3 / 334.4 |
| UnlockLocalDist | BEAR | 35.0 / 397.2 | 27.3 / 430.4 | 40.3 / 379.7 |
| UnlockLocalDist | DT | 84.7 / 165.5 | 83.7 / 193.8 | 80.0 / 217.8 |
| BossLevel | PS-RWM | 95.7 / 158.6 | 91.0 / 248.5 | 95.3 / 232.9 |
| BossLevel | BC | 30.7 / 1072.2 | 30.7 / 1074.7 | 28.0 / 1097.3 |
| BossLevel | TD3+BC | 30.7 / 1078.4 | 29.3 / 1069.4 | 30.0 / 1080.9 |
| BossLevel | IQL | 32.3 / 1055.7 | 31.0 / 1073.8 | 26.0 / 1110.5 |
| BossLevel | CQL | 23.3 / 1142.3 | 21.0 / 1150.7 | 19.7 / 1165.4 |
| BossLevel | BEAR | 23.3 / 1135.7 | 19.0 / 1156.8 | 16.0 / 1205.2 |
| BossLevel | DT | 45.3 / 1003.8 | 39.3 / 1027.8 | 41.3 / 1011.6 |

Chunk claims for offline:
- "PS-RWM maintains strong success rates even under severely restricted observations."
- "Reduced visibility primarily increases the number of actions required to complete tasks."
- Example given: "the GoToSeq policy maintains 100% success under both 7 × 7 and 3 × 3 observations, although its average episode length increases substantially."
- "In contrast, several offline learning baselines exhibit lower success rates and longer episodes as visibility decreases."
- "Analysis of the generated programs reveals that PS-RWM explicitly maintains memory to compensate for missing information. For instance, the GoToRedBall policy constructs a relative map from historical observations, while the PutNextLocal policy remembers object locations and previously executed actions to guide object placement."
