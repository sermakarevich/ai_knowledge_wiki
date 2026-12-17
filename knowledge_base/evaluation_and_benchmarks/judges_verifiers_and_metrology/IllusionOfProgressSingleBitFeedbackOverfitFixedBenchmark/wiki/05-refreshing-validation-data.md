> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 6 Refreshing validation data
**In one sentence:** Drawing a new validation batch each round shrinks the selection-batch-to-test gap, but gains on an independent real test are usually small or include zero, and cycling through a finite pool can move overfitting from one batch to the pool as a whole.

## Key points
- For a task with a reliable sampler from the target distribution, a model selected using all batches up to round *k* and scored before any further choice on the next independent batch has expected accuracy on that batch equal to its target-population accuracy, so the next batch can serve as a test set drawn on demand even after an adaptive search.
- In the structured Transformer task after 64 rounds, selecting on a new simulator batch each round gave 76.01% test accuracy versus 76.21% for a separate fixed validation set *V*, while selecting on the frozen benchmark *B* raised accuracy on *B* to 81.64% with 75.98% test accuracy and selecting on the train set *T* lowered test accuracy by 4.28 percentage points (pp) relative to *V*.
- Rotating through four batches in a 128-example pool does not prevent overfitting to the finite pool: when rotation returned to the first batch in round five its first-batch gap rose from −0.07 to 2.28 points, and at round 64 resampling from the pool added 1.62 points to the whole-pool gap (paired 95% interval 0.66 to 2.57) while changing test accuracy by −0.30 points (−1.35 to 0.75).
- On five text tasks and two tabular datasets, fresh generated batches lowered the synthetic gap by 7.11 to 10.26 points on the text tasks and by 3.40 to 4.90 points on the tabular tasks, mostly because the first batch is used only once.
- Real test accuracy with synthetic feedback rose by 0.76 points on BANKING77, 1.49 on AG News, and 1.15 on TweetEval Emotion (intervals above zero), while on the other four tasks the intervals included zero.
- When Qwen3.8-27B wrote code with a synthetic-batch score, fresh batches reduced the synthetic gap by 2.17 to 4.24 points on all five text tasks after 16 rounds, but the confidence interval for the change in real test accuracy included zero for all five tasks.
- With restricted SMOTE-style interpolation, test accuracy changed relative to the whole real pool by −0.16 points on WDBC (−0.55 to 0.23) and −0.67 on Wine (−1.66 to 0.32), at the same total number of scored examples.
- Increasing the BANKING77 generator panel from one to eight models raised distinct three-word sequences from 60.24% to 72.77% and lowered mean BGE-M3 cosine similarity within an intent from 0.806 to 0.730, while real test accuracy rose by 1.04 points (−0.18 to 2.26); blinded raters agreed on 104/120 messages (86.7%).

---
## Introduction: varying the validation data

Section 5 kept the validation examples fixed and changed which improvements could trigger an update. Here the validation data used for selection varies: whether a separate fixed validation set is needed when labeled examples are easy to generate, and how rotation over a finite pool compares with generating new examples. Independent test accuracy measures how well the resulting choices transfer to new data.

Even with fresh batches, the chosen model can look better on the batch that selected it. A new batch each round limits how much the search can gain by selecting models on the same examples repeatedly. For a task with a reliable sampler from the target distribution, consider a model selected using all batches up to round *k*. If the next batch is drawn independently and we score that model before making any further choice, its expected accuracy on the batch equals its target-population accuracy. The next batch can therefore serve as a test set drawn on demand, even after an adaptive search.

## 6.1 Can fresh batches replace a fixed validation set?

In the structured Transformer task, four searches train on the same train set and compare candidates on 64 examples per round. The reference search selects on a separate fixed validation set *V*. The other searches select on the train set *T*, the frozen benchmark *B*, or a new simulator batch each round. The same simulator draws the independent test set *A*. All four searches are evaluated on *B* and *A* after 64 rounds.

