> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References Part 1 — RAG Foundations to Self-Critique ([7]–[56])
**In one sentence:** This chunk is the first half of the RAGSmith bibliography, listing references [7] through [56] spanning foundational RAG, retrieval, reranking, multi-hop QA, and attribution/verification methods.
## Key points
- Reference [7] is Lewis et al., "Retrieval-augmented generation for knowledge-intensive NLP tasks," NeurIPS 2020 — the original RAG paper.
- References [8], [16]/[52], [41], [44], and [45] cover dense/sparse retrieval infrastructure: DPR, Sentence-BERT, Contriever, Pyserini, and multi-task retrieval.
- References [9], [10], [11], and [48] cover generative readers and retrieval-augmented pretraining: Fusion-in-Decoder (FiD), DrQA-style reading of Wikipedia, REALM, and in-context RALMs.
- References [12]/[29], [18], [19], [20], [21], [30], [34], and [47] cover ranking and query-side methods: BERT passage reranking, Rocchio feedback, BM25, doc2query expansion, HyDE, MMR diversity reranking, and instruction tuning.
- References [14], [15], [13], [43], [42], [51], [53], and [54] cover vector search and retrieval benchmarks: FAISS (GPU similarity search), HNSW graphs, sparse/dense/attentional representations, BEIR, Mr.TyDi, MIRACL, and XOR-QA.
- References [25], [26], [27], [28], [31], and [24] cover multi-hop and iterative reasoning: HotpotQA, question decomposition/rescoring, QDMR-style decomposition, ReAct, IRCoT interleaved retrieve-reason-retrieve, and REPLUG black-box ensembling.
- References [32], [33], [35], [36], and [37] cover cited and self-correcting generation: GopherCite quoted evidence, AIS attribution framework, RIchES/cascaded constrained decoding, chain-of-verification, and Self-RAG retrieve-generate-critique.
- References [38], [39], and [40] anchor long-context context: Claude 3.5 Sonnet (~200K-token window), Claude Sonnet 4 (~1M-token handling), and a RAG-vs-long-context study with Self-Route hybrid routing.
---
## Foundational RAG and readers ([7]–[11], [48])
**Covers:** pp. 38–39, refs [7]–[11] and p. 41, ref [48]

| # | Citation (verbatim condensed) |
| --- | --- |
| [7] | P. Lewis, E. Perez, A. Piktus, F. Petroni, V. Karpukhin, N. Goyal, H. Küttler, M. Lewis, W.-t. Yih, T. Rocktäschel, S. Riedel, and D. Kiela, "Retrieval-augmented generation for knowledge-intensive nlp tasks," in Advances in Neural Information Processing Systems, 2020. |
| [8] | V. Karpukhin, B. Oguz, S. Min, P. Lewis, L. Wu, S. Edunov, D. Chen, and W.-t. Yih, "Dense passage retrieval for open-domain question answering," in Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP), 2020. |
| [9] | G. Izacard and E. Grave, "Leveraging passage retrieval with generative models for open domain question answering," in Proceedings of the 16th Conference of the European Chapter of the Association for Computational Linguistics (EACL), 2021. Also known as Fusion-in-Decoder (FiD). |
| [10] | D. Chen, A. Fisch, J. Weston, and A. Bordes, "Reading wikipedia to answer open-domain questions," in Proceedings of the 55th Annual Meeting of the Association for Computational Linguistics (ACL), 2017. |
| [11] | K. Guu, K. Lee, Z. Tung, P. Pasupat, and M.-W. Chang, "REALM: Retrieval-augmented language model pre-training," in Proceedings of the 37th International Conference on Machine Learning (ICML), 2020. |
| [48] | O. Ram, Y. Levine, I. Dalmedigos, D. Muhlgay, A. Shashua, K. Leyton-Brown, and Y. Shoham, "In-context retrieval-augmented language models," 2023. |

