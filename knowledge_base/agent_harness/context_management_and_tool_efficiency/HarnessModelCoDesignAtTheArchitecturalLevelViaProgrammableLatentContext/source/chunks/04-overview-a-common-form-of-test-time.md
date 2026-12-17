# **Overview.** A common form of test-time

**Overview.** A common form of test-time compute is to solve
a task independently with many subagents, then synthesize
their outputs in some form. As the synthesizer has limited
context, it often only sees the final answer text and cannot fully judge the quality of each answer through each
agent’s internal reasoning and context. This section experiments with letting the synthesizer see each subagent’s full

trajectory through ACs, while the synthesizer’s model stays
frozen.

**Datasets and Benchmarks.** We use the DeepMath-103K
dataset (He et al., 2025). It contains mathematical problems
ranked by difficulty from 1-10. We keep problems of difficulty 7 and above, and split them at random within each
difficulty band into train, dev and test. Qwen3.5-9B agents
with shell and Python tools solve each problem 3 times with
different sampling seeds. Synthesis primarily matters when
the agents disagree, so we focus on Mixed problems, where
one or two of the three runs are right ( _k_ = 1 or _k_ = 2),
and also report accuracy over all test problems. We evaluate
1,709 test problems, 1,124 of them Mixed. Our disjoint dev
set is 567 problems.

**Comparisons.** The synthesizer’s model in all cases (baselines and ours) is Qwen3.5-9B, kept frozen. The baselines
include majority vote, and textual synthesis: asking the 9B
model to think and then synthesize the answer from the
three runs, shown as full runs, as results with trajectory
summaries, or as results only. Each textual synthesis is sampled 5 times and we report the average. In AC synthesis,
we show the 9B model AC vectors of each run followed
by its final answer, and ask which agent is correct. Again,
the AC vectors are produced by an adapted Qwen3.5-2B
encoder with a 10 _×_ compression target. Training follows
Section 2, with a task phase in two steps: a reading step,
where the reader answers fixed questions about a single run
(e.g., “What did the run conclude from the result in turn _j_ ?”),
then a picking step trained on the correct agent’s label. We
report the average over the 6 orderings of the three runs (to
avoid order-dependent responses). We also give the frozen
9B the full runs as text with the same instruction (textual
pick). As a reference, we also train a LoRA adapter so the
9B model picks from the full runs as text.

**Results.** The results are shown in Figure 6. On Mixed
problems, AC synthesis picks a correct run 86.6% of the
time, versus 76.5% for textual synthesis from full runs,
76.6% from results and summaries, and 77.2% from results
only and 69.5% for majority vote. The gain is largest when
only one run is right ( _k_ = 1): AC synthesis reaches 71.5%
versus 52.6–57.3% for textual synthesis, and 12.2% for
majority vote. Even when the two wrong runs agree on
the same answer, AC synthesis finds the right run 73.7%
of the time versus 49.5–54.9% for textual synthesis and
naturally 0% for majority vote. This indicates that our ACs
communicate internal reasoning and that the reader can
select answers based on their correctness. With two right
runs ( _k_ = 2), AC synthesis reaches 94.2% versus 86.3–
88.5%. We also compare approaches by problem difficulty,
and find ACs to be consistently better: 88.4%, 83.1% and
88.4% for the 7–8, 8.5 and _≥_ 9 ranges, respectively, versus
at most 78.9%, 76.7% and 78.1% for textual synthesis. The

**Harness/Model Co-Design at the Architectural Level via Programmable Latent Context**

**(a) Quality**

Full Context No Context Text Compaction AC 10×

**(b) Cost to finish** **(c) Compaction time**

**(b) Cost to finish**

10

|32|Col2|Col3|Col4|37|Col6|Col7|Col8|Col9|38|Col11|Col12|
|---|---|---|---|---|---|---|---|---|---|---|---|
|25<br>32<br>21<br>|25<br>32<br>21<br>|25<br>32<br>21<br>|25<br>32<br>21<br>||29<br>30<br>**24**|29<br>30<br>**24**|29<br>30<br>**24**|29<br>30<br>**24**||||
|~~18~~||~~**18**~~||||||||||

Mean P50 P75
Continuation Difficulty

70

60

50

40

![](../images/source-p9-1.png)

Text AC
Compaction

8

6

4

2

0

40

20

0

