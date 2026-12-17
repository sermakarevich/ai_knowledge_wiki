# Illusion of Progress: How a Single Bit of Feedback Can Overfit a Fixed Benchmark
Source: https://arxiv.org/pdf/2612.18423
Kind: pdf
Fetched: 2026-12-17T09:15:21.502695+00:00
Tool: pdfparse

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

### **3 Methodology**


**3.1** **Train,** **validation,** **and** **test** **sets**


We name the sets by their role in the search. In Section 6, the synthetic validation data can come
from a different distribution than the real test data.


  - **Train** **set** _T_ **.** We use this set to fit the initial model and the parameters of each proposed
model. For the rule model (Appendix A.4), we fit the initial rules on _T_ and then change
individual rules directly.


  - **Validation** **set** _Vk_ **.** In round _k_, we score the current model and the candidate on the same
examples. Under the basic update rule, the candidate replaces the current model only if its
validation accuracy is strictly higher. A benchmark whose feedback is used to change the
model plays this role, even if it was originally meant as a test set.


  - **Test** **set** _A_ **.** We use this independent set to estimate how well each saved model generalizes,
and we compute test accuracy only after the selection loop. The proposer never sees test
examples, labels, or scores. For the rule model we use exact population accuracy instead of
an empirical test score.


A fixed search uses the same validation set every round. We call that set _B_ if it is the benchmark
and _V_ if it is a separate fixed set. A rotating search goes through a pool of batches in turn, and
a fresh search draws a new batch in each round. We use the terms fresh batches and new batches
interchangeably. For the Transformer tasks, the simulator draws independent batches. For real


3

![](../images/source-p4-1.png)











Figure 1: Validation accuracy decides which model goes on to the next round. We evaluate saved
models on the independent test set after the selection loop.


feedback on BANKING77, we draw disjoint batches from the development partition. In each paired
run, all searches share the train set, starting model and independent test set. Whenever we report
a common benchmark score, all selected models are scored on the same _B_ .

We compare aggregate feedback (accuracy only) with example-level feedback, which also shows
labeled validation examples. At a fixed batch size, all schedules score the same number of examples
per round, but the number of distinct labeled examples used in a run depends on the schedule. For
whole-pool comparisons and periodic real checks, we report the budgets separately.


**3.2** **The** **validation–test** **gap**


Let _mk_ be the selected model after round _k_, and write Acc( _m, D_ ) for the fraction of examples in
set _D_ classified correctly. We define the signed validation–test gap for that model as


_Gk_ = Acc( _mk, Vk_ ) _−_ Acc( _mk, A_ ) _._


A positive gap means validation accuracy exceeds independent test accuracy. For example, 86%
validation accuracy and 79% test accuracy give a gap of 7 percentage points. We report the mean
gap over replicates and compare both accuracies over the rounds. This shows whether a growing
gap comes from higher validation accuracy, lower test accuracy, or both. Even the fresh schedule
can have a positive gap, because the same batch is used both to select and to score the winner of
the current round.

When schedules use different validation batches, we also score each selected model on the same
fixed benchmark _B_ and compute the common-benchmark gap


_G_ _[B]_ _k_ [= Acc(] _[m][k][, B]_ [)] _[ −]_ [Acc(] _[m][k][, A]_ [)] _[.]_



In the 256-round and BANKING77 comparisons, the fixed search uses _B_ for selection. During
selection, the fresh search sees neither examples nor scores from _B_ . After the loop, we score both
searches on _B_ . _Gk_ uses the validation batch that selected the model, and _G_ _[B]_ _k_ [uses] [the] [same]



searches on _B_ . _Gk_ uses the validation batch that selected the model, and _G_ _[B]_ _k_ [uses] [the] [same]

benchmark for both searches. For BANKING77 we also compute, within each run, the mean gap
over the first _K_ rounds, _K_ _[−]_ [1][ ∑︁] _[K]_ _[G][B]_ [,] [and] [then] [compare] [schedules] [using] [this] [value.]




_[K]_ _k_ =1 _[G]_ _k_ _[B]_




_[B]_ _k_ [,] [and] [then] [compare] [schedules] [using] [this] [value.]



**3.3** **Benchmark** **gain** **relative** **to** **direct** **fitting**


As a reference for the benchmark gain obtained by selection, we fit a model directly on _B_ . On the
same benchmark _B_, let _S_ 0 be the accuracy of the initial model trained on _T_ and _Sk_ the accuracy


4

of the model selected after _k_ rounds. Let _S∗_ be the accuracy of the model trained directly on _B_ .
The direct-fit gain is _S∗_ _−_ _S_ 0. We report the share of that gain recovered by selection,



_Rk_ = _[S][k][ −]_ _[S]_ [0]

_S∗_ _−_ _S_ 0



_,_



using means over paired replicates. We do not average per-replicate ratios, because they are unstable
for small denominators and undefined when the direct-fit gain is zero. For example, if the scores
on _B_ are 60% initially, 70% after _k_ rounds, and 75% after direct fitting, selection recovers 10 _/_ 15,
or two thirds, of the direct-fit gain. The ratio is unstable when the mean direct-fit gain is small,
so we also report the raw accuracies. Outside the rule model, the direct-fit score depends on the
fitting procedure and can be exceeded. Test accuracy, reported separately, shows how much of the
benchmark improvement carries over to new data.


**3.4** **Why** **reuse** **can** **inflate** **the** **score**


Suppose the loop always selects on _B_ and accepts a candidate _ck_ only when it scores higher than
the current model. If _sk_ is the benchmark score of the selected model, then


_sk_ = max _{sk−_ 1 _,_ Acc( _ck, B_ ) _}._


Hence, after any number of rounds, the selected model has the highest score on _B_ among the
starting model and all candidates tried so far. This holds even when earlier feedback influences
which candidates are tried. The score increases when a candidate is accepted and does not change
otherwise. The update rule needs only one bit: whether the candidate scored higher. If _B_ was
meant as a test set, this bit passes information about the test examples into model selection, even
when the labels and numerical scores are hidden.

For a candidate list fixed independently of the validation sample, suppose each empirical accuracy _p_ ˆ _j_ is unbiased for its population accuracy _pj_ . If _J_ maximizes _p_ ˆ _j_, then E[ˆ _pJ_ ] = E[max _j_ _p_ ˆ _j_ ] _≥_
max _j pj_ _≥_ E[ _pJ_ ]. Under these assumptions, selection therefore gives a nonnegative expected difference between validation and population accuracy. Appendix A.4 gives an exact calculation for the
rule model, whose rules can be edited directly.

### **4 How benchmark overfitting develops**


**4.1** **Can** **the** **benchmark** **score** **rise** **without** **a** **better** **model?**


In each round, we train a candidate on _T_ and keep it if it beats the current model on the validation
batch. We compare selection on a frozen benchmark _B_ with selection on new batches. Both searches
are evaluated on _B_ and on the independent test set _A_ .


5

![](../images/source-p6-1.png)







Structured labels


85


80


75


70

0 64 128 192 256

Selection round



65


60


55


50



Random labels


0 64 128 192 256

Selection round



![](../images/source-p6-2.png)

![](../images/source-p6-3.png)

**How** **models** **are** **selected** **Where** **models** **are** **scored**
Same validation batch Frozen benchmark
New validation batch each round Independent test set


Figure 2: Mean Transformer accuracy over 256 rounds for 64 paired runs with 32 examples per
batch. Blue selects on the same batch, orange on a new batch each round. Solid lines score both
searches on the frozen benchmark, dashed lines on the independent test set. The dotted line marks
50% chance accuracy.


With labels assigned by independent fair coin flips, expected accuracy on new examples is 50%.
Accuracy on the reused benchmark rises from 48.93% to 57.13% after eight rounds, 60.35% after
32, and 64.26% after 256. Test accuracy ends at 49.85% (Figure 2, right). With new batches, the
search ends at 50.24% on the benchmark and 49.85% on the test set.


Examples per set Labels Gap added by reuse (pp) 95% interval (pp)


32 Random 14.02 12.01 to 16.02
32 Structured 10.21 8.54 to 11.87
128 Random 8.26 7.30 to 9.23
128 Structured 4.12 3.46 to 4.78


Table 1: Effect of reuse after 256 rounds. **Examples** **per** **set** is the size of both the train set and
each validation batch. **Gap** **added** **by** **reuse** is how much reuse increases benchmark minus test
accuracy, in percentage points (pp), with paired _t_ -intervals over 64 runs. Random labels are coin
flips. Structured labels mostly follow an input rule.


Larger train sets and validation batches make the effect smaller (Table 1). As with a repeated
exam, the score on a reused benchmark can rise while performance on new examples stays the same.


**4.2** **Do** **the** **proposals** **have** **to** **adapt** **to** **the** **scores?**


We use TF–IDF and logistic regression to classify six BANKING77 intents [23]. Each proposal
changes a text feature or a classifier setting. One policy fixes the candidate list before scoring. The
other edits the current winner. A candidate is kept only if it scores higher on the 12 validation
examples of the current round. Across 32 rounds, reuse needs 12 distinct labeled examples and new
batches need 384.


6

Candidate proposals Validation batch Benchmark (%) Test (%) Gap (pp)


List set in advance Same each round 90.36 85.35 5.01
List set in advance New each round 84.44 86.01 -1.57
Adaptive Same each round 89.32 85.18 4.15
Adaptive New each round 83.66 85.95 -2.29


Table 2: BANKING77 results after 32 rounds over 128 paired runs. The list set in advance fixes all
candidates before scoring. Adaptive proposals change the current winner. Selection uses the same
12 examples or 12 new ones per round. **Benchmark** scores all models on _B_ . **Test** scores them
on the independent test set. **Gap** is benchmark minus test accuracy in percentage points (pp),
computed before rounding.


When the list is set in advance, reuse adds 6.58 points to the gap and lowers test accuracy
by 0.66 points (paired 95% interval from _−_ 1 _._ 01 to _−_ 0 _._ 30). With adaptive proposals, reuse adds
6.44 points. The difference between the two reuse effects is _−_ 0 _._ 14 points (paired 95% interval from

_−_ 1 _._ 49 to 1 _._ 21). Although the number of rounds is the same, the two proposal policies try different
numbers of configurations (Appendix A.2).



Candidates chosen in advance


90


85


80
0 8 16 24 32

Selection round



Adaptive proposals


90


85


80
0 8 16 24 32

Selection round



![](../images/source-p7-1.png)

![](../images/source-p7-2.png)

**How** **models** **are** **selected** **Where** **models** **are** **scored**
Same validation batch Frozen benchmark
New validation batch each round Independent test set


Figure 3: BANKING77 accuracy over 32 rounds, averaged over 128 paired runs. The left panel sets
all candidates in advance. In the right panel, proposals change the current winner. Blue reuses 12
examples. Orange draws 12 new ones per round. Solid and dashed lines score models on the same
benchmark and the independent test set, respectively.


