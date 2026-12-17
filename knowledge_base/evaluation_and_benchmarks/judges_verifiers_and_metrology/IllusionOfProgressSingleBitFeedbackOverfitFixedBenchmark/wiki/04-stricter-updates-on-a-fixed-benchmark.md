> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 5 Stricter updates on a fixed benchmark
**In one sentence:** On a fixed 12-example BANKING77 benchmark, the Ladder paired replacement rule — which requires a mean gain larger than one standard error, in practice at least two net corrections — reduces the benchmark–test gap by about 4.37 percentage points with adaptive proposals mostly by lowering the benchmark score rather than raising test accuracy, but it accepts far fewer updates and often leaves the starting model untouched, whereas new real batches keep accepting updates and end with higher test accuracy.

## Key points
- With exact scores, a candidate replaces the current model whenever it gets more benchmark examples right; with the Ladder paired rule, it is accepted only when the average gain over paired per-example changes (fix an error, introduce an error, or leave correctness unchanged) exceeds one standard error of those changes, and after a rejection the model and reported score stay the same.
- On 12 examples one extra correct prediction is 8.33 percentage points, and the paired rule requires at least two net corrections: a candidate that fixes two errors and keeps all nine currently correct predictions passes, while one that fixes three errors and introduces one also reaches 11/12 but fails because its wins and losses make the standard error larger.
- The comparison reuses the Section 4.2 train set, starting model and independent test set, with 128 paired runs of 32 proposals each, comparing a fixed list set in advance and adaptive proposals that edit the current winner (both 12 labeled validation examples) against new batches of 12 per round (384 in total); final models are scored on the same benchmark *B* and the 240-example test set *A*.
- With adaptive proposals, Ladder reduces the mean benchmark–test gap by 4.37 percentage points relative to exact scores (paired 95% interval 3.40 to 5.33), mostly because the benchmark score drops by 4.43 points, while independent test accuracy changes by −0.06 points (interval −0.32 to 0.19).
- With a candidate list set in advance, Ladder shrinks the gap by 3.91 points (3.15 to 4.68) and changes test accuracy by −0.12 points (−0.35 to 0.10); these paired intervals describe variation across runs on the same task and test set.
- Ladder accepts far fewer updates: with adaptive proposals the mean absolute gap falls only from 8.68 to 7.41 points, accepted updates fall from 0.81 to 0.18 per run, and Ladder leaves the starting model in place in 106 of 128 runs versus 48 under exact scores, partly because in 40 runs the starting model already gets at least 11 of 12 right and has no room for two net corrections.
- New real batches behave differently: every adaptive run accepts at least one update, and final test accuracy is 0.84 points higher than with Ladder (paired 95% interval 0.46 to 1.22).
- A simpler rule requiring two net corrections makes the same acceptance decisions as paired Ladder throughout the adaptive runs, and with the pre-set list the two rules differ by less than 0.01 points in mean test accuracy.

---
## 5.1 When does the benchmark trigger an update?

Can we limit benchmark overfitting if we have only one small labeled validation set? We keep the 12-example BANKING77 benchmark from Section 4.2 and change the rule for replacing the current model. The adaptive proposer edits the model selected in the previous round. We measure how a stricter replacement rule changes the benchmark–test gap, the independent test accuracy and the number of updates.

With exact scores, a candidate replaces the current model whenever it gets more benchmark examples right. We also test the paired rule from Ladder [30]. On each example, the candidate can fix an error, introduce one, or leave correctness unchanged. Ladder accepts the candidate and releases its score when the average gain exceeds one standard error of these paired changes. After a rejection, the model and the reported score stay the same.

On 12 examples, one extra correct prediction raises accuracy by 8.33 percentage points. The paired rule requires at least two net corrections. Suppose the current model gets nine examples right. A candidate that fixes two errors and keeps all nine correct predictions passes the rule. A candidate that fixes three errors and introduces one also gets 11 out of 12 right. Because of its wins and losses, the standard error is larger, and the candidate fails the rule. The update threshold therefore depends on the standard error. The confidence intervals reported below are computed separately, across runs.

