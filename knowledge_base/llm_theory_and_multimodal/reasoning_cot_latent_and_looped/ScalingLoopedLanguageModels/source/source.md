# Scaling Looped Language Models: Regularization and Efficiency in Depth
Source: https://arxiv.org/pdf/2612.13385
Kind: pdf
Fetched: 2026-12-10T16:37:19.541567+00:00
Tool: pdfparse

## **Scaling Looped Language Models:** **Regularization and Efficiency in Depth**

Boyi Zeng [1] _[,]_ [2] _[,]_ [∗] Jianyu Wei [1] Bo Yang [1] Zekang Li [1]

Shijie Cao [1] Zhouhan Lin [2] Fuli Luo [1] _[,]_ [⋄] _[,]_ [†]


1LLM-Core Xiaomi 2LUMIA Lab, Shanghai Jiao Tong University

### **Abstract**


Looped language models execute a block of layers more than once with shared weights, which

adds computational depth without adding parameters. Controlled studies have so far stopped at
tens of billions of parameters. We **scale looping to a 700B-parameter mixture-of-experts (MoE)**
**language model** built on the **HySparse2** architecture: we add a second pass over a 22-layer block

of its self-decoder, fine-tune on agentic trajectories, and compare three loops with the unlooped

model and depth upcycling, which gives the second pass its own copy of the block. The best of
the three, the _expert-tied loop_, shares only the experts between its two passes; we call HySparse2
with this loop **MiMiMo** . At this scale, looping is **parameter-efficient** : this loop adds 0.74% to

the parameter count, yet ends with the lowest validation and held-out losses of all models and
matches depth upcycling, which adds 38%, on three agentic benchmarks. It is **self-regularizing** :
on trajectories seen up to eight times, the looped model ends with a _higher_ training loss than the
unlooped model but an 11% _lower_ validation loss, a gain that grows with repetition; under heavier

training of a smaller model, where depth without shared weights overfits, the loop overtakes
depth upcycling. And it is **token-efficient** : the looped model’s pass rates are 8.5 to 20.9 points

higher than the unlooped model’s with 11% to 36% fewer generated tokens per rollout.


Model loop Depth upcycling Expert-tied loop Vanilla



**(a) Parameter-efficient**


Equal FLOPs: best loop, on par with upcycling



**(b) Self-regularizing**


Fits less, generalizes better

|Col1|van|Train<br>illa|ing l|oss|+0.01|4|
|---|---|---|---|---|---|---|
||||||||
||Va|lida|tion l|oss|−0.07|2|
||||||||
||||||||



27 40 54 67 87
Training tokens (B)



**(c) Token-efficient**


Higher pass rates, fewer tokens



|Deep<br>Auto<br>Intern|SWE<br>23.0<br>matio<br>3<br>al|44.0<br>nBenc<br>5.8<br>44.3<br>40.5<br>49.|
|---|---|---|
||||


0 20 40

Pass rate (%)



![](../images/source-p1-1.png)

**+38%**


0.070

0.072



|DeepS<br>Autom<br>Intern|WE<br>ation<br>al|37.2<br>45.1<br>44.0<br>Bench<br>40.5<br>44.8<br>44.3<br>48.2<br>47.2<br>49.7|
|---|---|---|
||||


0 20 40

Pass rate (%)



0.05


0.00


−0.05


−0.10



|Col1|−32<br>−<br>−36|%<br>11%<br>%|
|---|---|---|
||||


0 50 100%

Tokens per rollout



**Figure** **1** **Looping** **in** **a** **700B-parameter** **model** **is** **parameter-efficient,** **self-regularizing,** **and** **token-efficient.**
Supervised fine-tuning (SFT) of an MoE model on agentic trajectories seen up to eight times, for 87B tokens. **(a)** Three

ways to add a second pass over a 22-layer block, at equal FLOPs: the model loop shares every weight between the two

passes, depth upcycling nothing, and the expert-tied loop (the loop of MiMiMo) only the experts. Added parameters,

loss gains over the unlooped (vanilla) model on unseen trajectories from the training sources (validation) and from
other sources (held-out), and pass rates. **(b,** **c)** The expert-tied loop against the vanilla model. **(b)** Differences in
training and validation loss. **(c)** Pass rates, and tokens generated per rollout relative to the vanilla model.


∗Work done during an internship at Xiaomi. ⋄Corresponding author. †Team Lead.

### **1 Introduction**

Looped language models execute a block of layers several times per token, with shared weights (Bae

et al., 2025; Dehghani et al., 2019; Giannou et al., 2023; Lan et al., 2020). A loop adds com
putational depth, in training and at test time, without adding parameters (Geiping et al., 2025;

Saunshi et al., 2025; Zhu et al., 2025b). So far, however, controlled comparisons of looped

models have reached at most tens of billions of parameters, and most of these models were trained

from scratch (Chen et al., 2026b; Csordás et al., 2024; Gao et al., 2026; Sun et al., 2026; Wang

et al., 2026b). Two questions remain open: which loop one should build in a model an order of

magnitude larger, and whether it still pays off there, on the agentic tasks that such models are

trained for.


We scale looping to a mixture-of-experts (MoE) language model with about 700B parameters,


built on the HySparse2 architecture (Wei et al., 2026), and compare three loops under controlled

conditions; to our knowledge, this is the first controlled study of looping at this scale. Each loop

adds a second pass over a 22-layer block of the pretrained model’s self-decoder, and all models

are fine-tuned on the same long-horizon agentic trajectories (Figure 1). The loops differ in the

order of execution and in what the two passes share (Figure 2b). We compare them with the

unlooped model and with depth upcycling, which adds the same second pass but gives it weights

of its own, and we repeat the comparison under heavier training of a smaller model, in continued

pretraining and from scratch.


How a loop is built matters (Section 3): looping over the whole block generalizes better than

repeating each layer in place, and in the 700B model the loop that works best shares only the

experts between its two passes. We call it the _expert-tied loop_ ; below, “the loop” refers to it. The
resulting architecture, **MiMiMo**, combines HySparse2 attention, a loop over the self-decoder, and

experts tied between the two passes (Figure 2a). We find that looping pays off at this scale, on

three counts:


- **Parameter-efficient (Section 3).** The loop adds 0.74% to the parameter count. Depth upcycling

adds 38% for the same second pass at the same compute; after fine-tuning, the loop has

the lowest validation and held-out losses of all models and matches upcycling on all three

benchmarks, with one-fiftieth of the added parameters (Figures 1a and 5).


- **Self-regularizing (Section 4).** A loop regularizes by its structure alone. High-quality data are

scarce and are therefore trained on repeatedly; on trajectories seen up to eight times, the loop

ends with a _higher_ training loss than the unlooped (vanilla) model, yet its validation loss is
0.072 (11%) _lower_, and the gain grows with repetition (Figures 1b and 6). What regularizes

is the sharing, not the depth: under the heavier training of a smaller model, depth without

shared weights overfits, and the loop overtakes depth upcycling (Figures 7 and 8).


- **Token-efficient (Section 5).** With the loop, the model does more with fewer tokens. It solves

44.0% of DeepSWE rollouts against 23.0% for the vanilla model and is ahead on two further

benchmarks, with 11% to 36% fewer generated tokens per rollout (Figures 1c and 9).

### **2 Setup**


**Base model.** We study an MoE language model with about 700B parameters (about 24B active

per token) and 47 layers, numbered 0–46, built on the HySparse2 architecture (Wei et al., 2026).

The first half, layers 0–23, is the self-decoder of a YOCO-style design (Sun et al., 2024), with

sliding-window attention everywhere except at two global layers, 11 and 23. The second half, the

cross-decoder, computes no keys and values from its own hidden states: its global layers build


2

**(a)** The MiMiMo architecture



![](../images/source-p3-1.png)




|Col1|Col2|
|---|---|
|L2|L3|






|Col1|Col2|
|---|---|
|L2|L2|


|Col1|Col2|
|---|---|
|L3|L3|


|Col1|Col2|
|---|---|
|L23|L23|






|Col1|Col2|
|---|---|
|L2|L3|


|Col1|Col2|
|---|---|
|L2|L3|









**(b)** What is repeated and what is shared


**Vanilla** 47 layer executions


**Layer loop** 69 layer executions, no added parameters


**Model loop** 69 layer executions, no added parameters


pass 1 pass 2: reads the output of pass 1