| Source used for selection | Examples used | On *B* (%) | Test (%) | Test change (pp) |
|---|---|---|---|---|
| Separate fixed validation set *V* | 64 | 76.37 | 76.21 | Reference |
| New simulator batch each round | 4,096 | 76.73 | 76.01 | −0.20 [−1.06, 0.66] |
| Frozen benchmark *B* | 64 | 81.64 | 75.98 | −0.23 [−1.08, 0.62] |
| Train set *T* | 64 | 71.81 | 71.93 | −4.28 [−5.40, −3.16] |

Table 6: Structured Transformer task after 64 rounds over 48 paired runs. The reference selects on a fixed *V* separate from *T*, *B*, and *A*. Each other row uses the named source. **Examples used** counts distinct labeled draws that enter selection. All labels come from the simulator. **On *B*** and **Test** give accuracy on the shared benchmark and separate test set. **Test change** subtracts reference test accuracy in percentage points (pp), with paired 95% *t*-intervals in brackets.

With new batches, test accuracy is 76.01%, close to the 76.21% of the reference. Using *B* for selection raises its own score by 5.27 points (paired 95% interval from 4.09 to 6.46), with little change on *A*. Selecting on the train set *T* lowers test accuracy by 4.28 points relative to selection on *V*. Appendix B.1 gives the sampling and cost details.

The interval describes the uncertainty of this difference, but it does not show that the two schedules are equivalent. Showing practical equivalence would require a margin, set in advance, for an acceptable change in test accuracy.

## 6.2 Does rotation prevent overfitting to a finite pool?

The Transformer gets a pool of four disjoint batches, each with 32 examples. One search always uses the first batch. Another visits each batch in order and returns to the first in round five. A third draws 32 examples without replacement within each round, so examples can reappear in later rounds. A comparison outside the pool draws a new simulator batch each round. All methods score the same number of examples per round. Unlike the finite schedules, the new-batch search keeps getting unseen examples after the pool has been used up.

| Validation schedule | Examples used | First batch (%) | Whole pool (%) | Test (%) | Pool–test gap (pp) |
|---|---|---|---|---|---|
| Fixed first batch | 32 | 80.53 | 74.24 | 72.43 | 1.80 |
| Rotate through batches | 128 | 74.93 | 74.40 | 71.88 | 2.52 |
| Resample from the pool | 128 | 75.85 | 75.55 | 72.13 | 3.42 |
| New simulator batches | 2,048 | 70.77 | 71.09 | 71.27 | −0.18 |

Table 7: Structured Transformer task with a 128-example pool after 64 rounds over 48 paired runs. Fixed reuses its first batch, rotation cycles through four batches, and resampling draws a subset of the pool each round. The simulator draws outside the pool. **Examples used** counts distinct labeled draws used for selection. The accuracy columns score all selected models on the first batch, the whole pool, and the independent test set, respectively. **Pool–test gap** subtracts test accuracy from whole-pool accuracy in percentage points (pp).

When rotation comes back to the first batch for the first time, its first-batch gap rises from −0.07 to 2.28 points (Figure 6). At round 64, both rotation and resampling have a smaller gap on that batch than fixed reuse. In this 128-example pool, resampling adds 1.62 points to the whole-pool gap (paired 95% interval from 0.66 to 2.57) and changes test accuracy by −0.30 points (−1.35 to 0.75). At the other pool sizes the observed whole-pool gap changes are smaller, with intervals that include zero (Appendix B.2). A smaller gap on the first batch can therefore come with a larger gap on the pool as a whole.

![Figure 6 left: First batch vs. independent test](images/source-p13-1.png)
![Figure 6 right: Whole pool vs. independent test](images/source-p13-2.png)

Figure 6: Accuracy gaps over the same runs as Table 7. The left panel subtracts independent test accuracy from accuracy on the first batch. The right panel subtracts it from accuracy on the whole validation pool. Markers show measured checkpoints. The vertical dotted line marks round five, when rotation first comes back to the first batch.

## 6.3 Does refreshing generated batches reduce overfitting?

