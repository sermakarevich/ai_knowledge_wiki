> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References
**In one sentence:** This chunk is the paper's bibliography of 50 numbered references [1]–[50] grounding ANN/HNSW search, quantization, Faiss/hnswlib/USearch, benchmarking statistics, and code-search datasets and embeddings, with no prose argument, tables, or figures.
## Key points
- The bibliography contains 50 entries, numbered [1] through [50], reproduced across the chunk's page markers 16, 17, 18, and 19.
- Core ANN systems and methods are anchored by the Faiss library [8] (2024, arXiv:2401.08281), hnswlib [28] (2017, commit ca426729), USearch [42] (version v2.26.4, commit 1e8a1925), and the HNSW paper [27] (*IEEE Transactions on Pattern Analysis and Machine Intelligence*, 42(4):824–836, 2020).
- Quantization is traced from product quantization [18] (2011, *IEEE TPAMI*, 33(1):117–128) through anisotropic vector quantization [13] (2020, arXiv:1908.10396) and RaBitQ [11] (2024, arXiv:2405.12497) to practitioner docs on binary quantization with rescoring [30] and better binary quantization (BBQ) in Lucene/Elasticsearch [40], both accessed 2026-10-18.
- Graph-based search is covered by surveys and experiments including Wang et al. [43] (*Proceedings of the VLDB Endowment*, 14(11):1964–1978, 2021), Azizi et al. [3] (2025), DiskANN on a single node [17] (NeurIPS 2019), SOAR [36] (NeurIPS 2023, pages 3189–3204), and VSAG [49] (2025, arXiv:2503.17911).
- The statistics and reproducibility backbone cites Efron and Tibshirani's *An Introduction to the Bootstrap* [9] (1993), Holm's sequentially rejective multiple test procedure [15] (1979, 6(2):65–70), Sakai on evaluating metrics based on the bootstrap [31] (2006), Hoefler and Belli's "Twelve ways to tell the masses when reporting performance results" [14] (SC '15, pages 1–12), and Mytkowicz et al.'s "Producing wrong data without doing anything obviously wrong!" [29] (ASPLOS XIV, 2009, pages 265–276).
- Datasets and embeddings include CodeSearchNet [16] (2019, arXiv:1909.09436), CodeXGLUE [26] (2021, arXiv:2102.04664), GenCode SearchNet [6] (2023, arXiv:2311.09707), CoRNStack [37] (ICLR 2025), BEIR [39] (2021, arXiv:2104.08663), and Jina embeddings 2, described as "8192-token general-purpose text embeddings for long documents" [12] (2023, arXiv:2310.19923).
- The study artifact is cited directly as sweet-search [35] (2026), with benchmark code in `eval/benchmarks/hnsw-rivals`, main-study tag `hnsw-rivals-freeze-2026-10-17-v2`, and replication commit `08678b52`.
---
## References

[1] Cecilia Aguerrebere, Ishwar Singh Bhati, Mark Hildebrand, Mariano Tepper, and Theodore Willke. Similarity search in the blink of an eye with compressed indices. *Proceedings of the VLDB Endowment*, 16(11):3433–3446, 2023. arXiv:2304.04759, doi:10.14778/3611479.3611537.

[2] Martin Aumüller, Erik Bernhardsson, and Alexander Faithfull. ANN-Benchmarks: A benchmarking tool for approximate nearest neighbor algorithms. *Information Systems*, 87:101374, 2020. arXiv:1807.05614, doi:10.1016/j.is.2019.02.006.

[3] Ilias Azizi, Karima Echihabi, and Themis Palpanas. Graph-based vector search: An experimental evaluation of the state-of-the-art. *Proceedings of the ACM on Management of Data*, 3(1):1–31, 2025. doi:10.1145/3709693.