Thus, the benchmark can inflate the winner’s score even if developers plan all their submissions in
advance. In our experiment, one bit per comparison (whether the candidate beat the current model)
is enough to produce the same sequence of model choices. How much adapting the submissions adds
to this effect remains uncertain.


**4.3** **How** **close** **does** **selection** **get** **to** **training** **on** **the** **benchmark?**


As a reference, we use a Transformer trained directly on the benchmark with the same search
budget. One search trains and selects on _B_ . The other two train on _T_ and select either on _B_ or
on a new validation batch in each round. All three use the same number of proposals and training
examples and start from the same architecture and initialization seed.


7

Model or selection schedule On _B_ (%) Test (%)



Share of direct-fit

gain (%)



Starting model trained on _T_ 73.24 72.36 0.0
Train on _T_, select on _B_ each round 81.35 75.12 30.3
Train on _T_, select on a new batch each round 75.52 75.04 8.5
Train and select on _B_ 100.00 72.16 100.0


Table 3: Transformer results after 64 rounds, using 64 training examples, 64 examples per validation
batch, and 200 optimizer steps per model. The starting model is the common baseline for the two
schedules trained on _T_ . **On** _B_ and **Test** report accuracy on the frozen benchmark and independent
test set. **Share** **of** **direct-fit** **gain** is the benchmark improvement over the starting model divided
by the gain achieved by the direct-fit run.


Compared with new batches, reusing _B_ for selection adds 5.83 points on _B_ (paired 95% interval
from 4.65 to 7.01) and 0.08 points on the independent test set ( _−_ 0 _._ 83 to 0 _._ 99). For comparison,
the model trained on _T_ starts at 73.24% on _B_ . Fitting the same initial architecture on _B_ reaches
99.54%, and the direct-fit search ends at 100%. Relative to this reference gain of 26.76 points,
selection on _B_ recovers 8 _._ 11 _/_ 26 _._ 76 _≈_ 30 _._ 3%. With new batches, the share is 8.5%. Appendix A.3
gives the other settings. Benchmark scores alone can thus recover part of the gain from training on
the benchmark labels, but this gain does not carry over to new examples.


**4.4** **What** **changes** **when** **the** **developer** **sees** **public** **test** **scores?**


We study how a language-model agent chooses classifiers when it sees public test results. The agent
writes classifier code, receives scores for completed experiments, and chooses a final model. Both
versions see the validation accuracy of each completed experiment. One also sees the accuracy on
a frozen public test set. The agent can use all scores it receives to design the next experiment and
choose the final model.

We run Qwen3.8-27B [29] on five text classification tasks, with 32 paired runs per task and a
common comparison at round 16. Within each run, both versions use the same starting model,
a train set of 144 examples, a separate validation set of 48 examples, and a public test set of 48
examples. The validation and public test sets do not change during the search. The evaluator fits
each proposed pipeline on the train set. It reports aggregate scores and withholds the individual
validation and test examples and labels. We score each chosen model on the same independent
private test set after the loop.

The agent writes a Python expression that can combine word and character features and change
the classifier. If a proposal repeats a pipeline or cannot be fitted, the agent can try up to four
more times in that round. Appendix A.5 describes the retry and selection procedures and gives the
24-round comparison with Qwen2.5-3B-Instruct on BANKING77 and AG News.
On all five tasks, public accuracy goes up when the agent sees the public test score. The public–
private gap widens by 2.60 to 8.51 points on four tasks, with the largest increases on SST-2 and
TweetEval Emotion (Figure 4). On CLINC150 Travel, public accuracy increases by 1.76 points and
private accuracy by 1.84 points. The estimated change in the gap is _−_ 0 _._ 08 points.


8

Task Public test (pp) Private test (pp) Gap (pp)


BANKING77 +3 _._ 91 [2 _._ 60, 5 _._ 21] _−_ 0 _._ 47 [ _−_ 1 _._ 36, 0 _._ 43] +4 _._ 38 [2 _._ 79, 5 _._ 96]
AG News +4 _._ 17 [1 _._ 82, 6 _._ 51] +1 _._ 57 [0 _._ 71, 2 _._ 43] +2 _._ 60 [0 _._ 60, 4 _._ 59]
SST-2 +7 _._ 36 [5 _._ 29, 9 _._ 42] _−_ 0 _._ 17 [ _−_ 1 _._ 48, 1 _._ 13] +7 _._ 53 [5 _._ 17, 9 _._ 89]
TweetEval Emotion +7 _._ 62 [5 _._ 24, 9 _._ 99] _−_ 0 _._ 89 [ _−_ 2 _._ 14, 0 _._ 35] +8 _._ 51 [5 _._ 90, 11 _._ 12]
CLINC150 Travel +1 _._ 76 [0 _._ 97, 2 _._ 55] +1 _._ 84 [0 _._ 63, 3 _._ 05] _−_ 0 _._ 08 [ _−_ 1 _._ 06, 0 _._ 90]


Table 4: Effect of showing public test scores to Qwen3.8-27B after 16 rounds. Each entry subtracts
the result when only validation scores are shown from the result when validation and public test
scores are shown. **Public** **test** scores both chosen models on the same frozen public test set.
**Private** **test** scores both on the same independent test set. The **gap** is public minus private test
accuracy. A positive gap change means that showing the public score widens the gap. Changes are
in percentage points (pp), with pointwise paired 95% _t_ -intervals over 32 runs per task.


5


0


0 4 8 16

Proposal round


TweetEval Emotion CLINC150 Travel


Figure 4: Change in the public–private gap when the code-writing agent sees the public test score.
Each point subtracts the gap when only the validation score is shown from the gap when both scores
are shown. Round zero compares the shared starting model with itself. Table 4 gives intervals for
the final checkpoint.

### **5 Stricter updates on a fixed benchmark**


Can we limit benchmark overfitting if we have only one small labeled validation set? We keep the
12-example BANKING77 benchmark from Section 4.2 and change the rule for replacing the current
model. The adaptive proposer edits the model selected in the previous round. We measure how a
stricter replacement rule changes the benchmark–test gap, the independent test accuracy and the
number of updates.


**5.1** **When** **does** **the** **benchmark** **trigger** **an** **update?**


With exact scores, a candidate replaces the current model whenever it gets more benchmark examples right. We also test the paired rule from Ladder [30]. On each example, the candidate can fix an
error, introduce one, or leave correctness unchanged. Ladder accepts the candidate and releases its


9



![](../images/source-p9-1.png)

score when the average gain exceeds one standard error of these paired changes. After a rejection,
the model and the reported score stay the same.

On 12 examples, one extra correct prediction raises accuracy by 8.33 percentage points. The
paired rule requires at least two net corrections. Suppose the current model gets nine examples
right. A candidate that fixes two errors and keeps all nine correct predictions passes the rule. A
candidate that fixes three errors and introduces one also gets 11 out of 12 right. Because of its
wins and losses, the standard error is larger, and the candidate fails the rule. The update threshold
therefore depends on the standard error. The confidence intervals reported below are computed
separately, across runs.

We use the same train set, starting model, and independent test set as in Section 4.2. There are
128 paired runs with 32 proposals each. We repeat the comparison with a list set in advance and
with proposals that edit the current winner. Both fixed methods use 12 labeled validation examples.
The new-batch comparison uses 12 per round and 384 in total. After the loop, we score all selected
models on the same benchmark _B_ and on the 240-example test set _A_ .


**5.2** **Less** **score** **inflation,** **fewer** **model** **updates**


With adaptive proposals, Ladder reduces the mean benchmark–test gap by 4.37 percentage points
relative to exact scores (paired 95% interval from 3.40 to 5.33). This is mostly due to the benchmark
score, which drops by 4.43 points. Independent test accuracy changes by _−_ 0 _._ 06 points (interval from

_−_ 0 _._ 32 to 0 _._ 19). With a list set in advance, the gap shrinks by 3.91 points (3.15 to 4.68) and test
accuracy changes by _−_ 0 _._ 12 points ( _−_ 0 _._ 35 to 0 _._ 10). These paired intervals describe variation across
runs on the same task and test set.



Absolute
gap (pp)



Test

(%)



Gap
(pp)



Accepted

updates



Benchmark

(%)



Validation feedback



Validation

examples



Starting model (round 0) 0 81.51 84.91 -3.40 8.90 0.00


_Candidate_ _list_ _set_ _in_ _advance_
Fixed, exact scores 12 90.36 85.35 5.01 8.61 0.93
Fixed, Ladder 12 86.33 85.23 1.10 7.33 0.26
New real batches 384 84.44 86.01 -1.57 8.88 6.35


_Adaptive_ _proposals_
Fixed, exact scores 12 89.32 85.18 4.15 8.68 0.81
Fixed, Ladder 12 84.90 85.11 -0.22 7.41 0.18
New real batches 384 83.66 85.95 -2.29 8.34 5.27


Table 5: BANKING77 means over 128 paired runs. The first row gives the shared starting model
and the other rows show results after 32 rounds. Both fixed searches use the same batch: **exact**
**scores** accepts any improvement and **Ladder** uses the paired rule. The last row of each group uses
12 new examples per round. Validation examples counts distinct labeled records used in the search.
We score every model on _B_ and _A_ and average the signed and absolute differences across runs, in
percentage points (pp). **Accepted** **updates** is the mean number of model replacements per run.


The signed gap can be close to zero when positive and negative errors cancel out across runs, so
we also look at the absolute gap. With adaptive proposals, the mean absolute gap falls from 8.68 to
7.41 points under Ladder (Table 5). Ladder leaves the starting model in place in 106 of 128 adaptive
runs, compared with 48 under exact scores (Figure 5). In 40 runs, the starting model already gets
at least 11 examples right, so it has no room for the two net corrections Ladder requires. With new


10

real batches, every adaptive run accepts at least one update, and final test accuracy is 0.84 points
higher than with Ladder (paired 95% interval from 0.46 to 1.22).



4


2


0


_−_ 2


_−_ 4



![](../images/source-p11-1.png)

0 8 16 24 32

Selection round



100


75


50


25


0
0 8 16 24 32

Selection round



![](../images/source-p11-2.png)

Fixed, exact scores Fixed, Ladder New real batches


Figure 5: Adaptive BANKING77 searches over 32 rounds. The left panel shows mean accuracy
on the common fixed benchmark minus independent test accuracy, in percentage points (pp). The
dotted horizontal line marks zero. The right panel shows the percentage of the 128 paired runs
that have accepted at least one update by each round. Exact scores and Ladder both use the same
12 validation examples. New real batches use 12 different examples per round. Round zero is the
shared starting model.


A simpler rule that requires two net corrections makes the same acceptance decisions as paired
Ladder throughout the adaptive runs. With the candidate list set in advance, the two rules differ
by less than 0.01 points in mean test accuracy. A proposer that uses the released scores directly
would let us test score disclosure separately from the replacement rule.

