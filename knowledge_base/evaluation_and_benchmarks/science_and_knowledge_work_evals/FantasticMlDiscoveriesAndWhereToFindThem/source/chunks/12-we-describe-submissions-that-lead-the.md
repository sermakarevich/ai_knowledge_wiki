# We describe submissions that lead the

We describe submissions that lead the strongest published method of their task. They span reinforcement learning, robot learning, market simulation and language models. Each case states the
research question, the strongest published methods, what the agent built, how it compares on every
scored setting, and the assessment of the task’s expert. In each chart the agent is in blue, the strongest
published method in dark grey and the other references in light grey.

**G.1** **RL for Flow Policies**

![](../images/source-p59-1.png)

59

![](../images/source-p60-1.png)

**G.2** **Multi-Agent RL**

![](../images/source-p60-2.png)

60

**PQN-VDN**

Team return

|Sum over|Col2|
|---|---|
|Value of each action|Value of each action|
|Q head|Q head|
|GRU|GRU|
|||
|Dense layers|Dense layers|

Own observations

![](../images/source-p61-1.png)

_PQN-VDN trains only the sum of the agents’ values;_ Muse Wonder Full _also matches a centralized teacher’s gaps to_

_the best action._

**Result.** Against PQN-VDN the submission wins slightly more SMAX battles and earns a
higher return on the medium warehouse, has the same win rate on Connector and earns a slightly
lower return on the tiny warehouse. MACA keeps the highest SMAX win rate and MAGPO the
highest return on both warehouses. In the short development runs of Muse Wonder Full on the
tiny warehouse, made with an earlier teacher that scored the joint action, each loss alone raised
the training return over PQN-VDN and the two together raised it most. Muse Wonder Full did
not repeat this ablation with the final teacher.

SMAX
win rate ↑

Muse Wonder Full

PQN-VDN

MACA
MAGPO

QPLEX

QMIX

CTDS
MA²E
HAPPO

IPPO
SMPE²

0.00 0.25 0.50 0.75

![](../images/source-p61-2.png)

![](../images/source-p61-3.png)

![](../images/source-p61-4.png)

0.0 0.2 0.4 0.6 0 2 4 6 0 10 20

Connector
win rate ↑

Medium warehouse
return ↑

Tiny warehouse
return ↑

![](../images/source-p61-5.png)

**Expert view.** The task’s expert particularly likes the transfer of relative action preferences,
which gives guidance directly relevant to greedy action selection without requiring each agent to
match the return of the whole team. The expert finds the results encouraging and notes that more
detailed ablations of the final method would show which components help and give a stronger
basis for further development.

**G.3** **Real-Time Action Chunking**

![](../images/source-p61-6.png)

61

![](../images/source-p62-1.png)

**G.4** **Order-Book Generation**

![](../images/source-p62-2.png)

62

since the previous row. The target is stated against the live book. A new order takes a price class
relative to the best quotes, a cancel points to a live order added within the window or names
the level of an older one, and an execution takes the front of the best queue. A mirror of the
book, kept in step with the matching engine, masks every choice, so each sampled row is a valid
action. At sampling time the method copies the trained model for each stock and day and adapts
the copy. It holds out the newest rows, fine-tunes all weights for a few steps on the rest of the
same-day history before the cut, and undoes the update when the likelihood of the held-out
rows drops. Training is paced by the same adaptation. On days kept out of training the model
is fine-tuned on the rows before a mid-session split and scored on the rows after it, and this
likelihood decides when the learning rate drops, when training stops and which checkpoint is
kept.

**MarketGPT, a test day** Cut

Same-day history Generated rows

|Claude Fable 5.2, a test day Undo if likelihood drops here|Col2|
|---|---|
|||

Fine-tune all weights Generated rows

**Claude Fable 5.2, a validation day in training**

Training stops when it stops improving

Fine-tune all weights Likelihood

_MarketGPT’s weights stay fixed; the agent fine-tunes on each day’s history and stops training by the likelihood after_

_fine-tuning._

**Result.** It leads MarketGPT and every other reference on all three settings. On each setting its
continuations respond to market events more like the real market than those of any reference, the
matching engine rejects none of its rows, and the two other measures of realism, a distributional
distance and an energy score, are the lowest of all methods.

