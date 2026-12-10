[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References Part 1 — [18] Tang et al. onward
**In one sentence:** This chunk is the paper's reference list entries [18]–[57] (pp. 26–27), citing work on agent safety, benchmarks for agents/code/medicine/law/finance, contamination-free evaluation, step-level learning and self-refinement, and software-engineering review methods.
## Key points
- [18] Tang et al. (2024, arXiv:2402.04247) frames the safety side as "Prioritizing safeguarding over autonomy: Risks of llm agents for science."
- [19] Phuong et al. (2024, arXiv:2403.13793) and [36]–[37] cover frontier-model dangerous-capability, sabotage, and safety-case evaluations.
- [30]–[31] Liu et al. AgentBench (arXiv:2308.03688, 2023) and Gioacchini et al. AgentQuest (arXiv:2404.06411, 2024) cite agent benchmarking frameworks.
- [21]–[29] cite code benchmarks (HumanEval arXiv:2107.03374; BigCodeBench arXiv:2406.15877; ClassEval arXiv:2308.01861) plus medical (CMExam, MedBench vol. 38 pp. 17709–17717), legal (LawBench arXiv:2309.16289; LegalBench NeurIPS 36), and finance (PIXIU arXiv:2306.05443; FinanceBench arXiv:2311.11944) benchmarks.
- [32]–[34] cite the contamination problem and fixes: Sainz et al. (arXiv:2310.18018, 2023) on per-benchmark contamination measurement, LiveBench (arXiv:2406.19314, 2024), and LiveCodeBench (arXiv:2403.07974, 2024).
- [38]–[45] cite learning-from-experience and refinement work: ExGRPO (arXiv:2510.02245), RLEP (arXiv:2507.07451), early-experience agent learning (arXiv:2510.08558), environment tuning (arXiv:2510.10197), Reflexion and Self-Refine (NeurIPS 36, pp. 8634–8652 and 46534–46594), test-time self-reflection (arXiv:2510.02919), and Zhu et al. on learning from failures (arXiv:2509.25370).
- [46]–[55] cite software-engineering foundations: Beck TDD (2022), Smart & Molak BDD (2023), grey-literature/multivocal-review guidelines (IST 106:101–121, 2019), Kitchenham SLR guidelines (IST 51(1):7–15, 2009), Wohlin snowballing guidelines (2014), Galster & Avgeriou reference-architecture proposal (2011), Cunningham WyCash (1992), and Dong et al. AgentOps taxonomy (arXiv:2411.05285, 2024) plus Xia et al. AgentOps pattern catalogue.
- [56]–[57] cite LLM-as-a-judge work: Zheng et al. judging with MT-Bench and Chatbot Arena (NeurIPS 36:46595–46623, 2023) and Ye et al. on biases in LLM-as-a-judge (NeurIPS Safe Generative AI Workshop 2024).
---
## Safety, dangerous capabilities, and sabotage ([18]–[19], [36]–[37])
**Covers:** refs [18]–[19] and [36]–[37]

| Ref | Verbatim citation detail |
|---|---|
| [18] | "Xiangru Tang, Qiao Jin, Kunlun Zhu, Tongxin Yuan, Yichi Zhang, Wangchunshu Zhou, Meng Qu, Yilun Zhao, Jian Tang, Zhuosheng Zhang, et al. Prioritizing safeguarding over autonomy: Risks of llm agents for science. arXiv preprint arXiv:2402.04247, 2024." |
| [19] | "Mary Phuong, Matthew Aitchison, Elliot Catt, Sarah Cogan, Alexandre Kaskasoli, Victoria Krakovna, David Lindner, Matthew Rahtz, Yannis Assael, Sarah Hodkinson, et al. Evaluating frontier models for dangerous capabilities. arXiv preprint arXiv:2403.13793, 2024." |
| [36] | "Joe Benton, Misha Wagner, Eric Christiansen, Cem Anil, Ethan Perez, Jai Srivastav, Esin Durmus, Deep Ganguli, Shauna Kravec, Buck Shlegeris, et al. Sabotage evaluations for frontier models." |
| [37] | "Marie Davidsen Buhl, Gaurav Sett, Leonie Koessler, Jonas Schuett, and Markus Anderljung. Safety cases for frontier ai. arXiv preprint arXiv:2410.21572, 2024." |

## Continuous improvement and agent benchmarks ([20], [30]–[31], [35])
**Covers:** refs [20], [30]–[31], [35]

| Ref | Verbatim citation detail |
|---|---|
| [20] | "Cheng-Kuang Wu, Zhi Rui Tam, Chieh-Yen Lin, Yun-Nung Chen, and Hung-yi Lee. Streambench: Towards benchmarking continuous improvement of language agents. arXiv preprint arXiv:2406.08747, 2024." |
| [30] | "Xiao Liu, Hao Yu, Hanchen Zhang, Yifan Xu, Xuanyu Lei, Hanyu Lai, Yu Gu, Hangliang Ding, Kaiwen Men, Kejuan Yang, et al. Agentbench: Evaluating llms as agents. arXiv preprint arXiv:2308.03688, 2023." |
| [31] | "Luca Gioacchini, Giuseppe Siracusano, Davide Sanvito, Kiril Gashteovski, David Friede, Roberto Bifulco, and Carolin Lawrence. Agentquest: A modular benchmark framework to measure progress and improve llm agents. arXiv preprint arXiv:2404.06411, 2024." |
| [35] | "Weimin Xiong, Yifan Song, Xiutian Zhao, Wenhao Wu, Xun Wang, Ke Wang, Cheng Li, Wei Peng, and Sujian Li. Watch every step! llm agent learning via iterative step-level process refinement. arXiv preprint arXiv:2406.11176, 2024." |

## Code, medical, legal, and finance benchmarks ([21]–[29])
**Covers:** refs [21]–[29]

| Ref | Verbatim citation detail |
|---|---|
| [21] | "Mark Chen, Jerry Tworek, Heewoo Jun, Qiming Yuan, Henrique Ponde De Oliveira Pinto, Jared Kaplan, Harri Edwards, Yuri Burda, Nicholas Joseph, Greg Brockman, et al. Evaluating large language models trained on code. arXiv preprint arXiv:2107.03374, 2021." |
| [22] | "Terry Yue Zhuo, Minh Chien Vu, Jenny Chim, Han Hu, Wenhao Yu, Ratnadira Widyasari, Imam Nur Bani Yusuf, Haolan Zhan, Junda He, Indraneil Paul, et al. Bigcodebench: Benchmarking code generation with diverse function calls and complex instructions. arXiv preprint arXiv:2406.15877, 2024." |
| [23] | "Xueying Du, Mingwei Liu, Kaixin Wang, Hanlin Wang, Junwei Liu, Yixuan Chen, Jiayi Feng, Chaofeng Sha, Xin Peng, and Yiling Lou. Classeval: A manually-crafted benchmark for evaluating llms on class-level code generation. arXiv preprint arXiv:2308.01861, 2023." |
| [24] | "Junling Liu, Peilin Zhou, Yining Hua, Dading Chong, Zhongyu Tian, Andrew Liu, Helin Wang, Chenyu You, Zhenhua Guo, Lei Zhu, et al. Benchmarking large language models on cmexam-a comprehensive chinese medical exam dataset. Advances in Neural Information Processing Systems, 36, 2024." |
| [25] | "Yan Cai, Linlin Wang, Ye Wang, Gerard de Melo, Ya Zhang, Yanfeng Wang, and Liang He. Medbench: A large-scale chinese benchmark for evaluating medical large language models. In Proceedings of the AAAI Conference on Artificial Intelligence, volume 38, pages 17709–17717, 2024." |
| [26] | "Zhiwei Fei, Xiaoyu Shen, Dawei Zhu, Fengzhe Zhou, Zhuo Han, Songyang Zhang, Kai Chen, Zongwen Shen, and Jidong Ge. Lawbench: Benchmarking legal knowledge of large language models. arXiv preprint arXiv:2309.16289, 2023." |
| [27] | "Neel Guha, Julian Nyarko, Daniel Ho, Christopher Ré, Adam Chilton, Alex Chohlas-Wood, Austin Peters, Brandon Waldon, Daniel Rockmore, Diego Zambrano, et al. Legalbench: A collaboratively built benchmark for measuring legal reasoning in large language models. Advances in Neural Information Processing Systems, 36, 2024." |
| [28] | "Qianqian Xie, Weiguang Han, Xiao Zhang, Yanzhao Lai, Min Peng, Alejandro Lopez-Lira, and Jimin Huang. Pixiu: A large language model, instruction data and evaluation benchmark for finance. arXiv preprint arXiv:2306.05443, 2023." |
| [29] | "Pranab Islam, Anand Kannappan, Douwe Kiela, Rebecca Qian, Nino Scherrer, and Bertie Vidgen. Financebench: A new benchmark for financial question answering. arXiv preprint arXiv:2311.11944, 2023." |

## Contamination-free evaluation ([32]–[34])
**Covers:** refs [32]–[34]

| Ref | Verbatim citation detail |
|---|---|
| [32] | "Oscar Sainz, Jon Ander Campos, Iker García-Ferrero, Julen Etxaniz, Oier Lopez de Lacalle, and Eneko Agirre. Nlp evaluation in trouble: On the need to measure llm data contamination for each benchmark. arXiv preprint arXiv:2310.18018, 2023." |
| [33] | "Colin White, Samuel Dooley, Manley Roberts, Arka Pal, Ben Feuer, Siddhartha Jain, Ravid Shwartz-Ziv, Neel Jain, Khalid Saifullah, Siddartha Naidu, et al. Livebench: A challenging, contamination-free llm benchmark. arXiv preprint arXiv:2406.19314, 2024." |
| [34] | "Naman Jain, King Han, Alex Gu, Wen-Ding Li, Fanjia Yan, Tianjun Zhang, Sida Wang, Armando Solar-Lezama, Koushik Sen, and Ion Stoica. Livecodebench: Holistic and contamination free evaluation of large language models for code. arXiv preprint arXiv:2403.07974, 2024." |

## Learning from experience, refinement, and failure ([38]–[45])
**Covers:** refs [38]–[45]

| Ref | Verbatim citation detail |
|---|---|
| [38] | "Runzhe Zhan, Yafu Li, Zhi Wang, Xiaoye Qu, Dongrui Liu, Jing Shao, Derek F Wong, and Yu Cheng. Exgrpo: Learning to reason from experience. arXiv preprint arXiv:2510.02245, 2025." |
| [39] | "Hongzhi Zhang, Jia Fu, Jingyuan Zhang, Kai Fu, Qi Wang, Fuzheng Zhang, and Guorui Zhou. Rlep: Reinforcement learning with experience replay for llm reasoning. arXiv preprint arXiv:2507.07451, 2025." |
| [40] | "Kai Zhang, Xiangchao Chen, Bo Liu, Tianci Xue, Zeyi Liao, Zhihan Liu, Xiyao Wang, Yuting Ning, Zhaorun Chen, Xiaohan Fu, et al. Agent learning via early experience. arXiv preprint arXiv:2510.08558, 2025." |
| [41] | "Siyuan Lu, Zechuan Wang, Hongxuan Zhang, Qintong Wu, Leilei Gan, Chenyi Zhuang, Jinjie Gu, and Tao Lin. Don't just fine-tune the agent, tune the environment. arXiv preprint arXiv:2510.10197, 2025." |
| [42] | "Noah Shinn, Federico Cassano, Ashwin Gopinath, Karthik Narasimhan, and Shunyu Yao. Reflexion: Language agents with verbal reinforcement learning. Advances in Neural Information Processing Systems, 36:8634–8652, 2023." |
| [43] | "Aman Madaan, Niket Tandon, Prakhar Gupta, Skyler Hallinan, Luyu Gao, Sarah Wiegreffe, Uri Alon, Nouha Dziri, Shrimai Prabhumoye, Yiming Yang, et al. Self-refine: Iterative refinement with self-feedback. Advances in Neural Information Processing Systems, 36:46534–46594, 2023." |
| [44] | "Jian Mu, Qixin Zhang, Zhiyong Wang, Menglin Yang, Shuang Qiu, Chengwei Qin, Zhongxiang Dai, and Yao Shu. Self-reflective generation at test time. arXiv preprint arXiv:2510.02919, 2025." |
| [45] | "Kunlun Zhu, Zijia Liu, Bingxuan Li, Muxin Tian, Yingxuan Yang, Jiaxun Zhang, Pengrui Han, Qipeng Xie, Fuyang Cui, Weijia Zhang, et al. Where llm agents fail and how they can learn from failures. arXiv preprint arXiv:2509.25370, 2025." |

## SE methods, reference architectures, AgentOps, and LLM-as-a-judge ([46]–[57])
**Covers:** refs [46]–[57]

| Ref | Verbatim citation detail |
|---|---|
| [46] | "Kent Beck. Test driven development: By example. Addison-Wesley Professional, 2022." |
| [47] | "John Ferguson Smart and Jan Molak. BDD in Action: Behavior-driven development for the whole software lifecycle. Simon and Schuster, 2023." |
| [48] | "Wikipedia contributors. Behavior-driven development — Wikipedia, the free encyclopedia. https://en.wikipedia.org/w/index.php?title=Behavior-driven_development&oldid=1250279482, 2024." |
| [49] | "Vahid Garousi, Michael Felderer, and Mika V. Mäntylä. Guidelines for including grey literature and conducting multivocal literature reviews in software engineering. Information and Software Technology, 106:101–121, Feb 2019." |
| [50] | "Barbara Kitchenham, O Pearl Brereton, David Budgen, Mark Turner, John Bailey, and Stephen Linkman. Systematic literature reviews in software engineering–a systematic literature review. Information and software technology, 51(1):7–15, 2009." |
| [51] | "Claes Wohlin. Guidelines for snowballing in systematic literature studies and a replication in software engineering. In Proceedings of the 18th international conference on evaluation and assessment in software engineering, pages 1–10, 2014." |
| [52] | "Matthias Galster and Paris Avgeriou. Empirically-grounded reference architectures: a proposal. In Proceedings of the joint ACM SIGSOFT conference–QoSA and ACM SIGSOFT symposium–ISARCS on Quality of software architectures–QoSA and architecting critical systems–ISARCS, pages 153–158, 2011." |
| [53] | "Ward Cunningham. The wycash portfolio management system. ACM Sigplan Oops Messenger, 4(2):29–30, 1992." |
| [54] | "Liming Dong, Qinghua Lu, and Liming Zhu. A taxonomy of agentops for enabling observability of foundation model based agents. arXiv preprint arXiv:2411.05285, 2024." |
| [55] | "Boming Xia, Yue Liu, Qinghua Lu, Liming Zhu, and Dino Sejdinovic. Agentops pattern catalogue: Architectural patterns for safe and observable operations of foundation model-based agents. Available at SSRN 5534588." |
| [56] | "Lianmin Zheng, Wei-Lin Chiang, Ying Sheng, Siyuan Zhuang, Zhanghao Wu, Yonghao Zhuang, Zi Lin, Zhuohan Li, Dacheng Li, Eric Xing, et al. Judging llm-as-a-judge with mt-bench and chatbot arena. Advances in Neural Information Processing Systems, 36:46595–46623, 2023." |
| [57] | "Jiayi Ye, Yanbo Wang, Yue Huang, Dongping Chen, Qihui Zhang, Nuno Moniz, Tian Gao, Werner Geyer, Chao Huang, Pin-Yu Chen, et al. Justice or prejudice? quantifying biases in llm-as-a-judge. In Neurips Safe Generative AI Workshop 2024." |
**Covers:** refs [18]–[57], pp. 26–27 of "Evaluation-Driven Development and Operations of LLM Agents: A Process Model and Reference Architecture"