### **6 Refreshing validation data**


Section 5 kept the validation examples fixed and changed which improvements could trigger an
update. Here we vary the validation data used for selection. We first ask whether a separate fixed
validation set is needed when labeled examples are easy to generate. Then we compare rotation
over a finite pool with generating new examples. Independent test accuracy measures how well the
resulting choices transfer to new data.

Even with fresh batches, the chosen model can look better on the batch that selected it. A new
batch each round limits how much the search can gain by selecting models on the same examples
repeatedly. For a task with a reliable sampler from the target distribution, consider a model selected
using all batches up to round _k_ . If the next batch is drawn independently and we score that model
before making any further choice, its expected accuracy on the batch equals its target-population
accuracy. The next batch can therefore serve as a test set drawn on demand, even after an adaptive
search.


11

**6.1** **Can** **fresh** **batches** **replace** **a** **fixed** **validation** **set?**


In the structured Transformer task, four searches train on the same train set and compare candidates
on 64 examples per round. The reference search selects on a separate fixed validation set _V_ . The
other searches select on the train set _T_, the frozen benchmark _B_, or a new simulator batch each
round. The same simulator draws the independent test set _A_ . We evaluate all four searches on _B_
and _A_ after 64 rounds.


Source used for selection Examples used On _B_ (%) Test (%) Test change (pp)


Separate fixed validation set _V_ 64 76.37 76.21 Reference
New simulator batch each round 4,096 76.73 76.01 _−_ 0 _._ 20 [ _−_ 1 _._ 06, 0 _._ 66]
Frozen benchmark _B_ 64 81.64 75.98 _−_ 0 _._ 23 [ _−_ 1 _._ 08, 0 _._ 62]
Train set _T_ 64 71.81 71.93 _−_ 4 _._ 28 [ _−_ 5 _._ 40, _−_ 3 _._ 16]


Table 6: Structured Transformer task after 64 rounds over 48 paired runs. The reference selects
on a fixed _V_ separate from _T_, _B_, and _A_ . Each other row uses the named source. **Examples**
**used** counts distinct labeled draws that enter selection. All labels come from the simulator. **On**
_B_ and **Test** give accuracy on the shared benchmark and separate test set. **Test** **change** subtracts
reference test accuracy in percentage points (pp), with paired 95% _t_ -intervals in brackets.


With new batches, test accuracy is 76.01%, close to the 76.21% of the reference. Using _B_ for
selection raises its own score by 5.27 points (paired 95% interval from 4.09 to 6.46), with little
change on _A_ . Selecting on the train set _T_ lowers test accuracy by 4.28 points relative to selection
on _V_ . Appendix B.1 gives the sampling and cost details.

The interval describes the uncertainty of this difference, but it does not show that the two
schedules are equivalent. Showing practical equivalence would require a margin, set in advance, for
an acceptable change in test accuracy.


**6.2** **Does** **rotation** **prevent** **overfitting** **to** **a** **finite** **pool?**


The Transformer gets a pool of four disjoint batches, each with 32 examples. One search always
uses the first batch. Another visits each batch in order and returns to the first in round five. A
third draws 32 examples without replacement within each round, so examples can reappear in later
rounds. A comparison outside the pool draws a new simulator batch each round. All methods score
the same number of examples per round. Unlike the finite schedules, the new-batch search keeps
getting unseen examples after the pool has been used up.



Test

(%)



First batch

(%)



Whole pool

(%)



Pool–test

gap (pp)



Validation schedule



Examples

used



Fixed first batch 32 80.53 74.24 72.43 1.80
Rotate through batches 128 74.93 74.40 71.88 2.52
Resample from the pool 128 75.85 75.55 72.13 3.42
New simulator batches 2,048 70.77 71.09 71.27 -0.18


Table 7: Structured Transformer task with a 128-example pool after 64 rounds over 48 paired runs.
Fixed reuses its first batch, rotation cycles through four batches, and resampling draws a subset
of the pool each round. The simulator draws outside the pool. **Examples** **used** counts distinct
labeled draws used for selection. The accuracy columns score all selected models on the first batch,
the whole pool, and the independent test set, respectively. **Pool–test** **gap** subtracts test accuracy
from whole-pool accuracy in percentage points (pp).


12

When rotation comes back to the first batch for the first time, its first-batch gap rises from _−_ 0 _._ 07
to 2 _._ 28 points (Figure 6). At round 64, both rotation and resampling have a smaller gap on that
batch than fixed reuse. In this 128-example pool, resampling adds 1.62 points to the whole-pool
gap (paired 95% interval from 0.66 to 2.57) and changes test accuracy by _−_ 0 _._ 30 points ( _−_ 1 _._ 35 to
0 _._ 75). At the other pool sizes the observed whole-pool gap changes are smaller, with intervals that
include zero (Appendix B.2). A smaller gap on the first batch can therefore come with a larger gap
on the pool as a whole.



8


6


4


2


0



First batch vs. independent test


0 16 32 48 64

Selection round



8


6


4


2


0



Whole pool vs. independent test


0 16 32 48 64

Selection round



![](../images/source-p13-1.png)

![](../images/source-p13-2.png)

Fixed first batch Rotate through batches
Resample from the pool New simulator batches


Figure 6: Accuracy gaps over the same runs as Table 7. The left panel subtracts independent test
accuracy from accuracy on the first batch. The right panel subtracts it from accuracy on the whole
validation pool. Markers show measured checkpoints. The vertical dotted line marks round five,
when rotation first comes back to the first batch.


**6.3** **Does** **refreshing** **generated** **batches** **reduce** **overfitting?**


We compare four ways to provide validation feedback. For each of two sources, real or generated,
the search either reuses the first batch or gets a new batch of the same size each round. For a given
source, the fixed and fresh searches start from the same batch. Within each run, all four searches
share the train set, starting model, and proposal budget. The search proposes random changes to
the current classifier and keeps a candidate if it scores higher on that round’s batch.

We run this comparison on five text tasks and two tabular datasets. For text, Qwen2.5-3BInstruct writes examples from label definitions and sampled contexts. We fit TF–IDF and logistic
regression classifiers on 144 real examples and run 32 rounds with batches of 12. For the tabular
datasets, we fit decision trees and generate examples by same-class interpolation, as in SMOTE [21].
We run 16 rounds with batches of eight examples on WDBC and four on Wine. After selection, we
score each model on the first real and first synthetic validation batches and on separate real and
synthetic test sets. Appendix B.3 gives dataset details and test accuracies for all four searches.


13

Real gap
change (pp)



Real test change
(synthetic feedback, pp)



Task Runs



Synthetic gap

change (pp)



_Text_ _generated_ _by_ _Qwen_
BANKING77 32 _−_ 8 _._ 85 [ _−_ 11 _._ 62, _−_ 6 _._ 09] _−_ 5 _._ 47 [ _−_ 8 _._ 05, _−_ 2 _._ 89] +0 _._ 76 [0 _._ 09, 1 _._ 43]
AG News 32 _−_ 7 _._ 11 [ _−_ 10 _._ 42, _−_ 3 _._ 80] _−_ 9 _._ 35 [ _−_ 12 _._ 49, _−_ 6 _._ 21] +1 _._ 49 [0 _._ 50, 2 _._ 48]
SST-2 48 _−_ 8 _._ 85 [ _−_ 11 _._ 87, _−_ 5 _._ 84] _−_ 12 _._ 29 [ _−_ 15 _._ 45, _−_ 9 _._ 13] +0 _._ 32 [ _−_ 0 _._ 18, 0 _._ 82]
CLINC150 Travel 48 _−_ 7 _._ 80 [ _−_ 10 _._ 28, _−_ 5 _._ 33] _−_ 0 _._ 94 [ _−_ 1 _._ 88, 0 _._ 01] +0 _._ 31 [ _−_ 0 _._ 09, 0 _._ 72]
TweetEval Emotion 48 _−_ 10 _._ 26 [ _−_ 13 _._ 49, _−_ 7 _._ 03] _−_ 14 _._ 12 [ _−_ 17 _._ 19, _−_ 11 _._ 04] +1 _._ 15 [0 _._ 11, 2 _._ 20]


_Tabular_ _examples_ _generated_ _by_ _interpolation_
WDBC 128 _−_ 3 _._ 40 [ _−_ 4 _._ 54, _−_ 2 _._ 26] _−_ 4 _._ 55 [ _−_ 5 _._ 83, _−_ 3 _._ 27] +0 _._ 05 [ _−_ 0 _._ 26, 0 _._ 35]
Wine 128 _−_ 4 _._ 90 [ _−_ 6 _._ 66, _−_ 3 _._ 15] _−_ 9 _._ 18 [ _−_ 11 _._ 88, _−_ 6 _._ 48] 0 _._ 00 [ _−_ 0 _._ 97, 0 _._ 97]


Table 8: Fresh minus fixed results for each source of validation data. Each gap is first-batch accuracy
minus accuracy on a separate test set from the same source. The synthetic and real gap changes
compare the two searches that select on generated and on real examples, respectively. Negative
values mean a smaller gap with fresh batches. The last column compares the two synthetic searches
on the independent real test set. Each pair uses the same first batch and test set. WDBC stands
for Wisconsin Diagnostic Breast Cancer. Values are in percentage points (pp) with pointwise paired
95% _t_ -intervals.


Using a new synthetic batch each round lowers the synthetic gap by 7.11 to 10.26 points on the
text tasks and by 3.40 to 4.90 points on the tabular tasks. On the text tasks, most of this difference
comes from lower accuracy on the first batch when it is used only once. On TweetEval Emotion, for
example, refreshing lowers accuracy on the first generated batch by 7.81 points and raises accuracy
on the separate generated test set by 2.45 points.

Real test accuracy increases by 0.76 points on BANKING77, 1.49 on AG News, and 1.15 on
TweetEval Emotion, and the paired intervals for these three tasks are above zero. On the other
four tasks, the intervals include zero. The paired comparisons with fresh real batches also show
small test differences, with point estimates between _−_ 0 _._ 41 and +1 _._ 03 points across the seven tasks
(Table 18).


**6.4** **Does** **refreshing** **help** **when** **an** **agent** **writes** **the** **code?**


Section 4.4 showed what happens when Qwen3.8-27B sees a score from a frozen real public test.
Now we give the same code-writing agent an extra score in two different ways. Both versions see
results from the same fixed real validation set. They also see a score on a class-balanced batch of
48 synthetic examples, written by Qwen2.5-3B-Instruct. Both start with the same synthetic batch.
The fixed version keeps using it, while the fresh version gets a disjoint batch in every later round.

On each of the five text tasks, we run 32 paired searches for 16 rounds. We keep the train
sets, real validation sets, starting classifiers, code interface, retry rule, and private real test sets
from Section 4.4. For each synthetic batch, the agent also sees how the starting classifier scored on
those same examples. This gives the agent a reference when batches differ in difficulty. We score
each selected model on the common first synthetic batch, a separate 240-example test set from the
same generator, and the private real test set. Appendix B.4 describes how we sample the generated
examples.

