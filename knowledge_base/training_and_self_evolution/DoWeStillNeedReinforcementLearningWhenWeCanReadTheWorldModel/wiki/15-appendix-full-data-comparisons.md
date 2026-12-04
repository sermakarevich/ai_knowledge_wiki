[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix: Full-Data Comparisons, Baselines, and Condition Settings
**In one sentence:** The appendix fixes the data, training, and execution rules behind the comparisons: 2,000-trajectory full-data BabyAI inputs with exact transition counts, nested 64/256 demonstration subsets, shared 50k-update BabyAI and default-setting HalfCheetah baselines evaluated over 100 episodes, matched with/without-RWM-access interfaces, and sparse-reward and partial-observability variants that keep dynamics fixed while changing rewards or views.
## Key points
- Each of the six BabyAI tasks uses 2,000 expert trajectories in the full-data comparison: 1,000 from Minari's task-specific optimal-v0 plus 1,000 from optimal-fullobs-v0 replayed into native local observations.
- Full-data transition counts differ sharply by task (Table 16): GoToRedBall 10,737, GoToLocal 10,809, GoToSeq 147,256, PutNextLocal 24,156, UnlockLocalDist 32,285, BossLevel 164,116.
- The M = 64 and M = 256 budgeted inputs are nested subsets from a separate 1,000-episode optimal-fullobs-v0 pool per task, taking the first 64 or 256 complete trajectories after sorting IDs and shuffling once with seed 0, independent of reward or length.
- View-size changes do not change trajectory number or length, and budgeted M = 64/256 counts range from ~315–5,081 and ~1,308–20,275 transitions across tasks; M = 0 contains no transitions.
- All BabyAI baselines use 50,000 updates, batch size 64, learning rate 1e-4, and a 20-step history window; HalfCheetah keeps released default training settings via CORL, author implementations, D4RL Evaluations, and a JAX CQL adaptation.
- Every frozen checkpoint is evaluated over 100 episodes with shared environment seeds and native episode limits, reporting D4RL normalized scores for HalfCheetah and success rates (plus mean episode length in partial-observation runs) for BabyAI.
- With/without readable-world-model access share task descriptions, interface docs, development prompts, and trial feedback; only the RWM condition gets environment code during development, and both execute on public observations plus policy-local memory without scenario-name or episode-step fields.
- Sparse-reward and partial-observability variants preserve dynamics, action spaces, and episode limits while altering only rewards or views: SMAC sparse via `reward_sparse=True`, MiniGrid DoorKey dense via potential shaping, Box2D sparse via +100/-100/0 terminal-only returns, and MiniGrid 7×7→5×5/full-grid plus SMAC sight radius 9→5/15.
---
## Full-data comparisons and demonstration budgets
**Covers:** Appendix A.2.2-equivalent: full-data construction, Table 16 transition counts, M = 0/64/256 pool and nesting rule

Each of the six tasks uses 2,000 expert trajectories: "1,000 from Minari's task-specific optimal-v0 dataset and 1,000 from optimal-fullobs-v0."

> "The second source is converted to native local observations by replaying the recorded actions before policy construction."

The resulting data contain "local symbolic observations, mission text, direction, actions, rewards, and episode-ending flags."

> "The full-data comparison and the three view-size conditions use the same trajectories; changing the view size does not change their number or length."

Table 16 — BabyAI transition counts by construction input:

| Task | Full data (2,000 trajectories) | M = 64 | M = 256 |
|---|---|---:|---:|
| GoToRedBall | 10,737 | 318 | 1,308 |
| GoToLocal | 10,809 | 315 | 1,393 |
| GoToSeq | 147,256 | 4,651 | 18,225 |
| PutNextLocal | 24,156 | 813 | 3,128 |
| UnlockLocalDist | 32,285 | 1,129 | 4,175 |
| BossLevel | 164,116 | 5,081 | 20,275 |

> "Full-data and budgeted inputs use the different source pools described at left. The M = 0 condition contains no transitions."

Demonstration budgets: "The M = 0, 64, 256 experiment uses a separate pool of 1,000 optimal-fullobs-v0 episodes per task."

> "We sort episode IDs, shuffle once with seed 0, and take the first 64 or 256 complete trajectories, yielding nested subsets."

> "Selection is independent of reward or trajectory length."

> "These inputs retain full-map observations; the deployed policy receives only the local 7 × 7 view and within-episode history."

> "At M = 0, no demonstrations or dataset summaries are supplied."

## Baselines and evaluation
**Covers:** Appendix A.2.3: D4RL sources, BabyAI/HalfCheetah implementations, training hyperparameters, 100-episode frozen-checkpoint protocol

> "Published D4RL baseline scores in Table 2 are taken from prior work [78]."

> "The BabyAI and HalfCheetah data-efficiency comparisons are local reruns."

BabyAI uses "our PyTorch implementations with discrete-action adaptations where needed."

> "All BabyAI baselines, including the partial-observation comparisons, use 50,000 updates, batch size 64, learning rate 10−4, and a 20-step history window."

For HalfCheetah: "we use CORL for BC, the authors' implementations of TD3+BC, IQL, and DT, D4RL Evaluations for BEAR, and a JAX adaptation of CQL."

> "We retain the released default training settings."

> "We evaluate each frozen final checkpoint over 100 episodes using the same environment seeds across methods and the native episode limits."

> "We report D4RL normalized scores for HalfCheetah and success rates for BabyAI, with mean episode length additionally reported in the partial-observation experiments."

## With and without readable world model access
**Covers:** Appendix A.3.1–A.3.2 and Table 17: shared development/execution interfaces across SMAC, MPE, MiniGrid, Box2D, and D4RL Kitchen

> "Across SMAC, MPE, MiniGrid, and Box2D, both conditions share task descriptions, interface documentation, the development prompt, and trial feedback."

> "Only the condition with RWM access receives environment code during development."

> "At execution, both use only public observations and policy-local memory, without scenario-name or episode-step fields."

> "Each SMAC or MPE agent runs in a separate process using only its own observation and action history; SMAC also provides legal-action masks."

> "Feedback includes scores and recorded observations, actions, rewards, and episode endings."

Table 17 — Public execution interfaces shared by both access conditions:

| Environment | Public execution interface shared by both conditions |
|---|---|
| SMAC | Each unit's local observation, legal-action mask, and own previous action; one legal discrete action per decision. |
| MPE | Each agent's local observation and its own bounded continuous action; in Speaker–Listener, the two roles communicate through environment messages. |
| MiniGrid | A flattened symbolic observation containing the 7 × 7 local view and the task instruction; three discrete actions in Dynamic Obstacles and seven in the other three tasks. |
| Box2D | Frozen PPO-normalized and clipped observations; bounded continuous actions for the lander or walker. |

D4RL Kitchen offline comparison: "Both conditions give PS-RWM the same offline data, task goals, and public interface."

> "The condition with RWM access adds environment code and implementation details such as object reference configurations and the completion threshold."

> "Frozen policies act on public observations and episode history during evaluation on the same 100 seeds."

> "Both conditions construct policies without environment interaction, using the offline data and evaluation setup in Appendix A.2."

## Sparse rewards and partial observability settings
**Covers:** Appendix A.4.1–A.4.2: SMAC/MiniGrid/Box2D sparse-reward constructions and MiniGrid/SMAC view-size and sight-radius conditions

Sparse-reward coverage: "four SMAC scenarios (3s_vs_5z, 8m_vs_9m, 3s5z_vs_3s6z, and corridor), DoorKey-8 × 8, and continuous LunarLander with and without wind."

> "Within each task, the reward variants retain the corresponding transition dynamics, observation interface, action space, and episode limit."

SMAC: "We use the environment's built-in reward_sparse parameter"; "Setting reward_sparse=False retains the dense reward, whereas reward_sparse=True enables sparse rewards."

> "For each reward setting, QMIX is trained independently with three random seeds for 2 million environment steps per seed."

> "The final policy from each run is evaluated over 100 episodes."

> "We report the mean and sample standard deviation of the resulting win rates across the three training seeds."

For PS-RWM sparse SMAC: "removing intermediate damage and kill reward terms from the environment implementation while retaining terminal outcome rewards."

MiniGrid DoorKey-8 × 8: "natively a sparse-reward task, providing a nonzero reward only upon reaching the goal."

Dense variant adds potential-based shaping:

```text
r_dense = r_sparse + 0.99Φ(s_{t+1}) − Φ(s_t)
```

where "Φ(s) = −[k + min(d/14, 1)]/3", "d is the Manhattan distance to the current subgoal", and "k represents task progress: k = 2 targets the key before acquisition, k = 1 targets the locked door while carrying the matching key, and k = 0 targets the goal after unlocking."

> "The potential is set to zero upon true termination and retained at time-limit truncation."

Box2D sparse LunarLander: remove "intermediate shaping rewards associated with position, velocity, orientation, and ground contact, together with fuel penalties."

> "Nonterminal transitions receive zero reward, while environment-defined successful and unsuccessful terminations receive +100 and −100, respectively."

> "Episodes ending solely because of the time limit receive zero reward."

> "Under this formulation, the undiscounted episode return is determined entirely by the terminal outcome and takes values in {−100, 0, 100}."

> "Dense-reward returns additionally accumulate intermediate shaping terms and fuel penalties, so their numerical values are not directly comparable with sparse-reward returns."

MiniGrid partial observability: DoorKey-8 × 8, FourRooms, Dynamic-Obstacles-8 × 8, and MemoryS17Random; "The default observation is an egocentric 7 × 7 symbolic view."

> "We reduce this view to 5 × 5 using ViewSizeWrapper, or replace it with a world-aligned full-grid observation using FullyObsWrapper."

SMAC partial observability: 3s_vs_5z, 8m_vs_9m, and 3s5z_vs_3s6z; default sight radius 9 changed "to either 5 or 15."

> "Observation-vector dimensions, unit slots, and normalization of distances and relative coordinates by 9 remain fixed."

> "The native shooting range of 6 and available-action masks are also preserved."

> "Consequently, under radius 5, the action mask may still reveal attack availability for enemies outside the entity-observation radius."
