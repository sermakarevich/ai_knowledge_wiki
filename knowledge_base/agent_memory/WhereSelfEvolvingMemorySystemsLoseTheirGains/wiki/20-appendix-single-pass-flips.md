[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix Table 30: Single-Pass Flips per LoCoMo Revision
**In one sentence:** Table 30 reports single-pass flips per LoCoMo revision in percentage points of evaluated questions, split into early and late halves, separating no-edit/unconfirmed flips from adjusted/stable repairs and regressions.
## Key points
- Table 30 reports flips in pp of evaluated questions, with parentheses giving the no-edit or unconfirmed share of all flips.
- The first three loops use binary F1 and report no-edit flips plus the excess in each direction (adjusted repairs and adjusted regressions).
- MemPro uses judge outcomes on 308 development questions and reports unconfirmed flips and stable transitions instead.
- Early and late halves follow Table 3 (7 and 8 revisions on the MemPro tree), and entries are rounded independently.
- EvolveMem: early 7.37 all flips with 2.07 no-edit (28%), 3.97 adj. repairs, 1.34 adj. regressions; late 6.25 all flips with 2.07 no-edit (33%), 1.88 adj. repairs, 2.30 adj. regressions.
- ARC closed/r0: early 10.56 all flips with 2.40 no-edit (23%), 7.62 adj. repairs, 0.54 adj. regressions; late 3.59 all flips with 2.40 no-edit (67%), 0.13 adj. repairs, 1.05 adj. regressions.
- ARC open/inc: early 11.23 all flips with 3.13 no-edit (28%), 6.37 adj. repairs, 1.73 adj. regressions; late 5.16 all flips with 3.13 no-edit (61%), 1.01 adj. repairs, 1.03 adj. regressions.
- MemPro: early 10.16 all flips with 9.18 unconfirmed (90%), 0.65 stable repairs, 0.32 stable regressions; late 9.42 all flips with 8.97 unconfirmed (95%), 0.16 stable repairs, 0.28 stable regressions.
---
## Table 30 definition
**Covers:** Table 30 caption and measurement note

> "Table 30: Single-pass flips per LoCoMo revision, in pp of evaluated questions. Parentheses give the no-edit or unconfirmed share of all flips. The first three loops use binary F1 and report no-edit flips and the excess in each direction. MemPro uses judge outcomes on 308 development questions and reports unconfirmed flips and stable transitions. Early and late halves follow Table 3 (7 and 8 revisions on the MemPro tree). Entries are rounded independently."

## Table 30 values
**Covers:** Table 30 body (EvolveMem, ARC closed/r0, ARC open/inc, MemPro; early vs late)

| Loop | Half | All flips | No-edit / Unconfirmed flips | Adj. repairs / Stable repairs | Adj. regressions / Stable regressions |
|---|---|---:|---:|---:|---:|
| EvolveMem | Early | 7.37 | 2.07 (28%) | 3.97 | 1.34 |
| EvolveMem | Late | 6.25 | 2.07 (33%) | 1.88 | 2.30 |
| ARC closed/r0 | Early | 10.56 | 2.40 (23%) | 7.62 | 0.54 |
| ARC closed/r0 | Late | 3.59 | 2.40 (67%) | 0.13 | 1.05 |
| ARC open/inc | Early | 11.23 | 3.13 (28%) | 6.37 | 1.73 |
| ARC open/inc | Late | 5.16 | 3.13 (61%) | 1.01 | 1.03 |
| MemPro | Early | 10.16 | 9.18 (90%) | 0.65 | 0.32 |
| MemPro | Late | 9.42 | 8.97 (95%) | 0.16 | 0.28 |

Note: per the chunk, the first three rows use columns "No-edit flips", "Adj. repairs", "Adj. regressions"; the MemPro rows use "Unconfirmed", "Stable repairs", "Stable regressions".
