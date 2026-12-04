[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Chemistry Benchmark and Corpus-Level Features
**In one sentence:** A multi-domain chemistry benchmark (3 domains, 150 QAs) is combined with a 648-configuration RAG space, multiple quality metrics, corpus-level features, and surrogate models to guide RAG optimization.
## Key points
- The benchmark is ready-to-use with 150 QAs, built as 10 QAs × 5 scenarios per domain across 3 domains (OA, MC, NZ).
- The RAG configuration space is combinatorial: 3 × 3 × 2 × 4 × 3 × 3 = 648 configs from search_mode (3), reranker (3), llm_model (2), chunk_size/overlap (4), dense_k (3), and sparse_k (3).
- Retrieval settings use chunk_size/overlap options [1200/300, 800/200, 500/125, 300/75] with dense_k [5, 10, 20] and sparse_k [5, 10, 20].
- Generation and ranking options are llm_model [gpt-oss-20b, mistral-small3.2], search_mode [dense, sparse, hybrid], and reranker [jina-reranker-m0, none, zerank-1].
- Evaluation uses generation-quality metrics (cosine_similarity, rouge_l_recall, bert_score_recall, scientific_fact_recall) and retrieval-quality metrics (golden_doi_recall, golden_doi_mrr).
- Large-scale experiments run 3 domains × 648 configurations × 50 QAs, with an expanded configuration space of 61152 configs searched by multi-objective Optuna.
- Corpus-level features cover Scale (docs, tokens, chars), Structure (tables, figures, sections), Language (terms, chemicals, formulas), Semantics (variance, similarity), plus Embedding Map.
---
## A. Chemistry Benchmark
**Covers:** Figure 1 panel A; 3 domains, 10 QAs × 5 scenarios per domain, 150 QAs

Articles from 3 domains (OA, MC, NZ) with 10 QAs × 5 scenarios per domain, described as a "Ready-to-use benchmark with 150 QAs".

| Item | Value in chunk |
|---|---|
| Domains | 3 (OA, MC, NZ) |
| QAs per domain | 10 × 5 scenarios (scenario_1, scenario_2, ..., scenario_5) |
| Total benchmark | 150 QA |

## B. RAG Configuration Space
**Covers:** Figure 1 panel B; search_mode, chunk_size/overlap, reranker, dense_k, llm_model, sparse_k; 648 configs

| Parameter | Options in chunk |
|---|---|
| search_mode (3) | [dense, sparse, hybrid] |
| chunk_size/overlap (4) | [1200/300, 800/200, 500/125, 300/75] |
| reranker (3) | [jina-reranker-m0, none, zerank-1] |
| llm_model (2) | [gpt-oss-20b, mistral-small3.2] |
| dense_k (3) | [5, 10, 20] |
| sparse_k (3) | [5, 10, 20] |

> "3 × 3 × 2 × 4 × 3 × 3 = 648 configs"

## C. Evaluation Metrics
**Covers:** Figure 1 panel C; generation vs retrieval metrics; S587 example

| Group | Metrics in chunk |
|---|---|
| Generation Quality | cosine_similarity, rouge_l_recall, bert_score_recall, scientific_fact_recall |
| Retrieval Quality | golden_doi_recall, golden_doi_mrr |

> "At the beginning of 2023, compound S587 (also known as TBAJ‑587) was in a Phase 1 clinical trial"

## D. Corpus-Level Features
**Covers:** Figure 1 panel D; Scale, Structure, Language, Semantics; Articles → Chunks → Embedding Map

| Feature group | Items in chunk |
|---|---|
| Scale | docs, tokens, chars |
| Structure | tables, figures, sections |
| Language | terms, chemicals, formulas |
| Semantics | variance, similarity |
| Pipeline | Articles → Chunks → Embedding Map; RAG Corpus features; Cross-domain generalization (OA, MC, NZ) |

## E. Large-Scale Experiments and Configuration–Performance Datasets
**Covers:** Figure 1 panel E; Domains × Configurations × QAs; Score & aggregate

> "Domains 3 × Configurations 648 × QAs 50"
> "Systematic RAG runs"
> "Score & aggregate"
> "Configuration-performance datasets" with columns "Config, Metric 1, Metric 2, ... Metric 6" and rows "C1 ... C2 ... ... CN"

## F. Surrogate Modeling and Interaction Findings
**Covers:** Figure 1 panel F; SHAP-IQ interaction text; Figure 2A/2B references; Appendix G note

> "Figure 1: End-to-end pipeline for modeling and optimizing the RAG design space. Starting from a multi-domain chemistry benchmark (A), we define a combinatorial RAG configuration space (B) and perform large-scale RAG evaluations (E) to construct configuration–performance datasets. Each configuration is assessed using multiple quality metrics (C). We augment experiments with corpus-level features (D) and use the resulting datasets to train surrogate models (F), which are further used to guide RAG optimization (G)."

- Interaction density differs by domain: "in OA the interaction network is relatively dense, indicating a broader set of viable parameter combinations, whereas in MC and NZ it is more concentrated around a few dominant features, suggesting a more constrained configuration space."
- Reranking surprise: "reranking consistently exhibits a negative main effect in OA and MC — contrary to the widespread assumption that rerankers improve RAG performance."
- Hybrid search: "hybrid search consistently exhibits low main effects across all three domains, suggesting that the benefit of combining dense and sparse retrieval is corpus-dependent."
- LLM choice: "LLM choice has a weaker effect than commonly assumed: the common intuition that a more capable LLM always yields better results does not hold uniformly across configurations and domains."
- Cross-domain consistency: "despite the substantial differences in structural integrity, linguistic patterns, and statistical properties across three domains (as shown in Figure 2A), the SHAP-IQ analysis reveals remarkably consistent patterns across all three domains."
- Shared mechanisms: "parameters related to the underlying language model and reranker choice consistently exhibit the strongest negative effects" and "retrieval-related components, such as chunk-size, dense-k and sparse-k, repeatedly appear as central nodes in the interaction networks."
- Robustness check: "Extending the set of generation models to include Qwen3-8B reveals that" (sentence cut off in chunk; full result not present) — see Appendix G per chunk.

## G. RAG Optimization
**Covers:** Figure 1 panel G; expanded space, Optuna search, within/cross-domain validation

| Item | Value in chunk |
|---|---|
| Expanded configuration space | 61152 configs |
| Search | Multi-objective Optuna search; Optuna sampler; N trials; Surrogate model scores |
| Validation | Within-domain (OA → OA) and Cross-domain (MC, NZ); Select high-performing configurations; Optimized config vs Best grid config; ↑ / ↓ |
| Config dimensions listed | search_mode, reranker, llm_model, sparse_k, dense_k, chunk_size/overlap |
