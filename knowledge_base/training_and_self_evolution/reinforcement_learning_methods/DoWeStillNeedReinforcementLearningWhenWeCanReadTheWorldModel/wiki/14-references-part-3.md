[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References Part 3 — Offline RL and Experimental Setup Appendix
**In one sentence:** This chunk lists references [72]–[78] on offline RL and decision-making plus Appendix A experimental setup with online task configurations, RL training budgets, and D4RL dataset sizes.
## Key points
- Reference [72] is Fujimoto and Gu's minimalist offline RL paper at NeurIPS 2021, pages 20132–20145.
- Reference [73] is Chen et al.'s Decision Transformer on RL via sequence modeling at NeurIPS 2021, pages 15084–15097.
- Reference [78] is Hu et al.'s Q-value regularized transformer for offline RL at ICML 2024.
- Online setup uses three independent coding sessions per environment family covering four scenarios in Table 13, with 1,600 attempted episodes per scenario and 100 episodes per complete policy validation.
- RL training budgets are 2.05M steps for QMIX/MBVD on SMAC and 10.00M steps for MAPPO, SeqWM, DQN/DreamerV3, and PPO/DreamerV3, with final evaluations of 32–50 episodes per seed.
- D4RL AntMaze datasets each contain 1,000,000 transitions, Maze2D ranges from 999,869 to 3,999,692 transitions, and Adroit human datasets are small (5,000–11,310) versus 500,000–1,000,000 cloned transitions.
- HalfCheetah data budgets on halfcheetah-medium-v2 use 10, 100, 300, and 1,000 trajectories of 1,000 transitions each for 1%, 10%, 30%, and 100%, with nested subsets shuffled once with seed 0.
---
## References [72]–[78]
**Covers:** Reference list entries [72]–[78]

| # | Citation |
|---|---|
| [72] | Scott Fujimoto and Shixiang Shane Gu. A minimalist approach to offline reinforcement learning. In Marc'Aurelio Ranzato et al., editors, Advances in Neural Information Processing Systems 34, NeurIPS 2021, December 6-14, 2021, virtual, pages 20132–20145, 2021. |
| [73] | Lili Chen, Kevin Lu, Aravind Rajeswaran, Kimin Lee, Aditya Grover, Michael Laskin, Pieter Abbeel, Aravind Srinivas, and Igor Mordatch. Decision transformer: Reinforcement learning via sequence modeling. In NeurIPS 34, NeurIPS 2021, virtual, pages 15084–15097, 2021. |
| [74] | Marcin Andrychowicz et al. Hindsight experience replay. In Advances in Neural Information Processing Systems 30, December 4-9, 2017, Long Beach, CA, USA, pages 5048–5058, 2017. |
| [75] | Adrien Ecoffet, Joost Huizinga, Joel Lehman, Kenneth O. Stanley, and Jeff Clune. First return, then explore. Nat., 590(7847):580–586, 2021. |
| [76] | Leslie Pack Kaelbling, Michael L. Littman, and Anthony R. Cassandra. Planning and acting in partially observable stochastic domains. Artif. Intell., 101(1-2):99–134, 1998. |
| [77] | Frans A. Oliehoek, Matthijs T. J. Spaan, and Nikos Vlassis. Optimal and approximate q-value functions for decentralized pomdps. CoRR, abs/1111.0062, 2011. |
| [78] | Shengchao Hu et al. Q-value regularized transformer for offline reinforcement learning. In Proceedings of the 41st International Conference on Machine Learning, ICML'24. JMLR.org, 2024. |

## Appendix A.1 Online Experimental Setup
**Covers:** Appendix A, A.1–A.1.2, Tables 13–14, p. 26–27

Verbatim protocol: "For each condition, with or without readable world model access, PS-RWM uses three independent coding sessions per environment family, each covering the four scenarios in Table 13. Each RL baseline uses three independent training seeds per scenario. Each coding session has a budget of 1,600 attempted episodes per scenario, with 100 episodes per complete policy validation."

Table 13 core online scenarios and max steps: SMAC 3s_vs_5z 250, 8m_vs_9m 120, 3s5z_vs_3s6z 170, corridor 400; MPE Spread (3 agents) 25, Reference 25, Speaker–Listener 25, Spread (5 agents) 25; MiniGrid DoorKey (8×8) 640, FourRooms 100, Dynamic Obstacles (8×8) 256, Memory (S17, random) 1,445; Box2D LunarLander (no wind) 1,000, LunarLander (wind) 1,000, BipedalWalker 1,600, BipedalWalker Hardcore 2,000.

Environment settings: "SMAC uses StarCraft II 4.10 at difficulty level 7, with eight game loops per decision. MPE uses continuous actions. MiniGrid uses a 7 × 7 local view, with four moving obstacles in Dynamic Obstacles and random corridor length in Memory. The wind-enabled LunarLander uses wind power 15 and turbulence power 1.5."

Development objectives: "SMAC and MiniGrid target 100% win rate and success rate, respectively, in complete 100-episode validations. MPE and Box2D maximize mean episode return."

Baselines: "QMIX and MBVD use shaped rewards. DQN and DreamerV3 receive MiniGrid's flattened symbolic local view and mission encoding. PPO and DreamerV3 use the native Box2D vector observations and continuous actions. We use PyMARL for QMIX, HARL for MAPPO, CleanRL for DQN and PPO, the authors' implementations of MBVD and SeqWM, and the official JAX implementation of DreamerV3."

Table 14 training budgets (M = 10⁶ steps; K = 10³ steps): SMAC QMIX/MBVD 2.05M, interval 10K, 32 periodic / 32 final episodes; MAPPO 10.00M, 100K interval, 20 / 50; MPE SeqWM 10.00M, 100K interval, 20 / 50; MiniGrid DQN/DreamerV3 10.00M, 100K interval, 20 / 50; Box2D PPO/DreamerV3 10.00M, no periodic, 50 final. Note: "Box2D learning curves use training returns. SeqWM on Spread (5 agents) uses an 8M-step comparison cutoff."

Accounting: "SMAC, MPE, and MiniGrid use periodic evaluation scores. Box2D uses complete training-episode returns in 100,000-step bins. We apply a trailing mean of up to five points or bins per seed and report across-seed means and sample standard deviations." Also: "One joint multi-agent transition counts as one environment step. RL training steps exclude evaluation and model-generated rollouts."

## Appendix A.2.1 D4RL Datasets
**Covers:** Appendix A.2–A.2.1, Table 15

"We use the full files except for the HalfCheetah data-budget comparison. Recorded segments need not form complete episodes; Maze2D counts exclude the unfinished trailing segment omitted during export."

Table 15 transitions: antmaze-umaze-v2 1,000,000; antmaze-umaze-diverse-v2 1,000,000; antmaze-medium-play-v2 1,000,000; antmaze-medium-diverse-v2 1,000,000; antmaze-large-play-v2 1,000,000; antmaze-large-diverse-v2 1,000,000; maze2d-umaze-v1 999,869; maze2d-medium-v1 1,999,733; maze2d-large-v1 3,999,692; kitchen-complete-v0 3,680; kitchen-partial-v0 136,950; pen-human-v0 5,000; pen-cloned-v0 500,000; hammer-human-v0 11,310; hammer-cloned-v0 1,000,000; door-human-v0 6,729; door-cloned-v0 1,000,000; halfcheetah-medium-v2 1,000,000; halfcheetah-medium-replay-v2 202,000; halfcheetah-medium-expert-v2 2,000,000; hopper-medium-v2 999,906; hopper-medium-replay-v2 402,000; hopper-medium-expert-v2 1,999,400; walker2d-medium-v2 999,995; walker2d-medium-replay-v2 302,000; walker2d-medium-expert-v2 1,999,209.

HalfCheetah budgets: "On halfcheetah-medium-v2, the 1%, 10%, 30%, and 100% budgets contain 10, 100, 300, and 1,000 trajectories of 1,000 transitions each. We shuffle trajectory IDs once with seed 0 and take prefixes, yielding nested subsets shared by all methods. Selection is independent of return, and temporal order within each trajectory is preserved."
