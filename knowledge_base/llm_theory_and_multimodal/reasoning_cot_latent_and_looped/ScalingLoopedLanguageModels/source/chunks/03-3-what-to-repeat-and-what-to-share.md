# **3 What to Repeat and What to Share**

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
