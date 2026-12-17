> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# How benchmark overfitting develops

**In one sentence:** Reusing a frozen benchmark for selection raises benchmark accuracy while independent test accuracy stays essentially unchanged — even with random labels, with candidates fixed in advance, and partly toward the gain from training directly on the benchmark — and showing public test scores to a code-writing agent widens the public–private gap on most tasks studied.

## Key points
- In each round a candidate trained on _T_ is kept only if it beats the current model on the validation batch; comparing selection on a frozen benchmark _B_ with selection on new batches shows the reused-benchmark search gaining on _B_ but not on the independent test set _A_.
- With random labels assigned by independent fair coin flips (expected accuracy on new examples is 50%), reused-benchmark accuracy rises from 48.93% to 57.13% after eight rounds, 60.35% after 32, and 64.26% after 256, while test accuracy ends at 49.85%; with new batches the search ends at 50.24% on the benchmark and 49.85% on the test set.
- The reuse effect after 256 rounds shrinks with larger sets: the gap added by reuse is 14.02 pp for 32-example random-label sets and 8.26 pp for 128-example random-label sets (10.21 pp and 4.12 pp respectively for structured labels).
- On BANKING77 after 32 rounds, reuse inflates the gap even when the candidate list is fixed in advance (adding 6.58 points, while adaptive proposals add 6.44 points; the difference between the two reuse effects is −0.14 points, paired 95% interval −1.49 to 1.21), and one bit per comparison — whether the candidate beat the current model — is enough to produce the same sequence of model choices.
- Selection on the benchmark recovers part of the direct-fit gain: after 64 rounds it reaches 81.35% on _B_ versus 75.52% with new batches and 100.00% when training on _B_, i.e. 30.3% of the direct-fit gain versus 8.5% with new batches, with no corresponding gain on the test set (+0.08 points, interval −0.83 to 0.99).
- Showing public test scores to a Qwen3.8-27B code-writing agent raises public accuracy on all five text tasks, widens the public–private gap by 2.60 to 8.51 points on four tasks, and on CLINC150 Travel raises public accuracy by 1.76 points and private accuracy by 1.84 points (estimated gap change −0.08 points).

---
## 4.1 Can the benchmark score rise without a better model?

In each round, we train a candidate on _T_ and keep it if it beats the current model on the validation batch. We compare selection on a frozen benchmark _B_ with selection on new batches. Both searches are evaluated on _B_ and on the independent test set _A_.

![Figure 2 sources](images/source-p6-1.png)
![Figure 2 sources](images/source-p6-2.png)
![Figure 2 sources](images/source-p6-3.png)

> Figure 2: Mean Transformer accuracy over 256 rounds for 64 paired runs with 32 examples per batch. Blue selects on the same batch, orange on a new batch each round. Solid lines score both searches on the frozen benchmark, dashed lines on the independent test set. The dotted line marks 50% chance accuracy.

With labels assigned by independent fair coin flips, expected accuracy on new examples is 50%. Accuracy on the reused benchmark rises from 48.93% to 57.13% after eight rounds, 60.35% after 32, and 64.26% after 256. Test accuracy ends at 49.85% (Figure 2, right). With new batches, the search ends at 50.24% on the benchmark and 49.85% on the test set.

| Examples per set | Labels | Gap added by reuse (pp) | 95% interval (pp) |
|---|---|---|---|
| 32 | Random | 14.02 | 12.01 to 16.02 |
| 32 | Structured | 10.21 | 8.54 to 11.87 |
| 128 | Random | 8.26 | 7.30 to 9.23 |
| 128 | Structured | 4.12 | 3.46 to 4.78 |

> Table 1: Effect of reuse after 256 rounds. **Examples** **per** **set** is the size of both the train set and each validation batch. **Gap** **added** **by** **reuse** is how much reuse increases benchmark minus test accuracy, in percentage points (pp), with paired _t_-intervals over 64 runs. Random labels are coin flips. Structured labels mostly follow an input rule.

Larger train sets and validation batches make the effect smaller (Table 1). As with a repeated exam, the score on a reused benchmark can rise while performance on new examples stays the same.

