# Crucially, this collaboration need not increase

Crucially, this collaboration need not increase the cost of every subsequent agent execution. In
our heterogeneous BFCL setting, Claude Opus supports failure attribution and controller proposal for
Granite 4.1-8B. Once the controllers are learned and installed, the optimization model is no longer
required during ordinary inference: the runtime evaluates their conditions and dispatches interventions around the fixed Granite host. Depending on the application’s execution volume, cost structure,

AnchorOpt: Structured Runtime Optimization 11

and stability of its failure distribution, this separation may make frontier-model-assisted optimization
attractive even when deploying the frontier model for every agent interaction would be impractical.

5 Discussion and Conclusion

AnchorOpt offers a structured approach to agent harness optimization by treating consequential
runtime decisions as the units of optimization and deployment. Boundary-conditioned feasibility,
alternating signal–policy search, and residual-driven sequential portfolio construction decompose
runtime-control optimization into smaller, executable decision problems evaluated by downstream
task performance.

Across agent benchmarks, learned controllers improve task success on several hosts and, in
a repeated-execution study, reliability. At common token budgets, AnchorOpt achieves higher
TRAIN+DEV success in five of six comparisons; frozen composition with GEPA shows further test gains
on two hosts, though neither result establishes uniform superiority. A focused constraint-mitigation
ablation illustrates the need to weigh intervention costs alongside local benefits. Human-guided and
autonomous discovery identify partly distinct failure mechanisms.

AnchorOpt optimizes runtime control within an existing harness rather than redesigning its underlying architecture, such as memory systems, agent orchestration, or the agent loop itself. The structured controller space also limits expressiveness, and sequential optimization may miss beneficial
joint modifications. Empirical acceptance does not guarantee safety or generalization; adaptive selection requires an untouched final evaluation. Some cross-method BFCL results use different native
configurations, and autonomous discovery remains constrained by the adapter’s available signals and
actions.

An important practical consequence is the separation of optimization from deployment: a stronger
model can assist controller discovery offline, while the accepted portfolio runs around a fixed host
without that model at inference time. Beyond initial deployment, agents must evolve as host models,
workflows, and task distributions change. Each controller exposes an interpretable activation condition, intervention boundary, and action, making individual behavioral corrections amenable to inspection, revalidation, or retirement. Our cross-host results demonstrate reuse without relearning in some
settings, while showing that a compatible interface alone does not ensure benefit. Systematic portfolio
maintenance under model and environment drift remains future work.

References

Lakshya A. Agrawal, Shangyin Tan, Dilara Soylu, Noah Ziems, Rishi Khare, Krista Opsahl-Ong, Arnav

Singhvi, Herumb Shandilya, Michael J. Ryan, Meng Jiang, Christopher Potts, Koushik Sen, Alexandros G. Dimakis, Ion Stoica, Dan Klein, Matei Zaharia, and Omar Khattab. GEPA: Reflective prompt
evolution can outperform reinforcement learning. _arXiv preprint arXiv:2507.19457_, 2025.

Anthropic. Introducing claude opus 5. Anthropic, July 2026. URL `[https://www.anthropic.com/](https://www.anthropic.com/news/claude-opus-5)`

`[news/claude-opus-5](https://www.anthropic.com/news/claude-opus-5)` .

Mert Cemri, Melissa Z. Pan, Shuyi Yang, Lakshya A. Agrawal, Bhavya Chopra, Rishabh Tiwari, Kurt

Keutzer, Aditya Parameswaran, Dan Klein, Kannan Ramchandran, Matei Zaharia, Joseph E. Gonzalez, and Ion Stoica. Why do multi-agent LLM systems fail? _arXiv preprint arXiv:2503.13657_, 2025.

Aili Chen, Aonian Li, Baichuan Zhou, Bangwei Gong, Binyang Jiang, Boji Dan, Changhao Zhang,

Changqing Yu, Chao Wang, Cheng Ma, et al. The minimax-m2 series: Mini activations unleashing
max real-world intelligence. _arXiv preprint arXiv:2605.26494_, 2026.

Jizhou Chen and Samuel Lee Cong. Agentguard: Repurposing agentic orchestrator for safety evaluation

of tool orchestration. _arXiv preprint arXiv:2502.09809_, 2025.

AnchorOpt: Structured Runtime Optimization 12

Darshan Deshpande, Varun Gangal, Hersh Mehta, Jitin Krishnan, Anand Kannappan, and Rebecca

Qian. TRAIL: Trace reasoning and agentic issue localization. _arXiv preprint arXiv:2505.08638_, 2025.

Jakob Foerster, Gregory Farquhar, Triantafyllos Afouras, Nantas Nardelli, and Shimon Whiteson.

