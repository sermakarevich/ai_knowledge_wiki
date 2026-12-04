> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Overall Policy Performance
**In one sentence:** Policies synthesized from readable world models (PS-RWM) without task-specific RL training are competitive with conventional RL, winning in 15 of 16 online scenarios and leading on Maze2D, AntMaze, Kitchen, and BabyAI while lagging on MuJoCo/Adroit precise continuous control.
## Key points
- PS-RWM outperforms the corresponding model-free RL baselines in 15 of the 16 online scenarios (Figure 3).
- In SMAC, PS-RWM achieves mean win rates of at least 99.3% on three maps, while QMIX and MBVD achieve higher scores on 8m_vs_9m.
- In MPE, PS-RWM outperforms MAPPO across all four tasks and surpasses SeqWM in three, with SeqWM achieving a higher return on Speaker–Listener.
- In single-agent benchmarks, PS-RWM achieves 100% success across all four MiniGrid tasks in each independent run.
- PS-RWM outperforms PPO across all Box2D tasks and surpasses DreamerV3 on both LunarLander variants, but DreamerV3 maintains an advantage on the more challenging BipedalWalker tasks.
- On offline D4RL, PS-RWM achieves the highest average normalized scores on Maze2D, AntMaze, and Kitchen, with advantages particularly pronounced in Maze2D and Kitchen where it outperforms all reported baselines across every evaluated task.
- PS-RWM remains less competitive on MuJoCo locomotion and Adroit manipulation, particularly in tasks requiring precise continuous control.
- On BabyAI instruction-following, PS-RWM achieves an average success rate of 99.28% (Table 3(a)), maintains 100% success across all six tasks even without demonstration data (Table 3(b)), with comparable performance at 64 demonstrations and 98.83% average at 256 demonstrations.
---
## Online performance without task-specific RL
**Covers:** "We first investigate whether policies synthesized from readable world models can achieve competitive performance without task-specific RL training" through BipedalWalker results (Figure 3).

> "We first investigate whether policies synthesized from readable world models can achieve competitive performance without task-specific RL training."

> "Figure 3 presents the performance of PS-RWM alongside the learning curves of conventional RL methods."

> "PS-RWM outperforms the corresponding model-free RL baselines in 15 of the 16 online scenarios."

| Benchmark | PS-RWM result from chunk | Baseline comparison from chunk |
|---|---|---|
| SMAC (4 maps) | Mean win rates of at least 99.3% on three maps | QMIX and MBVD achieve higher scores on 8m_vs_9m |
| MPE (4 tasks) | Outperforms MAPPO across all four tasks | Surpasses SeqWM in three; SeqWM higher return on Speaker–Listener |
| MiniGrid (DoorKey 8x8, FourRooms, Dynamic Obstacles 8x8, Memory S17 random) | 100% success across all four tasks in each independent run | — |
| Box2D (LunarLander no wind, LunarLander wind, BipedalWalker, BipedalWalker Hardcore) | Outperforms PPO across all Box2D tasks; surpasses DreamerV3 on both LunarLander variants | DreamerV3 maintains an advantage on the more challenging BipedalWalker tasks |

Figure 3 details from chunk: 16 online tasks across SMAC, MPE, MiniGrid, Box2D; solid curves show RL performance with shading for standard deviation across three runs; Box2D curves report training returns.

> "Overall, these results demonstrate the strong competitiveness of synthesized policies across diverse online decision-making environments."

## Offline results on fixed experience datasets
**Covers:** D4RL Maze2D / AntMaze / Kitchen and MuJoCo / Adroit paragraph (Table 2).

> "The offline experiments further examine whether effective policies can be constructed directly from fixed experience datasets."

| Dataset | PS-RWM result from chunk |
|---|---|
| Maze2D | Highest average normalized score; outperforms all reported baselines across every evaluated task |
| AntMaze | Highest average normalized score; competitive performance, although the advantages vary across datasets |
| Kitchen | Highest average normalized score; outperforms all reported baselines across every evaluated task |
| MuJoCo locomotion | Less competitive, particularly in tasks requiring precise continuous control |
| Adroit manipulation | Less competitive, particularly in tasks requiring precise continuous control |

> "These results indicate that direct policy synthesis can achieve strong performance in various offline decision-making problems, although its effectiveness remains task-dependent."

## BabyAI instruction-following under varying demonstration budgets
**Covers:** BabyAI paragraph (Table 3(a) and 3(b)).

> "Beyond D4RL, BabyAI extends the offline evaluation to instruction-following tasks under varying demonstration budgets."

| Setting | Average / per-task success from chunk |
|---|---|
| Table 3(a), with demonstrations | Average success rate of 99.28%, substantially outperforming all six learning-based baselines |
| Table 3(b), without demonstration data | 100% success rate across all six tasks |
| 64 demonstrations | Comparable performance (to 100%) |
| 256 demonstrations | Average success rate decreases slightly to 98.83% |

> "These findings suggest that readable world models can provide sufficient environmental knowledge to construct highly effective policies even when interaction experience is limited or unavailable during development."
**Covers:** Overall results: online (SMAC/MPE/MiniGrid/Box2D) and offline (D4RL/BabyAI) performance vs RL baselines.
