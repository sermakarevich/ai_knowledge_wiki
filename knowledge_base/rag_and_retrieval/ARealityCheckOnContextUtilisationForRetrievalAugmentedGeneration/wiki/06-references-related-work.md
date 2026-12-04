[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References — Related Work on RAG Evaluation and Interpretability
**In one sentence:** This chunk is a bibliography fragment listing cited works on RAG retrieval granularity, RAG robustness, knowledge conflicts, context utilisation, and LLM factuality/interpretability.
## Key points
- Dense X retrieval (Chen et al. 2024, EMNLP 2024, pp. 15159–15177) is cited on what retrieval granularity to use.
- Typos/genetic attack on the RAG pipeline (Cho et al. 2024, Findings of EMNLP 2024, pp. 2826–2844) is cited on low-level perturbations simulating documents in the wild.
- Missing counter-evidence work (Glockner et al. 2022, EMNLP 2022, pp. 5916–5936) and AmbiFC (Glockner et al. 2024, TACL 12:1–18) are cited on fact-checking realism and ambiguous claims with evidence.
- Context-utilisation references include CUB (Hagström et al. 2025, arXiv:2505.16518) and context utilisation in summarisation (Ravaut et al. 2024, ACL 2024, pp. 2764–2781).
- Knowledge/memory-conflict references include Jin et al. 2024 (Findings of ACL 2024, pp. 1193–1215), Kortukov et al. 2024 (First Conference on Language Modeling), Longpre et al. 2021 (EMNLP 2021, pp. 7052–7063), and Ortu et al. 2024 (ACL 2024, pp. 8420–8436).
- Retrieval-augmented generation survey (Gao et al. 2024, arXiv:2312.10997) and RAG vs. long-context hybrid study (Li et al. 2024b, EMNLP 2024 Industry Track, pp. 881–893) are cited.
- Pythia suite (Biderman et al. 2023, ICML PMLR vol. 202, pp. 2397–2430) and Llama 3 herd of models (Grattafiori et al. 2024, arXiv:2407.21783) are cited as model resources.
---
## RAG retrieval and robustness
**Covers:** Chen et al. 2024; Cho et al. 2024; Gao et al. 2024; Li et al. 2024b; Katsimpras and Paliouras 2024

- Tong Chen et al. 2024. "Dense X retrieval: What retrieval granularity should we use?" In Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing, pages 15159–15177, Miami, Florida, USA.
- Sukmin Cho et al. 2024. "Typos that broke the RAG's back: Genetic attack on RAG pipeline by simulating documents in the wild via low-level perturbations." In Findings of the Association for Computational Linguistics: EMNLP 2024, pages 2826–2844, Singapore.
- Yunfan Gao et al. 2024. "Retrieval-augmented generation for large language models: A survey." Preprint, arXiv:2312.10997.
- Zhuowan Li et al. 2024b. "Retrieval augmented generation or long-context LLMs? a comprehensive study and hybrid approach." In Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing: Industry Track, pages 881–893, Miami, Florida, US.
- Georgios Katsimpras and Georgios Paliouras. 2024. "GENRA: Enhancing zero-shot retrieval with rank aggregation." In Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing, pages 7566–7577, Miami, Florida, USA.

## Context utilisation and fact-checking
**Covers:** Hagström et al. 2025; Ravaut et al. 2024; Glockner et al. 2022; Glockner et al. 2024; Guo et al. 2022; Fan et al. 2020

- Lovisa Hagström et al. 2025. "Cub: Benchmarking context utilisation techniques for language models." Preprint, arXiv:2505.16518.
- Mathieu Ravaut et al. 2024. "On context utilization in summarization with large language models." In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages 2764–2781, Bangkok, Thailand.
- Max Glockner, Yufang Hou, and Iryna Gurevych. 2022. "Missing counter-evidence renders NLP fact-checking unrealistic for misinformation." In Proceedings of the 2022 Conference on Empirical Methods in Natural Language Processing, pages 5916–5936, Abu Dhabi, UAE.
- Max Glockner et al. 2024. "AmbiFC: Fact-Checking Ambiguous Claims with Evidence." Transactions of the Association for Computational Linguistics, 12:1–18.
- Zhijiang Guo, Michael Schlichtkrull, and Andreas Vlachos. 2022. "A survey on automated fact-checking." Transactions of the Association for Computational Linguistics, 10:178–206.
- Angela Fan et al. 2020. "Generating fact checking briefs." In Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP), pages 7147–7161, Online.

## Knowledge conflicts and interpretability
**Covers:** Jin et al. 2024; Kortukov et al. 2024; Longpre et al. 2021; Ortu et al. 2024; Geva et al. 2023; Feder et al. 2022

- Zhuoran Jin et al. 2024. "Cutting off the head ends the conflict: A mechanism for interpreting and mitigating knowledge conflicts in language models." In Findings of the Association for Computational Linguistics: ACL 2024, pages 1193–1215, Bangkok, Thailand.
- Evgenii Kortukov et al. 2024. "Studying large language model behaviors under context-memory conflicts with real documents." In First Conference on Language Modeling.
- Shayne Longpre et al. 2021. "Entity-based knowledge conflicts in question answering." In Proceedings of the 2021 Conference on Empirical Methods in Natural Language Processing, pages 7052–7063, Online and Punta Cana, Dominican Republic.
- Francesco Ortu et al. 2024. "Competition of mechanisms: Tracing how language models handle facts and counterfactuals." In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages 8420–8436, Bangkok, Thailand.
- Mor Geva et al. 2023. "Dissecting recall of factual associations in auto-regressive language models." In Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, pages 12216–12235.
- Amir Feder et al. 2022. "Causal inference in natural language processing: Estimation, prediction, interpretation and beyond." Transactions of the Association for Computational Linguistics, 10:1138–1158.

## Models and claim-verification resources
**Covers:** Biderman et al. 2023 (Pythia); Grattafiori et al. 2024 (Llama 3); Chen et al. 2022; Kasai et al. 2023; misc. verification datasets

- Stella Biderman et al. 2023. "Pythia: A suite for analyzing large language models across training and scaling." In Proceedings of the 40th International Conference on Machine Learning, volume 202 of Proceedings of Machine Learning Research, pages 2397–2430. PMLR.
- Aaron Grattafiori et al. 2024. "The llama 3 herd of models." Preprint, arXiv:2407.21783.
- Jifan Chen, Aniruddh Sriram, Eunsol Choi, and Greg Durrett. 2022. "Generating literal and implied subquestions to fact-check complex claims." In Proceedings of the 2022 Conference on Empirical Methods in Natural Language Processing, pages 3495–3516, Abu Dhabi, UAE.
- Jungo Kasai et al. 2023. "Realtime QA: What's the answer right now?" In Thirty-seventh Conference on Neural Information Processing Systems Datasets and Benchmarks Track.
- Martin Fajcik, Petr Motlicek, and Pavel Smrz. 2023. "Claim-dissector: An interpretable fact-checking system with joint re-ranking and veracity prediction." In Findings of the Association for Computational Linguistics: ACL 2023, pages 10184–10205, Toronto, Canada.
- Yichen Jiang et al. 2020. "HoVer: A dataset for many-hop fact extraction and claim verification." In Findings of the Association for Computational Linguistics: EMNLP 2020, pages 3441–3460, Online.

**Covers:** chunk 06-stella-biderman-hailey-schoelkopf-quentin-gregor.md (bibliography fragment, lines 1–235); plan.md slot 6, page 06-references-related-work.md
