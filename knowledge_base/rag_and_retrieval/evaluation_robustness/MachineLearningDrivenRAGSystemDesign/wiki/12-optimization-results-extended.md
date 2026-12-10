> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Table 16: In-domain optimization results
**In one sentence:** A surrogate model trained on all three domains (OA, MC, NZ) is used to pick a new configuration for each domain, and Table 16 reports the gain or loss versus the original grid-search baseline, with the chunk also carrying over Tables 17–20 on transfer results, surrogate vs random search, and answer examples.
## Key points
- Table 16 uses one surrogate model trained on all three domains to optimize each domain separately, reporting deltas versus a baseline from the original grid search.
- For OA (top-5 OA baseline), the cheapest config (dense_k 16, sparse_k 25) gives -0,024 Golden DOI Recall, +0,004 BERTScore Recall, +0,029 Cosine Similarity, +0,036 ROUGE-L Recall, +0,008 Golden DOI MRR; the mode config (dense_k 20) gives -0,024 Golden DOI Recall, +0,002 Scientific Fact Recall, +0,038 Cosine Similarity, +0,020 Golden DOI MRR.
- For MC (top-5 MC baseline), the cheapest config (dense_k 17, sparse_k 20) gives -0,031 Golden DOI Recall, +0,029 BERTScore Recall, +0,049 Cosine Similarity, +0,093 ROUGE-L Recall, +0,053 Golden DOI MRR; the mode config (dense_k 26) gives 0,000 Golden DOI Recall, +0,025 BERTScore Recall, +0,075 Cosine Similarity, +0,088 ROUGE-L Recall, +0,056 Golden DOI MRR.
- For NZ (top-5 NZ baseline), gains are near zero or mixed: cheapest (dense_k 16, sparse_k 20) gives -0,010 Golden DOI Recall, -0,005 BERTScore Recall, -0,007 Cosine Similarity, +0,006 ROUGE-L Recall, -0,006 Golden DOI MRR; mode (dense_k 28, sparse_k 16) gives +0,010 Golden DOI Recall, +0,001 BERTScore Recall, +0,003 Cosine Similarity, +0,040 ROUGE-L Recall, -0,015 Golden DOI MRR.
- All six Table 16 rows share the same pattern: search_mode hybrid, chunk_size 800, reranker zerank-1, llm_model mistral-small3.2, chunk_overlap 200, differing only in dense_k and sparse_k.
- The same chunk also contains Table 19: under 10 real RAG evaluations per run, surrogate-guided optimization reaches 100% win rate in OA, MC and NZ versus 30%, 30% and 10% for random search.
- The same chunk also contains Table 20 examples where optimized RAG fixes baseline answers (e.g. tedizolid non-inferiority 95% CI from "-10% to 10%" to "-2.0 to 6.5", and Gao et al. (2023) crossover answer from Contezolid to Delpazolid).
---
## Table 16: In-domain optimization results
**Covers:** Section 31, Table 16 (page 31–32)

> "Table 16: In-domain optimization results for OA, MC, and NZ domains. Here, surrogate model trained on all three domains is used to optimize configurations for each domain. Each row reports the delta between the performance of an identified configuration and a baseline from the original grid search."

Common configuration parts (all rows): search_mode: hybrid, chunk_size: 800, reranker: zerank-1, llm_model: mistral-small3.2, chunk_overlap: 200.

| Target domain | Baseline | Selection strategy | Configuration (varying part) | Golden DOI Recall | Scientific Fact Recall | BERTScore Recall | Cosine Similarity | ROUGE-L Recall | Golden DOI MRR |
|---|---|---|---|---|---|---|---|---|---|
| OA | top-5 OA | cheapest | dense_k: 16, sparse_k: 25 | -0,024 | 0,000 | +0,004 | +0,029 | +0,036 | +0,008 |
| OA | top-5 OA | mode | dense_k: 20, sparse_k: 25 | -0,024 | +0,002 | 0,000 | +0,038 | 0,001 | +0,020 |
| MC | top-5 MC | cheapest | dense_k: 17, sparse_k: 20 | -0,031 | +0,001 | +0,029 | +0,049 | +0,093 | +0,053 |
| MC | top-5 MC | mode | dense_k: 26, sparse_k: 20 | 0,000 | +0,001 | +0,025 | +0,075 | +0,088 | +0,056 |
| NZ | top-5 NZ | cheapest | dense_k: 16, sparse_k: 20 | -0,010 | 0,000 | -0,005 | -0,007 | +0,006 | -0,006 |
| NZ | top-5 NZ | mode | dense_k: 28, sparse_k: 16 | +0,010 | 0,000 | +0,001 | +0,003 | +0,040 | -0,015 |

