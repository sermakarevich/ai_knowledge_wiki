> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Per-Model NF vs RelScore vs RepeatScore Results
**In one sentence:** Per-model tables compare no-filtering (NF), single relevance scoring (RelScore), and repeated quality scoring (RepeatScore/QualityOnce) across CONFLICTS, NQ Open, RAMDocs, and controlled distractor settings, with paired bootstrap intervals and exact paired probabilities.
## Key points
- Table 15 reports normalized EM and token F1 (%) for CONFLICTS (n=237) and NQ Open (n=497–500), with each model row using its complete matched question set.
- On NQ Open, RelScore and RepeatScore beat NF for every listed model, e.g. R1-Distill-Llama-8B rises from NF 19.5 EM / 28.1 F1 to RepeatScore 23.1 EM / 31.7 F1.
- Table 16 reports RAMDocs accuracy (%) under directional all-gold matching: every normalized gold string must be inside the prediction and wrong-answer rejection is kept.
- In the controlled 500-question distractor comparison (Table 17), RelScore, QualityOnce, and RepeatScore all beat NF on answer-match (AM), e.g. generated-distractor AM: NF 41.6, RelScore 47.8, QualityOnce 51.4, RepeatScore 51.0.
- RepeatScore minus QualityOnce is near zero (Table 18: AM −0.4 [−2.2, +1.4] generated, −0.4 [−1.8, +1.0] other-question), so three quality draws add little over the first draw.
- Table 19 gives primary RelScore−NF and RepeatScore−NF effects in accuracy points with paired 95% bootstrap intervals and unadjusted exact paired probabilities across 15 model×benchmark blocks.
- Table 20 gives RelScore minus repeated quality scoring per block with help/hurt counts, intervals, and p-values; most differences are small and non-significant.
---
## Table 15: CONFLICTS and NQ Open EM/F1 by model
**Covers:** Table 15 — CONFLICTS and NQ Open, NF vs RelScore vs RepeatScore

| Benchmark | Model | n | NF EM | NF F1 | RelScore EM | RelScore F1 | RepeatScore EM | RepeatScore F1 |
|---|---|---|---|---|---|---|---|
| CONFLICTS | Mistral-7B | 237 | 47.3 | 59.7 | 45.1 | 57.4 | 46.0 | 57.6 |
| CONFLICTS | Llama-3.1-70B-AWQ | 237 | 62.0 | 67.8 | 67.9 | 73.6 | 66.2 | 71.6 |
| CONFLICTS | Qwen3-4B | 237 | 58.2 | 65.4 | 62.0 | 69.6 | 62.0 | 69.3 |
| CONFLICTS | Qwen3-8B | 237 | 59.9 | 66.8 | 63.3 | 70.0 | 61.6 | 68.2 |
| CONFLICTS | R1-Distill-Llama-8B | 237 | 37.1 | 44.8 | 41.8 | 49.8 | 44.3 | 51.8 |
| NQ Open | Mistral-7B | 497 | 17.5 | 28.4 | 18.3 | 29.5 | 20.1 | 30.6 |
| NQ Open | Llama-3.1-70B-AWQ | 497 | 31.8 | 40.5 | 33.2 | 42.1 | 33.8 | 42.5 |
| NQ Open | Qwen3-4B-Instruct-2507 | 500 | 22.4 | 31.3 | 24.4 | 33.9 | 24.6 | 34.5 |
| NQ Open | Qwen3-8B | 500 | 24.4 | 34.8 | 25.8 | 36.3 | 26.4 | 36.3 |
| NQ Open | R1-Distill-Llama-8B | 497 | 19.5 | 28.1 | 19.7 | 28.8 | 23.1 | 31.7 |

> "Table 15: Normalized exact match (EM) and token F1 (%) for CONFLICTS and NQ Open. Each model row uses its complete matched question set."

## Table 16: RAMDocs accuracy under directional all-gold matching
**Covers:** Table 16 — RAMDocs accuracy by model

| Model | NF | RelScore | RepeatScore |
|---|---|---|---|
| Mistral-7B | 17.4 | 19.8 | 18.2 |
| Llama-3.1-70B-AWQ | 19.6 | 20.8 | 20.6 |
| Qwen3-4B-Instruct-2507 | 16.6 | 18.2 | 18.0 |
| Qwen3-8B | 13.0 | 12.6 | 12.8 |
| R1-Distill-Llama-8B | 12.0 | 12.8 | 11.8 |

> "Table 16: RAMDocs accuracy (%) under directional all-gold matching, which requires every normalized gold string inside the prediction and keeps wrong-answer rejection."

## Table 17: Controlled distractor comparisons, same 500 questions
**Covers:** Table 17 — generated distractors vs other-question passages

