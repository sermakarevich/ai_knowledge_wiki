# and downstream generation. Across existing benchmarks

and downstream generation. Across existing benchmarks and
SpreadRAG, Recall@ _K_ declines with spread even at fixed

evidence count, with a steeper decline for dense single-vector

retrievers than for sparse methods.

SpreadRAG enables controlled evaluation in the high
spread regime that existing benchmarks scarcely cover. Fine
tuning provides modest gains and reranking has limited or

mixed effects, whereas query decomposition improves ro
bustness by distributing coverage across multiple searches.

Distractor scaling shows that this bottleneck becomes more

pronounced as the corpus grows, while downstream evalu
ation finds that missing source passages account for most

omitted answer claims. Together, these results establish ev
idence spread as an important but previously underexam
ined axis for evaluating retrieval systems beyond aggregate
Recall@ _K_ . We release SpreadRAG with per-query spread

annotations to support further study.

**Acknowledgments**

This work was supported by the research fund of Hanyang

University (HY-2026-3862).

**References**

Bădoiu, M.; and Clarkson, K. L. 2003. Smaller core-sets
for balls. In _Proceedings_ _of_ _the_ _Fourteenth_ _Annual_ _ACM-_
_SIAM Symposium on Discrete Algorithms (SODA)_, 801–802.

Society for Industrial and Applied Mathematics.

Formal, T.; Piwowarski, B.; and Clinchant, S. 2021.

SPLADE: Sparse Lexical and Expansion Model for First
Stage Ranking. In _Proceedings_ _of_ _the_ _44th_ _International_
_ACM_ _SIGIR_ _Conference_ _on_ _Research_ _and_ _Development_ _in_
_Information Retrieval_, 2288–2292. Association for Comput
ing Machinery.

Geva, M.; Khashabi, D.; Segal, E.; Khot, T.; Roth, D.; and

Berant, J. 2021. Did Aristotle Use a Laptop? A Question

Answering Benchmark with Implicit Reasoning Strategies.
_Transactions of the Association for Computational Linguis-_
_tics_, 9: 346–361.

Ho, X.; Nguyen, A.-K. D.; Sugawara, S.; and Aizawa, A.

2020. Constructing A Multi-hop QA Dataset for Comprehensive Evaluation of Reasoning Steps. In _Proceedings of the_
_28th_ _International_ _Conference_ _on_ _Computational_ _Linguis-_
_tics_, 6609–6625. International Committee on Computational

Linguistics.

Hu, E. J.; Shen, Y.; Wallis, P.; Allen-Zhu, Z.; Li, Y.; Wang,

S.; Wang, L.; and Chen, W. 2022. LoRA: Low-Rank Adaptation of Large Language Models. In _The Tenth International_
_Conference on Learning Representations (ICLR)_ .

Izacard, G.; Caron, M.; Hosseini, L.; Riedel, S.; Bojanowski,

P.; Joulin, A.; and Grave, E. 2022. Unsupervised Dense Information Retrieval with Contrastive Learning. In _Transactions_
_on Machine Learning Research_ .

Jääsaari, E.; Hyvönen, V.; and Roos, T. 2026. LEMUR:
Learned Multi-Vector Retrieval. In _Forty-third International_
_Conference on Machine Learning_ .

Jiang, Y.; Bordia, S.; Zhong, Z.; Dognin, C.; Singh, M.; and

Bansal, M. 2020. HoVer: A Dataset for Many-Hop Fact
Extraction And Claim Verification. In _Findings of the Asso-_
_ciation for Computational Linguistics: EMNLP 2020_, 3441–

3460. Online: Association for Computational Linguistics.

Karpukhin, V.; Oguz, B.; Min, S.; Lewis, P.; Wu, L.; Edunov,

S.; Chen, D.; and Yih, W.-t. 2020. Dense Passage Retrieval
for Open-Domain Question Answering. In _Proceedings_ _of_
_the 2020 Conference on Empirical Methods in Natural Lan-_
_guage_ _Processing_, 6769–6781. Association for Computa
tional Linguistics.

Khattab, O.; Potts, C.; and Zaharia, M. 2021. Baleen: Ro
bust Multi-Hop Reasoning at Scale via Condensed Retrieval.
In _Advances in Neural Information Processing Systems_, vol
ume 34, 27670–27682.

Khattab, O.; and Zaharia, M. 2020. ColBERT: Efficient and

Effective Passage Search via Contextualized Late Interaction over BERT. In _Proceedings_ _of_ _the_ _43rd_ _International_
_ACM_ _SIGIR_ _Conference_ _on_ _Research_ _and_ _Development_ _in_

_Information_ _Retrieval_, 39–48. Association for Computing

Machinery.

Khosla, P.; Teterwak, P.; Wang, C.; Sarna, A.; Tian, Y.; Isola,

P.; Maschinot, A.; Liu, C.; and Krishnan, D. 2020. Supervised Contrastive Learning. In _Advances in Neural Informa-_
_tion_ _Processing_ _Systems_, volume 33, 18661–18673. Curran

Associates, Inc.

