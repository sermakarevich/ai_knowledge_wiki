# **Scaling Looped Language Models:** **Regularization and Efficiency in Depth**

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