**Expert-tied loop (MiMiMo)** 69 layer executions, +0.74% parameters

|Col1|Col2|
|---|---|
|L2|L3|


|Col1|Col2|
|---|---|
|L2|L3|



**Depth upcycling** 69 layer executions, +38% parameters






|Col1|Col2|
|---|---|
|L2|L3|


|Col1|Col2|
|---|---|
|L2|L3|





the same weights (tied)

a separate copy (not tied)



Embeddings


KV bridging KV reuse



attention, router, norms

experts (98% of parameters)



**Figure 2** **The MiMiMo architecture and the models we compare.** **(a)** MiMiMo has the attention layout

of HySparse2 and executes layers 2–23 of its self-decoder twice: the arrow sends the output of layer 23

back to layer 2, and the two passes share the experts. Without the arrow this is the vanilla model. The
cross-decoder reads the second pass through KV bridging (blue) and KV reuse (green). **(b)** The layers of

each model in their order of execution. A color is a set of weights: a cell that is orange again is the same

weights executed again, and purple is a second copy with weights of its own. The layer loop repeats each

layer in place. The model loop, the expert-tied loop, and upcycling repeat the block as a whole, and their

two passes share every weight, only the experts, and nothing, respectively. The expert-tied loop, framed, is

the loop of MiMiMo and “the loop” of the text.


theirs from the inputs of layers 11 and 23 (KV bridging), and its sparse layers reuse those of the

global layer below them (KV reuse; Figure 2a). In an MoE layer a router sends each token to 8 of

384 _experts_, which hold 98% of the parameters of the layers we loop over.


**Three** **loops.** Each loop starts from the pretrained model and executes layers 2–23 twice, 69

layers per token instead of 47. The loops differ in the order of execution and in what the two

passes share (Figure 2b). The _layer loop_ (Gao et al., 2026) applies each layer of the block twice in
place, with the same weights, the Sequence order of Takase and Kiyono (2023). The _model loop_

is the standard looped transformer: it executes the block twice as a whole, the second pass reads

the output of the first, and the two passes share every weight. Neither adds parameters. The

_expert-tied loop_ executes the block in the order of the model loop, but its two passes share only

the experts. Each pass has its own copy of everything else in a layer, such as attention, the router,

and normalization; both copies start from the pretrained layer, and the extra copy adds 0.74% to

the parameter count. The expert-tied loop gives the best results in the 700B model (Section 3),

so we report the main results for it. MiMiMo is the HySparse2 model with this loop (Figure 2a;

Figure A.1 shows it unrolled).


**Models we compare with.** Two models start from the same pretrained checkpoint as the loops.
The _vanilla_ model has no second pass. _Depth upcycling_ ( _upcycling_ below) applies upcycling (Ko
matsuzaki et al., 2023) to depth: it copies layers 2–23 and trains the two copies separately, as

in depthwise stacking (Du et al., 2024) and depth up-scaling (Kim et al., 2024). It executes 69


3

layers per token in the order of the loop, but its two passes share no layer weights, and it has 38%

more parameters. We compare all models at equal training tokens.


**Fine-tuning on agentic trajectories.** All models are trained by supervised fine-tuning (SFT) on

long-horizon agentic trajectories (about 84K tokens on average) from 158 sources in software

engineering, design, general assistance, computer use, and research. Such data are scarce, and

the data recipe trains each source between one and eight times. All models see the same samples

in the same order with the same hyperparameters. Training runs for 87B tokens, and we evaluate

checkpoints at 27B, 40B, 54B, 67B, and 87B tokens; from 50B tokens on, 92% of the samples in a

batch are repeated ones. The layer loop was stopped early; its last checkpoint is at 67B tokens.


**Evaluation.** We run three agentic benchmarks: DeepSWE (Huang et al., 2026), 113 repository
level software-engineering tasks; AutomationBench (Shepard and Salimans, 2026), 600 business
workflow tasks; and an internal feature-request benchmark of 200 tasks in 167 repositories. A

rollout is one attempt at a task; besides the pass rate we report the mean number of tokens that

the model generates per rollout, reasoning included, and the mean number of model requests.

We also measure the loss on trajectories that no model is trained on. The _validation_ set has 8555


unseen trajectories from the training sources, grouped by how often the recipe trains their source

(once, 2–3, 4–6, or 8 times). The _held-out_ set has 5047 trajectories from 36 sources outside the


training mixture. Losses are next-token cross-entropies (natural logarithm) averaged over all

supervised tokens of a set. Appendices A and B give details, and Appendix E the full results.


**Continued pretraining and pretraining from scratch.** Two further runs train a smaller model more

heavily, on repeated text: a 12-layer model of the same family (24B parameters) is trained on

162B tokens of web and code text, 85% of them from a high-quality subset that is read about

seven times. The _continued-pretraining run_ starts from the model’s pretrained checkpoint, the
_from-scratch run_ from random initialization. The second pass covers layers 1–6, and the loops are

defined as in the SFT run. The continued-pretraining run also trains upcycling. The from-scratch

run, with no trained block to copy, trains instead an _18-layer model_ : each of its 18 layer executions

per token has weights of its own, all initialized independently. For both runs we report the

validation loss on the sources of the repeated data and on the other sources, and the held-out loss

(Appendix C).

### **3 What to Repeat and What to Share**


**How a loop is built matters.** **Looping over the whole block generalizes better than repeating**
**each** **layer** **in** **place.** **In** **a** **pretrained** **model,** **sharing** **only** **the** **experts** **gives** **better** **results**
**than sharing every weight.** **With one-fiftieth of the added parameters of upcycling, which**
**shares nothing, the expert-tied loop ends with the lowest validation and held-out losses of**
**all models and matches upcycling on the benchmarks** (Figures 3, 4, and 5).


**Repeat** **the** **whole** **block,** **not** **each** **layer.** The layer loop and the model loop execute the same

layers the same number of times, with the same weights and compute; they differ only in the order

of execution. At its last checkpoint, at 67B tokens, the layer loop is 0.027 below the vanilla model

in validation loss, half of the model loop’s gain of 0.053, and behind it on all three benchmarks,

with 22.7% against 38.9% on DeepSWE (Figure 3, Table E.1). The model loop is also ahead of

the layer loop in validation and held-out loss at all six checkpoints of both runs of the 12-layer

model (Figure 4, Tables E.2 and E.3).


4

(c) DeepSWE pass rate


27 40 54 67 87
Training tokens (B)



0.64


0.62


0.60


0.58


0.56


0.54



(a) Validation loss


27 40 54 67 87
Training tokens (B)



1.75


1.74


1.73


1.72


1.71


1.70



(b) Held-out loss


27 40 54 67 87
Training tokens (B)



50


40


30


20


10


0



![](../images/source-p5-1.png)

![](../images/source-p5-2.png)

![](../images/source-p5-3.png)

**Figure 3** **In the SFT run the expert-tied loop generalizes best of the three loops, and the layer loop**
**worst.** The layer loop was stopped after its checkpoint at 67B tokens. **(a)** Validation loss. **(b)** Held-out loss.
**(c)** Pass rate on DeepSWE.



(a) Sources of the repeated data
2× 4× 6×



(c) Held-out data
2× 4× 6×

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|vani|
|---|---|---|---|---|---|---|---|---|---|
|||||||||||
|||||||||||
|||||||||||
|||||||||||
|||||||||||



27 81 162
Training tokens (B)



(b) Other sources
2× 4× 6×

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|vanil|
|---|---|---|---|---|---|---|---|---|---|
|||||||||||
|||||||||||
|||||||||||
|||||||||||
|||||||||||
|||||||||||



27 81 162
Training tokens (B)



0.00


−0.05


−0.10


−0.15


−0.20



0.00


−0.01


−0.02


−0.03


−0.04



0.00


−0.02


−0.04


−0.06



|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|vanil|
|---|---|---|---|---|---|---|---|---|---|
|||||||||||
|||||||||||
|||||||||||
|||||||||||
|||||||||||


27 81 162
Training tokens (B)



**Figure 4** **In continued pretraining the three loops rank as in the SFT run.** Losses are differences from
the vanilla model; top labels mark 2, 4, and 6 completed readings of the repeated data. **(a, b)** Validation
loss on the sources of the repeated data and on the other sources. **(c)** Held-out loss.


**In a pretrained model, share only the experts.** In the SFT run the expert-tied loop’s validation and