Khot, T.; Clark, P.; Guerquin, M.; Jansen, P.; and Sabharwal,

A. 2020. QASC: A Dataset for Question Answering via Sentence Composition. In _Proceedings of the AAAI Conference_
_on Artificial Intelligence_, volume 34, 8082–8090.

Krishna, S.; Krishna, K.; Mohananey, A.; Schwarcz, S.;

Stambler, A.; Upadhyay, S.; and Faruqui, M. 2025. Fact,

Fetch, and Reason: A Unified Evaluation of RetrievalAugmented Generation. In _Proceedings_ _of_ _the_ _2025_ _Con-_
_ference_ _of_ _the_ _Nations_ _of_ _the_ _Americas_ _Chapter_ _of_ _the_ _As-_
_sociation_ _for_ _Computational_ _Linguistics:_ _Human_ _Language_
_Technologies_ _(Volume_ _1:_ _Long_ _Papers)_, 4745–4759. Albu
querque, New Mexico: Association for Computational Lin
guistics.

Lee, H.; Yang, S.; Oh, H.; and Seo, M. 2022. Generative
Multi-hop Retrieval. In _Proceedings_ _of_ _the_ _2022_ _Confer-_
_ence on Empirical Methods in Natural Language Processing_,

1417–1436. Abu Dhabi, United Arab Emirates: Association

for Computational Linguistics.

Lee, J.; Kwon, D.; and Jin, K. 2025. GRADE: Generat
ing multi-hop QA and fine-gRAined Difficulty matrix for
RAG Evaluation. In _Findings_ _of_ _the_ _Association_ _for_ _Com-_
_putational_ _Linguistics:_ _EMNLP_ _2025_, 4405–4424. Suzhou,

China: Association for Computational Linguistics.

Lewis, P.; Perez, E.; Piktus, A.; Petroni, F.; Karpukhin, V.;

Goyal, N.; Küttler, H.; Lewis, M.; Yih, W.-t.; Rocktäschel, T.;

Riedel, S.; and Kiela, D. 2020. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. In _Advances in_
_Neural_ _Information_ _Processing_ _Systems_, volume 33, 9459–

9474.

Min, S.; Zhong, V.; Zettlemoyer, L.; and Hajishirzi, H. 2019.

Multi-hop Reading Comprehension through Question Decomposition and Rescoring. In _Proceedings of the 57th An-_
_nual Meeting of the Association for Computational Linguis-_
_tics_, 6097–6109. Association for Computational Linguistics.

Muennighoff, N.; Su, H.; Wang, L.; Yang, N.; Wei, F.;

Yu, T.; Singh, A.; and Kiela, D. 2025. Generative Representational Instruction Tuning. In _The_ _Thirteenth_ _Inter-_
_national_ _Conference_ _on_ _Learning_ _Representations_ _(ICLR)_ .

ArXiv:2402.09906.

Muennighoff, N.; Tazi, N.; Magne, L.; and Reimers, N. 2023.
MTEB: Massive Text Embedding Benchmark. In _Proceed-_
_ings of the 17th Conference of the European Chapter of the_
_Association for Computational Linguistics_, 2014–2037. As
sociation for Computational Linguistics.

NVIDIA. 2026. Nemotron-3-Embed-1B Model Card.

https://build.nvidia.com/nvidia/nemotron-3-embed
1b/modelcard. Accessed: 2026-07-26.

Press, O.; Zhang, M.; Min, S.; Schmidt, L.; Smith, N. A.;

and Lewis, M. 2023. Measuring and Narrowing the Compositionality Gap in Language Models. In _Findings_ _of_ _the_

_Association_ _for_ _Computational_ _Linguistics:_ _EMNLP_ _2023_,

5687–5711. Association for Computational Linguistics.

Robertson, S.; and Zaragoza, H. 2009. The Probabilistic
Relevance Framework: BM25 and Beyond. _Foundations and_
_Trends in Information Retrieval_, 3(4): 333–389.

Tang, Y.; and Yang, Y. 2024. MultiHop-RAG: Benchmarking

Retrieval-Augmented Generation for Multi-Hop Queries. In
_First Conference on Language Modeling (COLM)_ .

Thakur, N.; Reimers, N.; Rücklé, A.; Srivastava, A.; and

Gurevych, I. 2021. BEIR: A Heterogeneous Benchmark for

Zero-shot Evaluation of Information Retrieval Models. In
_Proceedings_ _of_ _the_ _Neural_ _Information_ _Processing_ _Systems_
_Track on Datasets and Benchmarks_ .

Trivedi, H.; Balasubramanian, N.; Khot, T.; and Sabharwal,

A. 2022. MuSiQue: Multihop Questions via Single-hop
Question Composition. _Transactions_ _of_ _the_ _Association_ _for_
_Computational Linguistics_, 10: 539–554.

Trivedi, H.; Balasubramanian, N.; Khot, T.; and Sabharwal,

