[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References and Related Work
**In one sentence:** This chunk lists references [16]–[32] grounding the benchmark in multi-hop, multimodal document, and GraphRAG literature, and opens the appendix by defining its structure and reporting baseline indexing/retrieval configurations with per-document efficiency and graph-size statistics.
## Key points
- References [16]–[32] span multi-hop QA (HotpotQA, MuSiQue, MultiHop-RAG), multimodal document benchmarks (MultimodalQA, DocBench, UniDoc-Bench, Real-MM-RAG, VisRAG), and GraphRAG systems/analyses (Raptor, Think-on-Graph, When to use graphs in RAG, In-depth analysis of graph-based RAG).
- The appendix overview defines four sections: A (baseline configuration and efficiency), B (evaluation metrics and topology-aware step coverage), C (fine-grained synthesis-pattern results), D (limitations), and E (license/data-use and MMDocIR relation).
- All systems are indexed independently at document level using official/framework-default pipelines unless explicitly specified; text-only GraphRAG uses layout-grounded text chunks, VisRAG indexes page images, and multimodal GraphRAG indexes textual, tabular, and visual layout units natively.
- Table 4 standardizes only document input, model backend, and retrieval settings: LightRAG/HippoRAG/MS-GraphRAG use Qwen3-30B-A3B-Instruct + Qwen3-Embedding-8B with top-k=3, while VisRAG/RAG-Anything/MegaRAG use Qwen3-VL-30B-A3B-Instruct (VisRAG with VisRAG-Ret, top-3 pages; MegaRAG chunk top-k=6, reranking disabled).
- Table 5 reports per-document (201-document denominator) runtime, LLM calls/tokens, and graph size: RAG-Anything is largest/most token-heavy (1542.71 entities, 2786.12 relationships, 2470006.99 prompt tokens/doc), and LightRAG/MS-GraphRAG show high indexing cost (2347.73 and 1942.94 s/doc) versus HippoRAG (117.95 s/doc) and VisRAG (2.94 s/doc indexing, no entity-relation graph).
- MegaRAG builds a smaller multimodal graph (804.59 entities, 1142.22 relationships, 45.55 chunks/doc) but has the highest retrieval cost (335.84 s/doc) due to its multimodal graph and page-level retrieval, while VisRAG has lowest indexing/retrieval cost but exposes no fine-grained graph statistics.
- Efficiency is split into indexing versus retrieval+generation because GraphRAG moves entity, relationship, community, and multimodal-graph construction offline; missing Table 5 entries mean not applicable or not recorded.
---
## References [16]–[32]
**Covers:** References [16]–[32], pp. 11–12

| # | Citation as in chunk |
|---|----------------------|
| [16] | Jiwon Park, Seohyun Pyeon, Jinwoo Kim, Rina Carines Cabal, Yihao Ding, and Soyeon Caren Han. Dochop-qa: Towards multi-hop reasoning over multimodal document collections. arXiv preprint arXiv:2508.15851, 2025. |
| [17] | Xiangyu Peng, Can Qin, Zeyuan Chen, Ran Xu, Caiming Xiong, and Chien-Sheng Wu. Unidoc-bench: A unified benchmark for document-centric multimodal rag. arXiv preprint arXiv:2510.03663, 2025. |
| [18] | Parth Sarthi, Salman Abdullah, Aditi Tuli, Shubh Khanna, Anna Goldie, and Christopher D Manning. Raptor: Recursive abstractive processing for tree-organized retrieval. In The Twelfth International Conference on Learning Representations, 2024. |
| [19] | Jiashuo Sun, Chengjin Xu, Lumingyuan Tang, Saizhuo Wang, Chen Lin, Yeyun Gong, Lionel Ni, Heung-Yeung Shum, and Jian Guo. Think-on-graph: Deep and responsible reasoning of large language model on knowledge graph. In The Twelfth International Conference on Learning Representations. |
| [20] | Alon Talmor, Ori Yoran, Amnon Catav, Dan Lahav, Yizhong Wang, Akari Asai, Gabriel Ilharco, Hannaneh Hajishirzi, and Jonathan Berant. Multimodalqa: Complex question answering over text, tables and images. In International Conference on Learning Representations, 2021. |
| [21] | Yixuan Tang and Yi Yang. Multihop-rag: Benchmarking retrieval-augmented generation for multi-hop queries. In First Conference on Language Modeling. |
| [22] | Rubèn Tito, Dimosthenis Karatzas, and Ernest Valveny. Hierarchical multimodal transformers for multipage docvqa. Pattern Recognition, 144:109834, 2023. |
| [23] | Harsh Trivedi, Niranjan Balasubramanian, Tushar Khot, and Ashish Sabharwal. Musique: Multihop questions via single-hop question composition. Transactions of the Association for Computational Linguistics, 10:539–554, 2022. doi: 10.1162/tacl_a_00475. |
| [24] | Navve Wasserman, Roi Pony, Oshri Naparstek, Adi Raz Goldfarb, Eli Schwartz, Udi Barzelay, and Leonid Karlinsky. Real-mm-rag: A real-world multi-modal retrieval benchmark. In Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages 31660–31683, 2025. |
| [25] | Biao Xiang, Soyeon Caren Han, and Yihao Ding. Bridge: Benchmark for multi-hop reasoning in long multimodal documents with grounded evidence. arXiv preprint arXiv:2603.07931, 2026. |
| [26] | Zhishang Xiang, Chuanjie Wu, Qinggang Zhang, Shengyuan Chen, Zijin Hong, Xiao Huang, and Jinsong Su. When to use graphs in rag: A comprehensive analysis for graph retrieval-augmented generation. arXiv preprint arXiv:2506.05690, 2025. |
| [27] | Yuming Yang, Jiang Zhong, Li Jin, Jingwang Huang, Jingpeng Gao, Qing Liu, Yang Bai, Jingyuan Zhang, Rui Jiang, and Kaiwen Wei. Benchmarking multimodal rag through a chart-based document question-answering generation framework. arXiv preprint arXiv:2502.14864, 2025. |
| [28] | Zhilin Yang, Peng Qi, Saizheng Zhang, Yoshua Bengio, William Cohen, Ruslan Salakhutdinov, and Christopher D Manning. Hotpotqa: A dataset for diverse, explainable multi-hop question answering. In Proceedings of the 2018 conference on empirical methods in natural language processing, pages 2369–2380, 2018. |
| [29] | Shi Yu, Chaoyue Tang, Bokai Xu, Junbo Cui, Junhao Ran, Yukun Yan, Zhenghao Liu, Shuo Wang, Xu Han, Zhiyuan Liu, et al. Visrag: Vision-based retrieval-augmented generation on multi-modality documents. In The Thirteenth International Conference on Learning Representations. |
| [30] | Yingli Zhou, Yaodong Su, Youran Sun, Shu Wang, Taotao Wang, Runyuan He, Yongwei Zhang, Sicong Liang, Xilin Liu, Yuchi Ma, et al. In-depth analysis of graph-based rag in a unified framework. arXiv preprint arXiv:2503.04338, 2025. |
| [31] | Fengbin Zhu, Wenqiang Lei, Fuli Feng, Chao Wang, Haozhou Zhang, and Tat-Seng Chua. Towards complex document understanding by discrete reasoning. In Proceedings of the 30th ACM International Conference on Multimedia, pages 4857–4866, 2022. |
| [32] | Anni Zou, Wenhao Yu, Hongming Zhang, Kaixin Ma, Deng Cai, Zhuosheng Zhang, Hai Zhao, and Dong Yu. Docbench: A benchmark for evaluating llm-based document reading systems. In Proceedings of the 4th International Workshop on Knowledge-Augmented Methods for Natural Language Processing, pages 359–373, 2025. |

## Appendix overview
**Covers:** Appendix overview list

Verbatim from chunk:

> "The appendix includes the following sections:"
> "• Appendix A: Reports baseline configuration and efficiency statistics, including indexing parameters, retrieval settings, runtime, token usage, and graph/index size."
> "• Appendix B: Provides additional details about evaluation metrics and topology-aware step coverage."
> "• Appendix C: Provides additional experimental results, including fine-grained synthesis-pattern performance."
> "• Appendix D: Discusses limitations of the benchmark scope, topology coverage, evaluated systems, and indexing cost."
> "• Appendix E: Describes license terms, data use, and the relationship between the upstream MMDocIR assets and the new annotations introduced in this work."

## Appendix A — Baseline configuration and efficiency
**Covers:** Appendix A text; Table 4; Table 5 (header + 6 system rows)

Method verbatim:

> "We use each system's official or framework-default indexing pipeline unless a parameter is explicitly specified in our evaluation wrapper. All systems are indexed independently at the document level."
> "Text-only GraphRAG systems operate on original layout-grounded text chunks, VisRAG indexes page images, and multimodal GraphRAG systems index textual, tabular, and visual layout units through their native multimodal pipelines."
> "Table 5 reports the efficiency and graph-size statistics of the evaluated systems. We separate indexing time from retrieval and generation time because GraphRAG systems often move substantial computation to the offline indexing stage, where entities, relationships, communities, or multimodal graph structures are constructed."
> "Runtime, token usage, and graph statistics are reported per document using the 201-document benchmark denominator. Missing entries indicate that the quantity is either not applicable to the system design or not recorded in the available artifact."

Interpretation verbatim:

> "Text-only GraphRAG systems construct entity-relation graphs from textual chunks, while multimodal GraphRAG systems incur additional indexing and token costs from processing visual and tabular evidence."
> "RAG-Anything produces the largest graph and highest token usage, reflecting its multimodal extension over a LightRAG-style backbone."
> "MegaRAG constructs a smaller multimodal graph but has higher retrieval cost due to its multimodal graph and page-level retrieval process."
> "VisRAG has low indexing and retrieval cost because it indexes page images without constructing an entity-relation graph, but this also means it does not expose fine-grained graph statistics."

### Table 4: Indexing, graph construction, and retrieval configurations
| System | Input unit | Indexing / graph construction | Retrieval configuration | Model / retriever |
|---|---|---|---|---|
| LightRAG | Text layout chunks | Default LightRAG indexing pipeline for constructing a text-derived graph over chunks, entities, and relations | Mixed retrieval mode; top-k = 3 | Qwen3-30B-A3B-Instruct; Qwen3-Embedding-8B |
| HippoRAG | Text layout chunks | Default HippoRAG indexing pipeline over text chunks and its native retrieval graph | Default retrieval; top-k=3 | Qwen3-30B-A3B-Instruct; Qwen3-Embedding-8B |
| MS-GraphRAG | Concatenated text file | Default Microsoft GraphRAG indexing workflow for text-unit chunking, entity and relationship extraction, and community construction | Local search; top-3 entities and top-3 relationships; max context tokens 12000 | Qwen3-30B-A3B-Instruct; Qwen3-Embedding-8B |
| VisRAG | Page images | Default VisRAG page-image indexing using VisRAG-Ret embeddings; no entity-relation graph is constructed. | Cosine page retrieval; top-k = 3 pages. | Qwen3-VL-30B-A3B-Instruct; VisRAG-Ret |
| RAG-Anything | Multimodal layout chunks | Default RAG-Anything multimodal indexing pipeline, with LightRAG as the internal graph backbone and native processing for text, figures, and tables | Mixed retrieval mode; top-k = 3 | Qwen3-VL-30B-A3B-Instruct; Qwen3-VL-Embedding-8B |
| MegaRAG | Page-content JSON | Default MegaRAG multimodal knowledge-graph construction over page-level text, figure, table, and image representations | Mixed retrieval mode; chunk top-k = 6; reranking disabled | Qwen3-VL-30B-A3B-Instruct; Qwen3-VL-Embedding-8B |

Table 4 caption verbatim: "We use each system's default or native indexing and graph-construction pipeline without algorithmic modification, and standardize only the document input, model backend, and retrieval settings needed for fair comparison."

### Table 5: Efficiency and graph-size statistics (per document)
| System | Indexing (s/doc) | Retrieval (s/doc) | Generation (s/doc) | Calls (/doc) | Prompt Tok. (/doc) | Completion Tok. (/doc) | Entities (/doc) | Relationships (/doc) | Chunks (/doc) | Communities (/doc) |
|---|---|---|---|---|---|---|---|---|---|---|
| LightRAG | 2347.73 | 3.81 | 8.94 | 206.43 | 848415.46 | 100313.98 | 847.55 | 865.26 | 116.55 | – |
| HippoRAG | 117.95 | 2.47 | 3.85 | 552.51 | 255395.94 | 56394.44 | 1686.16 | 2108.58 | 266.32 | – |
| MS-GraphRAG | 1942.94 | 50.82 | 11.90 | 531.37 | 909167.87 | 412309.60 | 667.77 | 1004.43 | 94.24 | 115.56 |
| RAG-Anything | 5844.99 | 18.74 | 21.70 | 668.80 | 2470006.99 | 286043.06 | 1542.71 | 2786.12 | 287.04 | – |
| VisRAG | 2.94 | 0.15 | 22.87 | – | – | – | – | – | – | – |
| MegaRAG | 3241.78 | 335.84 | 33.57 | 15.20 | 230093.20 | 5026.03 | 804.59 | 1142.22 | 45.55 | – |

## Appendix B header (in-chunk start)
**Covers:** Appendix B, B.1 metric definitions (first 3 lines in chunk)

> "For each question q, the benchmark provides a gold answer aq , a set of gold evidence units Eq , and a reasoning topology τq ∈ {single, bridge, synthesis}. A system returns an ordered list of retrieved contexts Rq = (r1 , . . . , rK ) and a generated answer âq ."

**Covers:** References [16]–[32], Appendix overview, Appendix A with Tables 4–5, and Appendix B.1 opening definition (chunk 05/08, "11 [16] Jiwon Park, Seohyun Pyeon,").
