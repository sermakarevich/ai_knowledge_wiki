> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Annotation Labeling Prompt (LLM-as-a-Judge on LoCoMo)
**In one sentence:** The chunk gives the Figure 5 LLM-as-a-Judge prompt that labels generated answers CORRECT/WRONG against a gold answer, plus Tables 9–13 and resource notes quantifying ablations, memory-access methods, BEAM pass rates, and construction/query cost.
## Key points
- The judge task supplies (1) a user-to-user question, (2) a concise gold answer, and (3) a generated answer, and asks for a CORRECT/WRONG label returned as JSON with key "label".
- Grading is explicitly generous: a long generated answer counts as CORRECT if it touches the same topic as the gold answer, e.g. gold "A shell necklace" for the Hawaii question.
- Time questions are graded generously too: relative references ("last Tuesday", "next month") or format variants ("May 7th" vs "7 May") count as CORRECT when they refer to the same date or period.
- The judge must first give a one-sentence reasoning explanation, then finish with CORRECT or WRONG, and must not include both words or it breaks the evaluation script.
- Paired ablation on all 1,540 LoCoMo questions (Table 9) shows removing Source costs −8.64 pp (28 W→R vs 161 R→W, 95% CI [−11.67, −6.11]) and removing Topic costs −2.92 pp, while removing Core, Recent, Timeline, or Graph is near zero.
- On the LoCoMo analysis subset with a shared GPT-5.6 Luna Reader (Table 10), SOMEM reaches 94.00% overall (SH 98.18, MH 77.78, OD 83.33, TR 100.00), ahead of Full Context 89.00%, E-mem† 81.00%, LightMem† 75.00%, BM25 64.00%, and Dense 52.00%.
- On BEAM-100K (Table 12) SOMEM has the highest overall pass rate at 61.50% with the highest or tied-highest rates on TR (77.50%), IF (80.00%), PF (95.00%), and SUM (60.00%); on BEAM-1M (Table 13) it reaches 69.29% pass / 63.24 nugget under GPT-4o-mini judge and 84.14% / 73.86 under GPT-6 Sol judge.
- Resource notes: full-LoCoMo SOMEM reaches 88.96% LJ accuracy at $229.73 total ($118.85 one-time construction, ~$0.07 per-question querying, 66.3% cached input tokens, $96.33 if cached input is charged at 10%), with 5.2–7.4 model calls and about 20 seconds per question in separate Reader runs.
---
## Figure 5: LLM-as-a-Judge labeling prompt
**Covers:** Chunk lines 3–27 (Figure 5 prompt text)

The prompt header and inputs, verbatim in substance:

> "Your task is to label an answer to a question as 'CORRECT' or 'WRONG'. You will be given the following data: (1) a question (posed by one user to another user), (2) a 'gold' (ground truth) answer, (3) a generated answer which you will score as CORRECT/WRONG."

> "The point of the question is to ask about something one user should know about the other user based on their prior conversations."

Generosity rules, verbatim in substance:

> "The generated answer might be much longer, but you should be generous with your grading - as long as it touches on the same topic as the gold answer, it should be counted as CORRECT."

Example given: Question "Do you remember what I got the last time I went to Hawaii?" with Gold answer "A shell necklace".

> "For time related questions, the gold answer will be a specific date, month, year, etc. ... as long as it refers to the same date or time period as the gold answer, it should be counted as CORRECT. Even if the format differs (e.g., 'May 7th' vs '7 May'), consider it CORRECT if it's the same date."

Real-question placeholders: `Question: {question}`, `Gold answer: {gold_answer}`, `Generated answer: {generated_answer}`.

Output rule, verbatim in substance:

> "First, provide a short (one sentence) explanation of your reasoning, then finish with CORRECT or WRONG. Do NOT include both CORRECT and WRONG in your response, or it will break the evaluation script. Just return the label CORRECT or WRONG in a json format with the key as 'label'."

Caption: "Figure 5: Prompt used for LLM-as-a-Judge evaluation on LoCoMo. The placeholders are filled with the question, the gold answer, and the generated answer of each evaluated item."

## Table 9: Paired ablation accuracy changes (1,540 LoCoMo questions)
**Covers:** Chunk lines 29–45 (Table 9)

