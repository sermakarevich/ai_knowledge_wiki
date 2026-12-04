> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix Tables 27–29: Counts Report (Early vs Late Repairs and Regressions)
**In one sentence:** Tables 27–29 re-score every run in early vs late halves and show repair volume falls while regression volume persists or rises, so late revisions break at least as many questions as they repair and single-pass flips are increasingly noise.
## Key points
- Every run is split into first and second halves in production order: per conversation or scenario for EvolveMem and ARC, per seed for MemPro and GEPA (rounds 1–7 vs 8–15 for MemPro).
- Table 27 re-scores every Table 3 row by F1>0 and adds two F1-selected arms: the EvolveMem-paper loop and a MemPro run selecting by F1 for fifteen rounds on seed-2028.
- On the LongMemEval column of Table 3, repair volume falls early-to-late for all six methods while regression volume falls less or rises, so late revisions break at least as many as they repair for every method.
- ARC closed/r0, MemPro, and GEPA late LongMemEval repairs sit within one point of their no-edit flips; only one of 30 scored ARC edits there is aligned, with ~8 attributable failures per 100 dev questions.
- In the two Mem-Gallery query-image arms (Table 11c), repair volume falls (4.5→1.9 pp image, 5.0→2.2 pp caption) while regression rises or holds (2.0→2.9 pp image, flat 2.9 pp caption), so late breaks ≥ late repairs in both.
- Table 28 tracks new repairs one accepted step ahead: new repairs are lost more often than controls even without any edit (e.g. 5.4% vs 0.9% for ARC closed/r0), and pure re-evaluation loses 48% (MemPro 12/25), 45% (GEPA 14/31), 57% (ARC open/inc 8/14) vs ~1–5% for controls.
- Table 29 judge-scores judge-selected EvolveMem and ARC runs; Gallery EvolveMem is the exception with repair volume rising 3.8→4.0 pp, and ARC open/inc has only two newly repaired queries followed by an update in that cohort — so selection and outcome metrics must be stated together.
---
## How the counts are split
**Covers:** split rule (first vs second half in production order)

> "Every run splits its revisions into a first and a second half in production order, per conversation or scenario for EvolveMem and ARC and per seed for MemPro and GEPA (rounds 1–7 and 8–15 for MemPro)."

## Table 27: all settings scored by F1>0
**Covers:** Table 27 definition plus F1-selected arms

> "Table 27 scores every row of Table 3 by F1>0 and adds two F1-selected arms, the loop of the EvolveMem paper and a MemPro run that selects by F1 for fifteen rounds on the seed-2028 split."

Table 27 columns: Early/late n, Repair E/L (pp), Regress E/L (pp), No edit repair/regression volume with comparison pairs, Next loss (share of new repairs and controls wrong after next update, %, as in Table 28). Selected rows (Repair E/L, Regress E/L):

- LoCoMo EvolveMem (29/38): 5.0/2.9 repair, 2.4/3.3 regress; ARC closed/r0 (26/31): 8.7/1.2, 1.8/2.3; ARC closed/inc (23/31): 10.9/2.8, 2.7/5.5; ARC open/inc (20/23): 7.6/2.2, 3.7/3.0; MemPro (28/32): 5.3/4.5, 4.5/4.4; GEPA (20/22): 5.1/4.8, 4.9/5.3; EvolveMem paper loop (20/26): 7.9/4.2, 3.5/3.1; MemPro F1-selected (7/8): 5.0/4.2, 4.3/4.1.
- Gallery EvolveMem (60/79): 3.5/2.2, 1.3/2.7; ARC closed/r0 (48/54): 7.2/1.0, 1.3/2.5; ARC closed/inc (53/64): 6.8/1.2, 1.6/2.1; ARC open/inc (34/47): 4.4/1.8, 1.4/2.4; MemPro (28/32): 4.4/3.3, 4.1/3.0; GEPA (5/5): 4.2/3.2, 4.6/2.7.

Note: "§ Fewer than 50 new repairs" and "a The non-elitist loop of the EvolveMem paper's Algorithm 1, instead of the released code's default elitist loop, from the same round 0."

## LongMemEval third-benchmark column
**Covers:** Table 3 LongMemEval column + aligned-edit ledger note

> "Repair volume falls from early to late revisions there for all six methods, whereas regression volume falls by less or rises, so late revisions break at least as many questions as they repair for every method."

- "The late repairs of ARC closed/r0, MemPro, and GEPA are within one point of their no-edit flips, whereas those of the other three loops stay above them."
- "The aligned-edit ledger of Table 2 is not repeated on LongMemEval, because an EvolveMem or ARC version there has about eight attributable failures on average among its 100 development questions, most of them on the same few questions, and only one of the 30 scored ARC edits there is aligned."

## Query-image arms (Appendix B.4, Table 11c)
**Covers:** image vs caption arms on Mem-Gallery

> "Repair volume falls from 4.5 to 1.9 pp in the image arm and from 5.0 to 2.2 pp in the caption arm, while regression volume rises from 2.0 to 2.9 pp in the image arm and stays at 2.9 pp in the caption arm."