Four ways to provide validation feedback are compared. For each of two sources, real or generated, the search either reuses the first batch or gets a new batch of the same size each round. For a given source, the fixed and fresh searches start from the same batch. Within each run, all four searches share the train set, starting model, and proposal budget. The search proposes random changes to the current classifier and keeps a candidate if it scores higher on that round's batch.

The comparison runs on five text tasks and two tabular datasets. For text, Qwen2.5-3B-Instruct writes examples from label definitions and sampled contexts. TF–IDF and logistic regression classifiers are fit on 144 real examples and run for 32 rounds with batches of 12. For the tabular datasets, decision trees are fit and examples are generated by same-class interpolation, as in SMOTE [21]. As stated in the chunk: "We run 16 rounds with batches of eight examples on WDBC and four on Wine." After selection, each model is scored on the first real and first synthetic validation batches and on separate real and synthetic test sets. Appendix B.3 gives dataset details and test accuracies for all four searches.

| Task | Runs | Synthetic gap change (pp) | Real gap change (pp) | Real test change (synthetic feedback, pp) |
|---|---|---|---|---|
| BANKING77 | 32 | −8.85 [−11.62, −6.09] | −5.47 [−8.05, −2.89] | +0.76 [0.09, 1.43] |
| AG News | 32 | −7.11 [−10.42, −3.80] | −9.35 [−12.49, −6.21] | +1.49 [0.50, 2.48] |
| SST-2 | 48 | −8.85 [−11.87, −5.84] | −12.29 [−15.45, −9.13] | +0.32 [−0.18, 0.82] |
| CLINC150 Travel | 48 | −7.80 [−10.28, −5.33] | −0.94 [−1.88, 0.01] | +0.31 [−0.09, 0.72] |
| TweetEval Emotion | 48 | −10.26 [−13.49, −7.03] | −14.12 [−17.19, −11.04] | +1.15 [0.11, 2.20] |
| WDBC | 128 | −3.40 [−4.54, −2.26] | −4.55 [−5.83, −3.27] | +0.05 [−0.26, 0.35] |
| Wine | 128 | −4.90 [−6.66, −3.15] | −9.18 [−11.88, −6.48] | 0.00 [−0.97, 0.97] |

Table 8: Fresh minus fixed results for each source of validation data. Each gap is first-batch accuracy minus accuracy on a separate test set from the same source. The synthetic and real gap changes compare the two searches that select on generated and on real examples, respectively. Negative values mean a smaller gap with fresh batches. The last column compares the two synthetic searches on the independent real test set. Each pair uses the same first batch and test set. WDBC stands for Wisconsin Diagnostic Breast Cancer. Values are in percentage points (pp) with pointwise paired 95% *t*-intervals.

Using a new synthetic batch each round lowers the synthetic gap by 7.11 to 10.26 points on the text tasks and by 3.40 to 4.90 points on the tabular tasks. On the text tasks, most of this difference comes from lower accuracy on the first batch when it is used only once. On TweetEval Emotion, for example, refreshing lowers accuracy on the first generated batch by 7.81 points and raises accuracy on the separate generated test set by 2.45 points.

Real test accuracy increases by 0.76 points on BANKING77, 1.49 on AG News, and 1.15 on TweetEval Emotion, and the paired intervals for these three tasks are above zero. On the other four tasks, the intervals include zero. The paired comparisons with fresh real batches also show small test differences, with point estimates between −0.41 and +1.03 points across the seven tasks (Table 18).

## 6.4 Does refreshing help when an agent writes the code?

Section 4.4 showed what happens when Qwen3.8-27B sees a score from a frozen real public test. Now the same code-writing agent gets an extra score in two different ways. Both versions see results from the same fixed real validation set. They also see a score on a class-balanced batch of 48 synthetic examples, written by Qwen2.5-3B-Instruct. Both start with the same synthetic batch. The fixed version keeps using it, while the fresh version gets a disjoint batch in every later round.