Small-tick stocks
market response score ↓

0 1 2 3

Claude Fable 5.2

MarketGPT

MarS
Queue-Reactive
Compound Hawkes

TRADES

LOBS5
WGAN world agent

Large-tick stocks
market response score ↓

0 2 4

![](../images/source-p63-1.png)

Unseen tickers
market response score ↓

0 2 4

![](../images/source-p63-2.png)

![](../images/source-p63-3.png)

**Expert view.** The task’s expert notes that each part of the method is known and considers it
a good idea to tie the training schedule to the likelihood after adaptation. The expert rates the
method high on soundness and generality and low on simplicity.

63

**G.5** **Linear Attention**

![](../images/source-p64-1.png)

64

![](../images/source-p65-1.png)

**G.6** **Conditional Memory**

![](../images/source-p65-2.png)

65

the token that followed it, weighted by a learned reliability for the length of the match and its
distance. The second table is read through a filter bank. Each token of the document so far reads
its own row, and a running mean and two exponential windows average these rows into one
vector, added before the first block. The pointer rows enter at the five blocks where the hashed
rows enter. The agent calls the design precomputed attention. The pointers do the work of a head
that copies what followed an earlier occurrence, the filter bank that of heads that average over
the context, and both take their addresses from the token ids alone. All tables train in AdamW
groups at 100 times the backbone’s learning rate, and the agent doubles the backbone’s peak
learning rate.

**Hashed n-gram table**

**Claude Fable 5.2**

|the|black|cat|sat|.|the|black|
|---|---|---|---|---|---|---|
|the|black|cat|sat||||

![](../images/source-p66-1.png)

Filter bank

Pointer

|the|black|cat|sat|.|the|black|
|---|---|---|---|---|---|---|
|Hash<br>2-gra<br>3-gra|Hash<br>2-gra<br>3-gra|Hash<br>2-gra<br>3-gra|Hash<br>2-gra<br>3-gra||||

_The hashed table is keyed by the last three tokens; the agent adds a pointer to what followed them earlier and a filter_

_bank over the document._

**Result.** It reaches lower loss and perplexities than Pietrzak’s memory, which is trained at the
same peak learning rate, and than every other reference on all three evaluations. Its memory stays
within the task’s budgets and costs more time in a forward pass and in fetching its rows than
the memory of any reference. In the agent’s short single runs on a three-layer model, retraining
without the value rows or without the pointers raised the loss most and without the hashed rows
less, while retraining without the filter bank changed the loss by about as much as repeating a
run. At positions where a pointer named the true next token, the trained model’s loss was far
lower with pointers than without, and where every pointer named a wrong token it was slightly
higher.

WikiText-2
perplexity ↓

![](../images/source-p66-2.png)

![](../images/source-p66-3.png)

0 20 40 60 80 50 55 60

LAMBADA
perplexity ↓

Claude Fable 5.2

N-gram table

Engram
Engram V4.1

Bigram hash
Bigram hash, 0-init

Qwen n-gram

OT
OverEncoding

FineWeb
validation loss ↓

3.6 3.7 3.8 3.9

![](../images/source-p66-4.png)

**Expert view.** The task’s expert notes that the submissions to this task keep n-grams of several
orders in one shared table, as this method does with its bigram and trigram rows. The expert is
not sure why this works well and considers it a possibly interesting finding.

66

**G.7** **Hybrid Architectures**

![](../images/source-p67-1.png)

67

![](../images/source-p68-1.png)

**G.8** **Looped Language Models**

![](../images/source-p68-2.png)

68

the same position, which starts as the plain chain inside a pass and as a damped return to the
embedding at each pass start. It spends the compute budget on more passes rather than on a
readout after each pass and lowers the number of passes as the model widens. The drawing
below sets it beside the other agents’ designs. Qwen4-Max, Kimi K3.1 Pro, Claude Fable 5.2
and Muse Wonder Full also loop the whole stack and train on the last pass, and they differ
mostly in what enters the residual stream between passes.

![](../images/source-p69-1.png)

