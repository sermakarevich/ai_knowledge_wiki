# than only in a comparison with

than only in a comparison with their original versions. This supports the training value of the MaxSail

task-and-trajectory dataset as a whole, while leaving open which individual construction choices

account for the remaining difference.

**Longer training trajectories, not longer evaluation.** Table 6 contrasts training trajectories with

downstream ReAct rollouts. MaxSail training trajectories contain more rounds and tool calls than

the open-source datasets, yet the MaxSail-trained checkpoint uses fewer interaction rounds on both

downstream benchmarks. The combination of higher Avg@8 and fewer rounds is consistent with

learning useful search behavior from extended demonstrations, rather than simply reproducing their

interaction length. Longer training investigations need not translate into a tendency to continue

searching for longer at evaluation time. Total tool-call counts remain mixed across baselines, so the

efficiency finding concerns fewer sequential rounds, not uniformly fewer calls or a directly measured

22

reduction in redundant tool use. Together, the two tables support the aim of our task construction

and trajectory verification: improving downstream search capability without merely lengthening the

student’s searches.

**5.** **Related Work**

Agentic search systems increasingly combine mid-training, supervised fine-tuning, and reinforcement

learning. AgentFounder develops reusable agent behavior through mid-training, while Tongyi Deep
Research and QUEST integrate search-oriented data synthesis with staged training (Su et al., 2025;

Tongyi DeepResearch Team, 2025; Xie et al., 2026a). REDSearcher and Step-DeepResearch organize

supervision around evidence gathering, planning, and long-horizon interaction (Chu et al., 2026;

StepFun Agent-Team, 2025). MaxSail follows this staged approach, with mid-training progressing

from individual search decisions to grounded multi-turn interaction.

The quality of training tasks and trajectories is another central concern. OpenSeeker-v2 emphasizes

informative trajectories, FORT-Searcher constructs shortcut-resistant tasks, and SearchArt combines

task synthesis with verification (Du et al., 2026a; Deng et al., 2026; Mei et al., 2026). DeepSearch
World further uses process verification and reflection to improve training traces (Geng et al., 2026).

MaxSail combines answer-first knowledge-graph task construction, question auditing, and trajectory

refinement. Our data comparison also refines the open-source baselines while retaining their queries,

separating the value of task construction from the effect of outdated trajectories.

Reinforcement learning connects search behavior to task outcomes. Search-R1 and DeepResearcher

optimize interleaved reasoning and retrieval, including interaction with live search environments (Jin

et al., 2025; Zheng et al., 2025). Search-R1+ studies reward and action penalties, while Search-E1

learns from more efficient sibling trajectories (Xu et al., 2026; Liang et al., 2026). MaxSail similarly

considers both resolution quality and tool-use efficiency, applying its length penalty only to successful

trajectories to preserve exploration on unresolved tasks.

Inference-time systems also affect search performance. AI4AI at Scale uses exact-state replay within

system optimization, Apodex distinguishes standard ReAct execution from higher-compute agent

teams, and MiroThinker-H1 incorporates verification into long-horizon research (XYZ Agentic Team,

2026; Apodex Team, 2026a; MiroMind Team et al., 2026). MaxSail shares a tool and context interface

across training and evaluation; VeriMax adds answer verification and context management at inference

time. We therefore report model-stage improvements separately from inference-time gains, rather

than attributing the entire system improvement to model training.

**6.** **Conclusion**

We presented MaxSail, an agentic search system that brings together data construction, staged model

training, and verification-guided execution. Its goal is to support sustained investigation: gathering

evidence, resolving uncertainty, and arriving at well-supported answers while using tools efficiently.

Reliable search requires more than retrieving relevant pages. An agent must decide what information

is missing, revise its search as evidence accumulates, and recognize when the available support is

sufficient to answer.

MaxSail’s data study suggests that challenging supervision can support stronger downstream search

without inducing longer evaluation trajectories.

This points to a practical goal for data construction: teaching agents to acquire, connect, and use

evidence, rather than simply extending demonstrations. Staged training develops these behaviors,

while the runtime supports them through consistent tool interfaces, context management, and answer

verification. This design treats data, model behavior, and inference-time support as complementary

23

parts of the same system. It also places efficiency alongside answer quality: useful exploration

should resolve uncertainty rather than merely extend the interaction, and verification should guide

further investigation when the evidence remains incomplete. We will continue to improve MaxSail’s