### 4.2 Do the proposals have to adapt to the scores?

We use TF–IDF and logistic regression to classify six BANKING77 intents [23]. Each proposal changes a text feature or a classifier setting. One policy fixes the candidate list before scoring. The other edits the current winner. A candidate is kept only if it scores higher on the 12 validation examples of the current round. Across 32 rounds, reuse needs 12 distinct labeled examples and new batches need 384.

| Candidate proposals | Validation batch | Benchmark (%) | Test (%) | Gap (pp) |
|---|---|---|---|---|
| List set in advance | Same each round | 90.36 | 85.35 | 5.01 |
| List set in advance | New each round | 84.44 | 86.01 | -1.57 |
| Adaptive | Same each round | 89.32 | 85.18 | 4.15 |
| Adaptive | New each round | 83.66 | 85.95 | -2.29 |

> Table 2: BANKING77 results after 32 rounds over 128 paired runs. The list set in advance fixes all candidates before scoring. Adaptive proposals change the current winner. Selection uses the same 12 examples or 12 new ones per round. **Benchmark** scores all models on _B_. **Test** scores them on the independent test set. **Gap** is benchmark minus test accuracy in percentage points (pp), computed before rounding.

When the list is set in advance, reuse adds 6.58 points to the gap and lowers test accuracy by 0.66 points (paired 95% interval from _-_ 1 _._ 01 to _-_ 0 _._ 30). With adaptive proposals, reuse adds 6.44 points. The difference between the two reuse effects is _-_ 0 _._ 14 points (paired 95% interval from _-_ 1 _._ 49 to 1 _._ 21). Although the number of rounds is the same, the two proposal policies try different numbers of configurations (Appendix A.2).

![Figure 3 sources](images/source-p7-1.png)
![Figure 3 sources](images/source-p7-2.png)

> Figure 3: BANKING77 accuracy over 32 rounds, averaged over 128 paired runs. The left panel sets all candidates in advance. In the right panel, proposals change the current winner. Blue reuses 12 examples. Orange draws 12 new ones per round. Solid and dashed lines score models on the same benchmark and the independent test set, respectively.

Thus, the benchmark can inflate the winner’s score even if developers plan all their submissions in advance. In our experiment, one bit per comparison (whether the candidate beat the current model) is enough to produce the same sequence of model choices. How much adapting the submissions adds to this effect remains uncertain.

### 4.3 How close does selection get to training on the benchmark?

As a reference, we use a Transformer trained directly on the benchmark with the same search budget. One search trains and selects on _B_. The other two train on _T_ and select either on _B_ or on a new validation batch in each round. All three use the same number of proposals and training examples and start from the same architecture and initialization seed.

| Model or selection schedule | On _B_ (%) | Test (%) | Share of direct-fit gain (%) |
|---|---|---|---|
| Starting model trained on _T_ | 73.24 | 72.36 | 0.0 |
| Train on _T_, select on _B_ each round | 81.35 | 75.12 | 30.3 |
| Train on _T_, select on a new batch each round | 75.52 | 75.04 | 8.5 |
| Train and select on _B_ | 100.00 | 72.16 | 100.0 |

> Table 3: Transformer results after 64 rounds, using 64 training examples, 64 examples per validation batch, and 200 optimizer steps per model. The starting model is the common baseline for the two schedules trained on _T_. **On** _B_ and **Test** report accuracy on the frozen benchmark and independent test set. **Share** **of** **direct-fit** **gain** is the benchmark improvement over the starting model divided by the gain achieved by the direct-fit run.

Compared with new batches, reusing _B_ for selection adds 5.83 points on _B_ (paired 95% interval from 4.65 to 7.01) and 0.08 points on the independent test set (_-_ 0 _._ 83 to 0 _._ 99). For comparison, the model trained on _T_ starts at 73.24% on _B_. Fitting the same initial architecture on _B_ reaches 99.54%, and the direct-fit search ends at 100%. Relative to this reference gain of 26.76 points, selection on _B_ recovers 8 _._ 11 _/_ 26 _._ 76 _≈_ 30 _._ 3%. With new batches, the share is 8.5%. Appendix A.3 gives the other settings. Benchmark scores alone can thus recover part of the gain from training on the benchmark labels, but this gain does not carry over to new examples.

