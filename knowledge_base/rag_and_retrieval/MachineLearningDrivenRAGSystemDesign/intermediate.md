> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Machine Learning-Driven RAG System Design — Intermediate

## The problem

A production retrieval-augmented generation (RAG) system is never a single model but a pipeline of coupled choices: how to split
documents into chunks, how deep to retrieve with dense vector search and sparse keyword search, whether to combine them, whether
to rerank, and which language model writes the final answer. Those choices interact in non-linear ways that single-parameter
ablations cannot see, and the best combination shifts when the corpus changes because terminology, document structure, and question
style all shift with it. Practitioners therefore face a costly loop: every candidate configuration requires a full pipeline run,
measured here at about 30 minutes per configuration and about 324 compute-hours to sweep all 648 configurations in one domain.

Earlier practice handled this with heuristics or manual grid search, treating each decision as roughly independent and
domain-agnostic. Newer RAG optimization frameworks formalized the search and explored it algorithmically, but they still evaluate
candidates one by one and use predictive models only implicitly to guide search on one dataset. That contrasts with automated
machine learning (AutoML), where a surrogate model explicitly learns the mapping from hyperparameters to performance. The paper asks
whether the same idea works for RAG: can performance be modeled as a learnable function of configuration parameters, interpreted
to reveal interaction structure, and transferred across domains so tuning a new corpus does not restart from zero.

Chemistry is chosen as a demanding testbed because papers are long and dense with domain terms, tables, figures, and formulas,
so small retrieval misses propagate into large answer errors. The three subfields used — Oxazolidinone Antibiotics (OA,
small-molecule drugs), Chelate Metal Complexes (MC, coordination chemistry), and Nanozymes (NZ, nanomaterials) — share the
chemistry label but differ substantially in structure, language, and embedding geometry, which makes them a fair test of what
transfers and what does not.

## Main ideas

1. **Surrogate modeling of the configuration space.** Each RAG configuration is treated as a training example and each
evaluation metric as a regression target. Per domain the authors run all 648 configurations on 50 questions and score six
metrics, then train ensemble regressors — CatBoost, XGBoost, LightGBM (gradient-boosted decision-tree libraries), ExtraTrees
and Random Forest (bagged tree ensembles) — as multi-output models over standardized numeric and one-hot categorical features.
Strong in-domain accuracy then justifies using the surrogate as a cheap stand-in for the true pipeline during analysis and optimization.

2. **Interpretable interaction analysis with SHAP-IQ.** Rather than reporting only which parameter matters on average, the authors
apply SHAP-IQ, an extension of Shapley-value explanations to higher-order feature interactions, to the trained surrogates. This
exposes main effects and joint effects that manual experiments would miss, including denser interaction networks in OA versus more
concentrated structures in MC and NZ, central roles for retrieval parameters, and counter-intuitive weak or negative effects for
components many teams assume always help.

3. **Corpus-aware cross-domain transfer.** To generalize beyond one corpus, configuration features are augmented with compact
corpus descriptors covering scale, structure, language, and embedding geometry, each group compressed with principal component
analysis (PCA). A LightGBM surrogate is then trained on a full source domain plus a growing fraction of target-domain experiments.
This design isolates stable configuration properties from domain shift and enables zero-shot prediction for selected metrics and
few-shot recovery of full accuracy with only about 65 extra runs.

4. **Surrogate-guided multi-objective optimization over an expanded space.** The original grid is densified into 61,152
candidates by expanding chunk sizes and retrieval depths, far beyond what could be run directly. The surrogates serve as cheap
objective functions inside Optuna, a hyperparameter-optimization framework, jointly optimizing the two most transfer-robust metrics.
Top predicted configurations are then validated on the real RAG system, which replaces days of experiments with seconds of surrogate
trials while still improving metrics that were never directly optimized.

5. **An open chemistry benchmark and configuration-performance resource.** Built on SPECTRA, a chemistry question-answering
benchmark with over 2,000 questions across eight subdomains, the study fixes a reusable slice of 150 question-answer pairs (10 pairs
in each of five scenarios per domain) and a modular chemistry-literature RAG implementation with hybrid dense-sparse retrieval,
cross-encoder reranking, and grounded generation. All configuration-performance tables, corpus features, and code are released so
others can model, transfer, and optimize without repeating the large sweep.

## How it works

