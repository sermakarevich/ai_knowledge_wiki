> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# A Benchmark reuse experiments
**In one sentence:** Appendix A specifies the paired fixed-benchmark, fresh-batch, and direct-fit searches across Transformer, BANKING77, rule-model, and code-writing tasks, showing that validation gains on a reused benchmark are much larger than gains on independent test data and shrink as validation batches grow or are refreshed.
## Key points
- The Transformer task uses eight tokens from an alphabet of eight symbols, with the structured label determined by whether most tokens are below four (ties broken by the first token, 10% of labels flipped randomly), while the random-label task uses fair coin flips.
- Each Transformer search round randomly changes one of width, depth, learning rate, dropout, or initialization seed, trains the new configuration from scratch for 50 optimizer steps, and reuses a trained model if it is proposed again, over 64 paired searches per condition.
- In the BANKING77 paired runs, the fixed search needs 12 labeled examples in total whereas the fresh search needs 384, and both start from the same model and use the same 240 official test examples.
- At round 32, the BANKING77 benchmark–test gap difference (fixed minus fresh) is 6.58 percentage points when the candidate list is set in advance and 6.44 points with adaptive proposals, with mean differences over rounds 1–32 of 6.09 and 6.22 points respectively.
- In the direct-fit Transformer table, by round 64 the same-validation-batch search reaches 81.35% on _B_ with a 30.3% gain share, whereas the new-batch search reaches 75.52% on _B_ with an 8.5% gain share, and direct fit reaches 100.00% on _B_ but only 72.16% on test.
- With fixed validation, the round-64 Transformer gap falls from 10.54 to 2.08 points as batch size grows from 16 to 256; at batch size 32, Table 14 gives gaps of 7.41 points for a fixed batch, 3.16 for rotating four batches, and 1.78 for fresh batches.
- In the rule model with labels following group parity with probability 0.7, eight randomly ordered rule changes recover 24.2% of the direct-fit gain with a fixed benchmark and 2.8% with fresh batches, while a benchmark-aware proposer that tries the largest gains first recovers 93.2% in eight rounds.
- Adding the public test score to feedback increases the gap by 2.97 points more for Qwen3.8-27B than for Qwen2.5-3B-Instruct on BANKING77 (paired 95% interval 1.10 to 4.84) and by 2.15 points on AG News (−0.03 to 4.34), in an explicitly exploratory comparison.
---
## A.1 Transformer task and 256-round search

An input consists of eight tokens drawn uniformly from an alphabet of eight symbols. In the structured task, the label depends on whether most tokens have a value below four. Ties are broken by the first token, and 10% of the labels are flipped at random. In the random-label task, each label is a fair coin flip.

In each round, we randomly change one of the following: Transformer width, depth, learning rate, dropout or initialization seed. We train each new configuration from scratch for 50 optimizer steps and reuse the trained model if it is proposed again. We run 64 paired searches per condition. In one setting the train set and each validation batch contain 32 examples, and in the other they contain 128. The independent test set contains 4,096 examples in both settings. The fresh-batch search sees no feedback from _B_.

## A.2 BANKING77 sampling and paired contrasts

In each of the 128 paired runs, we sample 24 training examples per intent and two examples per intent for each validation batch. We draw the train set, the benchmark and the 32 fresh batches without replacement from the development partition. Each round scores two models on 12 examples. In total, the fixed search needs 12 labeled examples and the fresh search needs 384. All four variants start from the same model and use the same 240 official test examples, with no normalized duplicates from the development partition.

To fix the candidate list in advance, we take a random walk over the analyzer, n-gram range, regularization and term-frequency settings. This list, used by both validation schedules, contains on average 20.45 distinct candidates. When each proposal edits the current winner, the fixed search tries 9.69 distinct candidates and the fresh search tries 14.88.

| Candidate proposals | Round 32 (pp) | Mean over rounds 1–32 (pp) |
|---|---:|---:|
| List set in advance | 6.58 [5.50, 7.66] | 6.09 [5.38, 6.81] |
| Adaptive proposals | 6.44 [5.15, 7.74] | 6.22 [5.37, 7.07] |

