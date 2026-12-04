> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Hyperparameter Tuning in RAG Systems — Early Approaches and Experimental Setup
**In one sentence:** Early RAG tuning relied on heuristics and grid search while newer methods automate search but lack explicit surrogate modeling, so this work treats RAG performance as a learnable function of configuration parameters to enable interaction analysis, efficient optimization, and cross-domain transfer.
## Key points
- Early RAG configuration used heuristic choices or manual grid search, treating design decisions as largely independent and domain-agnostic [4, 26, 27, 28, 29].
- Growth in pipeline complexity made exhaustive search insufficient, prompting dedicated optimization frameworks that formalize search over configuration spaces [30, 31, 32, 33, 34].
- Recent automated approaches treat RAG tuning as a search problem with algorithm-driven exploration, reducing manual intervention [8, 35, 36, 37].
- Existing methods focus on sequential evaluation of candidates and use surrogate models only implicitly for search guidance on a specific dataset, unlike AutoML where surrogates explicitly model hyperparameter–performance relationships [38, 39, 40].
- The authors state surrogate modeling has not previously been applied to RAG configuration spaces for interpretable analysis of parameter interactions and cross-domain optimization.
- The study defines a controlled space of 648 RAG configurations spanning document processing, retrieval, reranking, and generation, each evaluated on 50 questions per domain.
- In-domain surrogate datasets contain 648 points per domain (one per configuration with six metrics) and reach R2 ≥ 0.84 across all domains and metrics (Table 9), justifying their use as proxies for the true configuration space with SHAP-IQ [43] analysis.
---
## From heuristics to automated search
**Covers:** Related work — hyperparameter tuning in RAG systems

Early approaches to RAG configuration relied on heuristic choices or manual grid search, treating design decisions as largely independent and domain-agnostic [4, 26, 27, 28, 29].

As pipeline complexity grew, exhaustive search became insufficient, prompting dedicated optimization frameworks that formalize search over configuration spaces [30, 31, 32, 33, 34].

More recently, automated approaches treat RAG tuning as a search problem, reducing manual intervention through algorithm-driven exploration [8, 35, 36, 37].

However, existing methods primarily focus on sequential evaluation of candidate configurations and use surrogate models only implicitly for search guidance on a specific dataset. In contrast, surrogate-based optimization in AutoML explicitly models the relationship between hyperparameters and downstream performance [38, 39, 40].

> "To the best of our knowledge, surrogate modeling has not previously been applied to RAG configuration spaces for interpretable analysis of parameter interactions and cross-domain optimization."

The authors' framing:

> "In this work, we treat RAG performance as a learnable function of configuration parameters, enabling systematic analysis of interaction effects, efficient optimization without repeated pipeline evaluations, and transfer of configuration knowledge across domains."

## Experimental framework: configurable RAG system
**Covers:** Section 3 — RAG framework

Stage-wise configurable RAG system for natural-language querying of chemistry research literature, combining hybrid semantic search (dense vector + sparse full-text) with an LLM generation backend.

| Stage | Detail from chunk |
|---|---|
| Ingestion | Scientific articles parsed from PDF, cleaned, chunked |
| Indexing | PostgreSQL vector store + Meilisearch full-text engine [41], enabling simultaneous lexical and semantic retrieval |
| Multimodal | Parallel indexing of extracted figures with vision-language embeddings (OpenCLIP [42]) to surface tables and images |
| Architecture | Modular; retrieval, reranking, and generation decoupled, permitting independent configuration of embedding models, rerankers, and LLM backends |
| Evaluation | Built-in answer-quality evaluation framework |

Details in Appendix A. Implementation at https://github.com/ai-chem/ChemX-RAG.

## Benchmark and configuration space
**Covers:** Section 3 — Benchmark; RAG configuration space and evaluation metrics

Three chemistry QA datasets from SPECTRA: Oxazolidinone Antibiotics (OA), Chelate Metal Complexes (MC), and Nanozymes (NZ). Each question is linked to its source document and supporting evidence.

SPECTRA context: broader chemistry QA benchmark with more than 2000 questions across 8 subdomains and 6 scenario types of increasing complexity (description in Appendix B).

Representative subset per dataset: 50 question–answer pairs covering 5 single-turn scenarios (10 questions per scenario), chosen for balanced coverage and feasible runtime/cost for hundreds of configurations. Datasets at https://github.com/ai-chem/RAG-system-design.

Configuration space: 648 possible configurations (Figure 1B), spanning document processing, retrieval, reranking, and generation. Each configuration evaluated on 50 questions per domain; per-metric average yields a single performance vector per configuration and domain.

| Metric group | Metric | What it measures (per chunk) |
|---|---|---|
| Retrieval | Golden DOI Recall | Whether at least one relevant document is retrieved |
| Retrieval | Golden DOI MRR | How highly the correct document is ranked |
| Generation | Cosine Similarity | Embedding-based semantic similarity to reference |
| Generation | BERTScore Recall | Semantic coverage using contextual embeddings |
| Generation | ROUGE-L Recall | Sequence overlap |
| Generation | Scientific Fact Recall | Domain-specific correctness |

See Appendix D for metric details.

## Corpus-level features and workflow
**Covers:** Section 3 — Corpus-level features; Experimental workflow

Corpus descriptors per article corpus, used to model domain-dependent performance and generalize across domains (full definitions in Appendix C):

| Group | Features |
|---|---|
| Statistical | Number of documents; average document length (tokens); std of document lengths; total tokens |
| Structural | Fraction with tables; fraction with figures; average sections per document; average references per document |
| Linguistic | Average sentence length (words); unique tokens; unique/total token ratio; fraction of domain-specific terms; fraction of text with chemical formulas or LaTeX |
| Embedding-based | Variance of document embeddings; average cosine similarity between document embeddings; k-means cluster count |

Workflow stages (Figure 1): select 3 QA datasets (OA, MC, NZ; five scenarios; 150 questions total) → define 648-setting configuration space → evaluate each configuration with retrieval + generation metrics → extract corpus-level descriptors (scale, structure, language, semantics) → aggregate into configuration–performance datasets → train surrogates mapping RAG parameters (+ corpus features in cross-domain settings) to metrics → use surrogates to explore and optimize the design space.

## Surrogate datasets (start of results)
**Covers:** Section 4.1 — Surrogate Modeling of RAG Design Space (opening)

For each of the three domains, a supervised dataset of 648 points; each point is one RAG configuration plus six evaluation metrics from running the system. Datasets released at https://github.com/ai-chem/RAG-system-design; implementation details in Appendix E.

> "Given the strong predictive performance of the surrogate models (R2 ≥ 0.84 across all domains and metrics; Table 9), we treat their learned representations as reliable proxies for the true RAG configuration space and apply SHAP-IQ [43] to analyze the contribution of individual RAG parameters and [...]"

**Covers:** chunk 02-hyperparameter-tuning-in-rag-systems-early (related-work tail through Section 3 and opening of Section 4.1)
