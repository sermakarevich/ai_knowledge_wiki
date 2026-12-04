[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Table 23: Development-set resolution for MemPro
**In one sentence:** On a 308-question development split evaluated three times, only the two largest MemPro steps exceed measurement noise, so later smaller gains fall below the development set's resolution and cannot be selected reliably.
## Key points
- Table 23 (MemPro seed 2028) sets resolution in percentage points (pp): resampling the 154 questions at 2σ is 6.3 pp and re-evaluating the root at 2σ is 5.8 pp.
- Gold-recoverable failures (5) contribute 3.2 pp, while one accepted step is 1.3–4.5 pp in rounds 1–5 and 0.65–1.3 pp in rounds 6–10, with one question worth 0.65 pp.
- On the 308-question split, one run of unmodified MemPro (E0) produces 16 versions evaluated three times each, and averaging three evaluations narrows the root 2σ band to 2.54 pp.
- Only 2 of the 15 revisions exceed that band against their parents, at +2.71 and +2.60 pp, and both add date anchoring for temporal questions.
- Along the lineage of the last version, held-out accuracy rises from 77.92% to 83.85%, but only those two steps raise temporal questions significantly (by 15.6 and 9.7 pp) while other questions change within noise at every step.
- Across all 15 revisions, 18 questions flip from wrong in all three parent evaluations to correct in all three child evaluations versus 6.0 expected for the unchanged root, and 15 of the 18 are temporal.
- The five questions repaired by the first of the two revisions all stay wrong when gold evidence is supplied, so its gain does not come from bottleneck-stage failures; the other 13 revisions move the score by at most 1.6 pp and stay inside the band.
---
## Table 23: resolution quantities
Table 23: Development-set resolution for MemPro seed 2028, against the size of accepted steps.

| Quantity | pp |
|---|---|
| Resample the 154 questions, 2σ | 6.3 |
| Re-evaluate the root, 2σ | 5.8 |
| Gold-recoverable failures (5) | 3.2 |
| Accepted step, rounds 1–5 | 1.3–4.5 |
| Accepted step, rounds 6–10 | 0.65–1.3 |
| One question | 0.65 |

Accepted steps are measured by their net stable repairs in the repair arms.

Verbatim note:

> "Note. Accepted steps are measured by their net stable repairs in the repair arms. a Root stable failures that turn correct when answered from their annotated gold turns under a neutral prompt. Fuller evidence recovers more, and the value does not bound the effect of changing prompts, code, or answer formatting."

## The 308-question development run
The run uses "308 development questions. On the 308-question split of Section 6, stratified by conversation, category, and the outcome of the gold-evidence probe with the other 1,232 questions held out, one run of unmodified MemPro (E0) produces 16 versions evaluated three times each on the development questions."
Averaging three evaluations narrows the 2σ band of the root to 2.54 pp, yet "only 2 of the 15 revisions exceed it against their parents, at +2.71 and +2.60 pp, and both add date anchoring for temporal questions."
Along the lineage of the last version, "held-out accuracy rises from 77.92% to 83.85%," but "only these two steps, however, raise the temporal questions significantly, by 15.6 and 9.7 pp, and the other questions change within noise at every step."
Across all 15 revisions, "18 questions turn from wrong in all three evaluations of the parent to correct in all three of the child, compared with 6.0 expected for the unchanged root, and 15 of them are temporal."
"The five questions that the first of the two revisions repairs all stay wrong when the gold evidence is supplied, so its gain does not come from failures at the bottleneck stage," and "the other 13 revisions move the score by at most 1.6 pp and stay inside the band."

## Why later gains fall below resolution
"Taken together, the two splits suggest that the later gains are smaller than the resolution of the development set, which makes them difficult to select reliably."
"Doubling the development set and averaging three evaluations resolves only the largest steps, and each revision changes too few questions for its stage alignment to be tested."
"These estimates assume that flips are independent across questions, and they cover a single seed and a single run of E0."

**Covers:** Appendix Table 23: development-set resolution for MemPro (Table 23 values, note, and 308-question E0 run)