held-out losses are lower than the model loop’s at every checkpoint (Figure 3a, b), and it ends

ahead on all three benchmarks, on DeepSWE by 6.8 points (44.0% against 37.2%; Figure 3c).

In the continued-pretraining run its validation and held-out losses are likewise below the model

loop’s at all six checkpoints (Figure 4). From scratch, where the per-pass weights of the expert-tied

loop start from independent random initializations rather than from the same pretrained layer,

the model loop ends ahead instead, by 0.016 in validation loss on the sources of the repeated

data (Table E.3).


**With one-fiftieth of the added parameters, the loop has the lowest losses and matches upcycling on**
**the benchmarks.** Upcycling adds the same second pass, at the same compute, but shares nothing:

it gives the second pass its own experts as well and adds 271B parameters (38%), against 5.3B


5

(b) Held-out loss

|Col1|Col2|Col3|Col4|Col5|Col6|1.75|
|---|---|---|---|---|---|---|
||||||||
||||||||
||||||||
||||||||
|||||||1.70|
|||||||1.69|
||||||||



27 40 54 67 87
Training tokens (B)



0.64


0.62


0.60


0.58


0.56


0.54



(a) Validation loss

|Col1|Col2|Col3|Col4|Col5|Col6|0.64|
|---|---|---|---|---|---|---|
||||||||
||||||||
||||||||
|||||||~~0.5~~<br>0.57|
||||||||
||||||||
||||||||



27 40 54 67 87
Training tokens (B)



1.76


1.75


1.74


1.73


1.72


1.71


1.70



50


40


30


20


10







0

|Col1|(c) Pass rates after 87B tokens|Col3|Col4|Col5|
|---|---|---|---|---|
||49.7|49.7|49.7|49.7|
||40.5<br>45.1<br>44.8<br>~~47.2~~<br>44.0<br>44.3|40.5<br>45.1<br>44.8<br>~~47.2~~<br>44.0<br>44.3|40.5<br>45.1<br>44.8<br>~~47.2~~<br>44.0<br>44.3|40.5<br>45.1<br>44.8<br>~~47.2~~<br>44.0<br>44.3|
||35.8|35.8|35.8|35.8|
||23.0|23.0|23.0|23.0|
||||||
||||||
||||||


DeepSWE Automation Internal

Bench



**Figure** **5** **In** **the** **SFT** **run** **the** **loop** **ends** **with** **lower** **losses** **than** **upcycling** **and** **matches** **it** **on** **the**
**benchmarks, with one-fiftieth of the added parameters.** **(a)** Validation loss. **(b)** Held-out loss. **(c)** Pass

rates after 87B tokens.


(0.74%) for the loop and none for the model loop (Figure 1a). From 40B tokens on, the loop


has the lowest validation loss and the lowest held-out loss of all models. After 87B tokens its

validation loss is 0.571, against 0.573 for upcycling, 0.582 for the model loop, and 0.643 for

the vanilla model; its held-out loss is 1.699, against 1.702, 1.710, and 1.756. No benchmark

separates the loop from upcycling: 44.0% against 45.1% on DeepSWE, 44.3% against 44.8% on

AutomationBench, and 49.7% against 47.2% on the internal benchmark. The second copy of the

experts buys upcycling a closer fit to the training data, by 0.017 in training loss, but no gain on

unseen data.

### **4 Looping Is Self-Regularizing**


**On** **repeated** **data** **a** **loop** **acts** **as** **a** **structural** **regularizer:** **in** **the** **SFT** **run** **the** **loop** **fits** **the**
**training data less closely than the vanilla model but generalizes better, increasingly so as the**
**data repeat.** **What regularizes is the sharing, not the depth:** **under the heavier training of**
**the 12-layer model, depth without shared weights overfits, and the loop overtakes upcycling**

(Figures 1b, 6, 7, and 8).


Repetition matters because scarce high-quality data are trained on for several epochs, and repeated

samples are easy to memorize: after a few repetitions the training loss keeps falling while the loss

on unseen data tends to turn upward (Hernandez et al., 2022; Muennighoff et al., 2023; Xue

et al., 2023).


**4.1** **In Fine-Tuning on Repeated Data, the Loop Fits Less but Generalizes Better**


**Higher training loss, lower validation loss.** After 87B tokens the loop’s training loss is 0.014 higher

than the vanilla model’s, yet its validation loss is 0.072 (11%) lower and its held-out loss 0.057

(3.2%) lower (Figures 1b and 6c). From its minimum at 27B tokens, the vanilla model’s validation


loss rises by 0.082, and the loop’s by only 0.042 (Figure 5a).


**Both effects grow with repetition.** While many samples are still new, the loop’s training loss is

the lower one; as repeated samples take over the batches, it crosses above the vanilla model’s at


6

(a) Seen and unseen samples



(b) Validation gain, by times trained
2× 3× 4× 5×



0.05


0.00


−0.05


−0.10





(c) Held-out loss
2× 3× 4× 5×

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|
|---|---|---|---|---|---|---|---|---|---|
|||||~~a~~|~~ill~~|||||
|||||||||||
|||0.0|43|||||||
||||||||||0.057|
|||||||||||
|||||||||||
|||Exp|er|t-t|ied|l|oop|||
|||||||||||



27 40 54 67 87
Training tokens (B)





0.10


0.08


0.06


0.04


0.02


0.00



1.76


1.75


1.74


1.73


1.72


1.71


1.70


1.69



|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|8×|
|---|---|---|---|---|---|---|---|---|---|
|||||||||||
||||||||||~~4–6~~|
||||||||||2–3×<br>|
||||||||||1×|
|||||||||||
|||||||||||


27 40 54 67 87
Training tokens (B)


|Col1|worse than vanilla<br>+0.029|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|||||||
||−0.08<br>better than vanilla<br>Seen samples<br>~~Unseen samples~~|−0.08<br>better than vanilla<br>Seen samples<br>~~Unseen samples~~|−0.08<br>better than vanilla<br>Seen samples<br>~~Unseen samples~~|−0.08<br>better than vanilla<br>Seen samples<br>~~Unseen samples~~|−0.08<br>better than vanilla<br>Seen samples<br>~~Unseen samples~~|
|||||||
|||||||



1× 2–3× 4–6× 8×

Sources, by times trained



**Figure 6** **In the SFT run the loop fits the training data less closely but generalizes better, the more**
**so** **as** **the** **data** **repeat.** **(a)** Loss of the loop minus that of the vanilla model after 87B tokens, on seen
(trained) and unseen (validation) samples, by how many times their source is trained. **(b)** Validation gain

of the loop over the vanilla model, on sources grouped by how many times they are trained. **(c)** Held-out

loss; the numbers give the gap after 27B and after 87B tokens. In (b) and (c), top labels mark where the

samples being drawn have been seen 2, 3, 4, and 5 times on average.


about 46B tokens (Figure 1b). In a separate SFT run in which no sample repeats, the model loop’s

training loss stays below the vanilla model’s to the end (Appendix D). The validation gain grows

with repetition as well: between 27B and 87B tokens it grows from 0.036 to 0.105 on sources

trained eight times, and only from 0.023 to 0.030 on sources trained once (Figure 6b). A direct

comparison on seen and unseen samples shows both effects at once (Figure 6a): on the sources

trained eight times, the loop’s loss is 0.029 _higher_ than the vanilla model’s on seen samples and

0.089 lower on unseen ones.


**In the SFT run the expert-tied loop generalizes best of the three loops.** After 87B tokens its held-out

loss is 0.057 below the vanilla model’s, against 0.046 for the model loop (Figure 3b), and its

validation loss on sources trained eight times is 0.105 below, against 0.090. The other two loops

regularize as well: each ends with a higher training loss than the vanilla model and a lower

validation loss (Table E.1).


**4.2** **Under Heavier Training, the Loop Overtakes Depth Upcycling**


Does a loop regularize through its added depth, or through the weights that its two passes share?

A model of the same depth without shared weights separates the two: upcycling, or, from scratch,

the 18-layer model. In the SFT run upcycling still generalizes nearly as well as the loop (Section 3).

Under the heavier training of the 12-layer model, depth without shared weights overfits, while

the loop keeps its gain.


**In continued pretraining the loop leaves upcycling behind.** Upcycling fits the training data more

and more closely: with every reading of the repeated data its training loss falls further below the

