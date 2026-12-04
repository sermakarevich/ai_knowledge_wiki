> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# I. Analysis of Graph-R1's Generalizability on O.O.D. Settings
**In one sentence:** O.O.D. cross-validation of Search-R1 (3B) and Graph-R1 (3B) across six datasets shows Graph-R1 achieves higher F1 and higher O.O.D.-to-I.I.D. ratios, indicating more stable cross-domain generalization via multi-turn hypergraph retrieval trained with end-to-end RL.
## Key points
- O.O.D. cross-validation compares Search-R1 (3B) and Graph-R1 (3B) across six datasets: 2Wiki, HotpotQA, MusiQue, NQ, PopQA, and TriviaQA.
- Figure 11 presents (a–b) F1 comparison and (c–d) O.O.D.-to-I.I.D. ratios for the six datasets.
- Figures 11a and 11b show Graph-R1 outperforms Search-R1 on all six datasets in O.O.D. validation.
- Notable O.O.D. F1 gains are reported on NQ and TriviaQA.
- The chunk attributes stability under distribution shifts to Graph-R1's "multi-turn interaction with hypergraph retrieval".
- Figures 11c and 11d show Graph-R1 achieves higher O.O.D.-to-I.I.D. ratios than Search-R1, "often above 85% and exceeding 90% in some cases".
- The chunk attributes this robustness and cross-domain generalizability to "end-to-end RL over knowledge hypergraph".
---
## O.O.D. cross-validation setup
**Covers:** Appendix I opening; Figure 11 setup across six datasets

The chunk states the verification setup verbatim as:

> "As shown in Figure 11, to verify generalization, we conduct O.O.D. cross-validation for Search-R1 (3B) & Graph-R1 (3B) across six datasets: (a-b) F1 comparison, and (c-d) O.O.D.-to-I.I.D. ratios."

Figure 11 caption in the chunk:

> "Figure 11. F1 comparison and performance ratios across six datasets under O.O.D. cross-validation."

The six dataset rows named in the figure extraction are 2Wiki, HotpotQA, Musique, NQ, PopQA, and TriviaQA.

## F1 Performance Across Datasets
**Covers:** Appendix I, "F1 Performance Across Datasets" paragraph; Figures 11a and 11b

Verbatim claim:

> "Figures 11a and 11b show that Graph-R1 outperforms Search-R1 on six datasets in O.O.D. validation, with notable gains on NQ and TriviaQA."

Verbatim mechanism claim:

> "Its multi-turn interaction with hypergraph retrieval ensures more stable performance under distribution shifts."

| What Figures 11a–11b report | Exact content from chunk |
|---|---|
| Compared models | Search-R1 (3B) and Graph-R1 (3B) |
| Metric | F1 Score |
| Evaluation | O.O.D. validation on six datasets |
| Datasets with notable gains named | NQ and TriviaQA |

Note on numbers: the chunk body contains a garbled OCR extraction of the Figure 11 numeric panels (lines with interleaved F1 values and percentages for 2Wiki, HotpotQA, Musique, NQ, PopQA, TriviaQA); the cell-level values are not legibly recoverable from the chunk text alone, so no per-cell F1 numbers are reproduced here.

## Robust Generalization Ability
**Covers:** Appendix I, "Robust Generalization Ability" paragraph; Figures 11c and 11d

Verbatim claim:

> "Figures 11c and 11d show that Graph-R1 achieves higher O.O.D.-to-I.I.D. ratios than Search-R1, often above 85% and exceeding 90% in some cases, reflecting its strong robustness and cross-domain generalizability via end-to-end RL over knowledge hypergraph."

| What Figures 11c–11d report | Exact content from chunk |
|---|---|
| Compared models | Search-R1 vs Graph-R1 |
| Metric | O.O.D.-to-I.I.D. ratio (%) |
| Graph-R1 level stated | "often above 85% and exceeding 90% in some cases" |
| Attributed mechanism | "end-to-end RL over knowledge hypergraph" |

**Covers:** Appendix I, Analysis of Graph-R1's Generalizability on O.O.D. Settings; Figure 11 (a–b F1 comparison; c–d O.O.D.-to-I.I.D. ratios) for Search-R1 (3B) and Graph-R1 (3B) on 2Wiki, HotpotQA, MusiQue, NQ, PopQA, TriviaQA
