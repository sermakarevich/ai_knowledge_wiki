# Illusion of Progress: How a Single Bit of Feedback Can Overfit a Fixed Benchmark

## Illusion of Progress: How a Single Bit of Feedback Can Overfit a Fixed Benchmark

Mateusz Gniewkowski Tomasz Walkowiak Paweł Walkowiak Marek Klonowski


November 2026


**Abstract**


A benchmark that repeatedly guides model choices serves as a validation set. We track the
gap between benchmark and independent test accuracy in searches with random changes or
classifier code written by Qwen3.8-27B. In a Transformer task with random labels, benchmark
accuracy rises from 48.93% to 57.13% in eight rounds with one bit of feedback per round (whether
the candidate beats the current model). Independent test accuracy stays near chance. On
BANKING77, the gap grows even when candidates are chosen before scoring. Showing the
Qwen agent public test scores alongside validation scores widens the public–private accuracy
gap by 2.60 to 8.51 percentage points on four of five tasks. On a fixed 12-example BANKING77
batch, the Ladder rule reduces score inflation and accepts fewer changes, with little change
in independent test accuracy. Compared with reusing the first batch, drawing fresh synthetic
validation batches each round reduces the accuracy gap between that batch and a separate test
set from the same generator. This holds on five text and two tabular tasks with random changes
and on five text tasks with the agent. Fresh batches improve real test accuracy on three of seven
tasks with random changes. With the agent, all five confidence intervals for this change include
zero. When we can draw independent labeled examples from the target distribution, we can use
successive batches for validation and draw the final test set after choosing the model.





### **1 Introduction**


Suppose a developer submits a classifier to a public benchmark, changes its settings and submits it
again. If the developer keeps the higher-scoring version, the benchmark serves as a validation set.
This is true even if the developer sees only the scores and trains both models on data separate from
the benchmark. How much does this choice change the score that we report for the final model?

Selection bias caused by reusing holdout data is well known (Section 2). We track it round by
round and score the selected models both on the benchmark and on a separate test set. We also
check whether a different update rule or new validation data reduce the problem.


  - **How** **quickly** **can** **selection** **overfit** **a** **frozen** **benchmark?** With one bit of feedback per
round (whether the candidate improves the score), benchmark accuracy rises from 48.93% to
57.13% in eight rounds on a random-label task. Accuracy on an independent test set stays
close to chance. On BANKING77, reuse widens the gap even when the list of candidates is
fixed in advance. In one Transformer setting, 64 rounds of selection recover 30.3% of the gain
from training and selecting directly on the benchmark (Tables 2 and 3).


  - **What** **does** **public** **test** **feedback** **add** **when** **a** **validation** **set** **is** **already** **in** **use?** In a
controlled search, selecting on the frozen benchmark instead of a separate validation set raises
the benchmark score by 5.27 percentage points, while the independent test score changes by


1

_−_ 0 _._ 23 points (95% interval [ _−_ 1 _._ 08 _,_ 0 _._ 62]). When Qwen3.8-27B already sees validation scores,
adding the public test score widens the public–private accuracy gap by 2.60 to 8.51 points on
four of five tasks (Tables 6 and 4).


  - **Can** **stricter** **updates** **or** **rotation** **limit** **overfitting** **on** **a** **finite** **pool?** A stricter update
rule reduces score inflation, but it also accepts fewer model changes. In our Transformer
experiment, rotating or resampling batches reduces the gap on the first batch, but the search
can still adapt to the pool as a whole (Tables 5 and 7).


  - **Can** **fresh** **generated** **examples** **replace** **a** **frozen** **source** **of** **feedback?** On five text and
two tabular tasks, drawing new synthetic batches reduces the gap between accuracy on the
first batch and accuracy on a separate test set from the same generator. We see the same
reduction on all five text tasks when an agent writes the classifier code. We use separate real
test sets to check how much of this effect carries over to real data (Tables 8 and 9).





