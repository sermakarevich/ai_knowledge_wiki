> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Illusion of Progress: How a Single Bit of Feedback Can Overfit a Fixed Benchmark
**In one sentence:** Repeatedly keeping the higher-scoring model turns even a frozen benchmark into a validation set, and as little as one bit of feedback per round can raise benchmark accuracy from 48.93% to 57.13% in eight rounds while independent test accuracy stays near chance.
## Key points
- Keeping the higher-scoring version of a classifier makes the benchmark serve as a validation set, even if the developer sees only scores and both models were trained on data separate from the benchmark.
- On a Transformer task with random labels, benchmark accuracy rises from 48.93% to 57.13% in eight rounds with one bit of feedback per round — whether the candidate beats the current model — while independent test accuracy stays near chance.
- On BANKING77, the benchmark–test gap grows even when the list of candidates is fixed in advance, and in one Transformer setting 64 rounds of selection recover 30.3% of the gain from training and selecting directly on the benchmark (Tables 2 and 3).
- In a controlled search, selecting on the frozen benchmark instead of a separate validation set raises the benchmark score by 5.27 percentage points, while the independent test score changes by −0.23 points (95% interval [−1.08, 0.62]).
- Showing the Qwen3.8-27B agent public test scores alongside validation scores widens the public–private accuracy gap by 2.60 to 8.51 percentage points on four of five tasks (Tables 6 and 4).
- On a fixed 12-example BANKING77 batch, the Ladder rule reduces score inflation and accepts fewer changes, with little change in independent test accuracy.
- Drawing fresh synthetic validation batches each round, compared with reusing the first batch, reduces the accuracy gap between that batch and a separate test set from the same generator on five text and two tabular tasks with random changes and on five text tasks with the agent.
- Fresh batches improve real test accuracy on three of seven tasks with random changes; with the agent, all five confidence intervals for this change include zero.
---
## Abstract
The paper tracks the gap between benchmark and independent test accuracy in searches with random changes or classifier code written by Qwen3.8-27B. Its central recommendation is:

> "When we can draw independent labeled examples from the target distribution, we can use successive batches for validation and draw the final test set after choosing the model."

| Finding | Exact result in the chunk |
|---|---|
| Random-label Transformer, one bit per round | Benchmark accuracy rises from 48.93% to 57.13% in eight rounds; independent test accuracy stays near chance |
| BANKING77, candidates chosen before scoring | The benchmark–test gap grows even when candidates are chosen before scoring |
| Qwen agent sees public test plus validation scores | Public–private accuracy gap widens by 2.60 to 8.51 percentage points on four of five tasks |
| Ladder rule on a fixed 12-example BANKING77 batch | Reduces score inflation and accepts fewer changes, with little change in independent test accuracy |
| Fresh synthetic validation batches each round | Reduces the gap between the first batch and a separate test set from the same generator, versus reusing the first batch |
| Scope of the fresh-batch result | Five text and two tabular tasks with random changes; five text tasks with the agent |
| Fresh batches and real test accuracy | Improves real test accuracy on three of seven tasks with random changes; with the agent, all five confidence intervals for this change include zero |

## 1 Introduction

> "If the developer keeps the higher-scoring version, the benchmark serves as a validation set. This is true even if the developer sees only the scores and trains both models on data separate from the benchmark."

The authors track selection bias round by round, score selected models on both the benchmark and a separate test set, and check whether a different update rule or new validation data reduce the problem. They frame four questions:

- **How quickly can selection overfit a frozen benchmark?** With one bit of feedback per round, benchmark accuracy rises from 48.93% to 57.13% in eight rounds on a random-label task, while independent test accuracy stays close to chance. On BANKING77, reuse widens the gap even when the list of candidates is fixed in advance. In one Transformer setting, 64 rounds of selection recover 30.3% of the gain from training and selecting directly on the benchmark (Tables 2 and 3).
- **What does public test feedback add when a validation set is already in use?** Selecting on the frozen benchmark instead of a separate validation set raises the benchmark score by 5.27 percentage points, while the independent test score changes by −0.23 points (95% interval [−1.08, 0.62]). When Qwen3.8-27B already sees validation scores, adding the public test score widens the public–private accuracy gap by 2.60 to 8.51 points on four of five tasks (Tables 6 and 4).
- **Can stricter updates or rotation limit overfitting on a finite pool?** A stricter update rule reduces score inflation but also accepts fewer model changes. In the Transformer experiment, rotating or resampling batches reduces the gap on the first batch, but the search can still adapt to the pool as a whole (Tables 5 and 7).
- **Can fresh generated examples replace a frozen source of feedback?** On five text and two tabular tasks, drawing new synthetic batches reduces the gap between accuracy on the first batch and accuracy on a separate test set from the same generator. The same reduction appears on all five text tasks when an agent writes the classifier code. Separate real test sets check how much of the effect carries over to real data (Tables 8 and 9).