- "Late revisions therefore break at least as many questions as they repair in both arms, as in the rows above."
- "These two runs are a check on the caption substitution of Section 2 and do not enter the eighteen settings of Section 5."

## Table 28: what happens one accepted step after a new repair
**Covers:** Table 28 design, after-update vs after-no-edit, pure re-evaluation

> "The two groups are selected differently, since a new repair is defined by a recent flip, which selects less stable questions, whereas a control has two consecutive correct outcomes."

- "The higher loss of new repairs therefore also appears without any edit (for example, 5.4% versus 0.9% for ARC closed/r0) and is not evidence that later edits target recent repairs, and only the adjacent step is measured."
- "In a separate pure-re-evaluation sequence, MemPro loses 12/25 (48%) of queries that just flipped correct, GEPA 14/31 (45%), and ARC open/inc 8/14 (57%), while controls lose 4.8%, 4.4%, and 1.1%, respectively."
- "Those samples show why one flip should be verified before it is treated as a lasting repair."
- "Other pure-re-evaluation cohorts contain at most four newly correct queries and are not used for a broad comparison."
- "Counts are adjacent question-steps, which can share versions and queries, so no independence-based significance claim is made."

Selected Table 28 values (After an update: New / Control; After no edit: New / Control): LoCoMo EvolveMem n=145: 8.3/2.0; n=33: 6.1/0.5. ARC closed/r0 n=92: 9.8/1.2; n=167: 5.4/0.9. MemPro n=336: 28.9/4.6 (no no-edit steps). GEPA n=160: 36.9/5.5 (no no-edit steps). Gallery ARC closed/r0 n=179: 7.8/0.9; n=87: 1.1/0.1. Note: "n: new repairs followed by that step type; § fewer than 50; —: no such step."

## Selection-metric warning and Table 29
**Covers:** judge-selected cohort caveats + Table 29

> "ARC open/inc has only two newly repaired queries followed by an update in the judge-selected cohort. Gallery EvolveMem is an exception to declining repair volume under this selection metric."

> "Selection metric and outcome metric must therefore be specified together, because cross-scoring a judge-selected tree with F1 answers a different question."

> "Table 29: Judge-selected EvolveMem and ARC runs, scored with their own judge ... MemPro and GEPA, which select by the judge natively, are in Table 3."

Table 29 rows (Early/late n, Repair E/L, Regress E/L, Next loss new/control): LoCoMo EvolveMem (30/39): 7.3/2.5, 2.2/2.8, 11.9/1.2. ARC closed/r0 (24/28): 10.4/2.0, 2.3/4.6, 10.9/1.2. ARC closed/inc (15/23): 16.2/2.3, 1.9/4.9, 8.0/0.9. ARC open/inc (18/22): 4.9/1.3, 2.2/2.5, 0/0. Gallery EvolveMem (59/79): 3.8/4.0, 2.9/4.5, 26.2/3.3.

## Why late rounds stall: noise decomposition and MemPro stable flips
**Covers:** Table 30 / Equation 4 intro + MemPro 16-version verification

> "Table 30 separates real edit effects from evaluation noise to show why late rounds stall. For EvolveMem and the two ARC variants, we subtract the directional no-edit flip rates ε+ and ε−, estimated from 20 unchanged-version pairs in EvolveMem and 31 in each ARC variant, from the observed wrong-to-right and right-to-wrong fractions F and B in Equation 4."

- "We find that early and late revisions diverge in two ways. First, no-edit flips grow from roughly a quarter of all early flips to a third in EvolveMem and about two thirds in ARC, so single-pass changes become increasingly dominated by noise. Second, the real repairs that remain above noise collapse while real regressions persist or grow."
- "In ARC closed/r0, adjusted repairs fall from 7.62 to 0.13 pp while regressions nearly double to 1.05 pp, making the late adjusted net gain strictly negative, with a 95% conversation-bootstrap interval of [−1.26, −0.54] pp."
- "EvolveMem and ARC open/inc still fix 1.88 and 1.01 pp of failures above noise in late rounds, yet concurrent regressions of 2.30 and 1.03 pp cancel those gains, leaving late net intervals of [−1.82, 1.17] pp and [−0.73, 0.95] pp around zero."
- MemPro 16-version run over 308 development questions: "each version has three evaluations on identical stored memory, we retain a stable repair only when the parent fails all three evaluations and the child passes all three, and apply the reverse rule for a stable regression."
- "We find that 90–95% of MemPro's single-pass flips are unconfirmed by three evaluations. Across the last eight revisions, only 4 repairs and 7 regressions out of 232 single-pass flips are stably reproduced, while the remaining 221 involve unstable answers whose direction three evaluations cannot settle."
- "That leaves 0.16 pp of stable late repairs per revision, indistinguishable from the 0.15 pp per direction produced by splitting six evaluations of the unchanged root into two groups of three."
- "Taken together, the decomposition shows two reasons late rounds stop producing net progress. In MemPro, nearly all late single-pass flips are unconfirmed noise and stable repairs drop to the level of an unchanged root, whereas in the F1-selected loops, the real repairs that remain are offset or outweighed by concurrent regressions."