### **2 Related work**


A search can overfit a performance estimate even when the candidate models are fitted on separate
training data. Cawley and Talbot show that this bias can come from the variance of the model
selection criterion [1]. The problem is harder when queries are adaptive, that is, when earlier
answers from a holdout influence which questions are asked next. Dwork et al. give a mechanism
for reusing a holdout with generalization guarantees [2]. For competitions, the Ladder of Blum and
Hardt releases a new leaderboard score only when the improvement exceeds a threshold [30]. We
use its paired update rule on a small fixed benchmark and measure both how much the gap shrinks
and how many model updates the stricter rule still accepts.

The amount of overfitting depends on the models and the data. Roelofs et al. compared public
and private scores in more than a hundred Kaggle competitions and found little evidence of substantial overfitting [3]. Mania et al. show that reuse matters less when models tend to get the same
examples right [4]. Feldman et al. show that more classes can tighten the worst-case bound on score
inflation when the evaluator returns accuracies [5]. A drop in accuracy on a new test set does not
have to come from overfitting; it can also reflect a difference in the examples. Recht et al. found
lower accuracy on newly collected image test sets, but improvements on the original test sets still
carried over to the new ones [6]. Our fixed benchmarks are much smaller than the test sets in these
studies, with 12 to 128 examples.

Other work asks how much the search budget and tuning on test data change reported scores.
Dodge et al. propose reporting the expected best validation score as a function of the search budget

[7]. Fregonara et al. compare random hyperparameter search on validation and test splits and find
that tuning on the test set often inflates accuracy by less than the variation across runs. They
also train directly on the test fold to see how high its score could go [8]. We follow benchmark
and independent test accuracy round by round, compare a fixed list of candidates with edits to the
current winner, and use direct fitting as a reference for searches with fixed and fresh validation. In
our random-label control, the expected accuracy on new examples is known in advance. CapBencher
uses a related idea for language-model evaluation: it randomizes the choice of reference answers,
which sets a known ceiling on population accuracy, so that scores above it signal overfitting [9].

Access to benchmark scores can also affect which language models are released. On Chatbot
Arena, Singh et al. document private testing of many model variants and show that releasing only
selected results can inflate leaderboard scores [10]. MLAgentBench and MLE-bench evaluate agents


2

that run their own experiments and build models [11, 12]. Yao et al. report a smaller validation–
test gap when an agent receives validation scores under a protocol with a release threshold and a
stopping rule [13]. In our comparison, both versions of the agent see scores on the same validation
set, and only one also sees scores on a fixed public test set. The examples and labels of that set
stay hidden. We then score the chosen models on the same private test set.

Dynamic benchmarks keep changing the examples used for evaluation. In Dynabench, annotators write new examples that current models get wrong [14]. LiveBench adds questions based
on recent material to limit the risk that benchmark items appear in training data [15]. We apply
this idea within a single search: we change the validation batch from round to round and compare
rotation through a finite pool with drawing new examples. When the examples are generated, the
generator is the same for fixed and fresh batches.

Shoshan et al. select image classifiers on a synthetic validation set, so that all real data can be
used for training [16]. Van Breugel et al. generate synthetic test examples to estimate performance
on small subgroups or under distribution shifts [17]. In both works the synthetic set is fixed. We
keep the training data fixed and ask how selection changes when the synthetic validation examples
are refreshed in each round. In the tabular experiments we also check performance on a subgroup
underrepresented in the generator’s source data (Appendix B.5).

Fresh examples do not guarantee that their scores transfer to real data. Gill et al. find that
generated versions of reading comprehension datasets can be easier and change model rankings, even
when the examples follow the annotation guidelines [18]. Xu et al. show that generated test inputs
can favor the model that wrote them in translation evaluation [19]. For this reason, we score the
selected models on the first batch and on separate synthetic and real test sets, and check whether
gains on the first batch carry over to new examples.