Counterfactual multi-agent policy gradients. In _AAAI Conference on Artificial Intelligence_, 2018.

Gemma. Gemma 4 technical report, 2026. URL `[https://arxiv.org/abs/2607.02770](https://arxiv.org/abs/2607.02770)` .

Anna Harutyunyan, Will Dabney, Thomas Mesnard, Nicolas Heess, Mohammad G. Azar, Bilal Piot,

Hado van Hasselt, Greg Wayne, Satinder Singh, Doina Precup, and Remi Munos. Hindsight credit
assignment. In _Advances in Neural Information Processing Systems (NeurIPS)_, 2019.

Shengran Hu, Cong Lu, and Jeff Clune. Automated design of agentic systems. In _International Conference_

_on Learning Representations_, volume 2025, pp. 21344–21377, 2025.

IBM Research. Introducing the IBM Granite 4.1 family of models. IBM Research, April 2026a. URL

`[https://research.ibm.com/blog/granite-4-1-ai-foundation-models](https://research.ibm.com/blog/granite-4-1-ai-foundation-models)` .

IBM Research. Granite 4.2 language models. `[https://huggingface.co/blog/ibm-granite/](https://huggingface.co/blog/ibm-granite/granite-4-2)`
`[granite-4-2](https://huggingface.co/blog/ibm-granite/granite-4-2)`, 2026b.

Seth Karten, Alex L. Zhang, Kevin Thomas, Sebastian Müller, Elie Bakouch, Daniel Auras, Mika Sen
ghaas, Fares Obeid, Konstantin Dunas, Johannes Hagemann, and Sami Jaghouar. Prime agent: A
self-improving RLM harness. _arXiv preprint arXiv:2608.23552_, 2026.

Omar Khattab, Arnav Singhvi, Paridhi Maheshwari, Zhiyuan Zhang, Keshav Santhanam, Sri Vard
hamanan, Saiful Haq, Ashutosh Sharma, Thomas T. Joshi, Hanna Moazam, Heather Miller, Matei Zaharia, and Christopher Potts. DSPy: Compiling declarative language model calls into self-improving
pipelines. In _International Conference on Learning Representations (ICLR)_, 2024.

Yoonho Lee, Roshen Nair, Qizheng Zhang, Kangwook Lee, Omar Khattab, and Chelsea Finn. Metaharness: End-to-end optimization of model harnesses. _arXiv preprint arXiv:2603.28052_, 2026.

Jiahang Lin, Shichun Liu, Chengjun Pan, Lizhi Lin, Shihan Dou, Xuanjing Huang, Hang Yan, Zhenhua

Han, Tao Gui, and Yu-Gang Jiang. Agentic harness engineering: Observability-driven automatic
evolution of coding-agent harnesses. _arXiv preprint arXiv:2604.25850_, 2026.

Xufang Luo, Yuge Zhang, Zhiyuan He, Zilong Wang, Siyun Zhao, Dongsheng Li, Luna K Qiu, and

Yuqing Yang. Agent lightning: Train any ai agents with reinforcement learning. _arXiv_ _preprint_
_arXiv:2508.03680_, 2025.

Thomas Mesnard, Théophane Weber, Fabio Viola, Shantanu Thakoor, Alaa Saade, Anna Harutyunyan,

Will Dabney, Tom Stepleton, Nicolas Heess, Arthur Guez, Éric Moulines, Marcus Hutter, Lars Buesing,
and Rémi Munos. Counterfactual credit assignment in model-free reinforcement learning. In _Inter-_
_national Conference on Machine Learning (ICML)_, 2021.

Wenbo Pan, Shujie Liu, Chin-Yew Lin, Jingying Zeng, Xianfeng Tang, Xiangyang Zhou, Yan Lu, and

Xiaohua Jia. Evolving agents in the dark: Retrospective harness optimization via self-preference.
_arXiv preprint arXiv:2606.05922_, 2026.

Theodore Papamarkou, Pierre Alquier, Matthias Bauer, Wray Buntine, Andrew Davison,
Gintare Karolina Dziugaite, Maurizio Filippone, Andrew YK Foong, Vincent Fortuin, Dimitris
Fouskakis, et al. Position: agentic ai orchestration should be bayes-consistent. _arXiv_ _preprint_
_arXiv:2605.00742_, 2026.

Sungho Park, Wonjoong Kim, Rongyuan Tan, Jue Zhang, Wook-Shin Han, Pengfei Gao, Chanyoung

Park, Yongqiang Yao, Rao Fu, Elsie Nallipogu, et al. Autosaddler: Automatic harness optimization
with durable updates from agent execution traces. _arXiv preprint arXiv:2608.23041_, 2026.

AnchorOpt: Structured Runtime Optimization 13