## Tables 17–18: Augmented-domain and out-of-domain transfer (present in same chunk)
**Covers:** Tables 17–18 (pages 32–33)

> "Table 17: Augmented domain transfer optimization results for OA, MC, and NZ domains. Each row reports the delta between the performance of an identified configuration and a baseline from the original grid search."
> "Table 18: Out-of-domain transfer optimization results for OA, MC, and NZ domains. Each row reports the delta between the performance of an identified configuration and a baseline from the original grid search."

Examples present in chunk (not the focus of this page):
- 100% OA + 20% MC -> MC, top-5 MC cheapest (chunk_size 700, dense_k 24, sparse_k 11, overlap 175): -0,042 Golden DOI Recall, +0,034 BERTScore Recall, +0,064 Cosine Similarity, +0,116 ROUGE-L Recall, +0,035 Golden DOI MRR.
- 100% NZ + 20% MC -> MC, top-10 MC cheapest = mode (chunk_size 1400, dense_k 26, sparse_k 20, overlap 350): -0,028 Golden DOI Recall, -0,066 BERTScore Recall, -0,094 Cosine Similarity, -0,136 ROUGE-L Recall, +0,027 Golden DOI MRR.
- 100% OA + 100% MC -> NZ, top-10 all cheapest (chunk_size 800, dense_k 24, sparse_k 25, overlap 200): +0,021 Golden DOI Recall, 0,000 Scientific Fact Recall, -0,005 BERTScore Recall, -0,010 Cosine Similarity, 0,003 ROUGE-L Recall, -0,014 Golden DOI MRR.
- 100% OA + 100% MC -> NZ, top-10 all mode (chunk_size 1000, dense_k 24, sparse_k 22, overlap 250): 0,000 Golden DOI Recall, 0,000 Scientific Fact Recall, +0,016 BERTScore Recall, 0,004 Cosine Similarity, +0,018 ROUGE-L Recall, -0,006 Golden DOI MRR.

## Table 19: Surrogate-guided vs random search (present in same chunk)
**Covers:** Table 19 (page 33)

> "Table 19: Comparison of surrogate-guided optimization and random search across three chemistry domains under an equal 10 of ten real RAG evaluations per run. Results are reported as mean ± standard deviation."

| Domain | Method | Win Rate (%) | Golden DOI Recall | Scientific Fact Recall |
|---|---|---|---|---|
| OA | Random Search | 30 | 0.86 ± 0.07 | 0.84 ± 0.09 |
| OA | Surrogate-guided | 100 | 0.91 ± 0.00 | 0.90 ± 0.00 |
| MC | Random Search | 30 | 0.83 ± 0.05 | 0.83 ± 0.15 |
| MC | Surrogate-guided | 100 | 0.89 ± 0.00 | 0.94 ± 0.00 |
| NZ | Random Search | 10 | 0.85 ± 0.04 | 0.89 ± 0.12 |
| NZ | Surrogate-guided | 100 | 0.90 ± 0.00 | 0.98 ± 0.00 |

## Table 20: Qualitative answer examples (present in same chunk)
**Covers:** Table 20 (page 33)

> "Table 20: Qualitative comparison of baseline and optimized RAG answers on questions from the OA domain."

| Question (short) | Ground Truth | Baseline RAG | Optimized RAG |
|---|---|---|---|
| MIC of tedizolid against M. tuberculosis | 0.25 µg/mL | 0.5 mg/L | 0.25 mg/L |
| Tedizolid non-inferiority 95% CI | −2.0 to 6.5 | −10% to 10% | −2.0 to 6.5 |
| Oxazolidinone in Gao et al. (2023) crossover study | Delpazolid | Contezolid | Delpazolid |
| Antibiotic with Ki = 182.26 µM and MIC = 2 µg/mL | Linezolid | Not identified | Contezolid |
| MIC values of vancomycin and linezolid | Both 2 µg/mL | Vancomycin > 256 µg/mL | Vancomycin 1 µg/mL; linezolid 2 µg/mL |
