> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# LLM-INSTRUCT at UZH Shared Task 2026: Constraint-Aware Retrieval and Selective Debate for Paragraph-Level Argument Mining — X post

## Post

Interesting read on UN tagging from a Vietnam university team, suggesting narrow 141 tags, then pick.
Retrieve 40, cap 5, debate hard ones.
Shrink choice beats scale for valid JSON.
F1 35.83->40.08, 1st with 8B, ranks only.
Caps or more reasoning?
https://arxiv.org/abs/2607.20430

## Long version

Interesting read on UN tagging from a Vietnam university team, suggesting narrow 141 tags, then pick.
They write tags as topic path plus code, retrieve 40, cap 5 per paragraph and 2 per area, debate hard ones inside the set.
Shrink choice beats scale for valid JSON.
Dev F1 35.83->40.08, 1st overall with open 8B models (Qwen3-8B, an 8B open model). Paths worth 7.74 F1, examples 5.17. Scores never released, only ranks; rare tags 2.51% F1.
Cap the set or add reasoning first?

## Reply

Tran et al., Vietnamese-German University / RMIT Vietnam, 2026.

## Media

none

## Why this angle

The source's core idea is that narrowing 141 tags before generation wins strict-JSON tagging, carried by the post's line "narrow 141 tags, then pick".
Chose the shrink-vs-scale take with the 35.83->40.08 climb because metadata paths (-7.74 F1) and retrieved examples (-5.17) are the strongest subset deltas; kept the ranks-only caveat and rare-tag 2.51% flag over debate/relations, which have no isolated gains.