loop’s, to 0.092 below at the end (Figure 7a). Its validation loss on the sources of the repeated

data tracks the loop’s for the first three readings, then climbs and ends 0.020 above the vanilla

model’s, while the loop’s ends 0.060 below (Figure 7b).


7

100


80


60


40


20


0



(b) Validation loss

2× 4× 6×



(c) Upcycling: the copies drift apart

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
||||||||~~79~~|
||||~~C~~<br>p|~~ont~~<br>retr|~~inu~~<br>ain|~~ed~~<br>ing||
|||||||||
|||SF|T ru|5<br> n|%|||
|||||||||



0 27 81 162
Training tokens (B)



0.00


−0.02


−0.04


−0.06


−0.08


−0.10


−0.12



(a) Training loss

2× 4× 6×

|Col1|Col2|vani|
|---|---|---|
||||
|||−0.0|
||||
||||
||||
|||−0.1|
||||



27 81 162
Training tokens (B)



0.02


0.00


−0.02


−0.04


−0.06



|Col1|w|or|se t|ha|n|va|nil|la|+0.0|
|---|---|---|---|---|---|---|---|---|---|
||||||||||~~vani~~<br>|
|||||||||||
|||||||||||
|||||||||||
|b|b|ett|er t|ha|n|va|ni|lla|~~−0.~~|
|b|b|||||||||


27 81 162
Training tokens (B)



**Figure 7** **In continued pretraining the loop leaves upcycling behind.** **(a, b)** The continued-pretraining

run, as differences from the vanilla model; top labels mark 2, 4, and 6 completed readings of the repeated
data. **(a)** Training loss (51-step centered mean). **(b)** Validation loss on the sources of the repeated data.
**(c)** Distance between the two copies of the experts in upcycling, relative to their norm: the copies start


identical, stay close in the SFT run, and drift apart in the continued-pretraining run. The loop has a single

copy.


**From scratch, the same depth without shared weights overfits.** The 18-layer model reaches by far

the lowest training loss, 0.729 against 0.851 for the loop (Figure 8a). But its validation loss on

the sources of the repeated data ends 0.106 above the vanilla model’s, while the three loops end

0.020–0.053 below (Figure 8b).



(a) Training loss

2× 4× 6×



(b) Validation loss

2× 4× 6×

|Col1|wor|se t|h|an|va|Col7|nill|a<br>+0.1|
|---|---|---|---|---|---|---|---|---|
||||||||||
||||||||||
||||||||||
|||||||||~~vanil~~|
|||||||||−0.0|
|||||||||−0.0|
||bett|er t|h|a|n v|a|nill|a<br>−0.0|
||||||||||



27 81 162
Training tokens (B)



0.10


0.05


0.00


−0.05


−0.10



0.125


0.100


0.075


0.050


0.025


0.000


−0.025


−0.050


−0.075



0.000


−0.025


−0.050


−0.075


−0.100


−0.125


−0.150



|Col1|Col2|vanil|
|---|---|---|
||||
|||loops|
||||
||||
||||
||||
|||~~−0.1~~|
||||


27 81 162
Training tokens (B)



(c) All three runs, at the end



|+0.106|Col2|Col3|Col4|
|---|---|---|---|
|||||
|+0.020<br>vanilla|+0.020<br>vanilla|+0.020<br>vanilla|+0.020<br>vanilla|
|−0.037|−0.037|−0.037|−0.037|
|−0.072 −0.070<br>−0.060<br>|−0.072 −0.070<br>−0.060<br>|−0.072 −0.070<br>−0.060<br>|−0.072 −0.070<br>−0.060<br>|
|||||


SFT Continued
pretraining



From
scratch



**Figure 8** **From scratch, the same depth without shared weights overfits, and the loops keep their**
**gain.** **(a,** **b)** The from-scratch run, as differences from the vanilla model; top labels mark 2, 4, and 6
completed readings of the repeated data. **(a)** Training loss (51-step centered mean). **(b)** Validation loss on
the sources of the repeated data. **(c)** Validation loss at the end of each run relative to the vanilla model (for

the 12-layer runs, on the sources of the repeated data), for the loop and for the model of the same depth

without shared weights: upcycling in SFT and continued pretraining, the 18-layer model from scratch.


**Overfitting tracks how far apart the weights of the two passes are.** The two copies of the experts in

upcycling start out identical. After the SFT run they are only 5.2% apart (Figure 7c), and upcycling


8

ends just above the loop in validation loss; after continued pretraining they are 79% apart, and it

ends above the vanilla model. From scratch the two passes are initialized independently, and the

18-layer model ends furthest above the vanilla model (Figure 8c). We hypothesize that a second

pass regularizes through the tie between its weights and those of the first pass, which the loop

keeps by construction.

### **5 Looping Is Token-Efficient**


**With** **the** **loop,** **the** **700B** **model** **does** **more** **with** **fewer** **tokens:** **it** **passes** **more** **tasks** **on** **all**

**three benchmarks while generating 11% to 36% fewer tokens per rollout** (Figures 1c and 9;

Table E.1 has all pass rates).


Vanilla Expert-tied loop



(a) Generated tokens per rollout

|DeepSWE<br>Automation<br>Internal|83K (−<br>Bench<br>7.<br>49K (−3|122K<br>32%)<br>8.8K<br>8K (−11%)<br>77K<br>6%)|
|---|---|---|
||||



0 50 100%
Relative to vanilla



(b) Model requests per rollout

|DeepSWE<br>Automation<br>Internal|123 (−3<br>Bench<br>66 (−35|185<br>3%)<br>18.5<br>17.9 (−3%)<br>103<br>%)|
|---|---|---|
||||



0 50 100%
Relative to vanilla



(c) Tokens on tasks solved by both

|DeepSWE<br>Automation<br>Internal|70K (−<br>Bench<br>6.8<br>34K (−3|104K<br>32%)<br>8.0K<br>K (−14%)<br>54K<br>8%)|
|---|---|---|
||||



0 50 100%
Relative to vanilla



**Figure 9** **The loop’s rollouts are shorter, also on the tasks that both models solve.** The vanilla model
and the loop after 87B tokens; bars are relative to the vanilla model. **(a)** Tokens generated per rollout.
**(b)** Model requests per rollout. **(c)** Tokens generated per passing rollout on the tasks that both models


solve.


**More tasks solved, in shorter rollouts.** After 87B tokens the loop solves 44.0% of DeepSWE rollouts

against 23.0% for the vanilla model, 44.3% against 35.8% on AutomationBench, and 49.7% against

40.5% on the internal benchmark (Figure 1c). It does so in shorter rollouts: it generates 83K

tokens per rollout against 122K on DeepSWE, 7.8K against 8.8K on AutomationBench, and 49K

against 77K on the internal benchmark, 32%, 11%, and 36% fewer (Figure 9a).


**Fewer requests per rollout.** On the two coding benchmarks the loop ends a rollout in about a

third fewer model requests: 123 per rollout against 185 on DeepSWE, and 66 against 103 on the

internal benchmark, each about as long as the vanilla model’s (Figure 9b).


**The same tasks, solved with fewer tokens.** On the tasks that both models solve, a passing rollout

of the loop generates 70K tokens against the vanilla model’s 104K on DeepSWE, 6.8K against

8.0K on AutomationBench, and 34K against 54K on the internal benchmark: 32%, 14%, and 38%

fewer (Figure 9c).


9

### **6 Related Work**

**Looped** **language** **models.** Layers have been shared across depth since the Universal Trans
former (Dehghani et al., 2019) and ALBERT (Lan et al., 2020). Recent work studies what looping

adds computationally (Fan et al., 2025; Geiping et al., 2025; Giannou et al., 2023; Saunshi et al.,

2025; Yang et al., 2024; Zhu et al., 2025b) or converts pretrained models into looped ones (Chen

et al., 2026a; McLeish et al., 2026). PonderLM and PonderLM-2 (Zeng et al., 2026a,b) pretrain

language models that run the whole model more than once per token and feed a continuous state

from each pass into the input of the next. A recurring argument is that iterating in depth can

stand in for reasoning spelled out in tokens (Geiping et al., 2025; Saunshi et al., 2025; Zhu et al.,

2025b); the shorter rollouts of Section 5 are in line with it. Shared-layer and looped MoE models

have been trained from scratch (Csordás et al., 2024; Gao et al., 2026; Wang et al., 2026b), and