|Col1|69|Col3|71|70|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|||63|||||||||||||
||||||||51|||54<br>|54<br>|54<br>|||
||||||||||||||||
||Co<br>  co|M<br> m<br>  m|ean<br> pac<br>  ple|C<br> tio<br>  te|C<br> tio<br>  te|nu<br>  es<br>    tas|P<br>atio<br>  um<br>    k|50<br>n D<br>  pti<br>     afte|i<br>  on<br>     r|i<br>  on<br>     r|y<br>   sul<br>       ut|P7<br>   ts. <br>       ; P|5<br> C<br>        50|onti<br>         and|

Majority Vote

Textual: Full Runs

**(a) By number of right runs**

Textual: Results + Summary

Textual: Results Only

AC (ours)

Reference: Full Runs + Reader LoRA

**(b) Mixed, by difficulty**

10 [3]

10 [2]

10 [1]

10 [0]

**(c) Synthesis time**

89.5 s
43.6 s

~~**1.5 s**~~
**30–60×**
**faster**

100

75

50

25

0

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|98|89 86 88|Col10|Col11|94 9|94|Col14|Col15|Col16|Col17|Col18|Col19|Col20|Col21|Col22|Col23|Col24|Col25|Col26|Col27|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|~~**72**~~<br>77|~~**72**~~<br>77|~~**72**~~<br>77|~~**72**~~<br>77|~~**72**~~<br>77|~~**72**~~<br>77|~~**72**~~<br>77||89<br>86<br>88|89<br>86<br>88|89<br>86<br>88|||||||||||||||||
|53<br>57<br>57|53<br>57<br>57|53<br>57<br>57|53<br>57<br>57||||||||||||||||||||||||
|12|||||||||||||||||||||||||||

_k_ = 1

(n=376)

90

80

70

60

Textual    Ours

_k_ = 2

(n=748)

Mixed

(n=1,124)

Overall

(n=1,709)

Res. +

Sum.

AC

Full

Runs

(c) Seconds per synthesis decision on one RTX PRO 6000.

reading step accounts for 6.9 points of the Mixed result
(79.7% without it). Over all 1,709 evaluated problems,
AC synthesis reaches 74.4% versus 68.2–68.6% for textual
synthesis.

The reference picker, with a LoRA-tuned reader, reaches
88.3% on Mixed problems, 1.7 points above AC synthesis,
mostly on _k_ = 1. AC synthesis therefore gets most of the
way there while leaving the reader untouched.

AC synthesis is also much cheaper than textual synthesis, as
shown in Figure 6c. One AC synthesis takes 1.45 s on an
RTX PRO 6000, against 43.6 s for textual synthesis from
full runs and 89.5 s from results and summaries, 30–60 _×_
faster, since AC synthesis generates no reasoning. A textual
pick also generates no reasoning (2.4 s per pick), but reaches
only 65.3% on Mixed.

