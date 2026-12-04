[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References Linguistics (Volume 1: Long Papers)
**In one sentence:** This chunk is the paper's references [1]–[39] block (pages 879–893 header) listing GraphRAG, RAG, and agentic-search sources cited by the benchmark.
## Key points
- The block contains references numbered [1] through [39], spanning GraphRAG methods, RAG baselines, agentic search, and QA datasets.
- GraphRAG-specific entries include PathRAG [1], Youtu-GraphRAG [2], GraphRAG query-focused summarization [3], Hyper-RAG [4], LightRAG [5], HippoRAG [6], G-Retriever [10], HybGRAG [19], GraphSearch [22]/GraphSearch workflow [34], Graph-R1 [23], HyperGraphRAG [24], and GraphRAG-R1 [37].
- Agentic-search and reasoning entries include Search-o1 [21], Search-R1 [14], KBQA-o1 [25], ARise [36 in text: ref 36 is ReAct; ARise is 39], RAPTOR [29], ReAct [36], RAFT [38], and KBLaM [32].
- Retrieval/RAG-method entries include Retrieval-Augmented Generation [20], Dense Passage Retrieval [17], Chain-of-Verification [9], Open-RAG [12], Adaptive-RAG [13], FlashRAG toolkit [15], and MaFeRw query rewriting [33].
- Multi-hop QA dataset entries include 2WikiMultiHopQA-style construction [11], MuSiQue [31], HotpotQA [35], TriviaQA [16], and Natural Questions [18].
- Model/system entries include OpenAI o1 System Card [27], Qwen2.5 Technical Report [28], and DeepSeek-Math [30].
- Parametric vs non-parametric memory discussion is cited via Mallen et al. [26], and continual learning via From RAG to Memory [7], plus the GraphRAG survey [8].
---
## References [1]–[10]
**Covers:** References [1]–[10]

| No. | Citation (verbatim) |
|---|---|
| [1] | Boyu Chen, Zirui Guo, Zidan Yang, Yuluo Chen, Junze Chen, Zhenghao Liu, Chuan Shi, and Cheng Yang. 2025. PathRAG: Pruning Graph-based Retrieval Augmented Generation with Relational Paths. arXiv:2502.14902 [cs.CL] |
| [2] | Junnan Dong, Siyu An, Yifei Yu, Qian-Wen Zhang, Linhao Luo, Xiao Huang, Yunsheng Wu, Di Yin, and Xing Sun. 2025. Youtu-graphrag: Vertically unified agents for graph retrieval-augmented complex reasoning. arXiv:2508.19855 (2025) |
| [3] | Darren Edge, Ha Trinh, Newman Cheng, Joshua Bradley, Alex Chao, Apurva Mody, Steven Truitt, Dasha Metropolitansky, Robert Osazuwa Ness, and Jonathan Larson. 2024. From local to global: A graph rag approach to query-focused summarization. arXiv:2404.16130 (2024) |
| [4] | Yifan Feng, Hao Hu, Xingliang Hou, Shiquan Liu, Shihui Ying, Shaoyi Du, Han Hu, and Yue Gao. 2025. Hyper-RAG: Combating LLM Hallucinations using Hypergraph-Driven Retrieval-Augmented Generation. arXiv:2504.08758 [cs.IR] |
| [5] | Zirui Guo, Lianghao Xia, Yanhua Yu, Tu Ao, and Chao Huang. 2025. LightRAG: Simple and Fast Retrieval-Augmented Generation. arXiv:2410.05779 [cs.IR] |
| [6] | Bernal Jiménez Gutiérrez, Yiheng Shu, Yu Gu, Michihiro Yasunaga, and Yu Su. 2025. HippoRAG: Neurobiologically Inspired Long-Term Memory for Large Language Models. arXiv:2405.14831 [cs.CL] |
| [7] | Bernal Jiménez Gutiérrez, Yiheng Shu, Weijian Qi, Sizhe Zhou, and Yu Su. 2025. From RAG to Memory: Non-Parametric Continual Learning for Large Language Models. arXiv:2502.14802 [cs.CL] |
| [8] | Haoyu Han et al. 2024. Retrieval-augmented generation with graphs (graphrag). arXiv:2501.00309 (2024) |
| [9] | Bolei He et al. 2024. Retrieving, Rethinking and Revising: The Chain-of-Verification Can Improve Retrieval Augmented Generation. arXiv:2410.05801 [cs.CL] |
| [10] | Xiaoxin He et al. 2024. G-Retriever: Retrieval-Augmented Generation for Textual Graph Understanding and Question Answering. arXiv:2402.07630 [cs.LG] |

## References [11]–[20]
**Covers:** References [11]–[20]

| No. | Citation (verbatim) |
|---|---|
| [11] | Xanh Ho, Anh-Khoa Duong Nguyen, Saku Sugawara, and Akiko Aizawa. 2020. Constructing A Multi-hop QA Dataset for Comprehensive Evaluation of Reasoning Steps. arXiv:2011.01060 [cs.CL] |
| [12] | Shayekh Bin Islam et al. 2024. Open-RAG: Enhanced Retrieval-Augmented Reasoning with Open-Source Large Language Models. arXiv:2410.01782 [cs.CL] |
| [13] | Soyeong Jeong et al. 2024. Adaptive-RAG: Learning to Adapt Retrieval-Augmented Large Language Models through Question Complexity. arXiv:2403.14403 [cs.CL] |
| [14] | Bowen Jin et al. 2025. Search-r1: Training llms to reason and leverage search engines with reinforcement learning. arXiv:2503.09516 (2025) |
| [15] | Jiajie Jin et al. 2025. FlashRAG: A Modular Toolkit for Efficient Retrieval-Augmented Generation Research. In Companion Proceedings of the ACM on Web Conference 2025, WWW 2025, Sydney, NSW, Australia, 28 April 2025 - 2 May 2025. ACM, 737–740. doi:10.1145/3701716.3715313 |
| [16] | Mandar Joshi, Eunsol Choi, Daniel S. Weld, and Luke Zettlemoyer. 2017. TriviaQA: A Large Scale Distantly Supervised Challenge Dataset for Reading Comprehension. arXiv:1705.03551 [cs.CL] |
| [17] | Vladimir Karpukhin et al. 2020. Dense Passage Retrieval for Open-Domain Question Answering. arXiv:2004.04906 [cs.CL] |
| [18] | Tom Kwiatkowski et al. 2019. Natural Questions: A Benchmark for Question Answering Research. Transactions of the Association for Computational Linguistics 7 (2019), 452–466. doi:10.1162/tacl_a_00276 |
| [19] | Meng-Chieh Lee et al. 2025. Hybgrag: Hybrid retrieval-augmented generation on textual and relational knowledge bases. In Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers) |
| [20] | Patrick Lewis et al. 2021. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. arXiv:2005.11401 [cs.CL] |

