# **2 Setup**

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