Table 12: BANKING77 benchmark–test gap with fixed batches minus the gap with fresh batches. The second column gives the difference at round 32. The third averages the round-by-round differences within each run. Values are in percentage points (pp) with paired 95% _t_-intervals.

## A.3 Direct-fit Transformer results by round and setting

Each setting is run 48 times. Within each run, the three searches share an independent test set of 4,096 examples. They can make the same types of edits and fit each new model for the same number of optimizer steps. We use the final score of the direct-fit search on _B_ as the reference for all rounds in that setting.

### Table 13: Transformer accuracy on _B_ and on the independent test set

The first two groups train on _T_ and select on _B_ every round or on a new batch each round. Direct fit trains and selects on _B_. _n_ is the size of the train set and of each validation batch. Updates are optimizer steps per model. Round 0 shows the trained starting models. The gain share is 0% at the starting score on _B_ and 100% at the round-64 direct-fit score on _B_.

| _n_ | Updates | Round | Same validation batch: On _B_ | Same validation batch: Test | Same validation batch: Gain share | New batch each round: On _B_ | New batch each round: Test | New batch each round: Gain share | Direct fit: On _B_ | Direct fit: Test |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 64 | 200 | 0 | 73.24 | 72.36 | 0.0 | 73.24 | 72.36 | 0.0 | 99.54 | 72.56 |
| 64 | 200 | 8 | 78.29 | 73.79 | 18.9 | 73.86 | 74.13 | 2.3 | 99.97 | 72.17 |
| 64 | 200 | 16 | 79.59 | 74.25 | 23.7 | 74.28 | 74.73 | 3.9 | 100.00 | 72.16 |
| 64 | 200 | 32 | 80.96 | 74.85 | 28.8 | 74.32 | 75.29 | 4.0 | 100.00 | 72.16 |
| 64 | 200 | 64 | 81.35 | 75.12 | 30.3 | 75.52 | 75.04 | 8.5 | 100.00 | 72.16 |
| 32 | 50 | 64 | 81.12 | 73.05 | 32.7 | 73.63 | 73.11 | 6.0 | 100.00 | 68.08 |
| 64 | 50 | 64 | 82.19 | 76.16 | 26.7 | 76.30 | 76.13 | 1.1 | 99.06 | 72.41 |
| 128 | 50 | 64 | 81.95 | 78.05 | 32.2 | 78.06 | 78.32 | 7.8 | 92.79 | 76.88 |
| 256 | 50 | 64 | 82.04 | 79.75 | 38.3 | 79.81 | 80.04 | 10.6 | 87.01 | 80.07 |

The last four rows are the “Other settings at round 64” group.

## A.4 Additional Transformer and rule-model checks

In this Transformer sweep, we fit each candidate for 50 AdamW steps on 1,024 examples and test on 4,096 independent examples. The _ϵ_-greedy proposer uses earlier validation gains to choose which type of edit to try next. With fixed validation and 96 paired runs per setting, the round-64 gap falls from 10.54 to 2.08 points as the batch size grows from 16 to 256. Table 14 gives the results for batches of 32. With uniform proposals (_ϵ_ = 1), the fixed-batch gap at that size is 8.53 points.

| Validation schedule | Validation (%) | Test (%) | Gap (pp) |
|---|---:|---:|---:|
| Fixed | 86.36 | 78.95 | 7.41 |
| Rotating, four batches | 82.58 | 79.42 | 3.16 |
| Fresh | 81.35 | 79.56 | 1.78 |

Table 14: Mean Transformer accuracy after 64 rounds with 32 examples per validation batch. The schedules reuse one batch, cycle through four, or draw a new batch each round. The gap is accuracy on the last validation batch minus independent test accuracy, in percentage points (pp) before rounding.

The rule model predicts one binary label for each of 32 groups. We can compute its best score on _B_ by choosing the majority label in each group. We run 2,000 paired trials, with 128 examples each in _T_ and _B_. When the label follows group parity with probability 0.7, eight randomly ordered rule changes recover 24.2% of the direct-fit gain with a fixed benchmark and 2.8% with fresh batches. A proposer that sees the benchmark and tries the largest gains first recovers 93.2% in eight rounds. With random labels, both fixed-benchmark proposers reach the direct-fit score by round 32 and stay at 50% population accuracy.