**Takeaway.** Synthesis from ACs beats every form of textual synthesis by about 10 points, which is significant, at
a fraction of the cost, without training the reader model.
We, however, still see a minor gap to reader adaptation
with full text context. One interesting observation is that a
reader can be turned into a decision model (Almeida, 2026;

|88|Col2|Col3|Col4|90|88|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|Col16|Col17|Col18|90|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|~~**88**~~|~~**88**~~|~~**88**~~|~~**88**~~||**83**<br>~~**88**~~<br>85|**83**<br>~~**88**~~<br>85|**83**<br>~~**88**~~<br>85|**83**<br>~~**88**~~<br>85|**83**<br>~~**88**~~<br>85|**83**<br>~~**88**~~<br>85|**83**<br>~~**88**~~<br>85|**83**<br>~~**88**~~<br>85|**83**<br>~~**88**~~<br>85|**83**<br>~~**88**~~<br>85|**83**<br>~~**88**~~<br>85|**83**<br>~~**88**~~<br>85|**83**<br>~~**88**~~<br>85||
|70<br>79<br>~~78~~<br>~~77~~|70<br>79<br>~~78~~<br>~~77~~|70<br>79<br>~~78~~<br>~~77~~|||73<br>74<br>77|73<br>74<br>77|73<br>74<br>77|73<br>74<br>77|73<br>74<br>77|||73<br>76<br>~~78~~<br>~~77~~|73<br>76<br>~~78~~<br>~~77~~|73<br>76<br>~~78~~<br>~~77~~|73<br>76<br>~~78~~<br>~~77~~|73<br>76<br>~~78~~<br>~~77~~|||
||||||~~67~~|~~67~~|||||||||||||
||7<br>(n=<br>   3 r<br>       ht.<br>I, <br> h|–8<br>63<br>    un<br> T<br> 2<br> er|9<br>    s<br>h<br> 0<br> e|)<br>    th<br>e<br> 2<br> a|a<br> re<br> 6; <br>|t<br> a<br> <br>|(n<br>     ar<br> d<br> M<br> i|8<br>=<br>     e<br> e<br> i<br> s|.5<br>37<br>     r<br> r<br> cr<br> ti|9<br>     ig<br> is<br> o<br> n|)<br>     h<br>  f<br> s<br> g|t;<br>  ro<br> o<br>|(<br>      M<br>  z<br> ft,<br>  e|n<br>      i<br>  e<br> <br>  t|≥<br>=<br>      x<br>  n<br> 2<br>  h|9<br>10<br>      ed<br>  in<br> 0<br>  o|6<br> <br> <br> 2<br>  d|)<br>      is<br>   ev<br> 6;<br>  s|

verifier or judge (Cobbe et al., 2021; Lightman et al., 2023;
Zhang et al., 2025c; Zheng et al., 2023).

**3.5** **Training and Ablations**

**Overview.** This section studies how to train ACs and which
design choices matter most. We consider a controlled HotpotQA setting where the gold documents are randomly
placed among the top-20 BM25 results, which removes
retrieval errors as a confounding variable. We study several
design choices: whether general reconstruction precedes
task-specific tuning, whether the reader is adapted or fully
frozen, and how much the encoder size matters.

**Setup.** The reader is Qwen3-4B-Instruct-2507, which allows us to study all write modes, as it is a pure attention
model and thus supports All-Layer KVs. We report accuracy on 200 dev questions. For the reader-adaptation
ablation (Figure 7b), we train on about 90k questions instead (11,200 steps, one pass) and report accuracy on 1,000
dev questions; the text + LoRA reference is trained on the

**Harness/Model Co-Design at the Architectural Level via Programmable Latent Context**

same questions. The full recipe follows Section 2: 2,000
reconstruction steps on FineWeb-Edu (Penedo et al., 2024),
then 4,000 task steps on HotpotQA training questions, each
step on a batch of 8 examples. TTFT timings are for one
request on one RTX PRO 6000. We compare against the
reader given the same 20 documents as text, both untuned
and tuned with a LoRA trained on the same questions. Note
that unlike in Section 3.1, ACs and text always use the same
documents, meaning that this setting does not exercise our
advantage of being able to pass additional information with
fewer tokens. The default encoder is an adapted copy of the
reader, and the AC compression target is fixed at 10 _×_ . For
the encoder-size ablation, Qwen3-0.6B and Qwen3-1.7B
encoders write Input Embeddings.

**Results.** _Reconstruction_ _first_ (Figure 7a). With the full
recipe, all three write modes reach 68.5%. This is 15.5
points above the untuned reader on text (53.0%) and 2 points
below the reader with its own adapter on text (70.5%), while
reading 10 _×_ fewer tokens. Reconstruction is necessary for
Input Embeddings and Hidden Residuals: trained on the task
from scratch, they stall near 21%, close to the no-context
floor. All-Layer KVs learn the task without it (67.0%).

_Reader_ _adaptation_ (Figure 7b). Freezing the reader’s
adapter, so that only the encoder learns, isolates the value
of adapting the model. We find that with enough data, the
encoder alone suffices. Trained on about 90k questions with
the reader fully frozen, All-Layer KVs (trained from scratch,
as they do not need reconstruction) reach 75.2% and Hidden
Residuals 73.8%, against 75.7% for text with a reader LoRA
trained on the same questions. Input Embeddings are the
exception: with a frozen reader, their reconstruction already
stalls (held-out NLL of 2.3, versus 0.05 with the reader
trained), and task accuracy stays near 20%, the no-context
floor. That run was stopped after about 52k questions. With
the reader trained, Input Embeddings reach 73.5%.

_Encoder size_ (Figure 7c). Smaller encoders trade accuracy
for speed: the 0.6B and 1.7B encoders reach 60.0% and
66.0%, against 68.5% for the 4B, all above the untuned
reader on text. Their accuracy was still slowly rising when
training ended.

_Time_ _to_ _first_ _token_ (Figure 7d). ACs shorten the reader’s