The pipeline starts with ingestion and indexing built for scientific PDFs. Articles listed in a CSV manifest (DOI, path, title,
publisher, year) are converted by the Marker PDF service into Markdown with images extracted, then filtered to remove boilerplate
such as references and acknowledgments, normalized, and split into overlapping chunks that preserve sentence boundaries. Text chunks
are encoded with JinaEmbV3, a 1024-dimensional text embedding model, into PostgreSQL with the pgvector extension under a hierarchical
navigable small world (HNSW) index for approximate nearest-neighbor search, and indexed in parallel in Meilisearch, a full-text
search engine, for lexical retrieval. Figures are encoded separately with OpenCLIP ViT-B/32, a 512-dimensional vision-language model,
while raw files persist in MinIO, an S3-compatible object store, with hash-based change detection for incremental reindexing.

Retrieval runs dense and sparse branches in parallel and fuses them by averaging per-chunk scores, treating a missing branch as zero,
then sorts the merged list in descending order. A cross-encoder reranker — either Jina Reranker M0 (the default neural reranker) or
Zerank-1 (a sentence-transformers CrossEncoder variant), or no reranker — rescores every merged candidate against the raw query, and
up to k reranked chunks pass untruncated to the generator alongside top figures from a parallel image search. Generation enforces
strict grounding through a fixed system prompt: advanced chemistry queries must call retrieval once and answer only from its output,
empty results must return an explicit not-found message, and non-chemistry questions are declined. Backends are interchangeable between
Ollama for local open-weight inference and OpenRouter as a cloud model gateway, with experiments using Mistral-Small-3.2-24B,
GPT-OSS-20B, and later Qwen3-8B as an extension.

The experimental grid spans six axes whose product is 648: search mode (dense-only, sparse-only, hybrid), chunk size and overlap
(1200/300, 800/200, 500/125, 300/75 tokens), reranker (jina-reranker-m0, none, zerank-1), generation model (gpt-oss-20b,
mistral-small3.2), dense retrieval depth dense_k (5, 10, 20), and sparse retrieval depth sparse_k (5, 10, 20). Every configuration
is run on the same 50 questions per domain and scored with two retrieval metrics — Golden DOI Recall (fraction of gold source documents
retrieved) and Golden DOI MRR (mean reciprocal rank, one over the rank of the first correct document) — plus four generation metrics:
Cosine Similarity (embedding similarity to the reference), BERTScore Recall (contextual-embedding coverage), ROUGE-L Recall
(longest-common-subsequence overlap), and Scientific Fact Recall (an entailment check where a natural-language inference model tests
whether atomic reference facts follow from the generated answer).

Surrogate training turns those runs into a supervised dataset of 648 points per domain. Features are standardized numerics plus
one-hot categoricals, models are compared with three-fold cross-validated root-mean-square error (RMSE) averaged over targets and
grid-tuned, and the winner is refit to report RMSE, mean absolute error, and R-squared. For transfer, the same configuration vector
is concatenated with PCA-compressed corpus features — document counts and token statistics, table and figure fractions, sentence length
and chemical-term densities, embedding variance and pairwise similarity with k-means cluster counts — and a LightGBM model with default
hyperparameters learns from one full source domain plus 0 to 20 percent of target data. Optimization then densifies chunk size from
300 to 1600 and both retrieval depths from 5 to 30, runs 2,000 Optuna trials per experiment against the two transfer-robust metrics,
filters to predictions above the best observed grid point, and validates the survivors on the real system.

## Evidence & results

In-domain surrogates are accurate everywhere, which is the precondition for everything that follows. The best model per domain —
LightGBM for MC at R-squared 0.86 to 0.97, XGBoost for NZ at 0.95 to 0.99, CatBoost for OA at 0.84 to 0.96 across the six metrics —
explains most variance with standard deviations below 0.01. Adding Qwen3-8B keeps accuracy high at 0.75 to 0.98 while making chunk size
a more prominent negative contributor. A leave-one-parameter-out check, where all configs with one value of chunk size, dense_k, or
sparse_k are held out, shows chunk size and sparse_k generalize about as well as random splits, whereas holding out dense_k is much
harder: OA drops to 0.26–0.84, MC collapses to about minus 2.3 on retrieval metrics, and NZ falls to minus 7.0 on Golden DOI MRR and
minus 3.5 on Golden DOI Recall. That brittleness matches SHAP-IQ flagging dense_k as one of the most influential parameters.