## 2 Related work

### Selection bias and adaptive holdout reuse

- A search can overfit a performance estimate even when candidate models are fitted on separate training data. Cawley and Talbot show that this bias can come from the variance of the model selection criterion [1].
- The problem is harder when queries are adaptive — earlier answers from a holdout influence which questions are asked next. Dwork et al. give a mechanism for reusing a holdout with generalization guarantees [2].
- For competitions, the Ladder of Blum and Hardt releases a new leaderboard score only when the improvement exceeds a threshold [30]. The authors use its paired update rule on a small fixed benchmark and measure both how much the gap shrinks and how many model updates the stricter rule still accepts.

### Why the amount of overfitting varies

- Roelofs et al. compared public and private scores in more than a hundred Kaggle competitions and found little evidence of substantial overfitting [3].
- Mania et al. show that reuse matters less when models tend to get the same examples right [4].
- Feldman et al. show that more classes can tighten the worst-case bound on score inflation when the evaluator returns accuracies [5].
- A drop in accuracy on a new test set does not have to come from overfitting; it can also reflect a difference in the examples. Recht et al. found lower accuracy on newly collected image test sets, but improvements on the original test sets still carried over to the new ones [6].
- The paper's fixed benchmarks are much smaller than the test sets in these studies, with 12 to 128 examples.

### Search budget and tuning on test data

- Dodge et al. propose reporting the expected best validation score as a function of the search budget [7].
- Fregonara et al. compare random hyperparameter search on validation and test splits and find that tuning on the test set often inflates accuracy by less than the variation across runs. They also train directly on the test fold to see how high its score could go [8].
- Following that line, the authors follow benchmark and independent test accuracy round by round, compare a fixed list of candidates with edits to the current winner, and use direct fitting as a reference for searches with fixed and fresh validation. In their random-label control, expected accuracy on new examples is known in advance.
- CapBencher uses a related idea for language-model evaluation: it randomizes the choice of reference answers, which sets a known ceiling on population accuracy, so that scores above it signal overfitting [9].

### Benchmark access, leaderboards, and agents

- Access to benchmark scores can also affect which language models are released. On Chatbot Arena, Singh et al. document private testing of many model variants and show that releasing only selected results can inflate leaderboard scores [10].
- MLAgentBench and MLE-bench evaluate agents that run their own experiments and build models [11, 12].
- Yao et al. report a smaller validation–test gap when an agent receives validation scores under a protocol with a release threshold and a stopping rule [13].
- In the paper's comparison, both versions of the agent see scores on the same validation set, and only one also sees scores on a fixed public test set. The examples and labels of that set stay hidden, and the chosen models are then scored on the same private test set.

### Dynamic and synthetic benchmarks

- In Dynabench, annotators write new examples that current models get wrong [14]. LiveBench adds questions based on recent material to limit the risk that benchmark items appear in training data [15].
- The authors apply this idea within a single search: they change the validation batch from round to round and compare rotation through a finite pool with drawing new examples. When the examples are generated, the generator is the same for fixed and fresh batches.
- Shoshan et al. select image classifiers on a synthetic validation set, so that all real data can be used for training [16]. Van Breugel et al. generate synthetic test examples to estimate performance on small subgroups or under distribution shifts [17]. In both works the synthetic set is fixed; the authors keep the training data fixed and ask how selection changes when synthetic validation examples are refreshed each round. In the tabular experiments they also check performance on a subgroup underrepresented in the generator's source data (Appendix B.5).

### Transfer caveat for generated examples

- Fresh examples do not guarantee that their scores transfer to real data. Gill et al. find that generated versions of reading comprehension datasets can be easier and change model rankings, even when the examples follow the annotation guidelines [18].
- Xu et al. show that generated test inputs can favor the model that wrote them in translation evaluation [19].
- For this reason, the authors score the selected models on the first batch and on separate synthetic and real test sets, and check whether gains on the first batch carry over to new examples.

**Covers:** Title, Abstract, Section 1 (Introduction), and Section 2 (Related work)