We use the same train set, starting model, and independent test set as in Section 4.2. There are 128 paired runs with 32 proposals each. We repeat the comparison with a list set in advance and with proposals that edit the current winner. Both fixed methods use 12 labeled validation examples. The new-batch comparison uses 12 per round and 384 in total. After the loop, we score all selected models on the same benchmark *B* and on the 240-example test set *A*.

## 5.2 Less score inflation, fewer model updates

With adaptive proposals, Ladder reduces the mean benchmark–test gap by 4.37 percentage points relative to exact scores (paired 95% interval from 3.40 to 5.33). This is mostly due to the benchmark score, which drops by 4.43 points. Independent test accuracy changes by −0.06 points (interval from −0.32 to 0.19). With a list set in advance, the gap shrinks by 3.91 points (3.15 to 4.68) and test accuracy changes by −0.12 points (−0.35 to 0.10). These paired intervals describe variation across runs on the same task and test set.

| Validation feedback | Validation examples | Benchmark (%) | Test (%) | Gap (pp) | Absolute gap (pp) | Accepted updates |
|---|---|---|---|---|---|---|
| Starting model (round 0) | 0 | 81.51 | 84.91 | -3.40 | 8.90 | 0.00 |
| *Candidate list set in advance* | | | | | | |
| Fixed, exact scores | 12 | 90.36 | 85.35 | 5.01 | 8.61 | 0.93 |
| Fixed, Ladder | 12 | 86.33 | 85.23 | 1.10 | 7.33 | 0.26 |
| New real batches | 384 | 84.44 | 86.01 | -1.57 | 8.88 | 6.35 |
| *Adaptive proposals* | | | | | | |
| Fixed, exact scores | 12 | 89.32 | 85.18 | 4.15 | 8.68 | 0.81 |
| Fixed, Ladder | 12 | 84.90 | 85.11 | -0.22 | 7.41 | 0.18 |
| New real batches | 384 | 83.66 | 85.95 | -2.29 | 8.34 | 5.27 |

> Table 5: BANKING77 means over 128 paired runs. The first row gives the shared starting model and the other rows show results after 32 rounds. Both fixed searches use the same batch: **exact scores** accepts any improvement and **Ladder** uses the paired rule. The last row of each group uses 12 new examples per round. Validation examples counts distinct labeled records used in the search. We score every model on *B* and *A* and average the signed and absolute differences across runs, in percentage points (pp). **Accepted updates** is the mean number of model replacements per run.

The signed gap can be close to zero when positive and negative errors cancel out across runs, so we also look at the absolute gap. With adaptive proposals, the mean absolute gap falls from 8.68 to 7.41 points under Ladder (Table 5). Ladder leaves the starting model in place in 106 of 128 adaptive runs, compared with 48 under exact scores (Figure 5). In 40 runs, the starting model already gets at least 11 examples right, so it has no room for the two net corrections Ladder requires. With new real batches, every adaptive run accepts at least one update, and final test accuracy is 0.84 points higher than with Ladder (paired 95% interval from 0.46 to 1.22).

![Figure 5, left panel: mean accuracy on the common fixed benchmark minus independent test accuracy over selection rounds](images/source-p11-1.png)

![Figure 5, right panel: percentage of the 128 paired runs that have accepted at least one update by each round](images/source-p11-2.png)

> Figure 5: Adaptive BANKING77 searches over 32 rounds. The left panel shows mean accuracy on the common fixed benchmark minus independent test accuracy, in percentage points (pp). The dotted horizontal line marks zero. The right panel shows the percentage of the 128 paired runs that have accepted at least one update by each round. Exact scores and Ladder both use the same 12 validation examples. New real batches use 12 different examples per round. Round zero is the shared starting model.

A simpler rule that requires two net corrections makes the same acceptance decisions as paired Ladder throughout the adaptive runs. With the candidate list set in advance, the two rules differ by less than 0.01 points in mean test accuracy. A proposer that uses the released scores directly would let us test score disclosure separately from the replacement rule.

**Covers:** Section 5, "Stricter updates on a fixed benchmark" (5.1–5.2)
