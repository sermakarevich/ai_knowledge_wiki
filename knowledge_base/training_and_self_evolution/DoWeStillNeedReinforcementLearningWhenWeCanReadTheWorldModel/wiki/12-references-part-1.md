[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References Part 1: Early World-Model / RL Citations ([9]–[39])
**In one sentence:** This page lists references [9]–[39] of the paper, covering model-based value estimation, value prediction, planning with learned models, LLM/code/reasoning surveys, dynamic programming, and latent-dynamics / model-based control and LLM-planner works.
## Key points
- Reference [9] cites Feinberg, Wan, Stoica, Jordan, Gonzalez, and Levine on model-based value estimation for efficient model-free RL (arXiv:1803.00101, 2018).
- References [10]–[11] cite value prediction networks (Oh, Singh, Lee, NeurIPS 2017) and mastering Atari, Go, chess and shogi by planning with a learned model (Schrittwieser et al., Nature 588(7839):604–609, 2020).
- References [12]–[16] cite surveys on LLMs (Minaee et al., arXiv:2402.06196, 2024), LLMs for code generation (Jiang et al., ACM TOSEM 35(2):1–72, 2026), and reasoning in LLMs (Huang and Chang, ACL Findings 2023), plus Codex (OpenAI, May 2025) and Claude 3.7 Sonnet / Claude Code (Anthropic, February 2025).
- References [17]–[20] cite dynamic programming (Brandt et al., J. Oper. Res. Soc. 44:526–527, 2018), Puterman's MDP book review (Feinberg, SIAM Rev. 38(4):689, 1996), integrated learning/planning architectures (Sutton, ML Workshop 1990), and self-play mastering chess, shogi and Go (Silver et al., Science 362:1140–1144, 2018).
- References [21]–[26] cite PILCO policy search (Deisenroth and Rasmussen, ICML 2011), probabilistic dynamics models (Chua et al., NeurIPS 2018 pp. 4759–4770), latent dynamics from pixels (Hafner et al., ICML 2019 vol. 97 pp. 2555–2565), TD learning for MPC and TD-MPC2 (Hansen et al., ICML 2022 pp. 8387–8406; ICLR 2024), and recurrent world models (Ha and Schmidhuber, NeurIPS 2018 pp. 2455–2467).
- References [27]–[30] cite model-based RL for Atari (Kaiser et al., ICLR 2020), Dream to Control / latent imagination (Hafner et al., ICLR 2020), mastering Atari with discrete world models (Hafner et al., ICLR 2021), and mastering diverse control tasks through world models (Hafner et al., Nat. 640(8059):647–653, 2025).
- References [31]–[36] cite model-based policy optimization (Janner et al., NeurIPS 2019 pp. 12498–12509), offline model-based RL works MOReL, MOPO and COMBO (NeurIPS 2020/2021), a repeated MuZero/Atari planning citation (Schrittwieser et al., Nat. 588(7839):604–609, 2020), and limited-data Atari mastery (Ye et al., NeurIPS 2021 pp. 25476–25488).
- References [37]–[39] cite WorldCoder LLM-agent world models by writing code (Tang et al., NeurIPS 2024), language models as zero-shot planners (Huang et al., ICML 2022 vol. 162 pp. 9118–9147), and grounding language in robotic affordances (Ichter et al., CoRL 2022 vol. 205 pp. 287–318).
---
## Model-based value estimation and planning ([9]–[11])
**Covers:** references [9]–[11], p. 22

| Ref | Citation as printed in chunk |
|---|---|
| [9] | Vladimir Feinberg, Alvin Wan, Ion Stoica, Michael I Jordan, Joseph E Gonzalez, and Sergey Levine. Model-based value estimation for efficient model-free reinforcement learning. arXiv preprint arXiv:1803.00101, 2018. |
| [10] | Junhyuk Oh, Satinder Singh, and Honglak Lee. Value prediction network. Advances in neural information processing systems, 30, 2017. |
| [11] | Julian Schrittwieser, Ioannis Antonoglou, Thomas Hubert, Karen Simonyan, Laurent Sifre, Simon Schmitt, Arthur Guez, Edward Lockhart, Demis Hassabis, Thore Graepel, et al. Mastering atari, go, chess and shogi by planning with a learned model. Nature, 588(7839):604–609, 2020. |

## LLM, code, reasoning surveys and assistants ([12]–[16])
**Covers:** references [12]–[16], p. 22

| Ref | Citation as printed in chunk |
|---|---|
| [12] | Shervin Minaee, Tomas Mikolov, Narjes Nikzad, Meysam Chenaghlu, Richard Socher, Xavier Amatriain, and Jianfeng Gao. Large language models: A survey. arXiv preprint arXiv:2402.06196, 2024. |
| [13] | Juyong Jiang, Fan Wang, Jiasi Shen, Sungju Kim, and Sunghun Kim. A survey on large language models for code generation. ACM Transactions on Software Engineering and Methodology, 35(2):1–72, 2026. |
| [14] | Jie Huang and Kevin Chen-Chuan Chang. Towards reasoning in large language models: A survey. In Findings of the association for computational linguistics: ACL 2023, pages 1049–1065, 2023. |
| [15] | OpenAI. Introducing codex. https://openai.com/index/introducing-codex/, May 2025. |
| [16] | Anthropic. Claude 3.7 sonnet and claude code. https://www.anthropic.com/news/claude-3-7-sonnet, February 2025. |

## Dynamic programming and classic RL ([17]–[20])
**Covers:** references [17]–[20], p. 22

| Ref | Citation as printed in chunk |
|---|---|
| [17] | Andrzej Marek Brandt, Wojciech Dzieniszewski, Stefan Jendo, Wojciech Marks, Stefan Owczarek, and Zbigniew Wasiutyński. Dynamic programming. Journal of the Operational Research Society, 44:526–527, 2018. |
| [18] | A. Feinberg. Markov decision processes: Discrete stochastic dynamic programming (martin l. puterman). SIAM Rev., 38(4):689, 1996. |
| [19] | Richard S. Sutton. Integrated architectures for learning, planning, and reacting based on approximating dynamic programming. In ML Workshop, 1990. |
| [20] | David Silver, Thomas Hubert, Julian Schrittwieser, Ioannis Antonoglou, Matthew Lai, Arthur Guez, Marc Lanctot, L. Sifre, Dharshan Kumaran, Thore Graepel, Timothy P. Lillicrap, Karén Simonyan, and Demis Hassabis. A general reinforcement learning algorithm that masters chess, shogi, and go through self-play. Science, 362:1140–1144, 2018. |

## Probabilistic, latent, and scalable world models ([21]–[27])
**Covers:** references [21]–[27], pp. 22–23

| Ref | Citation as printed in chunk |
|---|---|
| [21] | Marc Peter Deisenroth and Carl Edward Rasmussen. Pilco: A model-based and data-efficient approach to policy search. In International Conference on Machine Learning, 2011. |
| [22] | Kurtland Chua, Roberto Calandra, Rowan McAllister, and Sergey Levine. Deep reinforcement learning in a handful of trials using probabilistic dynamics models. In NeurIPS 31 (NeurIPS 2018, Montréal, Dec 3–8, 2018), pages 4759–4770, 2018. |
| [23] | Danijar Hafner, Timothy P. Lillicrap, Ian Fischer, Ruben Villegas, David Ha, Honglak Lee, and James Davidson. Learning latent dynamics for planning from pixels. In ICML 2019 (Long Beach, June 9–15, 2019), PMLR vol. 97, pages 2555–2565, 2019. |
| [24] | Nicklas Hansen, Hao Su, and Xiaolong Wang. Temporal difference learning for model predictive control. In ICML 2022 (Baltimore, July 17–23, 2022), PMLR vol. 162, pages 8387–8406, 2022. |
| [25] | Nicklas Hansen, Hao Su, and Xiaolong Wang. TD-MPC2: scalable, robust world models for continuous control. In ICLR 2024 (Vienna, May 7–11, 2024), 2024. |
| [26] | David Ha and Jürgen Schmidhuber. Recurrent world models facilitate policy evolution. In NeurIPS 31 (NeurIPS 2018, Montréal, Dec 3–8, 2018), pages 2455–2467, 2018. |
| [27] | Lukasz Kaiser, Mohammad Babaeizadeh, Piotr Milos, Blazej Osinski, Roy H. Campbell, Konrad Czechowski, Dumitru Erhan, Chelsea Finn, Piotr Kozakowski, Sergey Levine, Afroz Mohiuddin, Ryan Sepassi, George Tucker, and Henryk Michalewski. Model based reinforcement learning for atari. In ICLR 2020 (Addis Ababa, April 26–30, 2020), 2020. |

## Dreamer line and diverse control ([28]–[30])
**Covers:** references [28]–[30], p. 23

| Ref | Citation as printed in chunk |
|---|---|
| [28] | Danijar Hafner, Timothy P. Lillicrap, Jimmy Ba, and Mohammad Norouzi. Dream to control: Learning behaviors by latent imagination. In ICLR 2020 (Addis Ababa, April 26–30, 2020), 2020. |
| [29] | Danijar Hafner, Timothy P. Lillicrap, Mohammad Norouzi, and Jimmy Ba. Mastering atari with discrete world models. In ICLR 2021 (Virtual Event, Austria, May 3–7, 2021), 2021. |
| [30] | Danijar Hafner, Jurgis Pasukonis, Jimmy Ba, and Timothy P. Lillicrap. Mastering diverse control tasks through world models. Nat., 640(8059):647–653, 2025. |

## Model-based and offline policy optimization ([31]–[36])
**Covers:** references [31]–[36], p. 23

| Ref | Citation as printed in chunk |
|---|---|
| [31] | Michael Janner, Justin Fu, Marvin Zhang, and Sergey Levine. When to trust your model: Model-based policy optimization. In NeurIPS 32 (NeurIPS 2019, Vancouver, Dec 8–14, 2019), pages 12498–12509, 2019. |
| [32] | Rahul Kidambi, Aravind Rajeswaran, Praneeth Netrapalli, and Thorsten Joachims. Morel: Model-based offline reinforcement learning. In NeurIPS 33 (NeurIPS 2020, virtual, Dec 6–12, 2020), 2020. |
| [33] | Tianhe Yu, Garrett Thomas, Lantao Yu, Stefano Ermon, James Y. Zou, Sergey Levine, Chelsea Finn, and Tengyu Ma. MOPO: model-based offline policy optimization. In NeurIPS 33 (NeurIPS 2020, virtual, Dec 6–12, 2020), 2020. |
| [34] | Tianhe Yu, Aviral Kumar, Rafael Rafailov, Aravind Rajeswaran, Sergey Levine, and Chelsea Finn. COMBO: conservative offline model-based policy optimization. In NeurIPS 34 (NeurIPS 2021, virtual, Dec 6–14, 2021), pages 28954–28967, 2021. |
| [35] | Julian Schrittwieser et al. Mastering atari, go, chess and shogi by planning with a learned model. Nat., 588(7839):604–609, 2020. |
| [36] | Weirui Ye, Shaohuai Liu, Thanard Kurutach, Pieter Abbeel, and Yang Gao. Mastering atari games with limited data. In NeurIPS 34 (NeurIPS 2021, virtual, Dec 6–14, 2021), pages 25476–25488, 2021. |

## Code-writing world models and language planners ([37]–[39])
**Covers:** references [37]–[39], p. 23

| Ref | Citation as printed in chunk |
|---|---|
| [37] | Hao Tang, Darren Key, and Kevin Ellis. Worldcoder, a model-based LLM agent: Building world models by writing code and interacting with the environment. In NeurIPS 37 (NeurIPS 2024, Vancouver, Dec 10–15, 2024), 2024. |
| [38] | Wenlong Huang, Pieter Abbeel, Deepak Pathak, and Igor Mordatch. Language models as zero-shot planners: Extracting actionable knowledge for embodied agents. In ICML 2022 (Baltimore, July 17–23, 2022), PMLR vol. 162, pages 9118–9147, 2022. |
| [39] | Brian Ichter et al. Do as I can, not as I say: Grounding language in robotic affordances. In CoRL 2022 (Auckland, Dec 14–18, 2022), PMLR vol. 205, pages 287–318, 2022. |

**Covers:** chunk 12-9-vladimir-feinberg-alvin-wan-ion.md, references [9]–[39], paper pp. 22–23
