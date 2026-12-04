> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix: Targeting of Every Labeled Run (Table 34) Plus Repair, Budget, Case Studies, and Limitations
**In one sentence:** Table 34 shows that agents mostly target stable parent failures yet newly fixed questions are mostly fragile or replay-correct, and the chunk also reports repair comparisons, matched-evaluation controls, compute budgets, four failed-edit case studies, and the paper's limitations.
## Key points
- Table 34 sums every labeled run without paired acceptance over ten rounds: targets are questions the agent names as cause/motivation, Stable is the share that are stable parent failures, and newly-correct questions were wrong in the parent and right in the child.
- E0 (MemPro) Run 1 names 13 targets, 69% stable, 91 newly correct, of which 52% were fragile or replay-correct in the parent and 38% fragile alone.
- E1 (+ ledger) names far more targets (81, 74, 65 for Runs 1–3) with 86–97% stable, 98–108 newly correct, 60–66% fragile or replay-correct, and 45–57% fragile alone.
- E2 (+ failure stages) Run 1 names 28 targets, 96% stable, 106 newly correct, 71% fragile or replay-correct, and 49% fragile alone.
- Repair-vs-revision paired comparisons (Table 35, n ≈ 1,359–1,384) are mixed: E1+repair reaches +6.25 pp (z = 6.18) in Round 3 but −1.95 pp (z = −2.54) in Round 8, with several rounds within band.
- A second evaluation alone does not help: E0-2x reaches 89.35 ± 1.35% dev and +2.59 ± 2.12 pp held-out versus 89.87 ± 1.76% and +3.24 ± 1.40 pp for single-evaluation E0, while E1+repair reaches 92.73 ± 1.48% dev and +4.76 ± 0.84 pp (Welch p = 0.08 vs both baselines).
- Four failed edits (Table 38) break parent-correct questions mainly by displacing gold memory from context (Cases A, B) or by changing the answer despite gold in context (Cases C, D).
---
## Table 34: Targeting of every labeled run
**Covers:** Table 34 caption and rows

Definition from the chunk: "Targets are the questions the agent names as the cause or motivation of a revision, and Stable gives the share of them that are stable failures of the parent. Newly correct questions are wrong in the parent's evaluation and correct in the child's, and the last two columns give the share of them that were fragile or replay-correct in the parent and fragile alone."

| Arm | Run | Targets | Stable (%) | Newly correct | Fragile or replay-correct (%) | Fragile (%) |
|---|---|---|---|---|---|---|
| E0 (MemPro) | 1 | 13 | 69 | 91 | 52 | 38 |
| E1 (+ ledger) | 1 | 81 | 86 | 98 | 66 | 57 |
| E1 (+ ledger) | 2 | 74 | 97 | 98 | 60 | 45 |
| E1 (+ ledger) | 3 | 65 | 86 | 108 | 65 | 47 |
| E2 (+ failure stages) | 1 | 28 | 96 | 106 | 71 | 49 |

## Table 35: Within-round repair comparisons
**Covers:** Table 35 rows

"All eight within-round repair comparisons with held-out results. Each difference pairs the repair child with its uncorrected revision on common questions. Positive and negative threshold crossings are both retained."

| Arm | Round | Paired n | Repair − revision (pp) | z | Reported threshold |
|---|---|---|---|---|---|
| E1 + repair | 2 | 1,377 | +2.98 | 3.10 | Positive |
| E1 + repair | 3 | 1,359 | +6.25 | 6.18 | Positive |
| E1 + repair | 4 | 1,379 | +2.10 | 2.31 | Positive |
| E1 + repair | 5 | 1,371 | +1.24 | 1.52 | Within band |
| E1 + repair | 7 | 1,367 | +0.73 | 0.98 | Within band |
| E1 + repair | 8 | 1,382 | −1.95 | −2.54 | Negative |
| E2 + repair | 3 | 1,384 | +0.22 | 0.26 | Within band |
| E2 + repair | 5 | 1,378 | −0.65 | −0.76 | Within band |

## Table 36 and matched-evaluation controls
**Covers:** Table 36, cost paragraph, E0-2x control

- Table 36 ("Selected incumbents of the first E1+repair run"): Dev (%) 75.97 (Root), 82.14 (1), 84.09 (2), 87.98 (3), 89.29 (4), 91.16 (5), 91.86 (6), 93.18 (7), 92.84 (8); Held-out gain 0, +0.22, +3.76, +1.81, +3.05, +1.88, +1.37, +2.34, +3.44. Note: "Later improvements on development do not imply that held-out accuracy rises monotonically."
- Base cost: "(22–27 hours and 120–132 million kimi-k3 tokens per arm). Repair rounds nearly double the rest, since each repair child is a further agent session with its own evaluation and re-evaluation, and the two repair arms produce 17 and 19 versions, spend 26 additional agent hours, and use 265–375 million tokens."
- "Adding a second evaluation alone improves neither held-out gain nor run-to-run stability. E0-2x reaches 89.35 ± 1.35% on development and gains +2.59 ± 2.12 pp on held-out questions, compared with 89.87 ± 1.76% and +3.24 ± 1.40 pp for single-evaluation E0."
- "By contrast, E1 + repair reaches 92.73 ± 1.48% on development and gains +4.76 ± 0.84 pp on held-out questions, ahead of both E0 and E0-2x with lower run-to-run spread, though two-sided 95% confidence intervals against both baselines still include zero (Welch p = 0.08)."