Caption: "Table 9: Paired accuracy changes relative to Full on all 1,540 LoCoMo questions. Positive differences favor the ablated condition."

| Condition | ∆ (pp) | W→R | R→W | 95% CI (pp) |
|---|---|---|---|---|
| w/o Topic | −2.92 | 65 | 110 | [−4.96, −0.88] |
| w/o Core | +0.00 | 52 | 52 | [−1.16, +1.09] |
| w/o Source | −8.64 | 28 | 161 | [−11.67, −6.11] |
| w/o Recent | −1.30 | 44 | 64 | [−2.98, +0.30] |
| w/o Timeline | −0.97 | 48 | 63 | [−2.54, +0.52] |
| w/o Graph | −0.91 | 50 | 64 | [−2.65, +0.85] |

Notes from chunk: "W→R and R→W count wrong-to-right and right-to-wrong changes. Intervals use 10,000 paired percentile bootstrap samples (seed 20261031), resampling the ten conversations. They describe sampling uncertainty for the saved runs, not repeated-run variability; no multiple-comparison correction is applied."

## Tables 10–11: Memory-access comparison and paired outcomes
**Covers:** Chunk lines 29–43, 50–56, 62–73 (Tables 10–11 and surrounding text)

Caption: "Table 10: Comparison of memory access methods on LoCoMo with a shared GPT-5.6 Luna Reader. We report LJ accuracy (%) on the analysis subset. † denotes our local adaptation, and the best results are highlighted in bold."

| Method | SH | MH | OD | TR | Overall |
|---|---|---|---|---|---|
| Full Context | 90.91 | 83.33 | 83.33 | 90.48 | 89.00 |
| BM25 | 76.36 | 50.00 | 16.67 | 57.14 | 64.00 |
| Dense | 54.55 | 33.33 | 50.00 | 61.90 | 52.00 |
| E-mem† | 85.45 | 72.22 | 50.00 | 85.71 | 81.00 |
| LightMem† | 80.00 | 61.11 | 50.00 | 80.95 | 75.00 |
| S O M EM | 98.18 | 77.78 | 83.33 | 100.00 | 94.00 |

Caption: "Table 11: Question-level paired comparison on the LoCoMo analysis subset between S O M EM and each access method (top) or masking condition (bottom). We report the number of questions in each outcome and the comparator-minus-S O M EM accuracy difference in percentage points with its 95% bootstrap confidence interval."

| Comparator | Both correct | Only comparator | Only S O M EM | Both wrong | Difference | 95% CI |
|---|---|---|---|---|---|---|
| Full Context | 88 | 1 | 6 | 5 | −5 | [−10, 0] |
| BM25 | 64 | 0 | 30 | 6 | −30 | [−40, −20] |
| Dense | 52 | 0 | 42 | 6 | −42 | [−54, −32] |
| E-mem (adapted) | 81 | 0 | 13 | 6 | −13 | [−19, −8] |
| LightMem (adapted) | 74 | 1 | 20 | 5 | −19 | [−31, −9] |
| w/o Core | 92 | 1 | 2 | 5 | −1 | [−4, 2] |
| w/o Source | 80 | 2 | 14 | 4 | −12 | [−18, −5] |

Interpretive text in chunk: "Source evidence once; E-mem reconstructs routed episodic evidence; and LightMem retrieves extracted facts. The masking conditions restrict access to the same frozen S O M EM memory. Table 10 compares answer accuracy, and Table 11 reports paired outcomes on identical questions. The paired results show that organized, iterative access recovers answers missed by one-shot lexical and dense retrieval. Removing Source also loses answers that organized summaries alone do not recover, supporting the use of original records alongside Topic documents."

## Tables 12–13: BEAM pass rates and longer histories
**Covers:** Chunk lines 46–59, 75–96 (Section C.3, Tables 12–13)

Intro text: "Pass rates by capability. Table 12 complements the nugget scores in Table 3 with per-capability pass rates for all methods; S O M EM has the highest overall pass rate and the highest or tied-highest pass rate on temporal reasoning, instruction following, preference following, and summarization."

Table 12 caption: "Table 12: Pass rate (%) on BEAM-100K across memory capabilities."

