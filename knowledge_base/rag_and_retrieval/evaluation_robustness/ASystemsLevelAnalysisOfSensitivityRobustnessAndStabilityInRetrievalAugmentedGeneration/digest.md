> [[index|Wiki]] | [[summary|Summary]]

# A Systems-Level Analysis of Sensitivity, Robustness, and Stability in Retrieval-Augmented Generation — Digest

## 1. [[wiki/01-systems-level-analysis-overview|Systems-Level Analysis Overview — Sensitivity, Robustness, and Stability in RAG]]

**In one sentence:** This chunk frames RAG as a multi-stage system that must be evaluated by sensitivity, robustness, stability, and stage-wise failure analysis across 56 controlled runs, because broader retrieval improves retrieval metrics while exact-match/F1 often behave non-monotonically.

## Key points

- The study uses a fixed RAG pipeline evaluated across 56 experimental runs varying chunk size, retrieval depth (top k), embedding-based reranking, probabilistic retrieval noise, and repeated seeded runs.
- The testbed is a fixed 500-question QA subset mapped to 20,958 unique corpus contexts, with analysis of both final answer metrics and intermediate failure modes.
- The stated goal prioritizes behavioral analysis over leaderboard optimization to understand tradeoffs among retrieval coverage, robustness, latency, stability, and generation quality.
- The study is organized around three research questions: RQ1 sensitivity to chunk size / top k / reranking, RQ2 robustness under controlled retrieval corruption, and RQ3 stability across repeated seeded runs with identical configurations.
- Across experiments, retrieval-oriented metrics improved under broader retrieval settings, while downstream exact-match and F1 scores often behaved non-monotonically, including plateau or decline.
- The chunk reports preprocessing-induced answer loss under smaller chunk sizes, where answer-bearing text can be removed before retrieval begins.
- The chunk reports progressive degradation under retrieval corruption and higher observed variance in broader retrieval regimes, motivating multi-stage failure analysis rather than final-answer accuracy alone.

## 2. [[wiki/02-related-work|Related Work: RAG, Retrieval, Robustness, and Context Utilization]]

**In one sentence:** This chunk frames the paper as a behavioral, systems-level study of a fixed retrieval-then-generation RAG pipeline — examining how configuration choices, embedding-based reranking, retrieval corruption, context utilization failures, and seeded-run variance propagate across stages — rather than as model development.

## Key points

- RAG combines retrieval with neural generation for knowledge-intensive tasks, with Lewis et al. (2020) conditioning a sequence-to-sequence generator on retrieved passages, and later surveys describing a broader retrieval–augmentation–generation ecosystem (Gao et al., 2023; Saad-Falcon et al., 2024).
- This study follows a retrieval-then-generation pattern but focuses on behavioral analysis of a fixed pipeline under configuration changes, retrieval corruption, and repeated seeded runs, tracking how failures propagate across stages.
- Sensitivity experiments vary chunk size, top k, and reranking while holding dataset and generator fixed, treating sensitivity as system behavior to analyze directly rather than only a tuning concern.
- Dense retrieval uses MiniLM embeddings and FAISS indexing with an embedding-based similarity reranking signal; under the tested conditions reranking had limited measurable effect, treated as a pipeline-specific observation.
- Robustness is tested by controlled random retrieval corruption where each retrieved chunk is independently replaced by a random corpus chunk with probability noise percent / 100, keeping retrieval depth fixed while isolating corrupted evidence.
- Context-utilization literature (notably "Lost in the Middle," Liu et al., 2024) motivates the concern that more context need not monotonically improve quality; the paper reports regimes where Hit@k and gold-in-packed-context increase while EM and F1 decline.
- Stability is treated as an empirical property of a RAG configuration, evaluated as variance across repeated seeded runs with fixed configuration but varying retrieval corruption or other seeded components.

## 3. [[wiki/03-pipeline-methodology-and-evaluation|Pipeline Methodology and Evaluation]]

**In one sentence:** The study evaluates a chunk–retrieve–rerank–pack–generate pipeline with reranking on/off, a ~452-token packing budget, deterministic FLAN-T5 generation, and stage-separated metrics across 32 sensitivity plus 12 robustness plus 12 stability runs.

## Key points

