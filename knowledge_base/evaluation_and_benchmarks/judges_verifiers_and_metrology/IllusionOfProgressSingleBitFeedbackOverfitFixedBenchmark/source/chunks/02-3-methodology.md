# **3 Methodology**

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
