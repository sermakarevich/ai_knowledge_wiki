> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Ablation Tables (Tables IV and VI)
**In one sentence:** At the same token budget SkillReducer (score 0.909, retention 0.949) significantly outperforms four baselines (p ≤ 0.003), and ablation shows taxonomy-driven classification is the key component while reference deduplication alone retains 1.000 and even beats the original.
## Key points
- Table IV baseline comparison (N=50, same token budget, one-sided sign tests on non-tied pairs): A (Original) score 0.921; C (SkillReducer) score 0.909, retention 0.949.
- Four baselines trail C: P (LLMLingua) 0.767 / 0.820 with W/T/L 28/16/6 and p <0.001; L (LLM direct) 0.866 / 0.918 with 19/26/5 and p = 0.003; T (Truncation) 0.791 / 0.845 with 27/17/6 and p <0.001; R (Random sent.) 0.694 / 0.750 with 38/10/2 and p <0.001.
- LLMLingua's low retention (0.820) reflects a mismatch where perplexity-based pruning discards operationally critical tokens while the taxonomy preserves all core rules.
- Table VI ablation (50 skills × 5 tasks): D (no skill) 0.559 / 0.596 / ∆A −0.380; A (Original) 0.939 / 1.000; C (Full pipeline) 0.926 / 0.987 / −0.012.
- Without taxonomy-driven classification (C4, compress all with no classify) retention drops to 0.919 (score 0.863, ∆A −0.076), a 6.8pp gap versus the full pipeline; C2 (body compress, no classify) is 0.882 / 0.940 / −0.056.
- Reference deduplication only (C3) is the safest component at 0.944 / 1.000 / +0.005, outperforming the original (0.944 > 0.939) because it keeps the full body untouched; description-only compression (C1) is 0.925 / 0.985 / −0.014 with negligible task effect.
- The Gate 2 feedback loop contributes: 38 of 600 skills (6.3%) triggered at least one feedback iteration, with 22 recovering in the first round and 9 of the remaining 16 in the second (31/38 = 81.6% total recovery).
---
## Table IV — Baseline comparison
**Covers:** ablation results in Tables IV and VI — baseline comparison at same token budget

| Method | Score | Retention | W/T/L | p |
|---|---|---|---|---|
| A (Original) | 0.921 | — |  |  |
| C (SKILLREDUCER) | 0.909 | 0.949 | — | — |
| P (LLMLingua) | 0.767 | 0.820 | 28/16/6 | <0.001 |
| L (LLM direct) | 0.866 | 0.918 | 19/26/5 | 0.003 |
| T (Truncation) | 0.791 | 0.845 | 27/17/6 | <0.001 |
| R (Random sent.) | 0.694 | 0.750 | 38/10/2 | <0.001 |

Design note from chunk: `BASELINE COMPARISON (N=50, SAME TOKEN BUDGET). ONE-SIDED SIGN TESTS ON NON-TIED PAIRS.`

Verbatim findings:

> "DUCER significantly outperforms all four (p ≤ 0.003)."

> "LLMLingua's low retention (0.820) reflects a fundamental mismatch: perplexity-based pruning discards linguistically predictable but operationally critical tokens, while our taxonomy preserves all core rules."

Method note from chunk: baselines are `LLMLingua [5] (perplexity-based pruning), LLM direct compression, truncation, and random sentence removal (50 skills, 3–5 tasks each)`.

## Table VI — Ablation study (RQ3: Component Contribution)
**Covers:** ablation results in Tables IV and VI — six-condition ablation on 50 skills

| Cond. | Components | Score | Ret. | ∆A |
|---|---|---|---|---|
| D | (no skill) | 0.559 | 0.596 | −0.380 |
| A | Original | 0.939 | 1.000 | — |
| C | Full pipeline | 0.926 | 0.987 | −0.012 |
| C1 | Desc. only | 0.925 | 0.985 | −0.014 |
| C2 | Body compress (no classify) | 0.882 | 0.940 | −0.056 |
| C3 | Ref deduplication only | 0.944 | 1.000 | +0.005 |
| C4 | Compress all (no classify) | 0.863 | 0.919 | −0.076 |

Table header from chunk: `ABLATION STUDY (50 SKILLS × 5 TASKS)`.

Verbatim findings:

> "Taxonomy-driven classification is the key component: without it (C4), retention drops to 0.919, a 6.8pp gap versus the full pipeline."

> "Reference deduplication is the safest component: C3 achieves retention 1.000 and even outperforms the original (0.944 > 0.939), since it keeps the full body untouched and only removes redundant reference content, a pure less-is-more gain."

> "Description compression (C1) has negligible effect on task performance (∆A = −0.014), as it operates on the routing layer."

## Gate 2 feedback loop contribution
**Covers:** ablation results in Tables IV and VI — feedback-loop recovery counts

- `38 of 600 skills (6.3%) triggered at least one feedback iteration`
- `22 recovered in the first round, and 9 of the remaining 16 recovered in the second (31/38 = 81.6% total recovery)`