## References [21]–[30]
**Covers:** References [21]–[30]

| No. | Citation (verbatim) |
|---|---|
| [21] | Xiaoxi Li et al. 2025. Search-o1: Agentic search-enhanced large reasoning models. arXiv:2501.05366 (2025) |
| [22] | Jiajin Liu, Yuanfu Sun, Dongzhe Fan, and Qiaoyu Tan. 2026. Graph-Search: Agentic Search-Augmented Reasoning for Zero-Shot Graph Learning. arXiv:2601.08621 [cs.CL] |
| [23] | Haoran Luo et al. 2025. Graph-r1: Towards agentic graphrag framework via end-to-end reinforcement learning. arXiv:2507.21892 (2025) |
| [24] | Haoran Luo et al. 2025. HyperGraphRAG: Retrieval-Augmented Generation via Hypergraph-Structured Knowledge Representation. arXiv:2503.21322 [cs.AI] |
| [25] | Haoran Luo et al. 2025. KBQA-o1: Agentic Knowledge Base Question Answering with Monte Carlo Tree Search. arXiv:2501.18922 [cs.CL] |
| [26] | Alex Mallen et al. 2023. When Not to Trust Language Models: Investigating Effectiveness of Parametric and Non-Parametric Memories. arXiv:2212.10511 [cs.CL] |
| [27] | OpenAI et al. 2024. OpenAI o1 System Card. arXiv:2412.16720 [cs.AI] |
| [28] | Qwen et al. 2025. Qwen2.5 Technical Report. arXiv:2412.15115 [cs.CL] |
| [29] | Parth Sarthi et al. 2024. RAPTOR: Recursive Abstractive Processing for Tree-Organized Retrieval. arXiv:2401.18059 [cs.CL] |
| [30] | Zhihong Shao et al. 2024. DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models. arXiv:2402.03300 [cs.CL] |

## References [31]–[39]
**Covers:** References [31]–[39]

| No. | Citation (verbatim) |
|---|---|
| [31] | Harsh Trivedi et al. 2022. MuSiQue: Multihop Questions via Single-hop Question Composition. arXiv:2108.00573 [cs.CL] |
| [32] | Xi Wang et al. 2025. KBLaM: Knowledge Base augmented Language Model. arXiv:2410.10450 [cs.AI] |
| [33] | Yujing Wang et al. 2024. MaFeRw: Query Rewriting with Multi-Aspect Feedbacks for Retrieval-Augmented Large Language Models. arXiv:2408.17072 [cs.CL] |
| [34] | Cehao Yang et al. 2025. GraphSearch: An Agentic Deep Searching Workflow for Graph Retrieval-Augmented Generation. arXiv:2509.22009 (2025) |
| [35] | Zhilin Yang et al. 2018. HotpotQA: A Dataset for Diverse, Explainable Multi-hop Question Answering. arXiv:1809.09600 [cs.CL] |
| [36] | Shunyu Yao et al. 2022. React: Synergizing reasoning and acting in language models. In The eleventh international conference on learning representations |
| [37] | Chuanyue Yu et al. 2025. Graphrag-r1: Graph retrieval-augmented generation with process-constrained reinforcement learning. arXiv:2507.23581 (2025) |
| [38] | Tianjun Zhang et al. 2024. RAFT: Adapting Language Model to Domain Specific RAG. arXiv:2403.10131 [cs.CL] |
| [39] | Yize Zhang et al. 2025. ARise: Towards Knowledge-Augmented Reasoning via Risk-Adaptive Search. arXiv:2504.10893 [cs.AI] |

**Covers:** References batch 1 (linguistics long-papers block), refs [1]–[39] as present in chunk 08.