## Retrieval, ranking, and vector search ([12]–[23], [29]–[30], [41]–[45], [51]–[53])
**Covers:** pp. 38–41, refs [12]–[23], [29]–[30], [41]–[45], [51]–[53]

| # | Citation (verbatim condensed) |
| --- | --- |
| [12] | R. Nogueira and K. Cho, "Passage re-ranking with BERT," in Proceedings of the 2019 Conference of the North American Chapter of the Association for Computational Linguistics (NAACL) Deep Learning Approaches for Low-Resource NLP Workshop, 2019. |
| [13] | Y. Luan, J. Eisenstein, K. Toutanova, and M. Collins, "Sparse, dense, and attentional representations for text retrieval," in Transactions of the Association for Computational Linguistics (TACL), 2021. |
| [14] | J. Johnson, M. Douze, and H. Jégou, "Billion-scale similarity search with GPUs," in Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR), 2017. |
| [15] | Y. A. Malkov and D. A. Yashunin, "Efficient and robust approximate nearest neighbor search using hierarchical navigable small world graphs," IEEE Transactions on Pattern Analysis and Machine Intelligence, vol. 40, no. 4, pp. 824–836, 2018. |
| [16] | N. Reimers and I. Gurevych, "Sentence-BERT: Sentence embeddings using Siamese BERT-networks," in Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing (EMNLP), 2019. |
| [17] | O. Khattab and M. Zaharia, "ColBERT: Efficient and effective passage search via contextualized late interaction over BERT," in Proceedings of the 43rd International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR), 2020. |
| [18] | J. J. Rocchio, "Relevance feedback in information retrieval," in The SMART Retrieval System: Experiments in Automatic Document Processing, 1971. |
| [19] | S. Robertson and H. Zaragoza, "The probabilistic relevance framework: BM25 and beyond," Foundations and Trends in Information Retrieval, vol. 3, no. 4, pp. 333–389, 2009. |
| [20] | R. Nogueira, W. Yang, J. Lin, and K. Cho, "Document expansion by query prediction," in Proceedings of the 42nd International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR), 2019. |
| [21] | L. Gao, X. Ma, J. Lin, and J. Callan, "Precise zero-shot dense retrieval without relevance labels," in arXiv preprint arXiv:2212.10496, 2023. Also known as Hypothetical Document Embeddings (HyDE). |
| [22] | M. Aliannejadi, H. Zamani, F. Crestani, and W. B. Croft, "Analysing and predicting conversational search performance," in Proceedings of the 43rd International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR), 2020. |
| [23] | N. Voskarides, C. Lioma, J. Dalton, P. Ren, M. d. Rijke, and E. Kanoulas, "Query resolution for conversational search with limited supervision," in Proceedings of the 43rd International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR), 2020. |
| [29] | R. Nogueira and K. Cho, "Passage re-ranking with BERT," in arXiv:1901.04085, 2019. |
| [30] | J. Carbonell and J. Goldstein, "The use of MMR, diversity-based reranking for reordering documents and producing summaries," in SIGIR, 1998. |
| [41] | G. Izacard, E. Grave, M. Dehghani, O. Vinyals, L. Hosseini, I. Beltagy, N. Cancedda, S. Lamprier, and G. Obozinski, "Contriever: Unsupervised dense passage retrieval," in International Conference on Learning Representations (ICLR), 2022. |
| [42] | X. Zhang, X. Ma, Xueguang Wang, J. Callan, et al., "Mr.tydi: A multi-lingual benchmark for dense retrieval," arXiv preprint arXiv:2108.08787, 2021. |
| [43] | N. Thakur, N. Reimers, J. Daxenberger, A. Kamath, and I. Gurevych, "Beir: A heterogeneous benchmark for zero-shot evaluation of information retrieval models," in Advances in Neural Information Processing Systems (NeurIPS), 2021. |
| [44] | J. Lin, X. Ma, S.-C. Lin, R. Pradeep, and R. Nogueira, "Pyserini: An easy-to-use python toolkit to support replicable ir research with sparse and dense representations," in Proceedings of the 44th International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR), 2021. |
| [45] | J. Maillard, L. Wu, F. Petroni, A. Piktus, P. Lewis, É. G. Érman, and S. Riedel, "Multi-task retrieval for knowledge-intensive tasks," in Proceedings of the 59th Annual Meeting of the Association for Computational Linguistics (ACL), 2021. |
| [51] | X. Zhang, N. Thakur, S. MacAvaney, A. Vtyurina, M. Abualsaud, J. Lin, et al., "Miracl: Multilingual information retrieval across a continuum of languages," in Proceedings of the 2022 Conference on Empirical Methods in Natural Language Processing (EMNLP), 2022. |
| [52] | N. Reimers and I. Gurevych, "Sentence-bert: Sentence embeddings using siamese bert-networks," in Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing (EMNLP) and the 9th International Joint Conference on Natural Language Processing, 2019. |
| [53] | B. Oguz, W.-t. Yih, X. Chen, E. Choi, P. Lewis, S. Min, L. Zettlemoyer, and D. Chen, "Domain-matched pre-training tasks for dense retrieval," arXiv preprint arXiv:2107.13602, 2021. |