- Reranking is evaluated in two states, on and off, reordering candidates by embedding cosine similarity, with limited measurable effect under the tested small-top-k conditions.
- Retrieved chunks are packed under an approximate maximum context budget of 452 tokens, tracked by packed token count, packed chunk count, and whether the gold answer appears in packed context.
- Generation uses `google/flan-t5-base` with deterministic/greedy decoding and max new tokens = 32 (with a 512-token truncation limit), answering only from packed context or saying `NOT_FOUND`.
- Four metrics separate pipeline stages: Hit@k for retrieval, gold-in-packed-context for packing survival, and EM/F1 for final answer quality.
- Sensitivity covers 32 baseline runs at zero noise over chunk size {80, 100, 120, 140} × top-k {2, 3, 4, 5} × rerank {off, on} to characterize tradeoffs, not a universal best.
- Robustness covers 12 runs across four anchors (80/k2/off, 80/k2/on, 140/k5/off, 140/k5/on) with 10%, 20%, and 30% chunk-replacement noise; stability repeats four groups at fixed 20% noise with seeds 1, 2, and 3.
- The environment is Google Colab NVIDIA T4, Python 3.10, transformers v4.40.x, sentence-transformers v2.7.x, faiss-cpu v1.8.x, torch v2.2.x, with GPT-2 tokenizer for chunking, FLAN-T5 tokenizer for generation, normalized embeddings, and one IndexFlatIP index per chunk-size setting.

## 4. [[wiki/04-sensitivity-and-robustness-results|Sensitivity and Robustness Results]]

**In one sentence:** Moderate retrieval depth (chunk 120 with top-k 3) maximizes EM/F1 while broader retrieval maximizes coverage but degrades generation, and retrieval corruption causes progressive, multi-stage degradation with small stability variance.

## Key points

- The strongest EM/F1 configuration in the baseline grid was chunk size 120 with top-k 3, for both rerank off and rerank on, with Hit@k 0.790, gold 0.766, EM 0.496, and F1 0.556.
- The highest Hit@k (0.850) occurred at chunk 140 with top-k 5 (gold 0.804, EM 0.454, F1 0.524), while the highest gold-in-packed-context rate (0.818) occurred at chunk 120 with top-k 5 (Hit@k 0.842, EM 0.196, F1 0.242).
- The chunk 120, top-k 5 case shows retrieval-generation divergence: it achieved the highest gold-in-packed-context rate yet EM/F1 dropped sharply versus top-k 3, attributed to increased packed-token load making the generator more vulnerable to context overload or truncation effects.
- Averaged across four robustness anchors, increasing retrieval noise from 10% to 30% decreased Hit@k from 0.711 to 0.561, mean F1 from 0.548 to 0.442, and increased retrieval failure from 0.289 to 0.439, with gold falling 0.672 to 0.541 and EM falling 0.421 to 0.339.
- Stability across three seeds per group was lower-variance for strict 80/k2 groups (EM std 0.0058, F1 std 0.0091) than for broader 140/k5 groups (EM std 0.0140, F1 std 0.0108), with identical results for rerank off versus on within each pair.
- Final-answer failure arises from three distinct stages — retrieval failure (no chunk from gold context id), packing failure (answer-bearing evidence absent from packed context), and generation failure (evidence available but answer mismatch) — which should not be collapsed into a single accuracy metric.
- Different configurations optimize different properties with no single universal optimum: broader retrieval improves coverage but increases context length and latency, moderate depth balances coverage and generation quality, and larger chunks reduce preprocessing answer loss but can contribute to heavier contexts.

## 5. [[wiki/05-discussion-mismatch-and-tradeoffs|Discussion: Retrieval-Generation Mismatch, Overload, and Tradeoffs]]

**In one sentence:** Retrieval coverage and answer quality are not monotonically correlated — answer quality peaks at moderate retrieval depth then declines, because more evidence makes retrieval easier but generation harder, costlier, and potentially less stable.

## Key points

- Retrieval and generation quality are not monotonically correlated: increasing top-k improves Hit@k and gold-in-packed-context, but answer quality peaks at moderate depth and declines in broader regimes.
- Retrieval coverage is a necessary condition for grounded generation, but the generator must still identify and use the correct evidence inside a limited and potentially noisy context.
- Higher top-k increases average input tokens, and higher input-token regimes show weaker EM/F1 in several configurations, consistent with attention dilution, irrelevant evidence, and conflicting context competing with the answer-bearing passage.
- Retrieval corruption causes progressive degradation across retrieval metrics, packed-context metrics, final answer metrics, and failure rates, relevant to domain shift, ambiguous queries, embedding mismatch, stale indexes, or noisy corpora.
- Robustness is configuration-dependent: broader retrieval can provide redundancy but increases context load, while strict retrieval can be more predictable but more fragile when the few retrieved chunks are corrupted.
- Increasing top-k from 2 to 5 raised mean input tokens from 242.3 to 470.2 and mean latency from 1549.9 ms to 2534.1 ms averaged across baseline configurations, so coverage, quality, context length, and runtime cost must be tuned jointly.
- Stability results from three seeds per group are exploratory only: differences are modest but broader retrieval regimes can show higher variance, and reranking had limited effect because it used an embedding-based signal related to the original retrieval signal.