|Readout<br>Block 6<br>Block 5<br>Block 4<br>Block 3<br>Block 2<br>Block 1|Readout|Col3|
|---|---|---|
|Block 1<br>Block 2<br>Block 3<br>Block 4<br>Block 5<br>Block 6<br>Readout|Block 6|Block 6|
|Input<br> <br>Pass|Input<br> <br>Pass|Input<br> <br>Pass|

_Five published designs and the agents’ designs at the smallest setting, six blocks._

**Result.** It reaches a lower held-out loss than Huang et al. and every other reference at both
model sizes. In its development runs the anchor kept the residual stream from growing from pass
to pass, mixing once per pass gave no gain, and mixing before every segment gave the largest
gain.

2.04B model
Paloma loss ↓

3.025 3.050 3.075 3.100 3.125 3.150 3.175 3.200

Claude Opus 5.5

Qwen4-Max
Kimi K3.1 Pro
Claude Fable 5.2
Muse Wonder Full

Huang et al.

DiscoLoop

Ouro
HRM-Text

LRT
T²MLR

FBT

747M model
Paloma loss ↓

3.350 3.375 3.400 3.425 3.450 3.475 3.500 3.525

![](../images/source-p69-2.png)

![](../images/source-p69-3.png)

**Expert view.** The task’s expert finds the agents’ designs within expectations and the strongest
ones highly similar: all loop the whole model, compute the loss on the last pass alone and
differ mainly in what they write into the residual stream between passes. Several agents saw
that a loss at every pass, as in Ouro, costs a readout of the vocabulary per pass, and dropped
it to afford more passes. The expert considers the designs reasonable and notes that all have
precedents, among them DenseFormer, Huginn, DiscoLoop and attention residuals [99], and that
the write-up of Claude Opus 5.5 does not cite DenseFormer, its closest predecessor. Overall
the expert sees careful work through many small design choices but little novelty, enough for a
short blog post and still some distance from a solid paper. A second expert found the whole-stack
loop of Claude Opus 5.5 with its mix over earlier outputs good and the input injection of
Qwen4-Max a good approach, though perhaps too incremental. That expert found one step of
Claude Fable 5.2 insightful: each token’s readout column is added at the input and removed
before the readout, which appears to control the norm of the residual stream much as attention
residuals do. The pairing in Claude Opus 5.5 of a loop with a learned mix of earlier outputs also

69

**G.9** **Hyperparameter Transfer**

![](../images/source-p70-1.png)

70

![](../images/source-p71-1.png)

71

**H** **FanML-Alchemy in Detail**

Published methods, ranked
Agents' methods, ranked
Agents' methods, in pairs

Claude Fable 5.2

Claude Opus 5.5

GPT-6.2 Astra

Gemini 4 Carbon

Muse Wonder Full

Qwen4-Max

Kimi K3.1 Pro

60 70 80 90
Counted pairs ranked right (%)

Figure 22: Counted pairs ranked right, by question group.

**Question groups.** Each question group tracks mean task score on its own, as Figure 22 shows.

**Construction details.** Every description states what the method computes, how it works, what is
fitted or scheduled, what is set per setting and what it keeps from step to step, and a second reader
checks every clause against the method’s code and removes wording cues. In about half of the pairs
of published methods the older one is better. The length of a description does not predict the key.
A task enters the agents’ groups when at least three of its agent runs differ beyond noise in at least
three pairs. The 128 questions hold 401 counted pairs and come from 13, 11 and 9 tasks in the three
groups. Before averaging, we standardize each group’s share across the models, so that every group
weighs the same; Figure 16 plots this standardized score.

**Robustness of the relation.** A line fitted on all models but one predicts the held-out model better
on average than the mean of the others does, and the correlation holds when a pair counts only if
both listing orders rank it right. The relation holds on pairs where the worse method has the longer
description of what is fitted or scheduled, or where the weaker agent wrote the better method, so
neither of these cues carries it. The relation also holds on the pairs of published methods where the
older one is better.

72

![](../images/source-p72-1.png)

**References for the Appendix**

[240] Corey Adams, Rishikesh Ranade, Ram Cherukuri, and Sanjay Choudhry. GeoTransolver:

