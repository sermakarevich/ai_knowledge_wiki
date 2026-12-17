> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 3 Methodology
**In one sentence:** Sets are named by their role in the search — a candidate replaces the current model only if its validation accuracy is strictly higher, test accuracy is computed only after the selection loop on data the proposer never sees, and reusing a fixed validation benchmark inflates its score because the selected model's score is the maximum over the starting model and all candidates tried so far, requiring only the one bit of whether a candidate scored higher.

## Key points
- The train set *T* fits the initial model and the parameters of each proposed model; for the rule model (Appendix A.4), initial rules are fit on *T* and then individual rules are changed directly.
- In round *k*, the current model and the candidate are scored on the same validation examples in *V_k*, and under the basic update rule the candidate replaces the current model only if its validation accuracy is strictly higher — a benchmark whose feedback is used to change the model plays the validation role even if it was originally meant as a test set.
- The test set *A* is independent, test accuracy is computed only after the selection loop, and the proposer never sees test examples, labels, or scores; for the rule model, exact population accuracy replaces an empirical test score.
- A fixed search uses the same validation set every round (*B* if it is the benchmark, *V* if it is a separate fixed set), a rotating search goes through a pool of batches in turn, and a fresh search draws a new batch each round, with "fresh batches" and "new batches" used interchangeably.
- The signed validation–test gap is *G_k* = Acc(*m_k*, *V_k*) − Acc(*m_k*, *A*), so 86% validation accuracy and 79% test accuracy give a gap of 7 percentage points, and even the fresh schedule can have a positive gap because the same batch both selects and scores the winner of the current round.
- The share of direct-fit gain recovered by selection is *R_k* = (*S_k* − *S_0*) / (*S\** − *S_0*), computed from means over paired replicates rather than averaged per-replicate ratios, because per-replicate ratios are unstable for small denominators and undefined when the direct-fit gain is zero.
- If the loop always selects on *B* and accepts a candidate *c_k* only when it scores higher, then *s_k* = max{*s*_{k−1}, Acc(*c_k*, *B*)}, so the selected model always has the highest score on *B* among the starting model and all candidates tried so far, even when earlier feedback influences which candidates are tried.
- The update rule needs only one bit — whether the candidate scored higher — and if *B* was meant as a test set, this bit passes information about the test examples into model selection even when labels and numerical scores are hidden.

---
## 3.1 Train, validation, and test sets

The sets are named by their role in the search. In Section 6, the synthetic validation data can come from a different distribution than the real test data.

| Set | Role |
|---|---|
| Train set *T* | Fit the initial model and the parameters of each proposed model. For the rule model (Appendix A.4), fit the initial rules on *T* and then change individual rules directly. |
| Validation set *V_k* | In round *k*, score the current model and the candidate on the same examples. Under the basic update rule, the candidate replaces the current model only if its validation accuracy is strictly higher. A benchmark whose feedback is used to change the model plays this role, even if it was originally meant as a test set. |
| Test set *A* | Independent set used to estimate how well each saved model generalizes; test accuracy is computed only after the selection loop. The proposer never sees test examples, labels, or scores. For the rule model, exact population accuracy is used instead of an empirical test score. |

A fixed search uses the same validation set every round: the set is called *B* if it is the benchmark and *V* if it is a separate fixed set. A rotating search goes through a pool of batches in turn, and a fresh search draws a new batch in each round; "fresh batches" and "new batches" are used interchangeably. For the Transformer tasks, the simulator draws independent batches. For real feedback on BANKING77, disjoint batches are drawn from the development partition.

![Figure 1: Validation accuracy decides which model goes on to the next round. We evaluate saved models on the independent test set after the selection loop.](images/source-p4-1.png)

In each paired run, all searches share the train set, starting model, and independent test set. Whenever a common benchmark score is reported, all selected models are scored on the same *B*.