| Recipe | Generated AM | Generated EM | Generated F1 | Other-question AM | Other-question EM | Other-question F1 |
|---|---|---|---|---|---|---|
| NF | 41.6 | 26.4 | 35.7 | 71.4 | 59.0 | 67.5 |
| RelScore | 47.8 | 29.4 | 38.8 | 78.2 | 65.4 | 73.5 |
| QualityOnce | 51.4 | 29.2 | 39.8 | 77.2 | 64.8 | 73.1 |
| RepeatScore | 51.0 | 30.8 | 40.4 | 76.8 | 65.2 | 73.1 |

> "Table 17: Answer metrics (%) for the controlled distractor comparisons on the same 500 questions, with generated distractors or passages of other questions."

## Table 18: Controlled recipe differences with paired 95% bootstrap intervals
**Covers:** Table 18 — assessment recipes minus NF; quality vs relevance; three draws vs one draw

Assessment recipes minus NF:

| Contrast | Metric | Generated | Other-question | Interaction |
|---|---|---|---|---|
| RelScore − NF | AM | +6.2 [+2.2, +10.4] | +6.8 [+4.0, +9.8] | −0.6 [−5.4, +4.2] |
| QualityOnce − NF | AM | +9.8 [+5.4, +14.0] | +5.8 [+2.6, +9.0] | +4.0 [−1.2, +9.0] |
| RepeatScore − NF | AM | +9.4 [+5.2, +13.6] | +5.4 [+2.2, +8.6] | +4.0 [−1.2, +9.2] |

Quality instruction minus relevance instruction, one judgment:

| Contrast | Metric | Generated | Other-question | Interaction |
|---|---|---|---|---|
| QualityOnce − RelScore | AM | +3.6 [+0.6, +6.6] | −1.0 [−3.0, +1.0] | +4.6 [+1.0, +8.2] |
| QualityOnce − RelScore | EM | −0.2 [−2.8, +2.6] | −0.6 [−2.4, +1.2] | +0.4 [−3.0, +3.6] |
| QualityOnce − RelScore | F1 | +1.0 [−1.4, +3.4] | −0.3 [−2.0, +1.4] | +1.3 [−1.8, +4.3] |

Three quality draws minus the first draw:

| Contrast | Metric | Generated | Other-question | Interaction |
|---|---|---|---|---|
| RepeatScore − QualityOnce | AM | −0.4 [−2.2, +1.4] | −0.4 [−1.8, +1.0] | 0.0 [−2.2, +2.2] |
| RepeatScore − QualityOnce | EM | +1.6 [+0.0, +3.2] | +0.4 [−0.8, +1.6] | +1.2 [−0.8, +3.2] |
| RepeatScore − QualityOnce | F1 | +0.6 [−0.8, +2.1] | 0.0 [−1.0, +0.9] | +0.6 [−1.1, +2.4] |

> "Table 18: Controlled recipe differences with paired 95% bootstrap intervals in points. Interaction is the generated-distractor contrast minus the other-question contrast."

## Table 19: Primary effects against NF in accuracy points
**Covers:** Table 19 — RelScore minus NF and RepeatScore minus NF, 15 blocks

CONFLICTS:

| Assessor and answerer | RelScore−NF Δ [95% interval] | p | RepeatScore−NF Δ [95% interval] | p |
|---|---|---|---|---|
| Mistral-7B | −2.1 [−7.2, +2.5] | .500 | −3.0 [−7.2, +1.3] | .265 |
| Llama-3.1-70B-AWQ | +6.8 [+3.0, +10.5] | < .001 | +5.5 [+1.3, +9.7] | .024 |
| Qwen3-4B | +5.5 [+0.8, +10.5] | .041 | +5.1 [+0.4, +9.7] | .050 |
| Qwen3-8B | +3.8 [−0.4, +8.4] | .136 | +1.3 [−3.8, +6.3] | .736 |
| R1-Distill-Llama-8B | +2.5 [−3.0, +8.0] | .451 | +5.1 [+0.0, +10.5] | .088 |

RAMDocs:

| Assessor and answerer | RelScore−NF Δ [95% interval] | p | RepeatScore−NF Δ [95% interval] | p |
|---|---|---|---|---|
| Mistral-7B | +2.4 [+0.2, +4.6] | .050 | +1.0 [−1.4, +3.4] | .522 |
| Llama-3.1-70B-AWQ | +1.2 [+0.0, +2.6] | .146 | +0.8 [−1.2, +2.8] | .557 |
| Qwen3-4B-Instruct-2507 | +1.6 [−0.2, +3.4] | .115 | +1.4 [−0.2, +3.0] | .143 |
| Qwen3-8B | −0.4 [−1.0, +0.0] | .500 | −0.2 [−1.0, +0.6] | 1.000 |
| R1-Distill-Llama-8B | +0.4 [−1.4, +2.4] | .839 | +0.2 [−1.6, +2.0] | 1.000 |