On each of the five text tasks, 32 paired searches run for 16 rounds. The train sets, real validation sets, starting classifiers, code interface, retry rule, and private real test sets from Section 4.4 are kept. For each synthetic batch, the agent also sees how the starting classifier scored on those same examples. This gives the agent a reference when batches differ in difficulty. Each selected model is scored on the common first synthetic batch, a separate 240-example test set from the same generator, and the private real test set. Appendix B.4 describes how the generated examples are sampled.

Fresh batches reduce the synthetic gap on all five tasks, by 2.17 to 4.24 points after 16 rounds (Figure 7). The reduction comes mostly from lower accuracy on the first batch. Accuracy on the independent synthetic test also falls on BANKING77 and CLINC150 Travel. For all five tasks, the confidence interval for the change in real test accuracy includes zero.

| Task | First synthetic batch (pp) | Independent synthetic test (pp) | Independent real test (pp) | Synthetic gap (pp) |
|---|---|---|---|---|
| BANKING77 | −4.10 [−5.69, −2.51] | −1.93 [−3.13, −0.72] | +0.03 [−0.76, 0.81] | −2.17 [−3.42, −0.93] |
| AG News | −5.34 [−7.26, −3.42] | −1.09 [−2.37, 0.18] | −0.36 [−1.29, 0.58] | −4.24 [−6.19, −2.30] |
| SST-2 | −3.39 [−4.97, −1.80] | +0.39 [−0.88, 1.66] | −0.48 [−1.26, 0.29] | −3.78 [−5.89, −1.67] |
| TweetEval Emotion | −5.27 [−7.33, −3.22] | −1.20 [−2.88, 0.48] | −0.14 [−1.20, 0.92] | −4.08 [−6.44, −1.71] |
| CLINC150 Travel | −6.25 [−8.33, −4.17] | −2.55 [−4.18, −0.93] | +0.36 [−0.59, 1.32] | −3.70 [−5.51, −1.88] |

Table 9: Changes after 16 rounds when the code-writing agent sees a new synthetic batch each round instead of reusing the first batch. All columns subtract the fixed result from the fresh result. **First synthetic batch** scores both selected models on the batch shared in round one. The **independent synthetic test** contains separate examples from the same generator. The **independent real test** uses the held-out real data. The **synthetic gap** is first-batch accuracy minus independent synthetic test accuracy. Negative gap changes mean the first batch gives less of a score advantage over the independent synthetic test. Entries are in percentage points (pp), with pointwise paired 95% *t* intervals over 32 runs per task.

Figure 7 (text-only in this chunk): Change in the synthetic gap when the code-writing agent receives a new batch each round. Each point subtracts the gap with a fixed batch from the gap with fresh batches. The gap is accuracy on the common first batch minus accuracy on the independent synthetic test set. Round zero compares the shared starting model with itself. Table 9 gives intervals for the final checkpoint.

## 6.5 Can interpolated batches replace real feedback?

In a separate experiment on decision trees for Wisconsin Diagnostic Breast Cancer and Wine [20, 22], examples are interpolated between nearby records of the same class, following SMOTE [21]. These batches are compared with scoring on the whole real validation pool. Periodic checks on real batches set aside for this purpose are also tested. At a check, the search returns to the last model confirmed on real data if the current model cannot beat it.

| Validation schedule | Rounds | Normal generator WDBC (%) | Normal generator Wine (%) | Restricted generator WDBC (%) | Restricted generator Wine (%) |
|---|---|---|---|---|---|
| Whole real pool | 8 | 92.70 | 89.10 | 92.70 | 89.10 |
| Interpolated batches | 64 | 92.34 | 88.91 | 92.54 | 88.43 |
| Real check every 16 rounds | 64 | 92.42 | 88.34 | 92.19 | 88.71 |
| Real check every 32 rounds | 64 | 92.49 | 88.36 | 92.50 | 87.93 |