closest to MiMiMo is a looped YOCO self-decoder (Sun et al., 2026).


**What to repeat and what to share.** Takase and Kiyono (2023) compare a Sequence order of

shared layers (1, 1, 2, 2, 3, 3), our layer loop, with a Cycle order (1, 2, 3, 1, 2, 3), our model

loop, and find neither consistently better; we find the Cycle order better in all three of our runs,

from scratch included. Bae et al. (2025) add low-rank modules for each repetition, which loosen

the tie between the passes. In much smaller MoE models trained from scratch, the experts have

been tied across layers while attention and routers stay separate (Jaggi, 2026), and across the

passes of a loop in which each pass has attention of its own (Wang et al., 2026a).


**Upcycling and model growth.** Upcycling initializes a larger model from a trained one, originally

an MoE from a dense checkpoint (Komatsuzaki et al., 2023). In depth, Du et al. (2024) find

stacking copies of the trained layers to be the best of the growth operators they compare, and

better when the model is repeated as a whole than when each layer is copied in place, the ordering

we find between the model loop and the layer loop. Depth up-scaling duplicates a block of a

pretrained LLM and continues pretraining (Kim et al., 2024).


**Looping** **as** **regularization.** Soft weight sharing (Nowlan and Hinton, 1992) and tied embed
dings (Inan et al., 2017; Press and Wolf, 2017) are classical structural regularizers. Memorization

grows with duplication and precedes overfitting (Carlini et al., 2023; Tirumala et al., 2022). A

penalty derived from looping pulls the weights of different blocks together (Saunshi et al., 2025).

### **7 Conclusion**


We scaled looped language models to 700B parameters and compared three loops under controlled


conditions. The loop that works best there repeats the whole block and shares only the experts

between its two passes; HySparse2 with this loop is MiMiMo. At this scale looping is parameter
efficient: this loop adds less than 1% to the parameter count and, in fine-tuning, ends with lower

validation and held-out losses than depth upcycling, which adds 38%, and matches it on three

agentic benchmarks. It is self-regularizing: in fine-tuning on repeated data the looped model fits

the training data less closely than the unlooped model but generalizes better, and under heavier

training of a smaller model, where depth without shared weights overfits, the loop overtakes

depth upcycling. And it is token-efficient: the looped model passes more agentic tasks while

generating fewer tokens per rollout.


10

### **References**

S. Bae, A. Fisch, H. Harutyunyan, Z. Ji, S. Kim, and T. Schuster. Relaxed recursive Transformers: Effective parameter


sharing with layer-wise LoRA. In _International_ _Conference_ _on_ _Learning_ _Representations_, 2025. URL `[https://](https://openreview.net/forum?id=WwpYSOkkCt)`
`[openreview.net/forum?id=WwpYSOkkCt](https://openreview.net/forum?id=WwpYSOkkCt)` .


N. Carlini, D. Ippolito, M. Jagielski, K. Lee, F. Tramèr, and C. Zhang. Quantifying memorization across neural language


models. In _International Conference on Learning Representations_, 2023. URL `[https://openreview.net/forum?](https://openreview.net/forum?id=TatRHT_1cK)`
`[id=TatRHT_1cK](https://openreview.net/forum?id=TatRHT_1cK)` .


T. Chen, H. Liu, Y. Zhang, S. Li, T. Pan, W. Lin, and J. Li. UpLoop: Upcycling large language models with gated loop.


_arXiv preprint arXiv:2610.25004_, 2026a.


Z. Chen, A. Vegesna, S. Dahal, and A. G. Wilson. How model growth, recursion, and boundary operators influence


scaling exponents. _arXiv preprint arXiv:2609.19107_, 2026b.


R. Csordás, K. Irie, J. Schmidhuber, C. Potts, and C. D. Manning. MoEUT: Mixture-of-Experts Universal Transformers.


In _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, volume 37, pages 28589–28614, 2024. doi: 10.52202/

079017-0897.


M. Dehghani, S. Gouws, O. Vinyals, J. Uszkoreit, and Ł. Kaiser. Universal Transformers. In _International Conference on_

_Learning Representations_, 2019. URL `[https://openreview.net/forum?id=HyzdRiR9Y7](https://openreview.net/forum?id=HyzdRiR9Y7)` .


W. Du, T. Luo, Z. Qiu, Z. Huang, Y. Shen, R. Cheng, Y. Guo, and J. Fu. Stacking your Transformers: A closer look at


model growth for efficient LLM pre-training. In _Advances in Neural Information Processing Systems_, volume 37, pages

10491–10540, 2024. doi: 10.52202/079017-0336.


Y. Fan, Y. Du, K. Ramchandran, and K. Lee. Looped Transformers for length generalization. In _International Conference_

_on Learning Representations_, 2025. URL `[https://openreview.net/forum?id=2edigk8yoU](https://openreview.net/forum?id=2edigk8yoU)` .


W. Fedus, B. Zoph, and N. Shazeer. Switch Transformers: Scaling to trillion parameter models with simple and efficient


sparsity. _Journal_ _of_ _Machine_ _Learning_ _Research_, 23(120):1–39, 2022. URL `[https://jmlr.org/papers/v23/](https://jmlr.org/papers/v23/21-0998.html)`
`[21-0998.html](https://jmlr.org/papers/v23/21-0998.html)` .


Z. Gao, Y. Chen, Y. Xiao, X. Yang, R. Tao, J. Zhou, and B. Dai. Loop the Loopies! _arXiv preprint arXiv:2607.16051_,


2026.


J. Geiping, S. McLeish, N. Jain, J. Kirchenbauer, S. Singh, B. R. Bartoldson, B. Kailkhura, A. Bhatele, and T. Goldstein.


Scaling up test-time compute with latent reasoning: A recurrent depth approach. In _Advances in Neural Information_
_Processing Systems_, volume 38, pages 46242–46293, 2025. doi: 10.52202/085713-1380.


A. Giannou, S. Rajput, J.-Y. Sohn, K. Lee, J. D. Lee, and D. Papailiopoulos. Looped Transformers as programmable


computers. In _Proceedings of the 40th International Conference on Machine Learning_, volume 202 of _Proceedings of_
_Machine Learning Research_, pages 11398–11442. PMLR, 2023. URL `[https://proceedings.mlr.press/v202/](https://proceedings.mlr.press/v202/giannou23a.html)`
`[giannou23a.html](https://proceedings.mlr.press/v202/giannou23a.html)` .


D. Hernandez, T. Brown, T. Conerly, N. DasSarma, D. Drain, S. El-Showk, N. Elhage, Z. Hatfield-Dodds, T. Henighan,


T. Hume, S. Johnston, B. Mann, C. Olah, C. Olsson, D. Amodei, N. Joseph, J. Kaplan, and S. McCandlish. Scaling

laws and interpretability of learning from repeated data. _arXiv preprint arXiv:2205.10487_, 2022.


H. Huang, D. Zhu, B. Wu, Y. Zeng, Y. Wang, Q. Min, and X. Zhou. Over-tokenized Transformer: Vocabulary is generally


worth scaling. In _Proceedings of the 42nd International Conference on Machine Learning_, volume 267 of _Proceedings of_
_Machine Learning Research_, pages 26261–26282. PMLR, 2025. URL `[https://proceedings.mlr.press/v267/](https://proceedings.mlr.press/v267/huang25bb.html)`
`[huang25bb.html](https://proceedings.mlr.press/v267/huang25bb.html)` .


W. Huang, C. Lee, L. Tng, and S. Ge. DeepSWE: Measuring frontier coding agents on original, long-horizon engineering


tasks. _arXiv preprint arXiv:2607.07946_, 2026.


H. Inan, K. Khosravi, and R. Socher. Tying word vectors and word classifiers: A loss framework for language modeling.


In _International_ _Conference_ _on_ _Learning_ _Representations_, 2017. URL `[https://openreview.net/forum?id=](https://openreview.net/forum?id=r1aPbsFle)`
`[r1aPbsFle](https://openreview.net/forum?id=r1aPbsFle)` .


M. Jaggi. Tying the loop – tied expert layers in mixture-of-experts language models. _arXiv preprint arXiv:2606.16825_,


2026.


K. Jordan, Y. Jin, V. Boza, J. You, F. Cesista, L. Newhouse, and J. Bernstein. Muon: An optimizer for hidden layers in