capabilities, reliability, and efficiency, broadening the tasks it can handle and strengthening its

ability to recover from incomplete or conflicting evidence. A key direction is to further develop

our existing multi-agent search framework, improving task delegation, evidence sharing, and cross
agent verification. We will refine coordination and resource allocation so that agents investigate

complementary directions and resolve conflicting findings without duplicating effort. Building on the

current training and execution framework, we aim to develop a more capable research system for

broader and more demanding information-seeking workflows.

**Contributors**

All authors contributed equally to this work.

Mone Marina, Yuepeng Sheng, Yibo Liu, Tian Zhao, Xingye Chen, Xingran Zhao, Yongshun Zhang,

Yizhang Chen, Yuwei Huang, Anxiang Zeng

24

**References**

Apodex Team. Apodex-1.0: A verification-centric agent team for discoverative intelligence. Technical report,

Apodex AI, June 2026a. URL `[https://www.apodex.com/pdf/20260608](https://www.apodex.com/pdf/20260608)` . Technical report, released

June 8, 2026.

Apodex Team. Apodex-1.0-4B-SFT model card, 2026b. URL `[https://huggingface.co/apodex/](https://huggingface.co/apodex/Apodex-1.0-4B-SFT)`
`[Apodex-1.0-4B-SFT](https://huggingface.co/apodex/Apodex-1.0-4B-SFT)` .

Apodex Team. Apodex-1.0-mini model card, 2026c. URL `[https://huggingface.co/apodex/Apodex-1.](https://huggingface.co/apodex/Apodex-1.0-mini)`

`[0-mini](https://huggingface.co/apodex/Apodex-1.0-mini)` .

ATH-MaaS. Marco-DeepResearch-8B model card, 2026. URL `[https://huggingface.co/ATH-MaaS/](https://huggingface.co/ATH-MaaS/Marco-DeepResearch-8B)`
`[Marco-DeepResearch-8B](https://huggingface.co/ATH-MaaS/Marco-DeepResearch-8B)` .

Lei Bai, Zongsheng Cao, Yang Chen, Zhiyao Cui, Shangheng Du, Yue Fan, Shiyang Feng, Zijie Guo, Haonan He,

Liang He, et al. Scaling the horizon, not the parameters: Reaching trillion-parameter performance with a

35b agent, 2026. URL `[https://arxiv.org/abs/2606.30616](https://arxiv.org/abs/2606.30616)` .

Shuang Chen, Kaituo Feng, Hangting Chen, Wenxuan Huang, Dasen Dai, Quanxin Shou, Yunlong Lin, Xiangyu

Yue, Shenghua Gao, and Tianyu Pang. OpenSearch-VL: An open recipe for frontier multimodal search agents,

2026. URL `[https://arxiv.org/abs/2605.05185](https://arxiv.org/abs/2605.05185)` .

Zheng Chu, Xiao Wang, Jack Hong, Huiming Fan, Yuqi Huang, Yue Yang, Guohai Xu, Shengchao Hu, Dongdong

Kuang, et al. REDSearcher: A scalable and cost-efficient framework for long-horizon search agents, 2026.

URL `[https://arxiv.org/abs/2602.14234](https://arxiv.org/abs/2602.14234)` .

Jia Deng, Yimeng Chen, Xiaoqing Xiang, Ziyang Zeng, Shuo Tang, Wayne Xin Zhao, Feng Chang, Chuan Hao,

Yuan Wei, Ran Tao, Bryan Dai, and Ji-Rong Wen. FORT-Searcher: Synthesizing shortcut-resistant search

tasks for training deep search agents, 2026. URL `[https://arxiv.org/abs/2606.12087](https://arxiv.org/abs/2606.12087)` .

Yao Dong, Xinglin Xiao, Liwei Dong, Xinlong Jin, Zhengbo Li, Heng Zhang, Duyun Wang, and Nan Xu.

S1-DeepResearch: Beyond search, toward real-world long-horizon research agents, 2026. URL `[https:](https://arxiv.org/abs/2606.15367)`
`[//arxiv.org/abs/2606.15367](https://arxiv.org/abs/2606.15367)` .

Yuwen Du, Rui Ye, Shuo Tang, Keduan Huang, Xinyu Zhu, Yuzhu Cai, and Siheng Chen. OpenSeeker
v2: Pushing the limits of search agents with informative and high-difficulty trajectories, 2026a. URL