NQ Open:

| Assessor and answerer | RelScore−NF Δ [95% interval] | p | RepeatScore−NF Δ [95% interval] | p |
|---|---|---|---|---|
| Mistral-7B | +1.2 [−1.8, +4.2] | .504 | +3.0 [+0.0, +6.0] | .072 |
| Llama-3.1-70B-AWQ | +2.0 [−0.4, +4.4] | .154 | +2.2 [−0.4, +4.8] | .144 |
| Qwen3-4B-Instruct-2507 | +3.8 [+0.6, +6.8] | .025 | +4.6 [+1.6, +7.8] | .006 |
| Qwen3-8B | +2.0 [−1.0, +5.0] | .253 | +2.8 [−0.4, +6.0] | .120 |
| R1-Distill-Llama-8B | +4.4 [+1.4, +7.4] | .007 | +6.2 [+3.0, +9.5] | < .001 |

> "Table 19: Primary effects against NF in accuracy points, with paired bootstrap intervals and unadjusted exact paired probabilities."

## Table 20: Relevance scoring minus repeated quality scoring
**Covers:** Table 20 — RelScore minus RepeatScore, 15 blocks

CONFLICTS:

| Assessor and answerer | Δ | Help/hurt | 95% interval | p |
|---|---|---|---|---|
| Mistral-7B | +0.8 | 10/8 | [−2.5, +4.2] | .815 |
| Llama-3.1-70B-AWQ | +1.3 | 6/3 | [−1.3, +3.8] | .508 |
| Qwen3-4B | +0.4 | 6/5 | [−2.1, +3.0] | 1.000 |
| Qwen3-8B | +2.5 | 12/6 | [−0.8, +5.9] | .238 |
| R1-Distill-Llama-8B | −2.5 | 13/19 | [−7.2, +2.1] | .377 |

RAMDocs:

| Assessor and answerer | Δ | Help/hurt | 95% interval | p |
|---|---|---|---|---|
| Mistral-7B | +1.4 | 19/12 | [−0.8, +3.6] | .281 |
| Llama-3.1-70B-AWQ | +0.4 | 8/6 | [−1.0, +1.8] | .791 |
| Qwen3-4B-Instruct-2507 | +0.2 | 4/3 | [−0.8, +1.2] | 1.000 |
| Qwen3-8B | −0.2 | 1/2 | [−0.8, +0.4] | 1.000 |
| R1-Distill-Llama-8B | +0.2 | 12/11 | [−1.6, +2.2] | 1.000 |

NQ Open:

| Assessor and answerer | Δ | Help/hurt | 95% interval | p |
|---|---|---|---|---|
| Mistral-7B | −1.8 | 14/23 | [−4.2, +0.6] | .188 |
| Llama-3.1-70B-AWQ | −0.2 | 9/10 | [−2.0, +1.4] | 1.000 |
| Qwen3-4B-Instruct-2507 | −0.8 | 10/14 | [−2.8, +1.0] | .541 |
| Qwen3-8B | −0.8 | 18/22 | [−3.2, +1.6] | .636 |
| R1-Distill-Llama-8B | −1.8 | 26/35 | [−4.8, +1.2] | .306 |

> "Table 20: Relevance scoring minus repeated quality scoring in the fifteen primary blocks, in accuracy points with paired bootstrap intervals and exact paired probabilities."

## Statistical and reporting notes in chunk
**Covers:** Appendix E.5 pooled contrasts; computation notes; table roadmap

- "Differences are computed before rounding."
- "The percentile interval and the exact test rest on different reference distributions, so when few questions are discordant, an interval can exclude zero while the exact probability is at least .05."
- "Tables 19 and 20 report the fifteen primary blocks. All probabilities are unadjusted, and the pooled contrasts of Appendix E.5 summarize each benchmark across the five models."
- "Tables 21 and 22 cover the controls, budgets, and held-out benchmarks, and Table 23 covers the single-pass rankers."
- Pooled-contrast method (Table 24 description in chunk): "Table 24 pools each benchmark over the five models. The pooled contrast averages the paired accuracy differences of the five models with equal weight. Each of 10,000 bootstrap draws samples, with replacement, as many questions as the union of the five question sets holds, and each model averages its differences over the drawn questions that it answered, so a question shared by several models moves all of their differences together."
- Order-sensitivity note: "The fourth row sends the documents selected on NQ Open in their initial order, and the last row shuffles every RAMDocs pool before selection, with one order shared by the five models. Each judgment reads one document, so shuffling keeps the scores and changes only the documents NF sends, the tie order, and the context order."
- Shuffling result: "Relative to the released order, shuffling changes the accuracy of NF by −1.40 points [−2.64, −0.16] and the gain of relevance scoring by +0.20 [−0.76, +1.16]."
