[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# FiD-Era Retrieval-Generation References ([81]–[116])
**In one sentence:** This chunk is a bibliography batch (references [81]–[116], survey pp. 29–31) listing 2020–2026 works on passage-retrieval fusion, efficient decoding and compression, retrieval-integrated language models, iterative/adaptive RAG, and early agentic search-and-reason methods.
## Key points
- [81] Gautier Izacard and Edouard Grave (EACL 2021) is cited for leveraging passage retrieval with generative models for open-domain question answering.
- [82]–[85] form an efficiency and compression group: FiD-Light efficient retrieval-augmented generation (SIGIR 2023), context embeddings for efficient answer generation (WSDM 2025), xRAG extreme compression to one token (NeurIPS 2024), and ReFrag rethinking RAG decoding (arXiv 2025).
- [86]–[89] form a retrieval-integrated language-model group: RETRO improving LMs by retrieving from trillions of tokens (ICML 2022), nearest-neighbor LMs (ICLR 2020) and efficient nearest-neighbor LMs (EMNLP 2021), and REST retrieval-based speculative decoding (NAACL 2024).
- [90]–[94] cover black-box, parametric, and looped generation: REPLUG retrieval-augmented black-box LMs (NAACL 2024), parametric RAG (arXiv 2025), unifying external and parametric knowledge for medical QA (arXiv 2025), generator-retriever-generator for ODQA (arXiv 2024), and BlendFilter query-generation blending plus knowledge filtering (EMNLP 2024).
- [95]–[104] cover interleaved, iterative, and self-reflective retrieval: IRCoT interleaving retrieval with chain-of-thought (ACL 2023), iterative retrieval-generation synergy (EMNLP Findings 2023), active retrieval (EMNLP 2023), self-memory (NeurIPS 2023), ReflectiveRAG adaptivity (EACL Industry 2026), Q-RAG value-based embedder training (ICLR 2026), tree of clarifications (EMNLP 2023), RA-ISF iterative self-feedback (ACL Findings 2024), TreeRare syntax-tree guidance (EMNLP 2025), and Self-RAG self-reflection (ICLR 2024).
- [105]–[116] cover multi-agent and agentic search-and-reason methods: MA-RAG collaborative chain-of-thought (arXiv 2025), Graph-R1 agentic GraphRAG via RL (arXiv 2026), Search-R1 reasoning with search engines via RL (2025), Search-O1 agentic search-enhanced reasoning models (EMNLP 2025), DeepRAG step-by-step retrieval (ICLR 2026), HiPRAG hierarchical process rewards (ICLR 2026), Search-R2 actor-refiner collaboration (arXiv 2026), JADE strategic-operational gap in dynamic agentic RAG (arXiv 2026), A-RAG hierarchical retrieval interfaces (arXiv 2026), DocNavRAG document-structured graph with stateful evidence (arXiv 2026), VecTree-RAG vector-plus-tree retrieval (arXiv 2026), and chain-of-retrieval augmented generation (NeurIPS 2025).
---
## Fusion, efficiency, and compression ([81]–[85])
**Covers:** Refs [81]–[85], survey p. 29

| Ref | Authors | Title (verbatim) | Venue / year |
|-----|---------|------------------|--------------|
| [81] | Gautier Izacard and Edouard Grave | "Leveraging passage retrieval with generative models for open domain question answering" | Proc. 16th EACL Main Volume, 2021 |
| [82] | Sebastian Hofstätter, Jiecao Chen, Karthik Raman, and Hamed Zamani | "Fid-light: Efficient and effective retrieval-augmented text generation" | Proc. 46th SIGIR, 2023 |
| [83] | David Rau, Shuai Wang, Hervé Déjean, Stéphane Clinchant, and Jaap Kamps | "Context embeddings for efficient answer generation in retrieval-augmented generation" | Proc. 18th WSDM, 2025 |
| [84] | Xin Cheng, Xun Wang, Xingxing Zhang, Tao Ge, Si-Qing Chen, Furu Wei, Huishuai Zhang, and Dongyan Zhao | "xrag: Extreme context compression for retrieval-augmented generation with one token" | NeurIPS, 2024 |
| [85] | Xiaoqiang Lin, Aritra Ghosh, Bryan Kian Hsiang Low, Anshumali Shrivastava, and Vijai Mohan | "Refrag: Rethinking rag based decoding" | 2025 (arXiv:2509.01092) |

## Retrieval-integrated language models and decoding ([86]–[89])
**Covers:** Refs [86]–[89], survey pp. 29–30

| Ref | Authors | Title (verbatim) | Venue / year |
|-----|---------|------------------|--------------|
| [86] | Sebastian Borgeaud et al. | "Improving language models by retrieving from trillions of tokens" | Proc. 39th ICML, 2022 |
| [87] | Urvashi Khandelwal, Omer Levy, Dan Jurafsky, Luke Zettlemoyer, and Mike Lewis | "Generalization through memorization: Nearest neighbor language models" | ICLR, 2020 |
| [88] | Junxian He, Graham Neubig, and Taylor Berg-Kirkpatrick | "Efficient nearest neighbor language models" | Proc. EMNLP 2021 |
| [89] | Zhenyu He, Zexuan Zhong, Tianle Cai, Jason Lee, and Di He | "REST: Retrieval-based speculative decoding" | Proc. NAACL HLT Vol. 1, 2024 |

## Black-box, parametric, and looped generation ([90]–[94])
**Covers:** Refs [90]–[94], survey p. 30

| Ref | Authors | Title (verbatim) | Venue / year |
|-----|---------|------------------|--------------|
| [90] | Weijia Shi et al. | "REPLUG: Retrieval-augmented black-box language models" | Proc. NAACL HLT Vol. 1, 2024 |
| [91] | Weihang Su et al. | "Parametric retrieval augmented generation" | 2025 (arXiv:2501.15915) |
| [92] | Lei Li, Xiao Zhou, Yingying Zhang, and Xian Wu | "From retrieval to generation: Unifying external and parametric knowledge for medical question answering" | 2025 (arXiv:2510.18297) |
| [93] | Abdelrahman Abdallah and Adam Jatowt | "Generator-retriever-generator approach for open-domain question answering" | 2024 (arXiv:2307.11278) |
| [94] | Haoyu Wang et al. | "BlendFilter: Advancing retrieval-augmented large language models via query generation blending and knowledge filtering" | Proc. EMNLP 2024 |

## Iterative, adaptive, and self-reflective retrieval ([95]–[104])
**Covers:** Refs [95]–[104], survey pp. 30–31

| Ref | Authors | Title (verbatim) | Venue / year |
|-----|---------|------------------|--------------|
| [95] | Harsh Trivedi et al. | "Interleaving retrieval with chain-of-thought reasoning for knowledge-intensive multi-step questions" | Proc. 61st ACL Vol. 1, 2023 |
| [96] | Zhihong Shao et al. | "Enhancing retrieval-augmented large language models with iterative retrieval-generation synergy" | Findings of EMNLP 2023 |
| [97] | Zhengbao Jiang et al. | "Active retrieval augmented generation" | Proc. EMNLP 2023 |
| [98] | Xin Cheng et al. | "Lift yourself up: Retrieval-augmented text generation with self-memory" | NeurIPS, 2023 |
| [99] | Akshay Verma et al. | "ReflectiveRAG: Rethinking adaptivity in retrieval-augmented generation" | Proc. 19th EACL Industry Track, 2026 |
| [100] | Artyom Sorokin et al. | "Q-RAG: Long context multi-step retrieval via value-based embedder training" | 14th ICLR, 2026 |
| [101] | Gangwoo Kim et al. | "Tree of clarifications: Answering ambiguous questions with retrieval-augmented large language models" | Proc. EMNLP 2023 |
| [102] | Yanming Liu et al. | "RA-ISF: Learning to answer and understand from retrieval augmentation via iterative self-feedback" | Findings of ACL 2024 |
| [103] | Boyi Zhang, Zhuo Liu, and Hangfeng He | "TreeRare: Syntax tree-guided retrieval and reasoning for knowledge-intensive question answering" | Proc. EMNLP 2025 |
| [104] | Akari Asai et al. | "Self-RAG: Learning to retrieve, generate, and critique through self-reflection" | 12th ICLR, 2024 |

## Agentic search-and-reason methods ([105]–[116])
**Covers:** Refs [105]–[116], survey p. 31

| Ref | Authors | Title (verbatim) | Venue / year |
|-----|---------|------------------|--------------|
| [105] | Thang Nguyen, Peter Chin, and Yu-Wing Tai | "Ma-rag: Multi-agent retrieval-augmented generation via collaborative chain-of-thought reasoning" | 2025 (arXiv:2505.20096) |
| [106] | Haoran Luo et al. | "Graph-r1: Towards agentic graphrag framework via end-to-end reinforcement learning" | 2026 (arXiv:2507.21892) |
| [107] | Bowen Jin et al. | "Search-r1: Training LLMs to reason and leverage search engines with reinforcement learning" | 2nd Conf. on Language Modeling, 2025 |
| [108] | Xiaoxi Li et al. | "Search-o1: Agentic search-enhanced large reasoning models" | Proc. EMNLP 2025 |
| [109] | Xinyan Guan et al. | "DeepRAG: Thinking to retrieve step by step for large language models" | 14th ICLR, 2026 |
| [110] | Peilin Wu et al. | "HiPRAG: Hierarchical process rewards for efficient agentic retrieval augmented generation" | 14th ICLR, 2026 |
| [111] | Bowei He et al. | "Search-r2: Enhancing search-integrated reasoning via actor-refiner collaboration" | 2026 (arXiv:2602.03647) |
| [112] | Yiqun Chen et al. | "Jade: Bridging the strategic-operational gap in dynamic agentic rag" | 2026 (arXiv:2601.21916) |
| [113] | Mingxuan Du et al. | "A-rag: Scaling agentic retrieval-augmented generation via hierarchical retrieval interfaces" | 2026 (arXiv:2602.03442) |
| [114] | Dongyang Xie et al. | "Docnavrag: Document-structured graph rag with stateful evidence construction for complex document question answering" | 2026 (arXiv:2608.01565) |
| [115] | Xinyan Zhong et al. | "Vectreerag: An agentic retrieval-augmented generation framework combining vector and tree retrieval for efficiency and accuracy" | 2026 (arXiv:2607.23006) |
| [116] | Liang Wang et al. | "Chain-of-retrieval augmented generation" | NeurIPS, 2025 |

**Covers:** Refs [81]–[116], survey pp. 29–31; no prose claims beyond bibliographic facts (authors, verbatim titles, venues, years, URLs) were present in the chunk.
