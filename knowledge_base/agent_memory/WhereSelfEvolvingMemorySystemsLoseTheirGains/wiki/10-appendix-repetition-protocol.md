> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Repetition Protocol: What Is Repeated at Each Level
**In one sentence:** The paper repeats measurements at two levels — re-evaluating the same frozen version and rerunning the whole evolution loop from the same root — and finds that re-evaluation alone flips many outcomes while full reruns reproduce the direction but not the size of gains.
## Key points
- Fixed-version re-evaluation freezes configuration, memory, prompts, and questions and regenerates only outcomes; on MemPro's three roots (462 question pairs) it turns 39 of 117 failures correct and 22 of 345 correct answers wrong, a net change of +3.7 pp at a flip rate of 13.2%.
- Evolution repetition reruns the whole loop from the same starting system, initial memory, questions, and loop settings with new proposals and executions, four repetitions per loop.
- For EvolveMem and four ARC configurations, the standard deviation of a conversation's endpoint score across repetitions is 1.3–3.3 pts versus 0.4–0.5 pts at the initial version, but the sign of each conversation's gain is the same in every repetition.
- Held-out gains of MemPro and GEPA are measured against the re-evaluated root at 78.50%, with ties in development score going to the earlier version, and each selected version is evaluated once on held-out questions so the gain spread contains evaluation noise.
- On LongMemEval_S (Table 10), re-evaluation flips 2.5–5.7% of outcomes in F1-selected loops and 8.7% in MemPro, and 44–83% of accepted steps stay within 2σ; reruns reproduce gain direction but not size — every loop gains on held-out on average, yet MemPro's held-out gain ranges +4.0 to +12.8 pp and ARC open/inc ends two of four runs on its root.
- On Mem-Gallery (Table 11), the query-image arm scores +6.25 F1 points higher than the caption arm on 487 image questions (95% interval [+2.82, +8.38]) but −0.07 points on 1,224 identical-input questions, and the two arms' evolution gains differ by only 0.53 points.
- Even at temperature 0, re-evaluation flips outcomes: two evaluations of the same MemPro root at temperature 0 flip 12 of 78 (15.4%) with only 42% identical answer text, matching the most divergent pair at 0.3, so the authors keep the released temperature and use re-evaluation of an unchanged version as the noise reference.
---
## Two repetition levels
**Covers:** Repetitions paragraphs 1–2

A fixed-version re-evaluation "freezes the configuration, memory, prompts, and questions and regenerates only the outcomes." "Table 1a applies it to the version that each loop selected, with three further evaluations."

> "Re-evaluating MemPro's three roots once at the released temperature covers 462 question pairs. It turns 39 of their 117 failures correct and 22 of their 345 correct answers wrong, a net change of +3.7 pp at a flip rate of 13.2%."

An evolution repetition "instead reruns the whole loop. It freezes the starting system, the initial memory, the questions, and the loop settings, and draws new proposals and executions. Each loop has four such repetitions."

> "For EvolveMem and the four ARC configurations of Table 1b, the standard deviation of a conversation's endpoint score across repetitions is 1.3–3.3 pts, compared with 0.4–0.5 pts at the initial version. The sign of each conversation's gain, however, is the same in every repetition."

> "The held-out gains of MemPro and GEPA are measured against the re-evaluated root at 78.50%, with ties in development score going to the earlier version. Each selected version is evaluated once on the held-out questions, so the spread of these gains also contains evaluation noise."

## LongMemEval repetitions (Table 10)
**Covers:** LongMemEval repetitions section + Table 10

"Table 10 repeats the two measurements of Table 1 on LongMemEval_S. GEPA runs once and selects its seed prompt, so it has no re-evaluation entries. EvolveMem and ARC are scored by the mixed F1 score, in which the abstention questions take the refusal score, and MemPro and GEPA by judge accuracy. The held-out gain is the gain of the selected version over the root on the 400 held-out questions, and SD is the standard deviation over the four runs."

> "As on LoCoMo, re-evaluation flips 2.5–5.7% of outcomes in the F1-selected loops and 8.7% in MemPro, and 44–83% of the accepted steps stay within 2σ. Reruns reproduce the direction of the gain but not its size: every loop gains on the held-out questions on average, yet MemPro's held-out gain ranges from +4.0 to +12.8 pp across its runs, and ARC open/inc ends two of its four runs on its root."

Table 10 — variation of feedback under repetition on LongMemEval ((a) same version, 3 more evaluations; (b) same root, loop run 4 times):

| System | Selection metric | Flip rate (%) | 2σ of score | Steps within 2σ k/n (%) | Rounds | Dev. gain Mean | Dev. gain SD | Held-out gain Mean | Held-out gain SD |
|---|---|---|---|---|---|---|---|---|---|
| EvolveMem | F1 | 3.7 | 2.9 | 6/10 (60%) | 7 | +7.7 | 3.5 | +10.1 | 3.8 |
| ARC closed/r0 | F1 | 2.5 | 2.2 | 15/21 (71%) | 9 | +10.1 | 1.0 | +11.5 | 4.8 |
| ARC closed/inc | F1 | 5.7 | 3.4 | 8/13 (62%) | 8 | +10.4 | 2.3 | +12.6 | 2.5 |
| ARC open/r0 | F1 | 3.4 | 2.6 | 4/9 (44%) | 7 | +9.8 | 4.7 | +14.2 | 3.9 |
| ARC open/inc | F1 | 4.3 | 2.9 | 6/8 (75%) | 8 | +7.2 | 8.6 | +7.9 | 9.5 |
| MemPro | Judge | 8.7 | 5.9 | 20/24 (83%) | 10 | +18.3 | 2.2 | +7.8 | 4.0 |
| GEPA | Judge | — | — | — | 30 | 0.0 | — | +0.3 | — |