neural networks. Blog post, 2024. URL `[https://kellerjordan.github.io/posts/muon/](https://kellerjordan.github.io/posts/muon/)` .


S. Kim, D. Kim, C. Park, W. Lee, W. Song, Y. Kim, H. Kim, Y. Kim, H. Lee, J. Kim, C. Ahn, S. Yang, S. Lee, H. Park,


G. Gim, M. Cha, H. Lee, and S. Kim. SOLAR 10.7B: Scaling large language models with simple yet effective depth

up-scaling. In _Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational_
_Linguistics:_ _Human_ _Language_ _Technologies_ _(Volume_ _6:_ _Industry_ _Track)_, pages 23–35, Mexico City, Mexico, 2024.

Association for Computational Linguistics. doi: 10.18653/v1/2024.naacl-industry.3.


11

A. Komatsuzaki, J. Puigcerver, J. Lee-Thorp, C. Riquelme, B. Mustafa, J. Ainslie, Y. Tay, M. Dehghani, and N. Houlsby.


Sparse upcycling: Training Mixture-of-Experts from dense checkpoints. In _International Conference on Learning_
_Representations_, 2023. URL `[https://openreview.net/forum?id=T5nUQDrM4u](https://openreview.net/forum?id=T5nUQDrM4u)` .


Z. Lan, M. Chen, S. Goodman, K. Gimpel, P. Sharma, and R. Soricut. ALBERT: A lite BERT for self-supervised


learning of language representations. In _International Conference on Learning Representations_, 2020. URL `[https:](https://openreview.net/forum?id=H1eA7AEtvS)`
`[//openreview.net/forum?id=H1eA7AEtvS](https://openreview.net/forum?id=H1eA7AEtvS)` .


J. Liu, J. Su, X. Yao, Z. Jiang, G. Lai, Y. Du, Y. Qin, W. Xu, E. Lu, J. Yan, et al. Muon is scalable for LLM training. _arXiv_

_preprint arXiv:2502.16982_, 2025.


I. Loshchilov and F. Hutter. Decoupled weight decay regularization. In _International Conference on Learning Representa-_

_tions_, 2019. URL `[https://openreview.net/forum?id=Bkg6RiCqY7](https://openreview.net/forum?id=Bkg6RiCqY7)` .


S. McLeish, A. Li, J. Kirchenbauer, D. S. Kalra, B. R. Bartoldson, B. Kailkhura, A. Schwarzschild, J. Geiping, T. Goldstein,


and M. Goldblum. Teaching pretrained language models to think deeper with retrofitted recurrence. In _Conference_
_on Language Modeling_, 2026. URL `[https://openreview.net/forum?id=PXVQTHYwgt](https://openreview.net/forum?id=PXVQTHYwgt)` .


N. Muennighoff, A. M. Rush, B. Barak, T. Le Scao, N. Tazi, A. Piktus, S. Pyysalo, T. Wolf, and C. Raffel. Scaling data

constrained language models. In _Advances in Neural Information Processing Systems_, volume 36, pages 50358–50376,

2023. doi: 10.52202/075280-2191.


S. J. Nowlan and G. E. Hinton. Simplifying neural networks by soft weight-sharing. _Neural Computation_, 4(4):473–493,


1992. doi: 10.1162/neco.1992.4.4.473.


O. Press and L. Wolf. Using the output embedding to improve language models. In _Proceedings of the 15th Conference of_

_the European Chapter of the Association for Computational Linguistics: Volume 2, Short Papers_, pages 157–163, Valencia,
Spain, 2017. Association for Computational Linguistics. URL `[https://aclanthology.org/E17-2025/](https://aclanthology.org/E17-2025/)` .


N. Saunshi, N. Dikkala, Z. Li, S. Kumar, and S. J. Reddi. Reasoning with latent thoughts: On the power of looped


Transformers. In _International Conference on Learning Representations_, 2025. URL `[https://openreview.net/](https://openreview.net/forum?id=din0lGfZFd)`
`[forum?id=din0lGfZFd](https://openreview.net/forum?id=din0lGfZFd)` .


N. Shazeer, A. Mirhoseini, K. Maziarz, A. Davis, Q. Le, G. Hinton, and J. Dean. Outrageously large neural networks:


The sparsely-gated Mixture-of-Experts layer. In _International Conference on Learning Representations_, 2017. URL
`[https://openreview.net/forum?id=B1ckMDqlg](https://openreview.net/forum?id=B1ckMDqlg)` .


D. Shepard and R. Salimans. AutomationBench. _arXiv preprint arXiv:2604.18934_, 2026.


Y. Sun, L. Dong, Y. Zhu, S. Huang, W. Wang, S. Ma, Q. Zhang, J. Wang, and F. Wei. You only cache once: Decoder

decoder architectures for language models. In _Advances in Neural Information Processing Systems_, volume 37, pages

7339–7361, 2024. doi: 10.52202/079017-0235.


Y. Sun, L. Dong, T. Ye, S. Huang, J. Wang, and F. Wei. Universal YOCO for efficient depth scaling. _arXiv_ _preprint_

_arXiv:2604.01220_, 2026.


S. Takase and S. Kiyono. Lessons on parameter sharing across layers in Transformers. In _Proceedings of the Fourth_

_Workshop on Simple and Efficient Natural Language Processing (SustaiNLP)_, pages 78–90, Toronto, Canada (Hybrid),

2023. Association for Computational Linguistics. doi: 10.18653/v1/2023.sustainlp-1.5.


K. Tirumala, A. H. Markosyan, L. Zettlemoyer, and A. Aghajanyan. Memorization without overfitting: Analyzing the


training dynamics of large language models. In _Advances in Neural Information Processing Systems_, volume 35, pages

38274–38290, 2022. doi: 10.52202/068431-2773.


S. Wang, C. Ma, M. Hariri, D. Ganguly, W. Yang, X. Tong, Q. Liu, X. Han, and V. Chaudhary. How to loop MoE: Flatten


the experts, untie the attention. _arXiv preprint arXiv:2609.35751_, 2026a.


S. Wang, G. Zhang, K. Luo, Y. Wu, S. Liu, J. Liu, W. Huang, S. Yan, and J. Li. SMELT: Scaling laws for compute-matched


MoE looped Transformers. _arXiv preprint arXiv:2609.01343_, 2026b.


J. Wei, Y. Gao, Q. Zhang, S. Chen, Z. Tang, Y. Cheng, S. Zhou, Z. Jiang, Y. Song, H. Zhang, L. Zhao, B. Yang, G. Wang,


S. Cao, and F. Luo. HySparse2: Hybrid sparse attention with two-level KV sharing. _arXiv preprint arXiv:2609.26368_,

2026.


Z. Xie, Y. Wei, H. Cao, C. Zhao, C. Deng, J. Li, D. Dai, H. Gao, M. Xu, K. Yu, L. Zhao, S. Zhou, Z. Xu, Z. Zhang, W. Zeng,


S. Hu, Y. Wang, J. Yuan, L. Wang, and W. Liang. mHC: Manifold-Constrained Hyper-Connections. In _Proceedings of_
_the 43rd International Conference on Machine Learning_, volume 306 of _Proceedings of Machine Learning Research_,
pages 139786–139802. PMLR, 2026. URL `[https://proceedings.mlr.press/v306/xie26aa.html](https://proceedings.mlr.press/v306/xie26aa.html)` .


F. Xue, Y. Fu, W. Zhou, Z. Zheng, and Y. You. To repeat or not to repeat: Insights from scaling LLM under token-crisis.


In _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, volume 36, pages 59304–59322, 2023. doi: 10.52202/

075280-2590.


12

L. Yang, K. Lee, R. D. Nowak, and D. Papailiopoulos. Looped Transformers are better at learning learning algorithms.


In _International_ _Conference_ _on_ _Learning_ _Representations_, 2024. URL `[https://openreview.net/forum?id=](https://openreview.net/forum?id=HHbRxoDTxE)`
`[HHbRxoDTxE](https://openreview.net/forum?id=HHbRxoDTxE)` .


B. Zeng, H. Li, S. Song, Y. Wang, Z. Wang, Z. He, X. Wang, and Z. Lin. PonderLM-2: Pretraining LLM with latent


thoughts in continuous space. In _Proceedings of the 43rd International Conference on Machine Learning_, volume 306
of _Proceedings of Machine Learning Research_, pages 153459–153482. PMLR, 2026a. URL `[https://proceedings.](https://proceedings.mlr.press/v306/zeng26l.html)`
`[mlr.press/v306/zeng26l.html](https://proceedings.mlr.press/v306/zeng26l.html)` .