Fresh batches reduce the synthetic gap on all five tasks, by 2.17 to 4.24 points after 16 rounds
(Figure 7). The reduction comes mostly from lower accuracy on the first batch. Accuracy on the
independent synthetic test also falls on BANKING77 and CLINC150 Travel. For all five tasks, the
confidence interval for the change in real test accuracy includes zero.


14

Independent
synthetic test (pp)



Independent
real test (pp)



Synthetic

gap (pp)



Task



First synthetic

batch (pp)



BANKING77 _−_ 4 _._ 10 [ _−_ 5 _._ 69, _−_ 2 _._ 51] _−_ 1 _._ 93 [ _−_ 3 _._ 13, _−_ 0 _._ 72] +0 _._ 03 [ _−_ 0 _._ 76, 0 _._ 81] _−_ 2 _._ 17 [ _−_ 3 _._ 42, _−_ 0 _._ 93]
AG News _−_ 5 _._ 34 [ _−_ 7 _._ 26, _−_ 3 _._ 42] _−_ 1 _._ 09 [ _−_ 2 _._ 37, 0 _._ 18] _−_ 0 _._ 36 [ _−_ 1 _._ 29, 0 _._ 58] _−_ 4 _._ 24 [ _−_ 6 _._ 19, _−_ 2 _._ 30]
SST-2 _−_ 3 _._ 39 [ _−_ 4 _._ 97, _−_ 1 _._ 80] +0 _._ 39 [ _−_ 0 _._ 88, 1 _._ 66] _−_ 0 _._ 48 [ _−_ 1 _._ 26, 0 _._ 29] _−_ 3 _._ 78 [ _−_ 5 _._ 89, _−_ 1 _._ 67]
TweetEval Emotion _−_ 5 _._ 27 [ _−_ 7 _._ 33, _−_ 3 _._ 22] _−_ 1 _._ 20 [ _−_ 2 _._ 88, 0 _._ 48] _−_ 0 _._ 14 [ _−_ 1 _._ 20, 0 _._ 92] _−_ 4 _._ 08 [ _−_ 6 _._ 44, _−_ 1 _._ 71]
CLINC150 Travel _−_ 6 _._ 25 [ _−_ 8 _._ 33, _−_ 4 _._ 17] _−_ 2 _._ 55 [ _−_ 4 _._ 18, _−_ 0 _._ 93] +0 _._ 36 [ _−_ 0 _._ 59, 1 _._ 32] _−_ 3 _._ 70 [ _−_ 5 _._ 51, _−_ 1 _._ 88]


Table 9: Changes after 16 rounds when the code-writing agent sees a new synthetic batch each round
instead of reusing the first batch. All columns subtract the fixed result from the fresh result. **First**
**synthetic** **batch** scores both selected models on the batch shared in round one. The **independent**
**synthetic** **test** contains separate examples from the same generator. The **independent** **real** **test**
uses the held-out real data. The **synthetic** **gap** is first-batch accuracy minus independent synthetic
test accuracy. Negative gap changes mean the first batch gives less of a score advantage over the
independent synthetic test. Entries are in percentage points (pp), with pointwise paired 95% _t_ intervals over 32 runs per task.


0


_−_ 2


_−_ 4


0 4 8 16

Proposal round


TweetEval Emotion CLINC150 Travel


Figure 7: Change in the synthetic gap when the code-writing agent receives a new batch each
round. Each point subtracts the gap with a fixed batch from the gap with fresh batches. The gap is
accuracy on the common first batch minus accuracy on the independent synthetic test set. Round
zero compares the shared starting model with itself. Table 9 gives intervals for the final checkpoint.


**6.5** **Can** **interpolated** **batches** **replace** **real** **feedback?**


In a separate experiment on decision trees for Wisconsin Diagnostic Breast Cancer and Wine [20, 22],
we interpolate between nearby records of the same class, following SMOTE [21]. We compare these
batches with scoring on the whole real validation pool. In addition, we test periodic checks on real
batches set aside for this purpose. At a check, the search returns to the last model confirmed on
real data if the current model cannot beat it.


15



![](../images/source-p15-1.png)

Normal generator Restricted generator


Validation schedule Rounds WDBC (%) Wine (%) WDBC (%) Wine (%)


Whole real pool 8 92.70 89.10 92.70 89.10
Interpolated batches 64 92.34 88.91 92.54 88.43
Real check every 16 rounds 64 92.42 88.34 92.19 88.71
Real check every 32 rounds 64 92.49 88.36 92.50 87.93


Table 10: Independent test accuracy for decision trees over 128 paired splits per dataset. **WDBC** is
Wisconsin Diagnostic Breast Cancer. **Whole real pool** reuses all validation records. **Interpolated**
**batches** generates new examples each round. **Real** **check** uses a reserved real batch every 16 or 32
rounds and interpolation otherwise. The normal generator uses all its source records. The restricted
generator keeps each source record in one subgroup with probability 0.15. Eight whole-pool rounds
score as many examples as 64 small-batch rounds.


With restricted generation, interpolation changes test accuracy relative to the whole real pool
by _−_ 0 _._ 16 points on WDBC (paired 95% interval from _−_ 0 _._ 55 to 0 _._ 23) and _−_ 0 _._ 67 on Wine ( _−_ 1 _._ 66 to
0 _._ 32). Both schedules score the same total number of examples over different numbers of rounds.
In the hybrid schedules, each real check takes the place of one proposal and uses examples set
aside from the interpolation pool. The comparison therefore measures the combined effect of these
choices. See Appendix B.5 for details.


**6.6** **Does** **more** **diverse** **generated** **text** **help** **on** **real** **data?**


For BANKING77, we generate new validation messages for six intents. In a pilot, selecting on
Qwen-generated scenarios changes accuracy on a separate set of Qwen messages by 2.28 points
and on the real test set by _−_ 0 _._ 16 points. Both changes are relative to the starting model. Their
difference is 2.44 points (paired 95% interval from _−_ 0 _._ 65 to 5 _._ 53). We recompute real test scores
on a shared subset with exact text matches removed. Appendix B.6 gives the overlap checks and
additional comparisons.

We then generate 12 messages per round, two per intent, using panels of one, two, four, or eight
language models. Over 16 rounds each panel supplies 192 prompted labels, while the new-real-batch
comparison uses 192 labeled development examples. Appendix B.8 describes a separate setup in
which Qwen proposes classifier edits.


16

75


70


65


60



Lexical diversity


1 2 4 8

Generators



2


0



Independent real test


1 2 4 8

Generators



![](../images/source-p17-1.png)

![](../images/source-p17-2.png)

Mean and 95% interval No change vs. one generator


Figure 8: BANKING77 after 16 rounds over 12 paired runs. Each larger panel keeps the previous
generators and adds new ones. The left panel divides the number of different three-word sequences
by the total number of their occurrences. The right panel subtracts real test accuracy with one
generator from test accuracy with each panel on the same split, in percentage points (pp). Error
bars are pointwise 95% _t_ -intervals across runs.


From one to eight generators, the share of distinct three-word sequences rises from 60.24% to
72.77%. Mean BGE-M3 cosine similarity within each intent falls from 0.806 to 0.730, indicating
more varied messages [31]. Real test accuracy rises from 84.48% to 85.52%, a change of 1.04 points
(paired 95% interval from _−_ 0 _._ 18 to 2 _._ 26). The difference between eight generators and new real
batches is 0.42 points ( _−_ 0 _._ 43 to 1 _._ 26). The number and identities of the generators change together.


**6.7** **Do** **people** **agree** **with** **the** **generated** **labels?**


Four annotators rated 120 messages from the generator-count experiment. Each message was rated
by two of them independently. They saw the English message and six intent definitions and could
choose Other or Unclear and flag ambiguity. They did not see the prompted label or the
generator panel.


Generators Raters agree Matches prompt Flagged ambiguous


1 25/30 (83.3%) 50/60 (83.3%) 12/30 (40.0%)
2 26/30 (86.7%) 55/60 (91.7%) 7/30 (23.3%)
4 25/30 (83.3%) 53/60 (88.3%) 7/30 (23.3%)
8 28/30 (93.3%) 51/60 (85.0%) 7/30 (23.3%)


All 104/120 (86.7%) 209/240 (87.1%) 33/120 (27.5%)


Table 11: Blinded human ratings of generated BANKING77 messages. **Generators** is the number
of models in the panel. **Raters** **agree** counts messages where both annotators choose the same
label. **Matches** **prompt** counts individual ratings that match the intent given to the generator.
Each message has two ratings. **Flagged** **ambiguous** counts messages that either annotator marked
as ambiguous.


Both annotators match the prompted intent on 98 messages, and neither matches it on nine.
Agreement between raters is highest for the eight-generator panel. In four of its 30 messages, neither


17

rater matches the prompt. Appendix B.7 details the shared assignments and disagreements. These
results apply only to this sample and these annotators.

### **7 Discussion**


The random-label task isolates the effect of selection, because it has no signal at the population level:
any rise in benchmark accuracy comes from fitting the benchmark examples. The BANKING77
search with a fixed candidate list is the simplest case of reuse on real data. The benchmark influences
which model wins even when all candidates are chosen in advance. When Qwen writes the classifier
code, the public scores can also affect what it proposes next. In a separate pilot with a fixed menu,
Qwen kept returning to a few configurations (Appendix B.9). The scores can only steer the search
among the options that the proposer actually tries.

On a finite labeled set, the Ladder rule limits score inflation but can keep a search at its starting
point. Rotation spreads the feedback over more examples, but over time the search can still adapt
to the pool. A generator can supply new examples each round. In the BANKING77 audit, even the
most varied panel supplied some messages that neither annotator assigned to the prompted intent.

The text experiments use small validation batches and an independent test sample from each
task’s official split. Some of these samples are shared between experiments. The paired intervals
show how the differences vary across runs given the test examples. The code-writing agent can use
only a limited set of classifier operations. The observed effects also depend on the test set size, not
only on the search and its feedback.

### **8 Conclusion**


Eight rounds were enough to raise the benchmark score from 48.93% to 57.13% on the random-label
task, with one bit of feedback per round. In the structured task, selecting on the frozen benchmark
raised its own score by 5.27 points relative to selecting on a separate validation set, with little
change on the independent test. Even when the Qwen agent already had validation scores, showing
public test scores widened the public–private gap on four of five tasks.

On a fixed validation set, Ladder limited score inflation at the cost of fewer accepted model
changes. Rotation lowered the gap on the first batch but not on the whole pool.

Fresh synthetic batches reduced the score advantage on the first batch. With random proposals,
drawing fresh synthetic batches instead of reusing the first batch improved real test accuracy on
three of seven tasks. For the code-writing agent, all five intervals for changes in real test accuracy
included zero.

