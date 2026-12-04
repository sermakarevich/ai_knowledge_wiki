[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview: Controlled Five-Strategy Biomedical RAG Comparison
**In one sentence:** This paper runs a controlled comparison of five retrieval strategies — Dense Vector Search, Hybrid BM25 + Dense, Cross-Encoder Reranking, Multi-Query Expansion, and MMR — in a fixed biomedical QA RAG pipeline and finds Cross-Encoder Reranking best overall while all RAG conditions vastly beat no-context generation.
## Key points
- Controlled design isolates retrieval: fixed GPT-4o-mini generator, ChromaDB vector store, and OpenAI text-embedding-3-small embeddings so differences are attributable to retrieval alone.
- Evaluation uses 250 QA pairs from the rag-mini-bioasq (BioASQ preprocessed subset) with four DeepEval metrics — contextual precision, contextual recall, faithfulness, answer relevancy — each with 95% confidence intervals over 250 samples, plus a no-context ablation as lower bound.
- Cross-Encoder Reranking achieves the best composite score (0.827) and highest contextual precision (0.852), attributed to query-document interaction.
- Dense baseline composite (0.822) falls within 0.005 points of the top strategy, making it a near-top performer.
- Multi-Query Expansion, despite recall-oriented design, produces the weakest contextual precision (0.671), suggesting naive query diversification introduces retrieval noise.
- MMR sacrifices answer relevancy for diversity, while hybrid, reranking, and expansion trade-offs are evaluated head-to-head under identical conditions.
- All RAG conditions dramatically outperform no-context ablation on answer relevancy (0.658–0.701 vs. 0.287), confirming practical value of retrieval.
---
## Abstract
**Covers:** Abstract (paper title, authors, strategies, setup, headline results)

Benchmarking Retrieval Strategies for Biomedical Retrieval-Augmented Generation: A Controlled Empirical Study — Devi Prasad Bal and Subhashree Puhan, The University of Texas at Austin.

| Element | Value |
| --- | --- |
| Strategies compared (5) | Dense Vector Search; Hybrid BM25 + Dense retrieval; Cross-Encoder Reranking; Multi-Query Expansion; Maximal Marginal Relevance (MMR) |
| Fixed generator | GPT-4o-mini |
| Vector store | ChromaDB |
| Embeddings | OpenAI text-embedding-3-small |
| Dataset | 250 QA pairs from preprocessed BioASQ subset (rag-mini-bioasq) |
| Metrics (DeepEval, 4) | contextual precision, contextual recall, faithfulness, answer relevancy, each with 95% confidence intervals over 250 samples |
| Extra condition | no-context ablation as lower bound |
| Code | https://github.com/deviprasadbal/RAGHealthcareRetrievalStrategies |

Headline results (verbatim quantities):

- "Cross-Encoder Reranking achieves the best composite score (0.827) and highest contextual precision (0.852), confirming that query-document interaction yields measurable retrieval gains."
- "Multi-Query Expansion, despite its recall-oriented design, produces the weakest contextual precision (0.671), suggesting naive query diversification introduces retrieval noise."
- "MMR sacrifices answer relevancy for diversity, while the Dense baseline (composite 0.822) falls within 0.005 points of the top strategy."
- "All RAG conditions dramatically outperform the no-context ablation on answer relevancy (0.658–0.701 vs. 0.287), confirming the practical value of retrieval."

Keywords: Retrieval-Augmented Generation, biomedical question answering, information retrieval, dense retrieval, hybrid search, cross-encoder reranking, multi-query expansion, maximal marginal relevance, BioASQ, RAG evaluation, DeepEval.

## Introduction
**Covers:** Section 1 (motivation, RAG fit, retriever design space, gap, contributions)

- LLMs have "two fundamental weaknesses": knowledge frozen at training time and hallucination ("plausible-sounding but factually incorrect statements"); in biomedical/clinical contexts (drug interactions, diagnostic criteria, treatment protocols) "accuracy is not a design aspiration—it is a patient-safety requirement."
- RAG "coupling the LLM with a real-time information retrieval component": at inference the system "fetches relevant document passages from an external corpus and injects them into the prompt as a numbered retrieved-context block," shown to reduce hallucination and enable citation; "a natural fit for high-stakes applications such as clinical decision support and biomedical literature synthesis."
- "The retrieval component determines how much of that potential the system can actually realize. A retriever that returns irrelevant or redundant passages actively hurts generation quality, regardless of how capable the LLM is."
- Design space lists: dense bi-encoder search, sparse BM25, hybrid combinations, cross-encoder reranking, LLM-based query expansion, diversity-aware MMR selection.
- Gap claimed: "very few studies directly compare multiple strategies within a single, controlled biomedical RAG pipeline while simultaneously reporting retrieval-quality and generation-quality metrics at the level of statistical confidence intervals."
- This paper: modular RAG benchmark on BioASQ under identical generation and embedding conditions; DeepEval framework with four metrics defined as contextual precision ("signal-to-noise ratio in the retrieved context"), contextual recall ("coverage of necessary evidence"), faithfulness ("factual consistency of the generated answer with the provided context"), answer relevancy ("responsiveness of the answer to the question"); plus no-context ablation and 95% confidence intervals "to distinguish genuine strategy differences from sampling noise."
- Contributions (3): (1) end-to-end reproducible pipeline (data loading, chunking, embedding, retrieval, generation, metric computation) with every hyperparameter version-controlled in a single config file; (2) controlled comparison of five strategies on 250 BioASQ QA pairs with per-metric means and 95% CIs plus no-context lower bound; (3) actionable evidence-grounded guidance comparing the four metrics across strategies.

## Related Work
**Covers:** Section 2 (RAG, IR methods, biomedical QA, automated evaluation)

### 2.1 Retrieval-Augmented Generation
- Lewis et al. introduced RAG pairing a dense retriever with a seq2seq generator; surveys catalogued diversification "from single-hop retrieval to iterative, self-reflective pipelines"; biomedical applications cited: clinical QA, drug discovery literature synthesis, semantic indexing; this work "isolating the retrieval component as the sole experimental variable within a fixed biomedical QA setting."

### 2.2 Information Retrieval Methods
- BM25 (Robertson and Zaragoza) "remains competitive because it matches exact medical terms—drug names, gene identifiers, anatomical structures—without depending on training-data coverage."
- Dense retrieval (DPR, Contriever, ANCE) "captures semantic similarity through learned embeddings, handling paraphrases and synonymy that confound BM25."
- Hybrid approaches "attempt to capture both strengths; Reciprocal Rank Fusion (RRF) is a common score-combination technique that is parameter-light."
- Cross-encoder reranking (Nogueira and colleagues): "refines an initial candidate pool by jointly encoding query and document tokens, enabling token-level attention across both"; "linear cost in the candidate pool size, making it suitable as a second stage that operates over a small pool rather than the full corpus."
- Multi-query expansion: "generating several rephrased versions of the original query, retrieving independently for each, and returning a deduplicated pool ranked by how frequently each passage was retrieved across variants."
- MMR (Carbonell and Goldstein): "reduce redundancy in retrieved sets through iterative selection of diverse, relevant candidates."

### 2.3 Biomedical Question Answering
- BioASQ: "long-running benchmark for large-scale biomedical semantic indexing and question answering, drawing questions from domain experts and grounding answers in PubMed abstracts"; rag-mini-bioasq subset "provides pre-curated corpus and QA pairs in a format designed for RAG pipeline evaluation."
- Biomedical language challenge: "polysemy, dense use of abbreviations, and fine-grained entity relationships"; Soong et al. "explicitly showed that retrieval quality has an outsized impact on LLM accuracy for biomedical queries relative to open-domain settings."

### 2.4 Automated RAG Evaluation
- "Human evaluation of RAG systems is expensive and difficult to replicate"; RAGAS and DeepEval provide LLM-based automatic metrics decomposing quality into complementary dimensions.
- Faithfulness "measures whether a generated answer makes only claims supported by the provided context—a critical property for safety-sensitive applications"; answer relevancy "captures whether the response actually addresses the question posed."
- Caveat: automatic metrics have "known limitations, particularly when the same model acts as both generator and judge (a circularity we discuss in Section 7)"; still provide "reproducible, scalable signal that correlates with human judgment"; Reimers and Gurevych work on sentence embeddings "underpins the similarity calculations used within several of these metrics."

## System Design and Methodology (start)
**Covers:** Section 3.1 Pipeline Architecture (chunk cuts off at 3.2 Dataset header)

- Pipeline has four sequential phases: "(1) data ingestion and validation, (2) embedding and vector index construction, (3) per-strategy retrieval and generation, and (4) metric computation and visualization"; each phase "implemented as a standalone Python script that reads from a single YAML configuration file," so "any researcher can re-run the exact experiment by changing a single file."
- "The retrieval strategy is the only component that varies across experimental conditions. Embedding model, vector store, generation model, prompt template, chunking parameters, and evaluation sample are held constant."
- "LangChain v0.2.17 provides the integration layer"; each strategy "encapsulated behind a common BaseRetriever interface, so the downstream pipeline code is completely blind to which strategy is active."