Aggregate feedback (accuracy only) is compared with example-level feedback, which also shows labeled validation examples. At a fixed batch size, all schedules score the same number of examples per round, but the number of distinct labeled examples used in a run depends on the schedule. For whole-pool comparisons and periodic real checks, the budgets are reported separately.

## 3.2 The validation–test gap

Let *m_k* be the selected model after round *k*, and write Acc(*m*, *D*) for the fraction of examples in set *D* classified correctly. The signed validation–test gap is:

*G_k* = Acc(*m_k*, *V_k*) − Acc(*m_k*, *A*)

A positive gap means validation accuracy exceeds independent test accuracy. For example, 86% validation accuracy and 79% test accuracy give a gap of 7 percentage points. The mean gap over replicates is reported, and both accuracies are compared over the rounds; this shows whether a growing gap comes from higher validation accuracy, lower test accuracy, or both. Even the fresh schedule can have a positive gap, because the same batch is used both to select and to score the winner of the current round.

When schedules use different validation batches, each selected model is also scored on the same fixed benchmark *B*, giving the common-benchmark gap:

*G*^[*B*]_*k* = Acc(*m_k*, *B*) − Acc(*m_k*, *A*)

In the 256-round and BANKING77 comparisons, the fixed search uses *B* for selection. During selection, the fresh search sees neither examples nor scores from *B*; after the loop, both searches are scored on *B*. *G_k* uses the validation batch that selected the model, whereas *G*^[*B*]_*k* uses the same benchmark for both searches. For BANKING77, the mean gap over the first *K* rounds of *G*^[*B*]_*k* is also computed within each run, and schedules are compared using this value.

## 3.3 Benchmark gain relative to direct fitting

As a reference for the benchmark gain obtained by selection, a model is fit directly on *B*. On the same benchmark *B*, let *S_0* be the accuracy of the initial model trained on *T*, *S_k* the accuracy of the model selected after *k* rounds, and *S\** the accuracy of the model trained directly on *B*. The direct-fit gain is *S\** − *S_0*, and the share of that gain recovered by selection is:

*R_k* = (*S_k* − *S_0*) / (*S\** − *S_0*)

*R_k* is computed using means over paired replicates. Per-replicate ratios are not averaged, because they are unstable for small denominators and undefined when the direct-fit gain is zero. For example, if the scores on *B* are 60% initially, 70% after *k* rounds, and 75% after direct fitting, selection recovers 10/15, or two thirds, of the direct-fit gain. The ratio is unstable when the mean direct-fit gain is small, so the raw accuracies are also reported. Outside the rule model, the direct-fit score depends on the fitting procedure and can be exceeded. Test accuracy, reported separately, shows how much of the benchmark improvement carries over to new data.

## 3.4 Why reuse can inflate the score

Suppose the loop always selects on *B* and accepts a candidate *c_k* only when it scores higher than the current model. If *s_k* is the benchmark score of the selected model, then:

*s_k* = max{*s*_{k−1}, Acc(*c_k*, *B*)}

Hence, after any number of rounds, the selected model has the highest score on *B* among the starting model and all candidates tried so far. This holds even when earlier feedback influences which candidates are tried. The score increases when a candidate is accepted and does not change otherwise. The update rule needs only one bit: whether the candidate scored higher. If *B* was meant as a test set, this bit passes information about the test examples into model selection, even when the labels and numerical scores are hidden.

For a candidate list fixed independently of the validation sample, suppose each empirical accuracy *p̂_j* is unbiased for its population accuracy *p_j*. If *J* maximizes *p̂_j*, then E[*p̂_J*] = E[max_j *p̂_j*] ≥ max_j *p_j* ≥ E[*p_J*]. Under these assumptions, selection therefore gives a nonnegative expected difference between validation and population accuracy. Appendix A.4 gives an exact calculation for the rule model, whose rules can be edited directly.

**Covers:** Section 3 (3.1 Train, validation, and test sets; 3.2 The validation–test gap; 3.3 Benchmark gain relative to direct fitting; 3.4 Why reuse can inflate the score)