## Multi-hop QA and iterative retrieval ([24]–[28], [31])
**Covers:** p. 39, refs [24]–[28] and p. 40, ref [31]

| # | Citation (verbatim condensed) |
| --- | --- |
| [24] | W. Shi, X. Chen, Y. Chen, L. Zettlemoyer, M. Lewis, W.-t. Yih, K. Guu, and W. tau Yih, "Replug: Retrieval-augmented black-box language models," in Proceedings of the 40th International Conference on Machine Learning (ICML), 2023. |
| [25] | Z. Yang, P. Qi, S. Zhang, Y. Bengio, W. Cohen, R. Salakhutdinov, and C. D. Manning, "Hotpotqa: A dataset for diverse, explainable multi-hop question answering," in Proceedings of the 2018 Conference on Empirical Methods in Natural Language Processing (EMNLP), 2018. |
| [26] | S. Min, D. Chen, and H. Hajishirzi, "Multi-hop reading comprehension through question decomposition and rescoring," in Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics (ACL), 2019. |
| [27] | A. Talmor and J. Berant, "Break it down: A question understanding benchmark," in Proceedings of the 2018 Conference on Empirical Methods in Natural Language Processing (EMNLP), 2018. |
| [28] | S. Yao, J. Zhao, D. Yu, N. Du, I. Shafran, S. Narayanan, K. Chen, S. Narang, Y. Zhou, and Q. V. Le, "React: Synergizing reasoning and acting in language models," in arXiv preprint arXiv:2210.03629, 2022. |
| [31] | H. Trivedi, V. Kumar, T. Khot, A. Sabharwal, et al., "Interleaving retrieval with chain-of-thought reasoning for knowledge-intensive multi-step questions," in arXiv:2212.10509, 2022. IRCoT: iterative retrieve–reason–retrieve for multi-hop QA. |

## Attribution, verification, and long-context ([32]–[40], [46]–[47], [49]–[50], [54]–[56])
**Covers:** pp. 40–41, refs [32]–[40], [46]–[47], [49]–[50], [54]–[56]