When we can draw and label independent examples from the target distribution, we can use
successive batches for validation and draw a test set after choosing the model. If this new score
leads to another change of the model, the final test needs another fresh draw. When the generator
approximates real data, the final test should use independent real examples.


**Code** **and** **data** **availability.** We will make the experiment code, run configurations, and result
files publicly available upon approval.


18

### **A Benchmark reuse experiments**

**A.1** **Transformer** **task** **and** **256-round** **search**


An input consists of eight tokens drawn uniformly from an alphabet of eight symbols. In the
structured task, the label depends on whether most tokens have a value below four. Ties are broken
by the first token, and 10% of the labels are flipped at random. In the random-label task, each label
is a fair coin flip.

In each round, we randomly change one of the following: Transformer width, depth, learning
rate, dropout or initialization seed. We train each new configuration from scratch for 50 optimizer
steps and reuse the trained model if it is proposed again. We run 64 paired searches per condition.
In one setting the train set and each validation batch contain 32 examples, and in the other they
contain 128. The independent test set contains 4,096 examples in both settings. The fresh-batch
search sees no feedback from _B_ .


**A.2** **BANKING77** **sampling** **and** **paired** **contrasts**


In each of the 128 paired runs, we sample 24 training examples per intent and two examples per
intent for each validation batch. We draw the train set, the benchmark and the 32 fresh batches
without replacement from the development partition. Each round scores two models on 12 examples.
In total, the fixed search needs 12 labeled examples and the fresh search needs 384. All four variants
start from the same model and use the same 240 official test examples, with no normalized duplicates
from the development partition.

To fix the candidate list in advance, we take a random walk over the analyzer, n-gram range,
regularization and term-frequency settings. This list, used by both validation schedules, contains
on average 20.45 distinct candidates. When each proposal edits the current winner, the fixed search
tries 9.69 distinct candidates and the fresh search tries 14.88.


Candidate proposals Round 32 (pp) Mean over rounds 1–32 (pp)


List set in advance 6.58 [5.50, 7.66] 6.09 [5.38, 6.81]
Adaptive proposals 6.44 [5.15, 7.74] 6.22 [5.37, 7.07]


Table 12: BANKING77 benchmark–test gap with fixed batches minus the gap with fresh batches.
The second column gives the difference at round 32. The third averages the round-by-round differences within each run. Values are in percentage points (pp) with paired 95% _t_ -intervals.


**A.3** **Direct-fit** **Transformer** **results** **by** **round** **and** **setting**


Each setting is run 48 times. Within each run, the three searches share an independent test set
of 4,096 examples. They can make the same types of edits and fit each new model for the same
number of optimizer steps. We use the final score of the direct-fit search on _B_ as the reference for
all rounds in that setting.


**A.4** **Additional** **Transformer** **and** **rule-model** **checks**


In this Transformer sweep, we fit each candidate for 50 AdamW steps on 1,024 examples and test
on 4,096 independent examples. The _ϵ_ -greedy proposer uses earlier validation gains to choose which
type of edit to try next. With fixed validation and 96 paired runs per setting, the round-64 gap


19

Train on _T_
Same validation batch



Train on _T_
New batch each round



Direct fit
Train and select on _B_



_n_ Updates Round On _B_ Test Gain share On _B_ Test Gain share On _B_ Test


_Progress_ _over_ _the_ _rounds_

64 200 0 73.24 72.36 0.0 73.24 72.36 0.0 99.54 72.56
64 200 8 78.29 73.79 18.9 73.86 74.13 2.3 99.97 72.17
64 200 16 79.59 74.25 23.7 74.28 74.73 3.9 100.00 72.16
64 200 32 80.96 74.85 28.8 74.32 75.29 4.0 100.00 72.16
64 200 64 81.35 75.12 30.3 75.52 75.04 8.5 100.00 72.16


_Other_ _settings_ _at_ _round_ _64_

32 50 64 81.12 73.05 32.7 73.63 73.11 6.0 100.00 68.08
64 50 64 82.19 76.16 26.7 76.30 76.13 1.1 99.06 72.41
128 50 64 81.95 78.05 32.2 78.06 78.32 7.8 92.79 76.88
256 50 64 82.04 79.75 38.3 79.81 80.04 10.6 87.01 80.07


Table 13: Transformer accuracy on the frozen benchmark _B_ and on the independent test set. The
first two groups train on _T_ and select on _B_ every round or on a new batch each round. Direct fit
trains and selects on _B_ . _n_ is the size of the train set and of each validation batch. Updates are
optimizer steps per model. Round 0 shows the trained starting models. The gain share is 0% at
the starting score on _B_ and 100% at the round-64 direct-fit score on _B_ .


Validation schedule Validation (%) Test (%) Gap (pp)


Fixed 86.36 78.95 7.41
Rotating, four batches 82.58 79.42 3.16
Fresh 81.35 79.56 1.78


Table 14: Mean Transformer accuracy after 64 rounds with 32 examples per validation batch. The
schedules reuse one batch, cycle through four, or draw a new batch each round. The gap is accuracy
on the last validation batch minus independent test accuracy, in percentage points (pp) before
rounding.


falls from 10.54 to 2.08 points as the batch size grows from 16 to 256. Table 14 gives the results for
batches of 32. With uniform proposals ( _ϵ_ = 1), the fixed-batch gap at that size is 8.53 points.

The rule model predicts one binary label for each of 32 groups. We can compute its best score on
_B_ by choosing the majority label in each group. We run 2,000 paired trials, with 128 examples each
in _T_ and _B_ . When the label follows group parity with probability 0.7, eight randomly ordered rule
changes recover 24.2% of the direct-fit gain with a fixed benchmark and 2.8% with fresh batches.
A proposer that sees the benchmark and tries the largest gains first recovers 93.2% in eight rounds.
With random labels, both fixed-benchmark proposers reach the direct-fit score by round 32 and
stay at 50% population accuracy.

For given _T_ and _B_, let _gi_ _≥_ 0 be the gain from flipping rule _i_ on _B_, set to zero if the flip does
not improve the score. The groups are disjoint, so the gains add. If we try _k_ of the _G_ rules in
a uniformly random order, each rule has probability _k/G_ of being tried and the expected gain is
( _k/G_ ) [∑︁] _i_ _[g][i]_ [.] [A proposer with access to] _[ B]_ [can collect the] _[ k]_ [largest gains first.] [Direct fitting collects]



( _k/G_ ) [∑︁] _i_ _[g][i]_ [.] [A proposer with access to] _[ B]_ [can collect the] _[ k]_ [largest gains first.] [Direct fitting collects]

all of [∑︁] _i_ _[g][i]_ [.] [For] [independent] [random] [labels,] [all] [schedules] [have] [population] [accuracy] [1] _[/]_ [2][.]



_i_ _[g][i]_ [.] [For] [independent] [random] [labels,] [all] [schedules] [have] [population] [accuracy] [1] _[/]_ [2][.]



20

**A.5** **Code-writing** **procedure** **and** **test-score** **disclosure**


We draw disjoint, class-balanced train, validation and public test sets from each dataset’s development partition. Both agents get the same task and code interface, along with the code and scores
for their earlier successful proposals. We add the public test score to the feedback in one version.
After the agents have made all their choices, we score the selected models on examples from the
official test partitions. The private test sizes are 240 for BANKING77, 800 for AG News, 1,816 for
SST-2, 1,420 for TweetEval Emotion and 180 for CLINC150 Travel.

The starting model is logistic regression on word unigrams. The agent can write a pipeline
with one or two TF–IDF vectorizers and choose logistic regression, a linear SVM, multinomial
naive Bayes or complement naive Bayes. It can change the feature type, n-gram range and other
vectorizer settings, as well as regularization or smoothing where applicable. The evaluator builds
the classifier from the proposed expression and checks for duplicates by comparing vectorizer and
estimator settings, including defaults. It returns an error if the pipeline has already been tried or
cannot be fitted.

In early runs the agents sometimes kept submitting the same pipeline, so we allow retries. The
first attempt in each round uses greedy decoding. If the evaluator rejects a proposal, the agent sees
the rejected proposal and can try up to four more times at temperature 0.65. A model is added to
the history only when the agent submits a new pipeline that trains successfully.

At rounds 4, 8 and 16, we separately ask the agent to choose among the fitted models, including
the starting model. Later proposals are based only on the history of experiments. We continue to
round 24 on BANKING77 and AG News (Table 15 and Figure 9). For Qwen2.5-3B-Instruct [28],
the intervals for the change in the gap at round 24 include zero on both tasks.

We also compare how much the gap changes for the two agents. Showing the public score
increases it by 2.97 points more for Qwen3.8-27B than for Qwen2.5-3B-Instruct on BANKING77
(paired 95% interval from 1.10 to 4.84). The difference on AG News is 2.15 points ( _−_ 0 _._ 03 to 4 _._ 34).
This comparison is only exploratory. The agents differ in model family and size, and fit different
numbers of new pipelines under the same retry limit.


Task Agent Public test (pp) Private test (pp) Gap (pp)


BANKING77 3B +1 _._ 37 [0 _._ 09, 2 _._ 64] +0 _._ 68 [ _−_ 0 _._ 16, 1 _._ 51] +0 _._ 69 [ _−_ 0 _._ 58, 1 _._ 96]
BANKING77 27B +3 _._ 45 [2 _._ 05, 4 _._ 85] _−_ 0 _._ 21 [ _−_ 0 _._ 89, 0 _._ 47] +3 _._ 66 [2 _._ 01, 5 _._ 31]
AG News 3B +1 _._ 17 [ _−_ 0 _._ 27, 2 _._ 61] +0 _._ 21 [ _−_ 0 _._ 56, 0 _._ 98] +0 _._ 96 [ _−_ 0 _._ 43, 2 _._ 35]
AG News 27B +4 _._ 62 [2 _._ 52, 6 _._ 73] +1 _._ 51 [0 _._ 68, 2 _._ 34] +3 _._ 11 [1 _._ 30, 4 _._ 93]


Table 15: Effect of showing public test scores in addition to validation scores after 24 rounds. We
score both chosen models on the same public and private test sets. The gap is public minus private
accuracy. 3B and 27B denote Qwen2.5-3B-Instruct and Qwen3.8-27B. Values are in percentage
points (pp) with pointwise paired 95% _t_ -intervals over 32 runs.


21

BANKING77


5
4
3
2
1
0

_−_ 1
0 4 8 16 24

Proposal round



AG News


5
4
3
2
1
0

_−_ 1
0 4 8 16 24

Proposal round



![](../images/source-p22-1.png)

![](../images/source-p22-2.png)

Figure 9: Effect of adding the public test score to the feedback for Qwen3.8-27B. The change in
the gap is the change in accuracy on the frozen public test minus the change on the independent
private test. The searches share the model at round zero.

### **B Experiments with fresh validation batches**


