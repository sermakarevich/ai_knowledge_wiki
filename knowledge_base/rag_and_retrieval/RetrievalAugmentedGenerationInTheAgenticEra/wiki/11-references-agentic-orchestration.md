> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References: Agentic and Orchestration-Era Works ([117]–[147])
**In one sentence:** This batch lists agentic RAG methods ([117]–[120]), RAG surveys ([121]–[135]), and evaluation/benchmark works ([136]–[147]) cited by the survey.
## Key points
- [117] Chen et al. propose RAG with adaptive reasoning structures that do not need pre-built graphs (AAAI 2026, DOI 10.1609/aaai.v40i36.40278).
- [118] Chen et al. improve RAG through multi-agent reinforcement learning (NeurIPS 2025).
- [119] Zhang et al. propose TeaRAG, a token-efficient agentic RAG framework (ACM Trans. Inf. Syst., 2026, DOI 10.1145/3818621).
- [120] Wang et al. propose information gain-based policy optimization for multi-turn search agents (ICLR 2026, pp. 104502–104529).
- [121]–[129] are general and knowledge/graph RAG surveys spanning 2022–2026, including Fan et al. (2024), Gao et al. (2024), Peng et al. (Graph RAG, TOIS 2025), and Zhang et al. (Graph RAG for customized LLMs, 2025).
- [130]–[131] are agentic-RAG surveys (Singh et al. 2026; Mishra et al. 2026), and [132]–[135] cover evaluation, trustworthiness, multimodal RAG, and RAG for AI-generated content.
- [136]–[147] are evaluation and benchmark works: RAGChecker (NeurIPS 2024, vol. 37, pp. 21999–22027), BrowseComp-Plus (ACL 2026 long paper, pp. 22349–22370), plus Natural Questions, TriviaQA, HotpotQA, 2Wiki-style multi-hop QA, NarrativeQA, LongBench, citation generation, BEIR, RAGAs, and MuSiQue.
---
## Agentic methods ([117]–[120])
**Covers:** references [117]–[120]

| # | Cited work (verbatim title/authors) | Venue / year | Identifier |
|---|---|---|---|
| [117] | Shengyuan Chen, Chuang Zhou, Zheng Yuan, Qinggang Zhang, Zeyang Cui, Hao Chen, Yilin Xiao, Jiannong Cao, and Xiao Huang. "You don't need pre-built graphs for rag: retrieval augmented generation with adaptive reasoning structures." | Proc. 40th AAAI Conf. on AI + 38th IAAI + 16th EAAI, 2026 | https://doi.org/10.1609/aaai.v40i36.40278 |
| [118] | Yiqun Chen, Lingyong Yan, Weiwei Sun, Xinyu Ma, Yi Zhang, Shuaiqiang Wang, Dawei Yin, Yiming Yang, and Jiaxin Mao. "Improving retrieval-augmented generation through multi-agent reinforcement learning." | NeurIPS, 2025 | proceedings.neurips.cc PDF af88968c84990a352cedf922b635b140 |
| [119] | Chao Zhang, Yuhao Wang, Derong Xu, Haoxin Zhang, Yuanjie Lyu, Yuhao Chen, Shuochen Liu, Tong Xu, Xiangyu Zhao, Yan Gao, Yao Hu, and Enhong Chen. "Tearag: A token-efficient agentic retrieval-augmented generation framework." | ACM Trans. Inf. Syst., 2026 | https://doi.org/10.1145/3818621 |
| [120] | Guoqing Wang, Sunhao Dai, Guangze Ye, Zeyu Gan, Wei Yao, Yong Deng, Xiaofeng Wu, and Zhenzhe Ying. "Information gain-based policy optimization: A simple and effective approach for multi-turn search agents." | ICLR, vol. 2026, pp. 104502–104529 | proceedings.iclr.cc PDF aadaedf7fc275bf68ad217bf1b38626e |

## Surveys ([121]–[135])
**Covers:** references [121]–[135]