`[https://arxiv.org/abs/2605.04036](https://arxiv.org/abs/2605.04036)` .

Yuwen Du, Rui Ye, Shuo Tang, Xinyu Zhu, Yijun Lu, Yuzhu Cai, and Siheng Chen. OpenSeeker: Democratizing

frontier search agents by fully open-sourcing training data, 2026b. URL `[https://arxiv.org/abs/2603.](https://arxiv.org/abs/2603.15594)`
`[15594](https://arxiv.org/abs/2603.15594)` .

Xinyu Geng, Xuanhua He, Sixiang Chen, Yanjing Xiao, Fan Zhang, Shijue Huang, Haitao Mi, Zhenwen Liang,

Tianqing Fang, and Yi R. Fung. DeepSearch-World: Self-distillation for deep search agents in a verifiable

environment, 2026. URL `[https://arxiv.org/abs/2607.07820](https://arxiv.org/abs/2607.07820)` .

Nikita Gupta, Riju Chatterjee, Lukas Haas, Connie Tao, Andrew Wang, Chang Liu, Hidekazu Oiwa, Elena

Gribovskaya, Jan Ackermann, John Blitzer, Sasha Goldshtein, and Dipanjan Das. DeepSearchQA: Bridging the

comprehensiveness gap for deep research agents. Google technical report, 2025. URL `[https://storage.](https://storage.googleapis.com/deepmind-media/DeepSearchQA/DeepSearchQA_benchmark_paper.pdf)`
`[googleapis.com/deepmind-media/DeepSearchQA/DeepSearchQA_benchmark_paper.pdf](https://storage.googleapis.com/deepmind-media/DeepSearchQA/DeepSearchQA_benchmark_paper.pdf)` .

Guy Hadad, Shadi Iskander, Sofia Tolmach, Oren Kalinsky, Haggai Roitman, and Ran Levy. HotelQuEST:

Balancing quality and efficiency in agentic search. In _Proceedings of the 19th Conference of the European Chapter_
_of the Association for Computational Linguistics (Volume 5:_ _Industry Track)_, pages 209–225. Association for
Computational Linguistics, 2026. doi: 10.18653/v1/2026.eacl-industry.16. URL `[https://aclanthology.](https://aclanthology.org/2026.eacl-industry.16/)`
`[org/2026.eacl-industry.16/](https://aclanthology.org/2026.eacl-industry.16/)` .

Bowen Jin, Hansi Zeng, Zhenrui Yue, Dong Wang, Hamed Zamani, and Jiawei Han. Search-R1: Training LLMs

to reason and leverage search engines with reinforcement learning, 2025. URL `[https://arxiv.org/abs/](https://arxiv.org/abs/2503.09516)`
`[2503.09516](https://arxiv.org/abs/2503.09516)` .

Kimi Team. Kimi K3: Open frontier intelligence, 2026. URL `[https://arxiv.org/abs/2607.24653](https://arxiv.org/abs/2607.24653)` .

25

Zihan Liang, Yufei Ma, Ben Chen, Zhipeng Qian, Xuxin Zhang, Huangyu Dai, and Lingtao Mao. Search-E1:

Self-distillation drives self-evolution in search-augmented reasoning, 2026. URL `[https://arxiv.org/](https://arxiv.org/abs/2605.22511)`
`[abs/2605.22511](https://arxiv.org/abs/2605.22511)` .

Ziyuan Liu, Hengqi Liu, Zichuan Wang, Yang Qin, Jiachen Liang, Xu Chu, Shaowei Chen, Yuantao Gu, and

Mu Chuan. Iris: Climbing to the search frontier, 2026. URL `[https://arxiv.org/abs/2609.04304](https://arxiv.org/abs/2609.04304)` .

Rui Lu, Zhenyu Hou, Zihan Wang, Hanchen Zhang, Xiao Liu, Yujiang Li, Shi Feng, Jie Tang, and Yuxiao

Dong. DeepDive: Advancing deep search agents with knowledge graphs and multi-turn rl, 2025. URL

`[https://arxiv.org/abs/2509.10446](https://arxiv.org/abs/2509.10446)` .

Shuqi Lu, Chaofan Li, Kun Luo, Zhang Zhang, Hui Wang, Hongwang Xiao, Lei Xiong, Jiahao Wang, Sen Wang,