[4] Manos Chatzakis, Yannis Papakonstantinou, and Themis Palpanas. DARTH: Declarative recall through early termination for approximate nearest neighbor search. *Proceedings of the ACM on Management of Data*, 3(4):1–26, 2025. arXiv:2505.19001, doi:10.1145/3749160.

[5] Tingyang Chen, Cong Fu, Jiahua Wu, Haotian Wu, Hua Fan, Xiangyu Ke, Yunjun Gao, Yabo Ni, and Anxiang Zeng. Reveal hidden pitfalls and navigate next generation of vector similarity search from task-centric views. *Proceedings of the ACM on Management of Data*, 4(1):1–25, 2026. arXiv:2512.12980, doi:10.1145/3786690.

[6] Andor Diera, Abdelhalim Dahou, Lukas Galke, Fabian Karl, Florian Sihler, and Ansgar Scherp. GenCode SearchNet: A benchmark test suite for evaluating generalization in programming language understanding, 2023. arXiv:2311.09707.

[7] Dimitris Dimitropoulos and Nikos Mamoulis. ANN search: Recall what matters, 2026. arXiv:2606.04522.

[8] Matthijs Douze, Alexandr Guzhva, Chengqi Deng, Jeff Johnson, Gergely Szilvasy, Pierre-Emmanuel Mazaré, Maria Lomeli, Lucas Hosseini, and Hervé Jégou. The Faiss library, 2024. arXiv:2401.08281.

[9] Bradley Efron and Robert J. Tibshirani. *An Introduction to the Bootstrap*. Number 57 in Monographs on Statistics and Applied Probability. Chapman & Hall, 1993.

[10] Jianyang Gao, Yutong Gou, Yuexuan Xu, Yongyi Yang, Cheng Long, and Raymond Chi-Wing Wong. Practical and asymptotically optimal quantization of high-dimensional vectors in euclidean space for approximate nearest neighbor search. *Proceedings of the ACM on Management of Data*, 3(3):1–26, 2025. arXiv:2409.09913, doi:10.1145/3725413.

[11] Jianyang Gao and Cheng Long. RaBitQ: Quantizing high-dimensional vectors with a theoretical error bound for approximate nearest neighbor search. *Proceedings of the ACM on Management of Data*, 2(3):1–27, 2024. arXiv:2405.12497, doi:10.1145/3654970.

[12] Michael Günther, Jackmin Ong, Isabelle Mohr, Alaeddine Abdessalem, Tanguy Abel, Mohammad Kalim Akram, Susana Guzman, Georgios Mastrapas, Saba Sturua, Bo Wang, Maximilian Werk, Nan Wang, and Han Xiao. Jina embeddings 2: 8192-token general-purpose text embeddings for long documents, 2023. arXiv:2310.19923.

[13] Ruiqi Guo, Philip Sun, Erik Lindgren, Quan Geng, David Simcha, Felix Chern, and Sanjiv Kumar. Accelerating large-scale inference with anisotropic vector quantization. In *Proceedings of the 37th International Conference on Machine Learning*, volume 119 of *Proceedings of Machine Learning Research*, pages 3887–3896. PMLR, 2020. arXiv:1908.10396.