B. Zeng, S. Song, S. Huang, Y. Wang, H. Li, Z. He, X. Wang, Z. Li, and Z. Lin. PonderLM: Pretraining language


models to ponder in continuous space. In _International_ _Conference_ _on_ _Learning_ _Representations_, 2026b. URL
`[https://openreview.net/forum?id=UrM4MNRYZm](https://openreview.net/forum?id=UrM4MNRYZm)` .


D. Zhu, H. Huang, Z. Huang, Y. Zeng, Y. Mao, B. Wu, Q. Min, and X. Zhou. Hyper-Connections. In _International_

_Conference on Learning Representations_, 2025a. URL `[https://openreview.net/forum?id=9FqARW7dwB](https://openreview.net/forum?id=9FqARW7dwB)` .


R.-J. Zhu, Z. Wang, K. Hua, T. Zhang, Z. Li, H. Que, B. Wei, Z. Wen, F. Yin, H. Xing, et al. Scaling latent reasoning via


looped language models. _arXiv preprint arXiv:2510.25741_, 2025b.

### **A Model, Loops, and Training**


**Base model.** The base model is a mixture-of-experts (MoE) language model with about 700B

parameters (708.9B, including about 139B in hashed n-gram embedding tables and small vision

and audio encoders), about 24B of them active per token. It has 47 transformer layers, numbered

0–46, with hidden size 4096. Layer 0 has a dense MLP. Layers 1–46 are MoE layers (Fedus

et al., 2022; Shazeer et al., 2017) with 384 routed experts, of which each token uses 8, and one

expert that every token uses. Residual connections use four hyper-connection streams (Xie et al.,

2026; Zhu et al., 2025a), and hashed 2-gram and 3-gram embeddings (Huang et al., 2025) are

added at the input and again at layers 11 and 23. Attention follows HySparse2 (Wei et al., 2026)

(Figure A.1a): layers 0–23, the self-decoder, are sliding-window layers (window 512) except for


two global layers, 11 and 23. Layers 24–46, the cross-decoder, compute no keys and values from

their own hidden states: the three global layers among them, 29, 35, and 41, build theirs from

the inputs of layers 11 and 23, and each group of five sparse layers reuses the keys, values, and

selected tokens of the global layer below it. The SFT runs start from a pretraining checkpoint at

256K context.


**The expert-tied loop.** The second pass over layers 2–23 takes the output of the first pass as its

input. The two passes share the routed experts of each layer. Each pass has its own copy of

everything else in the layer: attention, the router, the expert that every token uses, the projections

into and out of the latent space of the experts, normalization, and residual-mixing parameters.

Both copies start from the pretrained layer, and the extra copy adds 5.26B parameters (0.74%;

Figure A.1b). Each pass computes its own keys and values, and the layers after the block read

only the second pass: their global layers build their keys and values from the inputs that layers 11

and 23 receive in that pass.


**Compared** **models.** Upcycling gives each pass its own copy of every layer of the block, routed

experts included, which adds 271.0B parameters (38.2%), 265.8B of them routed experts. The

model loop shares every parameter between the passes, and the layer loop applies each layer of

the block twice in a row with the same weights.


**Training.** The SFT runs use a global batch of 64 packed sequences of 2 [20] (1M) tokens, 67M

tokens per step. Matrix parameters use Muon (Jordan et al., 2024; Liu et al., 2025) and all others
AdamW (Loshchilov and Hutter, 2019). The peak learning rate is 5 × 10 [−][5], reached after 75


13

**(a)** The looped model, as executed



![](../images/source-p14-1.png)















Sliding-window attention (window 512)


Global attention

Sparse attention


Hidden state

**KV** **bridging:** keys and values computed from the input

of layer 11 or 23 in pass 2

**KV** **reuse:** keys, values, and selected tokens of the

global layer below


**(b)** A layer of the block in its two passes









![](../images/source-p14-2.png)





















Embeddings


**Figure A.1** **MiMiMo, unrolled.** **(a)** The model of Figure 2a unrolled: the layers in their order of execution,

from bottom to top; the attention layout follows HySparse2 (Wei et al., 2026). Layers 2–23 are executed

twice, and the second pass reads the output of the first. Each pass computes its own keys and values, and

the cross-decoder reads only the second pass: its global layers build their keys and values from the input

that layer 11 or 23 receives in that pass (KV bridging), and each group of sparse layers reuses the keys,
values, and selected tokens of the global layer below it (KV reuse). **(b)** Both passes of a layer use the same

routed experts. Everything else in the layer exists once per pass; of these copies, only attention and the

router are drawn.


warm-up steps and decayed linearly toward 5 × 10 [−][6] at the end of training (step 1300, 87B

tokens). Weight decay is 0.1 and gradients are clipped at norm 2.0. The layer loop was stopped

at step 1084, and its last checkpoint is at step 1000 (67B tokens). On the same number of GPUs,

a training step of the model loop took about 1 _._ 7× as long as a vanilla step, against 69/47, about
1 _._ 5×, in layer executions.


14

### **B Data and Evaluation**

**Data.** The SFT data come from 158 sources covering software engineering, web and visual design

and other content creation, general-assistant and computer-use tasks, and research. A sample

averages about 84K tokens, about a third of which are supervised (reasoning, tool calls, and final

responses). The data recipe assigns each source between one and eight epochs, and each source

contributes a fixed subset of about a fifth of its samples. The mean number of times the samples

being drawn have been seen, the current draw included, reaches 2, 3, 4, and 5 after 24B, 46B,

62B, and 82B tokens.


**Validation and held-out sets.** The validation set is built from the samples of each training source

that the run never draws, about 80% of each source, after removing any sample that shares its

user query or a long tool output with a trained sample. Its 8555 trajectories cover 157 of the 158

sources: 28 sources trained once, 72 trained two to three times, 35 trained four to six times, and

22 trained eight times. The held-out set has 5047 trajectories from 36 sources outside the training

mixture, produced by a different data pipeline, in design, general assistance, research, robotics,

and code; most of these domains also occur in training. It is deduplicated against the training

data in the same way.


**Seen and unseen samples.** For Figure 6a we score, after 87B tokens, one sample that was drawn

during training from each of 75 sources and one validation sample from each of 89 sources. We

compare models on the same samples, and never the two kinds of samples with each other. The

training-loss curve of Figure 1b is a 51-step centered mean of the difference on the same batches,

from 17B tokens on.


**Agentic** **benchmarks.** The models are served in 8-bit floating point (FP8) with a 512K-token

context and sampled with the server defaults. DeepSWE (Huang et al., 2026) has 113 repository
level software-engineering tasks graded by hidden tests; we run three rollouts per task with a

four-hour limit. AutomationBench (Shepard and Salimans, 2026) asks an agent to carry out

multi-application business workflows through REST APIs; we use its public 600-task set with one

rollout per task and at most 50 steps. The internal benchmark has 200 feature requests in 167

repositories, graded by hidden tests, with three rollouts per task and a three-hour limit. We run

the two public benchmarks with our own agent harness. Tokens per rollout are all tokens that the

model generates over the requests of a rollout, reasoning included, averaged over all rollouts of a

benchmark. For Figure 9c, a model solves a task if at least one of its rollouts passes; on the tasks

that both models solve (47 of 113 in DeepSWE, 170 of 600 in AutomationBench, and 98 of 200 in

the internal benchmark), we average the tokens of each model’s passing rollouts within a task

and then over the tasks.

### **C The 12-Layer Runs**


**Model and loops.** Both 12-layer runs use a text-only model of the same family as the SFT model,

without hashed n-gram embeddings: 12 layers, hidden size 1408, 24.1B parameters. Layer 0

has a dense MLP; layers 1–11 are MoE layers with 512 routed experts, of which each token uses

8. Layer 6 attends to the whole context, the other layers use sliding-window attention (window

512), and layers 7–11 compute their keys and values from the input of layer 6. The second pass

covers layers 1–6, which gives 18 layer executions instead of 12, and the layers after the block

read the second pass. The loops and upcycling are defined as in the SFT run; the expert-tied loop


15

adds 0.5% to the parameter count and upcycling 53%. In the from-scratch run every model is

