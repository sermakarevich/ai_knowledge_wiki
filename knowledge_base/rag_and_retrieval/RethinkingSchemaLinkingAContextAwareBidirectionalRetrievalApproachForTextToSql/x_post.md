> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Rethinking Schema Linking: A Context-Aware Bidirectional Retrieval Approach for Text-to-SQL — X post

## Post
Interesting read on Text-to-SQL from Nahid et al, U Alberta: pick tables both ways before writing SQL.
Tables-down, columns-up, keep either.
Filtering closes half the perfect gap.
BIRD 92.9% recall, +5.8 to 57.9%, 6 calls vs 78. Dev-only, trust it alone?
https://arxiv.org/abs/2510.14296

## Long version
Interesting read on Text-to-SQL from Nahid et al, U Alberta, Huawei Canada: fetch the right tables first, searching both directions, before writing SQL. Filtering alone closes about half the full-to-perfect gap, with no SQL fixing. That is the line I would keep from this paper.

The question gets enriched (subquestions, keywords, values), then a tables-down pass and a columns-up pass run over it, and the union keeps what either finds. Each catches what the other misses, so measure linking on its own instead of burying it in end-to-end scores.

BIRD: 92.9% recall at 25.8% noise vs CHESS 97.1% at 30.6%, +5.8 points to 57.9% accuracy, 6 calls and 10.5k tokens vs 300k+ and ~47s. Dev-only, and a fifth of the context is still noise — pilot it, don't platform it yet. Would you trust the filter with no fix-up step?
https://arxiv.org/abs/2510.14296

## Reply
Nahid, Rafiei, Zhang and Zhang, U Alberta + Huawei Canada, 2026

## Media
Figure 2, the table-first plus column-first refinement diagram

## Why this angle
The source's core idea is that schema linking should be a standalone bidirectional retrieval step, carried by the post's line "fetch the right tables first, searching both directions, before writing SQL". The take (filtering alone closes half the perfect-schema gap, so measure linking separately) was chosen from the verdict over baseline-scoreboard detail because it is the one claim a non-expert can use; the evidence pairs the single recall number with its noise rate, the accuracy gain, and the 6-vs-78 call cost to make each number concrete.