## Mem-Gallery query images, measured (Table 11)
**Covers:** Mem-Gallery section + Table 11

"Table 11 reports the two arms of Appendix B.4. Panel (a) compares them on the shared memory of round 0, where the only difference in input is the 487 questions with a query image."

> "The image arm scores +6.25 points of F1 higher on these questions, with a 95% bootstrap interval over the twenty scenarios of [+2.82, +8.38], and differs by −0.07 points on the 1,224 questions that receive identical input."

> "Panel (b) gives the gain of each arm's selected version. The two gains differ by 0.53 points, well inside the 2σ of a re-evaluation in panel (c), and all twenty scenarios gain in both arms."

> "Panel (c) repeats the measurements of Table 1a and the retention counts of Table 3 on the selected versions. The flip rates, the share of accepted steps within 2σ, and the early-to-late decline of repairs with a flat or rising regression volume are the same as in the caption-only runs, and late revisions break at least as many questions as they repair in both arms."

> "The substitution of captions for query images thus changes the score on the questions that carry an image but none of the findings of Sections 3–5."

(a) Same memory, image minus caption:

| Group | n | F1 (pts) | Judge binary (pp) |
|---|---|---|---|
| With a query image | 487 | +6.25 [+2.82, +8.38] | +5.13 [+2.95, +7.09] |
| Without a query image | 1,224 | −0.07 [−0.28, +0.12] | −0.20 [−0.48, +0.07] |

(b) Evolution gain (Round 0, Selected, Gain; token F1 in points):

| Arm | Round 0 | Selected | Gain |
|---|---|---|---|
| Image | 55.32 | 68.60 | +13.28 |
| Caption | 53.50 | 67.31 | +13.81 |

(c) Selected version, three more evaluations:

| Arm | Flip (%) | 2σ (pts) | Steps within 2σ |
|---|---|---|---|
| Image | 1.68 | 2.28 | 30/61 (49%) |
| Caption | 1.56 | 2.26 | 33/65 (51%) |

Repair and regression volume, early → late (pp):

| Arm | Repair | Regression |
|---|---|---|
| Image | 4.5 → 1.9 | 2.0 → 2.9 |
| Caption | 5.0 → 2.2 | 2.9 → 2.9 |

## Decoding temperature (Table 12)
**Covers:** Decoding temperature section + Table 12

> "Re-evaluation flips outcomes even at temperature 0. MemPro's released evaluation decodes its task model at temperature 0.3 and its judge at temperature 0. Setting all six task-model calls to temperature 0 does not make a version reproducible on the model service we use."

> "As shown in Table 12, two evaluations at temperature 0 flip as many outcomes as the most divergent pair at 0.3. The variation arises in the service itself. Five calls with an identical 9,000-character prompt at temperature 0 return five distinct outputs from Qwen3-30B-A3B, with or without a fixed seed, and the outputs diverge within the first 50 characters. Qwen3-max returned five distinct outputs on one day and two on another. We therefore keep the released temperature and use the re-evaluation of an unchanged version as the noise reference throughout."

Table 12 — two evaluations of the same MemPro root at temperature 0 and at released temperature 0.3 (308-question split for last row; last column = share with identical answer text):

| Evaluation pair | Questions | Outcomes flipped | Identical answers |
|---|---|---|---|
| Temperature 0, twice | 78 | 12 (15.4%) | 42% |
| Temperature 0.3, pairs | 78 | 7.7–15.4% | 44% |
| Temperature 0.3, pairs | 308 | 7.8–11.0% | 48% |

## Measurement protocol (Appendix C start)
**Covers:** Section C / C.1 / C.2 opening as present in chunk

"This section details the failure-stage probes of Section 2 and reports how reliable their labels are. It then defines how claims, proposals, and actions are mapped to stages, and gives the labels and the acceptance rule of the intervention arms of Section 6. Appendix D prints the prompts that the probes and the arms use."

C.1 Failure-stage probes (partial, as in chunk):

> "The probes attribute a failure to a stage by intervening on its answer context. Each intervention changes one stage at a time and keeps the system's own answer model, answer prompt, and context format, in the order of Section 2."

- "A failure that turns correct on replay is replay-correct and forms its own category, and a failure that stays wrong when answered from its gold evidence is gold-unresolved and receives no stage."
- "A failure belongs to memory extraction (S1) when the needed information did not reach memory, and to memory retrieval (S2) when memory holds it but the answer context does not. It belongs to answer generation (S3) when the context holds the evidence and the answer is still wrong."
- "A probe answer counts as correct at a token F1 of at least 0.5."
- Two added interventions keep provenance from deciding a stage on its own: S3 requires answering from gold-linked memories already in context to turn correct; a nearby-turn (within two positions of a gold turn) injection replaces the tail of retrieved context up to half of retrieval depth; these change 4.9% of EvolveMem and ARC labels.
- "The probe for MemPro and GEPA therefore assigns planning, retrieval, integration, sufficiency checks, and continued retrieval to S2, and S3 starts at the final evidence-summary answer interface," with three consistent answers as primary criterion (two of three as sensitivity analysis) and 2,809 completed question-level records.

C.2 Label reliability: "Table 13 reports three checks of the probe labels, namely repeated probing of the same failures, a second probe solver, and manual annotation."