| # | Cited work | Year | Identifier |
|---|---|---|---|
| [121] | Huayang Li et al. "A survey on retrieval-augmented text generation" | 2022 | arXiv:2202.01110 |
| [122] | Wenqi Fan et al. "A survey on rag meeting llms: Towards retrieval-augmented large language models" | 2024 | arXiv:2405.06211 |
| [123] | Yunfan Gao et al. "Retrieval-augmented generation for large language models: A survey" | 2024 | arXiv:2312.10997 |
| [124] | Chaitanya Sharma. "Retrieval-augmented generation: A comprehensive survey of architectures, enhancements, and robustness frontiers" | 2025 | arXiv:2506.00054 |
| [125] | Mingyue Cheng et al. "A survey on knowledge-oriented retrieval-augmented generation" | 2025 | arXiv:2503.10677 |
| [126] | Shangyu Wu et al. "Retrieval-augmented generation for natural language processing: A survey" | 2026 | arXiv:2407.13193 |
| [127] | Yizheng Huang and Jimmy Xiangji Huang. "A survey on retrieval-augmented text generation for large language models" | ACM Computing Surveys, 2026 | http://dx.doi.org/10.1145/3805774 |
| [128] | Boci Peng et al. "Graph retrieval-augmented generation: A survey" | ACM TOIS, 2025 | http://dx.doi.org/10.1145/3777378 |
| [129] | Qinggang Zhang et al. "A survey of graph retrieval-augmented generation for customized large language models" | 2025 | arXiv:2501.13958 |
| [130] | Aditi Singh et al. "Agentic retrieval-augmented generation: A survey on agentic rag" | 2026 | arXiv:2501.09136 |
| [131] | Saroj Mishra et al. "Sok: Agentic retrieval-augmented generation (rag): Taxonomy, architectures, evaluation, and research directions" | 2026 | arXiv:2603.07379 |
| [132] | Hao Yu et al. "Evaluation of retrieval-augmented generation: A survey" | 2024 | arXiv:2405.07437 |
| [133] | Bo Ni et al. "Towards trustworthy retrieval augmented generation for large language models: A survey" | ACM Computing Surveys, 2026 | http://dx.doi.org/10.1145/3837074 |
| [134] | Lang Mei et al. "A survey of multimodal retrieval-augmented generation" | 2025 | arXiv:2504.08748 |
| [135] | Penghao Zhao et al. "Retrieval-augmented generation for ai-generated content: A survey" | Data Science and Engineering, 2026 | http://dx.doi.org/10.1007/s41019-025-00335-5 |

## Evaluation and benchmarks ([136]–[147])
**Covers:** references [136]–[147]

| # | Cited work | Venue / detail |
|---|---|---|
| [136] | Dongyu Ru et al. "RAGChecker: A Fine-grained Framework for Diagnosing Retrieval-Augmented Generation" | NeurIPS, vol. 37, pp. 21999–22027, 2024; DOI 10.52202/079017-0692 |
| [137] | Zijian Chen et al. "BrowseComp-Plus: A Fair and Disentangled Evaluation Benchmark for Deep Search Agents" | ACL 2026 (Vol. 1: Long Papers), pp. 22349–22370; ACL Anthology 2026.acl-long.1023 |
| [138] | Tom Kwiatkowski et al. "Natural questions: A benchmark for question answering research" | TACL 7:452–466, 2019 |
| [139] | Mandar Joshi et al. "TriviaQA: A large scale distantly supervised challenge dataset for reading comprehension" | ACL 2017 (Vol. 1: Long Papers), pp. 1601–1611 |
| [140] | Zhilin Yang et al. "HotpotQA: A Dataset for Diverse, Explainable Multi-hop Question Answering" | EMNLP 2018, pp. 2369–2380 |
| [141] | Xanh Ho et al. "Constructing a multi-hop QA dataset for comprehensive evaluation of reasoning steps" | COLING 2020, pp. 6609–6625 |
| [142] | Tomáš Kočiský et al. "The NarrativeQA reading comprehension challenge" | TACL 6:317–328, 2018 |
| [143] | Yushi Bai et al. "LongBench: A bilingual, multitask benchmark for long context understanding" | ACL 2024 (Vol. 1: Long Papers), pp. 3119–3137 |
| [144] | Tianyu Gao et al. "Enabling large language models to generate text with citations" | EMNLP 2023, pp. 6465–6488 |
| [145] | Nandan Thakur et al. "BEIR: A heterogeneous benchmark for zero-shot evaluation of information retrieval models" | ICLR, 2022 |
| [146] | Shahul Es et al. "RAGAs: Automated Evaluation of Retrieval Augmented Generation" | EACL 2024 System Demonstrations, pp. 150–158 |
| [147] | Harsh Trivedi et al. "MuSiQue: Multihop Questions via Single-hop Question Composition" | TACL 10:539–554, 2022 |
