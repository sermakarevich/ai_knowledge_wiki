> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Pipeline Methodology and Evaluation
**In one sentence:** The study evaluates a chunk–retrieve–rerank–pack–generate pipeline with reranking on/off, a ~452-token packing budget, deterministic FLAN-T5 generation, and stage-separated metrics across 32 sensitivity plus 12 robustness plus 12 stability runs.
## Key points
- Reranking is evaluated in two states, on and off, reordering candidates by embedding cosine similarity, with limited measurable effect under the tested small-top-k conditions.
- Retrieved chunks are packed under an approximate maximum context budget of 452 tokens, tracked by packed token count, packed chunk count, and whether the gold answer appears in packed context.
- Generation uses `google/flan-t5-base` with deterministic/greedy decoding and max new tokens = 32 (with a 512-token truncation limit), answering only from packed context or saying `NOT_FOUND`.
- Four metrics separate pipeline stages: Hit@k for retrieval, gold-in-packed-context for packing survival, and EM/F1 for final answer quality.
- Sensitivity covers 32 baseline runs at zero noise over chunk size {80, 100, 120, 140} × top-k {2, 3, 4, 5} × rerank {off, on} to characterize tradeoffs, not a universal best.
- Robustness covers 12 runs across four anchors (80/k2/off, 80/k2/on, 140/k5/off, 140/k5/on) with 10%, 20%, and 30% chunk-replacement noise; stability repeats four groups at fixed 20% noise with seeds 1, 2, and 3.
- The environment is Google Colab NVIDIA T4, Python 3.10, transformers v4.40.x, sentence-transformers v2.7.x, faiss-cpu v1.8.x, torch v2.2.x, with GPT-2 tokenizer for chunking, FLAN-T5 tokenizer for generation, normalized embeddings, and one IndexFlatIP index per chunk-size setting.
---
## Reranking in two states
**Covers:** §3.5 Reranking (fragment) — Table 1 anchor preview

> "Reranking is evaluated in two states: on and off."

- When enabled, "reranking reorders candidate chunks using embedding cosine similarity."
- "Under the tested conditions, reranking had limited measurable effect."
- Caution given verbatim: "We interpret this cautiously because the reranking signal is closely related to the retrieval signal, and because small top k values and packing behavior can reduce the practical effect of reordering."

## Packing
**Covers:** §3.6 Packing

- "Retrieved chunks are packed into a generation context under an approximate maximum context budget of 452 tokens."
- "The system tracks packed token count, packed chunk count, and whether the gold answer appears in the packed context."
- Rationale verbatim: "Packing is treated as a separate stage because retrieval success does not guarantee that answer-bearing evidence reaches the generator."

## Generation
**Covers:** §3.7 Generation

- "Generation uses google/flan-t5-base with deterministic decoding and max new tokens = 32 (Chung et al., 2024)."
- Prompt format verbatim:
  - "Context: <packed context>"
  - "Question: <question>"
  - "Answer briefly using only the context."
  - "If the answer is not present, say NOT_FOUND."
- Environment section adds: "Generation used greedy decoding with max new tokens = 32 and a 512-token truncation limit."

## Metrics
**Covers:** §3.8 Metrics — Equations (4)–(6)

- "We report final answer metrics together with intermediate diagnostic metrics."
- "Exact Match (EM) is the strict normalized match between prediction and the gold answer."
- "F1 is the token-overlap score between prediction and gold answer."
- "Hit@k indicates whether any retrieved chunk comes from the gold context id."
- "Gold-in-packed-context indicates whether the gold answer appears in the final packed context."
- Stage separation verbatim: "These metrics separate stages that are often collapsed into a single score. Hit@k measures whether retrieval reached the correct source context. Gold-in-packed-context measures whether answer-bearing evidence survived packing. EM and F1 measure whether the generator produced the expected answer."
- "Reporting all four allows the analysis to distinguish retrieval failures from packing and generation failures."
- Failure-rate definitions as printed:
  - "retrieval failure rate = #{qi : gold chunk retrieved(qi) = 0} / N, (4)"
  - "packing failure rate = #{qi : gold in packed context(qi) = 0} / N, (5)"
  - "em zero rate = #{qi : EM(qi) = 0} / N. (6)"
- "For stability experiments, we compute mean and standard deviation across repeated seeded runs."

## Experimental environment
**Covers:** §3.9 Experimental Environment