### 4.4 What changes when the developer sees public test scores?

We study how a language-model agent chooses classifiers when it sees public test results. The agent writes classifier code, receives scores for completed experiments, and chooses a final model. Both versions see the validation accuracy of each completed experiment. One also sees the accuracy on a frozen public test set. The agent can use all scores it receives to design the next experiment and choose the final model.

We run Qwen3.8-27B [29] on five text classification tasks, with 32 paired runs per task and a common comparison at round 16. Within each run, both versions use the same starting model, a train set of 144 examples, a separate validation set of 48 examples, and a public test set of 48 examples. The validation and public test sets do not change during the search. The evaluator fits each proposed pipeline on the train set. It reports aggregate scores and withholds the individual validation and test examples and labels. We score each chosen model on the same independent private test set after the loop.

The agent writes a Python expression that can combine word and character features and change the classifier. If a proposal repeats a pipeline or cannot be fitted, the agent can try up to four more times in that round. Appendix A.5 describes the retry and selection procedures and gives the 24-round comparison with Qwen2.5-3B-Instruct on BANKING77 and AG News.

On all five tasks, public accuracy goes up when the agent sees the public test score. The public–private gap widens by 2.60 to 8.51 points on four tasks, with the largest increases on SST-2 and TweetEval Emotion (Figure 4). On CLINC150 Travel, public accuracy increases by 1.76 points and private accuracy by 1.84 points. The estimated change in the gap is _-_ 0 _._ 08 points.

| Task | Public test (pp) | Private test (pp) | Gap (pp) |
|---|---|---|---|
| BANKING77 | +3 _._ 91 [2 _._ 60, 5 _._ 21] | _-_ 0 _._ 47 [_-_ 1 _._ 36, 0 _._ 43] | +4 _._ 38 [2 _._ 79, 5 _._ 96] |
| AG News | +4 _._ 17 [1 _._ 82, 6 _._ 51] | +1 _._ 57 [0 _._ 71, 2 _._ 43] | +2 _._ 60 [0 _._ 60, 4 _._ 59] |
| SST-2 | +7 _._ 36 [5 _._ 29, 9 _._ 42] | _-_ 0 _._ 17 [_-_ 1 _._ 48, 1 _._ 13] | +7 _._ 53 [5 _._ 17, 9 _._ 89] |
| TweetEval Emotion | +7 _._ 62 [5 _._ 24, 9 _._ 99] | _-_ 0 _._ 89 [_-_ 2 _._ 14, 0 _._ 35] | +8 _._ 51 [5 _._ 90, 11 _._ 12] |
| CLINC150 Travel | +1 _._ 76 [0 _._ 97, 2 _._ 55] | +1 _._ 84 [0 _._ 63, 3 _._ 05] | _-_ 0 _._ 08 [_-_ 1 _._ 06, 0 _._ 90] |

> Table 4: Effect of showing public test scores to Qwen3.8-27B after 16 rounds. Each entry subtracts the result when only validation scores are shown from the result when validation and public test scores are shown. **Public** **test** scores both chosen models on the same frozen public test set. **Private** **test** scores both on the same independent test set. The **gap** is public minus private test accuracy. A positive gap change means that showing the public score widens the gap. Changes are in percentage points (pp), with pointwise paired 95% _t_-intervals over 32 runs per task.

> Figure 4: Change in the public–private gap when the code-writing agent sees the public test score. Each point subtracts the gap when only the validation score is shown from the gap when both scores are shown. Round zero compares the shared starting model with itself. Table 4 gives intervals for the final checkpoint.

**Covers:** Section 4 "How benchmark overfitting develops" (4.1–4.4): random-label and structured-label reuse searches, BANKING77 fixed-list versus adaptive proposals, the direct-fit comparison, and public test scores shown to a code-writing agent.
