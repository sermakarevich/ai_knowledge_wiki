> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Additional Judgments, Roles and Single-Pass Rankers
**In one sentence:** With three documents in context every reassessing recipe beats no-assessment (NF) but no recipe that spends extra calls reliably beats single-pass RelScore, repetition alone changes accuracy by at most 0.6 points, and no single-pass assessor wins on all benchmarks.
## Key points
- Table 2 (Mistral-7B, three documents in context): NF (1 call) scores 56.1% CONFLICTS / 16.4% RAMDocs, while one-judgment recipes score RelScore (N+1) 63.7% / 19.2%, RelOnce (N+1) 62.0% / 18.4%, and QualityOnce (N+1) 64.6% / 17.8%.
- Extra-spend recipes do not reliably beat RelScore: three-judgment RepeatRel (3N+1) 62.4% / 18.4% and RepeatScore (3N+1) 64.1% / 18.4%, role/answer recipes RoleScore (2N+2) 65.8% / 18.6% and RepeatAnswer (3) 56.1% / 16.4%.
- RoleScore is the most accurate on CONFLICTS with twice the assessment calls of RelScore, but trails RelScore on RAMDocs, and the paired interval of their difference includes zero on both benchmarks.
- One-factor controls: averaged over three runs, three sampled judgments change a single sampled judgment by at most 0.6 points with either instruction; three averaged judgments and one judgment select the same documents for at least two thirds of questions and differ in correctness on at most 14 of 237 CONFLICTS and 12 of 500 RAMDocs questions.
- Controlled distractors (Table 3, Mistral-7B, 500 TriviaQA questions): every assessed recipe improves on NF under both constructions — NF 41.6% generated / 71.4% other-question versus RelScore N 47.8% / 78.2%, QualityOnce N 51.4% / 77.2%, RepeatScore 3N 51.0% / 76.8% — and other-question passages raise evidence share from under half to about three quarters.
- Single-pass rankers (Table 4, five documents selected): no assessor wins everywhere — CONFLICTS NF 65.8% / RelScore 63.7% / MiniLM 68.4% / BGE 67.9% / RankGPT 66.2%; RAMDocs 18.2% / 20.6% / 18.4% / 20.4% / 17.0%; NQ Open 32.6% / 33.8% / 35.2% / 36.2% / 35.8%.
- Score-entropy pilot needs no answer labels: average per-question entropy H-bar is 1.39 on 458 CONFLICTS pools, 1.11 on 500 RAMDocs pools, and 1.42 on 497 NQ Open pools over relevance scores 0–5.
---
## Table 2: additional judgments and roles with three documents
**Covers:** Section 5.3, Table 2

Table 2 compares every recipe with three documents in the answer context, described as "the budget at which selection gains most."

| Recipe | Calls | CONFLICTS | RAMDocs |
|---|---|---|---|
| NF | 1 | 56.1 | 16.4 |
| RelScore | N+1 | 63.7 | 19.2 |
| RelOnce | N+1 | 62.0 | 18.4 |
| QualityOnce | N+1 | 64.6 | 17.8 |
| RepeatRel | 3N+1 | 62.4 | 18.4 |
| RepeatScore | 3N+1 | 64.1 | 18.4 |
| RoleScore | 2N+2 | 65.8 | 18.6 |
| RepeatAnswer | 3 | 56.1 | 16.4 |

Table caption in chunk: "Mistral-7B answer-match accuracy (%) with three documents in the answer context. RelScore and RoleScore judge greedily, and the other assessed recipes and RepeatAnswer sample at temperature 0.7. Calls include answer generation for N candidates, and bold marks the best recipe in each column."

Findings stated verbatim in substance:
- "every recipe that reassesses the documents improves on NF, whereas none that spends additional calls is reliably more accurate than RelScore."
- "On CONFLICTS, RoleScore is the most accurate with twice the assessment calls of RelScore, but on RAMDocs it trails RelScore, and the paired interval of their difference includes zero on both benchmarks."

## One-factor controls: repetition itself has little effect
**Covers:** Section 5.3, repetition controls

- "The one-factor controls show that repetition itself has little effect on accuracy."
- "Averaged over the three runs, three sampled judgments change the accuracy of a single sampled judgment by at most 0.6 points with either instruction, and RepeatAnswer, which spends its calls without changing the evidence, falls slightly below NF."
- Mechanism given: "One reason is that averaging three judgments mostly leaves the selected documents unchanged. In every run and at both budgets, three averaged judgments and one judgment of the same instruction select the same documents for at least two thirds of the questions and differ in correctness on at most 14 of the 237 CONFLICTS questions and 12 of the 500 RAMDocs questions."