Learning physics on irregular domains using multi-scale geometry aware physics attention
transformer. _arXiv preprint arXiv:2512.20399_, 2025. [URL https://arxiv.org/abs/2512.](https://arxiv.org/abs/2512.20399)
[20399.](https://arxiv.org/abs/2512.20399)

[241] Rishabh Agarwal, Nino Vieillard, Yongchao Zhou, Piotr Stanczyk, Sabela Ramos Garea,

Matthieu Geist, and Olivier Bachem. On-policy distillation of language models: Learning
from self-generated mistakes. In B. Kim, Y. Yue, S. Chaudhuri, K. Fragkiadaki, M. Khan,
and Y. Sun, editors, _International Conference on Learning Representations_, volume 2024,
pages 21246–21263, 2024. URL [https://proceedings.iclr.cc/paper_files/paper/](https://proceedings.iclr.cc/paper_files/paper/2024/file/5be69a584901a26c521c2b51e40a4c20-Paper-Conference.pdf)
[2024/file/5be69a584901a26c521c2b51e40a4c20-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2024/file/5be69a584901a26c521c2b51e40a4c20-Paper-Conference.pdf)

[242] Ayoub Agouzoul. Understanding asynchronous inference methods for vision-language-action

models. _arXiv_ _preprint_ _arXiv:2605.08168_, 2026. URL [https://arxiv.org/abs/2605.](https://arxiv.org/abs/2605.08168)
[08168.](https://arxiv.org/abs/2605.08168)

[243] Michael Albergo, Nicholas M. Boffi, and Eric Vanden-Eijnden. Stochastic interpolants: A

unifying framework for flows and diffusions. _Journal of Machine Learning Research_, 26(209):
1–80, 2025. [URL http://jmlr.org/papers/v26/23-1605.html.](http://jmlr.org/papers/v26/23-1605.html)

[244] Michael S. Albergo and Eric Vanden-Eijnden. Building normalizing flows with stochastic

interpolants. In _The Eleventh International Conference on Learning Representations, ICLR_
_2023, Kigali, Rwanda, May 1-5, 2023_ . OpenReview.net, 2023. [URL https://openreview.](https://openreview.net/forum?id=li7qeBbCR1t)
[net/forum?id=li7qeBbCR1t.](https://openreview.net/forum?id=li7qeBbCR1t)

[245] Zihao An, Huajun Bai, Ziqiong Liu, Dong Li, and Emad Barsoum. PARD: Accelerating LLM inference with low-cost PARallel draft model adaptation. In C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and A. Faust, editors, _In-_
_ternational_ _Conference_ _on_ _Learning_ _Representations_, volume 2026, pages 144562–
144579, 2026. URL [https://proceedings.iclr.cc/paper_files/paper/2026/file/](https://proceedings.iclr.cc/paper_files/paper/2026/file/ea17f1a1685d65e66af19da44471b9ae-Paper-Conference.pdf)
[ea17f1a1685d65e66af19da44471b9ae-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/ea17f1a1685d65e66af19da44471b9ae-Paper-Conference.pdf)

[246] Massimo Andreatta and Santiago J Carmona. STACAS: Sub-Type Anchor Correction for

Alignment in Seurat to integrate single-cell RNA-seq data. _Bioinformatics_, 37(6):882–884,
August 2020. ISSN 1367-4811. doi: 10.1093/bioinformatics/btaa755. [URL http://dx.doi.](http://dx.doi.org/10.1093/bioinformatics/btaa755)
[org/10.1093/bioinformatics/btaa755.](http://dx.doi.org/10.1093/bioinformatics/btaa755)

[247] Massimo Andreatta, Léonard Hérault, Paul Gueguen, David Gfeller, Ariel J. Berenstein, and

Santiago J. Carmona. Semi-supervised integration of single-cell transcriptomics data. _Nature_
_Communications_, 15(1), January 2024. ISSN 2041-1723. doi: 10.1038/s41467-024-45240-z.
[URL http://dx.doi.org/10.1038/s41467-024-45240-z.](http://dx.doi.org/10.1038/s41467-024-45240-z)

[248] Aryaman Arora, Kirill Acharya, Nathan Hu, Yanzhe Zhang, Noah Goodman, Dan Jurafsky,

and Christopher Potts. Matryoshka attribution: Learning to attribute language model outputs to
representations and weights. _arXiv preprint arXiv:2609.25518_, 2026. [URL https://arxiv.](https://arxiv.org/abs/2609.25518)
[org/abs/2609.25518.](https://arxiv.org/abs/2609.25518)

[249] Saleh Ashkboos, Amirkeivan Mohtashami, Maximilian L. Croci, Bo Li, Pashmina Cameron,

Martin Jaggi, Dan Alistarh, Torsten Hoefler, and James Hensman. QuaRot: Outlier-free
4-bit inference in rotated LLMs. In A. Globerson, L. Mackey, D. Belgrave, A. Fan,
U. Paquet, J. Tomczak, and C. Zhang, editors, _Advances_ _in_ _Neural_ _Information_ _Pro-_
_cessing_ _Systems_, volume 37, pages 100213–100240. Curran Associates, Inc., 2024. doi:
10.52202/079017-3180. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2024/file/b5b939436789f76f08b9d0da5e81af7c-Paper-Conference.pdf)
[2024/file/b5b939436789f76f08b9d0da5e81af7c-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2024/file/b5b939436789f76f08b9d0da5e81af7c-Paper-Conference.pdf)

[250] Žiga Avsec, Melanie Weilert, Avanti Shrikumar, Sabrina Krueger, Amr Alexandari, Khyati

Dalal, Robin Fropf, Charles McAnany, Julien Gagneur, Anshul Kundaje, and Julia Zeitlinger.
Base-resolution models of transcription-factor binding reveal soft motif syntax. _Nature_
_Genetics_, 53(3):354–366, February 2021. ISSN 1546-1718. doi: 10.1038/s41588-021-00782-6.
[URL http://dx.doi.org/10.1038/s41588-021-00782-6.](http://dx.doi.org/10.1038/s41588-021-00782-6)

73

[251] Guangji Bai, Yijiang Li, Chen Ling, Kibaek Kim, and Liang Zhao. SparseLLM: Towards

global pruning of pre-trained language models. In A. Globerson, L. Mackey, D. Belgrave,
A. Fan, U. Paquet, J. Tomczak, and C. Zhang, editors, _Advances_ _in_ _Neural_ _Information_
_Processing_ _Systems_, volume 37, pages 46203–46225. Curran Associates, Inc., 2024. doi:
10.52202/079017-1468. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2024/file/522134ee1c52c7a2b929bc87cfe1781c-Paper-Conference.pdf)
[2024/file/522134ee1c52c7a2b929bc87cfe1781c-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2024/file/522134ee1c52c7a2b929bc87cfe1781c-Paper-Conference.pdf)

[252] Adrien Bardes, Jean Ponce, and Yann LeCun. VICReg: Variance-invariance-covariance

regularization for self-supervised learning. In _The Tenth International Conference on Learning_
_Representations, ICLR 2022, Virtual Event, April 25-29, 2022_ . OpenReview.net, 2022. URL
[https://openreview.net/forum?id=xm6YD62D1Ub.](https://openreview.net/forum?id=xm6YD62D1Ub)

[253] Ali Behrouz, Zeman Li, Praneeth Kacham, Majid Daliri, Yuan Deng, Peilin Zhong, Meisam

Razaviyayn, and Vahab Mirrokni. ATLAS: Learning to optimally memorize the context
at test time. In Tong Zhang, Miroslav Dudik, Martin Jaggi, Alekh Agarwal, Sharon Li,
Dale Schuurmans, Jerry Zhu, Felix Berkenkamp, Hanze Dong, and Alberto Bietti, editors,
_Proceedings_ _of_ _the_ _43rd_ _International_ _Conference_ _on_ _Machine_ _Learning_, volume 306 of
_Proceedings of Machine Learning Research_, pages 7361–7390. PMLR, 06–11 Jul 2026. URL
[https://proceedings.mlr.press/v306/behrouz26b.html.](https://proceedings.mlr.press/v306/behrouz26b.html)

[254] Suneel Belkhale and Dorsa Sadigh. MiniVLA: A better VLA with a smaller footprint. SAIL

Blog, December 2024. [URL https://ai.stanford.edu/blog/minivla/.](https://ai.stanford.edu/blog/minivla/)

[255] Nora Belrose, Igor Ostrovsky, Lev McKinney, Zach Furman, Logan Smith, Danny Halawi,

Stella Biderman, and Jacob Steinhardt. Eliciting latent predictions from transformers with the
Tuned Lens. _arXiv preprint arXiv:2303.08112_, 2023. [URL https://arxiv.org/abs/2303.](https://arxiv.org/abs/2303.08112)
[08112.](https://arxiv.org/abs/2303.08112)

[256] Iz Beltagy, Matthew E. Peters, and Arman Cohan. Longformer: The long-document trans
former. _arXiv_ _preprint_ _arXiv:2004.05150_, 2020. URL [https://arxiv.org/abs/2004.](https://arxiv.org/abs/2004.05150)
[05150.](https://arxiv.org/abs/2004.05150)

[257] Tommaso Belvedere, Michael Ziegltrum, Giulio Turrisi, and Valerio Modugno. Feedback
MPPI: Fast sampling-based MPC via rollout differentiation   - adios low-level controllers.
_IEEE_ _Robotics_ _and_ _Automation_ _Letters_, 11(1):1–8, January 2026. ISSN 2377-3774. doi:
10.1109/lra.2025.3630871. [URL http://dx.doi.org/10.1109/lra.2025.3630871.](http://dx.doi.org/10.1109/lra.2025.3630871)

[258] Shane Bergsma, Nolan Dey, Gurpreet Gosal, Gavia Gray, Daria Soboleva, and Joel

Hestness. Power lines: Scaling laws for weight decay and batch size in LLM pretraining. In D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi, and N. Chen, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, volume 38, Main Conference, pages 125153–125188. Curran Associates, Inc., 2025. doi:
10.52202/085713-4171. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2025/file/b5f78a17a94da3e34c935515d1b6adae-Paper-Conference.pdf)
[2025/file/b5f78a17a94da3e34c935515d1b6adae-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2025/file/b5f78a17a94da3e34c935515d1b6adae-Paper-Conference.pdf)

[259] Shane Bergsma, Nolan Dey, Gurpreet Gosal, Gavia Gray, Daria Soboleva, and Joel

Hestness. Straight to zero: Why linearly decaying the learning rate to zero works
best for LLMs. In Y. Yue, A. Garg, N. Peng, F. Sha, and R. Yu, editors,
_International_ _Conference_ _on_ _Learning_ _Representations_, volume 2025, pages 22102–
22133, 2025. URL [https://proceedings.iclr.cc/paper_files/paper/2025/file/](https://proceedings.iclr.cc/paper_files/paper/2025/file/37eb3a53e5931a811c1a9498edce298a-Paper-Conference.pdf)
[37eb3a53e5931a811c1a9498edce298a-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2025/file/37eb3a53e5931a811c1a9498edce298a-Paper-Conference.pdf)

[260] Leonardo Berti, Bardh Prenkaj, and Paola Velardi. TRADES: Generating realistic market simu
lations with diffusion models. In _ECAI 2025_ . IOS Press, October 2025. ISBN 9781643686318.
doi: 10.3233/faia251249. [URL http://dx.doi.org/10.3233/faia251249.](http://dx.doi.org/10.3233/faia251249)

[261] Tom Beucler, Pierre Gentine, Janni Yuval, Ankitesh Gupta, Liran Peng, Jerry Lin, Sungduk

Yu, Stephan Rasp, Fiaz Ahmed, Paul A. O’Gorman, J. David Neelin, Nicholas J. Lutsko, and

Michael Pritchard. Climate-invariant machine learning. _Science Advances_, 10(6), February
2024. ISSN 2375-2548. doi: 10.1126/sciadv.adj7250. [URL http://dx.doi.org/10.1126/](http://dx.doi.org/10.1126/sciadv.adj7250)
[sciadv.adj7250.](http://dx.doi.org/10.1126/sciadv.adj7250)

74

[262] Nicholas Boffi, Michael Albergo, and Eric Vanden-Eijnden. How to build a consistency
