[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# In-Domain Optimization Results
**In one sentence:** Surrogate-guided in-domain optimization finds RAG configurations that improve over grid-search baselines on most text-quality metrics across OA, MC and NZ domains, and beats random search with a 100% win rate versus 30%/30%/10% under the same 10-evaluation budget.
## Key points
- Tables 13–15 report deltas between an identified configuration and a grid-search baseline for OA, MC and NZ across six metrics: Golden DOI Recall, Scientific Fact Recall, BERTScore Recall, Cosine Similarity, ROUGE-L Recall and Golden DOI MRR.
- For OA top-10 all cheapest (hybrid, chunk 700, dense_k 24, sparse_k 27, zerank-1, mistral-small3.2, overlap 175), deltas are all positive: +0,014 / +0,001 / +0,003 / +0,027 / +0,039 / +0,026.
- For MC both top-10 all configs gain strongly on text-quality metrics (e.g. cheapest: BERT +0,035, Cosine +0,065, ROUGE-L +0,099, MRR +0,034) while Golden DOI Recall drops (-0,021).
- For NZ all deltas are near zero (range roughly -0,031 to +0,026), with dense-only for top-10 all and hybrid for top-5 NZ, chunk_size fixed at 800 and overlap at 200.
- Random-search simulation uses 648 configs per chemistry domain with precomputed Golden DOI Recall and Scientific Fact Recall, split into 148 known + 500 candidates where exactly 10 of 500 beat the best known on the sum of the two recalls.
- Under a budget of 10 real RAG evaluations per run over 10 runs (seeds 0–9), surrogate-guided optimization (fit on 148 known, 1000 Optuna TPE surrogate trials, evaluate top-10 predicted) wins 100% of runs in all three domains versus 30% OA, 30% MC and 10% NZ for uniform random sampling.
- Human inspection of OA examples finds optimized configs recover scientific facts missed by baseline (numerical values, confidence intervals, compound identities), and are closer to reference even when neither answer is fully correct.
---
## Table 13: OA in-domain optimization deltas
**Covers:** p. 28, Table 13 — OA domain

> "Table 13: In-domain optimization results for OA domain, reported as deltas between the performance of an identified configuration and a baseline from the original grid search."

| Baseline | Selection strategy | Configuration | Golden DOI Recall | Scientific Fact Recall | BERTScore Recall | Cosine Similarity | ROUGE-L Recall | Golden DOI MRR |
|---|---|---|---|---|---|---|---|---|
| top-10 all | cheapest | search_mode: hybrid; chunk_size: 700; dense_k: 24; sparse_k: 27; reranker: zerank-1; llm_model: mistral-small3.2; chunk_overlap: 175 | +0,014 | +0,001 | +0,003 | +0,027 | +0,039 | +0,026 |
| top-10 all | mode | search_mode: hybrid; chunk_size: 900; dense_k: 19; sparse_k: 20; reranker: zerank-1; llm_model: mistral-small3.2; chunk_overlap: 225 | -0,029 | +0,002 | 0,000 | +0,029 | +0,012 | +0,016 |
| top-5 OA | cheapest | search_mode: hybrid; chunk_size: 500; dense_k: 19; sparse_k: 15; reranker: zerank-1; llm_model: mistral-small3.2; chunk_overlap: 125 | -0,017 | +0,001 | -0,046 | -0,068 | -0,095 | -0,045 |
| top-5 OA | mode | search_mode: hybrid; chunk_size: 600; dense_k: 26; sparse_k: 17; reranker: zerank-1; llm_model: mistral-small3.2; chunk_overlap: 150 | -0,007 | +0,002 | +0,023 | +0,044 | +0,066 | -0,014 |

## Table 14: MC in-domain optimization deltas
**Covers:** p. 29, Table 14 — MC domain

> "Table 14: In-domain optimization results for MC domain, reported as deltas between the performance of an identified configuration and a baseline from the original grid search."

| Baseline | Selection strategy | Configuration | Golden DOI Recall | Scientific Fact Recall | BERTScore Recall | Cosine Similarity | ROUGE-L Recall | Golden DOI MRR |
|---|---|---|---|---|---|---|---|---|
| top-10 all | cheapest | search_mode: hybrid; chunk_size: 700; dense_k: 20; sparse_k: 24; reranker: zerank-1; llm_model: mistral-small3.2; chunk_overlap: 175 | -0,021 | +0,001 | +0,035 | +0,065 | +0,099 | +0,034 |
| top-10 all | mode | search_mode: hybrid; chunk_size: 800; dense_k: 18; sparse_k: 20; reranker: zerank-1; llm_model: mistral-small3.2; chunk_overlap: 200 | -0,021 | +0,001 | +0,025 | +0,045 | +0,087 | +0,037 |
| top-5 MC | cheapest | search_mode: hybrid; chunk_size: 1100; dense_k: 17; sparse_k: 19; reranker: zerank-1; llm_model: mistral-small3.2; chunk_overlap: 275 | -0,059 | 0,001 | +0,013 | +0,060 | +0,083 | +0,008 |
| top-5 MC | mode | search_mode: hybrid; chunk_size: 1400; dense_k: 20; sparse_k: 20; reranker: zerank-1; llm_model: mistral-small3.2; chunk_overlap: 350 | -0,028 | 0,000 | +0,018 | +0,062 | +0,068 | +0,007 |

## Table 15: NZ in-domain optimization deltas
**Covers:** p. 30, Table 15 — NZ domain

> "Table 15: In-domain optimization results for NZ domain, reported as deltas between the performance of an identified configuration and a baseline from the original grid search."

| Baseline | Selection strategy | Configuration | Golden DOI Recall | Scientific Fact Recall | BERTScore Recall | Cosine Similarity | ROUGE-L Recall | Golden DOI MRR |
|---|---|---|---|---|---|---|---|---|
| top-10 all | cheapest | search_mode: dense-only; chunk_size: 800; dense_k: 20; sparse_k: 0; reranker: zerank-1; llm_model: mistral-small3.2; chunk_overlap: 200 | -0,031 | -0,001 | -0,010 | -0,023 | +0,026 | -0,008 |
| top-10 all | mode | search_mode: dense-only; chunk_size: 800; dense_k: 27; sparse_k: 0; reranker: zerank-1; llm_model: mistral-small3.2; chunk_overlap: 200 | +0,010 | -0,001 | -0,015 | -0,013 | +0,017 | +0,001 |
| top-5 NZ | cheapest | search_mode: hybrid; chunk_size: 800; dense_k: 20; sparse_k: 25; reranker: zerank-1; llm_model: mistral-small3.2; chunk_overlap: 200 | 0,000 | -0,001 | +0,008 | -0,002 | +0,024 | -0,001 |
| top-5 NZ | mode | search_mode: hybrid; chunk_size: 800; dense_k: 25; sparse_k: 20; reranker: zerank-1; llm_model: mistral-small3.2; chunk_overlap: 200 | +0,010 | -0,001 | -0,011 | -0,003 | -0,020 | -0,005 |

## H.3 Comparison with Random Search
**Covers:** Section H.3 (pp. 28–29)

Protocol stated verbatim in the chunk:

> "To assess the effectiveness of in-domain surrogate-guided optimization relative to uninformed configuration selection, we introduce a random-search baseline in a simulated optimization setting."

- Pool: "the 648 RAG configurations with precomputed Golden DOI Recall and Scientific Fact Recall scores" per chemistry domain.
- Split: "partitioned into 148 initially known configurations and a pool of 500 candidates" with "exactly 10 of 500 candidates outperform the best initially known configuration in terms of the sum of the two recall metrics."
- Budget: "an equal budget of 10 rel RAG evaluations per run, with 10 runs conducted using random seeds 0–9."
- Random search: "selects 10 uniformly sampled candidates."
- Surrogate-guided: "a domain-specific ML model is first cross-validated and fitted on the 148 initially known configurations, Optuna's TPE sampler then performs 1000 inexpensive surrogate-based trials, after which the 10 unique candidates with the highest predicted sums of the two recall metrics are selected for simulated evaluation."
- Selection and win rule: "the final configuration is selected based on the highest observed sum of the two metrics. A run is counted as a win if the selected configuration outperforms the best initially known configuration."
- Results: "Random search achieves win rates of 30%, 30%, and 10% for OA, MC, and NZ, respectively, whereas surrogate-guided optimization achieves 100% across all domains."
- The chunk adds: "The surrogate-guided approach also yields higher average values for both target metrics, demonstrating its advantage over random configuration selection."

## H.4 Human Study of Optimized Configurations
**Covers:** Section H.4 (p. 30)

> "To complement the automatic evaluation metrics, we qualitatively inspected some representative QA examples from the OA domain where surrogate-guided optimization changed the generated answers."

- "As shown in Table 20, the optimized configurations correctly recovered scientific facts that were missed by the baseline RAG system, including numerical values, confidence intervals, and compound identities."
- "In some cases, neither configuration produced a fully correct answer, but the optimized system yielded responses closer to the reference answer."