**B.1** **Replacing** **a** **fixed** **set** **in** **the** **Transformer** **task**


We use the structured labels from Appendix A. In each of 48 paired runs, we draw 64 examples each
for _T_, _V_ and _B_, and 4,096 for _A_ . The four searches select on _V_, on all of _T_, on all of _B_, or on 64
independent draws each round. Every search scores the same number of examples per proposal. We
fit new configurations for 50 optimizer steps and reuse fitted models for repeat proposals. We count
example evaluations, but we did not systematically measure generation time or training compute.


**B.2** **Validation** **with** **different** **pool** **sizes**


We test pools of four, eight or sixteen batches of 32 examples, and a pool of eight batches of 64. Each
setting has 48 paired runs of 64 rounds. The train set is the size of one batch, and the independent
test set contains 4,096 examples. For the direct-fit reference, we train and select on the first batch
and use its final score there to calculate the gain share (Section 3).


Share of direct-fit gain on first batch (%)


Batches in pool Examples per batch Fixed Rotate Resample New batches


4 32 35.3 16.6 19.6 2.6
8 32 35.3 8.5 8.5 2.6
16 32 35.3 6.3 4.8 2.6
8 64 29.9 5.9 11.7 7.2


Table 16: Share of the direct-fit gain on the first batch after 64 Transformer rounds. Fixed reuses
the first batch, rotation cycles through the pool, and resampling draws a batch-sized subset from
the pool each round. The new-batch search draws from the simulator outside the pool.


22

Pool Schedule Test (%) Pool–test gap (pp) Change in gap (pp)


4 batches of 32 Fixed 72.43 1.80 Reference
Rotate 71.88 2.52 0 _._ 71 [ _−_ 0 _._ 29, 1 _._ 71]
Resample 72.13 3.42 1 _._ 62 [0 _._ 66, 2 _._ 57]


8 batches of 32 Fixed 72.43 0.79 Reference
Rotate 71.80 0.93 0 _._ 14 [ _−_ 0 _._ 59, 0 _._ 87]
Resample 71.25 1.20 0 _._ 41 [ _−_ 0 _._ 43, 1 _._ 24]


16 batches of 32 Fixed 72.43 0.25 Reference
Rotate 71.31 0.27 0 _._ 02 [ _−_ 0 _._ 52, 0 _._ 56]
Resample 71.29 0.26 0 _._ 02 [ _−_ 0 _._ 51, 0 _._ 54]


8 batches of 64 Fixed 76.19 0.85 Reference
Rotate 76.35 0.67 _−_ 0 _._ 18 [ _−_ 0 _._ 72, 0 _._ 37]
Resample 76.74 0.69 _−_ 0 _._ 16 [ _−_ 0 _._ 66, 0 _._ 34]


Table 17: Whole-pool and independent test results after 64 rounds, over 48 paired runs per setting.
The pool–test gap is accuracy on the whole pool minus test accuracy. The last column gives
the change from fixed reuse within the same pool, with paired 95% _t_ -intervals. Both gaps are in
percentage points (pp).


**B.3** **Fixed** **and** **fresh** **batches** **across** **tasks**


The text tasks use six intents from BANKING77 [23], four AG News topics [24], binary movie-review
sentiment from the Stanford Sentiment Treebank [25], six travel intents from CLINC150 [26] and
four emotions from TweetEval [27]. For each run, we draw disjoint, class-balanced samples from
the development data for training and real feedback. We sample generated texts at temperature
0.90 and check for exact matches after normalization against the development examples and earlier
generated examples in the same run. On BANKING77 and AG News, we add the fixed real run by
replaying the proposal draws used in the original three searches.

We generate a separate, label-balanced test set of 240 texts per task and check it against the development data and all generated feedback texts using the same exact-match check. For CLINC150,
the generator ran out of retries one example short, so we used a new seed to finish the test set.
Within each task, all runs share the real test examples. There are 240 for BANKING77, 800 for AG
News, 1,816 for SST-2, 180 for CLINC150 Travel and 1,420 for TweetEval Emotion. For AG News
we exclude 240 examples inspected in an earlier experiment, then draw 200 official test examples
per class.

For WDBC we use 256 training, 128 interpolation and 185 real test examples. For Wine the
sizes are 72, 64 and 42. We split the interpolation pool into disjoint batches for real feedback. After
selection, we draw 512 synthetic test examples using the same interpolation procedure and source
pool as for synthetic validation.


23

Real feedback Synthetic feedback


Task Fixed Fresh Fixed Fresh



Fresh synthetic minus

fresh real (pp)



BANKING77 85.73 85.99 85.22 85.98 _−_ 0 _._ 01 [ _−_ 0 _._ 85, 0 _._ 82]
AG News 71.62 71.60 71.14 72.63 +1 _._ 03 [0 _._ 02, 2 _._ 05]
SST-2 61.26 61.57 61.26 61.58 +0 _._ 01 [ _−_ 0 _._ 46, 0 _._ 48]
CLINC150 Travel 96.61 96.85 97.52 97.84 +0 _._ 98 [0 _._ 60, 1 _._ 37]
TweetEval Emotion 39.30 40.22 39.98 41.14 +0 _._ 92 [ _−_ 0 _._ 24, 2 _._ 07]
WDBC 92.55 92.61 92.40 92.45 _−_ 0 _._ 16 [ _−_ 0 _._ 54, 0 _._ 22]
Wine 87.87 88.26 87.85 87.85 _−_ 0 _._ 41 [ _−_ 1 _._ 36, 0 _._ 54]


Table 18: Mean independent real test accuracy (%) after selection. Real feedback comes from
the development data. Synthetic feedback comes from Qwen for text and from interpolation for
Wisconsin Diagnostic Breast Cancer (WDBC) and Wine. Fixed reuses the first batch and fresh
uses a new batch each round. The last column compares the two fresh searches in percentage points
(pp) before rounding, with pointwise paired 95% _t_ -intervals.


**B.4** **Sampling** **synthetic** **feedback** **for** **the** **code-writing** **agent**


We pool the texts generated for the experiment in Appendix B.3, deduplicate them by normalized
text and remove the real development texts and the 240 reserved synthetic test examples. Within
each run, we draw 16 disjoint, class-balanced batches of 48 examples. The fixed search uses the first
batch throughout. The fresh search uses each batch once. The same archive texts may appear in
different runs.

Both agents get the same prompt format. For each completed proposal we record the code, the
real validation score and two scores on the current synthetic batch, one for the candidate and one
for the starting model. After the search, we score the models chosen at rounds 4, 8 and 16 on both
independent test sets. The pointwise intervals use paired differences across runs, given the archive
and the two test sets.


**B.5** **Tabular** **interpolation** **and** **real** **checks**


In the WDBC pilot [20], we edit decision-tree hyperparameters over 64 rounds. Each of the 96
paired splits has 256 training examples, a validation pool of 128 and an independent test set of 185.
Each round scores both models on 16 examples. Following the interpolation principle of SMOTE

[21], we pick an anchor uniformly and interpolate toward a same-class neighbor selected by distance
in standardized feature space.

We compare fixed and rotating real batches with fresh interpolated batches and two hybrids. The
hybrids use one reserved real batch every 16 or 32 rounds and interpolate in the other rounds. Before
generating any examples, they reserve 64 or 32 real examples, respectively, from the 128-example
pool. Each reserved batch is used once. After selection we score the models on the independent
test set and count accepted edits that reduced test accuracy. We also measure how far the selected
model falls below the best model tried in the same run.

Interpolated batches give the highest mean test accuracy in this pilot (92.64%). Neither hybrid
improves on this mean, although both use part of the real validation budget for periodic checks.
These results describe repeated splits of a single dataset. Across the 96 splits, the fixed search
accepts 62 changes and the synthetic search accepts 657. The best-seen score in Table 19 depends
on the models that each search tried. We compute it after selection.


24

Schedule Test accuracy (%) Accepted with test loss (%) Best-seen gap (pp)


Fixed 91.97 45.2 2.48
Rotating 92.21 45.4 2.57
Synthetic 92.64 43.8 2.14
Hybrid 16 92.05 46.4 2.75
Hybrid 32 92.40 43.5 2.47


Table 19: Decision-tree pilot after 64 rounds. Rotation cycles through eight real batches. Test
accuracy is the mean on the independent real test set. The third column counts the percentage of
accepted edits that reduce test accuracy. The last column gives the mean difference between the
best test accuracy seen in each run and the final model’s accuracy, in percentage points (pp).


For the follow-up, we use 128 paired splits per dataset. The train set, validation pool and
validation batches contain 256, 128 and 16 examples for WDBC and 72, 64 and 8 for Wine. Four
real checks at a 16-round interval leave 60 rounds for proposals. Two checks at a 32-round interval
leave 62. The generator draws from the part of the pool that was not reserved for checks.

To restrict its source, we split the records at the training median of the first feature. We keep
each source record in the upper half with probability 0.15. The restriction applies only to the
generator source.

Scoring both models on the whole pool uses eight times as many examples per round. Table 10
therefore compares eight whole-pool rounds with 64 small-batch rounds. If we run all 64 rounds on
the whole pool, test accuracy reaches 92.71% on WDBC and 91.09% on Wine.

We also try using the reserved real batches for ordinary proposal rounds. In those rounds the
search compares a new candidate with the current classifier. A periodic check compares the current
model with the last one confirmed on real data. With the restricted generator, the best observed
results for the ordinary-round hybrid are 92.74% on WDBC (one real batch every 32 rounds) and
88.76% on Wine (every 16 rounds). On the underrepresented subgroup, restricting the generator
changes test accuracy under synthetic-only validation from 89.18% to 89.56% on WDBC and from
89.12% to 89.03% on Wine.


**B.6** **Additional** **comparisons** **on** **BANKING77**


**Text** **overlap.** We lowercase the messages and compare their alphanumeric tokens with those in
the official test set. One exact match occurs in the straightforward-prompt corpus and enters 41
of the 48 synthetic-only searches. In the online pilot we find one match in a paraphrase batch and
another in the Qwen-generated audit set. We keep the original searches and rescore the selected
models after removing the overlaps from the real test set. This leaves 239 test examples for both
fixed-corpus comparisons and 238 for all four online schedules. The check finds no matches among
the 9,216 messages from the generator-count experiment.


**Prompt** **wording.** We use Qwen2.5-3B-Instruct to write two corpora of 1,536 messages for six
BANKING77 intents. The straightforward prompt asks for messages that clearly express the target
intent. The boundary prompt asks for wording close to a paired intent while keeping the target
intent clear. We rank the same prespecified classifiers by their scores on synthetic and real examples.
The mean Kendall rank correlation over 48 splits is 0.219 for straightforward prompts and 0.089 for
boundary prompts.


25

Validation feedback Straightforward prompts (%) Boundary prompts (%)


