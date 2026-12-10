[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References: memory-agent prior work [30]–[62] and appendix opening
**In one sentence:** This chunk lists references [30]–[62] on memory, self-evolving agents, curricula/regret, and benchmarks, then opens the supplementary appendix with the author block and the start of the proof of Theorem 1 on non-regressive gating.
## Key points
- Reference [30] is Ouyang et al., ReasoningBank: scaling agent self-evolving with reasoning memory, arXiv:2509.25140, 2025.
- Reference [31] is Packer et al., MemGPT: towards LLMs as operating systems, arXiv:2310.08560, 2023.
- References [32] and [35] cover regret-based environment design and curriculum discovery: Parker-Holder et al. (ICML 2022) and Rutherford et al. (NeurIPS 2024).
- References [34], [41], and [47] cover evaluation/regression themes: PostTrainBench (arXiv:2603.08640, 2026), checklists vs reward models (NeurIPS 2025), and regression bugs in model updates (ACL 2021).
- Agent-harness self-improvement entries include [43] Agent Workflow Memory (2024), [45] RRSI (arXiv:2609.24972, 2026), [46] Agent0 (COLM 2026), [49] Harness2 (arXiv:2610.14224, 2026), and [57] Self-Harness (arXiv:2606.09498, 2026).
- The chunk crosses pages 18–19 of the paper and opens the "Supplementary Material & Technical Appendix" with the full author list and Google Cloud affiliations.
- The appendix begins Section A. Proofs with A.1 Proof of Theorem 1 (Non-Regressive Gating and Concentration), stating the promotion condition Δt > Hurt(Wt, Wt−1) ≥ 0 and the rejection rule Wt = Wt−1 with Δt = 0.
---
## Cited prior work [30]–[42]
**Covers:** references [30]–[42]

| Ref | Claim as listed |
|---|---|
| [30] | Siru Ouyang, Jun Yan, I-Hung Hsu, Yanfei Chen, Ke Jiang, Zifeng Wang, Rujun Han, Long T. Le, Samira Daruki, Xiangru Tang, Vishy Tirumalashetty, George Lee, Mahsan Rofouei, Hangfei Lin, Jiawei Han, Chen-Yu Lee, and Tomas Pfister. ReasoningBank: Scaling agent self-evolving with reasoning memory. arXiv preprint arXiv:2509.25140, 2025. |
| [31] | Charles Packer, Sarah Wooders, Kevin Lin, Vivian Fang, Shishir G. Patil, Ion Stoica, and Joseph E. Gonzalez. MemGPT: Towards LLMs as operating systems. arXiv preprint arXiv:2310.08560, 2023. |
| [32] | Jack Parker-Holder, Minqi Jiang, Michael Dennis, Mikayel Samvelyan, Jakob Foerster, Edward Grefenstette, and Tim Rocktäschel. Evolving curricula with regret-based environment design. In ICML, 2022. |
| [33] | Yiwei Qin, Kaiqiang Song, Yebowen Hu, Wenlin Yao, Sangwoo Cho, Xiaoyang Wang, Xuansheng Wu, Fei Liu, Pengfei Liu, and Dong Yu. InFoBench: Evaluating instruction following ability in large language models. In Findings of ACL, 2024. |
| [34] | Ben Rank, Hardik Bhatnagar, Ameya Prabhu, Shira Eisenberg, Karina Nguyen, Matthias Bethge, and Maksym Andriushchenko. PostTrainBench: Can LLM agents automate LLM post-training? arXiv preprint arXiv:2603.08640, 2026. |
| [35] | Alexander Rutherford, Michael Beukman, Timon Willi, Bruno Lacerda, Nick Hawes, and Jakob Foerster. No regrets: Investigating and improving regret approximations for curriculum discovery. In NeurIPS, 2024. |
| [36] | Rulin Shao, Shannon Zejiang Shen, Junjie Oscar Yin, Yuetai Li, Minheng Wang, Hamish Ivison, Radha Poovendran, Nathan Lambert, Teng Xiao, Mike Lewis, Wen-tau Yih, Luke Zettlemoyer, and Pang Wei Koh. Context language models. arXiv preprint arXiv:2609.37725, 2026. |
| [37] | Zhihong Shao, Peiyi Wang, Qihao Zhu, Runxin Xu, Junxiao Song, Xiao Bi, Haowei Zhang, Mingchuan Zhang, Y. K. Li, Y. Wu, and Daya Guo. DeepSeekMath: Pushing the limits of mathematical reasoning in open language models. arXiv preprint arXiv:2402.03300, 2024. |
| [38] | Noah Shinn, Federico Cassano, Edward Berman, Ashwin Gopinath, Karthik Narasimhan, and Shunyu Yao. Reflexion: Language agents with verbal reinforcement learning. In NeurIPS, 2023. |
| [39] | Mirac Suzgun, Mert Yuksekgonul, Federico Bianchi, Dan Jurafsky, and James Zou. Dynamic cheatsheet: Test-time learning with adaptive memory. arXiv preprint arXiv:2504.07952, 2025. |
| [40] | Liyan Tang, Cyrus Rashtchian, Chun-Sung Ferng, Andrew Tomkins, Da-Cheng Juan, and Tu Vu. WikiSkill: Compiling agent experience into persistent knowledge for skill evolution. arXiv preprint arXiv:2608.27454, 2026. |
| [41] | Vijay Viswanathan, Yanchao Sun, Shuang Ma, Xiang Kong, Meng Cao, Graham Neubig, and Tongshuang Wu. Checklists are better than reward models for aligning language models. In NeurIPS, 2025. |
| [42] | Guanzhi Wang, Yuqi Xie, Yunfan Jiang, Ajay Mandlekar, Chaowei Xiao, Yuke Zhu, Linxi Fan, and Anima Anandkumar. Voyager: An open-ended embodied agent with large language models. arXiv preprint arXiv:2305.16291, 2023. |

## Cited prior work [43]–[56]
**Covers:** references [43]–[56]

| Ref | Claim as listed |
|---|---|
| [43] | Zora Zhiruo Wang, Jiayuan Mao, Daniel Fried, and Graham Neubig. Agent workflow memory. arXiv preprint arXiv:2409.07429, 2024. |
| [44] | Lei Wang, Chen Ma, Xueyang Feng, Zeyu Zhang, Hao Yang, Jingsen Zhang, Zhiyuan Chen, Jiakai Tang, Xu Chen, Yankai Lin, et al. A survey on large language model based autonomous agents. Frontiers of Computer Science, 18(6):186345, 2024. |
| [45] | Peng Xia, Rujun Han, Zifeng Wang, Yanfei Chen, Yufan Zhuang, Yoonho Lee, Chengsong Huang, Han Yu, Zhongying CuiZhu, Yifei Ming, Huaxiu Yao, Burak Gokturk, Tomas Pfister, and Chen-Yu Lee. RRSI: Regularized recursive self-improvement of agent harnesses. arXiv preprint arXiv:2609.24972, 2026. |
| [46] | Peng Xia, Kaide Zeng, Jiaqi Liu, Can Qin, Fang Wu, Yiyang Zhou, Caiming Xiong, and Huaxiu Yao. Agent0: Unleashing self-evolving agents from zero data via tool-integrated reasoning. In COLM, 2026. |
| [47] | Yuqing Xie, Yi-An Lai, Yuanjun Xiong, Yi Zhang, and Stefano Soatto. Regression bugs are in your model! Measuring, reducing and analyzing regressions in NLP model updates. In ACL, 2021. |
| [48] | Can Xu, Qingfeng Sun, Kai Zheng, Xiubo Geng, Pu Zhao, Jiazhan Feng, Chongyang Tao, Qingwei Lin, and Daxin Jiang. WizardLM: Empowering large pretrained language models to follow complex instructions. In ICLR, 2024. |
| [49] | Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu, Bhavana Dalvi Mishra, Yifei Ming, Han Yu, Rujun Han, Chen-Yu Lee, and Tomas Pfister. Harness2: Recursive agent harnessing for an open world. arXiv preprint arXiv:2610.14224, 2026. |
| [50] | Shuhan Xue, Zixin Ding, Yichen Shen, Yinjie Wang, Zhenfei Yin, Yingcheng Wu, Yuxin Chen, Mengdi Wang, and Ling Yang. PAST-Bench: Benchmarking the foundations of recursive self-improvement in personal agents. arXiv preprint arXiv:2608.04003, 2026. |
| [51] | Chengrun Yang, Xuezhi Wang, Yifeng Lu, Hanxiao Liu, Quoc V. Le, Denny Zhou, and Xinyun Chen. Large language models as optimizers. In ICLR, 2024. |
| [52] | John Yang, Carlos E. Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik Narasimhan, and Ofir Press. SWE-agent: Agent-computer interfaces enable automated software engineering. In NeurIPS, 2024. |
| [53] | Mert Yuksekgonul, Federico Bianchi, Joseph Boen, Sheng Liu, Zhi Huang, Carlos Guestrin, and James Zou. TextGrad: Automatic "differentiation" via text. arXiv preprint arXiv:2406.07496, 2024. |
| [54] | Eric Zelikman, Yuhuai Wu, Jesse Mu, and Noah D. Goodman. STaR: Bootstrapping reasoning with reasoning. In NeurIPS, 2022. |
| [55] | Jiayi Zhang, Jinyu Xiang, Zhaoyang Yu, Fengwei Teng, Xionghui Chen, Jiaqi Chen, Mingchen Zhuge, Xin Cheng, Sirui Hong, Jinlin Wang, Bingnan Zheng, Bang Liu, Yuyu Luo, and Chenglin Wu. AFlow: Automating agentic workflow generation. In ICLR, 2025. |
| [56] | Qizheng Zhang, Changran Hu, Shubhangi Upasani, Boyuan Ma, Fenglu Hong, Vamsidhar Kamanuru, Jay Rainton, Chen Wu, Mengmeng Ji, Hanchen Li, Urmish Thakker, James Zou, and Kunle Olukotun. Agentic context engineering: Evolving contexts for self-improving language models. arXiv preprint arXiv:2510.04618, 2025. |

## Cited prior work [57]–[62]
**Covers:** references [57]–[62]

| Ref | Claim as listed |
|---|---|
| [57] | Hangfan Zhang, Shao Zhang, Kangcong Li, Chen Zhang, Yang Chen, Yiqun Zhang, Lei Bai, and Shuyue Hu. Self-Harness: Harnesses that improve themselves. arXiv preprint arXiv:2606.09498, 2026. |
| [58] | Jenny Zhang, Shengran Hu, Cong Lu, Robert Lange, and Jeff Clune. Darwin Gödel machine: Open-ended evolution of self-improving agents. In ICLR, 2026. |
| [59] | Andrew Zhao, Daniel Huang, Quentin Xu, Matthieu Lin, Yong-Jin Liu, and Gao Huang. ExpeL: LLM agents are experiential learners. In AAAI, 2024. |
| [60] | Andrew Zhao, Yiran Wu, Tong Wu, Quentin Xu, Yang Yue, Matthieu Lin, Shenzhi Wang, Qingyun Wu, Zilong Zheng, and Gao Huang. Absolute zero: Reinforced self-play reasoning with zero data. In NeurIPS, 2025. |
| [61] | Jeffrey Zhou, Tianjian Lu, Swaroop Mishra, Siddhartha Brahma, Sujoy Basu, Yi Luan, Denny Zhou, and Le Hou. Instruction-following evaluation for large language models. arXiv preprint arXiv:2311.07911, 2023. |
| [62] | Yifei Zhou, Sergey Levine, Jason Weston, Xian Li, and Sainbayar Sukhbaatar. Self-challenging language model agents. In NeurIPS, 2025. |

## Appendix opening and Theorem 1 proof start
**Covers:** pp. 18–19 transition, supplementary title block, A.1 Part (i) plus equation fragment

The chunk shows page 18 ending, then page 19 with heading "GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance", subheading "Supplementary Material & Technical Appendix", the paper title repeated, authors "Minghe Zhang∗, Xuetao Kang∗, Yifei Ming, Yanfei Chen, Han Yu, Yufan Zhuang, Chen-Yu Lee", affiliation "Google Cloud", emails "{minghezhang,xuetaok,yifeim,yanfeichen,hanyyu,yufanzhuang,chenyulee}@google.com", and note "∗ Equal contribution."

Verbatim mechanism quotes from A.1 Part (i):
- "If round 𝑡 promotes under the parameterized Soft-HURT gate (12)–(13), whether directly (𝑊𝑡 = 𝑊̃𝑒𝑡) or after in-round [iff] repair (𝑊𝑡 = 𝑊̃𝑒𝑡rep on its re-scored trajectories), the promoted playbook satisfies Δ𝑡 > Hurt(𝑊𝑡, 𝑊𝑡−1) ≥ 0, where Hurt(𝑊𝑡, 𝑊𝑡−1) = 0 whenever Q𝑡− = ∅."
- "If round 𝑡 rejects, 𝑊𝑡 = 𝑊𝑡−1 and Δ𝑡 = 0."
- "The incumbent score used by the gate is the score recorded when the incumbent was itself evaluated, so the increments telescope and give (14) with non-negative summands."
- "A band of width 𝛿band > 0 relative to the incumbent instead admits any candidate with Δ𝑡 ≥ −𝛿band, so 𝑇 consecutive admissions at Δ𝑡 = −𝛿band accumulate a loss of 𝑇𝛿band; a band relative to the best score so far bounds the aggregate loss by 𝛿band but leaves per-task regressions unbounded."
- Part (ii) begins with equation fragment: "|Q𝑔| · Hurt(𝑊𝑡, 𝑊𝑡−1) = Σ_{𝑞 ∈ Q𝑡−} 𝑆𝑞(𝑊𝑡−1) − 𝑆𝑞(𝑊𝑡)" by (11), cut off mid-line.
