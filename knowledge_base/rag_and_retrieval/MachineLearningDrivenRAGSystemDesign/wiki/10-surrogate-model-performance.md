> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Surrogate Model Performance
**In one sentence:** In-domain surrogates generalize well when holding out sparse_k or chunk_size but fail when holding out dense_k for citation metrics, while cross-domain transfer needs PCA corpus descriptors plus target-domain data and configuration-space changes shift interpretation.
## Key points
- LOPO evaluation excludes all configurations containing a particular parameter value from training and tests only on them, with all standard deviations < 0.01.
- Holding out dense_k is hardest: OA dense_k R2 drops to 0.26–0.84, MC dense_k drops to 0.34–0.87 with Golden DOI MRR and Recall at -2.30, and NZ dense_k drops to 0.23–0.74 with Golden DOI MRR at -7.02 and Golden DOI Recall at -3.52.
- Holding out sparse_k or chunk_size generalizes well: R2 ranges 0.66–0.95 across OA, MC and NZ, including NZ sparse_k 0.85–0.95 and NZ chunk_size 0.88–0.97.
- Augmented cross-domain transfer adds PCA-compressed corpus-level descriptors to RAG configuration features and trains LightGBM on one full source-domain dataset plus an increasing fraction of target-domain experiments with default hyperparameters.
- Cross-domain success is defined as R2 > 0.8 across all metrics, with Figure 4 marking the minimum fraction of target-domain data required per domain pair.
- Extending the space with Qwen-3-8B as an additional generation model keeps in-domain R2 high (Table 11: 0.75–0.98), with best models LightGBM for MC, XGBoost for NZ, and CatBoost for OA.
- After extension, SHAP-IQ shows chunk-size becomes a more prominent negative contributor, positive interactions weaken in OA and MC while NZ becomes more connected, yet dense-k retains a positive main effect and LLM/reranker configs stay predominantly negative.
---
## Table 10: LOPO performance of in-domain surrogate
**Covers:** Table 10: Performance of in-domain surrogate models under leave-one-parameter-out (LOPO) evaluation within OA, MC and NZ domains

> "In each experiment, all configurations containing a particular parameter value were excluded from training and used exclusively for testing. All standard deviations are < 0.01."

| Dataset | Held-out parameter | BERT Score Recall | Cosine Similarity | Golden DOI MRR | Golden DOI Recall | ROUGE-L Recall | Scientific Fact Recall |
|---|---|---|---|---|---|---|---|
| OA | dense_k | 0.37 | 0.32 | 0.70 | 0.34 | 0.26 | 0.84 |
| OA | sparse_k | 0.78 | 0.73 | 0.77 | 0.66 | 0.68 | 0.91 |
| OA | chunk_size | 0.76 | 0.73 | 0.87 | 0.93 | 0.74 | 0.94 |
| MC | dense_k | 0.54 | 0.34 | -2.30 | -2.30 | 0.65 | 0.87 |
| MC | sparse_k | 0.87 | 0.82 | 0.87 | 0.86 | 0.85 | 0.94 |
| MC | chunk_size | 0.80 | 0.74 | 0.82 | 0.94 | 0.74 | 0.92 |
| NZ | dense_k | 0.74 | 0.26 | -7.02 | -3.52 | 0.23 | 0.71 |
| NZ | sparse_k | 0.95 | 0.92 | 0.88 | 0.85 | 0.90 | 0.95 |
| NZ | chunk_size | 0.93 | 0.88 | 0.95 | 0.97 | 0.90 | 0.94 |

## Augmented cross-domain transfer
**Covers:** Augmented cross-domain transfer paragraph and Figure 4 description

> "To enable the surrogate to generalize across domains, we augment the RAG configuration features with PCA-compressed corpus-level descriptors that provide the model with a compact representation of domain characteristics."

- Trains a LightGBM model on one full source-domain dataset and incrementally adds an increasing fraction of target-domain experiments, evaluating predictive performance at each step.
- Uses "a consistent model architecture with default hyperparameters ... across all runs to ensure comparability."
- Figure 4 shows "R2 as a function of the fraction of target-domain data added to a full source-domain training set, evaluated separately for each RAG evaluation metric" with "dashed vertical and horizontal lines intersect at the minimum fraction of target-domain data required to achieve R2 > 0.8 across all metrics."

## Impact of configuration space changes on interpretability
**Covers:** Appendix G, Table 11, Figure 5

Extends the design by "introducing Qwen-3-8B as an additional option for the generation model" with "all other configuration parameters and their possible values remain unchanged," training surrogates across OA, MC and NZ with the same protocol, then applying SHAP-IQ.

Table 11 R2 (all standard deviations < 0.01):

| Train dataset | Best model | BERTScore Recall | Cosine Similarity | Golden DOI MRR | Golden DOI Recall | ROUGE-L Recall | Scientific Fact Recall |
|---|---|---|---|---|---|---|---|
| MC | LightGBM | 0.85 | 0.77 | 0.94 | 0.97 | 0.80 | 0.91 |
| NZ | XGBoost | 0.94 | 0.80 | 0.97 | 0.98 | 0.91 | 0.95 |
| OA | CatBoost | 0.79 | 0.75 | 0.92 | 0.95 | 0.80 | 0.92 |

SHAP-IQ findings versus original Figure 2B networks:

> "chunk-size becomes a more prominent negative contributor, while positive interactions become less pronounced in OA and MC, whereas NZ exhibits a more connected interaction structure."

> "dense-k retains a positive main effect across all three domains, while LLM and reranker configurations continue to exhibit predominantly negative main effects, highlighting again that their contributions to RAG performance are not uniformly beneficial."

> "surrogate-based analysis can uncover persistent dependencies among RAG parameters, although quantitative importance estimates should be interpreted in the context of the specific design space considered."

## RAG parameter optimization setup
**Covers:** Appendix H.1–H.2 introduction and Table 12

Optimization treats surrogates as objective functions in an "Optuna-based multi-objective hyperparameter search, jointly optimizing for Golden DOI Recall and Scientific Fact Recall, running 2000 trials per experiment," keeping only configurations whose predicted performance exceeds top observed original-space configurations.

Table 12 expanded search space (61,152 total configurations):

| Parameter | Search Space |
|---|---|
| chunk_size | {300, 400, 500, ..., 1600} |
| dense_k | {5, 6, 7, ..., 30} |
| sparse_k | {5, 6, 7, ..., 30} |
| search_mode | {dense-only, hybrid, sparse-only} |
| reranker | {jina-reranker-m0, none, zerank-1} |
| llm_model | {gpt-oss-20b, mistral-small3.2} |
| Total configurations | 61,152 |

Notes present in chunk: dense_k and sparse_k are jointly active only in hybrid retrieval mode; ties are resolved by selecting the computationally cheaper option and by taking the mode over parameter values; Tables 13–18 report deltas versus grid-search baselines where positive values indicate improvement and small negative deltas are expected from surrogate error.