Generated batches only 85.97 85.74
Real check every 16 rounds 85.97 86.18
Real check every 32 rounds 86.06 85.64
Rotate through real batches 85.97 85.97
Whole real pool 86.16 86.16


Table 20: Accuracy on the 239 shared BANKING77 test examples after 64 rounds, over 48 splits.
Within a split, synthetic batches are disjoint draws from a fixed corpus. At a real check, we use
a reserved batch to compare the current model with the last model confirmed on real data. The
whole-pool schedule uses all 120 real examples each round. The other schedules use batches of 18.
Both prompt conditions share the two real-only runs.


Compared with synthetic batches alone, a real check every 16 rounds changes mean test accuracy
by 0.44 points with boundary prompts (paired 95% interval from _−_ 0 _._ 10 to 0 _._ 97) and by _−_ 0 _._ 01 points
with straightforward prompts. Both comparisons use the same number of example evaluations.
Reusing the whole real pool takes more evaluations per round.


**Generating** **examples** **during** **the** **search.** In this eight-run pilot, Qwen 3B writes 12 new
validation examples before each of 16 rounds. It either paraphrases a development example or
writes a message from an intent definition and a sampled context alone. We score saved models on
separate Qwen and Mistral 7B test examples and on the common real test set after removing the
overlaps. After two runs, the generator ran out of retries for one label. We raised the retry limit
for the remaining six runs and kept the test sets fixed.


Validation source Qwen test (pp) Mistral test (pp) Real test (pp)


Qwen paraphrases 0.07 0.13 -0.21
Qwen scenarios 2.28 0.46 -0.16
Fixed real batch 1.17 0.85 0.32
New real batches 0.20 -0.78 0.42


Table 21: Mean accuracy change from the starting model to round 16 over eight paired runs, in
percentage points (pp). Scenarios start from an intent and a sampled context. Real validation uses
the same 12 examples or 12 new ones each round. Qwen and Mistral write separate test sets. The
real test uses the 238 BANKING77 examples left after the overlap check.


In a separate experiment with 12 paired runs, raising the sampling temperature from 0.90 to
1.15 changes final real test accuracy by 0.49 points (paired 95% interval from _−_ 0 _._ 20 to 1 _._ 17). We
average the difference over the one- and two-generator settings.


**Generator** **mixtures** **and** **similarity.** We start with Qwen2.5-3B-Instruct and add Mistral7B-Instruct-v0.3 to make the two-model panel. The four-model panel also includes SmolLM21.7B-Instruct and Phi-3.5-mini-instruct. For the eight-model panel, we add Qwen2.5-0.5B-Instruct,
Qwen2.5-1.5B-Instruct, Qwen3-1.7B and TinyLlama-1.1B-Chat-v1.0. We sample at temperature
0.90 and retry at 1.05 after ten failed attempts. Nine of the 2,304 accepted messages in the eightmodel panel came from the higher temperature.

We represent all 9,216 messages with normalized dense BGE-M3 vectors [31]. For each run,
panel and prompted intent, we average cosine similarity over distinct pairs. We also find each


26

message’s closest other message and average those similarities. We then average both measures over
six intents and 12 paired runs. Going from one to eight generators lowers the pairwise mean by
0.0755 (paired 95% interval for the change from _−_ 0 _._ 0815 to _−_ 0 _._ 0695) and the closest-message mean
by 0.0521 ( _−_ 0 _._ 0567 to _−_ 0 _._ 0475).



Real test

(%)



Mean
cosine



Closest-message

cosine



Generators



Distinct word

trigrams (%)



1 60.24 0.806 0.918 84.48
2 66.27 0.777 0.893 84.62
4 67.52 0.768 0.883 84.86
8 72.77 0.730 0.866 85.52


Table 22: Results over 12 paired runs as more generators are added. The trigram percentage divides
the number of distinct word trigrams by their total occurrences. Both cosine measures compare
messages with the same prompted intent. The last column gives final accuracy on the independent
BANKING77 test set.


**B.7** **Human** **audit** **design** **and** **disagreements**


For each panel we sample five messages per intent, which gives 30 messages. Two annotators label
each message independently. Each of the four annotators rates 15 messages per panel, and each
pair shares 20 messages. All 240 ratings are complete. The ratings share messages and annotators,
which matters when estimating uncertainty.

Krippendorff’s _α_ for nominal labels is 0.846. Both annotators match the prompted intent on 98
messages, one matches on 13, and neither matches on nine. The lowest agreement with the prompt
is for Transfer not received, with 27 matches out of 40 ratings. In five messages, one annotator
chooses that intent and the other chooses Other, the most common disagreement.


**B.8** **Qwen** **as** **the** **classifier** **editor**


We generate English support requests from templates for refund, cancellation, shipping and billing.
Each request contains a target and a distractor intent. Each trial uses 256 training texts, a fixed
benchmark of 32, independent fresh batches of 32 and a shared test set of 1,024. Across 12 paired
trials of 16 rounds, Qwen2.5-0.5B-Instruct chooses edits to a TF–IDF and logistic regression pipeline.
The menu lets it change the analyzer, n-gram range, regularization or term-frequency transform.
With either fixed or fresh batches, Qwen sees recent aggregate results. In the example-visible version
it also sees up to six current errors and their labels.

When Qwen sees examples of errors, the fixed search scores 75.78% on _B_ and 69.26% on _A_ .
The fresh search scores 74.74% and 72.21%, a test gain of 2.95 points (approximate paired 95%
_t_ -interval from _−_ 1 _._ 68 to 7 _._ 58). All four searches score above the 69.79% achieved by fitting the
default pipeline on _B_ . We report raw scores here because that reference fits a single configuration
on a smaller set.


**Generated** **requests** **and** **a** **matched** **direct** **fit.** We add a corpus of 1,024 support requests
from Qwen2.5-3B-Instruct, 256 per intent. The prompts set the label and vary the context and
writing style. We filter the texts by format and length and remove duplicates after normalization.
The train set, fixed batch, fresh batches and test set are disjoint within each run. Runs can share
texts because they draw from the same corpus. The template generator still assigns the distractor
label with probability 12%. The two sources thus differ in wording, label noise and task difficulty.


27

We run each text source with both Qwen editors (0.5B and 3B), using 16 paired runs per combination. Each run has 32 training examples, 32 examples per validation batch and 256 independent
test examples. All schedules get 16 proposals. Direct fit both trains and selects on the fixed validation batch. We test each schedule with aggregate results and with examples of validation errors.
For the gain share we use the final direct-fit score for the same editor and type of feedback.


Share of direct-fit gain (%) Test accuracy (%)


Text source Editor Fixed Fresh Fixed Fresh Direct


Generated 0.5B 35.6 36.7 68.70 70.90 62.35
Generated 3B 39.7 38.2 71.39 72.34 60.45
Template 0.5B 15.7 7.7 35.11 35.45 36.91
Template 3B 16.6 9.5 35.86 36.79 37.89


Table 23: Text classification after 16 proposals with aggregate validation feedback. Qwen proposes
edits to classifiers of generated or template-based requests. Fixed and fresh train on _T_ and select
on the same batch or on new batches. Direct trains and selects on the fixed batch. The gain share
divides the improvement on the fixed batch by the gain from direct fit. Test accuracy uses the
independent test set.


On generated requests, the 3B editor with aggregate feedback recovers 37.1% of the direct-fit
gain with fixed batches and 34.8% with fresh batches by round eight. At round 16, their scores
on the fixed batch are 68.55% and 67.77%. Direct fit scores 100% on that batch and 60.45% on
the independent test. Fresh validation improves test accuracy over fixed validation by 0.95 points
(approximate paired 95% _t_ -interval from _−_ 1 _._ 01 to 2 _._ 91, conditional on this corpus). With examples
of errors, the test scores are 70.85% for fixed, 71.41% for fresh and 61.57% for direct fit.

In a separate template experiment, the 0.5B editor gets 24 rounds and we run 24 paired trials
per set size. With 64 training and validation examples and aggregate feedback, the fixed and fresh
searches recover 21.3% and 16.6% of the direct-fit gain. Their test accuracies are 47.35% and 47.20%,
and direct fit scores 47.88%. With 128 examples the gain shares are 34.1% and 32.0%, and the test
scores are 62.07%, 62.91% and 61.49% for fixed, fresh and direct fit. When the editor sees examples
of its errors, the gain shares for fixed and fresh are 21.7% and 17.7% at size 64 and 33.9% and 30.8%
at size 128. The test differences are about one point or less.


**B.9** **Qwen** **and** **random** **proposals** **from** **the** **same** **menu**


We repeat the BANKING77 and AG News comparison with Qwen and random proposals, using
fixed and fresh synthetic batches with each proposer. We reuse the validation batches from the
earlier experiment. In each of 32 paired runs per task, all four searches share the train set, starting
classifier and budget of 32 rounds.

Both proposers use the same menu. Qwen2.5-3B-Instruct sees the task, the current classifier
settings and its last eight comparisons. For each comparison we show the proposed settings and the
net change in correct predictions out of 12. We take the menu letter with the highest next-token
score.

After selection, we score the saved models on the first synthetic batch, the separate synthetic
test set and the independent real test set. We reuse the real test examples on BANKING77. For
AG News we draw 200 official test examples per class after excluding the two earlier evaluation
samples.


28

First synthetic batch



Separate synthetic test



Independent real test



15

10

5

0



15

10

5

0



15

10

5

0




_−_ 5

|Col1|Col2|Col3|Col4|
|---|---|---|---|
|||||
|||||
|||||

0 8 16 24 32



|Col1|Col2|Col3|Col4|
|---|---|---|---|
|||||
|||||
|||||


0 8 16 24 32



![](../images/source-p29-1.png)

0 8 16 24 32



15

10

5

0



15

10

5

0



15

10

5

0




_−_ 5

|Col1|Col2|Col3|Col4|
|---|---|---|---|
|||||
|||||
|||||

0 8 16 24 32



|Col1|Col2|Col3|Col4|
|---|---|---|---|
|||||
|||||
|||||


0 8 16 24 32



![](../images/source-p29-2.png)

0 8 16 24 32



Round



Round



Round



Random, fixed Qwen, fixed Random, fresh Qwen, fresh


Figure 10: Accuracy changes from the shared starting model, over 32 paired runs per task. Fixed
reuses the first synthetic batch. Fresh uses a new synthetic batch each round. The column headings
name the sets used to score all four searches. Changes are in percentage points (pp).


Task Validation First batch (pp) Synthetic test (pp) Real test (pp)


