[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Results: Leaderboard, Development Trajectory, and Component Diagnostics
**In one sentence:** Early recall-oriented runs raised coarse paragraph-type scores but collapsed Task 1b through over-prediction, and the final run fixed this with metadata-aware retrieval, retrieved examples, per-dimension caps, and closed-set validation — with metadata-aware prototypes (−7.74 F1 without them) and retrieved examples (−5.17 F1 without them) as the strongest components.
## Key points
- LLM-INSTRUCT-2 was the first submission and corresponds to the earlier Phase2-style run (Table 5 context).
- Early recall-oriented configurations raised coarse paragraph-type scores but harmed Task 1b badly via over-prediction from loose tag selection creating many cross-dimension false positives.
- The final run corrected over-prediction by combining metadata-aware retrieval before generation, retrieved examples in the tag prompt, per-dimension caps during selection, and strict closed-set validation after decoding.
- Subset ablations use the same stratified 12-document subset and fast decoding setting and must be read as relative component evidence, not absolute final-system scores (Table 6).
- Replacing Dimension | Category | CODE prototypes with CODE-only text reduces subset Task 1b F1 by 7.74 points — the strongest component effect.
- Removing retrieved examples lowers recall from 22.76% to 16.68% and F1 by 5.17 points, showing they supply paragraph-level usage context.
- Closed-set filtering has little effect on subset F1 but is retained for schema safety: disabling it introduced 8 official tags outside the retrieved candidate set and 5 invalid raw tags; per-dimension caps are a smaller regularizer (full-corpus F1 40.26% → 39.84%, FPs 3,529 → 3,575 when removed).
- Sparse-label recognition remains unsolved: tags with >20 references reach 42.43% F1 (57.22% precision, 33.71% recall), but 6–20 references drop to 16.61% F1 and ≤5 references to only 2.51% F1, with broad dimensions (Policy theme 623 FP, Teachers 547 FP) dominating false positives.
---
## Table 5: Leaderboard context
**Covers:** Table 5 caption fragment

- Table 5 reports: "Official leaderboard ranks from the UZH Shared Task."
- Footnote: "∗ LLM-INSTRUCT-2 is our first submission and corresponds to the earlier Phase2-style run."

## 4.3.2 Development trajectory
**Covers:** Section 4.3.2

- "Table 4 summarizes the main development phases."
- "The pattern is informative. Early recall-oriented configurations raised coarse paragraph-type scores but harmed Task 1b badly. The reason was over-prediction: loose tag selection created many cross-dimension false positives."
- "The final run corrected this failure mode by combining metadata-aware retrieval before generation, retrieved examples in the tag prompt, per-dimension caps during selection, and strict closed-set validation after decoding."

## 4.3.3 Component diagnostics (Table 6)
**Covers:** Section 4.3.3 + Table 6 caption

- Table 6 caption: "Subset component diagnostics for Task 1b on a stratified 12-document subset under the same fast decoding setting. Removing retrieved examples mainly reduces recall, while replacing metadata-aware prototypes with CODE-only prototypes substantially reduces both precision and F1. Closed-set filtering has little effect on F1 but is retained for schema safety."
- Method note: "The subset ablations use the same stratified 12-document subset and the same fast decoding setting, so they should be read as relative component evidence rather than absolute final-system scores."
- Metadata-aware prototypes: "replacing the Dimension | Category | CODE prototype with CODE-only text reduces subset Task 1b F1 by 7.74 points."
- Retrieved examples: "removing them lowers recall from 22.76% to 16.68% and F1 by 5.17 points."
- Closed-set filtering: "does not materially change subset F1, but it prevents out-of-candidate and invalid raw tags from reaching the final JSON."
- Per-dimension-cap full-corpus ablation: "removing the cap changes F1 from 40.26% to 39.84% and increases false positives from 3,529 to 3,575."
- Reliability guard detail: "disabling closed-set filtering introduced 8 official tags outside the retrieved candidate set and 5 invalid raw tags in the trace, even though the subset F1 changed only marginally. We therefore retain this step as a reliability guard rather than an accuracy-driven component."

## Phase 3 error analysis by dimension, tag, and frequency
**Covers:** Section 4.3.3 error-inspection paragraphs

- Largest false-positive counts by dimension: "Policy theme (623 FP), Teachers (547 FP), Legal frameworks (388 FP), Curriculum (325 FP), and Education level (321 FP)."
- Most frequent false-positive tags: "LAW_REG (194 FP), POL_EIE (161 FP), T_OTHER (137 FP), POL_CUR (110 FP), and PEDAG_OTHER (93 FP)."
- Diagnosis quote: "This supports the over-prediction diagnosis: broad policy-related dimensions are semantically close to many paragraphs and are therefore easy to over-select under recall-oriented prompting."
- By tag frequency: "For tags appearing more than 20 times in the internal reference, Phase 3 achieved 57.22% precision, 33.71% recall, and 42.43% F1. For medium-frequency tags with 6–20 references, F1 dropped to 16.61%; for rare tags with at most five references, F1 was only 2.51%."
- Summary: "Thus, the constraint-aware design reduced broad over-prediction but did not solve sparse-label recognition."

## Box 4.3.3: Representative model output
**Covers:** Box 4.3.3 (verbatim)

- Paragraph (English): "While acknowledging that the number of compulsory school years may vary between countries, [the Conference] considers it desirable that the number of actual years of schooling should in no case be less than seven, and notes that this minimum is already exceeded in many countries."
- Type: "operative"
- Tags: "LAW_REG, ISC_1"
- Outgoing relations: "2, 4, 7 → complemental."
- Interpretation: "A legal-regulatory recommendation aligned with nearby policy paragraphs."

## 4.4 Output statistics
**Covers:** Section 4.4

- Organization: "the final submission JSON is organized by recommendation-level TEXT_ID values" and "contains 89 prediction instances spanning 44 unique source documents, where the source document title is read from METADATA.structure.doc_title."
- Caveat: "Because the held-out test release does not expose gold relation labels, we cannot compute candidate recall or per-label precision/recall against gold for the final submission."
- Graph counts: "produced 13,323 directed edges among 132,840 possible within-instance paragraph pairs, for a graph density of 10.03%."
- Label distribution: "8,949 complemental, 4,199 supporting, 160 modifying, and 15 contradictive."
- Non-adjacency: "9,566 edges, or 71.80%, spanned more than one paragraph."

## 4.5 Compute report
**Covers:** Section 4.5

- Hardware: "2×NVIDIA GeForce RTX 3090 24GB GPUs"
- Time: "processed the 89 prediction instances in 1:42:03, averaging 68.81 seconds per prediction instance, 2.07 seconds per paragraph, or 34.5 minutes per 1k paragraphs."

## 5.1 System strengths (as summarized in chunk)
**Covers:** Section 5.1 fragment

- "Four implementation choices appear central."
- "First, metadata-aware tag prototypes are important: the CODE-only diagnostic produced the largest observed subset drop."
- "Second, retrieved examples improve recall by supplying paragraph-level usage context without expanding the label inventory."
- "Third, admissibility rules improve reliability by projecting predictions back to the retrieved official candidate set."
- "Fourth, per-dimension caps act as a modest regularizer, reducing false positives on the full corpus even though their absolute F1 effect is smaller than the retrieval-related components."