- "Experiments were conducted in Google Colab using an NVIDIA T4 GPU runtime with Python 3.10."
- "The implementation used transformers v4.40.x, sentence-transformers v2.7.x, faiss-cpu v1.8.x, and torch v2.2.x."
- "Token-based chunking used the GPT-2 tokenizer, while generation used the FLAN-T5 tokenizer and google/flan-t5-base."
- "Embeddings were normalized before indexing, and a separate IndexFlatIP FAISS index was created for each chunk-size setting to preserve metadata alignment."

## Experimental design
**Covers:** §4–§4.3 Experimental Design — Equations (7)–(9), Tables 1–2

- "The sensitivity study contains 32 baseline runs. We vary chunk size, retrieval depth, and reranking while holding noise at zero:"
  - "chunk size ∈ {80, 100, 120, 140}, (7)"
  - "top k ∈ {2, 3, 4, 5}, (8)"
  - "rerank ∈ {off, on}. (9)"
- Purpose verbatim: "The purpose is not to identify a universal best configuration. Instead, the sensitivity study characterizes how different configurations trade off retrieval coverage, context size, latency, and generation quality."
- "The robustness study contains 12 runs across four anchor configurations (Table 1). Noise levels are 10%, 20%, and 30%."
- Noise mechanism: "For each retrieved chunk, noise injection replaces the chunk with a random corpus chunk with probability noise percent / 100. The number of retrieved chunks remains fixed."
- "Noise injection and stability experiments use fixed random seeds for reproducibility; Appendix D provides the pseudocode."

| Group | Chunk | top k | Rerank | Noise |
|---|---|---|---|---|
| A | 80 | 2 | off | 20 |
| B | 80 | 2 | on | 20 |
| C | 140 | 5 | off | 20 |
| D | 140 | 5 | on | 20 |

Table 1: Robustness anchor configurations (as printed in chunk; header lists Group / Chunk / top k / Rerank / Noise).

- "The stability study contains 12 repeated-seed runs across four groups (Table 2). Each group is repeated with seeds 1, 2, and 3."
- "Noise is fixed at 20% because it provides a moderate stress condition: strong enough to induce variability, but not so destructive that the pipeline collapses."

Table 2: Stability configurations. Each group is repeated with three seeds. (group-level rows not legible beyond header in this chunk extract.)

## Results fragments present in this chunk extract
**Covers:** §5–§5.3 bleed-through included because it is in the chunk body; Tables 3–4, Figures 2–5 mentions

- "Smaller chunk sizes caused more preprocessing-induced answer loss. With chunk size 80, 23 of the 500 QA pairs lost their answer after filtering. With chunk size 140, only 3 QA pairs were lost (Table 3; Figure 2)."

| Chunk size | Preserved | Lost |
|---|---|---|
| 80 | 477 | 23 |
| 100 | 486 | 14 |
| 120 | 491 | 9 |
| 140 | 497 | 3 |

Table 3: Preprocessing-induced answer survival by chunk size.

- Mechanism: "Smaller non-overlapping chunks fragment contexts more aggressively and produce short tail chunks that are removed by the token-count filter."
- Claim verbatim: "Chunking is not a neutral preprocessing step. It changes the answerability of the evaluation set and should be considered part of the RAG system behavior."
- "Increasing top k improved retrieval coverage. Averaged across baseline configurations, Hit@k increased from 0.726 at top k=2 to 0.834 at top k=5. Gold-in-packed-context also increased from 0.699 to 0.796 across the same range (Figure 3)."

| top k | Hit@k | Gold | EM | F1 | Tokens |
|---|---|---|---|---|---|
| 2 | 0.726 | 0.699 | 0.455 | 0.510 | 242.3 |
| 3 | 0.778 | 0.749 | 0.481 | 0.540 | 341.3 |
| 4 | 0.807 | 0.778 | 0.408 | 0.474 | 425.0 |
| 5 | 0.834 | 0.796 | 0.367 | 0.426 | 470.2 |

Table 4: Baseline means grouped by retrieval depth.

- "However, final answer quality did not follow the same monotonic pattern. Mean F1 peaked at top k=3 and then decreased at higher retrieval depths (Table 4; Figure 4)."
- "Higher top k increases the probability of retrieving the gold context, but it also increases the amount of context passed into generation."
- Mismatch verbatim: "This is the central retrieval-generation mismatch of the study. Retrieval coverage and packed-context coverage are necessary but not sufficient for answer quality."