Shishir G. Patil, Huanzhi Mao, Fanjia Yan, Charlie Cheng-Jie Ji, Vishnu Suresh, Ion Stoica, and Joseph E.

Gonzalez. The berkeley function calling leaderboard (BFCL): From tool use to agentic evaluation of
large language models. In _Proceedings of the 42nd International Conference on Machine Learning_, volume
267 of _Proceedings of Machine Learning Research_, pp. 48371–48392. PMLR, 2025.

Qwen Team. Qwen3.6-35B-A3B: Agentic coding power, now open to all, April 2026. URL `[https://](https://qwen.ai/blog?id=qwen3.6-35b-a3b)`

`[qwen.ai/blog?id=qwen3.6-35b-a3b](https://qwen.ai/blog?id=qwen3.6-35b-a3b)` .

Yangjun Ruan, Honghua Dong, Andrew Wang, Silviu Pitis, Yongchao Zhou, Jimmy Ba, Yann Dubois,

Chris J. Maddison, and Tatsunori Hashimoto. Identifying the risks of LM agents with an LM-emulated
sandbox. In _International Conference on Learning Representations (ICLR)_, 2024.

Yu Shang, Yu Li, Keyu Zhao, Likai Ma, Jiahe Liu, Fengli Xu, and Yong Li. Agentsquare: Automatic llm

agent search in modular design space. In _International Conference on Learning Representations_, volume
2025, pp. 3841–3865, 2025.

Noah Shinn, Federico Cassano, Ashwin Gopinath, Karthik Narasimhan, and Shunyu Yao. Reflexion:

Language agents with verbal reinforcement learning. In _Advances in Neural Information Processing Sys-_
_tems (NeurIPS)_, 2023.

Wei Sun. Decision-centric design for LLM systems. _arXiv preprint arXiv:2604.00414_, 2026.

Harsh Trivedi, Tushar Khot, Mareike Hartmann, Ruskin Manku, Vinty Dong, Edward Li, Shashank

Gupta, Ashish Sabharwal, and Niranjan Balasubramanian. Appworld: A controllable world of apps
and people for benchmarking interactive coding agents. In _Proceedings of the 62nd Annual Meeting of_
_the Association for Computational Linguistics (Volume 1: Long Papers)_, pp. 16022–16076, 2024.

Asterios Tsiourvas, Wei Sun, and Georgia Perakis. Causal LLM routing: End-to-end regret minimiza
tion from observational data. In _Advances in Neural Information Processing Systems (NeurIPS)_, 2025.

Haoyu Wang, Christopher M. Poskitt, and Jun Sun. AgentSpec: Customizable runtime enforcement for

safe and reliable LLM agents. _arXiv preprint arXiv:2503.18666_, 2025.

Shunyu Yao, Noah Shinn, Pedram Razavi, and Karthik Narasimhan. 𝜏-bench: A benchmark for tool
agent-user interaction in real-world domains. _arXiv preprint arXiv:2406.12045_, 2024.

Haoran Ye, Xuning He, Vincent Arak, Haonan Dong, and Guojie Song. Meta context engineering via

agentic skill evolution. _arXiv preprint arXiv:2601.21557_, 2026a.

Junjie Ye, Guoqiang Zhang, Wenjie Fu, Tao Gui, Qi Zhang, and Xuanjing Huang. Cctu: A benchmark

for tool use under complex constraints. _arXiv preprint arXiv:2603.15309_, 2026b.

Siyu Yuan, Kaitao Song, Jiangjie Chen, Xu Tan, Dongsheng Li, and Deqing Yang. Evoagent: Towards

automatic multi-agent generation via evolutionary algorithms. In _Proceedings of the 2025 Conference_
_of_ _the_ _Nations_ _of_ _the_ _Americas_ _Chapter_ _of_ _the_ _Association_ _for_ _Computational_ _Linguistics:_ _Human_ _Language_
_Technologies (Volume 1: Long Papers)_, pp. 6192–6217, 2025.

Mert Yuksekgonul, Federico Bianchi, Joseph Boen, Sheng Liu, Zhi Huang, Carlos Guestrin, and James

Zou. TextGrad: Automatic “differentiation” via text. _arXiv preprint arXiv:2406.07496_, 2024.

Hangfan Zhang, Shao Zhang, Kangcong Li, Chen Zhang, Yang Chen, Yiqun Zhang, Lei Bai, and Shuyue

Hu. Self-harness: Harnesses that improve themselves. _arXiv preprint arXiv:2606.09498_, 2026.

Jiayi Zhang, Jinyu Xiang, Zhaoyang Yu, Fengwei Teng, Xiong-Hui Chen, Jiaqi Chen, Mingchen Zhuge,