initialized randomly. Its 18-layer model has the architecture of the upcycled model, with the two

copies of layers 1–6 initialized independently, and the two per-pass copies of the expert-tied loop’s

other weights are initialized independently as well.


**Data and training.** The starting checkpoint of the continued-pretraining run was pretrained for

162B tokens on web and code text in which every document is read once. Both runs train for

162B tokens (2416 steps of 2048 sequences of 2 [15] (32K) tokens) on the same data. A fixed subset

of the web and code sources rated as high quality, about 20B tokens, supplies 85% of the tokens

and is read 6.9 times; the other 15% are documents of the other sources, each read once in the

run. All models of a run see the same batches. In the continued-pretraining run the learning rate
rises over 242 steps to a peak of 1 _._ 5 × 10 [−][3], 0.56 times the peak of the pretraining run, and decays
linearly to 10 [−][5] . The from-scratch run uses the schedule of the original pretraining: the same
warm-up and decay, with a peak of 2 _._ 66 × 10 [−][3] .


**Evaluation.** Validation losses are on 668M tokens of documents that no run trains on: one

quarter each from high-quality web, high-quality code, other web, and other code sources. For

the high-quality sources, from which the repeated data are drawn, and for the other sources

we report the mean of the web and the code loss. The held-out loss is the mean loss over four

test sets: academic documents in English, in Chinese, and in several languages, and 1,458 code

repositories.


**Distance between the two copies.** For Figure 7c we compare the two copies of the routed experts
in the upcycled model, _𝑊_ 1 of the first pass and _𝑊_ 2 of the second, by ∥ _𝑊_ 1 − _𝑊_ 2∥/∥ _𝑊_ 2∥ (Frobenius

norms over the expert weight matrices of all layers of the block), read from the full-precision

weights of the training checkpoints. The continued-pretraining run is measured on all experts of

layers 1–6, and the SFT run on 24 of the 384 experts of each of layers 2–23.

### **D SFT without Repetition**


A separate SFT run trains on the same 158 sources for one epoch, drawing on all samples of a

source where needed so that no sample is seen twice; it starts from a later pretraining checkpoint.

Only the vanilla model and the model loop were trained in this setting. The model loop’s training

loss is below the vanilla model’s at every step from 20B tokens to the end of the run at 100B

tokens, by 0.025 at the end. After 67B tokens it solves 18.6% of DeepSWE rollouts against 5.1%

(five rollouts per task), and its held-out loss is 0.041 lower.


16

### **E Full Results**

**Training tokens** 27B 40B 54B 67B 87B 27B 40B 54B 67B 87B


_Training loss_ _DeepSWE (%)_

Vanilla 0.494 0.444 0.407 0.368 0.333 4.7 12.7 17.1 18.9 23.0

Upcycling 0.482 0.436 0.402 0.365 0.330 19.2 33.9 42.8 41.3 45.1

Expert-tied loop 0.485 0.442 0.412 0.379 0.347 21.8 30.4 35.1 41.0 44.0

Model loop 0.492 0.447 0.416 0.382 0.350 19.5 33.0 33.6 38.9 37.2

Layer loop 0.493 0.447 0.414 0.377     - 7.7 22.1 23.0 22.7     

_Validation loss_ _AutomationBench (%)_

Vanilla 0.562 0.574 0.586 0.614 0.643     -     -     - 36.5 35.8

Upcycling 0.528 0.530 0.539 0.552 0.573     -     - 39.8 42.7 44.8

Expert-tied loop 0.529 0.529 0.535 0.551 0.571     -     - 40.5 42.7 44.3

Model loop 0.537 0.537 0.542 0.560 0.582     -     - 40.7 40.3 40.5

Layer loop 0.552 0.559 0.569 0.587     -     -     -     - 38.0     

_Held-out loss_ _Internal benchmark (%)_

Vanilla 1.753 1.750 1.754 1.755 1.756     -     -     - 40.2 40.5

Upcycling 1.710 1.702 1.702 1.702 1.702     -     - 48.0 47.8 47.2

Expert-tied loop 1.710 1.702 1.700 1.699 1.699     -     - 48.5 48.0 49.7

Model loop 1.728 1.713 1.712 1.711 1.710     -     - 43.8 48.0 48.2

Layer loop 1.742 1.737 1.739 1.738     -     -     -     - 43.0     

**Table E.1** **All models of the SFT run over training** : losses (left) and pass rates (right). Training loss is

the mean over the 31 steps centered on the checkpoint, and over the last 100 steps at the end. Differences

quoted in the text are computed before rounding. “–” marks evaluations that were not run; the layer loop

has no checkpoint after 67B tokens.



**Training tokens**

(readings)



27B

(1.1)



54B

(2.3)



81B

(3.4)



107B

(4.6)



134B

(5.7)



162B

(6.9)



27B

(1.1)



54B

(2.3)



81B

(3.4)



107B

(4.6)



134B

(5.7)



162B

(6.9)



_Training loss_ _Validation loss, sources of the repeated data_

Vanilla 1.158 1.080 1.014 0.946 0.873 0.796 1.187 1.198 1.231 1.278 1.328 1.417

Upcycling 1.129 1.035 0.953 0.868 0.776 0.680 1.154 1.152 1.184 1.261 1.349 1.437

Expert-tied loop 1.137 1.056 0.989 0.921 0.849 0.772 1.159 1.154 1.184 1.214 1.277 1.357

Model loop 1.143 1.061 0.995 0.928 0.856 0.780 1.164 1.156 1.195 1.220 1.281 1.363

Layer loop 1.149 1.068 1.001 0.932 0.858 0.781 1.169 1.171 1.207 1.252 1.317 1.382


_Validation loss, other sources_ _Held-out loss_

Vanilla 1.458 1.461 1.465 1.469 1.469 1.476 2.151 2.169 2.236 2.264 2.278 2.290

Upcycling 1.432 1.427 1.427 1.437 1.440 1.440 2.055 2.051 2.099 2.148 2.167 2.145

Expert-tied loop 1.436 1.430 1.432 1.430 1.433 1.437 2.071 2.068 2.112 2.108 2.132 2.114

Model loop 1.440 1.434 1.439 1.437 1.439 1.445 2.096 2.073 2.134 2.136 2.163 2.152

Layer loop 1.445 1.443 1.448 1.452 1.455 1.455 2.106 2.110 2.159 2.190 2.209 2.188


**Table E.2** **The continued-pretraining run over training** ; in parentheses, how many times the repeated

data have been read. Training loss is the mean over the 101 steps centered on the checkpoint, and over the

last 100 steps at the end.


17

**Training tokens**

(readings)



27B

(1.1)



54B

(2.3)



81B

(3.4)



107B

(4.6)



134B

(5.7)



162B

(6.9)



27B

(1.1)



54B

(2.3)



81B

(3.4)



107B

(4.6)



134B

(5.7)



162B

(6.9)



_Training loss_ _Validation loss, sources of the repeated data_

Vanilla 1.513 1.298 1.193 1.099 0.997 0.883 1.478 1.313 1.277 1.303 1.349 1.456

18-layer model 1.493 1.255 1.130 1.011 0.877 0.729 1.460 1.282 1.254 1.291 1.411 1.561

Expert-tied loop 1.511 1.278 1.168 1.072 0.969 0.851 1.472 1.292 1.247 1.264 1.314 1.419

Model loop 1.495 1.267 1.161 1.068 0.967 0.854 1.456 1.276 1.238 1.255 1.305 1.402

Layer loop 1.515 1.284 1.174 1.079 0.976 0.860 1.478 1.299 1.263 1.278 1.327 1.435


_Validation loss, other sources_ _Held-out loss_

Vanilla 1.836 1.653 1.598 1.581 1.573 1.580 2.738 2.399 2.354 2.352 2.373 2.407

18-layer model 1.817 1.622 1.566 1.550 1.555 1.559 2.723 2.360 2.297 2.302 2.373 2.385

Expert-tied loop 1.832 1.635 1.572 1.551 1.542 1.548 2.722 2.365 2.290 2.274 2.293 2.316

Model loop 1.821 1.624 1.563 1.543 1.535 1.540 2.703 2.318 2.255 2.242 2.271 2.310

Layer loop 1.839 1.641 1.581 1.559 1.550 1.556 2.737 2.386 2.321 2.305 2.315 2.346


**Table E.3** **The from-scratch run over training**, as in Table E.2.


18

