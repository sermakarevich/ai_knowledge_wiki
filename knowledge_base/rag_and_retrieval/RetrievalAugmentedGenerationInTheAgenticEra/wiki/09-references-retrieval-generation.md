[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Retrieval and Generation References ([43]–[80])
**In one sentence:** This chunk is a bibliography span (references [43]–[80], pages 25–28) listing cited retrieval, reranking, and post-retrieval works, with no argument or findings of its own.
## Key points
- The chunk contains only reference entries [43]–[80] from pages 25–28, giving authors, titles, venues/years, and URLs — no claims, numbers, or mechanisms beyond the citations themselves.
- Query-side entries include RQ-RAG ([43], Chan et al., First Conference on Language Modeling, 2024) on refining queries, and UniRAG ([44], Li et al., ACL 2025) on unified query understanding.
- Retriever entries include BM25/probabilistic relevance ([45], Robertson and Zaragoza, 2009), DPR ([46], Karpukhin et al., EMNLP 2020), ColBERT late interaction ([47], Khattab and Zaharia, SIGIR 2020), and sparse/dense/attentional representations ([50], Luan et al., TACL 2021).
- Retrieval-practice entries include augmentation-adapted retrievers ([48], Yu et al., ACL 2023), Multi-Head RAG ([49], Besta et al., 2026), best practices in RAG ([51], Wang et al., EMNLP 2024), and reciprocal rank fusion ([52], Cormack et al., SIGIR 2009).
- Reranking entries run from taxonomy-guided reasoning ([53], Sun et al., 2026) and executable multi-hop reasoning ([54], Sun et al., 2026) through Re2G ([55], Glass et al., NAACL 2022), list-aware reranking-truncation ([56], Xu et al., WebConf 2024), LLM-as-reranker studies ([57]–[58]), ChunkRAG filtering ([59], Singh et al., 2025), RankRAG ([60], Yu et al., NeurIPS 2024), DynamicRAG ([62], Sun et al., NeurIPS 2025), embedding-based reranker ([63], Yuan et al., ICLR 2026), and CoRank ([64], Tian et al., KDD 2026).
- Context-use entries include selection/extraction, filtering, compression, and structurization: Select-and-Extract ([65], Tang and Han, 2026), learning to filter context ([66], Wang et al., 2023), PRCA adapter ([67], Yang et al., EMNLP 2023), token elimination ([68], Berchansky et al., EMNLP 2023), RECOMP ([69], Xu et al., ICLR 2024), Provence pruning ([70], Chirkova et al., ICLR 2025), corrective RAG ([71], Yan et al., 2024), StructRAG ([72], Li et al., ICLR 2025), DTCRS tree summarization ([73], Luo et al., ACL 2025), hierarchical refinement ([74], Jin et al., ACL 2025), structure-augmented reasoning ([75], Parekh et al., 2026), RAS retrieval-and-structuring ([76], Jiang et al., ICLR 2026), SLIDERS evidence synthesis ([77], Joshi et al., 2026), and influence-guided selection ([78], Deng et al., NeurIPS 2025).
- The span closes with in-context RALMs ([79], Ram et al., TACL 2023) and RA-DIT dual instruction tuning ([80], Lin et al., ICLR 2024).
---
## Reference entries [43]–[52]: query work, retrievers, and fusion
**Covers:** refs [43]–[52], pp. 25–26

| Ref | Cited work (verbatim title/authors) | Venue, year |
|-----|--------------------------------------|-------------|
| [43] | Chi-Min Chan, Chunpu Xu, Ruibin Yuan, Hongyin Luo, Wei Xue, Yike Guo, and Jie Fu. "RQ-RAG: Learning to refine queries for retrieval augmented generation." | First Conference on Language Modeling, 2024. URL https://openreview.net/forum?id=tzE7VqsaJ4. |
| [44] | Rui Li, Liyang He, Qi Liu, Zheng Zhang, Heng Yu, Yuyang Ye, Linbo Zhu, and Yu Su. "UniRAG: Unified query understanding method for retrieval augmented generation." | Proc. 63rd ACL (Vol. 1: Long Papers), 2025. URL https://aclanthology.org/2025.acl-long.693/. |
| [45] | Stephen Robertson and Hugo Zaragoza. "The probabilistic relevance framework: BM25 and beyond." | Foundations and Trends in Information Retrieval, 2009. URL http://dx.doi.org/10.1561/1500000019. |
| [46] | Vladimir Karpukhin, Barlas Oguz, Sewon Min, Patrick Lewis, Ledell Wu, Sergey Edunov, Danqi Chen, and Wen-tau Yih. "Dense passage retrieval for open-domain question answering." | Proc. EMNLP 2020. URL https://aclanthology.org/2020.emnlp-main.550/. |
| [47] | Omar Khattab and Matei Zaharia. "Colbert: Efficient and effective passage search via contextualized late interaction over bert." | Proc. 43rd ACM SIGIR, 2020. URL http://dx.doi.org/10.1145/3397271.3401075. |
| [48] | Zichun Yu, Chenyan Xiong, Shi Yu, and Zhiyuan Liu. "Augmentation-adapted retriever improves generalization of language models as generic plug-in." | Proc. 61st ACL (Vol. 1: Long Papers), 2023. URL https://aclanthology.org/2023.acl-long.136/. |
| [49] | Maciej Besta et al. "Multi-head rag: Solving multi-aspect problems with llms" | 2026. URL https://arxiv.org/abs/2406.05085. |
| [50] | Yi Luan, Jacob Eisenstein, Kristina Toutanova, and Michael Collins. "Sparse, dense, and attentional representations for text retrieval." | TACL, 2021. URL https://aclanthology.org/2021.tacl-1.20/. |
| [51] | Xiaohua Wang et al. "Searching for best practices in retrieval-augmented generation." | Proc. EMNLP 2024. URL https://aclanthology.org/2024.emnlp-main.981/. |
| [52] | Gordon V. Cormack, Charles L. A. Clarke, and Stefan Buettcher. "Reciprocal rank fusion outperforms condorcet and individual rank learning methods." | Proc. 32nd ACM SIGIR, 2009. URL https://doi.org/10.1145/1571941.1572114. |

## Reference entries [53]–[64]: reasoning, rerank, and rank-aware generation
**Covers:** refs [53]–[64], pp. 26–27

| Ref | Cited work (verbatim title/authors) | Venue, year |
|-----|--------------------------------------|-------------|
| [53] | Jiashuo Sun, Yixuan Xie, Jimeng Shi, Shaowen Wang, and Jiawei Han. "Tasr-rag: Taxonomy-guided structured reasoning for retrieval-augmented generation" | 2026. URL https://arxiv.org/abs/2603.09341. |
| [54] | Jiashuo Sun et al. "Retrieval is cheap, show me the code: Executable multi-hop reasoning for retrieval-augmented generation" | 2026. URL https://arxiv.org/abs/2605.12975. |
| [55] | Michael Glass et al. "Re2G: Retrieve, rerank, generate." | Proc. NAACL-HLT 2022. URL https://aclanthology.org/2022.naacl-main.194/. |
| [56] | Shicheng Xu et al. "List-aware reranking-truncation joint model for search and retrieval-augmented generation." | Proc. ACM Web Conference 2024. URL http://dx.doi.org/10.1145/3589334.3645336. |
| [57] | Weiwei Sun et al. "Is ChatGPT good at search? investigating large language models as re-ranking agents." | Proc. EMNLP 2023. URL https://aclanthology.org/2023.emnlp-main.923/. |
| [58] | Zhen Qin et al. "Large language models are effective text rankers with pairwise ranking prompting." | Findings of ACL: NAACL 2024. URL https://aclanthology.org/2024.findings-naacl.97/. |
| [59] | Ishneet Sukhvinder Singh et al. "Chunkrag: Novel llm-chunk filtering method for rag systems" | 2025. URL https://arxiv.org/abs/2410.19572. |
| [60] | Yue Yu et al. "Rankrag: Unifying context ranking with retrieval-augmented generation in llms." | NeurIPS 2024. |
| [61] | Yun Zhu et al. "Accelerating inference of retrieval-augmented generation via sparse context selection." | ICLR 2025. URL https://openreview.net/forum?id=HE6pJoNnFp. |
| [62] | Jiashuo Sun et al. "DynamicRAG: Leveraging outputs of large language model as feedback for dynamic reranking in retrieval-augmented generation." | NeurIPS 2025. URL https://openreview.net/forum?id=NuCtKoflsV. |
| [63] | Ye Yuan, Mohammad Amin Shabani, and Siqi Liu. "Embedding-based context-aware reranker." | ICLR 2026. URL https://openreview.net/forum?id=OBMcxeSK5U. |
| [64] | Runchu Tian et al. "Corank: Llm-based compact reranking with document features for scientific retrieval." | Proc. 32nd ACM SIGKDD V.2, 2026. URL https://doi.org/10.1145/3770855.3818844. |

## Reference entries [65]–[80]: filtering, compression, structurization, and tuning
**Covers:** refs [65]–[80], pp. 27–28

| Ref | Cited work (verbatim title/authors) | Venue, year |
|-----|--------------------------------------|-------------|
| [65] | Chenming Tang and Jiawei Han. "Select-and-extract: A lightweight plugin for retrieval-augmented generation" | 2026. URL https://arxiv.org/abs/2608.00658. |
| [66] | Zhiruo Wang et al. "Learning to filter context for retrieval-augmented generation" | 2023. URL https://arxiv.org/abs/2311.08377. |
| [67] | Haoyan Yang et al. "PRCA: Fitting black-box large language models for retrieval question answering via pluggable reward-driven contextual adapter." | Proc. EMNLP 2023. URL https://aclanthology.org/2023.emnlp-main.326/. |
| [68] | Moshe Berchansky et al. "Optimizing retrieval-augmented reader models via token elimination." | Proc. EMNLP 2023. URL https://aclanthology.org/2023.emnlp-main.93/. |
| [69] | Fangyuan Xu, Weijia Shi, and Eunsol Choi. "RECOMP: Improving retrieval-augmented LMs with context compression and selective augmentation." | ICLR 2024. URL https://openreview.net/forum?id=mlJLVigNHp. |
| [70] | Nadezhda Chirkova et al. "Provence: efficient and robust context pruning for retrieval-augmented generation." | ICLR 2025. URL https://openreview.net/forum?id=TDy5Ih78b4. |
| [71] | Shi-Qi Yan, Jia-Chen Gu, Yun Zhu, and Zhen-Hua Ling. "Corrective retrieval augmented generation" | 2024. URL https://arxiv.org/abs/2401.15884. |
| [72] | Zhuoqun Li et al. "StructRAG: Boosting knowledge intensive reasoning of LLMs via inference-time hybrid information structurization." | ICLR 2025. URL https://openreview.net/forum?id=GhexuBLxbO. |
| [73] | Guanran Luo et al. "DTCRS: Dynamic tree construction for recursive summarization." | Proc. 63rd ACL (Vol. 1: Long Papers), 2025. URL https://aclanthology.org/2025.acl-long.536/. |
| [74] | Jiajie Jin et al. "Hierarchical document refinement for long-context retrieval-augmented generation." | Proc. 63rd ACL (Vol. 1: Long Papers), 2025. URL https://aclanthology.org/2025.acl-long.176/. |
| [75] | Jash Rajesh Parekh, Pengcheng Jiang, and Jiawei Han. "Structure-augmented reasoning generation" | 2026. URL https://arxiv.org/abs/2506.08364. |
| [76] | Pengcheng Jiang et al. "RAS: Retrieval-and-structuring for knowledge-intensive LLM generation." | ICLR 2026. URL https://openreview.net/forum?id=fqqmeg61yd. |
| [77] | Harshit Joshi et al. "Sliders: Systematic reviews via automated evidence synthesis and reconciliation" | 2026. URL https://arxiv.org/abs/2604.22294. |
| [78] | Jiale Deng et al. "Influence guided context selection for effective retrieval-augmented generation." | NeurIPS 2025. |
| [79] | Ori Ram et al. "In-context retrieval-augmented language models." | TACL, 2023. URL https://aclanthology.org/2023.tacl-1.75/. |
| [80] | Xi Victoria Lin et al. "RA-DIT: Retrieval-augmented dual instruction tuning." | ICLR 2024. URL https://openreview.net/forum?id=22OTbutug9. |