For given _T_ and _B_, let _gᵢ_ ≥ 0 be the gain from flipping rule _i_ on _B_, set to zero if the flip does not improve the score. The groups are disjoint, so the gains add. If we try _k_ of the _G_ rules in a uniformly random order, each rule has probability _k/G_ of being tried and the expected gain is (_k/G_)∑ᵢ _gᵢ_. A proposer with access to _B_ can collect the _k_ largest gains first. Direct fitting collects all of ∑ᵢ _gᵢ_. For independent random labels, all schedules have population accuracy 1/2.

## A.5 Code-writing procedure and test-score disclosure

We draw disjoint, class-balanced train, validation and public test sets from each dataset’s development partition. Both agents get the same task and code interface, along with the code and scores for their earlier successful proposals. We add the public test score to the feedback in one version. After the agents have made all their choices, we score the selected models on examples from the official test partitions. The private test sizes are 240 for BANKING77, 800 for AG News, 1,816 for SST-2, 1,420 for TweetEval Emotion and 180 for CLINC150 Travel.

The starting model is logistic regression on word unigrams. The agent can write a pipeline with one or two TF–IDF vectorizers and choose logistic regression, a linear SVM, multinomial naive Bayes or complement naive Bayes. It can change the feature type, n-gram range and other vectorizer settings, as well as regularization or smoothing where applicable. The evaluator builds the classifier from the proposed expression and checks for duplicates by comparing vectorizer and estimator settings, including defaults. It returns an error if the pipeline has already been tried or cannot be fitted.

In early runs the agents sometimes kept submitting the same pipeline, so we allow retries. The first attempt in each round uses greedy decoding. If the evaluator rejects a proposal, the agent sees the rejected proposal and can try up to four more times at temperature 0.65. A model is added to the history only when the agent submits a new pipeline that trains successfully.

At rounds 4, 8 and 16, we separately ask the agent to choose among the fitted models, including the starting model. Later proposals are based only on the history of experiments. We continue to round 24 on BANKING77 and AG News (Table 15 and Figure 9). For Qwen2.5-3B-Instruct [28], the intervals for the change in the gap at round 24 include zero on both tasks.

We also compare how much the gap changes for the two agents. Showing the public score increases it by 2.97 points more for Qwen3.8-27B than for Qwen2.5-3B-Instruct on BANKING77 (paired 95% interval from 1.10 to 4.84). The difference on AG News is 2.15 points (−0.03 to 4.34). This comparison is only exploratory. The agents differ in model family and size, and fit different numbers of new pipelines under the same retry limit.

| Task | Agent | Public test (pp) | Private test (pp) | Gap (pp) |
|---|---|---:|---:|---:|
| BANKING77 | 3B | +1.37 [0.09, 2.64] | +0.68 [−0.16, 1.51] | +0.69 [−0.58, 1.96] |
| BANKING77 | 27B | +3.45 [2.05, 4.85] | −0.21 [−0.89, 0.47] | +3.66 [2.01, 5.31] |
| AG News | 3B | +1.17 [−0.27, 2.61] | +0.21 [−0.56, 0.98] | +0.96 [−0.43, 2.35] |
| AG News | 27B | +4.62 [2.52, 6.73] | +1.51 [0.68, 2.34] | +3.11 [1.30, 4.93] |

Table 15: Effect of showing public test scores in addition to validation scores after 24 rounds. We score both chosen models on the same public and private test sets. The gap is public minus private accuracy. 3B and 27B denote Qwen2.5-3B-Instruct and Qwen3.8-27B. Values are in percentage points (pp) with pointwise paired 95% _t_-intervals over 32 runs.

![Figure 9: BANKING77](images/source-p22-1.png)

![Figure 9: AG News](images/source-p22-2.png)

Figure 9: Effect of adding the public test score to the feedback for Qwen3.8-27B. The change in the gap is the change in accuracy on the frozen public test minus the change on the independent private test. The searches share the model at round zero.

**Covers:** Appendix A, §§A.1–A.5 — Transformer task and 256-round search, BANKING77 sampling and paired contrasts, direct-fit Transformer results, additional Transformer and rule-model checks, and the code-writing procedure and test-score disclosure (Tables 12–15, Figure 9).