| # | Citation (verbatim condensed) |
| --- | --- |
| [32] | J. Menick, M. Trebacz, V. Mikulik, J. Aslanides, F. Song, M. Chadwick, M. Glaese, S. Young, L. Campbell-Gillingham, G. Irving, and N. McAleese, "Teaching language models to support answers with verified quotes," in arXiv:2203.11147, 2022. "GopherCite": open-book QA with explicit quoted evidence. |
| [33] | H. Rashkin, V. Nikolaev, M. Lamm, L. Aroyo, M. Collins, D. Das, S. Petrov, G. S. Tomar, I. Turc, and D. Reitter, "Measuring attribution in natural language generation models," Computational Linguistics, vol. 49, no. 4, pp. 777–840, 2023. AIS: "Attributable to Identified Sources" evaluation framework. |
| [34] | A. Slobodkin, E. Hirsch, A. Cattan, T. Schuster, and I. Dagan, "Attribute first, then generate: Locally-attributable grounded text generation," in arXiv:2403.17104, 2024. Sentence-level planning and fine-grained citations for each claim. |
| [35] | L. Gao et al., "Riches / retrieval-augmented research-and-revise style decoding (cascaded retrieval, constrained decoding)," in arXiv, 2024. Multi-step retrieve–verify–edit loop to reduce hallucination. |
| [36] | S. Dhuliawala and M. et al., "Chain-of-verification reduces hallucination in large language models," in Findings of ACL, 2024. Plan verification questions, fact-check draft answers, then revise. |
| [37] | A. Asai, Z. Wu, Y. Wang, A. Sil, and H. Hajishirzi, "Self-rag: Learning to retrieve, generate, and critique through self-reflection," in arXiv:2310.11511, 2023. Single model that adaptively retrieves, cites, and self-critiques. |
| [38] | Anthropic, "Claude 3.5 sonnet technical report / model card," 2024. Frontier LLM advertised with ∼200K-token context window. |
| [39] | Anthropic, "Claude sonnet 4 / long-context release notes," 2025. Reported ∼1M-token context handling. |
| [40] | Z. Li, C. Li, M. Zhang, Q. Mei, and M. Bendersky, "Retrieval-augmented generation or long-context LLMs? a comprehensive study and hybrid approach," in arXiv:2407.16833, 2024. Benchmarks RAG vs. long-context and proposes Self-Route routing. |
| [46] | R. Thoppilan, D. De Freitas, J. Hall, N. Shazeer, A. Kulshreshtha, H.-T. Cheng, A. Jin, T. Bos, L. Baker, Y. Du, et al., "Lamda: Language models for dialog applications," arXiv preprint arXiv:2201.08239, 2022. |
| [47] | L. Ouyang, J. Wu, X. Jiang, D. Almeida, C. Wainwright, P. Mishkin, C. Zhang, S. Agarwal, K. Slama, A. Ray, et al., "Training language models to follow instructions with human feedback," in Advances in Neural Information Processing Systems (NeurIPS), 2022. |
| [49] | E. Choi et al., "Towards responsible and ethical qa systems," in Proceedings of the 59th Annual Meeting of the Association for Computational Linguistics (ACL), 2021. |
| [50] | S. Narayan, O. Shapira, A. Caciularu, D. Lahav, T. Deleu, A. F. T. Martins, R. Schwartz, and P. West, "Conditional generation with grounded factuality constraints," in Proceedings of the 2022 Conference on Empirical Methods in Natural Language Processing (EMNLP), 2022. |
| [54] | A. Asai, T. B. Hashimoto, and H. Hajishirzi, "Xor qa: Cross-lingual open-retrieval question answering," in Proceedings of the 2021 Conference of the North American Chapter of the Association for Computational Linguistics (NAACL), 2021. |
| [55] | Q. Jin, B. Dhingra, Z. Liu, W. W. Cohen, and X. Lu, "Pubmedqa: A dataset for biomedical research question answering," in Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing (EMNLP), 2019. |
| [56] | Y. Gu, R. Tinn, H. Cheng, M. Lucas, N. Usuyama, X. Liu, T. Naumann, J. Gao, and H. Poon, "Domain-specific language model pretraining for biomedical natural language processing," in Proceedings of the 2021 Conference of the North American Chapter of the Association for Computational Linguistics (NAACL), 2021. |

**Covers:** References [7]–[56], pp. 38–41 of the paper
