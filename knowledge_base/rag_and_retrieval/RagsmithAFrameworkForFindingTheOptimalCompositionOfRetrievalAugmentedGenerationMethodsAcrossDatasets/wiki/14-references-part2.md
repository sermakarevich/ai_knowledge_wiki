[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References Part 2 — Bibliography Tail [57]–[101]
**In one sentence:** This chunk is the paper's bibliography tail (pages 42–45), listing references [57] through [101] spanning scientific claim verification, biomedical/legal retrievers, automated RAG frameworks, evaluation toolkits, self-reflective/agentic RAG, and retrieval theory.
## Key points
- The chunk contains only bibliography entries [57]–[101] on pages 42–45, with no methods, results, or argumentative claims.
- Entries [57]–[60] cover scientific-domain retrieval: Logan IV et al. (EMNLP 2021) on scientific claim verification with retrieval, BioBERT (Bioinformatics vol. 36, no. 4, pp. 1234–1240, 2020), SciNCL (EMNLP 2022), and LinkBERT (ICLR 2022).
- Entries [61]–[62] cover legal-domain resources: JEC-QA (COLING 2020) and LexGLUE (ACL 2021).
- Entries [63]–[69] cover automated/adaptive RAG frameworks: AutoRAG/Auto-RAG (2024), the Auto-RAG project repository, and three DSPy sources (2025 overviews/repositories plus Khattab et al. 2024 compiling declarative LM calls into self-improving pipelines).
- Entries [70]–[74] cover RAG evaluation and debugging: RAGAS automated evaluation and documentation (2024–2025), a telecom-domain RAGAS case study (2024), and RAGXplain system plus technical report (2025).
- Entries [75]–[82] cover self-reflective and agentic retrieval: two Self-RAG entries (2023 arXiv and 2024 ICLR oral), the Self-RAG project page, LangChain agentic RAG (2025), DPR (EMNLP 2020), retrieval-augmented conversation (EMNLP 2021 Findings), RARR (arXiv:2210.08726), active retrieval (arXiv:2305.06983), and ReAct (arXiv:2210.03629).
- Entries [83]–[101] cover query reformulation, retrieval theory, and synthesis: dsRAG (2024), Mahabharata RAG comparison (ICCRD 2025, pp. 216–227), hypothetical prompt embeddings (SSRN 2024), MultiQueryRetriever docs, RAG-Fusion (arXiv:2402.03367), RQ-RAG (arXiv:2404.00610), Step-Back prompting (arXiv:2310.06117), HyDE-style/zero-shot dense retrieval (ACL 2023, pp. 1762–1777), query rewriting (EMNLP 2023, pp. 5303–5315), dense-retrieval survey (arXiv:2211.14876), BM25 framework (FnTIR vol. 3, no. 4, pp. 333–389, 2009), fusion functions (TOIS vol. 42, Aug. 2023), GraphRAG (arXiv:2501.00309), shallow cross-encoders (arXiv:2403.20222), AutoRAG optimization framework (arXiv:2410.20878), SPLADE reranking comparison (SIGIR '23), and LlamaIndex Tree-summarize/Refine API references.
---
## Scientific and biomedical retrieval [57]–[60]
**Covers:** references [57]–[60], p. 42

| # | Citation (verbatim) |
| --- | --- |
| [57] | R. L. Logan IV, M. E. Peters, S. Singh, and M. Gardner, "Scientific claim verification with retrieval," in Proceedings of the 2021 Conference on Empirical Methods in Natural Language Processing (EMNLP), 2021. |
| [58] | J. Lee, W. Yoon, S. Kim, D. Kim, S. Kim, C. H. So, and J. Kang, "Biobert: a pre-trained biomedical language representation model for biomedical text mining," Bioinformatics, vol. 36, no. 4, pp. 1234–1240, 2020. |
| [59] | T. Gao, X. Wu, and D. Chen, "Scincl: Self-supervised contrastive learning of scientific document representations," in Proceedings of the 2022 Conference on Empirical Methods in Natural Language Processing (EMNLP), 2022. |
| [60] | M. Yasunaga, H. Ren, A. Bosselut, P. Liang, and J. Leskovec, "Linkbert: Pretraining language models with document links," in International Conference on Learning Representations (ICLR), 2022. |

## Legal-domain datasets [61]–[62]
**Covers:** references [61]–[62], p. 42

| # | Citation (verbatim) |
| --- | --- |
| [61] | H. Zhong, Z. Guo, C. Tu, C. Xiao, Z. Liu, and M. Sun, "Jec-qa: A legal-domain question answering dataset," in Proceedings of the 28th International Conference on Computational Linguistics (COLING), 2020. |
| [62] | I. Chalkidis, M. Fergadiotis, P. Malakasiotis, N. Aletras, and I. Androutsopoulos, "Lexglue: A benchmark dataset for legal language understanding in english," in Proceedings of the 59th Annual Meeting of the Association for Computational Linguistics (ACL), 2021. |

## Automated and declarative RAG frameworks [63]–[69]
**Covers:** references [63]–[69], pp. 42–43

| # | Citation (verbatim) |
| --- | --- |
| [63] | J. Kim, S. Park, H. Lee, and K. Cho, "Autorag: Automated retrieval-augmented generation pipeline search for domain adaptation," 2024. Proposes automatic selection of retriever/generator modules tailored to a given dataset. |
| [64] | T. Yu, R. Chen, X. Wang, and Z. Liu, "Auto-rag: Autonomous iterative retrieval-oriented generation," 2024. Describes LLM-driven iterative retrieval planning and refinement during answer generation. |
| [65] | T. Yu and collaborators, "Auto-rag project repository," 2024. Open-source implementation of iterative, agent-driven retrieval loops for RAG. |
| [66] | O. Khattab, K. Santhanam, H. Zhang, and M. Zaharia, "Dspy: Declarative self-improving language model pipelines," 2025. Project overview describing DSPy as a framework for compiling LLM pipelines with tunable modules and learned prompts. |
| [67] | O. Khattab and collaborators, "Dspy source repository," 2025. Open-source code for DSPy optimizers and declarative pipeline specifications. |
| [68] | O. Khattab, K. Santhanam, H. Zhang, and M. Zaharia, "Optimizers in dspy for prompt and module tuning," 2025. Technical description of DSPy's automated prompt optimization and module selection routines. |
| [69] | O. Khattab, K. Santhanam, H. Zhang, et al., "Dspy: Compiling declarative language model calls into self-improving pipelines," 2024. Introduces DSPy and shows automatic prompt/module tuning for multi-stage LLM workflows, including RAG-style QA. |

## Evaluation and debugging [70]–[74]
**Covers:** references [70]–[74], p. 43

| # | Citation (verbatim) |
| --- | --- |
| [70] | S. Es, A. Pagnoni, and contributors, "Ragas: Automated evaluation of retrieval-augmented generation," 2024. LLM-based metrics for faithfulness, context relevance, and answer relevance in RAG systems. |
| [71] | S. Es and contributors, "Ragas documentation," 2025. Reference-free and reference-based quality metrics for RAG evaluation, plus integration guidance. |
| [72] | P. Sharma, A. Banerjee, and R. Patel, "Evaluating retrieval-augmented assistants in the telecom domain with ragas," 2024. Case study applying RAGAS-style metrics to customer-support QA in a domain-specific knowledge base. |
| [73] | Y. Zhang, D. Lee, R. Kumar, and A. Gupta, "Ragxplain: Explaining and debugging retrieval-augmented generation pipelines," 2025. System that surfaces retrieval/ranking/synthesis failure modes and recommends fixes. |
| [74] | Y. Zhang, D. Lee, R. Kumar, and A. Gupta, "Ragxplain technical report," 2025. Extended technical report and ablation studies for RAGXplain, including actionable debugging signals. |

## Self-reflective and agentic RAG foundations [75]–[82]
**Covers:** references [75]–[82], pp. 43–44

| # | Citation (verbatim) |
| --- | --- |
| [75] | A. Asai, S. Min, E. Wu, D. Chen, H. Hajishirzi, and P. Lewis, "Self-rag: Learning to retrieve, generate, and critique for improved factuality," 2023. Introduces a self-reflective RAG model that triggers retrieval on demand and critiques its own factuality. |
| [76] | A. Asai and collaborators, "Self-rag project page," 2025. Summary of Self-RAG methodology, control tokens, and empirical gains in factual grounding. |
| [77] | LangChain, "Agentic rag in langchain," 2025. Guide to multi-step, tool-using retrieval loops driven by an LLM agent. |
| [78] | V. Karpukhin, B. Oguz, S. Min, P. Lewis, L. Wu, S. Edunov, D. Chen, and W.-t. Yih, "Dense passage retrieval for open-domain question answering," in Empirical Methods in Natural Language Processing (EMNLP), 2020. |
| [79] | K. Shuster, S. Poff, M. Chen, D. Kiela, and J. Weston, "Retrieval augmentation reduces hallucination in conversation," in Findings of the Association for Computational Linguistics: EMNLP 2021, 2021. |
| [80] | L. Gao, J. Schulman, J. Hilton, L. Ouyang, et al., "Rarr: Researching and revising what language models say, using retrieval," arXiv preprint arXiv:2210.08726, 2023. |
| [81] | G. Mialon, J. R. Dimech, A. Singh, et al., "Active retrieval augmented generation," arXiv preprint arXiv:2305.06983, 2023. |
| [82] | S. Yao, J. Zhao, D. Yu, N. Du, T. Yu, I. Shafran, S. Narayanan, D. Zhou, and O. Chen, "React: Synergizing reasoning and acting in language models," arXiv preprint arXiv:2210.03629, 2023. |

## Query reformulation, retrieval theory, and synthesis [83]–[101]
**Covers:** references [83]–[101], pp. 44–45

| # | Citation (verbatim) |
| --- | --- |
| [83] | Z. McCormick and N. McCormick, "dsrag: High-performance retrieval engine for unstructured data," 2024. Accessed: 2025-08-12. |
| [84] | G. V. K, V. M. S, S. G. Raolji, and B. Das, "Comparative analysis of advanced rag techniques using mahabharata," in 2025 IEEE 17th International Conference on Computer Research and Development (ICCRD), pp. 216–227, 2025. |
| [85] | D. Vake, J. Vičič, and A. Tošić, "Bridging the question-answer gap in retrieval-augmented generation: Hypothetical prompt embeddings," SSRN Electronic Journal, 2024. Available at SSRN, accessed 2025-08-12. |
| [86] | "How to use the multiqueryretriever." https://python.langchain.com/docs/how_to/MultiQueryRetriever/, 2024. [Accessed: 2025-08-12]. |
| [87] | Z. Rackauckas, "Rag-fusion: a new take on retrieval-augmented generation," arXiv preprint arXiv:2402.03367, 2024. |
| [88] | C.-M. Chan, C. Xu, R. Yuan, H. Luo, W. Xue, Y. Guo, and J. Fu, "Rq-rag: Learning to refine queries for retrieval augmented generation," arXiv preprint arXiv:2404.00610, 2024. |
| [89] | H. S. Zheng, S. Mishra, X. Chen, H.-T. Cheng, E. H. Chi, Q. V. Le, and D. Zhou, "Take a step back: Evoking reasoning via abstraction in large language models," arXiv preprint arXiv:2310.06117, 2023. |
| [90] | L. Gao, X. Ma, J. Lin, and J. Callan, "Precise zero-shot dense retrieval without relevance labels," in Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 1762–1777, 2023. |
| [91] | X. Ma, Y. Gong, P. He, H. Zhao, and N. Duan, "Query rewriting in retrieval-augmented large language models," in Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, pp. 5303–5315, 2023. |
| [92] | W. X. Zhao, J. Liu, R. Ren, and J.-R. Wen, "Dense text retrieval based on pretrained language models: A survey," arXiv preprint arXiv:2211.14876, 2022. |
| [93] | S. Robertson and H. Zaragoza, "The probabilistic relevance framework: Bm25 and beyond," Foundations and Trends® in Information Retrieval, vol. 3, no. 4, pp. 333–389, 2009. |
| [94] | S. Bruch, S. Gai, and A. Ingber, "An analysis of fusion functions for hybrid retrieval," ACM Trans. Inf. Syst., vol. 42, Aug. 2023. |
| [95] | H. Han, Y. Wang, H. Shomer, K. Guo, J. Ding, Y. Lei, M. Halappanavar, R. A. Rossi, S. Mukherjee, X. Tang, et al., "Retrieval-augmented generation with graphs (graphrag)," arXiv preprint arXiv:2501.00309, 2025. |
| [96] | A. V. Petrov, S. MacAvaney, and C. Macdonald, "Shallow cross-encoders for low-latency retrieval," arXiv preprint arXiv:2403.20222, 2024. |
| [97] | D. Kim, B. Kim, D. Han, and M. Eibich, "Autorag: Automated framework for optimization of retrieval augmented generation pipeline," arXiv preprint arXiv:2410.20878, 2024. |
| [98] | H. Déjean, S. Clinchant, and T. Formal, "A thorough comparison of cross-encoders and llms for reranking splade," in Proceedings of the 46th International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR '23), 2023. |
| [99] | "Tree summarize – llamaindex api reference." https://docs.llamaindex.ai/en/stable/api_reference/response_synthesizers/tree_summarize/, 2025. [Accessed: 2025-08-12]. |
| [100] | "Refine – llamaindex api reference." https://docs.llamaindex.ai/en/stable/api_reference/response_synthesizers/refine/, 2025. [Accessed: 2025-08-12]. |
| [101] | A. Asai, Z. Wu, Y. Wang, A. Sil, and H. Hajishirzi, "Self-rag: Learning to retrieve, generate, and critique through self-reflection," in The Twelfth International Conference on Learning Representations (ICLR) (oral presentation), 2024. |
