[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References
**In one sentence:** This chunk lists 31 cited sources — coding-agent CLIs and harnesses, the bitter-lesson and ReAct foundations, terminal/computer-use benchmarks, and 2026 harness-effects studies — with versions, commits, access dates, venues, and arXiv IDs.
## Key points
- The chunk contains 31 numbered references, [1] through [31], spanning pages 14–16 of the paper.
- Four coding-agent CLIs/harnesses are cited with pinned versions: Codex CLI commit 8a17396 (2026-11-02), Gemini CLI commit 6814e00 (2026-10-30), OpenCode version 1.19.x, and DeepSeek Harness release dsh 0.2.3-alpha.2 commit 4b399c3 (2026-11-22).
- Two foundational sources are cited: Sutton (2019) "The bitter lesson" and Yao et al. (2023) "ReAct: Synergizing reasoning and acting in language models" in ICLR 2023.
- Seven benchmark/environment sources are cited: Terminal-Bench (arXiv:2601.11868), Terminal-Bench-Science with DOI 10.5281/zenodo.22110253, Agents' Last Exam (arXiv:2606.05405), OSWorld (NeurIPS 2024), AutomationBench (arXiv:2604.18934), OpenHands (ICLR 2025), and Agent S (ICLR 2025).
- Fourteen 2026 arXiv studies on harness effects, verification, skills, and model–harness interaction are cited, from arXiv:2603.28052 through arXiv:2611.03219, including mini-SWE-agent and SWE-agent (NeurIPS 2024).
- Access dates stated are 2026-11-02 for [1]–[5], 2026-11-08 for [7], and 2026-11-27 for [8]; [9] is listed as Version 2.x without an access date in the chunk text.
---
## Cited CLIs, harnesses, and agent-computer interfaces ([1]–[4], [7]–[10])
**Covers:** References [1]–[4], [7]–[10]

| # | Citation as given in chunk |
|---|---|
| [1] | OpenAI. Codex CLI: Lightweight coding agent that runs in your terminal. `https://github.com/openai/codex`, 2026. Commit 8a17396 (2026-11-02). Accessed: 2026-11-02. |
| [2] | Anthropic. Tools reference - Claude Code documentation. `https://code.claude.com/docs/en/tools-reference`, 2026. Accessed: 2026-11-02. |
| [3] | Google. Gemini CLI: An open-source AI agent that brings the power of Gemini directly into your terminal. `https://github.com/google-gemini/gemini-cli`, 2026. Commit 6814e00 (2026-10-30). Accessed: 2026-11-02. |
| [4] | Mario Zechner. What I learned building an opinionated and minimal coding agent. `https://mariozechner.at/posts/2025-11-30-pi-coding-agent/`, 2025. Blog post. Accessed: 2026-11-02. |
| [7] | Anomaly. OpenCode: The open source AI coding agent. `https://github.com/anomalyco/opencode`, 2026. Version 1.19.x. Accessed: 2026-11-08. |
| [8] | DeepSeek-AI. DeepSeek Harness: Everything is a plugin. `https://github.com/deepseek-ai/deepseek-harness`, 2026. Release dsh 0.2.3-alpha.2, commit 4b399c3 (2026-11-22). Accessed: 2026-11-27. |
| [9] | Kilian Lieret, John Yang, and SWE-agent contributors. mini-SWE-agent. `https://github.com/SWE-agent/mini-swe-agent`, 2026. Version 2.x. |
| [10] | John Yang, Carlos E. Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik Narasimhan, and Ofir Press. SWE-agent: Agent-computer interfaces enable automated software engineering. In *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. |

## Foundational framing sources ([5]–[6])
**Covers:** References [5]–[6]

| # | Citation as given in chunk |
|---|---|
| [5] | Richard S. Sutton. The bitter lesson. `http://www.incompleteideas.net/IncIdeas/BitterLesson.html`, 2019. Accessed: 2026-11-02. |
| [6] | Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, and Yuan Cao. ReAct: Synergizing reasoning and acting in language models. In *International Conference on Learning Representations (ICLR)*, 2023. |

## Benchmarks and agent environments ([15]–[21])
**Covers:** References [15]–[21]

| # | Citation as given in chunk |
|---|---|
| [15] | Mike A. Merrill, Alexander G. Shaw, Nicholas Carlini, Boxuan Li, et al. Terminal-Bench: Benchmarking agents on hard, realistic tasks in command line interfaces. *arXiv preprint arXiv:2601.11868*, 2026. |
| [16] | Terminal-Bench-Science Team. Terminal-Bench-Science: Evaluating AI agents on research workflows across scientific domains. `https://github.com/harbor-framework/terminal-bench-science`, 2026. DOI: 10.5281/zenodo.22110253. |
| [17] | Yiyou Sun, Xinyang Han, Weichen Zhang, Yuanbo Pang, Tianyu Wang, Yuhan Cao, Yixiao Huang, Dawn Song, et al. Agents' Last Exam. *arXiv preprint arXiv:2606.05405*, 2026. |
| [18] | Tianbao Xie, Danyang Zhang, Jixuan Chen, Xiaochuan Li, Siheng Zhao, Ruisheng Cao, Toh Jing Hua, Zhoujun Cheng, Dongchan Shin, Fangyu Lei, Yitao Liu, Yiheng Xu, Shuyan Zhou, Silvio Savarese, Caiming Xiong, Victor Zhong, and Tao Yu. OSWorld: Benchmarking multimodal agents for open-ended tasks in real computer environments. In *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. |
| [19] | Daniel Shepard and Robin Salimans. AutomationBench. *arXiv preprint arXiv:2604.18934*, 2026. |
| [20] | Xingyao Wang, Boxuan Li, Yufan Song, Frank F. Xu, Xiangru Tang, Mingchen Zhuge, Jiayi Pan, Yueqi Song, Bowen Li, Jaskirat Singh, Hoang H. Tran, Fuqiang Li, Ren Ma, Mingzhang Zheng, Bill Qian, Yanjun Shao, Niklas Muennighoff, Yizhe Zhang, Binyuan Hui, Junyang Lin, Robert Brennan, Hao Peng, Heng Ji, and Graham Neubig. OpenHands: An open platform for AI software developers as generalist agents. In *International Conference on Learning Representations (ICLR)*, 2025. |
| [21] | Saaket Agashe, Jiuzhou Han, Shuyu Gan, Jiachen Yang, Ang Li, and Xin Eric Wang. Agent S: An open agentic framework that uses computers like a human. In *International Conference on Learning Representations (ICLR)*, 2025. |

## Harness-effects and related 2026 studies ([11]–[14], [22]–[31])
**Covers:** References [11]–[14], [22]–[31]

| # | Citation as given in chunk |
|---|---|
| [11] | Felipe de Sant'Anna Paixão, Dhyego Tavares, Eduardo Almeida, and Iftekhar Ahmed. Hidden in plain sight: An empirical study about the instruction stacks of coding agents. *arXiv preprint arXiv:2610.37332*, 2026. |
| [12] | Vivek Trivedy. Improving deep agents with harness engineering. `https://blog.langchain.com/improving-deep-agents-with-harness-engineering/`, 2026. LangChain Blog, Feb 17, 2026. |
| [13] | Yoonho Lee, Roshen Nair, Qizheng Zhang, Kangwook Lee, Omar Khattab, and Chelsea Finn. Meta-Harness: End-to-end optimization of model harnesses. *arXiv preprint arXiv:2603.28052*, 2026. |
| [14] | Jiahang Lin, Shichun Liu, Chengjun Pan, Lizhi Lin, Shihan Dou, Zhiheng Xi, Xuanjing Huang, Hang Yan, Zhenhua Han, Tao Gui, and Yu-Gang Jiang. Agentic harness engineering: Observability-driven automatic evolution of coding-agent harnesses. *arXiv preprint arXiv:2604.25850*, 2026. |
| [22] | Minki Kang, Ryo Hachiuma, Shaokun Zhang, Subhashree Radhakrishnan, Yonggan Fu, Jindong Jiang, Mingjie Liu, Ehsan Hosseini-Asl, Yi Dong, Yu-Chiang Frank Wang, and Byung-Kwan Lee. Mid-Harness: Scaling actions between model and harness for terminal agents. *arXiv preprint arXiv:2609.39982*, 2026. |
| [23] | Zhengxin Zhang, Erkang Zhu, Yin Lin, Claire Cardie, Bolin Ding, and Jingren Zhou. Rethinking verification in agent harnesses. *arXiv preprint arXiv:2610.34577*, 2026. |
| [24] | Yifan Yang, Ziyang Gong, Weiquan Huang, Qihao Yang, Ziwei Zhou, Zisu Huang, Yan Li, Xuemei Gao, Qi Dai, Bei Liu, Kai Qiu, Yuqing Yang, Dongdong Chen, Xue Yang, and Chong Luo. SkillOpt: Executive strategy for self-evolving agent skills. *arXiv preprint arXiv:2605.23904*, 2026. URL `https://arxiv.org/abs/2605.23904`. |
| [25] | Shangziqi Zhao, Yitong Zhang, and Jia Li. Can coding agents sustain continual evolution without forgetting? *arXiv preprint arXiv:2611.03219*, 2026. |
| [26] | Yunbei Zhang, Janet Wang, Yingqiang Ge, Weijie Xu, Jihun Hamm, and Chandan K. Reddy. Stop comparing LLM agents without disclosing the harness. *arXiv preprint arXiv:2605.23950*, 2026. |
| [27] | Haichuan Hu, Quanjun Zhang, Shengcheng Yu, Zhifei Chen, Tianyu Luo, Chunrong Fang, Zhenyu Chen, and Liang Xiao. Beyond the model: Demystifying harness effects in software engineering agents. *arXiv preprint arXiv:2609.32459*, 2026. |
| [28] | Ishan Patel, Sahil Sen, Elias Lumer, and Vamse Kumar Subbiah. The bitter lesson of tool calling. *arXiv preprint arXiv:2608.06370*, 2026. |
| [29] | Liana Patel, Siddharth Jha, Negar Arabzadeh, Carlos Guestrin, Ion Stoica, and Matei Zaharia. What happens when the model eats the stack? Rethinking the research agenda for data agents to withstand the bitter lesson. *arXiv preprint arXiv:2609.03141*, 2026. |
| [30] | Kirill Brilliantov, Alejandro Hernández-Cano, and Emmanuel Abbé. How much of a harness does a strong agent need for autonomous ML engineering? *arXiv preprint arXiv:2609.40303*, 2026. |
| [31] | Yixuan Li, Yiyun Zhou, Yao Long Teng, Fuchao Yang, Yanchen Deng, Zhiyi Lyu, Xuyu Dong, Feng Chen, and Bo An. Finding the right fit: Model–harness interactions across agent tasks. *arXiv preprint arXiv:2610.00917*, 2026. |

**Covers:** References [1]–[31], pp. 14–16