| Method | IE | MR | TR | KU | CR | EO | IF | PF | SUM | ABS | Overall |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Full Context | 87.50 | 52.50 | 62.50 | 50.00 | 20.00 | 37.50 | 65.00 | 92.50 | 52.50 | 32.50 | 55.25 |
| A-Mem | 85.00 | 62.50 | 65.00 | 52.50 | 12.50 | 42.50 | 72.50 | 95.00 | 40.00 | 30.00 | 55.75 |
| Mem0 | 72.50 | 55.00 | 47.50 | 62.50 | 22.50 | 50.00 | 75.00 | 95.00 | 27.50 | 25.00 | 53.25 |
| MemoryOS | 65.00 | 65.00 | 50.00 | 42.50 | 17.50 | 30.00 | 72.50 | 90.00 | 32.50 | 42.50 | 50.75 |
| Nemori | 67.50 | 57.50 | 37.50 | 47.50 | 15.00 | 45.00 | 80.00 | 92.50 | 45.00 | 27.50 | 51.50 |
| LightMem | 65.00 | 57.50 | 47.50 | 45.00 | 27.50 | 25.00 | 72.50 | 85.00 | 15.00 | 30.00 | 47.00 |
| E-mem | 60.00 | 50.00 | 42.50 | 32.50 | 67.50 | 52.50 | 62.50 | 90.00 | 15.00 | 17.50 | 49.00 |
| S O M EM | 80.00 | 57.50 | 77.50 | 52.50 | 40.00 | 47.50 | 80.00 | 95.00 | 60.00 | 25.00 | 61.50 |

Table 13 caption: "Table 13: Results of S O M EM on BEAM-1M with GPT-6.1 Sol as the Reader under two judge models. We report pass rate and mean nugget score (%)."

| Judge | Pass | Nugget |
|---|---|---|
| GPT-4o-mini | 69.29 | 63.24 |
| GPT-6 Sol | 84.14 | 73.86 |

Longer-history note, verbatim in substance: "On BEAM-1M, whose histories are roughly ten times longer than BEAM-100K, S O M EM with GPT-6.1 Sol reaches a 69.29% pass rate under the GPT-4o-mini judge and 84.14% under the GPT-6 Sol judge (Table 13). This experiment supplements the main benchmark with longer histories. Its Reader configuration differs from the primary BEAM-100K comparison, so it documents performance at this scale rather than isolating the effect of history length."

## Resource notes: construction and query cost
**Covers:** Chunk lines 87–120 (Sections D, D.1, D.2)

Section headers in chunk: "D Scaling and Resource Usage", "D.1 Reader Scaling Details", "D.2 Construction and Query Resources".

Resource text, verbatim in substance: "The following resource measurements supplement the Reader-only scaling analysis. Construction is counted once, whereas query resources accumulate over answered questions."

Cost claims: "On the full LoCoMo benchmark, S O M EM reaches 88.96% LJ accuracy at a total reference cost of $229.73, compared with $6.75 for Mem0 (80.32%), $6.46 for LightMem (77.99%), and $35.19 for A-Mem (60.06%) (Figure 6). Of this cost, $118.85 is one-time construction, and querying costs about $0.07 per question."

Token/caching claims: "Input context dominates the usage, and 66.3% of input tokens are cache hits across the recorded calls; charging cached input at 10% of the input price lowers the total to $96.33."

Reuse and per-question claims: "The cross-model reuse experiment in Section 3.4 shows how a construction cost can be shared across subsequent queries and Readers. In separate Reader runs, querying averages 5.2–7.4 model calls and about 20 seconds per question (Table 16)."

Scaling-details note: "Tables 14 and 15 give the numerical values plotted in Figure 3, on the same 100 LoCoMo and 200 BEAM-100K questions. Input and output are summed over the Reader calls contributing to each adopted answer and then averaged over questions. Input includes cached, cache-creation, and repeated context; reported reasoning tokens are included in output once. Construction, judging, abandoned attempts, and separate auxiliary session requests are excluded. These are token-usage measurements, not monetary charges or the length of the final prompt." Within each sweep, "memory and questions are reused" and "Effort labels denote the requested reasoning settings."
