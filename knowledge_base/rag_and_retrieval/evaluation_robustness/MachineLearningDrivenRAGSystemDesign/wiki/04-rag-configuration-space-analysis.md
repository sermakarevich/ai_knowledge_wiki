[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# RAG Configuration Space Analysis (Figure 2)
**In one sentence:** Analysis of the RAG configuration space across three chemistry domains shows shared central parameters with domain-specific interaction patterns, and that some metrics transfer reliably across domains while importance estimates depend on the design space.
## Key points
- Corpus characteristics across three domains (structural, linguistic, embeddings, statistical features) are each compressed via PCA into a single aggregate score for compact cross-domain comparison (Figure 2A).
- Feature interaction networks show OA has a denser interaction graph while MC/NZ concentrate around a few dominant parameters, but language model and retrieval-related parameters are consistently central across all domains (Figure 2B).
- The direction of certain feature contributions stays relatively stable, while their magnitudes and interaction patterns are more sensitive to the composition of the configuration space.
- Surrogate models trained on one domain and tested on another achieve consistently high R2 for Golden DOI Recall and Scientific Fact Recall across all train–test pairs, indicating stable transferable properties.
- Golden DOI MRR transfers reasonably well in most cases except NZ → OA where R2 = 0.00; BERTScore, Cosine Similarity and ROUGE-L transfer poorly or negatively in NZ→OA/MC settings.
- Augmenting a full source-domain dataset with only 10% of target-domain data (~65 real RAG experiments) achieves R2 > 0.8 across all metrics for certain pairs (MC+NZ, OA+NZ), cutting target evaluation cost from ~324 to ~32.5 compute-hours.
- Surrogate-guided optimization with Optuna over 61,152 untested candidates finds configurations on or near the Pareto front across all domains and transfer settings, with 1 trial taking ~0.03 seconds vs ~30 minutes per real RAG experiment and a 100% win rate vs 10–30% for random search.
---
## Figure 2: configuration space across three chemistry domains
**Covers:** Figure 2 caption (A)–(B) and surrounding analysis

> "Figure 2: The analysis of the RAG configuration space across three chemistry domains. (A) Comparison of corpus characteristics across three domains: structural, linguistic, embeddings and statistical features are each compressed via PCA into a single aggregate score, enabling compact cross-domain comparison. (B) Feature interaction networks reveal both domain-specific structure and shared patterns: while OA exhibits a denser interaction graph and MC/NZ are more concentrated around a few dominant parameters, key components—particularly language model and retrieval-related parameters—consistently emerge as central across all domains."

Additional claim from chunk:

> "the direction of certain feature contributions remains relatively stable, while their magnitudes and interaction patterns are more sensitive to the composition of the configuration space. These findings suggest that surrogate-based analysis can uncover persistent dependencies among RAG parameters, although quantitative importance estimates should be interpreted in the context of the specific design space considered."

## Generalization across domains (Section 4.2)
**Covers:** Section 4.2, Table 1, Figure 4 description

Direct out-of-domain application (train on one domain, test on another with no target data):

| Train | Test | BERTScore Recall | Cosine Similarity | Golden DOI MRR | Golden DOI Recall | ROUGE-L Recall | Scientific Fact Recall |
|---|---|---|---|---|---|---|---|
| MC | NZ | 0.63 | 0.39 | 0.74 | 0.92 | 0.63 | 0.83 |
| MC | OA | 0.52 | 0.52 | 0.67 | 0.70 | 0.60 | 0.88 |
| NZ | MC | −0.05 | −0.05 | 0.48 | 0.88 | 0.01 | 0.76 |
| NZ | OA | −1.69 | −0.69 | 0.00 | 0.57 | −0.47 | 0.61 |
| OA | MC | 0.76 | 0.64 | 0.70 | 0.77 | 0.61 | 0.90 |
| OA | NZ | 0.43 | 0.10 | 0.56 | 0.76 | 0.43 | 0.73 |

Table notes from chunk: "All standard deviations are < 0.01. Golden DOI Recall and Scientific Fact Recall achieve consistently high R2 across all train–test combinations, indicating that these metrics reflect stable and transferable properties of RAG systems across domains."

Augmented transfer setting: LightGBM with default parameters trained on one full domain plus incrementally added fraction of target-domain experiments, with PCA-compressed corpus-level features to distinguish data distributions. Per chunk: "when augmented with a complete source domain dataset, as little as 10% of the target domain's data (~65 real RAG experiments) is sufficient to achieve strong predictive performance with R2 > 0.8 across all metrics for certain domain pairs (MC+NZ, OA+NZ)" — notable because "MC and OA concern small molecules, while NZ covers nanomaterials."

Cost implication from chunk: evaluating all 648 configurations takes ~324 compute-hours per domain (30 min per configuration); cross-domain adaptation needs only 65 additional evaluations (~32.5 compute-hours), "reducing the target-domain evaluation cost by nearly an order of magnitude once a source-domain surrogate is available."

## RAG parameter optimization via surrogate modeling (Section 4.3, Figure 3)
**Covers:** Section 4.3, Figure 3 description

Setup from chunk: search space extended to 61,152 possible candidates beyond training configurations; surrogates used as objective functions in Optuna-based multi-objective search jointly optimizing Golden DOI Recall and Scientific Fact Recall (chosen for transfer robustness); Pareto-optimal set filtered to predicted performance exceeding top observed configurations, then evaluated on actual RAG system (details in Appendix H).

Three settings:

- In-domain transfer: train on a domain, optimize for same domain.
- Augmented transfer: full source-domain dataset plus 10–20% target-domain experiments.
- Out-of-domain transfer: two full source domains, no target data; focuses on NZ as target (small-molecule OA/MC → nanomaterial NZ).

Results from chunk (Figure 3): "surrogate-guided optimization consistently identifies configurations that lie in the proximity of the Pareto front" and "consistently ranking among the best across all metrics for all three domains and transfer settings." Some configurations show minor gains on the two targets but "+0.08 for Cosine Similarity, +0.09 for ROUGE-L Recall, and +0.06 for Golden DOI MRR," so "the two optimization targets serve as reliable proxies for overall RAG performance." Speed: "Optuna completes 1 surrogate-guided trial in ~0.03 seconds in contrast to approximately 30 minutes required to execute a standalone RAG experiment (including document processing, RAG run, and metrics evaluation)." Win rate vs random search under same simulated budget: "100% win rate across all three domains, compared to 10–30% for random search" (Appendix H.3).

Figure 3 caption (verbatim):

> "Figure 3: RAG configuration optimization results across three domains (OA, MC, NZ). Each subplot shows configurations from the original grid search plotted by mean retrieval metrics (Golden DOI Recall, Golden DOI MRR) and mean generation metrics (Cosine Similarity, BERTScore Recall, ROUGE-L Recall, Scientific Fact Recall), with colored points highlighting configurations identified by surrogate-guided optimization under three settings: in-domain, augmented transfer, and out-of-domain transfer. Across all domains and settings, the identified configurations consistently lie on or near the Pareto front of the original grid search, demonstrating that surrogate-guided optimization reliably discovers high-performing configurations across both retrieval and generation metrics."

## Discussion: from black box to structured design space (Sections 5–5.1)
**Covers:** Section 5 intro, Section 5.1

From chunk: "Our results collectively support the concept of ML-driven RAG system design. While this work focuses on scientific RAG in the chemistry domain, the underlying framework is domain-agnostic and applicable to any setting where RAG pipeline evaluation is costly."

Section 5.1 claims:

- "the RAG configuration space is not a black box — it can be efficiently modeled with compact, accurate surrogate models that expose interpretable structure."
- "surrogate-based analysis via SHAP-IQ reveals parameter interactions that would be practically invisible through empirical experimentation alone."
- "Manual ablations, which typically vary one parameter at a time, cannot capture higher-order interaction effects" so "configurations that appear optimal under single-parameter ablations may in fact be suboptimal, because their performance depends on parameter combinations that ablations never jointly explore."
- "some parameters that are widely considered to be impactful for RAG appear to have a rather modest contribution. In SHAP-IQ plots, we observed that for some domains, reranking strategies or hybrid search modes consistently exhibit low or no main effects."
