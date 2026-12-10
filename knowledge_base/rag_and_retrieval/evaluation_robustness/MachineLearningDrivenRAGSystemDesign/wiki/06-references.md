[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References
**In one sentence:** This chunk is the paper's bibliography (refs [7]–[54], pp. 11–14), listing the RAG optimization, chemistry benchmark, retrieval infrastructure, and software sources cited.
## Key points
- Refs [7]–[8] cite RAG hyperparameter-optimization work: Orbach et al. (arXiv:2505.03452, 2025) and Fu et al. AutoRAG-HP (EMNLP 2024 Findings, pp. 3875–3891).
- Refs [9]–[11] cite scientific-literature RAG systems and datasets: Asai et al. (Nature, pp. 1–7, 2026), Besrour et al. SQUAI (CIKM, pp. 6603–6608, Nov 2025), and Lin et al. SciRGen (2025).
- Refs [12]–[14] and [16] cite chemistry NER/extraction resources: Wang et al. ChemNER (EMNLP 2021, pp. 5227–5240) and Vepreva et al. ChemX collection and agentic benchmark (NeurIPS Datasets and Benchmarks Track; arXiv:2510.00795, 2025).
- Refs [19]–[25] cite scientific RAG benchmarks: SciRerankBench (arXiv:2508.08742, 2025), SciDQA (EMNLP 2024, pp. 20908–20923), PeerQA (NAACL-HLT 2025, pp. 508–544), ChemLit-QA (MLST 6(2):020601, 2025), ChemBench-RAG (arXiv:2505.07671, 2025), ChemistRAG, and ChemPaperBench (ICDMW 2025, pp. 68–75).
- Refs [26]–[34] and [100]–[103] numbering in text cite RAG best-practice, efficiency, and tuning frameworks: Finardi et al. (arXiv:2401.07883, 2024), Li et al. (COLING, pp. 6705–6717, 2025), FlashRAG (WWW Companion 2025, pp. 737–740), AutoRAG (arXiv:2410.20878, 2024), Optuna (KDD 2019, pp. 2623–2631), plus bandit/adaptive RAG (MBA-RAG, Adaptive-RAG, Metis).
- Refs [41]–[54] cite software and infrastructure: Meilisearch, OpenCLIP (July 2021), shapiq (NeurIPS 37:130324–130357, 2024), Marker, MinIO, pgvector, HNSW (TPAMI 42(4):824–836, 2020), jina-embeddings-v3, jina-reranker-m0 (Apr 8, 2025), zELO, OpenRouter, Ollama, and OpenAlex (arXiv:2205.01833, 2022).
- The chunk ends with the start of Appendix A ("A RAG System / A.1 Overview") on p. 14, with no body text beyond the heading.
---
## Hyperparameter and configuration tuning for RAG
**Covers:** Refs [7]–[8], [28]–[34], [38]–[40], pp. 11–12

- "[7] Matan Orbach, Ohad Eytan, Benjamin Sznajder, Ariel Gera, Odellia Boni, Yoav Kantor, Gal Bloch, Omri Levy, Hadas Abraham, Nitzan Barzilay, et al. An analysis of hyper-parameter optimization methods for retrieval augmented generation. arXiv preprint arXiv:2505.03452, 2025."
- "[8] Jia Fu, Xiaoting Qin, Fangkai Yang, Lu Wang, Jue Zhang, Qingwei Lin, Yubo Chen, Dongmei Zhang, Saravan Rajmohan, and Qi Zhang. Autorag-hp: Automatic online hyper-parameter tuning for retrieval-augmented generation. In Findings of the Association for Computational Linguistics: EMNLP 2024, pages 3875–3891, 2024."
- Related tuning entries present in chunk: "[28] Tolga Şakar and Hakan Emekci. Maximizing rag efficiency: A comparative analysis of rag methods. Natural Language Processing, 31(1):1–25, 2025."; "[29] Adel Ammar, Anis Koubaa, Omer Nacar, and Wadii Boulila. Optimizing retrieval-augmented generation: analysis of hyperparameter impact on performance and efficiency. arXiv preprint arXiv:2505.08445, 2025."; "[30] Jiajie Jin et al. Flashrag: A modular toolkit for efficient retrieval-augmented generation research. In Companion Proceedings of the ACM on Web Conference 2025, pages 737–740, 2025."; "[31] Dongkyu Kim et al. Autorag: Automated framework for optimization of retrieval augmented generation pipeline. arXiv preprint arXiv:2410.20878, 2024."; "[33] Matthew Barker et al. Faster, cheaper, better: Multi-objective hyperparameter optimization for llm and rag systems. arXiv preprint arXiv:2502.18635, 2025."; "[34] Muhammed Yusuf Kartal et al. Ragsmith: A framework for finding the optimal composition of retrieval-augmented generation methods across datasets. arXiv preprint arXiv:2511.01386, 2025."
- General optimization methods cited: "[38] Frank Hutter, Holger H Hoos, and Kevin Leyton-Brown. Sequential model-based optimization for general algorithm configuration. In International conference on learning and intelligent optimization, pages 507–523. Springer, 2011."; "[44] Takuya Akiba et al. Optuna: A next-generation hyperparameter optimization framework. In Proceedings of the 25th ACM SIGKDD international conference on knowledge discovery & data mining, pages 2623–2631, 2019."

## Scientific and chemistry benchmarks and datasets
**Covers:** Refs [9]–[25], pp. 11–12

| Ref | Citation as given |
|-----|-------------------|
| [9] | Asai et al. Synthesizing scientific literature with retrieval-augmented language models. Nature, pages 1–7, 2026. |
| [10] | Besrour et al. Squai: Scientific question-answering with multi-agent retrieval-augmented generation. Proc. 34th ACM CIKM, page 6603–6608. ACM, November 2025. |
| [11] | Lin et al. Scirgen: Synthesize realistic and large-scale rag dataset for scientific research, 2025. |
| [12] | Wang et al. Chemner: Fine-grained chemistry named entity recognition with ontology-guided distant supervision. EMNLP 2021, pages 5227–5240. |
| [13]–[14] | Vepreva et al. Chemx collection (NeurIPS Datasets and Benchmarks Track) and Benchmarking agentic systems (arXiv:2510.00795, 2025). |
| [19] | Chen et al. Scirerankbench. arXiv:2508.08742, 2025. |
| [20] | Singh et al. Scidqa. EMNLP 2024, pages 20908–20923. |
| [21] | Baumgärtner et al. Peerqa. NAACL-HLT 2025 (Vol. 1: Long Papers), pages 508–544. |
| [22] | Wellawatte et al. Chemlit-qa. Machine Learning: Science and Technology, 6(2):020601, 2025. |
| [23] | Zhong et al. Benchmarking retrieval-augmented generation for chemistry. arXiv:2505.07671, 2025. |
| [25] | Dubrovsky et al. Chempaperbench. 2025 IEEE ICDMW, pages 68–75. |

## Adaptive and best-practice RAG methods
**Covers:** Refs [26]–[27], [35]–[37], pp. 12–13

- "[26] Paulo Finardi et al. The chronicles of rag: The retriever, the chunk and the generator. arXiv preprint arXiv:2401.07883, 2024."
- "[27] Siran Li, Linus Stenzel, Carsten Eickhoff, and Seyed Ali Bahrainian. Enhancing retrieval-augmented generation: a study of best practices. In Proceedings of the 31st International Conference on Computational Linguistics, pages 6705–6717, 2025."
- "[35] Xiaqiang Tang et al. Mba-rag: a bandit approach for adaptive retrieval-augmented generation through question complexity. In Proceedings of the 31st International Conference on Computational Linguistics, pages 3248–3254, 2025."
- "[36] Soyeong Jeong et al. Adaptive-rag: Learning to adapt retrieval-augmented large language models through question complexity. In Proc. NAACL-HLT 2024 (Vol. 1: Long Papers), pages 7036–7050, 2024."
- "[37] Siddhant Ray et al. Metis: fast quality-aware rag systems with configuration adaptation. In Proceedings of the ACM SIGOPS 31st symposium on operating systems principles, pages 606–622, 2025."

## Infrastructure, models, and software
**Covers:** Refs [41]–[54], pp. 13–14

- Search/vector storage: "[41] Meilisearch. Meilisearch: An open-source search engine."; "[46] MinIO: High-performance s3-compatible object storage."; "[47] pgvector: Open-source vector similarity search for postgresql."; "[48] Yu. A. Malkov and D. A. Yashunin. Efficient and robust approximate nearest neighbor search using hierarchical navigable small world graphs. IEEE TPAMI, 42(4):824–836, 2020."
- Embeddings/rerankers: "[49] jina-embeddings-v3: Multilingual embeddings with task lora, 2024."; "[50] jina-reranker-m0: Multilingual multimodal reranker. Model card, 2025. Released April 8, 2025."; "[51] zELO: Elo-inspired training method for rerankers and embedding models, 2025."; "[42] Openclip, July 2021."
- Tooling: "[43] shapiq: Shapley interactions for machine learning. NeurIPS 37:130324–130357, 2024."; "[45] Marker: Convert documents to markdown and json."; "[52] OpenRouter: Api documentation."; "[53] Ollama: Run large language models locally."; "[54] Openalex: A fully-open index of scholarly works, authors, venues, institutions, and concepts. arXiv:2205.01833, 2022."
- All software entries note "Software. Accessed November 2026" (or "Online documentation. Accessed November 2026" for OpenRouter).