## Order and budget notes
**Covers:** Section 5.3 order controls and budget notes

- "Shuffling the candidates of every pool lowers the accuracy of NF by 1.4 points averaged over the five models, and relevance scoring then improves on NF by 1.2 points with a 95% interval above zero."
- "Appendix C adds the RAMDocs budgets, and Appendix E.5 the five-model order controls."
- "With five documents, the assessed recipes again stay within about two points of each other, and the three-run averages show no gain from averaging or voting."
- "With Qwen3-8B on CONFLICTS, repeating either instruction, adding roles, or voting over answers likewise brings no reliable gain over the corresponding single pass at either budget."
- "Appendix C lists all three runs at both budgets and the Qwen3-8B recipes."

## 5.4 Controlled distractors (Table 3)
**Covers:** Section 5.4, Table 3

Table 3 tests "whether these conclusions depend on the kind of distractor. The questions and their evidence stay fixed, and only the injected distractors vary."

| Recipe | Assessment calls | Generated | Other-question |
|---|---|---|---|
| NF | 0 | 41.6 | 71.4 |
| RelScore | N | 47.8 | 78.2 |
| QualityOnce | N | 51.4 | 77.2 |
| RepeatScore | 3N | 51.0 | 76.8 |

Table caption: "Mistral-7B answer-match accuracy (%) on 500 TriviaQA questions whose pools add either generated distractors or passages of other questions. Bold marks the best recipe in each column."

- "Every assessed recipe improves on NF under both constructions, and Appendix E shows the same with exact match and token F1."
- "Passages of other questions are easy to set apart from the evidence, since every assessed recipe raises the share of evidence among the selected documents from under half to about three quarters, and one relevance judgment is at least as accurate as the sampled recipes in all three runs."
- "Generated passages that assert a plausible wrong answer are harder to set apart, but assessment still improves the answers."
- "In both constructions, averaging three quality judgments adds no reliable gain to a single one."

## 5.5 Single-pass rankers (Table 4)
**Covers:** Section 5.5, Table 4

"Table 4 checks whether the single pass must be an LLM judgment by comparing RelScore with other single-pass assessors, whose configurations Appendix C describes."

| Assessor | CONFLICTS | RAMDocs | NQ Open |
|---|---|---|---|
| NF | 65.8 | 18.2 | 32.6 |
| RelScore | 63.7 | 20.6 | 33.8 |
| MiniLM | 68.4 | 18.4 | 35.2 |
| BGE | 67.9 | 20.4 | 36.2 |
| RankGPT | 66.2 | 17.0 | 35.8 |

Table caption: "Mistral-7B answer-match accuracy (%) when single-pass assessors select the five documents for the same answer interface. MiniLM and BGE are cross-encoders, and RankGPT orders the whole pool in one call. Bold marks the best assessor in each column."

- "We observe that no assessor wins everywhere. MiniLM leads on CONFLICTS and BGE on NQ Open, where its gain over NF has a paired interval above zero, and RelScore leads on RAMDocs, whose released order already favors NF."
- "Which single pass works best thus depends on the benchmark, and a cross-encoder that needs no LLM call is a competitive choice."

## 6–6.1 Choosing a recipe without labels: score-entropy pilot
**Covers:** Sections 6–6.1, Figure 3, equations (3)–(4)

- "A single pass is a strong default, but the preceding comparisons all required answer labels, which a new retrieval setting rarely provides. We therefore ask whether the relevance scores alone can indicate which recipe deserves validation first."
- Pilot definition: "For a pilot question q, let pq(v) be the fraction of its candidates with relevance score v in {0, ..., 5}. We compute" equation (3) `pq(v) = (1/|Dq|) sum_i 1[ri = v]` and equation (4) `H(q) = -sum_{v=0}^{5} pq(v) log2 pq(v)`, "with 0 log2 0 = 0, and average H(q) over the pilot questions to obtain H-bar."
- Interpretation: "A low H-bar means that the assessor places most candidates on a few score levels, so its scores separate them only coarsely."
- Cost: "The pilot needs one scoring pass over a few pools and uses neither answer labels nor token probabilities."
- Figure 3: "Distribution of Mistral-7B relevance scores over all candidates of the 458 CONFLICTS, 500 RAMDocs, and 497 NQ Open pools. H-bar averages the entropy of each question's score histogram." Reported values: CONFLICTS H-bar = 1.39, RAMDocs H-bar = 1.11, NQ Open H-bar = 1.42; axes Relevance score 0–5 versus Documents (%) 0–60.
