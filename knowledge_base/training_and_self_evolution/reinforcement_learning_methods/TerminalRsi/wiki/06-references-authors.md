[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References [30]–[56] and Training Configuration and Reproducibility
**In one sentence:** This chunk lists references [30] through [56] and documents the RPR-1/RPR-2 training configuration, rollout and monitoring settings, final Mean@3 benchmark protocol, and critic-initialization reproducibility steps.
## Key points
- RPR-1 uses an actor learning rate of 5 × 10⁻⁷ and a critic rate of 1.5 × 10⁻⁵, while the saved RPR-2 role configuration reduces the actor rate to 1 × 10⁻⁷ and retains the critic rate, with both actor schedules constant within phase.
- Optimization uses Adam with β1 = 0.90, β2 = 0.98, and weight decay 0.10, with the documented RPR-1 configuration specifying ϵ_Adam = 10⁻⁸; role configurations specify value clipping at 4.00, critic-gradient clipping at 100.00, actor-gradient clipping at 1.00, policy clipping parameters 0.30 and 5.00, and KL and entropy coefficients of 0.00.
- Rollouts use global and rollout batch sizes of 256 with 288 oversampling trajectories, one response sampled per task at temperature 1.00 and top-p = 1.00 with unrestricted top-k, and 36 rollout steps per phase with the first four reserved for critic-only updates.
- Training execution uses an 8,192 per-GPU training-token budget, 1,024-token log-probability chunks, RPR-2 microbatch size one with padding to multiples of 2,048 tokens, an 8,192-token limit per generation rather than per cumulative multi-turn trajectory, SGLang static memory fraction 0.75 with 8,192-token chunked prefill, and saved RPR-2 FP32 gradient accumulation, FP32 attention softmax, and zero dropout.
- In-training evaluation runs every ten rollout iterations with checkpoint saving every five iterations in RPR-1 and every two in RPR-2, while RPR-2 monitoring samples three responses per task at temperature 1.00, top-p = 0.95, and top-k = 20, skipping the initial evaluation.
- The final benchmark protocol evaluates each stage checkpoint on each suite in three independent runs and reports their arithmetic mean (Mean@3), using temperature 0.60 with top-p = 0.95, 8,192 output tokens per turn with 96,000 input tokens per call, structured JSON actions with explicit thinking disabled, raw model outputs with linear interaction history, proactive summarization at 32,000 accumulated tokens, a 100,000-turn interaction cap subject to benchmark limits, and strict LHTB completion at terminal score ≥ 1.00 with process reward reported separately.
- Reproducibility starts with a preparatory protocol that trains the critic for one SWR epoch with the actor frozen and retains the resulting φ seed, then RPR starts from the RSR-1 actor and freezes each phase's actor during four initial critic-only updates before joint training; the saved RPR-2 launch requests weights-only transfer without restoring optimizer or random-number-generator states, while available records do not resolve every actor–critic weight pairing or isolate warmup's contribution to value calibration and sample efficiency.
---
## References [30]–[56]
**Covers:** references [30]–[56], pp. 15–17 in chunk

The chunk reproduces only bibliographic entries, with no experimental claims beyond citation details:

| Ref | Verbatim entry in chunk |
|---|---|
| [30] | "Michael Noukhovitch, Shengyi Huang, Sophie Xhonneux, Arian Hosseini, Rishabh Agarwal, and Aaron Courville. Asynchronous RLHF: Faster and more efficient off-policy RL for language models, 2024. URL `https://arxiv.org/abs/2410.18252`." |
| [31] | "Renjie Pi, Grace Lam, Mohammad Shoeybi, Pooya Jannaty, Bryan Catanzaro, and Wei Ping. On data engineering for scaling LLM terminal capabilities, 2026. URL `https://arxiv.org/abs/2602.21193v1`. arXiv:2602.21193v1." |
| [32] | "Daniel Ritter, Owen Oertell, Bradley Guo, Jonathan D. Chang, Kianté Brantley, and Wen Sun. LLMs can learn to reason via off-policy RL, 2026. URL `https://arxiv.org/abs/2602.19362v2`. arXiv:2602.19362v2." |
| [33] | "ROCK & ROLL & IFLOW & DT Joint Team. Let it flow: Agentic crafting on rock and roll, building the ROME model within an open agentic learning ecosystem, 2025. URL `https://arxiv.org/abs/2512.24873v3`. arXiv:2512.24873v3." |
| [34] | "John Schulman, Philipp Moritz, Sergey Levine, Michael Jordan, and Pieter Abbeel. High-dimensional continuous control using generalized advantage estimation, 2015. URL `https://arxiv.org/abs/1506.02438`. arXiv:1506.02438." |
| [35] | "John Schulman, Filip Wolski, Prafulla Dhariwal, Alec Radford, and Oleg Klimov. Proximal policy optimization algorithms, 2017. URL `https://arxiv.org/abs/1707.06347`. arXiv:1707.06347." |
| [36] | "Zhihong Shao, Peiyi Wang, Qihao Zhu, Runxin Xu, Junxiao Song, Xiao Bi, Haowei Zhang, Mingchuan Zhang, Y. K. Li, Y. Wu, and Daya Guo. DeepSeekMath: Pushing the limits of mathematical reasoning in open language models, 2024. URL `https://arxiv.org/abs/2402.03300`." |
| [37] | "Noah Shinn, Federico Cassano, Ashwin Gopinath, Karthik Narasimhan, and Shunyu Yao. Reflexion: Language agents with verbal reinforcement learning. In Advances in Neural Information Processing Systems, 2023." |
| [38] | "Mohammad Shoeybi, Mostofa Patwary, Raul Puri, Patrick LeGresley, Jared Casper, and Bryan Catanzaro. Megatron-LM: Training multi-billion parameter language models using model parallelism, 2019. URL `https://arxiv.org/abs/1909.08053`." |
| [39] | "Avi Singh, John D. Co-Reyes, Rishabh Agarwal, Ankesh Anand, Piyush Patil, Xavier Garcia, Peter J. Liu, James Harrison, Jaehoon Lee, Kelvin Xu, et al. Beyond human data: Scaling self-training for problem-solving with language models, 2023. URL `https://arxiv.org/abs/2312.06585`." |
| [40] | "Zhuoqing Song, Haotian Xu, Xikun Zhang, and Lidong Bing. Bellman policy optimization, 2026. URL `https://arxiv.org/abs/2609.15987v1`. arXiv:2609.15987v1." |
| [41] | "Terminal-Bench Team. Terminal-Bench 2.1. Release announcement, May 2026. URL `https://www.tbench.ai/news/terminal-bench-2-1`." |
| [42] | "Ruhan Wang, Yucheng Shi, Zongxia Li, Zhongzhi Li, Yue Yu, Junyao Yang, Kishan Panaganti, Haitao Mi, Dongruo Zhou, et al. Harness handbook: Making evolving agent harnesses readable, navigable, and editable. arXiv preprint arXiv:2607.13285, 2026." |
| [43] | "Ronald J. Williams. Simple statistical gradient-following algorithms for connectionist reinforcement learning. Machine Learning, 8:229–256, 1992. doi: 10.1007/BF00992696." |
| [44] | "Jie Wu, Zhenru Zhang, Beichen Zhang, Xuwu Wang, Yuhui Su, Mouxiang Chen, Peng Wang, Zhihai Wang, Que Shen, Hao Zhou, An Yang, Fei Huang, Yujiu Yang, and Dayiheng Liu. Terminal-Universe: Turning agent trajectories into scalable terminal environments, 2026. URL `https://arxiv.org/abs/2609.04148v1`. arXiv:2609.04148v1." |
| [45] | "Siwei Wu, Yizhi Li, Yuyang Song, Wei Zhang, Yang Wang, Riza Batista-Navarro, Xian Yang, Mingjie Tang, Bryan Dai, Jian Yang, and Chenghua Lin. Large-scale terminal agentic trajectory generation from dockerized environments, 2026. URL `https://arxiv.org/abs/2602.01244v2`. arXiv:2602.01244v2." |
| [46] | "Junyao Yang, Yucheng Shi, Zhongzhi Li, Ruhan Wang, Zongxia Li, Haitao Mi, and Leowei Liang. T1: Terminal agent reinforcement learning for long-horizon tasks. arXiv preprint arXiv:2609.11042, 2026." |
| [47] | "Junyao Yang, Yucheng Shi, Zhongzhi Li, Zhongzhi Li, Ruhan Wang, Xiangxin Zhou, Kishan Panaganti, Haitao Mi, and Leowei Liang. Stale but stable: Staleness-adaptive trust regions for stabilizing asynchronous reinforcement learning. arXiv preprint arXiv:2607.18722, 2026." |
| [48] | "Qiying Yu, Zheng Zhang, Ruofei Zhu, Yufeng Yuan, Xiaochen Zuo, Yu Yue, Tiantian Fan, Gaohong Liu, Lingjun Liu, Xin Liu, et al. DAPO: An open-source LLM reinforcement learning system at scale, 2025. URL `https://arxiv.org/abs/2503.14476`." |
| [49] | "Yufeng Yuan, Yu Yue, Ruofei Zhu, Tiantian Fan, and Lin Yan. What's behind PPO's collapse in long-CoT? value optimization holds the secret, 2025. URL `https://arxiv.org/abs/2503.01491`." |
| [50] | "Yu Yue, Yufeng Yuan, Qiying Yu, Xiaochen Zuo, Ruofei Zhu, Wenyuan Xu, Jiaze Chen, Chengyi Wang, Tiantian Fan, Zhengyin Du, et al. VAPO: Efficient and reliable reinforcement learning for advanced reasoning tasks, 2025. URL `https://arxiv.org/abs/2504.05118`." |
| [51] | "Eric Zelikman, Yuhuai Wu, Jesse Mu, and Noah D. Goodman. STaR: Bootstrapping reasoning with reasoning, 2022. URL `https://arxiv.org/abs/2203.14465`. arXiv:2203.14465." |
| [52] | "Yifan Zhang, Ge Zhang, Yue Wu, Kangping Xu, and Quanquan Gu. Beyond Bradley-Terry models: A general preference model for language model alignment, 2025. URL `https://arxiv.org/abs/2410.02197v3`. arXiv:2410.02197v3." |
| [53] | "Chujie Zheng, Shixuan Liu, Mingze Li, Xiong-Hui Chen, Bowen Yu, Chang Gao, Kai Dang, Yuqiong Liu, Rui Men, An Yang, Jingren Zhou, and Junyang Lin. Group sequence policy optimization, 2025. URL `https://arxiv.org/abs/2507.18071`." |
| [54] | "Haizhong Zheng, Jiawei Zhao, and Beidi Chen. Prosperity before collapse: How far can off-policy RL reach with stale data on LLMs?, 2025. URL `https://arxiv.org/abs/2510.01161v2`. arXiv:2510.01161v2." |
| [55] | "Lianmin Zheng, Liangsheng Yin, Zhiqiang Xie, Chuyue Sun, Jeff Huang, Cody Hao Yu, Shiyi Cao, Christos Kozyrakis, Ion Stoica, Joseph E. Gonzalez, Clark Barrett, and Ying Sheng. SGLang: Efficient execution of structured language model programs, 2023. URL `https://arxiv.org/abs/2312.07104`." |
| [56] | "Zilin Zhu, Chengxing Xie, Xin Lv, and slime Contributors. slime: An LLM post-training framework for RL scaling. GitHub repository, 2025. URL `https://github.com/THUDM/slime`." |

## Appendix A — Training Configuration and Reproducibility
**Covers:** Appendix A "Training Configuration and Reproducibility"

### Optimization and sampling
**Covers:** Appendix A paragraph "Optimization and sampling"

Verbatim claims from the chunk:

> "We report role-specific learning rates and clipping thresholds in Table 1. RPR-1 uses actor and critic rates of 5 × 10 [−] [7] and 1.5 × 10 [−] [5]; the saved RPR-2 role configuration reduces the actor rate to 1 × 10 [−] [7] and retains the critic rate. Both actor schedules are constant within phase. Adam uses β1 = 0.90, β2 = 0.98, and weight decay 0.10; the documented RPR-1 configuration specifies ϵ Adam = 10 [−] [8]."

> "The role configurations specify value clipping at 4.00, critic-gradient clipping at 100.00, and actor-gradient clipping at 1.00. Policy clipping parameters are 0.30 and 5.00, with KL and entropy coefficients of 0.00."

> "Rollout and global batch sizes are 256, oversampling requests 288 trajectories, and one response is sampled per task at temperature 1.00 and top-p = 1.00, with unrestricted top-k. Each phase configures 36 rollout steps, with the first four reserved for critic-only updates."

> "The saved RPR-2 command enables dynamic balancing, CPU optimizer offload, and precision-aware updates. We distinguish advantage estimation, loss aggregation, and synchronization because implementation choices materially affect policy-gradient behavior [3, 4]."

### Training execution and in-training monitoring
**Covers:** Appendix A paragraph "Training execution and in-training monitoring"

Verbatim claims from the chunk:

> "The per-GPU training-token budget is 8,192, logprobability calculations use chunks of 1,024 tokens, and RPR-2 uses microbatch size one with padding to multiples of 2,048 tokens."

> "The 8,192-token response limit applies to one generation rather than the cumulative multi-turn trajectory. SGLang uses a static memory fraction of 0.75 and a chunked prefill size of 8,192 tokens."

> "The saved RPR-2 configuration uses FP32 gradient accumulation, FP32 attention softmax, and zero dropout. Appendix F describes the 2,400-plus-600 task mixture and its separation from SWR100."

> "In our training we evaluate every ten rollout iterations and checkpoint saving every five iterations in RPR-1 and every two in RPR-2. RPR-2 monitoring samples three responses per task at temperature 1.00, top-p = 0.95, and top-k = 20, and skips the initial evaluation."

### Final benchmark evaluation protocol
**Covers:** Appendix A paragraph "Final benchmark evaluation protocol" and Table 3

Verbatim claims from the chunk:

> "Our final benchmark protocol evaluates each stage checkpoint on each suite in three independent runs and reports their arithmetic mean, Mean@3. Table 3 specifies the shared configuration. Proactive summarization compresses the available history before execution continues. Qualitative checker-level replays retain their actual repeat counts. Historical aggregates and their remaining run-level reconciliation are kept separate in Appendix E."

Table 3 as printed in the chunk:

| Setting | Value or behavior |
|---|---|
| Evaluation repeats | Three independent runs; arithmetic mean (Mean@3) |
| Sampling | Temperature 0.60; top-p = 0.95 |
| Generation / input budget | 8,192 output tokens per turn / 96,000 input tokens per call |
| Actions and explicit thinking | Structured JSON actions; explicit thinking disabled |
| Output and history | Raw model outputs; linear interaction history |
| Context summarization | Proactive; triggered at 32,000 accumulated tokens |
| Interaction cap | 100,000 turns, subject to benchmark limits |
| LHTB completion | Strict terminal score ≥ 1.00; process reward reported separately |

The chunk adds: "Context and interaction budgets are separate limits; benchmark-specific termination and time limits still apply."

### Initialization and reproducibility
**Covers:** Appendix A paragraph "Initialization and reproducibility"

Verbatim claims from the chunk:

> "The preparatory protocol trains the critic for one SWR epoch with the actor frozen and retains the resulting ϕ seed. RPR starts from the RSR-1 actor and freezes each phase's actor during four initial critic-only updates before joint training (Section 2.4)."

> "The saved RPR-2 launch configuration requests weights-only transfer without restoring optimizer or random-number-generator states."

> "Available records do not resolve every actor–critic weight pairing or isolate warmup's contribution to value calibration and sample efficiency. Reproducing the preparatory epoch requires verifying full task coverage, actor freezing, and successful critic export before RPR-1."

## Appendix B heading
**Covers:** Appendix B heading "Reward Calibration and Offline Evidence" (body not in this chunk)

The chunk contains only the heading "**B** **Reward** **Calibration** **and** **Offline** **Evidence**" with no further sentences in this chunk.
