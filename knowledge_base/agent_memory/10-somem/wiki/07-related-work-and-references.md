> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Related Work and References

**In one sentence:** This chunk is the paper's cited-reference list (pages 9–10), enumerating prior memory systems, benchmarks, and retrieval/reasoning methods with full bibliographic details.

## Key points

- The chunk lists production-oriented agent-memory systems, including Mem0 (Chhikara et al., 2025, arXiv:2504.19413) and Zep temporal knowledge-graph memory (Rasmussen et al., 2025, arXiv:2501.13956).
- It cites hierarchical and temporal consolidation approaches: ByteRover (Nguyen et al., 2026, arXiv:2604.01599), TiMem (Li et al., 2026, arXiv:2601.02845), Infini memory with topic documents (Ji et al., 2026, arXiv:2606.10677), and Mnemis dual-route retrieval on hierarchical graphs (Tang et al., 2026, ACL pages 23914–23928).
- It cites memory-OS and multi-agent designs: Memory OS of AI agent (Kang et al., 2025, EMNLP pages 25961–25970), MemOS (Li et al., 2025, arXiv:2507.03724), MIRIX (Wang and Chen, 2025, arXiv:2507.07957), E-mem multi-agent episodic reconstruction (Wang, Lin, et al., 2026a, ICML vol. 306), and A-Mem (Xu et al., 2025, NeurIPS vol. 38).
- It cites memory-management and distillation work: LightMem (Fang et al., 2026, 14th ICLR), "What deserves memory" adaptive distillation (Ma, Nan, and Wu, 2026, 64th ACL pages 34789–34812), MemGPT as OS (Packer et al., 2023, arXiv:2310.08560), Mem-machine (Wang et al., 2026b, arXiv:2604.04853), and DeltaMem RL management (Zhang et al., 2026, arXiv:2604.01560).
- It cites evaluation and long-context benchmarks: LongMemEval (Wu et al., 2025, 13th ICLR), very long-term conversational memory evaluation (Maharana et al., 2024, 62nd ACL), and "Beyond a million tokens" (Tavakoli et al., 2025, arXiv:2510.27246).
- It cites retrieval/reasoning and tooling foundations: IRST with chain-of-thought (Trivedi et al., 2023, 61st ACL pages 10014–10037), ReAct (Yao et al., 2023, ICLR), BM25 relevance framework (Robertson and Zaragoza, 2009, Foundations and Trends in Information Retrieval 3(4):333–389), Generative agents (Park et al., 2023, 36th UIST), GUI-Lens (Fu et al., 2026, arXiv:2608.03270), LLM-as-Code (Qi et al., 2026, arXiv:2606.15874), semantic file system for AIOS (Shi et al., 2025, 13th ICLR), MemoryBank (Zhong et al., 2024, AAAI), Memory survey (Du, 2026, arXiv:2603.07670), and LangMem open-source software (LangChain Team, 2025, https://github.com/langchain-ai/langmem).

---

## Memory systems and management cited

| Cited work | Bibliographic detail as given |
|---|---|
| Mem0 | Prateek Chhikara, Dev Khant, Saket Aryan, Taranjeet Singh, and Deshraj Yadav. 2025. "Mem0: Building production-ready AI agents with scalable long-term memory." arXiv preprint arXiv:2504.19413. |
| ByteRover | Andy Nguyen, Danh Doan, Hoang Pham, Bao Ha, Dat Pham, Linh Nguyen, Hieu Nguyen, Thien Nguyen, Cuong Do, Phat Nguyen, and Toan Nguyen. 2026. "ByteRover: Agent-native memory through LLM-curated hierarchical context." arXiv preprint arXiv:2604.01599. |
| Memory survey | Pengfei Du. 2026. "Memory for autonomous LLM agents: Mechanisms, evaluation, and emerging frontiers." arXiv preprint arXiv:2603.07670. |
| LightMem | Jizhan Fang, Xinle Deng, Haoming Xu, Ziyan Jiang, Yuqi Tang, Ziwen Xu, Shumin Deng, Yunzhi Yao, Mengru Wang, Shuofei Qiao, Huajun Chen, and Ningyu Zhang. 2026. "LightMem: Lightweight and efficient memory-augmented generation." In Proceedings of the 14th International Conference on Learning Representations. |
| MemGPT | Charles Packer, Sarah Wooders, Kevin Lin, Vivian Fang, Shishir G. Patil, Ion Stoica, and Joseph E. Gonzalez. 2023. "MemGPT: Towards LLMs as operating systems." arXiv preprint arXiv:2310.08560. |
| Infini memory | Suozhao Ji, Baodong Wu, Zehao Wang, Lei Xia, Qingping Li, Ruisong Wang, Wenbo Ding, Zhenhua Zhu, Boxun Li, Guohao Dai, and Yu Wang. 2026. "Infini memory: Maintainable topic documents for long-term LLM agent memory." arXiv preprint arXiv:2606.10677. |
| Zep | Preston Rasmussen, Pavlo Paliychuk, Travis Beauvais, Jack Ryan, and Daniel Chalef. 2025. "Zep: A temporal knowledge graph architecture for agent memory." arXiv preprint arXiv:2501.13956. |
| Memory OS of AI agent | Jiazheng Kang, Mingming Ji, Zhe Zhao, and Ting Bai. 2025. "Memory OS of AI agent." In Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, pages 25961–25970. |
| LangMem | LangChain Team. 2025. "LangMem: Composable long-term memory for LangChain agents." https://github.com/langchain-ai/langmem. Open-source software. |
| TiMem | Kai Li, Xuanqing Yu, Ziyi Ni, Yi Zeng, Yao Xu, Zheqing Zhang, Xin Li, Jitao Sang, Xiaogang Duan, Xuelei Wang, Chengbao Liu, and Jie Tan. 2026. "TiMem: Temporal-hierarchical memory consolidation for long-horizon conversational agents." arXiv preprint arXiv:2601.02845. |
| MemOS | Zhiyu Li, Chenyang Xi, Chunyu Li, Ding Chen, Boyu Chen, Shichao Song, Simin Niu, Hanyu Wang, Jiawei Yang, Chen Tang, et al. 2025. "MemOS: A memory OS for AI system." arXiv preprint arXiv:2507.03724. |
| What deserves memory | Wenquan Ma, Jiayan Nan, and WenLong Wu. 2026. "What deserves memory: Adaptive memory distillation for LLM agents." In Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages 34789–34812. Association for Computational Linguistics. |
| Mnemis | Zihao Tang, Xin Yu, Ziyu Xiao, Zengxuan Wen, Zelin Li, Jiaxi Zhou, Hualei Wang, Haohua Wang, Haizhen Huang, Weiwei Deng, Feng Sun, and Qi Zhang. 2026. "Mnemis: Dual-route retrieval on hierarchical graphs for long-term LLM memory." In Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages 23914–23928. |
| E-mem | Kaixiang Wang, Yidan Lin, et al. 2026a. "E-mem: Multi-agent based episodic context reconstruction for LLM agent memory." In Proceedings of the 43rd International Conference on Machine Learning, volume 306 of Proceedings of Machine Learning Research. |
| Mem-machine | Shu Wang, Edwin Yu, Oscar Love, Tom Zhang, Tom Wong, Steve Scargall, and Charles Fan. 2026b. "Memmachine: A ground-truth-preserving memory system for personalized AI agents." arXiv preprint arXiv:2604.04853. |
| MIRIX | Yu Wang and Xi Chen. 2025. "MIRIX: Multi-agent memory system for LLM-based agents." arXiv preprint arXiv:2507.07957. |
| A-Mem | Wujiang Xu, Zujie Liang, Kai Mei, Hang Gao, Juntao Tan, and Yongfeng Zhang. 2025. "A-Mem: Agentic memory for LLM agents." In Advances in Neural Information Processing Systems, volume 38. |
| DeltaMem | Qi Zhang, Shen Huang, Chu Liu, Shouqing Yang, Junbo Zhao, Haobo Wang, and Pengjun Xie. 2026. "DeltaMem: Towards agentic memory management via reinforcement learning." arXiv preprint arXiv:2604.01560. |
| MemoryBank | Wanjun Zhong, Lianghong Guo, Qiqi Gao, He Ye, and Yanlin Wang. 2024. "MemoryBank: Enhancing large language models with long-term memory." In Proceedings of the AAAI Conference on Artificial Intelligence. |

## Benchmarks, retrieval, and adjacent systems cited

| Cited work | Bibliographic detail as given |
|---|---|
| GUI-Lens | Zichuan Fu, Shirong Wang, Wenlin Zhang, Guojing Li, Yimin Deng, Jingtong Gao, Junjia Qi, Hanyu Yan, Yefeng Zheng, Xiaopeng Li, Wanyu Wang, Xian Wu, and Xiangyu Zhao. 2026. "GUI-Lens: Enabling precise GUI grounding for off-the-shelf VLMs via coarse-to-fine cropping." Preprint, arXiv:2608.03270. |
| LLM-as-Code | Junjia Qi, Zichuan Fu, Jingtong Gao, Wenlin Zhang, Hanyu Yan, Xian Wu, and Xiangyu Zhao. 2026. "LLM-as-Code: Agentic programming for agent harness." arXiv preprint arXiv:2606.15874. |
| BM25 framework | Stephen Robertson and Hugo Zaragoza. 2009. "The probabilistic relevance framework: BM25 and beyond." Foundations and Trends in Information Retrieval, 3(4):333–389. |
| Semantic file system for AIOS | Zeru Shi, Kai Mei, Mingyu Jin, Yongye Su, Chaoji Zuo, Wenyue Hua, Wujiang Xu, Yujie Ren, Zirui Liu, Mengnan Du, Dong Deng, and Yongfeng Zhang. 2025. "From commands to prompts: LLM-based semantic file system for AIOS." In Proceedings of the 13th International Conference on Learning Representations (ICLR). |
| Beyond a million tokens | Mohammad Tavakoli, Alireza Salemi, Carrie Ye, Mohamed Abdalla, Hamed Zamani, and J. Ross Mitchell. 2025. "Beyond a million tokens: Benchmarking and enhancing long-term memory in LLMs." arXiv preprint arXiv:2510.27246. |
| IRST with chain-of-thought | Harsh Trivedi, Niranjan Balasubramanian, Tushar Khot, and Ashish Sabharwal. 2023. "Interleaving retrieval with chain-of-thought reasoning for knowledge-intensive multi-step questions." In Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages 10014–10037. |
| Very long-term conversational memory | Adyasha Maharana, Dong-Ho Lee, Sergey Tulyakov, Mohit Bansal, Francesco Barbieri, and Yuwei Fang. 2024. "Evaluating very long-term conversational memory of LLM agents." In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (ACL). |
| Generative agents | Joon Sung Park, Joseph C. O'Brien, Carrie J. Cai, Meredith Ringel Morris, Percy Liang, and Michael S. Bernstein. 2023. "Generative agents: Interactive simulacra of human behavior." In Proceedings of the 36th Annual ACM Symposium on User Interface Software and Technology (UIST). |
| LongMemEval | Di Wu, Hongwei Wang, Wenhao Yu, Yuwei Zhang, Kai-Wei Chang, and Dong Yu. 2025. "LongMemEval: Benchmarking chat assistants on long-term interactive memory." In Proceedings of the 13th International Conference on Learning Representations (ICLR). |
| ReAct | Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, and Yuan Cao. 2023. "ReAct: Synergizing reasoning and acting in language models." In International Conference on Learning Representations. |

**Covers:** related work and cited references
