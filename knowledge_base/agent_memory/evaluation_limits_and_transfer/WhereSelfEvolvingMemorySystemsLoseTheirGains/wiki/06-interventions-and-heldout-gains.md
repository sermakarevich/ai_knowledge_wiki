[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Interventions and Held-Out Gains
**In one sentence:** Repair rounds with paired acceptance make MemPro runs more reproducible and raise development accuracy, but held-out gains stay at about 3–4 pp with no significant difference between arms.
## Key points
- E1 + repair reaches the highest development accuracy of the five arms, 92.31 versus 86.69 for E0, with SD of 0.49 across its three runs.
- Its held-out gain has SD of 0.29 pp across runs versus 2.00 for the four E0 runs, showing much lower run-to-run variation.
- Across all five arms, development accuracy rises by 10 to 16 pp over the root.
- In E0–E2 selection uses only the first evaluation while in repair arms both evaluations enter acceptance, yet every arm gains about 3–4 pp on held-out questions.
- Differences of E1 and E1 + repair from E0 on held-out questions are not significant, with 95% intervals below +3 pp.
- A control that evaluates unmodified MemPro twice and selects by the mean gains +2.59 ± 2.12 pp, no better than single-evaluation E0 at +3.24 ± 1.40 pp, while E1 + repair gains +4.76 ± 0.84 pp (two-sided 95% intervals still include zero).
- Only 5 of the root's 20 stable failures turn correct when answered from their gold evidence, so most remaining development failures cannot be attributed to the memory system.
- Doubling the development set to 308 questions lets unmodified MemPro raise held-out accuracy by nearly 6 pp, yet only 2 of its 15 revisions exceed the set's own variation while 13 stay within noise.
---
## Repair rounds and paired acceptance
**Covers:** Section 6 intervention results through Conclusion (chunk lines 4–30, 52–66)

Losses located in Sections 3–5 can thus be reduced within the loop. With repair rounds and paired acceptance, end-to-end runs become much more reproducible: E1 + repair reaches 92.31 development accuracy against 86.69 for E0 (SD 0.49 across three runs), and its held-out gain SD is 0.29 pp versus 2.00 for E0's four runs.

| Arm | Development accuracy | Held-out gain (approx.) | Run-to-run variation |
|-----|----------------------|-------------------------|----------------------|
| E0 | 86.69 | about 3–4 pp | held-out SD 2.00 pp (4 runs) |
| E1 + repair | 92.31 | about 3–4 pp | dev SD 0.49; held-out SD 0.29 pp (3 runs) |
| All five arms | +10 to +16 pp over root (dev) | about 3–4 pp each | — |

Selection rule difference: in E0–E2, selection uses only the first evaluation and the second stays well above the root, whereas in the repair arms both enter acceptance. Even so, Table 4 shows every arm gains about 3–4 pp on held-out questions, and E1 / E1 + repair differences from E0 are not significant (95% intervals below +3 pp).

Control experiment (five matched controls per arm under one local task model and judge): evaluating unmodified MemPro twice and selecting by the mean (+2.59 ± 2.12 pp) improves neither held-out gain nor variance over single-evaluation E0 (+3.24 ± 1.40 pp), whereas E1 + repair gains +4.76 ± 0.84 pp, though two-sided 95% intervals still include zero. So stability does not come simply from evaluating twice.

## Why larger development gains carry over only in part
**Covers:** open explanations and resolution-limit test

> "It remains open why the larger development gains carry over to held-out questions only in part, beyond any held-out advantage smaller than the roughly 3 pp that 154-question runs can detect."

Two explanations fit the data:

1. Once noisy flips are filtered out, most remaining development failures cannot be attributed to the memory system — only 5 of the root's 20 stable failures turn correct when answered from gold evidence. Repairing them may take question-specific changes rather than memory-system fixes.
2. Late accepted steps change only one or two stable questions, within the variation of the development set itself.

Direct test of the resolution limit: doubling the development set to 308 questions with repeated evaluations lets unmodified MemPro raise held-out accuracy by nearly 6 pp over the root, yet only 2 of its 15 revisions exceed this variation while the other 13 stay within noise. A larger development set lets major steps come through; smaller late steps remain hard to select.

Future work left open: combine these mechanisms with larger or withheld selection sets, and check whether held-out gains come from the same kinds of failures as development gains.

## Related work and conclusion as stated in chunk
**Covers:** Sections 7–8

Related work positions the paper as locating the bottleneck on every version of a changing system (rather than decomposing one fixed system's scores), tracking repairs and breaks across every accepted version with survival, and using intervention labels as the reference for diagnoses, proposals, and edits of a running loop.

Conclusion restated:

> "Self-evolving memory systems typically gain early and then level off."

Losses traced: in evaluation, re-evaluating an unchanged version alters its failed-question set and many failures vanish on replay or persist with annotated evidence; in revision, bottleneck targeting raises repairs without reducing shared-component regressions; in retention, repairs shrink across rounds while regressions persist and much recorded repair would also appear on re-evaluating the unchanged version. Verified feedback, repair rounds, and paired acceptance reduce these losses in MemPro and raise held-out accuracy with lower variation. Recommendation: a self-evolving system should evaluate each revision more than once and weigh repairs against regressions at the question level.