## Table 37: Budget of the intervention arms
**Covers:** Table 37 and note

"MemPro, seed 2028, ten rounds, first run of each arm. Dev. evaluations count full 154-question evaluations, the agent's own (A) plus the harness re-evaluation (B). Replayed: wrong answers replayed at temperature 0 and probed for their stage. Held-out: 1,386-question evaluations."

| Arm | Versions | A | B | Replayed | Held-out | Agent hrs | Repair hrs | Hooks hrs | Wall | Agent tokens (M) |
|---|---|---|---|---|---|---|---|---|---|---|
| E0 (MemPro) | 10 | 10 | 10 | 238 | 5 | 25.5 | — | 13.7 | 28.4 | 132 |
| E1 (+ ledger) | 10 | 10 | 10 | 273 | 4 | 22.2 | — | 9.2 | 32.7 | 120 |
| E2 (+ failure stages) | 10 | 10 | 10 | 206 | 4 | 26.5 | — | 11.6 | 40.6 | 130 |
| E1 + repair | 10 + 7 | 17 | 17 | 314 | 16 | 27.0 | 25.7 | 11.0 | 67.1 | 375 |
| E2 + repair | 10 + 9 | 19 | 19 | 390 | 7 | 26.4 | 26.3 | 15.2 | 69.8 | 265 |

Note: "E0's re-evaluations, replays, and hooks were run for measurement only and never shown to the agent." Also: "Agent tokens are kimi-k3 input plus output over all sessions, of which 97–98% are cached input."

## Case studies: four failed edits (Table 38)
**Covers:** Section G, Table 38, Cases A–D

- "This section traces four edits at the question level and shows by which route an edit breaks questions that its parent answered correctly."
- "Table 38 traces four edits that lower the score, one for each kind of operator, one of which targets its parent's bottleneck stage."

| Edit (stage) | Aligned | Fixed/broken | Context changed | Gold in context | Main route |
|---|---|---|---|---|---|
| A EvolveMem, intent planning (S2) | yes | 6/21 | 123/124 | 33→17 | gold memory displaced (15 of 21) |
| B ARC closed/inc, time decay and fusion weights, context 20→15 (S2) | no | 5/60 | 158/158 | 83→36 | gold memory displaced (45 of 60) |
| C EvolveMem, targeted re-extraction (S1) | no | 4/4 | 41/116 | 4→3 | new memories in context (2 of 4) |
| D ARC open/inc, per-category answer prompt (S3) | no | 11/15 | 0/139 | 45→45 | answer changes with gold in context (13 of 15) |

- "Cases A and B, one aligned and one not, lose correct answers through the same route, as the edit reorders or shortens the retrieved context and pushes the gold memory out."
- Case A example: parent answers "Which country was Evan visiting in May 2023?" with "Canada", child answers "Not enough information" once the Jasper road-trip memory leaves context.
- Case B example: "In what country did Jolene's mother buy her the pendant?" changes from "France" to "Colombia" for the same reason.
- Case C: new near-duplicate of gold memory enters context; "How did Joanna feel on October 25, 2022 about seeing her characters come alive on the big screen?" drifts from "Surreal and satisfying" to a paraphrase.
- Case D: rewritten answer prompt leaves every context intact, yet "Which outdoor gear company likely signed up John for an endorsement deal?" changes from "Under Armour" to a refusal.
- "Whether an edit targets the bottleneck stage thus does not decide how it breaks other questions, since the routes follow the shared component it changes."

## Limitations (Section H)
**Covers:** Section H

- "Stage-reference coverage. Our failure-stage probe abstains on failures that neither replay nor gold evidence resolves, so the stage readings of Section 4 cover roughly a third of observed failures across three coarse stages."
- "Development-to-held-out transfer. We diagnose the three failure modes primarily on the development questions that drive loop selection, and on LoCoMo and Mem-Gallery the held-out questions share conversation histories with the development set, whereas LongMemEval holds out whole histories (Appendix B.4)."
- "Intervention scale and statistical power. Our intervention arms evaluate MemPro on one 154-question split where the agent inspects the same questions used for acceptance, and with three to five runs per arm, held-out mean differences smaller than about 3 pp remain underpowered."