[14] Torsten Hoefler and Roberto Belli. Scientific benchmarking of parallel computing systems: Twelve ways to tell the masses when reporting performance results. In *Proceedings of the International Conference for High Performance Computing, Networking, Storage and Analysis (SC '15)*, pages 1–12. ACM, 2015. doi:10.1145/2807591.2807644.

[15] Sture Holm. A simple sequentially rejective multiple test procedure. *Scandinavian Journal of Statistics*, 6(2):65–70, 1979.

[16] Hamel Husain, Ho-Hsiang Wu, Tiferet Gazit, Miltiadis Allamanis, and Marc Brockschmidt. CodeSearchNet challenge: Evaluating the state of semantic code search, 2019. arXiv:1909.09436.

[17] Suhas Jayaram Subramanya, Devvrit, Rohan Kadekodi, Ravishankar Krishnaswamy, and Harsha Vardhan Simhadri. DiskANN: Fast accurate billion-point nearest neighbor search on a single node. In *Advances in Neural Information Processing Systems 32 (NeurIPS 2019)*, 2019.

[18] Hervé Jégou, Matthijs Douze, and Cordelia Schmid. Product quantization for nearest neighbor search. *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 33(1):117–128, 2011. doi:10.1109/TPAMI.2010.57.

[19] Jeff Johnson, Matthijs Douze, and Hervé Jégou. Billion-scale similarity search with GPUs. *IEEE Transactions on Big Data*, 7(3):535–547, 2021. arXiv:1702.08734, doi:10.1109/TBDATA.2019.2921572.

[20] Leonardo Kuffo and Peter Boncz. Bang for the buck: Vector search on cloud CPUs. In *Proceedings of the 21st International Workshop on Data Management on New Hardware (DaMoN '25)*, pages 1–8. ACM, 2025. arXiv:2505.07621, doi:10.1145/3736227.3736233.

[21] Leonardo Kuffo, Ioanna Tsakalidou, Roberta De Viti, Albert Angel, Jiří Iša, and Rastislav Lenhardt. Semantic recall for vector search. In *Proceedings of the International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR '26)*, pages 3907–3912. ACM, 2026. arXiv:2604.20417, doi:10.1145/3805712.3809894.

[22] Aditya Kusupati, Gantavya Bhatt, Aniket Rege, Matthew Wallingford, Aditya Sinha, Vivek Ramanujan, William Howard-Snyder, Kaifeng Chen, Sham Kakade, Prateek Jain, and Ali Farhadi. Matryoshka representation learning. In *Advances in Neural Information Processing Systems (NeurIPS)*, 2022. arXiv:2205.13147.

[23] Philipp Leitner and Jürgen Cito. Patterns in the chaos - a study of performance variation and predictability in public IaaS clouds. *ACM Transactions on Internet Technology*, 16(3):1–23, 2016. doi:10.1145/2885497.

[24] Zhenxin Li, Shuibing He, Jiahao Guo, Xuechen Zhang, Xian-He Sun, and Gang Chen. CRouting: Reducing expensive distance calls in graph-based approximate nearest neighbor search, 2025. arXiv:2509.00365.

[25] Jimmy Lin. Operational advice for dense and sparse retrievers: HNSW, flat, or inverted indexes? In *Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 6: Industry Track)*, pages 865–872, Vienna, Austria, 2025. Association for Computational Linguistics. arXiv:2409.06464, doi:10.18653/v1/2025.acl-industry.61.

[26] Shuai Lu, Daya Guo, Shuo Ren, Junjie Huang, Alexey Svyatkovskiy, Ambrosio Blanco, Colin Clement, Dawn Drain, Daxin Jiang, Duyu Tang, Ge Li, Lidong Zhou, Linjun Shou, Long Zhou, Michele Tufano, Ming Gong, Ming Zhou, Nan Duan, Neel Sundaresan, Shao Kun Deng, Shengyu Fu, and Shujie Liu. CodeXGLUE: A machine learning benchmark dataset for code understanding and generation, 2021. arXiv:2102.04664.

[27] Yu. A. Malkov and D. A. Yashunin. Efficient and robust approximate nearest neighbor search using hierarchical navigable small world graphs. *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 42(4):824–836, 2020. arXiv:1603.09320, doi:10.1109/TPAMI.2018.2889473.

[28] Yury A. Malkov et al. hnswlib: Header-only C++/python library for fast approximate nearest neighbors. Software, https://github.com/nmslib/hnswlib, 2017. Commit ca426729.

[29] Todd Mytkowicz, Amer Diwan, Matthias Hauswirth, and Peter F. Sweeney. Producing wrong data without doing anything obviously wrong! In *Proceedings of the 14th International Conference on Architectural Support for Programming Languages and Operating Systems (ASPLOS XIV)*, pages 265–276. ACM, 2009. doi:10.1145/1508244.1508275.

[30] Qdrant. Quantization (binary quantization with rescoring). Documentation, https://qdrant.tech/documentation/guides/quantization/, 2026. Accessed 2026-10-18.

[31] Tetsuya Sakai. Evaluating evaluation metrics based on the bootstrap. In *Proceedings of the 29th Annual International ACM SIGIR Conference on Research and Development in Information Retrieval*, pages 525–532. ACM, 2006. doi:10.1145/1148170.1148261.

[32] Aamir Shakir, Tom Aarsen, and Sean Lee. Binary and scalar embedding quantization for significantly faster & cheaper retrieval. Hugging Face blog, https://huggingface.co/blog/embedding-quantization, 2024. Published 2024-03-22; accessed 2026-10-18.

[33] Harsha Vardhan Simhadri, Martin Aumüller, Amir Ingber, Matthijs Douze, George Williams, Magdalene Dobson Manohar, Dmitry Baranchuk, Edo Liberty, Frank Liu, Ben Landrum, Mazin Karjikar, Laxman Dhulipala, Meng Chen, Yue Chen, Rui Ma, Kai Zhang, Yuzheng Cai, Jiayang Shi, Yizhuo Chen, Weiguo Zheng, Zihao Wan, Jie Yin, and Ben Huang. Results of the Big ANN: NeurIPS'23 competition, 2024. arXiv:2409.17424.

[34] Harsha Vardhan Simhadri, George Williams, Martin Aumüller, Matthijs Douze, Artem Babenko, Dmitry Baranchuk, Qi Chen, Lucas Hosseini, Ravishankar Krishnaswamy, Gopal Srinivasa, Suhas Jayaram Subramanya, and Jingdong Wang. Results of the NeurIPS'21 challenge on billion-scale approximate nearest neighbor search. In *NeurIPS 2021 Competitions and Demonstrations Track*, volume 176 of *Proceedings of Machine Learning Research*, pages 177–189. PMLR, 2022. arXiv:2205.03763.

[35] Marko Sladojević. sweet-search: local code search. https://github.com/mrsladoje/sweet-search, 2026. Benchmark code in `eval/benchmarks/hnsw-rivals`; main study: tag `hnsw-rivals-freeze-2026-10-17-v2`; replication: commit `08678b52`.

[36] Philip Sun, David Simcha, Dave Dopson, Ruiqi Guo, and Sanjiv Kumar. SOAR: Improved indexing for approximate nearest neighbor search. In *Advances in Neural Information Processing Systems 36 (NeurIPS 2023)*, pages 3189–3204, 2023. arXiv:2404.00774, doi:10.52202/075280-0141.

[37] Tarun Suresh, Revanth Gangi Reddy, Yifei Xu, Zach Nussbaum, Andriy Mulyar, Brandon Duderstadt, and Heng Ji. CoRNStack: High-quality contrastive data for better code retrieval and reranking. In *The Thirteenth International Conference on Learning Representations (ICLR 2025)*, 2025. arXiv:2412.01007.

[38] Mariano Tepper, Ishwar Singh Bhati, Cecilia Aguerrebere, Mark Hildebrand, and Theodore L. Willke. LeanVec: Searching vectors faster by making them fit. *Transactions on Machine Learning Research*, 2024. arXiv:2312.16335.

[39] Nandan Thakur, Nils Reimers, Andreas Rücklé, Abhishek Srivastava, and Iryna Gurevych. BEIR: A heterogenous benchmark for zero-shot evaluation of information retrieval models. In *Thirty-fifth Conference on Neural Information Processing Systems Datasets and Benchmarks Track (Round 2)*, 2021. arXiv:2104.08663.

[40] Benjamin Trent. Better binary quantization (BBQ) in Lucene and Elasticsearch. Elastic Search Labs blog, https://www.elastic.co/search-labs/blog/better-binary-quantization-lucene-elasticsearch, 2024. Published 2024-11-11; accessed 2026-10-18.

[41] Alexandru Uta, Alexandru Custura, Dmitry Duplyakin, Ivo Jimenez, Jan Rellermeyer, Carlos Maltzahn, Robert Ricci, and Alexandru Iosup. Is big data performance reproducible in modern cloud networks? In *17th USENIX Symposium on Networked Systems Design and Implementation (NSDI 20)*, pages 513–527, Santa Clara, CA, 2020. USENIX Association. arXiv:1912.09256.

[42] Ash Vardanian. USearch: Smaller & faster similarity search & clustering engine. Software, https://github.com/unum-cloud/usearch, 2023. Version v2.26.4 (commit 1e8a1925). doi:10.5281/zenodo.7949415.

[43] Mengzhao Wang, Xiaoliang Xu, Qiang Yue, and Yuxiang Wang. A comprehensive survey and experimental comparison of graph-based approximate nearest neighbor search. *Proceedings of the VLDB Endowment*, 14(11):1964–1978, 2021. arXiv:2101.12631, doi:10.14778/3476249.3476255.

[44] Weaviate. Vector quantization (binary quantization). Documentation, https://weaviate.io/developers/weaviate/concepts/vector-quantization, 2026. Accessed 2026-10-18.

[45] Jasper Xian, Tommaso Teofili, Ronak Pradeep, and Jimmy Lin. Vector search with OpenAI embeddings: Lucene is all you need. In *Proceedings of the 17th ACM International Conference on Web Search and Data Mining (WSDM '24)*, pages 1090–1093. ACM, 2024. doi:10.1145/3616855.3635691.

[46] Shitao Xiao, Zheng Liu, Peitian Zhang, Niklas Muennighoff, Defu Lian, and Jian-Yun Nie. C-Pack: Packed resources for general Chinese embeddings. In *Proceedings of the 47th International ACM SIGIR Conference on Research and Development in Information Retrieval*, pages 641–649. ACM, 2024. arXiv:2309.07597, doi:10.1145/3626772.3657878.

[47] Ikuya Yamada, Akari Asai, and Hannaneh Hajishirzi. Efficient passage retrieval with hashing for open-domain question answering. In *Proceedings of the 59th Annual Meeting of the Association for Computational Linguistics and the 11th International Joint Conference on Natural Language Processing (Volume 2: Short Papers)*, pages 979–986. Association for Computational Linguistics, 2021. arXiv:2106.00882, doi:10.18653/v1/2021.acl-short.123.

[48] Chao Zhang and Renée J. Miller. Distribution-aware exploration for adaptive HNSW search. *Proceedings of the ACM on Management of Data*, 4(1):1–27, 2026. arXiv:2512.06636, doi:10.1145/3786639.

[49] Xiaoyao Zhong, Haotian Li, Jiabao Jin, Mingyu Yang, Deming Chu, Xiangyu Wang, Zhitao Shen, Wei Jia, George Gu, Yi Xie, Xuemin Lin, Heng Tao Shen, Jingkuan Song, and Peng Cheng. VSAG: An optimized search framework for graph-based approximate nearest neighbor search. *Proceedings of the VLDB Endowment*, 18(12):5017–5030, 2025. arXiv:2503.17911, doi:10.14778/3750601.3750624.

[50] Yutong Zhou, Guoxin Kang, Wenxin Zhou, Haoyu He, Yuedong Zhu, Lei Wang, Wanling Gao, Fanda Fan, and Jianfeng Zhan. VecDBLens: An evaluatology-based framework for vector database diagnosis, 2026. Preprint, v1 of 2026-11-11. arXiv:2611.15105.

**Covers:** References [1]–[50] — Bibliography cited by the paper (chunk page markers 16–19).
