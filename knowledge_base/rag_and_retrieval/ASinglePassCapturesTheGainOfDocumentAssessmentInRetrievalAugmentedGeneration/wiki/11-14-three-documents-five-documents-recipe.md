[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Three vs Five Documents, Recipe Choice, and Follow-up Analyses
**In one sentence:** At both three- and five-document budgets a single relevance-scoring pass stays within about one point of the best repeated-scoring recipe, so the pilot-entropy rule recommends RepeatScore only when mean entropy is below 1.1 bits with known ambiguity and RelScore otherwise, with ordering, held-out, and paired-effect checks supporting the same conclusion.
## Key points
- On CONFLICTS with Mistral-7B (Table 9), greedy RelScore reaches 63.7% at k=3 and 63.7% at k=5, while RoleScore reaches 65.8% at k=3 and RepeatAnswer reaches 65.5% (65.0–66.7) at k=5 versus NF at 56.1% and 65.8%.
- On RAMDocs with Mistral-7B (Table 9), greedy RelScore reaches 19.2% at k=3 and 20.6% at k=5 versus NF at 16.4% and 18.2%, with sampled recipes (e.g. RelOnce 20.5% [19.2–21.2] at k=5) staying close.
- On Qwen3-8B CONFLICTS (Table 11), RelScore (N+1 calls) reaches 72.2% at k=3 and 73.8% at k=5, versus RepeatRel (3N+1 calls) at 71.7% and 74.3% and NF at 58.6% and 70.0%; bold marks the best recipe in each column.
- The candidate-construction recommendation is equation (6): `RepeatScore, H̄ < 1.1 and A, / m̂ = / RelScore, otherwise`; with labels available, include NF and choose the recipe with the fewest assessment calls whose AM is within one point of the best.
- Sending selected documents in score order versus initial order (Table 12) changes accuracy by only ~0–3 points (e.g. NQ Open selected by RelScore: NF 32.6, score order 36.2, initial order 33.8; RAMDocs: 18.2, 20.0, 20.6).
- On held-out MuSiQue/AmbigQA with Mistral-7B (Table 14), all three assessed recipes improve over NF under every metric (e.g. MuSiQue AM: NF 11.6, RelScore 24.0, RepeatScore 25.6, QualityOnce 24.4) and stay within two points of one another.
- Changing the CONFLICTS assessor from Mistral-7B to Llama-3.1-70B shifts mean entropy from 1.39 to 1.28 bits and increases the share of score-5 judgments, so a new assessor or candidate pool calls for a new pilot.
---
## Three- vs five-document results (Tables 9–11)
**Covers:** Section 14 / Tables 9, 10, 11

Table 9: "Mistral-7B answer-match accuracy (%) on CONFLICTS and RAMDocs at both document budgets, with each sampled recipe run three times."

| Recipe | Three docs CONFLICTS | Three docs RAMDocs | Five docs CONFLICTS | Five docs RAMDocs |
|---|---|---|---|---|
| Greedy recipes, one run |||||
| NF | 56.1 | 16.4 | 65.8 | 18.2 |
| RelScore | 63.7 | 19.2 | 63.7 | 20.6 |
| RoleScore | 65.8 | 18.6 | 64.1 | 20.4 |
| Sampled recipes, mean of three runs with lowest and highest run |||||
| RelOnce | 63.6 (62.0–64.6) | 18.9 (18.4–19.2) | 64.4 (63.7–65.0) | 20.5 (19.2–21.2) |
| QualityOnce | 63.7 (62.9–64.6) | 18.7 (17.8–19.6) | 64.0 (63.7–64.1) | 19.9 (19.6–20.0) |
| RepeatRel | 63.4 (62.4–64.1) | 18.9 (18.4–19.2) | 64.3 (63.7–64.6) | 19.8 (18.8–20.4) |
| RepeatScore | 64.3 (63.7–65.0) | 18.2 (18.0–18.4) | 63.9 (62.9–64.6) | 18.9 (18.6–19.2) |
| RepeatAnswer | 55.7 (55.3–56.1) | 16.1 (15.4–16.4) | 65.5 (65.0–66.7) | 17.5 (16.8–18.6) |

Table 10: "Mistral-7B answer-match accuracy (%) with five documents on NQ Open and the controlled pools." Sampled recipes show the mean of three runs with the lowest and highest run.

| Recipe | NQ Open | Generated | Other-question |
|---|---|---|---|
| NF | 32.6 | 41.6 | 71.4 |
| RelScore | 33.8 | 47.8 | 78.2 |
| QualityOnce | 37.0 (35.8–38.0) | 51.5 (50.4–52.6) | 77.7 (77.2–78.2) |
| RepeatScore | 35.9 (35.6–36.0) | 51.3 (50.6–52.4) | 77.3 (76.8–78.0) |

Table 11: "Qwen3-8B answer-match accuracy (%) on CONFLICTS with three or five documents in the answer context. Calls include answer generation for N candidates, and bold marks the best recipe in each column."

| Recipe | Calls | k=3 | k=5 |
|---|---|---|---|
| NF | 1 | 58.6 | 70.0 |
| One judgment for each document ||||
| RelScore | N+1 | 72.2 | 73.8 |
| RelOnce | N+1 | 71.3 | 74.3 |
| QualityOnce | N+1 | 70.9 | 71.3 |
| Three judgments for each document ||||
| RepeatRel | 3N+1 | 71.7 | 74.3 |
| RepeatScore | 3N+1 | 70.5 | 70.9 |
| Additional roles or answers ||||
| RoleScore | 2N+2 | 70.9 | 71.7 |
| RepeatAnswer | 3 | 58.2 | 70.0 |

## Recommendation recipe (equation 6)
**Covers:** candidate-construction recommendation text

Verbatim recommendation:

> "The initial recommendation is
> ```
> (
>   RepeatScore, H̄ < 1.1 and A,
> m̂ =                                      (6)
>   RelScore,      otherwise.
> ```
> Low entropy without known ambiguity keeps relevance scoring, as does entropy at or above the threshold. If labels are available, the final comparison includes NF and chooses the recipe with the fewest assessment calls whose AM is within one point of the best."

## Document ordering (Table 12)
**Covers:** Table 12 ordering comparison

"Table 12: Mistral-7B answer-match accuracy (%) when the selected documents are sent in their initial order or in score order."

| Recipe | Setting | n | NF | Score order | Initial order |
|---|---|---|---|---|---|
| Selected by RelScore ||||||
| NF/RelScore | CONFLICTS, k=3 | 237 | 56.1 | 65.0 | 63.7 |
| NF/RelScore | CONFLICTS, k=5 | 237 | 65.8 | 65.4 | 63.7 |
| NF/RelScore | NQ Open | 497 | 32.6 | 36.2 | 33.8 |
| NF/RelScore | RAMDocs | 500 | 18.2 | 20.0 | 20.6 |
| NF/RelScore | RAMDocs, N > 5 | 238 | 9.2 | 13.0 | 13.0 |
| RepeatScore | (NQ Open) | 497 | 32.6 | 36.4 | 35.6 |
| QualityOnce | (NQ Open) | 497 | 32.6 | 36.4 | 38.0 |

Verbatim ordering note:

> "string to occur inside the prediction and keeps wrong-answer rejection. The point-estimate ordering between RelScore and RepeatScore is unchanged for all five models, and their paired 95% intervals all include zero."

## Pilot sampling and held-out benchmarks (Tables 13–14)
**Covers:** pilot-sampling paragraph; Tables 13–14; RAMDocs answer-instruction variant; assessor dependence

Pilot sampling verbatim facts:

> "MuSiQue and AmbigQA each use the first 50 of their 500 questions as the unlabeled pilot, and these questions remain in the answer evaluation. MuSiQue keeps its data-file order. AmbigQA keeps questions with at least two distinct annotated answer strings, sorts them by that count, shuffles up to the first 1,000 eligible questions, and retains 500."

> "The pilot entropies are 1.0763 bits for MuSiQue and 1.0263 bits for AmbigQA. Both recommend repeated quality scoring, since partial evidence chains and related answer entities provide the ambiguity indicator of the two constructions. Over all 500 evaluated pools, the mean entropy is 1.0008 bits for MuSiQue and 1.0946 bits for AmbigQA, so the full question sets lead to the same recommendation. The fixed padding of AmbigQA always receives a relevance score of zero, and without it the AmbigQA pilot entropy is 1.0273 bits."

Table 13: "Selection-only score combinations on 500 RAMDocs questions at budget five. Precision and recall are percentages, and misinformation and noise are mean counts of selected documents."

| Rule | Formula | Precision | Recall | Misinfo. | Noise |
|---|---|---|---|---|---|
| Neutral-centered conflict | 0.5r + 0.3u + 0.2(2.5 + a) | 73.4 | 90.1 | 0.48 | 0.65 |
| Mean-centered conflict | 0.5r + 0.3u + 0.2ca | 73.4 | 90.1 | 0.48 | 0.65 |
| Relevance | r | 72.7 | 89.5 | 0.54 | 0.62 |
| Relevance and consistency | 0.6r + 0.4u | 73.1 | 89.8 | 0.50 | 0.64 |
| Equal anchored weights | (r + u + ca)/3 | 73.6 | 90.2 | 0.47 | 0.65 |

Table 14: "Answer metrics (%) with Mistral-7B on the 500 questions of each held-out benchmark."

| Recipe | MuSiQue AM | MuSiQue EM | MuSiQue F1 | AmbigQA AM | AmbigQA EM | AmbigQA F1 |
|---|---|---|---|---|---|---|
| NF | 11.6 | 3.8 | 10.9 | 45.4 | 25.8 | 39.7 |
| RelScore | 24.0 | 12.2 | 22.3 | 52.8 | 32.6 | 47.6 |
| RepeatScore | 25.6 | 11.2 | 22.8 | 52.2 | 31.6 | 46.0 |
| QualityOnce | 24.4 | 11.6 | 21.8 | 53.0 | 32.2 | 47.2 |

Verbatim held-out notes:

> "metric and stay within two points of one another. A padding-skip rule, which sends the first five non-padding candidates in their initial order and fills any remaining slots with padding, reaches 47.4 AM, 28.0 EM, and 41.9 F1, below both RelScore and RepeatScore. AmbigQA scores the best match among its listed answer alternatives."

> "Most RAMDocs questions have more than one gold answer, whereas the shared answer instruction asks for a short answer. We therefore also generate the Mistral-7B answers with an instruction that asks for every answer the documents support, separated by semicolons. Accuracy rises to 19.6 for NF, 23.0 for RelScore, 21.2 when the selected documents keep their initial order, and 21.2 for RepeatScore, so relevance scoring remains the most accurate recipe."

Assessor dependence verbatim:

> "Changing the CONFLICTS assessor from Mistral-7B to Llama-3.1-70B shifts its mean entropy from 1.39 to 1.28 bits and increases the share of score-5 judgments. A new assessor or candidate pool therefore calls for a new pilot, whereas a new answer generator can leave the scores unchanged while altering the accuracy comparison."

## Paired effects and uncertainty (Appendix E)
**Covers:** Appendix E.1–E.4 notes in chunk

- E.1 Conventional answer metrics: "Table 15 evaluates the primary CONFLICTS and NQ Open answers with EM and token F1. EM requires nonempty normalized equality with a gold alias. Token F1 is the harmonic mean of multiset token precision and recall, taking the maximum over gold aliases and then averaging across questions. Both metrics use the same normalization and final-answer extraction as AM, and both preserve the sign of every AM difference from NF in Table 1."
- E.2 RAMDocs matching and answer instruction: "Table 16 applies directional all-gold matching on RAMDocs, which requires every normalized gold" string to occur inside the prediction (see ordering note above for the paired-interval result).
- E.3 Controlled distractor metrics: "Table 17 reports all four controlled recipes under both distractor constructions, and Table 18 gives their paired effects. Every assessed recipe improves over NF under every metric in both conditions. With other-question passages, the supplied evidence passages make up 46% of the selected documents under NF and between 74% and 78% under every assessed recipe and run. With one judgment, the quality instruction exceeds the relevance instruction under AM only with generated distractors, and exact match and token F1 show no such difference. Interactions subtract the other-question contrast from its generated-distractor counterpart, and the resamples share question indices across all eight cells."
- E.4 Paired comparisons: "For a paired correctness comparison, let di ∈ {−1, 0, 1} be the difference between two recipes on question i. We report 100d̄ and a 95% percentile interval from 10,000 paired resamples of questions. Exact two-sided probabilities use the binomial test on helped versus hurt questions, which is the exact McNemar test without continuity correction. Tests with no discordant outcomes have p = 1."