Direct transfer without any target data is selective rather than universal. Golden DOI Recall (0.57 to 0.92) and Scientific Fact Recall
(0.61 to 0.90) hold up across all six ordered domain pairs, suggesting they capture stable configuration properties, while text-overlap
metrics such as BERTScore, Cosine Similarity, and ROUGE-L transfer poorly or negatively in Nanozymes-to-OA and Nanozymes-to-MC settings
and Golden DOI MRR fails outright in Nanozymes-to-OA at zero. Augmented transfer closes that gap cheaply: adding only 10 percent of
target data, about 65 real runs or roughly a three-parameter by four-value grid, lifts selected pairs such as MC plus NZ and OA plus NZ
above R-squared 0.8 on every metric. Cost falls from about 324 compute-hours for a full 648-configuration sweep to about 32.5 hours for
adaptation once a source surrogate exists, nearly an order of magnitude saved.

Optimization validates that the surrogate points to genuinely better systems, not just better predictions. Searching 61,152 unseen
candidates costs about 0.03 seconds per surrogate trial versus about 30 minutes per real run, and the selected configs land on or near
the Pareto front in all three domains under in-domain, augmented-transfer, and out-of-domain (two small-molecule sources to nanomaterial
target) settings. Real-system validation shows gains up to plus 0.08 in Cosine Similarity, plus 0.09 in ROUGE-L Recall, and plus 0.06 in
Golden DOI MRR even though only Golden DOI Recall and Scientific Fact Recall were directly optimized, so the two targets act as proxies
for overall quality. Effects are domain-shaped: MC gains strongly on text quality (for example plus 0.065 Cosine and plus 0.099 ROUGE-L with
a small retrieval-recall cost), OA gains modestly and broadly, and NZ is near zero because its grid was already near ceiling. A simulated
comparison with an equal budget of 10 real evaluations over 10 seeds gives surrogate-guided search a 100 percent win rate in every domain
against 30 percent in OA, 30 percent in MC, and 10 percent in NZ for uniform random sampling, and human inspection in OA confirms recovered
numbers, confidence intervals, and compound names such as the tedizolid interval corrected from minus 10 percent to 10 percent to minus
2.0 to 6.5.

## How to apply it

Treat expensive RAG tuning as a modeling problem before treating it as a search problem. Start by defining a diverse grid over the
parameters that actually move the needle — chunking, dense and sparse depths, search mode — and log retrieval and generation metrics
jointly rather than optimizing recall alone, because generation quality can improve even when only retrieval-robust proxies are targeted.
Fit a gradient-boosting surrogate such as LightGBM or CatBoost with cross-validated RMSE, check in-domain R-squared and a
leave-one-value-out stress test on the deepest retrieval parameter, and use SHAP-style interaction inspection to decide where not to spend
effort: rerankers, hybrid mode, and language-model swaps all showed limited or negative average returns in at least one domain here.

When moving to a new corpus, reuse rather than discard. Featurize the new corpus with the same scale, structure, language, and embedding
descriptors, run a small calibration slice on the order of 10 percent of the original grid (around 60 to 70 configs spread across chunking
and depths rather than clustered in one corner), and refit or fine-tune the source surrogate before searching. Run multi-objective
surrogate optimization over a densified space with an optimizer like Optuna, filter to predictions above the best observed point, break ties
toward the cheaper configuration, and validate only the shortlist on the live pipeline. Keep the surrogate as a maintained artifact
alongside the index: as embedding models, rerankers, or generators change, incrementally update it and re-query instead of re-running a full
sweep, which is the core habit the authors argue should become standard for domain-specific retrieval, standalone or inside an agent.

## Limitations & open questions

The guarantees are narrower than the headline suggests. Surrogate generalization is not assured for corpora with highly unusual structural
or statistical properties outside the learned distribution, and the negative-transfer cases from Nanozymes to the small-molecule domains show
that text-similarity metrics can fail badly when embedding geometry shifts. Quality depends critically on the diversity of the initial grid:
a narrow or poorly designed grid yields a surrogate that is accurate locally but unreliable when extrapolating, and the dense_k holdout
failures warn that influential axes must be sampled densely. The fixed six-parameter space also excludes query rewriting, multi-step
retrieval, dynamic context selection, and other heterogeneous architectures, so results do not automatically extend to agentic pipelines.

Several directions remain open for practitioners to watch. Broader validation within chemistry and beyond is needed to confirm which metrics
stay transfer-robust and which pairs need more than 10 percent calibration data. Deployment under drift — changing corpora, query
distributions, and component versions — raises the question of how quickly surrogates degrade and how to recalibrate without large reruns.
Moving from the current offline workflow to online optimization, where the surrogate updates incrementally and actively selects the most
informative configuration to evaluate next, plus systematic comparison of optimization objectives and selection rules for balancing retrieval
against generation quality, would determine whether this proof-of-concept becomes a routine maintenance loop.
