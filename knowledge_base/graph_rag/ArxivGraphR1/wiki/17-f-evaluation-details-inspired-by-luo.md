[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# F. Evaluation Details Inspired by Luo
**In one sentence:** Inspired by Luo et al. (2025a) and Jin et al. (2025a), Graph-R1 evaluates performance with four metrics — Exact Match, F1, Retrieval Similarity, and GPT-4o-mini Generation Evaluation over 7 criteria.
## Key points
- Evaluation follows Luo et al. (2025a) and Jin et al. (2025a) using four metrics: (i) Exact Match (EM), (ii) F1 Score, (iii) Retrieval Similarity (R-S), and (iv) Generation Evaluation (G-E).
- Exact Match (EM) checks whether the predicted answer exactly matches ground truth after normalization, averaged as `EM = 1/N Σ I{norm(y_i) = norm(y_i*)}` (Eq. 31).
- F1 Score measures token-level overlap via harmonic mean of precision and recall: `F1 = 1/N Σ 2·|tokens(y_i) ∩ tokens(y_i*)| / (|tokens(y_i)| + |tokens(y_i*)|)` (Eq. 32).
- Retrieval Similarity (R-S) assesses semantic similarity between retrieved and gold knowledge via cosine of embeddings: `R-S = 1/N Σ cos(Enc(k_retr^(i)), Enc(k_gold^(i)))` (Eq. 33).
- Generation Evaluation (G-E) reflects generation quality as the mean of GPT-4o-mini scores across 7 criteria: `G-E = 1/N Σ 1/7 Σ_{d=1}^{7} s_{i,d}` (Eq. 34).
- The 7 G-E dimensions in Figure 10 are comprehensiveness, knowledgeability, correctness, relevance, diversity, logical coherence, and factuality, each scored 0–10 with a detailed scoring guide.
- The chunk closes by pointing to Section G / Table 3 for hyperparameter configurations (model backbone, input limits, training configuration, retrieval setup), without giving values in this chunk.
---
## Four-metric setup
**Covers:** Appendix F evaluation details.

> "Inspired by Luo et al. (2025a); Jin et al. (2025a), we evaluate model performance using four metrics:"

| # | Metric | What it measures |
|---|---|---|
| (i) | Exact Match (EM) | whether the predicted answer exactly matches the ground truth (Eq. 31) |
| (ii) | F1 Score | token-level overlap between predicted answer `y_i` and ground-truth `y_i*` via harmonic mean of precision and recall (Eq. 32) |
| (iii) | Retrieval Similarity (R-S) | semantic similarity between retrieved `k_retr` and gold knowledge `k_gold` (Eq. 33) |
| (iv) | Generation Evaluation (G-E) | generation quality via GPT-4o-mini scores across 7 criteria in Figure 10 (Eq. 34) |

## (i) Exact Match (EM)
> "EM measures whether the predicted answer exactly matches the ground truth. Let norm(·) denote the normalization function:"

```text
EM = 1/N Σ_{i=1}^{N} I{norm(y_i) = norm(y_i*)} .  (31)
```

## (ii) F1 Score
> "The F1 score measures the token-level overlap between the predicted answer y_i and the ground-truth answer y* using the harmonic mean of precision and recall:"

```text
F1 = 1/N Σ_{i=1}^{N} 2·|tokens(y_i) ∩ tokens(y_i*)| / (|tokens(y_i)| + |tokens(y_i*)|) .  (32)
```

## (iii) Retrieval Similarity (R-S)
> "R-S assesses semantic similarity between retrieved k_retr and gold knowledge k_gold. Let Enc(·) be the semantic embedding function:"

```text
R-S = 1/N Σ_{i=1}^{N} cos(Enc(k_retr^(i)), Enc(k_gold^(i))) .  (33)
```

## (iv) Generation Evaluation (G-E) and Figure 10 seven dimensions
> "G-E reflects generation quality. Let s_{i,d} be GPT-4o-mini scores across 7 criteria (Figure 10):"

```text
G-E = 1/N Σ_{i=1}^{N} 1/7 Σ_{d=1}^{7} s_{i,d} .  (34)
```

Figure 10 title in chunk: `Figure 10. Seven Dimensions for Generation Evaluation.`

| Dimension | Verbatim definition in chunk |
|---|---|
| comprehensiveness | "whether the thinking considers all important aspects and is thorough" |
| knowledgeability | "whether the thinking is rich in insightful, domain-relevant knowledge" |
| correctness | "whether the reasoning and answer are logically and factually correct" |
| relevance | "whether the reasoning and answer are highly relevant and helpful to the question" |
| diversity | "whether the reasoning is thought-provoking, offering varied or novel perspectives" |
| logical_coherence ("logical coherence") | "whether the reasoning is internally consistent, clear, and well-structured" |
| factuality | "whether the reasoning and answer are based on accurate and verifiable facts" |

Each dimension has a `Scoring Guide (0–10)` in the chunk (e.g., 10 = Extremely thorough / exceptional depth / fully accurate / fully focused / exceptionally rich and original / highly logical / all facts accurate; 0 = no comprehensiveness / no meaningful knowledge / entirely wrong or nonsensical / entirely irrelevant / no diversity or originality / entirely illogical or unreadable / completely fabricated or factually wrong throughout, with graded 8–9, 6–7, 4–5, 1–3 steps).

## Pointer to G. Implementation Details
> "As shown in Table 3, we summarize the detailed hyperparameter configurations used throughout our experiments, including model backbone, input limits, training configuration, and retrieval setup."

Table title in chunk: `Table 3. Hyperparameter settings for baselines and Graph-R1.` — no hyperparameter values are present in this chunk.

**Covers:** Appendix F evaluation details.