Table 10: Independent test accuracy for decision trees over 128 paired splits per dataset. **WDBC** is Wisconsin Diagnostic Breast Cancer. **Whole real pool** reuses all validation records. **Interpolated batches** generates new examples each round. **Real check** uses a reserved real batch every 16 or 32 rounds and interpolation otherwise. The normal generator uses all its source records. The restricted generator keeps each source record in one subgroup with probability 0.15. Eight whole-pool rounds score as many examples as 64 small-batch rounds.

With restricted generation, interpolation changes test accuracy relative to the whole real pool by −0.16 points on WDBC (paired 95% interval from −0.55 to 0.23) and −0.67 on Wine (−1.66 to 0.32). Both schedules score the same total number of examples over different numbers of rounds. In the hybrid schedules, each real check takes the place of one proposal and uses examples set aside from the interpolation pool. The comparison therefore measures the combined effect of these choices. See Appendix B.5 for details.

## 6.6 Does more diverse generated text help on real data?

For BANKING77, new validation messages are generated for six intents. In a pilot, selecting on Qwen-generated scenarios changes accuracy on a separate set of Qwen messages by 2.28 points and on the real test set by −0.16 points. Both changes are relative to the starting model. Their difference is 2.44 points (paired 95% interval from −0.65 to 5.53). Real test scores are recomputed on a shared subset with exact text matches removed. Appendix B.6 gives the overlap checks and additional comparisons.

Then 12 messages per round are generated, two per intent, using panels of one, two, four, or eight language models. Over 16 rounds each panel supplies 192 prompted labels, while the new-real-batch comparison uses 192 labeled development examples. Appendix B.8 describes a separate setup in which Qwen proposes classifier edits.

From one to eight generators, the share of distinct three-word sequences rises from 60.24% to 72.77%. Mean BGE-M3 cosine similarity within each intent falls from 0.806 to 0.730, indicating more varied messages [31]. Real test accuracy rises from 84.48% to 85.52%, a change of 1.04 points (paired 95% interval from −0.18 to 2.26). The difference between eight generators and new real batches is 0.42 points (−0.43 to 1.26). The number and identities of the generators change together.

![Figure 8 left: Lexical diversity](images/source-p17-1.png)
![Figure 8 right: Independent real test](images/source-p17-2.png)

Figure 8: BANKING77 after 16 rounds over 12 paired runs. Each larger panel keeps the previous generators and adds new ones. The left panel divides the number of different three-word sequences by the total number of their occurrences. The right panel subtracts real test accuracy with one generator from test accuracy with each panel on the same split, in percentage points (pp). Error bars are pointwise 95% *t*-intervals across runs.

## 6.7 Do people agree with the generated labels?

Four annotators rated 120 messages from the generator-count experiment. Each message was rated by two of them independently. They saw the English message and six intent definitions and could choose Other or Unclear and flag ambiguity. They did not see the prompted label or the generator panel.

| Generators | Raters agree | Matches prompt | Flagged ambiguous |
|---|---|---|---|
| 1 | 25/30 (83.3%) | 50/60 (83.3%) | 12/30 (40.0%) |
| 2 | 26/30 (86.7%) | 55/60 (91.7%) | 7/30 (23.3%) |
| 4 | 25/30 (83.3%) | 53/60 (88.3%) | 7/30 (23.3%) |
| 8 | 28/30 (93.3%) | 51/60 (85.0%) | 7/30 (23.3%) |
| All | 104/120 (86.7%) | 209/240 (87.1%) | 33/120 (27.5%) |

Table 11: Blinded human ratings of generated BANKING77 messages. **Generators** is the number of models in the panel. **Raters agree** counts messages where both annotators choose the same label. **Matches prompt** counts individual ratings that match the intent given to the generator. Each message has two ratings. **Flagged ambiguous** counts messages that either annotator marked as ambiguous.

Both annotators match the prompted intent on 98 messages, and neither matches it on nine. Agreement between raters is highest for the eight-generator panel. In four of its 30 messages, neither rater matches the prompt. Appendix B.7 details the shared assignments and disagreements. These results apply only to this sample and these annotators.

**Covers:** Section 6 "Refreshing validation data" (§6.1–§6.7, Tables 6–11, Figures 6–8)
