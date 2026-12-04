[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References Part 2: LLM Agents, Planning, and Benchmarks ([40]–[71])
**In one sentence:** This chunk is a bibliography batch listing references [40]–[71], covering LLM reasoning-and-acting agents, LLM planning and world-model use, code-as-policy and reward-generation work, plus the RL environments and algorithms used as baselines.
## Key points
- Reference [40] is Yao et al., "ReAct: Synergizing reasoning and acting in language models," published at ICLR 2023 in Kigali, Rwanda, May 1–5, 2023.
- References [41]–[42] are LLM agent planning and feedback methods: Sun et al. AdaPlanner and Shinn et al. Reflexion, both in NeurIPS 2023 (New Orleans, LA, USA, December 10–16, 2023).
- References [43]–[44] pair LLM-plus-planner approaches: Liu et al. LLM+P (CoRR abs/2304.11477, 2023) and Guan et al. on leveraging pre-trained LLMs to construct and utilize world models for model-based task planning (NeurIPS 2023).
- References [45]–[47] cover language-model robot programs: Liang et al. Code as Policies (ICRA, pp. 9493–9500, 2022), Singh et al. ProgPrompt (ICRA, pp. 11523–11530, 2022), and Huang et al. VoxPoser (CoRL 2023, vol. 229, pp. 540–562).
- References [48]–[53] cover open-ended and reward-generating agents: Wang et al. Voyager (TMLR 2024), Silver et al. generalized planning in PDDL domains (AAAI 2023), Yu et al. language-to-rewards (CoRL 2023, pp. 374–404), Xie et al. Text2Reward (ICLR 2024, Vienna, May 7–11, 2024), Ma et al. Eureka (ICLR 2024), and Ma et al. DrEureka (RSS XX, Delft, July 15–19, 2024).
- References [54]–[55] are 2026 CoRR preprints on code-based control and planning: Ahmed et al. "Code to control: Synthesizing parameterized reactive controllers" (abs/2609.38733) and Merler et al. "Coding agents for generalized task and motion planning problems" (abs/2609.30233).
- References [56]–[71] list environments, algorithms, and offline-RL datasets: LightGBM (NeurIPS 2017), Lasso (JRSS-B 58:267–288, 1996), SMAC (AAMAS 2019, pp. 2186–2188), MiniGrid & MiniWorld (NeurIPS 36, Dec 2023), Box2D game physics (2013), D4RL (abs/2004.07219, 2020), BabyAI (arXiv:1810.08272, 2018), QMIX (ICML 2018, vol. 80, pp. 4292–4301), PPO in cooperative games and PPO algorithms (NeurIPS 2022; abs/1707.06347), model-based MARL and sequential world models (NeurIPS vol. 35, pp. 11327–11340; ICLR 2026), and offline RL methods CQL (NeurIPS 2020), IQL (ICLR 2022), and BEAR bootstrapping-error reduction (NeurIPS 2019, pp. 11761–11771).
---
## Reasoning, planning, and acting agents ([40]–[42])
**Covers:** references [40]–[42]

| Ref | Verbatim title / citation |
|---|---|
| [40] | Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik R. Narasimhan, and Yuan Cao. "React: Synergizing reasoning and acting in language models." In The Eleventh International Conference on Learning Representations, ICLR 2023, Kigali, Rwanda, May 1-5, 2023. OpenReview.net, 2023. |
| [41] | Haotian Sun, Yuchen Zhuang, Lingkai Kong, Bo Dai, and Chao Zhang. "Adaplanner: Adaptive planning from feedback with language models." In NeurIPS 36, NeurIPS 2023, New Orleans, LA, USA, December 10 - 16, 2023, 2023. |
| [42] | Noah Shinn, Federico Cassano, Ashwin Gopinath, Karthik Narasimhan, and Shunyu Yao. "Reflexion: language agents with verbal reinforcement learning." In NeurIPS 36, NeurIPS 2023, New Orleans, LA, USA, December 10 - 16, 2023, 2023. |

## LLM planning and world-model use ([43]–[44])
**Covers:** references [43]–[44]

| Ref | Verbatim title / citation |
|---|---|
| [43] | Bo Liu, Yuqian Jiang, Xiaohan Zhang, Qiang Liu, Shiqi Zhang, Joydeep Biswas, and Peter Stone. "LLM+P: empowering large language models with optimal planning proficiency." CoRR, abs/2304.11477, 2023. |
| [44] | Lin Guan, Karthik Valmeekam, Sarath Sreedharan, and Subbarao Kambhampati. "Leveraging pre-trained large language models to construct and utilize world models for model-based task planning." In NeurIPS 36, NeurIPS 2023, New Orleans, LA, USA, December 10 - 16, 2023, 2023. |

## Code-as-policies and embodied agents ([45]–[49])
**Covers:** references [45]–[49]

| Ref | Verbatim title / citation |
|---|---|
| [45] | Jacky Liang, Wen-Long Huang, F. Xia, Peng Xu, Karol Hausman, Brian Ichter, Peter R. Florence, and Andy Zeng. "Code as policies: Language model programs for embodied control." 2023 IEEE ICRA, pages 9493–9500, 2022. |
| [46] | Ishika Singh, Valts Blukis, Arsalan Mousavian, Ankit Goyal, Dan-Fei Xu, Jonathan Tremblay, Dieter Fox, Jesse Thomason, and Animesh Garg. "Progprompt: Generating situated robot task plans using large language models." 2023 IEEE ICRA, pages 11523–11530, 2022. |
| [47] | Wenlong Huang, Chen Wang, Ruohan Zhang, Yunzhu Li, Jiajun Wu, and Li Fei-Fei. "Voxposer: Composable 3d value maps for robotic manipulation with language models." In CoRL 2023, 6-9 November 2023, Atlanta, GA, USA, volume 229 of PMLR, pages 540–562. PMLR, 2023. |
| [48] | Guanzhi Wang, Yuqi Xie, Yunfan Jiang, Ajay Mandlekar, Chaowei Xiao, Yuke Zhu, Linxi Fan, and Anima Anandkumar. "Voyager: An open-ended embodied agent with large language models." Trans. Mach. Learn. Res., 2024, 2024. |
| [49] | Tom Silver, Soham Dan, Kavitha Srinivas, Joshua B. Tenenbaum, Leslie Pack Kaelbling, and Michael Katz. "Generalized planning in pddl domains with pretrained large language models." In AAAI Conference on Artificial Intelligence, 2023. |

## Language-to-reward and sim-to-real ([50]–[55])
**Covers:** references [50]–[55]

| Ref | Verbatim title / citation |
|---|---|
| [50] | Wenhao Yu et al. "Language to rewards for robotic skill synthesis." In CoRL 2023, volume 229 of PMLR, pages 374–404. PMLR, 2023. |
| [51] | Tianbao Xie et al. "Text2reward: Reward shaping with language models for reinforcement learning." In ICLR 2024, Vienna, Austria, May 7-11, 2024. OpenReview.net, 2024. |
| [52] | Yecheng Jason Ma et al. "Eureka: Human-level reward design via coding large language models." In ICLR 2024, Vienna, Austria, May 7-11, 2024. OpenReview.net, 2024. |
| [53] | Yecheng Jason Ma et al. "Dreureka: Language model guided sim-to-real transfer." In Robotics: Science and Systems XX, Delft, The Netherlands, July 15-19, 2024, 2024. |
| [54] | Zergham Ahmed, Joshua B. Tenenbaum, Christopher Bates, and Samuel J. Gershman. "Code to control: Synthesizing parameterized reactive controllers." CoRR, abs/2609.38733, 2026. |
| [55] | Matteo Merler et al. "Coding agents for generalized task and motion planning problems." CoRR, abs/2609.30233, 2026. |

## Environments, algorithms, and offline RL ([56]–[71])
**Covers:** references [56]–[71]

| Ref | Verbatim title / citation |
|---|---|
| [56] | Guolin Ke et al. "Lightgbm: A highly efficient gradient boosting decision tree." In Neural Information Processing Systems, 2017. |
| [57] | Robert Tibshirani. "Regression shrinkage and selection via the lasso." Journal of the royal statistical society series b-methodological, 58:267–288, 1996. |
| [58] | Mikayel Samvelyan et al. "The starcraft multi-agent challenge." In AAMAS '19, Montreal, QC, Canada, May 13-17, 2019, pages 2186–2188. |
| [59] | Maxime Chevalier-Boisvert et al. "Minigrid & miniworld: Modular & customizable reinforcement learning environments for goal-oriented tasks." In NeurIPS 36, New Orleans, LA, USA, December 2023. |
| [60] | Ian Parberry. "Introduction to game physics with box2d." 2013. |
| [61] | Justin Fu et al. "D4rl: Datasets for deep data-driven reinforcement learning." ArXiv, abs/2004.07219, 2020. |
| [62] | Maxime Chevalier-Boisvert et al. "Babyai: A platform to study the sample efficiency of grounded language learning." arXiv preprint arXiv:1810.08272, 2018. |
| [63] | Tabish Rashid et al. "QMIX: monotonic value function factorisation for deep multi-agent reinforcement learning." In ICML 2018, volume 80 of PMLR, pages 4292–4301. PMLR, 2018. |
| [64] | Chao Yu et al. "The surprising effectiveness of PPO in cooperative multi-agent games." In NeurIPS 35, NeurIPS 2022, New Orleans, LA, USA, November 28 - December 9, 2022, 2022. |
| [65] | Ionel-Alexandru Hosu and Traian Rebedea. "Playing atari games with deep reinforcement learning and human checkpoint replay." CoRR, abs/1607.05077, 2016. |
| [66] | John Schulman et al. "Proximal policy optimization algorithms." CoRR, abs/1707.06347, 2017. |
| [67] | Zhiwei Xu et al. "Mingling foresight with imagination: Model-based cooperative multi-agent reinforcement learning." In NeurIPS, volume 35, pages 11327–11340, 2022. |
| [68] | Zijie Zhao et al. "Empowering multi-robot cooperation via sequential world models." In ICLR, 2026. |
| [69] | Aviral Kumar et al. "Conservative q-learning for offline reinforcement learning." In NeurIPS 33, NeurIPS 2020, December 6-12, 2020, virtual, 2020. |
| [70] | Ilya Kostrikov, Ashvin Nair, and Sergey Levine. "Offline reinforcement learning with implicit q-learning." In ICLR 2022, Virtual Event, April 25-29, 2022. OpenReview.net, 2022. |
| [71] | Aviral Kumar et al. "Stabilizing off-policy q-learning via bootstrapping error reduction." In NeurIPS 32, NeurIPS 2019, December 8-14, 2019, Vancouver, BC, Canada, pages 11761–11771, 2019. |
