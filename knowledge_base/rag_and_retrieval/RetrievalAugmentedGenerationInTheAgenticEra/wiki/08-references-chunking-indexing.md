[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References: Chunking and Early Indexing Methods
**In one sentence:** This batch lists references [5]–[42] on chunking, document expansion, hierarchical/tree retrieval, graph-based retrieval, and adaptive/query-rewriting methods cited by the survey.
## Key points
- Reference [5] is "Late chunking: Contextual chunk embeddings using long-context embedding models" by Michael Günther, Isabelle Mohr, Daniel James Williams, Bo Wang, and Han Xiao (2025).
- References [6]–[8] cover text segmentation for RAG: LumberChunker for long-form narrative segmentation (EMNLP 2024 Findings), Meta-chunking via logical perception (2025), and MoC mixtures of chunking learners (ACL 2025 long paper).
- References [9]–[11] cover pre-retrieval document handling: document expansion by query prediction (2019), question-based retrieval with atomic units for enterprise RAG (FEVER 2024), and interactive reading beyond context limits (2023).
- References [12]–[16] cover hierarchical and discourse-aware retrieval: RAPTOR recursive tree retrieval (ICLR 2024), TreeRAG hierarchical storage (ACL 2025 Findings), DiscoRAG discourse-aware agent (LREC 2026), discourse-aware hierarchical retrieval (ACL 2026 long paper), and SproutRAG attention-guided tree search (2026).
- References [17]–[30] cover graph-structured retrieval: GraphRAG query-focused summarization (2025), HippoRAG neuro-inspired memory (NeurIPS 2024), LightRAG (EMNLP 2025 Findings), AutoGraph-R1 RL graph construction (ACL 2026), MiniRAG (2025), T-retriever tree-based retrieval for textual graphs (AAAI 2026), LinearRAG (ICLR 2026), token co-occurrence graphs (2026), HypergraphRAG (NeurIPS 2025), PropRAG proposition paths (EMNLP 2025), OG-RAG ontology-grounded RAG (EMNLP 2025), and Multicube-RAG for multi-hop QA (2026).
- References [31]–[36] cover adaptive retrieval: self-knowledge guided retrieval (EMNLP 2023 Findings), Rowen adaptive RAG for hallucination mitigation (SIGIR-AP 2025), Adaptive-RAG by question complexity (NAACL 2024 long paper), RagRouter routing to multiple RALMs (2025), unified active retrieval (EMNLP 2024 Findings), and balancing accuracy and cost with user control (2025).
- References [37]–[42] cover composing retrieval with LMs and query reformulation: Demonstrate-Search-Predict DSP (2023), query expansion by prompting LLMs (2023), HyDE precise zero-shot dense retrieval (ACL 2023 long paper), Query2doc expansion (EMNLP 2023), query rewriting in retrieval-augmented LMs (EMNLP 2023), and GAR-meets-RAG for zero-shot retrieval (2023).
---
## Chunking methods [5]–[8]
**Covers:** Refs [5]–[8], pp. 22

| # | Verbatim title | Authors | Year / Venue |
|---|---|---|---|
| [5] | "Late chunking: Contextual chunk embeddings using long-context embedding models" | Michael Günther, Isabelle Mohr, Daniel James Williams, Bo Wang, and Han Xiao | 2025, https://arxiv.org/abs/2409.04701 |
| [6] | "LumberChunker: Long-form narrative document segmentation" | André V. Duarte, João DS Marques, Miguel Graça, Miguel Freire, Lei Li, and Arlindo L. Oliveira | 2024, Findings of EMNLP 2024 |
| [7] | "Meta-chunking: Learning text segmentation and semantic completion via logical perception" | Jihao Zhao, Zhiyuan Ji, Yuchen Feng, Pengnian Qi, Simin Niu, Bo Tang, Feiyu Xiong, and Zhiyu Li | 2025, https://arxiv.org/abs/2410.12788 |
| [8] | "MoC: Mixtures of text chunking learners for retrieval-augmented generation system" | Jihao Zhao, Zhiyuan Ji, Zhaoxin Fan, Hanyu Wang, Simin Niu, Bo Tang, Feiyu Xiong, and Zhiyu Li | 2025, ACL Vol. 1 Long Papers |

## Document expansion and units [9]–[11]
**Covers:** Refs [9]–[11], pp. 22–23

| # | Verbatim title | Authors | Year / Venue |
|---|---|---|---|
| [9] | "Document expansion by query prediction" | Rodrigo Nogueira, Wei Yang, Jimmy Lin, and Kyunghyun Cho | 2019, https://arxiv.org/abs/1904.08375 |
| [10] | "Question-based retrieval using atomic units for enterprise RAG" | Vatsal Raina and Mark Gales | 2024, FEVER workshop |
| [11] | "Walking down the memory maze: Beyond context limit through interactive reading" | Howard Chen, Ramakanth Pasunuru, Jason Weston, and Asli Celikyilmaz | 2023, https://arxiv.org/abs/2310.05029 |

## Hierarchical, tree, and discourse-aware retrieval [12]–[16]
**Covers:** Refs [12]–[16], p. 23

| # | Verbatim title | Authors | Year / Venue |
|---|---|---|---|
| [12] | "RAPTOR: Recursive abstractive processing for tree-organized retrieval" | Parth Sarthi, Salman Abdullah, Aditi Tuli, Shubh Khanna, Anna Goldie, and Christopher D Manning | 2024, ICLR |
| [13] | "TreeRAG: Unleashing the power of hierarchical storage for enhanced knowledge retrieval in long documents" | Wenyu Tao, Xiaofen Xing, Yirong Chen, Linyi Huang, and Xiangmin Xu | 2025, Findings of ACL 2025 |
| [14] | "Discorag: A discourse-aware agent for query-based summarization of long documents" | Alexander Chernyavskiy, Lidiia Ostyakova, and Dmitry Ilvovsky | 2026, LREC |
| [15] | "Beyond chunking: Discourse-aware hierarchical retrieval for long document question answering" | Huiyao Chen, Yi Yang, Yinghui Li, Meishan Zhang, Baotian Hu, and Min Zhang | 2026, ACL Vol. 1 Long Papers |
| [16] | "Sproutrag: Attention-guided tree search with progressive embeddings for long-document rag" | Amirhossein Abaskohi, Issam H. Laradji, Peter West, and Giuseppe Carenini | 2026, https://arxiv.org/abs/2606.18381 |

## Graph-structured retrieval [17]–[30]
**Covers:** Refs [17]–[30], pp. 23–24

| # | Verbatim title | Authors | Year / Venue |
|---|---|---|---|
| [17] | "From local to global: A graph rag approach to query-focused summarization" | Darren Edge, Ha Trinh, Newman Cheng, Joshua Bradley, Alex Chao, Apurva Mody, Steven Truitt, Dasha Metropolitansky, Robert Osazuwa Ness, and Jonathan Larson | 2025, https://arxiv.org/abs/2404.16130 |
| [18] | "Hipporag: Neurobiologically inspired long-term memory for large language models" | Bernal Jiménez Gutiérrez, Yiheng Shu, Yu Gu, Michihiro Yasunaga, and Yu Su | 2024, NeurIPS |
| [19] | "LightRAG: Simple and fast retrieval-augmented generation" | Zirui Guo, Lianghao Xia, Yanhua Yu, Tu Ao, and Chao Huang | 2025, Findings of EMNLP 2025 |
| [20] | "AutoGraph-r1: End-to-end reinforcement learning for knowledge graph construction" | Hong Ting Tsang, Jiaxin Bai, Haoyu Huang, Qiao Xiao, Tianshi Zheng, Baixuan Xu, Shujie Liu, and Yangqiu Song | 2026, ACL Vol. 1 Long Papers |
| [21] | "Simple is effective: The roles of graphs and large language models in knowledge-graph-based retrieval-augmented generation" | Mufei Li, Siqi Miao, and Pan Li | 2025, ICLR |
| [22] | "Minirag: Towards extremely simple retrieval-augmented generation" | Tianyu Fan, Jingyuan Wang, Xubin Ren, and Chao Huang | 2025, https://arxiv.org/abs/2501.06713 |
| [23] | "Knowledge graph-augmented language models for knowledge-grounded dialogue generation" | Minki Kang, Jin Myung Kwak, Jinheon Baek, and Sung Ju Hwang | 2023, https://arxiv.org/abs/2305.18846 |
| [24] | "T-retriever: Tree-based hierarchical retrieval augmented generation for textual graphs" | Chunyu Wei, Huaiyu Qin, Siyuan He, Yunhai Wang, and Yueguo Chen | 2026, AAAI |
| [25] | "Linearrag: Linear graph retrieval augmented generation on large-scale corpora" | Luyao Zhuang, Shengyuan Chen, Yilin Xiao, Huachi Zhou, Yujing Zhang, Hao Chen, Qinggang Zhang, and Xiao Huang | 2026, ICLR |
| [26] | "Efficient retrieval-augmented generation via token co-occurrence graphs" | Gianluca Bonifazi, Christopher Buratti, Michele Marchetti, Federica Parlapiano, Giulia Quaglieri, Davide Traini, Domenico Ursino, and Luca Virgili | 2026, https://arxiv.org/abs/2606.30093 |
| [27] | "HypergraphRAG: Retrieval-augmented generation via hypergraph-structured knowledge representation" | Haoran Luo, Haihong E, Guanting Chen, Yandan Zheng, Xiaobao Wu, Yikai Guo, Qika Lin, Yu Feng, Zemin Kuang, Meina Song, Yifan Zhu, and Anh Tuan Luu | 2025, NeurIPS |
| [28] | "PropRAG: Guiding retrieval with beam search over proposition paths" | Jingjin Wang and Jiawei Han | 2025, EMNLP |
| [29] | "OG-RAG: Ontology-grounded retrieval-augmented generation for large language models" | Kartik Sharma, Peeyush Kumar, and Yunqing Li | 2025, EMNLP |
| [30] | "Multicube-rag for multi-hop question answering" | Jimeng Shi, Wei Hu, Runchu Tian, Bowen Jin, Wonbin Kweon, SeongKu Kang, Yunfan Kang, Dingqi Ye, Sizhe Zhou, Shaowen Wang, and Jiawei Han | 2026, https://arxiv.org/abs/2602.15898 |

## Adaptive retrieval and query reformulation [31]–[42]
**Covers:** Refs [31]–[42], pp. 24–25

| # | Verbatim title | Authors | Year / Venue |
|---|---|---|---|
| [31] | "Self-knowledge guided retrieval augmentation for large language models" | Yile Wang, Peng Li, Maosong Sun, and Yang Liu | 2023, Findings of EMNLP 2023 |
| [32] | "Rowen: Adaptive retrieval-augmented generation for hallucination mitigation in llms" | Hanxing Ding, Liang Pang, Zihao Wei, Huawei Shen, and Xueqi Cheng | 2025, SIGIR-AP |
| [33] | "Adaptive-RAG: Learning to adapt retrieval-augmented large language models through question complexity" | Soyeong Jeong, Jinheon Baek, Sukmin Cho, Sung Ju Hwang, and Jong Park | 2024, NAACL Vol. 1 Long Papers |
| [34] | "Ragrouter: Learning to route queries to multiple retrieval-augmented language models" | Jiarui Zhang, Xiangyu Liu, Yong Hu, Chaoyue Niu, Fan Wu, and Guihai Chen | 2025, https://arxiv.org/abs/2505.23052 |
| [35] | "Unified active retrieval for retrieval augmented generation" | Qinyuan Cheng, Xiaonan Li, Shimin Li, Qin Zhu, Zhangyue Yin, Yunfan Shao, Linyang Li, Tianxiang Sun, Hang Yan, and Xipeng Qiu | 2024, Findings of EMNLP 2024 |
| [36] | "Fast or better? balancing accuracy and cost in retrieval-augmented generation with flexible user control" | Jinyan Su, Jennifer Healey, Preslav Nakov, and Claire Cardie | 2025, https://arxiv.org/abs/2502.12145 |
| [37] | "Demonstrate-search-predict: Composing retrieval and language models for knowledge-intensive nlp" | Omar Khattab, Keshav Santhanam, Xiang Lisa Li, David Hall, Percy Liang, Christopher Potts, and Matei Zaharia | 2023, https://arxiv.org/abs/2212.14024 |
| [38] | "Query expansion by prompting large language models" | Rolf Jagerman, Honglei Zhuang, Zhen Qin, Xuanhui Wang, and Michael Bendersky | 2023, https://arxiv.org/abs/2305.03653 |
| [39] | "Precise zero-shot dense retrieval without relevance labels" | Luyu Gao, Xueguang Ma, Jimmy Lin, and Jamie Callan | 2023, ACL Vol. 1 Long Papers |
| [40] | "Query2doc: Query expansion with large language models" | Liang Wang, Nan Yang, and Furu Wei | 2023, EMNLP |
| [41] | "Query rewriting in retrieval-augmented large language models" | Xinbei Ma, Yeyun Gong, Pengcheng He, Hai Zhao, and Nan Duan | 2023, EMNLP |
| [42] | "Gar-meets-rag paradigm for zero-shot information retrieval" | Daman Arora, Anush Kini, Sayak Ray Chowdhury, Nagarajan Natarajan, Gaurav Sinha, and Amit Sharma | 2023, https://arxiv.org/abs/2310.20158 |