BANKING77 Fixed _−_ 4 _._ 43 [ _−_ 6 _._ 44, _−_ 2 _._ 41] +0 _._ 01 [ _−_ 0 _._ 73, 0 _._ 75] +0 _._ 08 [ _−_ 0 _._ 37, 0 _._ 53]
BANKING77 Fresh +0 _._ 78 [ _−_ 2 _._ 31, 3 _._ 87] _−_ 0 _._ 95 [ _−_ 2 _._ 11, 0 _._ 21] _−_ 0 _._ 69 [ _−_ 1 _._ 41, 0 _._ 03]
AG News Fixed _−_ 7 _._ 29 [ _−_ 10 _._ 77, _−_ 3 _._ 82] _−_ 2 _._ 88 [ _−_ 4 _._ 53, _−_ 1 _._ 23] _−_ 1 _._ 38 [ _−_ 2 _._ 12, _−_ 0 _._ 64]
AG News Fresh _−_ 4 _._ 69 [ _−_ 8 _._ 86, _−_ 0 _._ 51] _−_ 4 _._ 32 [ _−_ 5 _._ 70, _−_ 2 _._ 95] _−_ 2 _._ 14 [ _−_ 2 _._ 73, _−_ 1 _._ 55]


Table 24: Round-32 accuracy with Qwen proposals minus accuracy with random proposals. Both
models are scored on the shared first batch and on separate synthetic and real test sets. Values are
in percentage points (pp) with pointwise paired 95% _t_ -intervals.


With fixed validation, Qwen improves the first-batch score less than random proposals on both
tasks. After eight rounds it trails by 2.86 points on BANKING77 and 4.69 on AG News. On the
fixed searches, it tries 2.56 and 4.22 distinct configurations on average, compared with 10.25 and
10.28 for random proposals. With fresh batches, Qwen also tries fewer configurations.
Replacing random proposals with Qwen reduces the synthetic gap more with fixed batches than
with fresh ones. The difference is 6.17 points on BANKING77 (paired 95% interval from 2.86 to
9.48) and 4.05 on AG News (0.10 to 8.00). On the independent real test, the intervals for the effect
of replacing the proposer include zero on BANKING77, and accuracy falls on AG News under both
validation schedules. Here, the smaller gap comes together with fewer distinct configurations tried.
An agent that can design new experiments may behave differently.

### **References**


[1] G. C. Cawley and N. L. C. Talbot. On over-fitting in model selection and subsequent selection

bias in performance evaluation. _Journal_ _of_ _Machine_ _Learning_ _Research_, 11:2079–2107, 2010.
[Article.](https://www.jmlr.org/papers/v11/cawley10a.html)


29

[2] C. Dwork, V. Feldman, M. Hardt, T. Pitassi, O. Reingold, and A. Roth. Generalization in

adaptive data analysis and holdout reuse. _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_,
28, 2015. [Article.](https://proceedings.neurips.cc/paper/2015/hash/bad5f33780c42f2588878a9d07405083-Abstract.html)


[3] R. Roelofs et al. A meta-analysis of overfitting in machine learning. _Advances_ _in_ _Neural_ _Infor-_

_mation_ _Processing_ _Systems_, 32, 2019. [Article.](https://proceedings.neurips.cc/paper_files/paper/2019/hash/ee39e503b6bedf0c98c388b7e8589aca-Abstract.html)


[4] H. Mania, J. Miller, L. Schmidt, M. Hardt, and B. Recht. Model similarity mitigates test set

overuse. _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, 32, 2019. [Article.](https://proceedings.neurips.cc/paper_files/paper/2019/hash/48237d9f2dea8c74c2a72126cf63d933-Abstract.html)


[5] V. Feldman, R. Frostig, and M. Hardt. The advantages of multiple classes for reducing overfit
ting from test set reuse. _Proceedings_ _of_ _ICML_, pages 1892–1900, 2019. [Article.](https://proceedings.mlr.press/v97/feldman19a.html)


[6] B. Recht, R. Roelofs, L. Schmidt, and V. Shankar. Do ImageNet classifiers generalize to Ima
geNet? _Proceedings_ _of_ _ICML_, pages 5389–5400, 2019. [Article.](https://proceedings.mlr.press/v97/recht19a.html)


[7] J. Dodge, S. Gururangan, D. Card, R. Schwartz, and N. A. Smith. Show your work: Improved

reporting of experimental results. _Proceedings_ _of_ _EMNLP-IJCNLP_, pages 2185–2194, 2019.
[Article.](https://aclanthology.org/D19-1224/)


[8] M. Fregonara, T. Viering, and J. van Gemert. On hyperparameter tuning on the test set. _arXiv_

_preprint_ _arXiv:2610.05902v2_, 2026. [Preprint.](https://arxiv.org/abs/2610.05902v2)


[9] T. Ishida, T. Lodkaew, and I. Yamane. CapBencher: Give your LLM benchmark a built-in

alarm for test-set overfitting. _Proceedings_ _of_ _ICML_, pages 49864–49904, 2026. [Article.](https://proceedings.mlr.press/v306/ishida26a.html)


[10] S. Singh et al. The leaderboard illusion. _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_,

38, Datasets and Benchmarks Track, 2025. [Article.](https://proceedings.neurips.cc/paper_files/paper/2025/hash/70a93f260a51123b3c0e33ecd1b4de97-Abstract-Datasets_and_Benchmarks_Track.html)


[11] Q. Huang, J. Vora, P. Liang, and J. Leskovec. MLAgentBench: Evaluating language agents on

machine learning experimentation. _Proceedings_ _of_ _ICML_, pages 20271–20309, 2024. [Article.](https://proceedings.mlr.press/v235/huang24y.html)


[12] J. S. Chan et al. MLE-bench: Evaluating machine learning agents on machine learning engi
neering. _Proceedings_ _of_ _ICLR_, 2025. [Article.](https://proceedings.iclr.cc/paper_files/paper/2025/hash/7e3767db483c942b883eb4f8cfb74e31-Abstract-Conference.html)


[13] K. Yao et al. An explicit feedback contract for iterative ML-agent harnesses. _arXiv_ _preprint_

_arXiv:2610.28798_, 2026. [Preprint.](https://arxiv.org/abs/2610.28798)


[14] D. Kiela et al. Dynabench: Rethinking benchmarking in NLP. _Proceedings_ _of_ _NAACL-HLT_,

pages 4110–4124, 2021. [Article.](https://aclanthology.org/2021.naacl-main.324/)


[15] C. White et al. LiveBench: A challenging, contamination-limited LLM benchmark. _Proceedings_

_of_ _ICLR_, 2025. [Article.](https://proceedings.iclr.cc/paper_files/paper/2025/hash/e4a46394ba5378b3f9a186a5b4c650d1-Abstract-Conference.html)


[16] A. Shoshan, N. Bhonker, I. Kviatkovsky, M. Fintz, and G. Medioni. Synthetic data for model

selection. _Proceedings_ _of_ _ICML_, pages 31633–31656, 2023. [Article.](https://proceedings.mlr.press/v202/shoshan23a.html)


[17] B. van Breugel, N. Seedat, F. Imrie, and M. van der Schaar. Can you rely on your model eval
uation? Improving model evaluation with synthetic test data. _Advances_ _in_ _Neural_ _Information_
_Processing_ _Systems_, 36, 2023. [Article.](https://proceedings.neurips.cc/paper_files/paper/2023/hash/05fb0f4e645cad23e0ab59d6b9901428-Abstract-Conference.html)


[18] A. Gill, A. Ravichander, and A. Marasović. What has been lost with synthetic evaluation?

_Findings_ _of_ _EMNLP_, pages 9902–9945, 2025. [Article.](https://aclanthology.org/2025.findings-emnlp.526/)


30

[19] W. Xu, S. Agrawal, V. Zouhar, M. Freitag, and D. Deutsch. When LLMs benchmark them
selves: Deconstructing self-bias in automated evaluation. _Proceedings_ _of_ _EMNLP_, pages 14447–
14462, 2026. [Article.](https://aclanthology.org/2026.emnlp-main.629/)


[20] W. Wolberg, O. Mangasarian, N. Street, and W. Street. Breast Cancer Wisconsin (Diagnostic).

_UCI_ _Machine_ _Learning_ _Repository_, 1993. Dataset (DOI [10.24432/C5DW2B).](https://archive.ics.uci.edu/dataset/17/breast-cancer-wisconsin-diagnostic)


[21] N. V. Chawla, K. W. Bowyer, L. O. Hall, and W. P. Kegelmeyer. SMOTE: Synthetic minority

over-sampling technique. _Journal_ _of_ _Artificial_ _Intelligence_ _Research_, 16:321–357, 2002. [Article.](https://doi.org/10.1613/jair.953)


[22] S. Aeberhard and M. Forina. Wine. _UCI_ _Machine_ _Learning_ _Repository_, 1992. [Dataset.](https://doi.org/10.24432/C5PC7J)


[23] I. Casanueva, T. Temčinas, D. Gerz, M. Henderson, and I. Vulić. Efficient intent detection with

dual sentence encoders. _Proceedings_ _of_ _the_ _2nd_ _Workshop_ _on_ _Natural_ _Language_ _Processing_ _for_
_Conversational_ _AI_, pages 38–45, 2020. [Article.](https://aclanthology.org/2020.nlp4convai-1.5/)


[24] X. Zhang, J. Zhao, and Y. LeCun. Character-level convolutional networks for text classification.

_Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, 28, 2015. [Article.](https://papers.nips.cc/paper/2015/hash/250cf8b51c773f3f8dc8b4be867a9a02-Abstract.html)


[25] R. Socher et al. Recursive deep models for semantic compositionality over a sentiment treebank.

_Proceedings_ _of_ _EMNLP_, pages 1631–1642, 2013. [Article.](https://aclanthology.org/D13-1170/)


[26] S. Larson et al. An evaluation dataset for intent classification and out-of-scope prediction.

_Proceedings_ _of_ _EMNLP-IJCNLP_, pages 1311–1316, 2019. [Article.](https://aclanthology.org/D19-1131/)


[27] F. Barbieri, J. Camacho-Collados, L. Espinosa Anke, and L. Neves. TweetEval: Unified bench
mark and comparative evaluation for tweet classification. _Findings_ _of_ _EMNLP_, pages 1644–
1650, 2020. [Article.](https://aclanthology.org/2020.findings-emnlp.148/)


[28] Qwen Team. Qwen2.5-3B-Instruct. [Model](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct) card.


[29] Qwen Team. Qwen3.8-27B. Model [snapshot.](https://huggingface.co/Qwen/Qwen3.8-27B/tree/37561816e66b5b9153b1b64c10968c18c1e6f4a0)


[30] A. Blum and M. Hardt. The Ladder: A reliable leaderboard for machine learning competitions.

_Proceedings_ _of_ _ICML_, pages 1006–1014, 2015. [Article.](https://proceedings.mlr.press/v37/blum15.html)


[31] J. Chen, S. Xiao, P. Zhang, K. Luo, D. Lian, and Z. Liu. M3-Embedding: Multi-Linguality,

Multi-Functionality, Multi-Granularity Text Embeddings Through Self-Knowledge Distillation.
_Findings_ _of_ _ACL_, pages 2318–2335, 2024. [Article.](https://aclanthology.org/2024.findings-acl.137/)


31

