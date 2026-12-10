[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Retention: Repairs Do Not Accumulate Across Rounds
**In one sentence:** Late revisions repair fewer questions than early ones while regressions persist, so in 16 of 18 settings late revisions break at least as many questions as they fix and much of the recorded repair is evaluation noise.
## Key points
- Repair volume falls from early (E) to late (L) revisions in all 18 settings (six methods on three datasets), while regression volume falls less or not at all in all but one setting.
- In 16 of 18 settings, late revisions break at least as many questions as they repair.
- Equation 4 predicts this pattern once early retrieval upgrades drain the bottleneck-stage pool: the repair term (1 − p)ϕr shrinks while the regression term ph from shared components persists.
- Each revision is paired with its actual parent (accepted or not), reporting share of evaluated questions repaired vs broken in pp, split into early and late halves; counts and F1-scored rows are in Appendix Table 27.
- The no-edit baseline is the flip rate of an unchanged system between two evaluations (no-edit flips ε+ and ε−); repair/regression volumes above noise are obtained by subtracting these rates (Appendix F.2, Table 30).
- In EvolveMem on LoCoMo, noise accounts for a third of late flips: repairs above noise fall from 4.0 to 1.9 pp while regressions above noise rise from 1.3 to 2.3 pp.
- Late repair volumes drop toward no-edit flip levels (e.g., late ARC closed/r0 on LoCoMo repairs about as many as its unchanged re-evaluation; MemPro falls below that level; GEPA stays near it throughout), and about half of questions an unchanged system turns correct on re-evaluation turn wrong again on a third evaluation.
- When MemPro parent and child are each evaluated three times, only 4 of 98 late recorded repairs go from wrong in all three parent evaluations to correct in all three child evaluations; the rest are not stably reproduced.
---
## Table 3: repair and regression volumes, early vs late
**Covers:** Section 7 Table 3; Section 5 Failure Mode III through start of Section 6

Table 3 reports, per revision against its actual parent, questions repaired or regressed in pp of evaluated questions, with early (E) and late (L) halves plus no-edit repair (Rep.) and regression (Reg.) flips. The same six methods on three datasets, each scored by the metric it selects on:

| System | LoCoMo Repair E / L | LoCoMo Regr. E / L | LoCoMo No-edit Rep. / Reg. | Mem-Gallery Repair E / L | Mem-Gallery Regr. E / L | Mem-Gallery No-edit Rep. / Reg. | LongMemEval Repair E / L | LongMemEval Regr. E / L | LongMemEval No-edit Rep. / Reg. |
|---|---|---|---|---|---|---|---|---|---|
| EvolveMem | 5.0 / 2.9 | 2.4 / 3.3 | 1.0 / 1.0 | 3.5 / 2.2 | 1.3 / 2.7 | 1.0 / 0.7 | 7.2 / 3.9 | 7.0 / 4.9 | 1.8 / 4.0 |
| ARC closed/r0 | 8.7 / 1.2 | 1.8 / 2.3 | 1.1 / 1.3 | 7.2 / 1.0 | 1.3 / 2.5 | 0.3 / 0.4 | 6.6 / 1.3 | 2.8 / 1.3 | 1.4 / 2.0 |
| ARC closed/inc | 10.9 / 2.8 | 2.7 / 5.5 | 0.6 / 0.8 | 6.8 / 1.2 | 1.6 / 2.1 | 0.5 / 0.0 | 8.5 / 4.7 | 5.1 / 4.7 | 1.7 / 3.0 |
| ARC open/inc | 7.6 / 2.2 | 3.7 / 3.0 | 1.2 / 1.9 | 4.4 / 1.8 | 1.4 / 2.4 | 0.6 / 0.5 | 11.2 / 5.0 | 7.4 / 5.2 | 1.5 / 2.8 |
| MemPro | 6.7 / 4.7 | 6.1 / 5.6 | 6.0 / 6.1 | 4.7 / 4.0 | 4.5 / 3.9 | 2.3 / 4.1 | 7.3 / 3.9 | 4.6 / 4.2 | 3.3 / 4.0 |
| GEPA | 6.6 / 6.3 | 6.0 / 7.0 | 5.5 / 6.7 | 5.3 / 4.0 | 4.3 / 2.9 | 2.3 / 4.1 | 6.3 / 4.2 | 7.0 / 7.5 | 3.3 / 4.0 |

## Failure Mode III: repairs do not accumulate across rounds
Self-evolution presumes each accepted version keeps earlier repairs and adds its own, but unstable evaluations and shared-component regressions compound across rounds once early upgrades shrink the main failure pool. Newly repaired questions fail at the next step far more often than already-correct questions (Appendix Table 28).

Context from the chunk on why early gains happen first:

> "all 17 aligned edits in EvolveMem and ARC closed/r0 that raise the score do so before the parent enables semantic retrieval. Within this menu, stage information thus helps by reaching the retrieval upgrade sooner rather than by extending the gains beyond it."

Along MemPro's LoCoMo lineages, a single step flips about as many held-out questions as a root re-evaluation and roughly a third change state at least once (Appendix Table 32), yet each lineage ends 3–6 pp above its root; MemPro's net gain is positive on every evaluated split (Appendix Table 31).

Summary quote from the chunk:

> "In short, repairs shrink toward the level of no-edit flips as the rounds proceed, while regressions persist. The loops see neither effect. They evaluate each version once, count every turn from wrong to correct as a repair, and see the regressions of an edit only through its net change."

## Bridge to Section 6 interventions (as stated in this chunk)
Section 6 gives MemPro's loop the repair and regression counts and lets it accept a revision only when repairs outweigh regressions. To obtain per-question labels, the harness evaluates every new version twice and replays failures at temperature zero: fragile when the two evaluations disagree, replay-correct when both fail but the replay succeeds, and stable otherwise.

**Covers:** Table 3 caption and values; Section 5 Failure Mode III (repair volumes shrink, regressions persist, no-edit flips, noise decomposition, 4/98 stable-repair check, lineage turnover); lead-in to Section 6 (paired acceptance idea and fragile/replay-correct/stable labels).
