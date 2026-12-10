# **A Model, Loops, and Training**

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