A. 2023. Interleaving Retrieval with Chain-of-Thought Rea
soning for Knowledge-Intensive Multi-Step Questions. In
_Proceedings_ _of_ _the_ _61st_ _Annual_ _Meeting_ _of_ _the_ _Association_
_for_ _Computational_ _Linguistics_, 10014–10037. Association

for Computational Linguistics.

Wang, L.; Yang, N.; Huang, X.; Jiao, B.; Yang, L.; Jiang,

D.; Majumder, R.; and Wei, F. 2022. Text Embeddings by
Weakly-Supervised Contrastive Pre-training. _arXiv preprint_
_arXiv:2212.03533_ .

Wang, L.; Yang, N.; Huang, X.; Yang, L.; Majumder, R.; and

Wei, F. 2024. Improving Text Embeddings with Large Language Models. In _Proceedings of the 62nd Annual Meeting_
_of the Association for Computational Linguistics (Volume 1:_
_Long_ _Papers)_, 11897–11916. Bangkok, Thailand: Associa
tion for Computational Linguistics.

Welbl, J.; Stenetorp, P.; and Riedel, S. 2018. Constructing

Datasets for Multi-hop Reading Comprehension Across Documents. _Transactions of the Association for Computational_
_Linguistics_, 6: 287–302.

Weller, O.; Boratko, M.; Naim, I.; and Lee, J. 2026. On the

Theoretical Limitations of Embedding-Based Retrieval. In
_The Fourteenth International Conference on Learning Rep-_
_resentations_ .

Welzl, E. 1991. Smallest enclosing disks (balls and ellipsoids). In Maurer, H., ed., _New_ _Results_ _and_ _New_ _Trends_ _in_
_Computer Science_, volume 555 of _Lecture Notes in Computer_
_Science_, 359–370. Springer.

Wolfe, P. 1976. Finding the nearest point in a polytope.
_Mathematical Programming_, 11(1): 128–149.

Xiong, W.; Li, X. L.; Iyer, S.; Du, J.; Lewis, P.; Wang, W. Y.;

Mehdad, Y.; Yih, W.-t.; Riedel, S.; Kiela, D.; and Oguz, B.

2021. Answering Complex Open-Domain Questions with
Multi-Hop Dense Retrieval. In _International Conference on_
_Learning Representations_ .

Yang, Z.; Qi, P.; Zhang, S.; Bengio, Y.; Cohen, W. W.;

Salakhutdinov, R.; and Manning, C. D. 2018. HotpotQA:

A Dataset for Diverse, Explainable Multi-hop Question Answering. In _Proceedings of the 2018 Conference on Empir-_
_ical Methods in_ _Natural_ _Language_ _Processing_, 2369–2380.

Brussels, Belgium: Association for Computational Linguis
tics.

Zhang, J.; Zhang, H.; Zhang, D.; Yong, L.; and Huang, S.

2024. End-to-End Beam Retrieval for Multi-Hop Question
Answering. In _Proceedings_ _of_ _the_ _2024_ _Conference_ _of_ _the_
_North_ _American_ _Chapter_ _of_ _the_ _Association_ _for_ _Computa-_
_tional Linguistics: Human Language Technologies (Volume_
_1: Long Papers)_, 1718–1731. Mexico City, Mexico: Associ
ation for Computational Linguistics.

Zhang, Y.; Li, M.; Long, D.; Zhang, X.; Lin, H.; Yang, B.;

Xie, P.; Yang, A.; Liu, D.; Lin, J.; Huang, F.; and Zhou,

J. 2025. Qwen3 Embedding: Advancing Text Embedding
and Reranking Through Foundation Models. _arXiv preprint_
_arXiv:2506.05176_ .

Zheng, L.; Chiang, W.-L.; Sheng, Y.; Zhuang, S.; Wu, Z.;

Zhuang, Y.; Lin, Z.; Li, Z.; Li, D.; Xing, E. P.; Zhang, H.;

Gonzalez, J. E.; and Stoica, I. 2023. Judging LLM-as-aJudge with MT-Bench and Chatbot Arena. In _Advances_ _in_
_Neural_ _Information_ _Processing_ _Systems_ _36:_ _Datasets_ _and_
_Benchmarks Track_ .

Zhu, A.; Hwang, A.; Dugan, L.; and Callison-Burch, C. 2024.

FanOutQA: A Multi-Hop, Multi-Document Question Answering Benchmark for Large Language Models. In _Pro-_
_ceedings of the 62nd Annual Meeting of the Association for_
_Computational Linguistics (Volume 2: Short Papers)_, 18–37.

Bangkok, Thailand: Association for Computational Linguis
tics.

**Additional Retrieval Results**

This appendix provides additional retrieval results and im
plementation details. We first test whether the spread effect

in the main paper persists when the corpus and queries are
encoded by different dense retrievers in their _native_ repre
sentation spaces. We evaluate Arctic-Embed-L, E5-Mistral
7B, EmbeddingGemma-300M, LFM2.5-350M, Nemotron
3-Embed-1B, and Qwen3-Embedding at 0.6B, 4B, and 8B

parameters. For every encoder, we use its native pool
ing rule and query/document formatting, embed the full
