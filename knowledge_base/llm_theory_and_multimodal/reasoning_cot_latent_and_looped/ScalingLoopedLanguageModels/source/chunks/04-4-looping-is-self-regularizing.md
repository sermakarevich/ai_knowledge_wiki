# **4 Looping Is Self-Regularizing**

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
