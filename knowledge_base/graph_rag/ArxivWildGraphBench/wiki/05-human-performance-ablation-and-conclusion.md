[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References, Dataset Statistics and Per-Domain Results (Culture–Human Activities)
**In one sentence:** This chunk lists the paper's Section 9 references and reports WildGraphBench per-domain question counts (Table 5, 1,197 total) plus per-method QA and summarization scores for the Culture, Geography, Health, History, and Human Activities domains (Tables 6–10).
## Key points
- The chunk contains 17 reference entries, from Chen et al. 2017 (Reading Wikipedia to answer open-domain questions) through Zhuang et al. 2025 (LinearRAG, arXiv:2510.10114), including Edge et al. 2025, Guo et al. 2025, Peng et al. 2024, Qian et al. 2025, and Zhang et al. 2025.
- WildGraphBench totals 1,197 questions: 667 single-fact, 191 multi-fact, and 339 summary (Table 5).
- The largest domains by total are Culture (155), People (154), Health (150), and Human activities (140); the smallest are Nature (28), Mathematics (33), and History (36).
- Multi-fact questions are highly uneven: Culture has 37, Technology 33, People 32, while Nature has 0, History 1, and Mathematics 1.
- In Geography QA average accuracy (Table 7), HippoRAG2 leads at 73.85% (85.37% single-fact, 54.17% multi-fact), ahead of NaiveRAG and LinearRAG (both 60.00%).
- In Health QA average accuracy (Table 8), HippoRAG2 leads at 62.10% (71.05% single-fact, 26.32% multi-fact), ahead of Microsoft GraphRAG (global) at 54.74% and LightRAG (hybrid) at 52.63%.
- In History (Table 9, only 1 multi-fact question), every method except BM25 scores 100.00% multi-fact accuracy, with HippoRAG2 highest average accuracy at 73.08% and LightRAG (hybrid) at 69.23%.
- Summary scores are low throughout: e.g., Culture F1 peaks at 10.62 (BM25) and 9.79 (NaiveRAG); Human Activities summary F1 peaks at 9.71 (Microsoft GraphRAG global); History summary F1 peaks at 5.45 (Microsoft GraphRAG global).
---
## 9 References
**Covers:** Section 9 References, p. 10

- Danqi Chen, Adam Fisch, Jason Weston, and Antoine Bordes. 2017. Reading Wikipedia to answer open-domain questions. In Proceedings of the 55th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages 1870–1879, Vancouver, Canada. Association for Computational Linguistics.
- CircleMind-AI. 2024. Fastgraphrag: High-speed graph-based retrieval-augmented generation. https://github.com/circlemind-ai/fast-graphrag. GitHub repository.
- Darren Edge, Ha Trinh, Newman Cheng, Joshua Bradley, Alex Chao, Apurva Mody, Steven Truitt, Dasha Metropolitan-sky, Robert Osazuwa Ness, and Jonathan Larson. 2025. From local to global: A graph rag approach to query-focused summarization. Preprint, arXiv:2404.16130.
- Zirui Guo, Lianghao Xia, Yanhua Yu, Tu Ao, and Chao Huang. 2025. Lightrag: Simple and fast retrieval-augmented generation. Preprint, arXiv:2410.05779.
- Bernal Jiménez Gutiérrez, Yiheng Shu, Weijian Qi, Sizhe Zhou, and Yu Su. 2025. From rag to memory: Non-parametric continual learning for large language models. Preprint, arXiv:2502.14802.
- Xanh Ho, Anh-Khoa Duong Nguyen, Saku Sugawara, and Akiko Aizawa. 2020. Constructing a multi-hop QA dataset for comprehensive evaluation of reasoning steps. In Proceedings of the 28th International Conference on Computational Linguistics, pages 6609–6625, Barcelona, Spain (Online). International Committee on Computational Linguistics.
- Patrick Lewis, Ethan Perez, Aleksandra Piktus, Fabio Petroni, Vladimir Karpukhin, Naman Goyal, Heinrich Küttler, Mike Lewis, Wen tau Yih, Tim Rocktäschel, Sebastian Riedel, and Douwe Kiela. 2021. Retrieval-augmented generation for knowledge-intensive nlp tasks. Preprint, arXiv:2005.11401.
- Boci Peng, Yun Zhu, Yongchao Liu, Xiaohe Bo, Haizhou Shi, Chuntao Hong, Yan Zhang, and Siliang Tang. 2024. Graph retrieval-augmented generation: A survey. Preprint, arXiv:2408.08921.
- Hongjin Qian, Zheng Liu, Peitian Zhang, Kelong Mao, Defu Lian, Zhicheng Dou, and Tiejun Huang. 2025. Memorag: Boosting long context processing with global memory-enhanced retrieval augmentation. Preprint, arXiv:2409.05591.
- Stephen Robertson and Hugo Zaragoza. 2009. The probabilistic relevance framework: Bm25 and beyond. Foundations and Trends® in Information Retrieval, 3(4):333–389.
- Kurt Shuster, Spencer Poff, Moya Chen, Douwe Kiela, and Jason Weston. 2021. Retrieval augmentation reduces hallucination in conversation. Preprint, arXiv:2104.07567.
- Yixuan Tang and Yi Yang. 2024. Multihop-rag: Benchmarking retrieval-augmented generation for multi-hop queries. Preprint, arXiv:2401.15391.
- Zhishang Xiang, Chuanjie Wu, Qinggang Zhang, Shengyuan Chen, Zijin Hong, Xiao Huang, and Jinsong Su. 2025. When to use graphs in rag: A comprehensive analysis for graph retrieval-augmented generation. Preprint, arXiv:2506.05690.
- Yilin Xiao, Junnan Dong, Chuang Zhou, Su Dong, Qian wen Zhang, Di Yin, Xing Sun, and Xiao Huang. 2025. Graphrag-bench: Challenging domain-specific reasoning for evaluating graph retrieval-augmented generation. Preprint, arXiv:2506.02404.
- Zhilin Yang, Peng Qi, Saizheng Zhang, Yoshua Bengio, William W. Cohen, Ruslan Salakhutdinov, and Christopher D. Manning. 2018. Hotpotqa: A dataset for diverse, explainable multi-hop question answering. Preprint, arXiv:1809.09600.
- Qinggang Zhang, Shengyuan Chen, Yuanchen Bei, Zheng Yuan, Huachi Zhou, Zijin Hong, Hao Chen, Yilin Xiao, Chuang Zhou, Junnan Dong, Yi Chang, and Xiao Huang. 2025. A survey of graph retrieval-augmented generation for customized large language models. Preprint, arXiv:2501.13958.
- Luyao Zhuang, Shengyuan Chen, Yilin Xiao, Huachi Zhou, Yujing Zhang, Hao Chen, Qinggang Zhang, and Xiao Huang. 2025. Linearrag: Linear graph retrieval augmented generation on large-scale corpora. Preprint, arXiv:2510.10114.

## Appendix A — Dataset Statistics by Domain
**Covers:** Appendix A, Table 5: Per-domain question counts in WildGraphBench, p. 10–11

Table 5: Per-domain question counts in WildGraphBench.

| Domain | Single-Fact | Multi-Fact | Summary | Total |
|---|---|---|---|---|
| Culture | 86 | 37 | 32 | 155 |
| Geography | 41 | 24 | 33 | 98 |
| Health | 76 | 19 | 55 | 150 |
| History | 25 | 1 | 10 | 36 |
| Human activities | 83 | 13 | 44 | 140 |
| Mathematics | 21 | 1 | 11 | 33 |
| Nature | 18 | 0 | 10 | 28 |
| People | 77 | 32 | 45 | 154 |
| Philosophy | 46 | 6 | 18 | 70 |
| Religion | 72 | 4 | 30 | 106 |
| Society | 66 | 21 | 27 | 114 |
| Technology | 56 | 33 | 24 | 113 |
| Total | 667 | 191 | 339 | 1,197 |

## Appendix B — Results on every domain (Tables 6–10 in this chunk)
**Covers:** Appendix B, Tables 6–10, pp. 11–12 (Culture, Geography, Health, History, Human Activities)

Table 6: Culture — columns Ave. Acc., Single-fact Acc., Multi-fact Acc., Recall, Precision, F1.

| Method | Ave. Acc. | Single-fact Acc. | Multi-fact Acc. | Recall | Precision | F1 |
|---|---|---|---|---|---|---|
| NaiveRAG | 56.91 | 67.44 | 32.43 | 12.69 | 24.84 | 9.79 |
| BM25 | 28.46 | 33.72 | 16.22 | 14.58 | 24.95 | 10.62 |
| Fast-GraphRAG | 20.32 | 22.09 | 16.22 | 5.73 | 24.64 | 2.48 |
| HippoRAG2 | 51.22 | 62.79 | 24.32 | 11.02 | 19.79 | 6.68 |
| Microsoft GraphRAG (local) | 41.46 | 43.02 | 37.84 | 3.39 | 12.96 | 1.61 |
| Microsoft GraphRAG (global) | 52.04 | 52.33 | 51.35 | 6.77 | 15.54 | 1.80 |
| LightRAG (hybrid) | 46.34 | 52.33 | 32.43 | 14.25 | 21.36 | 6.93 |
| LinearRAG | 29.27 | 32.56 | 21.62 | 4.69 | 25.33 | 4.91 |

Table 7: Geography.

| Method | Ave. Acc. | Single-fact Acc. | Multi-fact Acc. | Recall | Precision | F1 |
|---|---|---|---|---|---|---|
| NaiveRAG | 60.00 | 70.73 | 41.67 | 10.92 | 22.83 | 7.89 |
| BM25 | 35.38 | 43.90 | 20.83 | 6.84 | 14.62 | 4.81 |
| Fast-GraphRAG | 44.62 | 53.66 | 29.17 | 6.00 | 31.52 | 6.29 |
| HippoRAG2 | 73.85 | 85.37 | 54.17 | 8.59 | 18.77 | 6.28 |
| Microsoft GraphRAG (local) | 49.23 | 60.98 | 29.17 | 11.48 | 16.37 | 8.66 |
| Microsoft GraphRAG (global) | 52.31 | 56.10 | 45.83 | 11.36 | 18.68 | 7.54 |
| LightRAG (hybrid) | 58.47 | 60.98 | 54.17 | 15.31 | 22.07 | 9.61 |
| LinearRAG | 60.00 | 65.85 | 50.00 | 5.71 | 38.66 | 5.87 |

Table 8: Health.

| Method | Ave. Acc. | Single-fact Acc. | Multi-fact Acc. | Recall | Precision | F1 |
|---|---|---|---|---|---|---|
| NaiveRAG | 49.47 | 59.21 | 10.53 | 20.34 | 16.01 | 11.15 |
| BM25 | 32.63 | 39.47 | 5.26 | 13.70 | 19.79 | 8.70 |
| Fast-GraphRAG | 31.58 | 36.84 | 10.53 | 10.79 | 17.23 | 6.87 |
| HippoRAG2 | 62.10 | 71.05 | 26.32 | 16.59 | 14.23 | 9.12 |
| Microsoft GraphRAG (local) | 31.58 | 34.21 | 21.05 | 15.60 | 10.53 | 7.01 |
| Microsoft GraphRAG (global) | 54.74 | 60.53 | 31.58 | 20.60 | 12.41 | 10.15 |
| LightRAG (hybrid) | 52.63 | 59.21 | 26.32 | 17.73 | 14.23 | 9.90 |
| LinearRAG | 40.00 | 43.42 | 26.32 | 11.88 | 27.70 | 10.95 |

Table 9: History.

| Method | Ave. Acc. | Single-fact Acc. | Multi-fact Acc. | Recall | Precision | F1 |
|---|---|---|---|---|---|---|
| NaiveRAG | 61.54 | 60.00 | 100.00 | 2.50 | 8.88 | 2.58 |
| BM25 | 34.62 | 36.00 | 0.00 | 2.50 | 23.58 | 2.14 |
| Fast-GraphRAG | 34.62 | 32.00 | 100.00 | 0.00 | 23.35 | 0.00 |
| HippoRAG2 | 73.08 | 72.00 | 100.00 | 3.33 | 8.06 | 2.07 |
| Microsoft GraphRAG (local) | 46.15 | 44.00 | 100.00 | 0.00 | 17.12 | 0.00 |
| Microsoft GraphRAG (global) | 65.38 | 64.00 | 100.00 | 5.00 | 12.53 | 5.45 |
| LightRAG (hybrid) | 69.23 | 68.00 | 100.00 | 0.00 | 12.49 | 0.00 |
| LinearRAG | 46.15 | 44.00 | 100.00 | 0.00 | 29.25 | 0.00 |

Table 10: Human Activities.

| Method | Ave. Acc. | Single-fact Acc. | Multi-fact Acc. | Recall | Precision | F1 |
|---|---|---|---|---|---|---|
| NaiveRAG | 81.25 | 85.54 | 53.85 | 12.60 | 24.20 | 8.09 |
| BM25 | 50.00 | 51.81 | 38.46 | 10.38 | 20.32 | 6.50 |
| Fast-GraphRAG | 36.46 | 37.35 | 30.77 | 6.88 | 20.16 | 5.13 |
| HippoRAG2 | 79.17 | 84.34 | 46.15 | 13.20 | 18.90 | 7.39 |
| Microsoft GraphRAG (local) | 29.17 | 30.12 | 23.08 | 6.99 | 10.74 | 4.41 |
| Microsoft GraphRAG (global) | 59.38 | 61.45 | 46.15 | 15.85 | 19.49 | 9.71 |
| LightRAG (hybrid) | 64.58 | 68.67 | 38.46 | 9.64 | 21.61 | 7.42 |
| LinearRAG | 51.04 | 50.60 | 53.85 | 4.26 | 19.97 | 3.71 |

**Covers:** Section 9 References (p. 10); Appendix A Table 5 (pp. 10–11); Appendix B Tables 6–10 (pp. 11–12). Note: plan.md labels this slug "human performance, top-k ablation, conclusions, limitations, and ethics," but the chunk body supplied contains only the references and appendix tables above; no human-performance, ablation, conclusion, limitation, or ethics claims appear in this chunk.