## 6. [[wiki/06-recommendations-limitations-conclusion|Recommendations, Limitations, and Conclusion]]

**In one sentence:** Across 56 controlled runs, RAG systems are configuration-sensitive where better retrieval coverage does not necessarily improve generation quality, with small chunks causing preprocessing answer loss, broad retrieval causing context overload and variance, and corruption degrading retrieval, packing, and generation progressively — so RAG must be evaluated as a multi-stage pipeline, with results read as behavioral observations under the tested configuration rather than universal properties.

## Key points

- The study reports a controlled empirical analysis across 56 runs showing RAG systems are configuration-sensitive and improved retrieval coverage does not necessarily translate into improved generation quality.
- Smaller chunks increase preprocessing-induced answer loss, while broader retrieval regimes improve coverage but can introduce context overload and higher variance.
- Under retrieval corruption, degradation is progressive and propagates through retrieval, packing, and generation.
- Retrieval uses an embedding-based signal closely related to retrieval, so a cross-encoder reranker or hybrid retriever may produce different behavior; chunking uses non-overlapping token windows only, while overlapping or semantic chunking may reduce answer fragmentation.
- Retrieval noise is random corruption (random chunk replacement) rather than adversarial or semantically similar distractor injection, and the stability study uses three seeds per group, sufficient for exploratory variance analysis but not for broad statistical claims.
- Internal validity is threatened by answer-string matching for gold-in-packed-context and EM/F1 (can understate semantically correct answers or overstate evidence when strings are ambiguous), mitigated for retrieval by using context id for Hit@k rather than answer text alone.
- External validity is limited to the fixed 500-question QA subset, the single corpus, and the tested range of retrieval depths, so results are behavioral observations under the tested pipeline configuration.

## 7. [[wiki/07-appendix-run-configs|Appendix Run Configurations: Role, Chunk, k, Rerank]]

**In one sentence:** The appendix's representative runs tie the main-paper tradeoff analysis to exact configurations, showing best-EM (run 19/20, EM 0.496), highest-retrieval (run 31, Hit@k 0.850), a retrieval-generation mismatch (run 23, gold 0.818 but EM 0.196), and stable noise-anchor and stability-group numbers.

## Key points

- Runs 19 and 20 (chunk 120, k 3, noise 0) define the best-EM / high-F1 region with identical scores whether rerank is off or on: Hit@k 0.790, gold 0.766, EM 0.496, F1 0.556.
- Run 31 (chunk 140, k 5, rerank off, noise 0) records the highest Hit@k at 0.850 with gold 0.804, yet EM 0.454 and F1 0.524 fall below the best-EM region.
- Run 23 (chunk 120, k 5, rerank off, noise 0) is the highest gold-in-packed / mismatch case: gold 0.818 and Hit@k 0.842 but EM 0.196 and F1 0.242.
- Noise anchor B (run 38: chunk 80, k 5, rerank on, 20% noise) is the strongest noisy run with Hit@k 0.692, gold 0.630, EM 0.394, F1 0.519, ahead of anchors A, C, and D on EM/F1.
- Noise anchor A (run 37: chunk 80, k 2, rerank off, 20% noise) is the weakest noisy run with Hit@k 0.566, gold 0.502, EM 0.324, F1 0.423.
- Stability groups show rerank on/off pairs with identical means: groups A/B (80, k 2, 20% noise, 3 seeds) give EM 0.357 (std 0.0058) and F1 0.456 (std 0.0091), while groups C/D (140, k 5, 20% noise, 3 seeds) give EM 0.381 (std 0.0140) and F1 0.491 (std 0.0108).

## The argument in five moves

1. RAG is framed as a multi-stage reliability problem (preprocessing, retrieval, packing, generation) studied via 56 controlled runs over chunk size, top-k, reranking, noise, and seeds on a fixed 500-question / 20,958-context testbed.
2. The fixed chunk–retrieve–rerank–pack–generate pipeline with stage-separated metrics (Hit@k, gold-in-packed-context, EM/F1) makes configuration tradeoffs explicit instead of collapsing them into final accuracy.
3. Sensitivity results show the central mismatch: broader retrieval raises Hit@k and gold-in-packed-context, but EM/F1 peak at moderate depth (chunk 120, top-k 3) and decline under heavier context load, while small chunks already lose answers before retrieval.
4. Robustness and stability results show progressive multi-stage degradation under 10–30% retrieval corruption and modest seed variance that is higher in broader regimes, with embedding-similarity reranking having limited effect.
5. The study therefore prescribes multi-stage evaluation — separate retrieval/generation metrics, packing survival and failure rates, joint tuning of top-k/chunk/budget with token/latency costs, corruption testing, and stability checks — read as behavioral observations under the tested configuration rather than universal RAG properties.
