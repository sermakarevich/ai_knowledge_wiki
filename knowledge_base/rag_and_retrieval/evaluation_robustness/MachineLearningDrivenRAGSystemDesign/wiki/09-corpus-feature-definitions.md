[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Corpus Feature Definitions
**In one sentence:** The chunk defines text-density and embedding-geometry corpus features, deterministic retrieval and generation metrics, an 80/20 multi-output regression pipeline over five ensemble models with grid tuning, and in-domain surrogate results reaching R² ≥ 0.84 with leave-one-parameter-out checks.
## Key points
- Technical Term Density is the average fraction of alphabetic word tokens in recognized scientific/technical term spans, excluding formula-like spans so textual terminology and symbolic notation are not conflated.
- Chemical Name Density uses a chemical named-entity recognizer to measure the fraction of alphabetic tokens that are chemical entities, while Chemical Formula Density measures the fraction of lexical tokens matching formula-like patterns such as molecular formulas.
- Formula Density measures the fraction of document characters covered by detected LaTeX expressions, reflecting mathematical/symbolic content.
- Embedding features are built by averaging each article's valid chunk embeddings into one document vector, normalizing, then computing coverage, mean per-dimension variance, mean pairwise cosine similarity (Eq. 2), k-means cluster count (k ≤ 8, elbow on inertia), and silhouette separation.
- Retrieval is scored by Golden DOI Recall (fraction of gold DOIs retrieved, 0–1) and Golden DOI MRR = 1/rank of the first correct document; generation is scored recall-first via Scientific Fact Recall (NLI entailment of atomic reference statements), plus BERTScore Recall, ROUGE-L Recall, and answer-embedding Cosine Similarity.
- The ML pipeline shuffles each dataset into an 80/20 train/test split (seed 42), standardizes numerics, one-hot encodes categoricals, trains CatBoost, XGBoost, LightGBM, ExtraTrees and Random Forest (wrapping non-native models in MultiOutputRegressor), selects by 3-fold shuffled CV RMSE averaged over targets, grid-tunes, then refits the winner 5 times to report mean/std of RMSE, MAE and R².
- In-domain surrogates reach R² ≥ 0.84 on all metrics (best: MC LightGBM 0.86–0.97, NZ XGBoost 0.95–0.99, OA CatBoost 0.84–0.96, all std < 0.01), and leave-one-parameter-out tests on chunk_size, dense_k and sparse_k show chunk_size/sparse_k generalize like the random split while dense_k is mixed, consistent with SHAP-IQ finding dense_k highly influential.
---
## Density features: technical terms, chemicals, formulas
> "Technical Term Density. We estimate the average fraction of alphabetic word tokens that belong to recognized scientific or technical term spans. Formula-like spans are excluded so that textual terminology and symbolic notation are not conflated."
>
> "Chemical Name Density. We compute the average fraction of alphabetic word tokens that are identified as chemical entities by the chemical named entity recognizer."
>
> "Chemical Formula Density. We compute the fraction of lexical tokens that match formula-like patterns, such as molecular formulas or compact chemical identifiers."
>
> "Formula Density. We measure the fraction of document characters covered by detected LaTeX expressions."

**Covers:** Appendix C density-feature definitions (p. 22)

## Embedding features (C.4)
> "Chunk embeddings are first parsed from the indexed chunk records. For each article, all valid chunk embeddings are averaged to obtain a document-level vector, and the resulting document vectors are normalized before computing corpus-level statistics."

- **Embedding Coverage:** number of documents with at least one valid chunk embedding; distinguishes missing embeddings from small corpora.
- **Embedding Variance:** mean variance of document embeddings across dimensions; higher = greater semantic spread.
- **Average Pairwise Similarity:** mean cosine similarity over all document pairs:
```
              2
  M (M − 1)  Σ  cos(ei, ej)   (2)
              i<j
```
where M is the number of documents with valid embeddings.
- **Semantic Cluster Count:** k-means with candidate k up to 8, final k by elbow criterion on the inertia curve.
- **Cluster Separation:** silhouette score of the selected clustering when at least two clusters are present.

**Covers:** Appendix C.4 Embedding Features (p. 22)

## Evaluation metrics (D)
> "We evaluate the performance of the selected RAG system configurations using a suite of deterministic metrics that assess both retrieval quality and answer generation. These metrics are computationally efficient, reproducible, and do not rely on external language model judgments, ensuring stability across repeated runs."
>
> "Poor retrieval performance directly propagates to downstream hallucinations in generation."
>
> "Unlike traditional metrics that penalize verbosity, our evaluation emphasizes recall-oriented completeness, reflecting the importance of capturing all relevant scientific facts."

### Retrieval metrics (D.1)
- **Golden DOI Recall:** "the fraction of ground-truth documents (identified by DOI) that are retrieved," i.e. recall between gold DOIs and retrieved-chunk DOIs; range 0–1.
- **Golden DOI MRR:** `MRR = 1 / rank` (3), where rank is the position of the first correct document; "particularly informative for reranking quality."

### Deterministic generation metrics (D.2)
- **Scientific Fact Recall** (primary generation metric): decomposes the reference answer into atomic statements and uses NLI to test entailment by the generated output — robust to paraphrase, penalizes factual inconsistency.
- **BERTScore Recall:** contextual-embedding semantic similarity; tolerates paraphrase but "may overlook subtle factual discrepancies."
- **ROUGE-L Recall:** longest common subsequence; structural alignment and ordering.
- **Cosine Similarity:** cosine between answer embeddings; coarse semantic alignment, "less sensitive to fine-grained factual correctness."

**Covers:** Appendix D–D.2 Evaluation Metrics (pp. 22–23)

## ML pipeline (E)
> "Raw experimental tables containing RAG configuration parameters and evaluation scores are split into input features and a multi-dimensional target matrix. For each dataset, the data are randomly shuffled and split into training and test subsets using an 80/20 split with a fixed random seed of 42."
>
> "The task is formulated as multi-output regression. The pipeline trains 5 ensemble-based candidate models: CatBoost, XGBoost, LightGBM, ExtraTrees, and Random Forest."
>
> "numerical features are standardized with StandardScaler, while categorical features are encoded using one-hot encoding. Models that do not natively support multi-output regression are wrapped with MultiOutputRegressor, so that one regressor is trained per target metric."
>
> "Each candidate model is evaluated using three-fold shuffled cross-validation on the training set. The optimization criterion is RMSE averaged over all predicted targets."
>
> "Model selection is performed in two stages. First, all candidate model families are ranked by cross-validated RMSE. The top-performing models are then passed to the hyperparameter tuning stage using grid search (parameter grids are represented in Table 8)."

Table 8 — Hyperparameter grids:

| Model | Parameter | Values |
|---|---|---|
| CatBoost | iterations | 250, 400, 600 |
|  | learning_rate | 0.03, 0.06 |
|  | depth | 3, 4, 6, 8 |
|  | l2_leaf_reg | 1, 3 |
| XGBoost | n_estimators | 250, 400, 600 |
|  | learning_rate | 0.03, 0.06 |
|  | max_depth | 2, 3, 4, 6 |
|  | subsample | 0.85, 1.0 |
| LightGBM | n_estimators | 250, 400, 600 |
|  | learning_rate | 0.03, 0.06 |
|  | num_leaves | 7, 15, 31, 63 |
|  | min_child_samples | 10, 20 |
| ExtraTrees | n_estimators | 300, 500, 800 |
|  | max_depth | None, 8, 16, 24 |
|  | min_samples_leaf | 1, 2 |
|  | max_features | sqrt, 1.0 |
| RandomForest | n_estimators | 300, 500, 800 |
|  | max_depth | None, 8, 16, 24 |
|  | min_samples_leaf | 1, 2 |
|  | max_features | sqrt, 1.0 |

> "the best tuned model is refitted 5 times with different random seeds, and the pipeline reports mean and standard deviation of train and test RMSE, MAE, and R²."

**Covers:** Appendix E ML Pipeline incl. Table 8 (pp. 23–24)

## Surrogate modeling results (F)
> "for each of the three domains, we train ML model on RAG parameter configurations to predict RAG evaluation metrics on the same dataset it was trained. The results are summarized in Table 9. The models achieve strong predictive performance reaching R2 ≥ 0.84 across all domains and metrics."

Table 9 — In-domain R² (all std < 0.01):

| Train | Best model | BERTScore Recall | Cosine Similarity | Golden DOI MRR | Golden DOI Recall | ROUGE-L Recall | Scientific Fact Recall |
|---|---|---|---|---|---|---|---|
| MC | LightGBM | 0.89 | 0.87 | 0.92 | 0.97 | 0.86 | 0.94 |
| NZ | XGBoost | 0.97 | 0.95 | 0.97 | 0.99 | 0.96 | 0.97 |
| OA | CatBoost | 0.84 | 0.84 | 0.91 | 0.96 | 0.85 | 0.95 |

Leave-one-parameter-out (LOPO): all configs with one value of chunk_size, dense_k, or sparse_k held out for testing; search_mode, reranker, llm_model excluded because predicting unseen categoricals "is not a meaningful evaluation for tree-based surrogate models." Chunk_size and sparse_k generalize comparably to the 80/20 split; dense_k is mixed, especially on retrieval metrics, "consistent with our SHAP-IQ analysis, which identified dense_k as one of the most influential parameters."

**Covers:** Appendix F Surrogate Modeling Results incl. Tables 9–10 discussion (p. 24)
