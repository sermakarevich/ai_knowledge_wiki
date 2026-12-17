# Looped Transformers: From Parameter Efficiency to Inference-Time Scaling
Source: https://arxiv.org/pdf/2612.21644
Kind: pdf
Fetched: 2026-12-17T09:15:56.775242+00:00
Tool: pdfparse

## **Looped Transformers:** **From Parameter Efficiency to Inference-Time Scaling**

**Yulin Li**


Innovation Research Institute, Sangfor Technologies Inc.


[https://github.com/Mrkkew/Awesome-Loop-Transformers](https://github.com/Mrkkew/Awesome-Loop-Transformers)


**Abstract**


Looped Transformers decouple computational depth from parameter count by repeatedly applying the same block of layers. Early work on machine translation used this
flexibility to reduce model size and allocate computation adaptively across tokens. Recent studies of inference-time scaling have explored whether additional passes enable
a trained model to solve more complex problems. This paper examines how architecture and training shape the use of intermediate results in language modeling, computer
vision, multimodal reasoning, and embodied control. When a model composes a sequence of operations, an intermediate result may be essential to the next step yet reveal
little about the final answer. During iterative refinement, by contrast, each pass updates an estimate of the final output. This distinction helps explain why supervising
intermediate predictions can aid refinement but hinder generalization to longer chains
of operations. When a task involves both processes, gains in accuracy from additional
passes may reflect refinement alone. A key challenge in evaluating inference-time scaling is to determine whether the model can also execute longer sequences of operations
than those seen during training.


**Design** **Layers in execution order** **Distinct layers** **Layers run**



**(a) Untied stack**


**(b) Fixed loop**


**(c) Adaptive**


**loop**



Token 1


Token 2


Token 3



1 2 3 4 5 6 7 8 9 10 11 12 12 12



_Figure 1._ **Parameter sharing and computational depth.** Each tile represents one layer evaluation. Within a design, repeated numbers

denote shared weights. (a) A conventional stack uses twelve distinct layers. (b) Three passes through four layers give the same depth.
(c) Each token uses one, two, or three passes. A vertical bar marks its final update and readout, and dashes mark skipped layers. Input
and output layers are omitted.


_Preprint._ _December 17, 2026._


1

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**


**Contents**


**1** **Introduction** **4**


1.1 What additional passes accomplish . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4


1.2 Scope and contributions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4


**2** **Origins and Evolution** **5**


2.1 Recurrent computation and effective depth . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 5


2.2 From recurrence in time to recurrence in depth . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6


2.3 Sharing parameters under a storage constraint . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7


2.4 Learning a repeatable computation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8


2.5 Recurrent language models at inference time . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8


2.6 Representations of intermediate results . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8


2.7 Depth beyond language . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 9


2.8 Boundaries of the model family . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 9


**3** **Designing and Training Looped Transformers** **9**


3.1 Order of execution and parameter sharing . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 9


3.2 Information available across passes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 11


3.3 Initializing and optimizing repeated layers . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 11


3.4 Intermediate supervision and learned halting . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13


3.5 Token-level routing and context access . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 14


3.6 Scaling under resource constraints . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 15


**4** **Capabilities and Mechanisms** **15**


4.1 Expressivity under computational constraints . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 15


4.2 From representability to learnability . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 18


4.3 Evidence from tasks with known dependencies . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 19


4.4 Depth generalization and operand selection . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 19


4.5 Decoding and intervening on intermediate states . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 20


4.6 Convergence, correctness, and stopping . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 21


**5** **Language, Reasoning, and Agents** **22**


5.1 Language modeling and the use of context . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 22


5.2 Composing facts and executing algorithms . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23


5.3 Mathematics and explicit intermediate steps . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 25


5.4 Allocating computation between depth and length . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 26


5.5 Code generation and software engineering . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 27


5.6 Tool calls and interaction with an environment . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 27


2

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**


**6** **Vision and Visual Generation** **28**


6.1 Visual representations under shared weights . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 28


6.2 Visual reasoning and the persistence of an answer . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 29


6.3 Dense prediction and spatial confidence . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 29


6.4 Video reasoning and multiview geometry . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 30


6.5 Recurrent computation within a generator . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 31


**7** **Multimodal and Specialized Models** **33**


7.1 Vision and language . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 33


7.2 Speech recognition, audio perception, and synthesis . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 34


7.3 Embodied models and action prediction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 35


7.4 Scientific sequences and inverse problems . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 36


7.5 Adaptive depth at a fixed mean pass count . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 37


**8** **Evaluation and Systems** **39**


8.1 Choosing a comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 39


8.2 The cost of deciding whether to continue . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 39


8.3 Accounting for work and memory . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 42


8.4 Which cached states can be shared? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 42


8.5 From average depth to service time . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 44


8.6 Parallel execution and speculative decoding . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 44


8.7 Reproducible comparisons across workloads . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 45


**9** **Challenges and Future Directions** **46**


9.1 When does a learned operation generalize? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 46


9.2 How much can a stopping policy gain? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 47


9.3 How should training and inference budgets be coupled? . . . . . . . . . . . . . . . . . . . . . . . . . . . 48


9.4 When should the model seek more evidence? . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 49


9.5 Reliability across exits . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 49


9.6 Limits of the available evidence . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 50


**10** **Conclusion** **50**


**References** **51**


3

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



**1. Introduction**


In a conventional Transformer, increasing depth means
learning and storing a new set of weights for each additional layer (Vaswani et al., 2017). Early work on machine
translation explored whether a smaller set of layers could
perform the work of a deeper network (Dabre & Fujita,
2019; Dehghani et al., 2019). The idea was to feed the output of a block of layers back into the same block. In such
a _looped_ _Transformer_, each application of the block constitutes one _pass_ . Three passes through a four-layer block
give a computational depth of twelve layers with only four
sets of weights (Figure 1).


Once the layers are shared, the number of passes can vary
even within a sentence. The Universal Transformer learned
to allocate different numbers of passes to different tokens
(Dehghani et al., 2019). Recent language models exploit
the same flexibility to spend more computation on a difficult question at inference time. A model that generates a
chain of thought extends its computation by writing intermediate steps as additional tokens (Wei et al., 2022). A
looped model can also devote more computation to each
of those steps by running the shared block again before
predicting the next token (Geiping et al., 2025; Zhu et al.,
2025).


The challenge is to learn an update that remains useful as
the number of passes grows. Training a model to predict
an answer after a fixed number of passes gives it little incentive to improve that answer on the next pass. Indeed,
in translation and image segmentation, looped models can
approach the accuracy of equally deep models with distinct
weights, yet lose accuracy when run beyond their training
depth (Dabre & Fujita, 2019; An et al., 2026b). On some
reasoning tasks, accuracy continues to improve over a wide
range of depths (Geiping et al., 2025; Zhuang et al., 2026).
What accounts for this difference?


**1.1. What additional passes accomplish**


The value of a pass depends in part on what the preceding
pass has made available. To answer a question that requires
two lookups, for instance, the model may first have to identify the entity to search for in the second lookup (Zhang
& Chen, 2026; Xie et al., 2026). By using the first result
to guide the second lookup, the model can _compose_ two
relations and connect entities that are never directly linked
in the input. In image segmentation, the first pass may already produce a plausible outline. The model can then use
the outline to guide attention as it _refines_ the boundary (An
et al., 2026b).



A single task can require both operations. Consider two
cameras with no landmarks in common. If each shares landmarks with a third camera, we can estimate their relative
orientation by composing two rotations (Pan et al., 2026).
Other cameras may provide alternative paths between the
same two views. The estimates along these paths need not
agree, and reconciling them can improve accuracy (Chen
et al., 2026d). Figure 3 illustrates how composition and
refinement work together.


Varying the number of views needed to connect two cameras tests how many rotations a model can compose (Pan
et al., 2026). Varying the number of passes on a fixed set
of views tests whether extra computation improves the estimate. A study of _depth generalization_ must specify which
quantity exceeds its training range. A model can run for
more passes without having to solve a longer problem (Fan
et al., 2025). When the pass count varies during training,
even a test well above the mean may still fall within the
training range (Geiping et al., 2025).


**1.2. Scope and contributions**


Previous surveys have examined the interaction of architecture, training, and inference (Le et al., 2026), compared
models under different resource constraints (Azizi et al.,
2026b), and assessed the evidence for reusable computation (Lu et al., 2026c). We bring these perspectives together
by tracing how models use intermediate results to compose
operations and refine estimates across tasks (Figure 2).


The role of an intermediate result has consequences for
training. We can compare an early boundary estimate with
the target. An intermediate lookup, however, may provide
exactly what the next pass needs while revealing little about
the final answer. We examine how architecture and training
shape these intermediate states and how experiments can
establish what the model uses them for (Sections 2–4).


The value of another pass also depends on what else the
model could do in the same time. A language model could
generate another token (You et al., 2026), an image generator could take another denoising step (Chng et al., 2026),
and a robot could act before the scene changes (Tur et al.,
2026). We compare how models use depth in these settings
(Sections 5–7) and how to measure quality and cost over a
complete task (Section 8).


For visual and textual question answering, we reanalyze
published results to ask how much a model gains by choosing a depth for each question under a common budget (Sections 7.5 and 8.2). We close with open problems in learning
reusable operations, allocating computation, and deciding
when to seek new evidence (Section 9).



4

**Foundations**


**Applications**


**Evaluation**



**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**


2.1 What changes between passes over a fixed input?


2.8 What distinguishes a pass from a new model call?


3.2 Which earlier states can a block read again?


3.4 How can training make an early prediction useful?


4.4 Can a model apply a rule to a longer problem?


4.5 How can we tell whether a model uses a stored result?


5.2 Can one lookup guide the next?


5.6 Can more work per token shorten an interaction?


6.3 How does a predicted mask guide the next pass?


6.5 When does a pass help more than a sampling step?


7.1 Can the question change how an image is encoded?


7.3 How does a robot revise an action before executing it?


8.2 What does it cost to decide whether to continue?


8.5 When do fewer passes reduce latency?



![](../images/source-p5-1.png)

![](../images/source-p5-2.png)

![](../images/source-p5-3.png)

9.1 Why can a familiar operation fail on a longer problem?


9.4 When is new evidence worth more than another pass?


_Figure_ _2._ **Research** **questions** **in** **looped** **Transformers.** The first group concerns what a shared block learns to repeat. The second

examines how tasks use those operations. The third asks when the gains justify the cost and which questions remain open.



**2. Origins and Evolution**


Two studies of machine translation released in July 2018 illustrate the different aims of early work on weight sharing
(Azizi et al., 2026b, Sec. 4.1). Recurrent stacking reduced
model size by replacing a deep encoder and decoder with
one shared layer in each (Dabre & Fujita, 2019). The adaptive Universal Transformer used sharing to vary the amount
of computation within a sentence, learning to stop updating
some tokens while continuing to process others (Dehghani
et al., 2019).


If the shared layers learn a repeatable operation, a model
may also be able to solve longer problems by running for
more passes. We first describe how a pass updates the
model’s state (Figure 3), then trace how work on model
size, adaptive computation, and generalization developed
in parallel (Figure 4).


**2.1. Recurrent computation and effective depth**


Within one evaluation, a looped Transformer updates its
state repeatedly while the external input _X_ stays fixed. The
input might be a prefix of tokens, a set of image patches,
or a noisy sample and its conditioning information at one
diffusion step. The state can occupy the input positions or
a separate set of _latent slots_ for intermediate results.



The encoder _E_ constructs a fixed representation _C_ of the input, from which _I_ initializes the state. At pass _r_, the shared
block _Fθ_ updates that state using the same parameters _θ_ as
on every other pass. The state _H_ [(] _[r]_ [)] may include a separate
memory for a provisional answer. After _R_ passes, _G_ maps
the final state to a prediction.


The block may also receive a signal _er_ that identifies the
current pass, as in the Universal Transformer (Dehghani
et al., 2019). If _er_ also specifies the requested depth _R_,
short and long runs can differ from the first update. Models
also vary in how they use _C_ . Huginn supplies the encoded
input on every pass and allows the state to be initialized at
random (Geiping et al., 2025).


If the block cannot revisit _C_, its state must retain any input information it will need. Access to _C_ frees the state to
represent a partial solution. Figure 3b illustrates the benefit. Two paths give different estimates of the same rotation.



For a fully shared block with deterministic initialization,
we adapt the notation of Le et al. (2026, App. A.1) and
write



_C_ = _E_ ( _X_ ) _,_ _H_ [(0)] = _I_ ( _C_ ) _,_



(



_H_ [(] _[r][−]_ [1)] _, C, er_



_,_ 1 _≤_ _r_ _≤_ _R,_



(1)



_H_ [(] _[r]_ [)] = _Fθ_



)



_._



_y_ ˆ = _G_



(



_H_ [(] _[R]_ [)][)] _._



5

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**


**(a) One model evaluation** The external input stays fixed



![](../images/source-p6-1.png)







_y_ ˆ





**(b) Composing camera rotations** **(c) Refining the rotation from A to C**



![](../images/source-p6-2.png)









A to C


20 _[◦]_ via B


24 _[◦]_ via D



Mean of the two estimates = 22 _[◦]_





![](../images/source-p6-3.png)





Initial Update 1 Update 2



Limit



_Figure_ _3._ **How** **one** **block** **can** **compose** **relations** **and** **refine** **an** **estimate.** (a) The model applies the shared block _R_ times before

readout. Dashed arrows mark optional inputs (Equation (1)). (b) Adding planar rotations along the paths through B and D gives two
estimates of the rotation from A to C. (c) Starting at 20 _[◦]_, each update moves halfway toward their mean of 22 _[◦]_ . The angles and update
rule are illustrative.



On each pass the block can use the path data to refine the
estimate stored in its state (Figure 3c).


For partial sharing, write _Fθ,ϕr_ with shared weights _θ_
and pass-specific weights _ϕr_ . If each pass has its own
adapter, running beyond the last assigned pass requires a
rule for reusing or extending the adapters (Lu et al., 2026c,
Sec. 2.3).


**Parameter sharing and computational cost.** Following
Azizi et al. (2026b), let _P_ and _Q_ count the unshared layers
before and after a block of _B_ distinct layers. If every position executes _R_ passes through that block, the number of
distinct layers _L_ and the executed depth _D_ are


_L_ = _P_ + _B_ + _Q,_ _D_ = _P_ + _BR_ + _Q._ (2)


With variable depth, the model may continue updating a
position after making a prediction there. Later positions
may need to read its keys and values from a deeper pass
(Section 8.4). Let _Ei_ denote the pass used for prediction
at position _i_, or the last contributing pass if the prediction
combines several states. Let _Ri_ count all passes executed
there, including work done for other positions. For consecutive updates starting at pass one, _Ei_ _≤_ _Ri_ .


Suppose each outside layer runs once per position and each
active pass visits all _B_ layers. Position _i_ then executes
_Di_ = _P_ + _BRi_ + _Q_ layers. Across _n_ positions the total
number of position–layer evaluations is


∑ _n_



_W_ = _n_ ( _P_ + _Q_ ) + _B_



_Ri._ (3)



The three tokens in Figure 1c take one, two, and three
passes through four layers ( _P_ = _Q_ = 0). Both this schedule and two passes per token require _W_ = 24 evaluations.
Yet a synchronous implementation needs three rounds for

the variable schedule and two for the uniform one. The
schedules can also differ in how many query–key pairs attention must process.


The counts in Equation (2) have similar limits. When position _i_ attends to a deeper state elsewhere, the chain of
operations behind its prediction can exceed _Di_ . The number of distinct layers _L_ also tells us little about storage if
only part of a layer recurs or several layers share a bank of
experts (Section 3).


**2.2. From recurrence in time to recurrence in depth**


The distinction between reading a new input and updating
an existing state predates the Transformer. In a conventional recurrent encoder, each update processes the next
word in the source sequence (Sutskever et al., 2014). Adaptive Computation Time (ACT) allowed the network to
update its state several times before moving on (Graves,
2016). A learned halting rule determined when to advance,
and a penalty discouraged unnecessary updates.


Self-attention lets a position consult others on each pass
(Vaswani et al., 2017). The attention mask determines
which positions are visible. As their representations evolve,
the queries and keys change even though the projection matrices stay fixed. The result of one lookup can then guide
the next.



_i_ =1



6

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**


**2016** **2017** **2018** **2019** **2020** **2021** **2022** **2023** **2024** **2025** **2026**



Low-rank corrections



**Sharing**
**parameters**


**Allocating**
**computation**


**Algorithmic**
**tasks**


**Beyond**
**language**



|CT|Col2|ALB|ERT|Pond|erNet|Col7|Col8|Hug|MiM<br>inn|
|---|---|---|---|---|---|---|---|---|---|
|Un|iversal T|ransform|er||P|rogram|executio|Ou<br> n<br>|ro<br>Operand|
||||E<br>UST (s|asy-to-ha<br> peech)|rd transf|er|Longer|inputs|RD-|


SReT (vision)







Recurrent stacking





Looped-DiT





_Figure_ _4._ **Selected** **milestones** **in** **recurrent** **computation.** Dates refer to the first public release, except for the Universal Speech
Transformer (UST), dated by its proceedings. Adaptive Computation Time (ACT), PonderNet, and work on transfer from easy to hard
problems illustrate related developments in recurrent networks.



In the adaptive Universal Transformer, a position that stops
updating retains its state, so other positions can still attend
to it (Dehghani et al., 2019). Freezing the state also limits what they can retrieve. A state sufficient for the current
token’s prediction may still need to change to supply information to a later token.


A learned stopping rule must balance the value of a later
prediction against the cost of reaching it. PonderNet combines the expected prediction loss with a penalty for deviating from a prior distribution over stopping times (Banino
et al., 2021). Section 3 examines how the choice of prior
affects training.


**2.3. Sharing parameters under a storage constraint**


Weight sharing can also reduce model size when all tokens
receive the same number of passes. Each row of Table 1
follows one model that repeats a single encoder layer and
a single decoder layer (Dabre & Fujita, 2019). The pass
count applies to each side separately. Along the diagonal,
increasing both training and test depth from one pass to six
raises BLEU from 23.89 to 25.84. A Transformer with six
distinct layers on each side scores 26.22.


Reading across a row gives a different picture. The model
trained for one pass scores only 0.88 BLEU when run for
six. Even the model trained for six passes falls to 24.87 at
eight passes and 2.56 at one. Sharing weights made these
models compact, but each performed best at the depth it
had learned to use.



_Table 1._ English-to-Japanese translation on the Global Communi
cation Plan corpus (Dabre & Fujita, 2019, Fig. 3(1), AAAI version). Bold scores give BLEU at the depth used for training. Each
row holds the weights fixed.


**Passes at test time**


**Training passes** **1** **3** **6** **8**


1 **23.89** 12.33 0.88 0.21

3 11.32 **25.02** 22.63 20.03

6 2.56 20.61 **25.84** 24.87


**Which** **weights** **to** **share.** The savings from sharing depend on which parts of a layer carry the most parameters.
ALBERT factorized the embedding matrix and tested several ways of sharing the remaining weights across depth
(Lan et al., 2020, Table 4). With 128-dimensional embeddings and distinct layers, ALBERT-base had 89 million parameters and a mean score of 81.6 across five benchmarks.
Sharing attention alone saved 25 million parameters with
little change in score (81.7). Sharing only the feedforward
layers saved 51 million and reduced the score to 80.2. Sharing both left a 12-million-parameter model with a score of
80.1.


ALBERT learns the shared transformations from the outset.
The layers of a pretrained model may already serve distinct
purposes. Relaxed Recursive Transformers preserve part
of that specialization through depth-specific corrections to
a shared matrix (Bae et al., 2025a). In a sparse model,
layers can share the same experts and specialize through
the parameters that select and combine them (Qiu et al.,



7

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



2026; Zeng et al., 2026b). Section 3.1 examines how these
choices interact with the execution order.


**2.4. Learning a repeatable computation**


Choosing which weights to share leaves open what the
shared layers should learn to do. In some tasks the structure of the problem suggests an operation that remains useful as the problem grows. A maze solver, for example, can
mark the cells it can reach from the start. At each step it
marks every adjacent cell it can enter without crossing a
wall. Schwarzschild et al. (2021) studied whether recurrent
convolutional networks trained on easy instances could exploit such regularities to solve harder ones.


More generally, the operation a block repeats can be the
execution of a single instruction. In the construction of Giannou et al. (2023), each pass reads the next instruction in
a program and updates the machine state. When only examples are available, the model must infer the procedure.
Several procedures may agree on all training examples yet
diverge on harder inputs.


Intermediate states can help narrow the possibilities. Yang
et al. (2024) trained looped Transformers to predict function values from examples in a prompt. Some models continued to make stable predictions beyond the training depth.
The authors fitted auxiliary predictors, or _probes_, to the hidden states and recovered quantities used in least-squares estimation. Several algorithms could produce these quantities. For a simpler linear-attention model, Gatmiry et al.
(2024) identify conditions under which training yields a
specific algorithm, a form of preconditioned gradient descent.


On discrete tasks we can often test a proposed algorithm
one step at a time. For binary addition, it specifies the carry
at each step (Fan et al., 2025). For an arithmetic expression, it specifies where to find the operands of each operation. The experiments in Section 4.4 direct attention to
those positions while leaving the model to compute the values (Guilhot et al., 2026).


**2.5. Recurrent language models at inference time**


A language model working through a calculation can write
down a partial result or retain it in a hidden state (Azizi
et al., 2026b, Sec. 3.6). A chain of thought appends tokens
that later positions can read (Wei et al., 2022). Coconut
passes the preceding hidden state to the next reasoning position (Hao et al., 2025). A looped block updates existing
positions. Unless it caches earlier states, it must retain what
it needs in the evolving representation or recover it from the
input.


Language models also differ in who sets the depth and



when. Huginn samples the number of passes through a recurrent middle block during pretraining and lets the user
choose a depth at inference (Geiping et al., 2025). Ouro
learns a distribution over exits, the points at which the
model can return a prediction (Zhu et al., 2025). Mixtureof-Recursions routes individual tokens through shared layers (Bae et al., 2025b). When tokens take different paths,
the model must specify which versions of their keys and
values remain visible to others.


**2.6. Representations of intermediate results**


Whether the depth is fixed or chosen at run time, a model
needs a way to carry useful information from one step to the
next (Chen et al., 2026c). Some models reserve additional
positions for partial results. Others feed a distribution over
words back to the same positions or keep a working state
separate from the current answer.


**Additional** **sequence** **positions.** Even identical filler tokens give a model distinct positions at which to store intermediate results. On two synthetic tasks, 3SUM and
2SUM-Transform, Pfau et al. (2024) found that the benefit of these positions varied with training. On 3SUM, for
example, filler tokens improved performance under some
training conditions but offered no advantage over answering immediately when demonstrations showed the steps in
sequence.


**Feedback** **through** **the** **vocabulary.** PonderLM keeps
the tokens fixed and uses the next-token distribution to revise their input embeddings (Zeng et al., 2026a, Eqs. 4–7
and footnote 1). For probabilities _pv_ and token embeddings
_uv_, the full-vocabulary feedback vector is [∑] _v_ _[p][v][u][v]_ [.] [The]

main experiments restrict this sum to the 100 most probable tokens at each position and add the resulting vectors to
the running input embeddings. Including the initial prediction, _s_ feedback steps require _s_ + 1 model calls.


If nearly all the probability mass lies on one token, the feedback vector approaches that token’s embedding. Otherwise,
redistributing mass among alternatives can change the update without changing the most likely token. The Baton
models in Section 5.2 use this property to carry evidence
about a candidate entity across lookups.


**Latent** **state** **and** **answer** **refinement.** In the Hierarchical Reasoning Model, a lower module updates its state several times before an upper module updates its own (Wang
et al., 2025). The Tiny Recursive Model (TRM) separates
the updates in time while using a single network (JolicoeurMartineau, 2025). Given the problem and a provisional answer, the network first refines a latent state over several iterations. It then uses the resulting state to revise the answer.



8

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



The model can keep a prediction intact while it works out
how to improve it.


TRM implements the same schedule with either attention or
a multilayer perceptron to mix information across positions.
Only the attention-based variant is a looped Transformer.


**2.7. Depth beyond language**


In speech and vision, the positions that hold intermediate results may correspond to acoustic frames, image patches, or
latent features. A speech encoder can stop updating some
frames while it continues to process others (Zhao et al.,
2020). A vision encoder can keep every patch active but
change which patches exchange information on each pass
(Shen et al., 2022). A third option is to move the computation to a smaller set of latent positions that can repeatedly
consult the image (Jaegle et al., 2021).


The information carried from one pass to the next can include features used to predict a grid (Wang et al., 2026f) or
an explicit estimate of camera pose (Chen et al., 2026d). In
generation and control, several passes may precede a single change in the external input. A denoiser can revise its
image and text representations before the sampler updates
the noisy image (Chng et al., 2026). A robot can revise a
proposed action sequence before it moves (Tur et al., 2026).


**2.8. Boundaries of the model family**


**Partial** **weight** **sharing.** We call a Transformer _looped_
when it repeatedly updates states at existing positions or latent slots while the external input stays fixed. At least part
of the transformation must be shared across passes. Tying the input embeddings to the output classifier falls outside this definition. The same weights serve two functions,
but neither updates the result of the other through a shared
block.


**Iteration** **across** **model** **evaluations.** A model may generate a token, edit a sequence by inserting or deleting tokens (Gu et al., 2019), or receive the result of a tool call. In
each case the next evaluation begins with a changed input.
Similarly, a diffusion sampler can change both the sample
and the noise level. For _S_ denoiser evaluations with _Rs_
internal passes in evaluation _s_, the total is [∑] _[S]_ _s_ =1 _[R][s]_ [.] [Two]

schedules with the same total can produce different outputs
because only the sampler changes the noisy input.


**Equilibrium models.** A deep equilibrium model defines
its output through a solution of _H_ _[⋆]_ = _Fθ_ ( _H_ _[⋆]_ _, C_ ) (Bai
et al., 2019). To find that solution, a numerical solver may
combine residuals from earlier steps and evaluate the transition several times per iteration. In Equation (1), the last
state in a prescribed sequence defines the prediction. A



finite sequence can yield a useful answer before the state
converges (Section 4.6).


**3. Designing and Training Looped**
**Transformers**


Section 2 defined a looped Transformer by the reuse of a
block within a single evaluation. Even with the block and
the number of passes fixed, the order in which the layers
run can change the computation. For instance, a layer that
retrieves candidates may be able to refine its search on a second pass if another layer has already compared the first set
of candidates. Table 2 compares how models share weights,
supply inputs to the block, and read out predictions. We examine how these choices and the training procedure shape
the updates a block learns.


**3.1. Order of execution and parameter sharing**


Suppose layer _U_ retrieves candidate answers and layer
_V_ compares them. Using the terminology of Takase &
Kiyono (2023), a _cycle_ applies the layers in the order
_U, V, U, V_, while a _sequence_ uses _U, U, V, V_ . In the cycle, the first comparison can guide the second search. In
the sequence, both searches finish before the first comparison. Even for linear maps, the products _V UV U_ and _V_ [2] _U_ [2]

generally differ.


In English-to-German translation, the difference in BLEU
between the two orders was small and changed sign with
depth (Takase & Kiyono, 2023, Table 1). With six distinct
layers per stack and twelve layer evaluations, the sequence
scored 27.13 and the cycle 27.04. At eighteen evaluations,
the same two orders scored 27.02 and 27.25, respectively.
The scores average three runs and seven test sets.


**Selective weight sharing.** In the MiMiMo study, the authors compared the same two schedules on a software engineering task (Zeng et al., 2026b, Fig. 3 and Table E.1). Its
pretrained mixture-of-experts (MoE) decoder has 47 layers numbered 0 through 46. Repeating layers 2 through 23
gives 69 layer evaluations in either order. After 67 billion
tokens of fine-tuning on agent trajectories with full sharing,
the cycle achieved a validation loss of 0.560 and a DeepSWE pass rate of 38.9%. Applying each layer twice in
succession gave a loss of 0.587 and a pass rate of 22.7%.


A second comparison holds the cyclic order fixed and
varies which parameters the two passes share. After 87 billion tokens, the DeepSWE pass rate is 37.2% with full sharing and 45.1% with independent copies (Zeng et al., 2026b,
Sec. 3 and Table E.1). MiMiMo shares the experts but gives
each pass its own attention, routing, and normalization parameters. It scores 44.0%, recovering 6.8 of the 7.9 percentage points gained by duplicating the entire block.



9

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**


_Table 2._ How looped Transformers share weights, update their states, and produce predictions.


**Model** **Shared component** **Inputs to each pass** **Readout or stopping rule**



_Full and partial weight sharing_

**Recurrent stacking**
(Dabre & Fujita, 2019)


**ALBERT**
(Lan et al., 2020)


**Relaxed Recursive**
**Transformers**
(Bae et al., 2025a)


**MiMiMo**
(Zeng et al., 2026b)


_Control of recurrent depth_

**Universal Transformer**
(Dehghani et al., 2019)


**Huginn**
(Geiping et al., 2025)


**Ouro**
(Zhu et al., 2025)


**Mixture-of-Recursions**
(Bae et al., 2025b)


**LoopFormer**
(Jeddi et al., 2026)


_Retention of intermediate results_

**PonderLM**
(Zeng et al., 2026a)


**Dreamer**
(Knupp et al., 2026)


**TRM with attention**
(Jolicoeur-Martineau, 2025)


_Task-specific refinement_

**LoopSight**
(Wang et al., 2026f)


**Looped-DiT**
(Chng et al., 2026)


**LoopLook**
(Ye et al., 2026b)


**RD-VLA**
(Tur et al., 2026)



One encoder layer and one
decoder layer



Token states and, for decoding,
encoder outputs



Fixed depth on each side



Entire encoder layer Bidirectional token states Fixed encoder depth



Base matrices with separate
low-rank corrections



States from the preceding
adapted layer



Experts in 22 layers Token states after pass-specific
attention and routing


Attention and transition Token states, positions, and
step index


Middle block Current state and fixed encoding
of the input



Same depth as the original model


Two passes, then the
unshared layers


Fixed depth or a separate exit for
each token


Final layers after a specified
number of passes



Language model stack Updated residual stream Fixed depth or a per-token gate



Stack for selected tokens Active states or all visible
first-pass keys and values


Time-conditioned block State, normalized time, and
step size


Language model Input embeddings with
accumulated feedback



Block with attention
across passes



Context and earlier states of the
same token



Network for both updates Problem, working state, and
current answer state


Visual reasoning block Visual features and a memory of
past predictions


Five denoiser blocks Image and text states at a fixed
diffusion time


Visual layers Visual features conditioned on
the question


Action prediction head Observation context and evolving
action features



A single routing decision or one
per pass


End of the chosen schedule


Next-token prediction after a fixed
number of updates


Readout at a chosen depth


Answer revision after several
internal updates


Grid read from memory


Four passes before the final
denoiser blocks


Shared exit for all tokens, with
per-token fusion


Small change in predicted actions
or a depth limit



Experts account for 98% of the parameters in the repeated
layers. Sharing them limits the increase in model size to
0.74%, compared with 38% for independent copies.


**Routing** **through** **shared** **experts.** Sharing experts still
leaves room for specialization. A router chooses which experts process a token and how to combine their outputs. For
a token with representation _h_ at pass _r_, the selected experts
contribute

∑



Here _Sr_ ( _h_ ) indexes the selected experts _fj_ and _wrj_ ( _h_ )
gives the weight of expert _j_ . Even a shared router can select different experts as _h_ evolves. To isolate the effect of
specializing the routers themselves, we can compare their
choices on the same token representation.


The Sparse Universal Transformer extends routing to attention. Its attention experts use distinct query projections
and share the key and value projections (Tan et al., 2023).



_Mr_ ( _h_ ) =



_wrj_ ( _h_ ) _fj_ ( _h_ ) _._ (4)



_j∈Sr_ ( _h_ )



10

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



MoEUT also routes both attention and feedforward computation, grouping several layers into one recurrent unit (Csordás et al., 2024). In MoRE, adjacent layers draw on a common expert pool using separate routers and learned depth
information (Qiu et al., 2026).


**3.2. Information available across passes**


**Persistent access to the input.** Which expert a router selects and what a layer retrieves both depend on the information available at the start of a pass. A block that can
reread the input may recover details it has lost. In Huginn,
a short stack called the _prelude_ computes the context _C_ in
Equation (1) once. A linear adapter combines _C_ with the
current state on each pass. A final stack, the _coda_, transforms the result for prediction (Geiping et al., 2025).


Reserving layers for the prelude and coda need not entail
rereading the input. To examine the layout first, consider
two models with 112 layer evaluations, 28 distinct layers,
about 730 million parameters, and 336 billion training tokens (Huang et al., 2026a, Table 2). Repeating the full stack
four times (28 _×_ 4) gives 20.8% on MATH500. Repeating
twelve middle layers eight times, with eight independent
layers on either side (8 + 12 _×_ 8 + 8), gives 32.8%. The
second layout changes both the placement of the block and
the number of passes.


A second comparison fixes the 8 + 12 _×_ 8 + 8 layout
and varies only whether the block rereads the output of
the prelude (Huang et al., 2026a, Table 3). Restoring access on each pass raises HumanEval+ pass@1 from 28.66%
to 34.15% but lowers MATH500 accuracy from 32.8% to
29.2%. On MATH500, the advantage of the recurrent middle block over the repeated full stack persists even though
rereading the input hurts performance.


**Access** **to** **earlier** **states.** Rereading the input may recover a fact, but reconstructing an intermediate result can
take several passes. In Dreamer, each token can attend directly to its earlier states (Knupp et al., 2026, Sec. 3.3). A
later query chooses which of these states to retrieve. Their
storage grows with depth, but the decoder can release them
when it finishes processing the token. Keys and values used
in causal attention must remain available to later tokens.


To keep memory use independent of depth, InfiLoop stores
a weighted average of past states, scoring each state as it
arrives and discounting earlier contributions geometrically
(Li et al., 2026b, Sec. 3). A vector and a scalar per position
suffice to update the average exactly, at the cost of some
flexibility. Once two states enter the average, each later
pass discounts them by the same factor, fixing their relative
weight before the next query arrives.



**Depth and budget information.** Without a step signal or
pass-specific weights, a deterministic block produces the
same update whenever it receives the same state and context. To make its behavior depend on which pass it is executing, the Universal Transformer encodes the step index
separately from token position (Dehghani et al., 2019). A
pass-specific adapter can serve a similar purpose.


Some models also receive the planned depth. LoopFormer
supplies a normalized time and a step size and encourages
short and long runs to agree on the final prediction (Jeddi
et al., 2026). A run planned for four passes can then differ
from the first four passes of a run planned for eight. Comparing predictions at passes four and eight of the longer run
measures the benefit of continuing. Comparing the final
predictions of the two runs measures the effect of choosing
a budget in advance.


**3.3. Initializing and optimizing repeated layers**


**Training depth and supervision.** Learning to work with
different budgets involves three choices. The _forward hori-_
_zon_ determines how many passes the model executes during training. The _backward horizon_ determines how many
of those passes receive gradients from a given loss through
the recurrent state. A third choice is where to apply that
loss. Even a loss applied only at the last pass can send gradients through every preceding pass.


Huginn varies the forward horizon by drawing the number
of passes as one plus a Poisson variable with a lognormally
distributed rate (Geiping et al., 2025). Short runs are common, but some runs are much longer than the mean. A test
run can exceed the mean training depth and still lie within
the range of depths seen in training. Raising the mean also
reduces the number of training tokens that fit in a fixed compute budget.


**Depth** **curricula.** One way to limit this cost is to introduce variable depth late in training. In experiments
on 200M-parameter models trained on 2.52 billion tokens,
Piterbarg et al. (2026) use two passes for the first 67%
of training and then sample uniformly from one to 16
passes. Compared with uniform sampling throughout, this
schedule reduces estimated training computation by 45.3%.
Mean negative log likelihood over evaluation depths 1
through 16 stays within 0.5% of the baseline (Piterbarg
et al., 2026, Fig. 2).


The average conceals a trade-off. With the same switch at
67%, starting with one pass gives a better first prediction
than starting with two or four. From the third pass onward,
the ranking reverses. An evaluation that gives equal weight
to every depth may favor a poor curriculum for a service
where most requests finish early.



11

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



**Adapting** **a** **pretrained** **stack.** A depth curriculum can
shape a shared block from the start. Converting a pretrained model poses a different problem because the layers to be combined have already specialized. For matrices
_W_ ∑1 _, . . ., WR_ of the same shape, the mean _W_ [¯] minimizes

_r_ _[∥][W][r]_ _[−]_ _[W]_ _[∥]_ [2] _F_ [over] _[ W]_ [.] [This criterion weights all direc-]

tions equally, even those the inputs rarely activate. It also
treats each error separately, although changing one layer
changes the inputs to the next.


Relaxed Recursive Transformers combine a shared matrix with low-rank, depth-specific corrections (Bae et al.,
2025a). One initialization truncates the singular value decomposition of _Wr_ _−_ _W_ [¯] and stores the resulting low-rank
approximation as a product _ArDr_ . The effective matrix

_W_ ¯ + _ArDr_ preserves the leading singular directions of the
residual at the cost of storing a pair of factors for each layer.



The chain rule gives



_r_ _[⊤]_ +1 _[· · ·][ J]_ _R_ _[⊤]_



_R_ _[∇]_ _H_ [(] _[R]_ [)] _[ℓ][R][.]_ (6)



_∇θℓR_ =



∑ _R_


_r_ =1



_K_ _[⊤]_



_r_ _[⊤][J]_ _r_ _[⊤]_



_r_ _[∥][W][r]_ _[−]_ _[W]_ _[∥]_ [2]



Relaxed Recursive Transformers combine a shared matrix with low-rank, depth-specific corrections (Bae et al.,
2025a). One initialization truncates the singular value decomposition of _Wr_ _−_ _W_ [¯] and stores the resulting low-rank
approximation as a product _ArDr_ . The effective matrix



The availability of low-rank corrections also changes which
initialization works best. Among strictly tied variants of
Gemma, TinyLlama, and Pythia, selecting layers at intervals through the original stack gave the best mean fewshot performance after further training on SlimPajama (Bae
et al., 2025a, Sec. 3.4). With low-rank corrections, initializing from the mean and approximating the residual could
outperform layer selection. Adding corrections to the selected layers sometimes reduced accuracy.


**Extending** **the** **depth** **of** **a** **pretrained** **model.** To add
depth while retaining the existing layers, McLeish et al.
(2026) gradually increase the mean pass count during
continued training. A training-free alternative scales the
change in state at each pass (Chen et al., 2026a, Eq. 10).
For a frozen block _g_ applied _R_ times, a damped Euler update replaces _h ←_ _g_ ( _h_ ) with


_h_ _←_ _h_ + _[g]_ [(] _[h]_ [)] _[ −]_ _[h]_ _._ (5)

_R_


If _g_ ( _h_ ) _−_ _h_ stays constant, the _R_ updates together give exactly the result of applying _g_ once. In general the residual
changes at each step and the total displacement equals the
mean of the _R_ residuals. Changing _R_ alters the first step
and can change all subsequent residuals.


**Gradient** **propagation** **across** **passes.** During training,
the cost of additional forward passes can be offset by shortening backpropagation. To see what this omits, consider
a fixed sequence of differentiable updates with a terminal
loss _ℓR_ that depends on _θ_ only through _H_ [(] _[R]_ [)] . Assume _C_
and _H_ [(0)] are independent of _θ_ . For vectorized states, let
_Jr_ = _∂H_ [(] _[r]_ [)] _/∂H_ [(] _[r][−]_ [1)], and let _Kr_ be the derivative of _Fθ_
with respect to _θ_ at pass _r_ with the incoming state held fixed.



Each term measures the contribution of one use of the
shared weights. For _r_ = _R_, the empty product of state Jacobians is the identity. Detaching the state before the last _k_
passes removes all terms with _r_ _≤_ _R−k_ . The earlier passes
still determine what the last _k_ passes receive, but the loss
no longer differentiates through those earlier updates. If a
separate encoder produces _C_, the final passes can still train
it through their direct access to _C_, as in Huginn’s prelude
(Geiping et al., 2025).


The discrepancy between the full gradient _g_ and its truncated counterpart _gk_ can be large. Merin (2026, Sec. 2 and
Table 1) measures _∥g −_ _gk∥_ 2 _/∥g∥_ 2 over all model parameters, one sequence at a time. For Ouro-1.4B with four forward passes and _k_ = 2, the median discrepancy is 0.81 over
16 held-out GSM8K sequences. The measurement uses a
terminal loss at a fixed checkpoint. During training, Ouro
also supervises earlier predictions.


Whether truncation improves the final model depends on
how the savings are used. Xiong et al. (2026, Fig. 10) fix
the number of forward passes at four or eight. Their fitted loss curves favor backpropagating through the last two
passes and using part of the savings to train a larger model.


The same study also holds model size fixed and spends
the savings on more forward passes. If backpropagating
through a pass costs twice as much as executing it, eight
forward passes with gradients through the last two cost as
much as four with full backpropagation. At the nominal
240M scale after 17.2 billion tokens, the four-pass model
achieves a validation loss of 2.2642 nats per token, compared with 2.2778 for the eight-pass model. The fourpass schedule achieves lower loss in all five comparisons
at matched model size, token count, and training FLOPs
(Xiong et al., 2026, Table 6). Activation memory and inference cost can still differ.


**Accumulation of residual updates.** Sharing weights can
also affect the scale of the state during the forward computation. Even small residual updates can accumulate rapidly if
they point in similar directions. For increments _δ_ 1 _, . . ., δR_
at one position,



If the increments have norms bounded above and away
from zero and the cross term is negligible relative to _√_ the
sum of squared norms, the norm of the sum grows as _R_ .



‖
∑ _R_


_r_ =1



‖2



∑


_r<s_



_δr_



=



∑ _R_

_∥δr∥_ [2] + 2


_r_ =1



_⟨δr, δs⟩._ (7)



_√_



_R_ .



12

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



Even weak alignment can change this rate. For unit increments with mean pairwise inner product _ϵ >_ 0, the squared
norm is _R_ + _ϵR_ ( _R −_ 1). For fixed _ϵ_, the quadratic term
eventually dominates and the norm grows linearly with _R_ .


At initialization, Wang et al. (2026b) observe positive alignment in a tied model and much weaker correlations in an
untied counterpart. They use separate scaling factors for
the number of distinct layers and the number of repetitions.
These factors affect the updates learned during training.
Damping in Equation (5) rescales an update after training.


**Local stability.** The Jacobians that carry gradients backward also determine whether successive passes amplify or
attenuate a small perturbation to the recurrent state.


Parcae controls how much of the preceding state enters the
residual stream (Prairie et al., 2026). It uses a negative diagonal matrix in continuous time. Discretization with positive
step sizes gives multipliers exp( _−aj_ ∆ _j_ ) with _aj,_ ∆ _j_ _>_ 0.
Each multiplier lies between zero and one, so the linear
term attenuates a perturbation along this path. The nonlinear Transformer layers can still amplify the perturbation
enough to offset that effect.


STARS penalizes instability in the learned transition at sampled depths (Yang et al., 2026d). For a differentiable update that is the same at every step, a fixed point is locally
attracting if the Jacobian there has spectral radius below
one. Equivalently, all the eigenvalues must have modulus
below one for this criterion to hold. Even near an attracting
fixed point, a perturbation can grow for several passes before decaying. STARS estimates the local dynamics with
one power iteration using a Jacobian–vector product. A
single iteration can miss directions of transient growth, and
the sampled states may be far from a fixed point.


To relate stability to prediction, let _Jr→R_ = _JR · · · Jr_ +1.
Its transpose appears in Equation (6). To first order, a
perturbation ∆ _H_ at pass _r_ changes the terminal state by
_Jr→R_ ∆ _H_ and the loss by the inner product of this vector
with the terminal loss gradient. A small displacement can
matter greatly in a direction to which the readout is sensitive. Conversely, a block that suppresses perturbations can
erase an intermediate result needed to complete the computation.


**3.4. Intermediate supervision and learned halting**


Stability gives little assurance about the quality of early predictions when only the last pass receives supervision. To
train several exits, one can assign a fixed weight to each
loss or learn a gate that weights the losses and selects an
exit at inference time.



**Supervision at multiple depths.** For a common target _y_,
let _ℓr_ denote the loss at pass _r_ . With fixed nonnegative
weights _ar_ summing to one, the objective [∑] _r_ _[a][r][ℓ][r]_ [super-]

vises each exit for which _ar_ _>_ 0. Matching the predictions
at two exits still leaves the model free to represent those
predictions in different ways.


Suppose the readout uses only the direction _h/∥h∥_ 2 of
a nonzero state _h_ . Doubling _h_ leaves the prediction unchanged but halves the relative size of a fixed residual update. A later pass may then have less influence on the
prediction. Sharma & Vu (2026) demonstrate this effect
in pre-normalized residual networks without normalization
between passes. They compare changes to the readout,
norm penalties, and alternative state transitions.



The optimum favors exits with low loss or high prior probability. Indeed, expanding _β_ KL( _π∥π_ _[⋆]_ ) gives the objective
plus a constant independent of _π_ . The divergence vanishes
at _π_ = _π_ _[⋆]_ . At inference, the gate must estimate which exits to favor from the available states without knowing the
target.


PonderNet uses a truncated geometric prior and samples an
exit (Banino et al., 2021, Secs. 2.3–2.5). Ouro subtracts a
multiple of the entropy of _π_ from the expected loss (Zhu
et al., 2025, Sec. 3.3). For fixed _R_, this is equivalent up to
a constant to using a uniform _u_ in Equation (9). At the optimum, two exits with equal losses then receive equal mass,
even if one takes many more passes to reach. Encouraging
a spread of exit depths need not encourage early exits.



**Learning a distribution over exits.** PonderNet and Ouro
allow the training loss to depend on the probability of exiting at each pass (Banino et al., 2021; Zhu et al., 2025). Let
_qr_ be the conditional probability of stopping upon reaching
pass _r_ . Under the convention that any remaining probability goes to the last pass ( _qR_ = 1), the probability of first
exit at _r_ is



∏



(1 _−_ _qs_ ) _._ (8)



_πr_ = _qr_



_s<r_


With four passes and _q_ 1 = _q_ 2 = _q_ 3 = 1 _/_ 2, only one-eighth
of the mass reaches the fourth pass. If _πr_ also determines
the weight of _ℓr_, an exit that performs well early in training
can attract still more supervision.


Regularization can keep other exits from losing nearly all
their training signal. To see how the regularizer favors
some exits over others, fix the losses for one example.
Let _u_ be a positive reference distribution over exits and
_β_ _>_ 0 control the penalty for departing from it. Minimizing [∑] _r_ _[π][r][ℓ][r]_ [ +] _[ β]_ [ KL(] _[π][∥][u]_ [)][ over all exit distributions gives]



_ur_ exp( _−ℓr/β_ )
_r_ _[⋆]_ [=] ~~∑~~ _R_



_π_ _[⋆]_



_j_ =1 _[u][j]_ [ exp(] _[−][ℓ][j][/β]_ [)]



_._ (9)



13

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



**When to continue.** A gate deciding whether to continue
needs to estimate a benefit that may emerge several passes
later. In a subsequent training stage, Ouro freezes the
language model and fits its gate to changes in token loss.
For _r_ _≥_ 2, the soft target for continuing increases with
max(0 _, ℓr−_ 1 _−_ _ℓr_ ) (Zhu et al., 2025, Eqs. 5–6). This quantity measures the gain from the pass just completed. When
a question requires two lookups, the first can identify the
right entity without reducing the answer loss. The gain may
appear only after the next pass retrieves the requested fact.


At inference, Ouro reads out its answer at the first pass
where the cumulative exit probability reaches a threshold.
On MMLU the refitted gate performs best among the reported rules at comparable mean depths, although a threshold on changes in hidden states is competitive at intermediate budgets (Zhu et al., 2025, Fig. 5). The resulting
depths describe when the decoder reads out its predictions.
Whether it can omit the remaining updates is a separate
question (Section 8.4).


A gate can learn to select among existing predictions, but
training it jointly with a model can also change the predictions themselves. On the MANO modular arithmetic task,
Popescu et al. (2026a, Sec. 5.4) freeze the backbone and
prediction head before fitting a new gate. When the model
was originally trained with a fixed prior, the new gate recovers useful early exits. When the original gate and model
were trained together, refitting yields little further improvement.


Simple rules can match a learned gate in some settings. On
fixed Ouro trajectories, the same authors calibrate thresholds on validation data (Popescu et al., 2026a, Table 3). On
held-out HellaSwag questions, thresholding the Euclidean
change in hidden states gives Ouro-1.4B 72.9% accuracy
at a mean readout depth of 3.13, compared with 72.8% at
3.94 for the gate. On MMLU the gate slightly exceeds a cosine rule (67.6% versus 67.3%). For Ouro-2.6B on MMLU,
thresholding the largest predicted probability gives 74.7%
at 3.30, close to the gate’s 74.4% at 3.33.


**Assigning credit to intermediate predictions.** Learning
when to exit requires comparing predictions across passes.
Learning from a completed solution raises a related problem of assigning credit to the passes that produced it. RLTT
computes a single advantage from the reward for the whole
solution (Williams et al., 2026). It applies the advantage to
the log probabilities of the emitted tokens at several depths.
A successful solution can reinforce predictions at several
exits even if only one of them changed the answer.


LoopRPT gives each pass its own reward during continued
pretraining (Tang et al., 2026, Sec. 3.3). A teacher formed
by averaging past model weights selects a reference depth



for each token. At every pass, the reward compares the student’s log probability for the target token with the teacher’s
at the reference depth. A second term favors earlier predictions and penalizes later ones. Its magnitude scales with
the distance from the reference depth and is weighted by
the teacher’s uncertainty.


Compared with continued next-token training from the
same checkpoint, LoopRPT raises MATH500 accuracy
from 29.4% to 37.0% at 1.4B parameters and from 43.2%
to 43.5% at 2.6B (Tang et al., 2026, Table 3). The runs
use the same data and number of steps, but generating the
teacher’s predictions and the noisy training trajectories also
costs computation.


LoopOPD uses the final pass as the teacher. On prefixes
generated by the student, it distills the terminal next-token
distribution into earlier passes. One variant freezes the
teacher and another updates it during training (Wang et al.,
2026e). The usefulness of the final prediction as a target
depends in part on how often it corrects an earlier error and
how often it overturns a correct answer. The difference in
mean accuracy can conceal high rates of both events (Section 4.6).


**3.5. Token-level routing and context access**


A decision to stop updating one token affects the context available to others. In the adaptive Universal Transformer, other positions can still attend to the state a token
retains when it stops (Dehghani et al., 2019). Mixture-ofRecursions separates the choice of which positions to update from the choice of which states those positions can
read.


Under _token-choice_ routing, each position selects its depth
at the outset. Under _expert-choice_ routing, each depth receives a fixed number of positions (Bae et al., 2025b). The
latter makes batch sizes predictable but can leak information about future tokens during autoregressive training. If
only the highest-scoring token receives a second pass, a
later token can displace an earlier one even with a causal
attention mask. Auxiliary routing and regularization help
the model approximate these selections at inference without reading future tokens.


At each depth, attention can be restricted to active positions
or use first-pass keys and values from all causally available
positions. Using first-pass states preserves a wider context
but can require more attention scores and leaves the model
reliant on earlier features (Section 8).


In the 360M-scale ablation of Bae et al. (2025b, Fig. 4c),
sharing first-pass keys and values raises negative log likelihood under expert-choice routing but lowers it under tokenchoice routing. Wider access to earlier context may compensate for routing errors, as the authors suggest. Because



14

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



the cache policy also applies during training, it can change
which routes the model learns in the first place.


One way to test whether the router chooses the right tokens
is to shuffle their assigned depths while preserving the number of tokens at each depth. For a 140M-parameter model
supervised at each pass, shuffling raises loss from 1.2202
to 1.2285 bits per byte (Wu et al., 2026, Table 5). The difference of 0.0083 bits per byte includes any effect on the
context available to other positions.


**3.6. Scaling under resource constraints**


Routing determines how much of a model each token uses.
Across models, scaling studies ask how far repeating a
block can substitute for adding parameters and how best
to use the space that sharing frees up.


One approach fits validation loss as a function of data and
a proxy for model capacity. In comparisons at a fixed execution depth, Schwethelm et al. (2026a) use the proxy


_N_ eff = _N_ once + _R_ _[φ]_ _N_ rec _,_ (10)


where _N_ rec counts distinct parameters in the recurrent component, including those used for input injection, and _N_ once
counts the remaining non-embedding parameters. For the
dense models in this study, _φ_ = 0 _._ 46. With four passes, the
recurrent block contributes 4 [0] _[.]_ [46] _≃_ 1 _._ 89 times its parameter count to the fitted capacity. The model still stores one
copy of the block and executes it four times.


In a sparse model, the space saved by sharing can accommodate more experts. SMELT studies this trade-off (Wang
et al., 2026c). The authors vary the width, expert count,
and recurrent middle stack to approximately match a conventional MoE in operations per token, non-embedding parameters, and cache size. They estimate a lower limit on the
loss for each architecture and subtract it from the observed
loss. The remaining loss declines more steeply with training compute for the recurrent design, although the slope
is sensitive to those estimates and the limited range of runs.
As Lu et al. (2026c, Sec. 6.6) emphasize, the sparse comparison changes both the use of recurrence and the allocation
of the saved capacity.


At similar parameter and operation budgets, Bai et al.
(2026, Tables 1–2) compare three ways to allocate capacity.
Relative to adding experts, adjusting depth and width lowers mean loss by 0.0007 across 20 validation sets. Redistributing capacity between attention and feedforward layers
raises it by 0.0112. The ranking varies across datasets.


In larger runs trained on a trillion tokens, two architectures
improve mean scores across four benchmarks by 1.16 and
2.29 percentage points over paired nonrecurrent baselines.
Both combine additional experts, gated recurrent updates,



and a residual connection between stages, leaving the contribution of each change unresolved.


**Data-limited** **training.** When data are scarce, a model
can spend additional computation on each example or read
the corpus more times. Gülbahar et al. (2026, Table 1)
compare two models with factorized embeddings over ten
epochs on a 10% subset of the 100-million-word BabyLM
corpus. A 27.6M-parameter model with 16 passes averages
45.80 across BLiMP, COMPS, and LAMBADA pass@5.
The 28.7M standard model scores 45.07. Extending the
standard model to 146 epochs to match the estimated cost
of training the recursive model reduces its score to 41.47
(Gülbahar et al., 2026, Table 6). On this small corpus,
spending more computation on each example proved more
effective than rereading the data.


Scaling curves describe how loss changes on average as
models grow. Explaining why an extra pass helps on one
task and hurts on another requires a closer look at the operations the block learns.


**4. Capabilities and Mechanisms**


Several algorithms can solve the same task, sometimes at
very different depths. To find the eighth successor of A in a
linked list, a query can follow eight links in sequence (Figure 5). If the records themselves can change, each record
can replace its pointer with the one stored at its destination.
Updating the records in parallel doubles the distance covered by each pointer in every round. After three rounds,
the pointer at A leads directly to the answer.


Freezing the records rules out this parallel algorithm while
leaving sequential traversal intact. Such differences in the
resources that algorithms require offer a way to test which
procedure a model has learned. We first examine what
is possible under different constraints on computation and
memory, then consider how to identify a learned procedure
by intervening on intermediate states.


**4.1. Expressivity under computational constraints**


**State-dependent** **control** **flow.** A shared block can execute different instructions on successive passes. In the construction of Giannou et al. (2023), attention retrieves an instruction and its operands by address. The block updates
memory and advances a program counter that identifies
the next instruction. The weights implement an interpreter,
while the program supplied in the input determines which
operations it performs.


The input format determines how a model can find its
operands. For graphs, Back de Luca & Fountoulakis (2024)
give additional attention heads access to the adjacency matrix and its transpose. An edge can then be read directly.



15

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**


**(a) Traversing a fixed list** Eight sequential lookups


A B C D E F G H **I**


**(b) Building shortcuts in parallel** Three rounds of updates



**Input** 1 hop


**Round 1** 2 hops


**Round 2** 4 hops


**Round 3** 8 hops



![](../images/source-p16-1.png)





_Figure 5._ **Two ways to find the eighth successor of A.** (a) With fixed links, a query follows eight pointers to reach I. (b) Each record

replaces its pointer with the one stored at its destination (Equation (11)). The distance covered by a pointer doubles each round. Only
the updates needed to construct the shortcut from A to I are shown. The three rounds count updates to the records after initialization.



Subject to limits on numerical precision and graph size, the
resulting constant-width block can simulate breadth-first
search, depth-first search, and Dijkstra’s algorithm.


**Parallel** **work** **and** **sequential** **depth.** A computation
may require many operations but only a few sequential
steps. A balanced expression tree with _n_ leaves and a binary operation at every internal node contains _n −_ 1 operations. With enough storage, a model can evaluate all nodes
at one level in parallel and finish in _O_ (log _n_ ) stages. A
written trace that records each result separately takes _O_ ( _n_ )
steps. A chain evaluated in its prescribed order offers no
such opportunity for parallelism because each operation
needs the preceding result.


For polynomial-size computation graphs, Xu & Sato (2026,
Theorems 3.5–3.6) quantify the cost of this parallelism.
Suppose a network with at most _f_ parameters can approximate each node operation to the required accuracy at logarithmic precision. Here _f_ is polynomial in input length and
inverse error. For a graph of size _S_ and depth _dG_, a chainof-thought model can simulate one node at a time in _O_ ( _S_ )
steps using _O_ ( _f_ ) parameters. The looped construction reserves enough parameters to process an entire level at once.
It takes _O_ ( _dG_ ) passes with _O_ ( _Sf_ ) parameters. Both results give sufficient resources and allow a different model
at each input length.


Another way to process more operations at once is to add
positions while keeping the width fixed. To decide whether
one vertex can reach another in a graph with _n_ vertices,
Merrill & Sabharwal (2025, Theorem 2) use the adjacency
matrix, unary encodings of the two vertices, and _n_ [3] extra



positions. The model maintains a matrix of known connections, initially linking each vertex to itself and its immediate neighbors. Position ( _i, k, j_ ) tests whether the matrix records paths from _i_ to _k_ and from _k_ to _j_ . Taking the
logical OR over _k_ doubles the maximum path length covered by the matrix. With 17 initial layers, a two-layer block
repeated _⌈_ log2 _n⌉_ times, and one final layer, Equation (2)
gives _D_ = 18 + 2 _⌈_ log2 _n⌉_ .


The number of passes grows logarithmically with _n_, but
the workspace grows cubically. Table 3 summarizes how
different constructions trade space and computation within
a pass for fewer sequential steps.


**Mutable and read-only context.** In the list example, let
_f_ map each record to its successor and let the last record
point to itself. Write _ar_ ( _i_ ) for the destination stored at
record _i_ after _r_ rounds. Starting from _a_ 0( _i_ ) = _f_ ( _i_ ), the
parallel update is



By induction, _ar_ ( _i_ ) = _f_ _[◦]_ [2] _[r]_ ( _i_ ), where the exponent counts
successive applications of _f_ . In Figure 5b, A initially
points to B. In the first round, A reads B’s pointer to C
while C builds a shortcut to E. The second round brings A’s
pointer to E and the third to I.


A separate query that starts at A needs one more round to
reach I. It spends its first pass reading the pointer from A
to B. As the records update in parallel, the query advances
two hops to D and then four more to H. On its fourth pass
it follows the eight-hop pointer at H. One hop reaches I
and the remaining seven stay there because I points to itself. Reaching an interior record would require limiting the
length of the jumps.



_ar_ ( _i_ )



_._ (11)



_ar_ +1( _i_ ) = _ar_



(



)



16

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**


_Table 3._ Computational resources and assumptions behind theoretical results on looped Transformers.


**Problem** **Result** **Assumptions and costs**



Extra heads read the adjacency matrix or its
transpose. Numerical precision limits the
instances the model can represent.


The model uses _n_ [3] extra positions, causal and
unrestricted heads, averaging over ties, and
masked pre-normalization.


At logarithmic precision, _O_ ( _Sf_ ) parameters
suffice for _S_ nodes if _f_ parameters suffice to
approximate each operation.


The lower bound assumes bidirectional attention,
limited communication, one evolving query, and
records with no prior contextualization.


The bound assumes uniformity, logarithmic
precision, and space-efficient arithmetic.


Each pass has its own cache. Together the caches
occupy Θ( _s_ ) bits under a specialized prompt
encoding.



**Graph algorithms**
(Back de Luca & Fountoulakis, 2024)


**Reachability**
(Merrill & Sabharwal, 2025)


**Computation graphs**
(Xu & Sato, 2026)


**Layered pointer chasing**
(Xie et al., 2026)


**State compression**
(Zhang, 2026)


**Machine simulation**
(Zhou & Lu, 2026)



A fixed-width block can simulate graph
search and shortest-path algorithms.


For _n_ vertices, 17 initial layers, _⌈_ log2 _n⌉_
passes through two layers, and one final
layer suffice.


A looped model approximates a
polynomial-size graph of depth _dG_ in
_O_ ( _dG_ ) passes.


For _k_ hops, _⌈_ log2( _k_ + 1) _⌉_ parallel passes
suffice. A frozen context can require _k_
passes.


Simulating _R_ passes on a read-only input
of length _n_ with _M_ mutable bits takes
_O_ ( _M_ + log _n_ + log _R_ ) bits.


For a machine using space _s_, _R_ passes per
token can reduce the window to _O_ ( _s/R_ )
under the conditions in Section 4.1.



For layered pointer chasing with bidirectional attention,
Xie et al. (2026, Theorems 4–5) prove that allowing the
model to update the records can reduce the required depth.
In _R_ passes, a query can cover up to 2 _[R]_ _−_ 1 edges if all
records update in parallel. A constant-width, single-head
model at logarithmic precision can then traverse _k_ hops in
_⌈_ log2( _k_ + 1) _⌉_ passes. With a frozen cache, only the query
changes. At least _k_ passes are necessary if the records have
not been contextualized and communication satisfies the authors’ bandwidth bound for finite-precision tiled softmax.


Between these extremes, a model can update the records
for _u_ passes and then freeze them. For 0 _≤_ _u_ _≤⌈_ log2( _k_ +
1) _⌉_, another _⌊k/_ 2 _[u]_ _⌋_ passes on the query suffice (Xie et al.,
2026, Corollary 4). In our example, two full passes take the
query to D. Two jumps of up to four hops each take it to H
and then I. Keeping all records active would also take four
rounds.


Freezing the records halfway through saves work even
though it saves no rounds. With dense attention over _n_
positions including the query, the first evaluates 2 _n_ [2] + 2 _n_
query–key pairs per head and the second 4 _n_ [2] . In general,
freezing after _u_ rounds gives _O_ ( _un_ [2] + _n⌊k/_ 2 _[u]_ _⌋_ ) scores per
head. Minimizing the number of rounds and minimizing total work can favor different schedules.


The bandwidth assumption matters when interpreting the
experiments in the same study. The authors trained models
with ten vertices per layer, a size at which the asymptotic
lower bound need not apply. A causal decoder whose prefix
already encodes relations among records also lies outside
the setting of the lower bound.



**Working** **memory** **and** **generated** **tokens.** Updating a
single query illustrates the difference between the information a model can read and the information it can retain. A
written derivation creates storage with every generated token. An internal computation may instead have to fit in
a fixed number of mutable slots, regardless of how much
input it can read.


Consider a read-only input of length _n_ and _m_ mutable
slots of width _d_, each coordinate stored in _b_ bits. Under
logspace uniformity, logarithmic precision, and arithmetic
using _O_ ( _b_ ) space on _b_ -bit values, a deterministic simulation needs _O_ ( _mdb_ + log _n_ + log _R_ ) bits of working space
(Zhang, 2026, Theorems 4.2 and 4.4). The three terms account for the contents of the slots, a position in the input,
and a counter for the passes.


If _mdb_ and log _R_ are polylogarithmic in _n_, the simulation
uses polylogarithmic space. Suppose some polynomialtime problems require more space. The compressed model
then cannot solve a P-complete problem such as Boolean
circuit evaluation. Otherwise, reductions using logarithmic
space would put every polynomial-time problem within the
same space bound. A chain-of-thought model can evaluate
the circuit by writing a trace of polynomial length. A recurrent model with _ndb_ mutable bits across all input positions
also falls outside this compressed regime.


With a larger memory budget, a complementary result
trades generated tokens for internal computation. Zhou &
Lu (2026, Theorem 4.3, Corollary 4.5, and Proposition 5.1)
simulate a multitape Turing machine running for _t_ steps
in space _s_ with a constant-precision looped Transformer.



17

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



For fixed integer _k_ _≥_ 1 and _R_ = _O_ ( _s_ [1] _[/k]_ ), the construction uses a context window of size _O_ ( _s/R_ ) and generates _O_ ( _ts_ [1] _[/k]_ _/R_ ) tokens under a specific prompt encoding.
The hardmax construction extends to the authors’ finiteprecision softmax implementation because scores sufficiently far below the maximum receive exactly zero weight.


The window can shrink because the model stores information elsewhere. Each pass retains a separate cache, and
the combined caches still occupy Θ( _s_ ) bits. The encoded
prompt itself has Θ( _s_ ) tokens. In practical decoders, too,
the visible sequence length can be a poor guide to the memory needed to serve a request (Section 8).


**Sampling** **during** **a** **computation.** A written derivation
also lets each sampled token guide subsequent computation. Sampling only the final answer leaves the preceding computation unchanged. Xu & Sato (2026, Sec. 4 and
Lemma C.17) study this difference on the problem of estimating the number of valid completions of a prefix. Both
models use a single parameter set across input lengths, logarithmic precision, and polynomially many steps. The chainof-thought model samples intermediate tokens, while the
recurrent model is deterministic until the final draw.


The comparison concerns the estimate available to a linear
readout before the final draw. The authors consider selfreducible counting problems, where fixing a prefix gives
a smaller instance of the same problem. They assume
that some such problems admit a fully polynomial randomized approximation scheme but no deterministic counterpart. Under this assumption, intermediate samples give the
trace model an approximation guarantee unavailable to the
deterministic loop. The result leaves open what a recurrent
model could achieve by drawing fresh randomness on every
pass.


**Approximation of continuous functions.** For inputs of a
fixed length, another way to measure expressivity is to ask
how closely a model can approximate a target function. Xu
& Sato (2025) establish density in the _L_ _[p]_ norm for continuous permutation-equivariant maps on a unit cube. Their
construction allows real-valued weights to vary with the
desired accuracy and considers scaling factors that change
with the pass index. A more accurate approximation at
greater depth may therefore require new weights.


These constructions establish what a model with particular
resources can compute. When several procedures fit within
the same budget, their intermediate results can reveal which
one training selected.



The final inequality follows from (1 _−_ 1 _/κ_ ) _[R]_ _≤_ _e_ _[−][R/κ]_ .
For the step size above, this gives a tighter decay factor
than _e_ _[−][R/]_ [(2] _[κ]_ [)] in Chen et al. (2025, Theorem 4.5). Both
bounds limit the error after a given number of updates with
fixed weights. They do not specify how long it takes to
learn those weights.


In particular, two inputs of the same length can require different depths. When _λj_ is small relative to _λ_ max, the error
along that direction can persist long after the other components have nearly vanished.



**4.2. From representability to learnability**



In linear regression, a candidate algorithm makes a quantitative prediction about how a model should refine its estimate on each pass. Let _X_ be a design matrix with _n_ examples as rows and _y_ the vector of targets. For the leastsquares loss _∥Xw_ _−_ _y∥_ [2] 2 _[/]_ [(2] _[n]_ [)][,] [a] [preconditioned] [gradient]

step with the step size absorbed into the matrix _A_ takes the
form



_wr_ +1 = _wr −_ [1]



(12)
_n_ _[AX]_ _[⊤]_ [(] _[Xw][r][ −]_ _[y]_ [)] _[,]_



where _A_ rescales and mixes directions in coefficient space.
The data stay fixed while the residual _Xwr−y_ changes with
each estimate. A network can represent the residuals and
the prediction at a query point without explicitly returning
the coefficients.


For a restricted class of looped linear-attention models, Gatmiry et al. (2024, Theorems 3.2–3.4) construct weights that
implement several such updates. Under Gaussian assumptions and a condition relating sample size, dimension, and
depth, they characterize an optimum of the population risk.
Its preconditioner approximates the inverse population covariance. A separate bound on the loss reached by gradient flow requires isotropy and a restricted parameterization.
Extending that optimization guarantee to softmax attention
would require a new argument.


A related problem makes the effect of refinement explicit.
In the vector generation task of Chen et al. (2025, Theorems 4.2, 4.5, and 5.8), _X_ is a real _n_ _×_ _d_ matrix of full
column rank with _n_ _>_ _d_, and _y_ = _Xθ_ _[⋆]_ for a hidden unit
vector _θ_ _[⋆]_ . Given a nonzero scalar _α_, the model must produce a vector _vR_ whose inner product with _θ_ _[⋆]_ approximates
_α_ .


Starting from _w_ 0 = 0, the linear-attention construction returns _vR_ = _αwR_ after _R_ updates of Equation (12) with
_A_ = _nI/λ_ max( _X_ _[⊤]_ _X_ ). Write _κ_ = _λ_ max _/λ_ min for the
condition number of _X_ _[⊤]_ _X_ . Along an eigenvector with
eigenvalue _λj_, one update multiplies the coefficient error
by 1 _−_ _λj/λ_ max. Each of these factors lies between zero
and 1 _−_ 1 _/κ_ . Since _θ_ _[⋆]_ has unit norm, the resulting prediction error satisfies



|



_⟨vR, θ_ _[⋆]_ _⟩−_ _α_



_≤|α| ∥wR −_ _θ_ _[⋆]_ _∥_ 2 _≤|α| e_ _[−][R/κ]_ _._ (13)



|



18

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



Measuring the decay rate along each eigenvector could
test whether a trained model applies this particular update. Varying access to the data gives less specific evidence.
Yang et al. (2024, Fig. 3) train models with and without repeated access to the prompt. Beyond the training depth,
prediction error grows rapidly in the model trained without
this access. Many algorithms could benefit from rereading
the prompt. Conversely, a model that retained _X_ _[⊤]_ _X_ and
_X_ _[⊤]_ _y_ could implement Equation (12) without rereading _X_ .


**4.3. Evidence from tasks with known dependencies**


The regression example relates prediction error to a specified update rule. On tasks with known dependencies we
can also compare models at different depths without assuming that they have learned the same rule. Saunshi et al.
(2025) compare a repeated two-layer block with two separately trained controls. The shallow control executes the
block once. The deep control executes the same number
of layers as the recurrent model, with separate weights for
each layer. Across four experiments, the recurrent model
gains 19.6–60.7 percentage points over the shallow control
and scores within half a point of the deep control (Table 4).


On addition, the models train on sums of 2, 4, 8, 16, and
32 three-digit operands. The 24-operand test therefore measures interpolation between two training sizes. Testing extrapolation would require more than 32 operands.


In the induction task, each hop retrieves the symbol following the most recent earlier occurrence of the current symbol. The generator supplies a valid chain in a length-256 sequence over four symbols. The recurrent model solves the
32-hop problems at 99.8% accuracy with just three passes
through a two-layer block. Counting hops in the reference
solution would greatly overestimate the number of passes
the model needs. In the final row, symbolic i-GSM, the
model computes arithmetic expressions modulo seven on
dependency graphs of depth four.


The synthetic tasks supply all the facts needed for a solution. In language modeling the advantage of sharing can
change when the model must recall facts from its weights.
After 250 billion tokens from the Pile, a twelve-layer block
applied twice scores 51.2 on the reasoning primitives of
Saunshi et al. (2025, Table 2, ICLR version), compared
with 47.5 for 24 independent layers. On closed-book question answering, the ordering reverses. The shared model
scores 9.3 and the untied model 11.2.


**4.4. Depth generalization and operand selection**


If a model can follow 32 links in three passes, can it also
follow chains longer than those seen in training? Testing



this ability requires distinguishing the length of a dependency chain from the length of the input. Reshaping a balanced expression tree into a chain can increase the number
of dependent steps without adding an operation. Inserting
distractors can make the operands harder to find without
adding a step. Table 5 summarizes experiments that separate these demands and test whether a model retains earlier
results.


**Generalization** **at** **prescribed** **depths.** To separate executing a rule from choosing a depth, Fan et al. (2025) specify the number of steps for each training example in copying, parity, and addition but withhold the intermediate results. The main evaluations also supply the step count.
They test whether the model can solve a longer problem
given a suitable budget. Choosing the most confident prediction across passes removes the need to specify the exit
in advance, but the model must still run to the end to find
it.


**Serialization** **and** **positional** **information.** Even when
the sequence of operations is known, the model must identify their arguments. In the state-tracking task of Jung et al.
(2026), a series of swaps changes the assignment of values
to five slots. The model must recover all five final values.
A single token can specify a swap, or several tokens can describe the same operation and its participants. These encodings present different parsing problems to a model learning
the same transition rule.


Position encodings make a large difference even when each
swap takes a single token. A recurrent layer of width 128
trained to make one pass per swap solves every example
with 2–10 swaps, with or without sinusoidal position encodings. On 11–19 swaps, mean exact match over three
seeds falls to 18.0% with absolute sinusoidal encodings but
remains at 90.6% without them. On 20–40 swaps, even the
latter model gets all five slots right in just 4.6% of examples, although it recovers 36.1% of individual slots (Jung
et al., 2026, Table 1).


Extra passes recover some of the lost accuracy over a limited range of problem sizes. Consider a two-layer block of
width 256 trained with one pass per swap and no explicit
position encoding. On _N_ = 20–40 swaps, increasing the
budget from _N_ to _⌈_ 1 _._ 25 _N_ _⌉_ passes raises exact match from
20.0% to 29.4%. Tripling the original budget yields 24.4%.
On 40–80 swaps, none of the five budgets tested in this run
gives more than 0.2% exact match (Jung et al., 2026, Table D.1).


**Structural dependencies.** In a sequential scan, each operation combines the running result with the next input. A
short attention window can suffice if the two are close together.



19

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**


_Table 4._ Accuracy at matched block size or matched execution depth (Saunshi et al., 2025, Table 1 and App. B.1, ICLR version). The

three models are trained separately. The shallow model has two layers, the repeated model applies two layers _D/_ 2 times, and the deep
model has _D_ distinct layers. For addition, the authors select the best of three seeds per model by mean accuracy. Differences are in
percentage points (pp).


**Accuracy (%)** **Difference (pp)**


**Task** **Depth** _D_ Shallow Repeated Deep Repeated _−_ shallow Repeated _−_ deep


Addition, 24 operands 12 49.3 99.7 100.0 +50 _._ 4 _−_ 0 _._ 3
Addition, 32 operands 12 38.8 99.5 100.0 +60 _._ 7 _−_ 0 _._ 5
Induction, 32 hops 6 59.4 99.8 99.6 +40 _._ 4 +0 _._ 2
Symbolic i-GSM 8 54.0 73.6 73.2 +19 _._ 6 +0 _._ 4


_Table 5._ How experiments distinguish applying a rule, finding the values it acts on, and preserving a result for later use.


**Property** **What changes in the experiment** **What the comparison reveals**



Errors can accumulate even when the model
executes individual operations accurately.


How an operation is written can change how hard
it is to locate its arguments.


A model can benefit from knowing where to look
even when its weights and iteration limit stay
fixed.


A correct answer can become incorrect as the
state evolves.


A state may still need to evolve to support
predictions at other positions.



**Rule reuse**
(Fan et al., 2025)


**Input encoding**
(Jung et al., 2026)


**Operand selection**
(Guilhot et al., 2026)


**Prediction retention**
(Zhou et al., 2026b)


**State freezing**
(Zhou et al., 2026b)



Increase the number of operations while keeping
the input format and the rule for assigning steps
fixed.


Express each operation with a single symbol or a
longer template. Keep the number of updates per
operation fixed.


Allow attention to read the correct operand
positions or the same number chosen by attention
score.


Read the answer at the trained exit and again after
further passes on the same input.


Save a copy of the answer or freeze the hidden
state that produced it.



In a tree, the positions of earlier results depend on the structure of the expression. Consider ( _a_ + _b_ )( _c_ + _d_ ) in postfix
notation, where each operator follows its operands. The
model sees _a b_ + _c d_ + _×_ . If the model stores each sum at
its plus sign, multiplication requires reading both positions.
Extending the sum on the right moves _a_ + _b_ farther from
the multiplication sign, but the last addition still immediately precedes multiplication.


Guilhot et al. (2026, Fig. 4) test this distinction on tasks
that compose permutations. They restrict attention to the
positions a reference algorithm would read, without supplying the values it would compute. On scans of depth 32,
accuracy rises from 21% to 95% with the reference mask.
Selecting the same number of positions by attention score
leaves accuracy at 21%, whereas a window over recent tokens also achieves 95%. The nearby operands make the
local window sufficient in this setting.


On complete trees of depth five, supplying the correct positions raises accuracy from 10% to 63%. At depth eight,
accuracy stays close to 12% with or without the mask. By
that depth, telling the model where to look is no longer
enough.



These comparisons hold the weights and iteration limit
fixed but allow early stopping. In a separate experiment
with early stopping disabled, the unmodified model reaches
55% accuracy at 16 iterations on scans with distractors
and falls to 41% at 128 (Guilhot et al., 2026, Fig. 5 and
App. D.1). The decline in accuracy leaves open whether
the model repeatedly selects the wrong operands or loses a
result it computed correctly.


**4.5. Decoding and intervening on intermediate states**


**Evidence** **from** **readouts.** A written solution suggests
which intermediate values to look for in a model’s state.
If a value cannot be read out, the model may have lost it,
encoded it in a form the readout cannot interpret, or solved
the problem without ever computing it.


In Huginn, numerical tokens are easier to recover from
some layers than from others. The results also depend on
whether the output head reads the state directly or after the
coda (Lu et al., 2025). The authors find little evidence for
a sequence of readable numbers matching the steps of a
written calculation. Even a probe that recovers every expected value would leave open whether a later pass uses
it. Intervening on the state lets us ask whether changing



20

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



an intermediate value changes the answer in the predicted
way.


**Permutation** **traversal.** In a permutation walk, each
node has a unique successor. Given the starting node, we
know which node the walk should visit at each hop. On
eight-hop walks, Sesodia et al. (2026, Fig. 5) fit linear
probes to predict these nodes. They measure selectivity by
subtracting the held-out accuracy of a probe trained on shuffled labels from that of one trained on true labels. The authors compare two architectures with 32 layer evaluations
each. Of five runs per architecture, three with a four-layer
block and two with an eight-layer block meet the 95% answer accuracy threshold for inclusion.


The timing of these predictions varies within a walk. With
four layers repeated eight times, selectivity for the first successor typically reaches 0.5 after about two passes. Two
later successors can cross that threshold in a single pass.
With eight layers repeated four times, several nodes become readable in the same pass. In neither architecture
does one pass consistently correspond to one hop.


To test what information passes between steps, the authors
transfer states between two _six-hop_ walks in the four-layer
model. They first pair walks that use the same permutation
but start at different nodes. Given the correct preceding
answers, they replace states at the readout position and the
first answer digit of one walk with those from the other. In
three of five runs, late transfers elicit the donor’s answer
on all 2,000 queries, five per prompt pair. A fourth run
reaches at least 99.8% at late passes. In the fifth, rates vary
from 46% to 70% across intervention depths (Sesodia et al.,
2026, Fig. 6 and App. C).


With a shared permutation, transferring an intermediate
node can give the same result as copying the donor’s answer. To distinguish the two explanations, the authors repeat the experiment with different permutations. If the
model advances one hop per pass, a transfer after pass five
should leave one edge to follow in the recipient’s permutation. The evaluation keeps cases where following that edge
gives an answer different from both original answers. In
one run the transfer produced the answer predicted by the
one-hop hypothesis in 19% of the retained cases, above the
1 _/_ 16 chance level. In the other runs the rate was at most
6% (Sesodia et al., 2026, Fig. A6 and App. C). A model
that combines several hops per pass could use intermediate
nodes and still fail this timing-specific test.


**Transfer** **of** **attention** **queries.** A two-hop retrieval task
makes it possible to separate three kinds of information that
might guide the second lookup. In the synthetic scenes of
Mu & Wang (2026), a person is associated with a box and
the box has a color. A model asked for the color might



carry the identity of the box, the location of the line that
describes it, or the color itself. On the original prompt all
three lead to the same answer.


The authors transfer attention queries at the final prompt
position from the third pass on one scene (the donor) to the
first pass on another (the recipient). Suppose, for illustration, that a person holds a yellow box A in the donor scene
and a blue box B in the recipient scene. In the recipient
scene, A is red, and the line that described A in the donor
scene now describes a green box. If the transferred query
identifies A, the model should answer red. If it points to
the same line, the answer should be green. Copying the
donor’s answer would give yellow, while solving the recipient’s task would give blue.


Across 600 pairs, the share of responses consistent with
following the box identity rises from 10.3% to 48.0% after the transfer in Ouro-2.6B. The chosen color matches
the donor’s line position in 34.8% of cases, the donor’s answer in 8.2%, and the recipient’s answer in 9.0% (Mu &
Wang, 2026, Table 3). Following the box identity is also the
most frequent outcome for Ouro-1.4B (45.0%). It accounts
for fewer than half of the responses in either model, and
the line position also predicts more responses than chance
(25%) in Ouro-2.6B. The same transfer test can be adapted
to natural questions (Section 5.2).


**4.6. Convergence, correctness, and stopping**


**Convergence across layers.** If later passes can use an intermediate result, what happens when the model stops updating it? An answer can stabilize long before the state
that produced it. For a deterministic block with fixed context and no varying step signal, the state is fixed once
_H_ _[⋆]_ = _Fθ_ ( _H_ _[⋆]_ _, C_ ). Every subsequent pass then gives the
same answer under a fixed readout. Each layer repeats its
own output from pass to pass, although different layers can
produce different outputs.


To look for such behavior, Blayney et al. (2026) compare
each layer’s state with its own state at pass 128. The distance is zero at pass 128 by construction. What matters is
whether it becomes small well before that point and stays
small. Three of four models approach stable layer-specific
states over the observed range. Ouro continues to drift.


Equilibrium models explicitly solve a fixed-point equation
and differentiate the solution implicitly (Bai et al., 2019).
A model trained for a finite number of passes may reach its
best prediction at a transient state. A root finder is a viable
substitute only if the prediction is still accurate at the fixed
point it reaches.


**Dependence** **on** **the** **input.** Suppose the prompt affects
only the initial state and every prompt induces the same



21

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



contraction on a complete metric space. The map has a
unique fixed point. A readout of that point would give the
same answer to every prompt, even if the trajectories differ
at every finite depth.


Conditioning the transition on _C_ allows the fixed point to
vary across inputs. A map with several attracting fixed
points can also preserve information about its initialization.
Different prompts may place the initial state in different
basins of attraction. Labovich (2026) studies how access to
the input and the choice of normalization affect local attraction and sensitivity to the prompt. For an early exit, it also
matters whether the information needed for a prediction remains available at later passes.


**Prediction** **retention** **and** **state** **freezing.** To test how
long correct predictions persist, Zhou et al. (2026b) train
models to simulate a Mealy machine. At each input position, the model predicts the machine’s output symbol and
next state, both supplied by a simulator for evaluation. An
answer that is correct at the prescribed exit can become
wrong several passes later. Sampling a position uniformly
from the sequence and supervising it at the final pass can
improve retention. It exposes the model to more prefixes
than training on the last position alone.


Saving a prediction and freezing the state that produced it
have different consequences. On sequences of length 32,
the authors record the answer at position _k_ after pass _k_ .
When all states continue to evolve, all twelve models in
Zhou et al. (2026b, Fig. 4b) predict the correct pairs at all
32 positions. Freezing each position’s hidden state as soon
as its answer is recorded leaves at most 2% of sequences
entirely correct.


The earliest affected prediction is at position three. On pass
three it reads the pass-two states of positions one through
three. Under freezing, position one has missed its second
update, while the other two states are unchanged. For models trained solely on the final position, accuracy at position
three falls to 68% (Zhou et al., 2026b, Fig. 4c).


A separate experiment delays freezing at position _k_ to pass
_k_ + _d_ and scores the last position at pass 32 + _d_ . Models
trained by sampling prefixes reach 99.8% accuracy at _d_ =
2. Models trained with an additional loss at a random exit
and gradients through all preceding passes reach that level
at _d_ = 4 (Zhou et al., 2026b, Fig. 4d and App. D.3).


Allowing a state to evolve briefly after its own answer is
available helps later positions. An early exit in a language
model raises the same issue when it limits which representations future tokens can retrieve from the cache (Section 8.4).



**Corrections** **and** **new** **errors.** The oracle in Think-atHard allocates extra computation to initially incorrect token
predictions (Fu et al., 2026). A policy without access to the
target risks revising answers that were already correct. Following Luo & Yu (2026, Eq. 21), let _Cr_ denote a correct
prediction at pass _r_ and let _Ar_ = Pr( _Cr_ ). For predictions
scored on the same items and targets,


_As −_ _Ar_ = Pr( _¬Cr, Cs_ ) _−_ Pr( _Cr, ¬Cs_ ) _,_ (14)


where the first term is the fraction of items corrected and
the second is the fraction with new errors. On 128 ARCChallenge questions scored by option label, Huginn-3.5B
answered 27 correctly at pass 24 and 27 at pass 32 (Luo
& Yu, 2026, Table 7). The equal totals conceal eleven
changes. Three corrected an error, three introduced one,
and five switched between incorrect options. A policy that
continued on all three corrections and preserved all three
answers at risk could reach 30 _/_ 128 across these exits.


The two terms in Equation (14) also explain why extra
passes help one model and hurt another. Between passes
one and six, Ouro-1.4B and its Thinking variant both correct 7.0% of next-token predictions, but they introduce errors at 2.4% and 9.1% of positions, respectively (Olszowiec
et al., 2026, Table 6). Each rate uses all scored positions
within a prompt set and then averages over five sets. The
resulting changes of +4 _._ 6 and _−_ 2 _._ 1 percentage points describe predictions given the true prefix. In free generation,
an early change can also alter the inputs to every subsequent prediction.


**5. Language, Reasoning, and Agents**


To isolate the effect of depth on a single prediction, we can
give a language model a fixed context and ask it to score
several answers. Once it generates its own text, changing
one prediction changes the context for all subsequent predictions. In an agent, changing a tool call can even alter the
evidence available to the model.


We follow these effects from individual predictions to complete solutions and interactions with an environment. Table 6 distinguishes experiments that vary inference depth
from those that change how the model learns or represents
a solution.


**5.1. Language modeling and the use of context**


An extra pass can raise the probability of a correct answer
without changing which option ranks first. Accuracy increases only when the model promotes the correct option
to first place more often than it displaces it.


On ARC-Challenge, the number of passes determines
whether Huginn outperforms a conventional Transformer.
Each model receives 180 billion tokens of training data.



22

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**


_Table 6._ What comparisons of recurrent language models reveal about the use of depth.


**Model** **Experimental comparison** **Question addressed**



How do examples in the prompt affect the depth at
which accuracy levels off?


Can a later query correct an error or redirect
retrieval to a particular entity?


How do training and the representation of a
solution affect accuracy and latency?


Which combination of training and test depths
solves the most tasks?


How does sharing affect success at fixed depth per
token when response lengths can vary?



**Huginn**
(Geiping et al., 2025)


**Ouro**
(Mu & Wang, 2026)


**LOTUS**
(Fan et al., 2026)


**LoopCoder-v2**
(Yang et al., 2026a)


**MiMiMo**
(Zeng et al., 2026b)



Vary depth and the number of examples in the
ARC-Challenge prompt.


Replace early attention queries with later ones
from the same or a different two-hop question.


Train on GSM8K derivations represented in
parallel latent positions or in words.


Train and evaluate a separate model at each depth
on software tasks.


On DeepSWE, share experts across passes or use
separate experts at the same execution depth.



Huginn scores 23.72% with one pass and 29.18% with 32,
compared with 26.96% for the conventional model (Geiping et al., 2025, Table 4). Only the comparison within Huginn isolates inference depth. The models also differ in architecture and may differ in training cost per token.


The point at which further passes cease to help varies with
the prompt. In a separate analysis of unnormalized accuracy on ARC-Challenge, Huginn’s performance levels off
after roughly 8–12 passes without any examples, after 20
with one example, and after 32 with 25–50 examples (Geiping et al., 2025, Fig. 9). A longer prompt gives the model
more examples to draw on and more text to search. Either
change could increase the value of another pass.


**Retrieval and recommendation.** In retrieval, an encoder
can revisit the same query or process a longer one that
includes a written reasoning trace. Loop2Vec tests how
much the trace adds in each case. On Bright, the authors measure ranking quality for the first ten results using nDCG@10. Adding a trace raises this score by 0.0485
for a contrastively trained single-pass Ouro-1.4B encoder
and by 0.0140 for its separately trained multipass counterpart. With trace distillation, the corresponding changes are
+0 _._ 0220 and _−_ 0 _._ 0088 (Sturm et al., 2026, Tables 2 and 5).

In both settings, the 95% bootstrap interval includes zero
for the multipass gain but excludes it for the difference in
gains.


As Sturm et al. (2026) point out, the trace may contribute
less because the recurrent encoder can already infer its content, or because the encoder makes poor use of additional
text. One test would put an essential fact only in the added
text. If the encoder uses that fact, changing it should change
which document ranks first.


A recommendation model can generate its own query to
search a user’s history. LoopGR predicts a likely next
item and uses that prediction to revise its representation



of past interactions (Zhang et al., 2026, Sec. 4). An encoder trained for fewer cycles can learn these revisions
from a teacher that runs for longer. On Sports and Outdoors, a four-cycle student distilled from a 16-cycle teacher
achieves Recall@10 of 0.0479 against the teacher’s 0.0456
(Zhang et al., 2026, Table 6). At batch size one the student
takes 49.82 ms and the teacher 211.08 ms. A four-cycle
evaluation of the teacher would help separate the effect of
distillation from that of running fewer cycles.


**5.2. Composing facts and executing algorithms**


In LoopGR, a tentative prediction guides a second look at
the same history. In multi-hop retrieval, the result of one
search determines which fact to look for next. A model
may know both _a →_ _b_ and _b →_ _c_ yet fail to retrieve _c_ when
asked about _a_ . On the synthetic CAPO task, recurrent and
conventional models of comparable size store similar numbers of individual facts (Zhu et al., 2025, Sec. 6). The recurrent models have a clearer advantage on MANO, where
a small set of arithmetic operations generates many chains
of dependent computations.


**Learning to use an intermediate result.** To test whether
a model can combine familiar facts in new ways, Zhang &
Chen (2026) withhold selected intermediate entities from
two-hop training examples but retain the individual facts.
Their Baton models use the distribution from the first
lookup to form a weighted average of token embeddings
for the second. Even when the distribution concentrates on
the correct entity, the next step can fail to use its embedding
to retrieve the answer.


How well Baton-Q0 uses the intermediate entity varies with
its training objective. With absolute positions and a loss
on the answer alone, both peak and final accuracy on heldout compositions average 99% across six seeds. With nexttoken training, the averages are 78% at the peak and 49%
at the end (Zhang & Chen, 2026, Table 2). The authors



23

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



measure the peak using a 250-epoch moving average and
the final score over the last 500 epochs. Even supplying the
correct intermediate embedding fails to prevent the decline
(Zhang & Chen, 2026, Sec. 5.3).


**When the question names the intermediate entity.** The
distinction between finding an entity and using it also matters for natural language questions. In a two-hop question, the first lookup identifies an intermediate entity, often
called the _bridge_, and the second retrieves a fact about it. If
extra passes help mainly with the first lookup, naming the
bridge in the question should remove much of the gain.


We test this prediction using the initial Ouro-2.6B results
released by Mu & Wang (2026, Sec. 7) for 2WikiMultiHopQA and MuSiQue. Each original question comes with
a reformulation intended to supply the bridge. The two versions have the same two passages in the same order and the
same four candidate answers. We rank the candidates by
mean log probability per answer token and score the top
choice against the released key.


Three passes improve accuracy over one on both versions
of the questions (Table 7). Of the 87 original 2WikiMultiHopQA questions on which the model corrects a first-pass
error, 64 also show a correction after reformulation. On
MuSiQue the corresponding count is 27 of 47.


On MuSiQue the gain from depth is 3.25 percentage points
larger on the original questions. Part of this difference reflects how many errors the model can correct. At the first
pass the model misses 59 originals and 40 reformulations.
For the 39 pairs it misses in both forms, the third pass recovers 28 originals and 29 reformulations. In 20 pairs the
model misses only the original, and it corrects 19 of these
errors. In just one pair it misses only the reformulation.


A reformulation can change more than the need for a first
lookup. One MuSiQue item asks about term limits in the
original and the length of a term in the reformulation, yet
both versions share an answer key. We therefore examined
191 pairs in 2WikiMultiHopQA where a passage title replaces a single span and all surrounding text is identical. At
pass one the model answers 166 questions correctly in each
version. At pass three it answers 182 originals and 181 reformulations correctly. Even in this narrower comparison,
much of the gain from depth persists when the question
names the bridge.


**What** **does** **a** **later** **query** **encode?** To identify what the
model carries from one lookup to the next, we can use the
query transfers introduced in Section 4. Mu & Wang (2026)
test whether attention queries from pass three can correct
errors when inserted into pass one. If those queries encode
the bridge, transferring them to a different question should



also direct retrieval toward the donor question’s intermediate entity.


For the first test, the authors select questions answered incorrectly at pass one and correctly at pass three. At the
final prompt position in every layer, they replace first-pass
queries with third-pass queries from the same question or
from a randomly reassigned question. Among the initial
1,105 questions, 134 errors qualify for Ouro-2.6B and 176
for Ouro-1.4B. Using the same question instead of a reassigned one raises the correction rate by 14.2 percentage
points for the larger model and 1.1 points for the smaller
one (Mu & Wang, 2026, Table 6).


On 646 additional 2WikiMultiHopQA questions, 110 errors qualify for the larger model. Queries from the same
question correct 31.8% of them, compared with 23.6% for
reassigned queries. The difference is 8.2 percentage points
(Bonferroni-adjusted 95% interval [1 _._ 8 _,_ 15 _._ 5]).


For the second test, the authors pair questions that Ouro2.6B answers correctly at pass three. They add the donor’s
second passage to the recipient’s prompt and replace the answer in that passage. Following the donor’s bridge, copying
its original answer, and answering the recipient’s question
now lead to distinct candidates.


Across 711 pairs, the model selects the replacement answer
25.7% of the time with the edited passage alone, 26.2%
with queries from an unrelated question, and 27.7% with
the donor’s queries (Mu & Wang, 2026, Sec. 7). The
donor’s advantage over unrelated queries is 1.5 percentage
points, with a Bonferroni-adjusted 95% interval from _−_ 0 _._ 1
to 3 _._ 2 points. A late query can help correct an earlier error
on the same question, but the evidence that it identifies the
bridge is weaker.


**From** **relations** **to** **computational** **steps.** One difficulty
in interpreting the two-hop results is that the model can attend to both facts on its first pass. A graph task can impose
a strict order on the lookups. In the experiments of Chen
(2026), an attention mask allows evidence to move at most
one edge per pass. On a ten-edge path, the answer position
cannot receive evidence from the far end in the first few
passes. Supervising the answer at these early steps can interfere with learning to propagate that evidence. At width
256, mean accuracy over five runs on unseen ten-hop paths
is 84% with final supervision, 51% with supervision at every step, and 50% with intermediate losses weighted by 0.1
(Chen, 2026, Table 4).


In text, a model can attend to several links of a chain at
once, but it must infer which ones belong together. The
number of steps in a written solution can therefore differ
substantially from the depth of the computation that produced it.



24

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**


_Table 7._ Ouro-2.6B accuracy (%) at one and three passes on paired questions (Mu & Wang, 2026, Sec. 7). Each reformulation aims to

name the intermediate entity. Gains are in percentage points. We subtract the gain on reformulations from the gain on originals before
rounding. Pointwise 95% percentile intervals use 10,000 paired bootstrap samples. Some pairs share passages or wording.


**Original question** **Reformulation** **Difference in gains**


**Dataset** **Pairs** Pass 1 Pass 3 Gain Pass 1 Pass 3 Gain Estimate 95% CI


2WikiMultiHopQA 644 79.81 92.55 12.73 81.52 95.03 13.51 _−_ 0 _._ 78 [ _−_ 2 _._ 95 _,_ 1 _._ 40]
MuSiQue 461 87.20 96.96 9.76 91.32 97.83 6.51 +3 _._ 25 [1 _._ 30 _,_ 5 _._ 42]



**(c) Above baseline**



80


60


40


20


0



**(a) Base, MMLU**

|Col1|Passes 5–8|
|---|---|
|||
|||
|||
|||



1 2 3 4 5 6 7 8
Passes _R_



80


60


40


20


0



**(b) Thinking, OlympiadBench**

|Col1|Passes 5–8|
|---|---|
|||
|||
|||
|||



1 2 3 4 5 6 7 8
Passes _R_



8


6


4


2


0



![](../images/source-p25-1.png)









5



6 7 8

Passes _R_



6



7



_Figure 6._ **Varying inference depth in Ouro.** (a) Five-shot MMLU scores of the base models. (b) OlympiadBench scores of the Thinking

models. The dotted line marks the four passes used from Stage 1b of pretraining. (c) We count checkpoint–benchmark pairs that exceed
their own four-pass scores across six tasks per base model and four per Thinking model (Zhu et al., 2025, Tables 10–13). Counts use
reported scores without a significance test.



**5.3. Mathematics and explicit intermediate steps**


A mathematical derivation records partial results that a
model might otherwise carry in its hidden state. Does giving the model more depth help when it can already write
out these steps? We first examine how accuracy varies with
depth at a fixed output format, then ask how much of the
derivation the model can perform internally.


Ouro illustrates why a depth comparison must specify
which layers a pass includes. In Stage 1a of pretraining,
both model sizes ran a 24-layer block eight times for three
trillion tokens. Following training instability, the authors
reduced the number of passes to four. The 1.4B model retained the 24 layers, while the 2.6B model used two copies
to form a 48-layer block (Zhu et al., 2025, Table 1 and
Sec. 4.3.1). For the larger model, returning to eight passes
at inference doubles the number of layer evaluations relative to Stage 1a, from 192 to 384.


Figure 6 shows how much the response to depth varies
across tasks. Both base models attain their highest fiveshot MMLU scores at four passes. On OlympiadBench,
the 1.4B Thinking model peaks at five passes and the 2.6B
Thinking model at four. Even the two math benchmarks
evaluated with the same 2.6B Thinking checkpoint favor



different depths. The fourth pass takes OlympiadBench
accuracy from 75.56% to 76.44% but lowers accuracy on
the 2024 American Invitational Mathematics Examination
(AIME) from 70.33% to 64.70% (Zhu et al., 2025, Tables 10–13).


Among the 20 checkpoint–benchmark pairs, six exceed
their own four-pass scores at five passes, two at six, two at
seven, and none at eight. The count treats a 0.01-point increase on HellaSwag like any larger gain, and several comparisons share a checkpoint.


A small change in the mean can also conceal large shifts in
opposite directions across tasks. For the 517M-parameter
BaseLoop model trained with five passes through four
layers, doubling inference depth changes the mean score
across eleven benchmarks only from 37.87 to 37.11. Under
the authors’ grouping, the mean drops from 62.80 to 52.11
on three knowledge benchmarks but rises from 28.52 to
31.49 on eight reasoning benchmarks (Zhuang et al., 2026,
Tables 8 and 11).


**Replacing** **a** **written** **derivation.** So far, the model has
had the option of writing out its intermediate steps. Could
it use additional passes to perform some of those steps internally? A written partial sum can be checked directly.



25

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



Recovering it from a hidden state is harder, as the readout
experiments in Huginn illustrate (Lu et al., 2025). One way
to preserve the information while shortening the output is
to use the written steps as targets for the model’s internal
states.


LOTUS assigns tokens from worked solutions to latent positions that the model refines in parallel (Fan et al., 2026).
On GSM8K with Llama-3.2-3B-Instruct, it achieves 70.0%
accuracy against 71.5% for explicit reasoning when the
written solutions consist of short mathematical expressions.
With greedy decoding at batch size one on an H100 NVL,
the intermediate computation takes 133.0 ms on average
for LOTUS and 338.8 ms for written reasoning (Fan et al.,
2026, Tables 1–2). Including the prompt and answer brings
the times to 181.2 and 384.2 ms. The speedup falls from
2 _._ 55 _×_ for reasoning to 2 _._ 12 _×_ overall.


**5.4. Allocating computation between depth and length**


Replacing written steps with latent computation changes
both the number of positions and the work done at each
one. A simple way to compare the costs is to count token–
layer evaluations. For a response of length _T_, let _Rt_ count
the passes at the position used to predict token _t_ . The first
such position is the last token of the prompt. Summing
Equation (3) over these _T_ positions gives


∑ _T_



_W_ out = _T_ ( _P_ + _Q_ ) + _B_



_Rt._ (15)



describe the effect of allowing longer solutions under each
policy. They tell us little about where in a solution an extra
pass would help most.


TaH2 trains the model jointly with a controller that predicts
the benefit of an extra pass. With a limit of two passes, it
gains an estimated 2.74 points per doubling over the same
range of output caps. In an extended comparison allowing
up to 32K tokens, TaH2 reaches 15.4% accuracy against
12.0% for the baseline at 191.7 trillion decoding operations
per response (You et al., 2026, Fig. 4b). Generating the
controller’s training targets requires additional computation
outside this inference budget.


**Time** **to** **the** **first** **answer** **token.** Parallel execution can
reduce latency even as arithmetic work increases. Like LOTUS, LLoCoT refines several latent positions at once. This
shortens the sequence of dependent operations before the
first answer token at the expense of memory (Le et al., 2026,
pp. 9 and 36).


On 128 coding prompts, Grau García et al. (2026, Table 4)
find that a model trained to write out its reasoning takes
3.17 seconds on average to produce the first answer token.
LLoCoT takes 0.09 seconds. Total latency falls from 15.16
to 11.47 seconds, so the shorter initial delay accounts for
3.08 of the 3.69 seconds saved, about 83%. The remaining
generation times are similar for written reasoning (11.99
seconds), sequential latent reasoning with NF-CoT (11.72),
and LLoCoT (11.38), although answer lengths vary.


The authors time each prompt three times on a single 80 GB
H100 with one active request, excluding tokenization, sampling, and network overhead. Relative to written reasoning, LLoCoT raises peak memory allocation from 3.3 to
6.3 GiB and estimated arithmetic work from 1.7 to 2.8 trillion floating-point operations. LLoCoT can run much of
this work in parallel, taking two forward calls for reasoning against 81.5 on average for written reasoning.


**Monitoring** **explanations.** As more computation moves
into hidden states, a written explanation may reveal less
about how a model reached its answer. Wang et al. (2026a)
test whether a monitor can tell from the explanation that
a suggestion in the prompt helped the model answer correctly.


For two Ouro Thinking models, the authors select questions
on which the suggestion helps at four, six, and eight passes.
They then ask the models to conceal it. On logic, science,
and engineering questions, detection rates fall as depth increases. Results vary across the other five tasks (Wang
et al., 2026a, Figs. 2–3). Compared with nonrecurrent models matched on size or depth, the looped Nanbeige4.2-3B
shows no consistent drop in detection rates (Wang et al.,
2026a, Table 3).



_t_ =1


The sum excludes all prompt positions except the last. If
_P_ = _Q_ = 0 and every position uses _R_ passes, doubling
either _R_ or _T_ doubles _W_ out. A longer sequence also creates
more space for intermediate results and more keys to attend
to. When _P_ + _Q_ _>_ 0, each new token incurs the cost
of the unshared layers as well. Even at the same _W_ out,
two schedules can require different numbers of arithmetic
operations.


**Accuracy** **at** **matched** **decoding** **cost.** You et al. (2026,
Sec. 3.2) compare four models derived from Qwen3-1.7BBase using the same post-training data. Alongside a conventional baseline, they test variants based on fixed-depth
Ouro, adaptive Ouro, and Huginn. For each output limit
from 4K to 16K tokens in steps of 2K, the authors sample
32 responses per problem on AIME 2024–2026. They fit
mean accuracy as a function of the logarithm of decoding
operations per response.


For the baseline, fitted accuracy rises by 1.79 percentage
points per doubling of decoding computation. The gains
are 2.12 points for fixed-depth Ouro, 2.27 for adaptive
Ouro, and 2.26 for the Huginn variant. The baseline remains more accurate throughout the range of overlapping
costs despite its smaller gain per doubling. The fitted slopes



26

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**


_Table 8._ Function calling after supervised fine-tuning (Popescu et al., 2026b, Tables 1 and 3a). Each backbone has a nonrecurrent control

and an eight-pass adaptation. Scores average three training seeds per model. BFCL compares the standardized abstract syntax tree of
each call with a reference tree. API-Bank scores correctness and parseability separately.


**OLMo-2-1B (%)** **Llama-3.2-1B (%)**


**Benchmark** **Measure** Control Eight passes Control Eight passes


BFCL v3 Simple calls 58.1 56.1 31.2 42.1
Parallel calls 16.1 25.4 11.8 28.4


API-Bank Correct calls 36.2 33.7 15.8 18.2
Parseable calls 98.9 91.1 55.0 44.2



**5.5. Code generation and software engineering**


For generated code, execution provides an independent test
of correctness even when the model omits its reasoning. An
otherwise accurate completion can fail every test because
of one incorrect argument. LoopCoder adapts a dense
model through recurrent pretraining and instruction tuning
for cross-file completion, synthesis, execution reasoning,
and repository-level tasks (Yang et al., 2026c).


LoopCoder-v2 changes how passes exchange information
so that adjacent passes can process different positions concurrently (Wu et al., 2025; Yang et al., 2026a). At position
_i_, a later pass receives the embedding at _i_ and the preceding pass’s state at _i −_ 1. Global attention continues to use
first-pass keys and values (Yang et al., 2026a, Eqs. 1–2).


In the 7B series, the authors train a separate model at each
of four depths. From one to four passes, SWE-bench Verified scores are 43.0%, 64.4%, 27.6%, and 22.4% (Yang
et al., 2026a, Table 2). The two-pass model scores highest among these separately trained models. Varying the test
depth of a single checkpoint, as in Figure 6, would isolate
the effect of extra passes at inference.


The two-pass models themselves differ in training and output format. On LiveCodeBench, a variant fine-tuned to
generate written reasoning scores 62.3% compared with
35.4% for the instruction-tuned model (Yang et al., 2026a,
Table 4). Both fine-tuning and the use of additional reasoning tokens may contribute to the difference.


When several programs can be tested, a different use of
depth is to vary it across attempts. Hao et al. (2026, Table 2A) sample four programs from one Huginn checkpoint,
either at depth 16 throughout or at depths 8, 12, 20, and 24.
On MBPP, the share of problems with at least one correct
program rises from 31.72% to 36.23%. A system still has
to identify the correct program to realize this gain. The assigned depths sum to 64 in both cases, but the lengths of the
programs also affect the total number of layer evaluations.



**5.6. Tool calls and interaction with an environment**


Running a program gives a model a way to check its answer.
An agent can also use the output of one tool to decide what
to do next. If a later call simply takes that output as an
argument, the agent can specify both calls in advance. If the
value determines which function to call, the agent may need
to wait for a reply. Scoring a complete plan tests how well
the agent expresses dependencies but can leave its ability
to react to new evidence untested.


Popescu et al. (2026b) adapt two backbones for function
calling with matched fine-tuning data and optimization
schedules. On the Berkeley Function Calling Leaderboard
(BFCL), a _Simple_ item calls one supplied function once,
while a _Parallel_ item calls it several times with independent
arguments. Both recurrent adaptations improve on Parallel
items (Table 8). On API-Bank, the fraction of parseable
calls falls for both models, yet functional correctness rises
for Llama and falls for OLMo.


NESTful tests whether a plan links earlier outputs to
later inputs. On the full evaluation, both adapted models
and their nonrecurrent controls score zero (Popescu et al.,
2026b, Sec. 5). A separate experiment varies the depth of
two Ouro models pretrained with recurrence. On a fixed
subset of 500 examples, the fraction solved by executing
the predicted calls rises for both models from one to four
passes (Popescu et al., 2026b, Fig. 3). To isolate the ability to track a dependency, one could hold the functions and
other arguments fixed while varying which earlier result a
later call needs.


**Cost over complete interactions.** More computation per
prediction can reduce the number of calls an agent needs.
In the MiMiMo study, the original 47-layer model succeeds
in 23.0% of DeepSWE attempts after 87 billion tokens of
supervised fine-tuning. Adding an independent copy of a
22-layer block raises the rate to 45.1%. Sharing experts
across the two passes retains most of the gain, with 44.0%
success at the same depth of 69 layers per token (Zeng et al.,
2026b, Table E.1).



27

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



The MiMiMo agent makes about 123 model requests per
attempt, compared with 185 for the original model. The
two generate similar numbers of tokens per request, so the
average over an entire attempt falls from about 122,000 to
83,000 tokens. The difference persists when both agents
succeed. Under a protocol allowing three attempts per task
and a four-hour limit, the sets of tasks they solve overlap on
47 of 113 tasks. Averaging successful attempts within each
of those 47 tasks and then giving each task equal weight
yields 70,000 tokens for MiMiMo and 104,000 for the original agent (Zeng et al., 2026b, Fig. 9 and App. B).


To estimate the expected work of an attempt, we include
failures as well as successes. Applying Equation (15) to
the reported means gives roughly 122 _,_ 000 _×_ 47 token–
layer evaluations for the original model and 83 _,_ 000 _×_ 69
for MiMiMo, both about 5.7 million. In this comparison,
shorter interactions almost exactly offset the added depth
per token. Completion time also includes prompt processing and delays while the agent waits for tools and the environment.


**6. Vision and Visual Generation**


In language generation, a model can extend a partial solution by appending tokens. A vision model often has to
revise its prediction in place, preserving the parts that are
already correct. The location of an error then matters as
much as its frequency. Correcting one cell can solve a
grid puzzle, while changing a few pixels in a segmentation
mask can erase a small object. We examine how successive
passes exchange information across locations, first within
images and then across frames and camera views.


**6.1. Visual representations under shared weights**


**Weight** **sharing** **in** **visual** **encoders.** A visual encoder
can process an image repeatedly without reading every
pixel on every pass. Perceiver separates access to the input from computation on an array of latent vectors (Jaegle
et al., 2021, Sec. 3.1). With _n_ pixels and _m_ latent vectors,
cross-attention to the image requires _mn_ scores per head,
while self-attention among the latents requires _m_ [2] . When
_m_ _≪_ _n_, several latent updates can require fewer attention scores than a single read of the image. The ImageNet
model reads the image eight times, with dedicated weights
for the first cross-attention module and shared weights for
the remaining seven (Jaegle et al., 2021, Sec. 4.1).


The Sliced Recursive Transformer (SReT) keeps a representation for every patch but limits which patches interact.
It partitions _n_ patch tokens into groups that can change
between passes (Shen et al., 2022). For _g_ equal, disjoint
groups, each head computes _g_ ( _n/g_ ) [2] = _n_ [2] _/g_ attention



_Table 9._ ViT and its weight-sharing variant bViT on ImageNet-1K
(Byra et al., 2026, Table 1). We report total parameters and the
difference in mean validation accuracy in percentage points (pp),
using the published rounded means.


**Parameters (M)** **Accuracy (pp)**


**Width** **Depth** ViT bViT bViT _−_ ViT


384 12 22.0 2.5 _−_ 10 _._ 1
768 12 86.6 8.6 _−_ 1 _._ 0
1024 24 304.3 14.6 _−_ 0 _._ 3


scores per pass, excluding special tokens. Grouping accounts for the reduction in attention work. The parameter savings come from sharing attention and feedforward
weights within a recursive unit, with separate nonlinear projections connecting successive applications.


How much accuracy does an encoder lose when it shares
weights? Byra et al. (2026) compare a vision Transformer
(ViT) with a model that repeats a single block (bViT).
Within each row of Table 9, both models have the same
width, number of heads, training recipe, and execution
depth. At depth twelve, the gap narrows from 10.1 percentage points at width 384 to 1.0 point at width 768. The number of heads also doubles between rows. Separate ablations
on the small model help distinguish these effects. Widening the block helps more than adding heads at the original
width or repeating the narrow block beyond twelve passes
(Byra et al., 2026, App. A, Fig. 7).


Although bViT uses the same attention projections on every
pass, a head can shift its focus as the patch features change.
On ImageNet-S, Byra et al. (2026, Fig. 2) measure how
often the patch receiving the most attention from the class
token lies inside the object. For bViT-B, this localization
rate peaks earlier than classification accuracy on ImageNet1K. Measuring both on the same images would show how
often locating the object precedes identifying it correctly.


**Routing parameters, features, and computation.** As attention shifts, a model can also vary which parameters it
uses, which features it reads out, or which patches it updates. In reViT, the router interpolates the parameters of
feedforward experts according to each pass’s relative position in the schedule (Bulat et al., 2026, Eq. 1). In a threepass run, the second pass lies halfway between the first and
last. In a five-pass run, it lies only a quarter of the way
through. The second update can therefore change with the
planned depth, even though all patches and images use the
same mixture at a given step.


Soft Mixture-of-Recursions (SoftMoR) combines features
instead. The input to the recursive unit determines, for each



28

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



patch, how much weight to give the representations produced by successive passes (Lee & Park, 2026). Neighboring patches can draw most of their information from different passes even when they undergo exactly the same number of updates.


MergeOver reduces the number of tokens that receive those
updates. Within an SReT stage it merges similar tokens and
records the assignments so that it can restore the grid before
convolutional pooling (Kim et al., 2026b). The restored
grid has its original dimensions, although two locations can
now share the same feature.


**6.2. Visual reasoning and the persistence of an answer**


Losing information at even one location can be decisive
in the Abstraction and Reasoning Corpus (ARC). A solver
infers a transformation from example grids and applies it to
a new grid. Every cell in the predicted grid must be correct.
A pass that fixes many cells but introduces a new error on
each grid may leave the number of solved grids unchanged.


LoopViT combines global attention with a depthwise convolution in a gated feedforward layer (Shu et al., 2026).
The convolution operates on spatial tokens, while task tokens exchange information through attention. A learned
embedding identifies the pass. The solver can stop when
the mean predictive entropy across cells falls below a
threshold. With _K_ colors and _n_ cells, even a maximally
uncertain cell contributes only (log _K_ ) _/n_ to that mean. As
the grid grows, an uncertain cell matters less to the stopping rule, but one wrong cell still invalidates the entire prediction.


To let a model revise one part of a grid while preserving
another, LoopSight maintains a memory separate from its
recurrent core. On each pass the core proposes new features. A gate uses the proposal, current task state, and previous memory to decide how much to write at each patch
and channel (Wang et al., 2026f). The model predicts the
grid from the memory, so its core can continue to change
without overwriting parts of an earlier solution.


On ARC-AGI-1, replacing a scalar write gate with the full
gated memory raises pass@2 from 64.4% to 67.4% (Wang
et al., 2026f, Table 2). Here the two attempts are the two
distinct grids with the most votes after task-specific finetuning and data augmentation. A query succeeds if either
grid matches the target exactly. The score averages over
queries within each task and then over tasks.


The authors also track successive predictions on queries
from the training tasks, holding each LoopViT and LoopSight checkpoint fixed. LoopSight’s exact-grid accuracy
stays near its peak even as features in the core change
(Wang et al., 2026f, Fig. 4). Applying Equation (14) to
whole grids would show whether the same grids remain



solved or whether new solutions offset the loss of earlier
ones.


**6.3. Dense prediction and spatial confidence**


A provisional solution can also guide where the model
looks next. In segmentation, the model can use its current outline of an object to focus the next update. In
loopxDINO, a frozen DINOv2 encoder supplies visual features to a shared decoder whose queries attend to cached
keys and values (An et al., 2026b). The predicted mask biases the next cross-attention update toward locations inside
the mask. An accurate outline helps focus attention on the
object, but an incomplete outline may draw it away from a
missing region.


On Pascal VOC 2012, two passes of the shared decoder
achieve 87 _._ 62% mean intersection over union (mIoU),
close to the 88 _._ 02% of a two-layer untied decoder with a
matched feature pyramid (An et al., 2026b, Table 1). The
shared decoder uses 14.85 million trainable parameters and
the untied model uses 22.55 million. Most parameters in
both systems belong to the frozen backbone. The shared
decoder was trained for four passes. Running it for eight
lowers mIoU to 81 _._ 13%.


On ADE20K, the two-pass decoder predicts more accurate
boundaries than a six-layer decoder but scores lower on region overlap. After six epochs on 4,000 training images,
the two models score 49.37% and 42.54% on boundary
IoU across 1,000 validation images. Their mIoU scores
are 18.91% and 19.38%, respectively (An et al., 2026b,
Sec. 6.2). Within the recurrent checkpoint, both metrics
improve from one pass to two and decline from two to four.
Only the comparison between models suggests a trade-off
between boundaries and regions.


**Two** **measures** **of** **spatial** **uncertainty.** A confident prediction at every pixel can still leave a stopping rule uncertain about the image as a whole. LoopViT computes entropy at each site and averages the results (Shu et al., 2026,
Eq. 11). By contrast, loopxDINO first averages the logits
and then computes entropy (An et al., 2026b, Eq. 24).


Let _zi_ denote the logits at site _i_ and _h_ ( _z_ ) the entropy of
softmax( _z_ ). Ignoring normalization and numerical safeguards, the two statistics are



_H_ site = [1]

_n_



∑ _n_

_h_ ( _zi_ ) _,_



_i_ =1



( 1



(16)



_H_ pool = _h_



_n_



)


_._



∑ _n_


_i_ =1



_zi_



Consider two classes with logits ( _a, −a_ ) on one half of the
image and ( _−a, a_ ) on the other. As _a_ grows, the prediction



29

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



at every pixel becomes more confident and _H_ site tends to
zero. The opposite logits cancel, leaving _H_ pool at log 2, the
same value as if every pixel were maximally uncertain. A
stopping rule based on pooled entropy can request another
pass even on a perfectly segmented image.


**6.4. Video reasoning and multiview geometry**


**Temporal** **reasoning.** In video, the information needed
to revise a prediction may be spread across frames. When
a model misses a brief event, the sampled frames may omit
the event or the model may fail to interpret their order. Sampling more densely can help in the first case. In the second,
the model may benefit from examining the same evidence
again.


VLoop encodes the sampled video once and caches the
keys and values of the video prefix. A repeated middle segment of the language decoder updates the question tokens
and a set of latent slots. On each pass, these positions can
issue new queries to the same video (An et al., 2026a). The
authors count only the additional loops, so their zero-loop
condition corresponds to _R_ = 1 here. It retains the latent
slots, keeping the space for intermediate results fixed.


The authors rank questions by how much a larger model
benefits from seeing the frames in order compared with
shuffled frames, a single frame, or no video. Across six
benchmarks, VLoop leads Qwen2.5-VL by 3.3 percentage
points overall and by 8.1 points on the top 5% of questions
in this ranking (An et al., 2026a, Fig. 5). With VLoop’s
weights fixed, the first additional pass accounts for most
of the improvement from depth. Its learned exit policy also
outperforms random selection with the same depth frequencies (An et al., 2026a, Fig. 7).


The cost of another pass varies sharply with which tokens
it updates. Using the same training data and 16 frames,
An et al. (2026a, Fig. 6 and App. E) train variants that repeat different parts of the computation. Two extra passes
over the question and slots increase estimated inference
FLOPs by 2 _._ 4% over a baseline that includes visual encoding, prompt processing, and a ten-token answer. Including
the video tokens raises the overhead to 57% for similar accuracy. Repeating only the latent slots yields little improvement. Here revising the query to the video costs far less
than revising the entire video representation.


Streaming introduces a different constraint. Past frames
may no longer be available, so the model must preserve
evidence as new frames arrive. In RecurrentVLM, each recurrent layer computes keys and values from its outputs for
use by the same layer on the next group of frames (Ye et al.,
2026a, Sec. 3). After 2,500 training steps, the model tracks
a ball through 50 swaps in 99 of 100 shell games. Disabling the recurrent cache at inference reduces that count



to 30 (Ye et al., 2026a, Table 4). The cache carries information across groups of frames. VLoop instead revisits a
fixed set of sampled frames within one evaluation.


**Revising** **a** **geometric** **estimate.** When several views of
the same scene are available together, a model can revisit
them to estimate the geometry of the scene. It can carry
its solution in latent features or pass on an explicit estimate
of the geometry. In DéjàView, a shared block alternates
attention within and across views to predict scene depth,
camera rays, and pose (Burzio et al., 2026, Secs. 3.3–3.5).
Training samples a pass count for each batch and supervises
the final estimate.


Each DéjàView pass receives the endpoints of an interval
on a unit time axis. Doubling the planned pass count halves
the span of each update. For example, after four passes a
model scheduled for eight is only halfway through that axis,
whereas a model scheduled for four has reached the end.
To measure progress within a single run, the authors read
out successive states without altering the schedule. Metrics
for the estimated 3D points and camera poses improve on
average over the trained range (Burzio et al., 2026, Fig. 3).


The Looped Foundation Transformer (LoFT) carries latent
features through one recurrent stage and explicit geometric estimates through a second (Chen et al., 2026d). During feature aggregation, each frame exchanges information
with its temporal neighbors on local passes and with all
other frames on global passes. The local window widens as
computation proceeds. In the second stage, camera tokens
carry estimates of pose and field of view from one pass to
the next. The network can take a partial step toward a proposed pose using the geometry of rigid transformations and
refine the result on the next pass.


How far a local update should reach varies with the sequence. On the same 81 SpatialBench scenes, increasing
the initial window radius from one to three frames reduces
absolute trajectory error from 0.5453 to 0.3743 for densely
sampled full sequences. On medium-length sequences sampled at stride two, the error rises from 0.2039 to 0.2482
(Chen et al., 2026d, Table 5). These sequences differ in
length as well as spacing. The window controls which
frames interact directly during local updates, while global
updates already permit comparisons between any pair of
frames.


**Extending** **the** **range** **of** **geometric** **information.** Two
cameras may share no visible landmarks even when global
attention links their images. Estimating their relative orientation may then require combining rotations through other
views. LoopMap isolates the problem of combining rotations in a synthetic ring of cameras. Each pair of overlapping views contributes one link, or hop. A small model



30

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



receives the relative rotations for these links directly, removing the need to infer them from pixels (Pan et al., 2026,
Sec. 5 and App. H). The model’s _reach_ is the largest _r_ for
which it recovers poses on at least 90% of test rings at each
distance from one to _r_ hops.


A single pass through four global attention layers reaches
three hops. A four-layer model trained with one to eight
passes reaches 32 hops in 13 passes and 64 hops in 26–27
passes. The longest path required in training was 32 hops.
In the graph task of Section 5.2, a mask limits propagation
to one edge per step. Here every view can attend to every
other view, and the model’s reach grows by about 2.4 hops
per pass on average.


For real images, the authors reverse the comparison. They
group scenes by how far apart their views are and measure the depth needed to estimate the poses. Two views are
linked if their covisibility score is at least 0.1. The _graph_
_radius_ is the smallest number of hops in which some view
can reach every other view. A scene has radius one, for instance, if one camera shares enough of its view with every
other camera. Unlike the reach of a model, the radius is a
property of the input.


Let _e∗_ denote the lowest aligned trajectory error in a 32pass run. The authors record the first pass whose error
comes within max(0 _._ 05 _e∗,_ 0 _._ 001) of _e∗_ . After adjustment
for dataset, view order, and view count, the model needs an
average of 2.2 passes at radius one and 3.7 at radius seven
or greater to reach this tolerance (Pan et al., 2026, Fig. 3
and App. I).


How much do extra passes help when a single view already
overlaps every other view? On scenes solved by all methods, the authors report the dataset-adjusted area under the
cumulative pose-error curve up to 5 _[◦]_ (AUC@5). At radius
one, AUC@5 rises from 75.5 on the first pass to 83.9 at the
adaptive exit of the same run. At radius seven or greater it
rises from 63.0 to 81.2 (Pan et al., 2026, Fig. 3 and App. I).


The question pairs in Table 7 show a related pattern. Naming the intermediate entity shortens the chain of lookups,
just as a central view shortens the path between cameras.
Extra passes still help in both settings. Improvements on
short paths are consistent with refinement, although the accuracy measurements leave open which operation changed.


**6.5. Recurrent computation within a generator**


**Denoiser calls and shared-block calls.** A reconstruction
model revisits the same observations. In diffusion and flowbased generation, each sampling step changes the image
the model will see next. The model can still refine a representation several times before that change. At denoiser
evaluation _s_, the noisy sample and conditioning input stay
fixed while the model applies a shared block _Rs_ times.



Looped-DiT, for instance, updates both image and text representations inside the block (Chng et al., 2026). Only the
final readout returns a prediction to the sampler.


Let _S_ count denoiser calls along one sampling trajectory for
one guidance branch, including any additional evaluations
required by the integrator. With _P_ prefix layers, _B_ layers
per pass, and _Q_ suffix layers in each call, the total number
of layer evaluations is


∑ _S_



_s_ =1


Equation (17) extends the count for one call in Wang et al.
(2026g, Eq. 5). It omits projections and differences in the
cost per layer. Doubling _S_ at a fixed mean pass count doubles the number of layer evaluations. Doubling every _Rs_
adds fewer evaluations whenever _P_ + _Q_ _>_ 0. An extra
pass also revisits the current sample, whereas a sampler
step changes it and may require several denoiser calls.


For example, LoopREG runs three passes at diffusion times
_t ≥_ 0 _._ 6 and two at _t <_ 0 _._ 6, averaging 2.416 per call. Compared with three passes throughout, this schedule reduces
applications of the recurrent core by 19.47% but total block
evaluations by only 4.17% (Wang et al., 2026g, App. D.2).
The layers outside the core still run on every call.


**Comparisons** **at** **fixed** **budgets.** Looped-DiT applies a
five-block segment four times between two stacks of six
blocks, giving 32 block evaluations from 17 distinct blocks
(Chng et al., 2026). With exclusive self-attention (XSA),
Looped-DiT scores 59.1 on average, 3.9 points above
the MiniT2I baseline with standard attention at 55.2 (Table 10). The two models have the same parameter count,
but Looped-DiT uses more computation in both training
and inference.


At 32 block evaluations with deep supervision, the ranking depends on the attention mechanism. With standard
attention, Looped-DiT trails the untied model by 0.6 points
(57.5 versus 58.1). XSA projects each head’s output away
from the token’s own value direction (Chng et al., 2026,
Eqs. 5–6). This change raises the looped score by 1.6 points
and the untied score by 0.7, leaving Looped-DiT ahead by
0.3 points (59.1 versus 58.8).


Within a single checkpoint, the choice is how to divide an
inference budget between recurrent passes and denoising
steps. At approximately equal inference FLOPs per image,
four passes per call score higher than a single pass with
more denoising steps on all four benchmarks (Chng et al.,
2026, Fig. 6). For the tested sampler and resolution, this
ordering holds across the reported budgets.


**Supervising a shared representation.** The benefit of repeating the denoiser can change with the training objective.



_D_ gen = _S_ ( _P_ + _Q_ ) + _B_



_Rs._ (17)



31

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



**Recall change (pp)**



**Checkpoint** **FID reduction**



**Precision change (pp)**




|LoopSiT-B/2 −11.96|−6.9|−2.1|Col4|
|---|---|---|---|
|LoopREPA-B/2|+5_._19|+2_._8<br>_−_3_._6||
|LoopREG-B/2|+9_._37|+14_._6<br>_−_12_._3||
|LoopREG-L/2_∗_|+1_._02|+10_._7<br>_−_12_._2||
|LoopREG-XL/2|+0_._54|+8_._1<br>_−_8_._6||




_−_ 10 0 10




_−_ 10 0 10




_−_ 10 0 10



_Figure 7._ **A third pass improves FID for four of the five models but lowers recall for all five.** Positive values indicate improvement.
We subtract three-pass Fréchet Inception Distance (FID) from two-pass FID. Precision and recall changes are in percentage points (three
passes minus two). Each row corresponds to a checkpoint trained with two passes and evaluated with 250 denoiser calls per image
(Wang et al., 2026g, Table 1). _[∗]_ L/2 estimates rely on aggregate results because the original evaluation files were unavailable (Wang et al.,
2026g, App. A).


_Table 10._ Cost and generation quality of B/32 denoisers (Chng et al., 2026, Tables 2, 4, 5, and 8). Training cost is per sample per step and

inference cost per denoiser call. Scores average DPG-Bench, PRISM-Bench, T2I-CoReBench, and SpatialGenEval. The last column
gives the change from standard to exclusive self-attention (XSA). The last two rows use deep supervision (DS) at depth 32. Dashes mark
variants outside the XSA comparison.


**Cost (GFLOPs)** **Mean benchmark score**


**Denoiser** **Parameters (M)** Training Inference Standard XSA Change


MiniT2I 260 441 146 55.2 55.1 _−_ 0 _._ 1
Wider 489 805 268 58.6 - Deeper 473 809 267 57.7 - 

Deeper, DS 473 1246 267 58.1 58.8 +0 _._ 7
Looped, DS 260 1246 267 57.5 59.1 +1 _._ 6



LoopREG aligns the output of the recurrent segment with
features extracted from the clean image by a frozen visual
teacher (Wang et al., 2026g). The model denoises a semantic token alongside the image representation, giving the
shared block a prediction to refine in each space.


Consider two B/2 checkpoints trained with two passes for
class-conditional ImageNet generation at 256 _×_ 256. With
the sampler fixed at 250 calls, a third pass has opposite
effects on Fréchet Inception Distance (FID, lower is better).
For LoopSiT, trained to predict image velocity alone, FID
rises from 34.45 to 46.41. For LoopREG it falls from 14.71
to 5.34 (Wang et al., 2026g, Table 1).


LoopREG changes both the supervision and the semantic
input. LoopREPA retains feature alignment but omits the
semantic token. Its FID also improves, from 21.93 to 16.74,
so the gain in this setting does not require a semantic token.


A lower FID can coincide with poorer coverage of the reference distribution. Recall falls on the third pass for all
five checkpoints in Figure 7, including the four whose FID
improves. For LoopREG-B/2, recall drops from 0.631 to
0.508 while precision rises from 0.650 to 0.796. By these



measures, more of the generated samples resemble real images, but they cover less of the variation in the reference
data.


Training LoopREG-B/2 with four passes changes the effect
of the third. FID improves from 93.86 to 44.20 and recall
from 0.644 to 0.713. The metrics diverge again when the
model exceeds its training depth. From pass four to pass
five, FID falls from 13.24 to 5.87 and recall from 0.634 to
0.552 (Wang et al., 2026g, App. H.1). Recall peaks at three
passes, whereas FID continues to improve through six.


**Learning** **a** **range** **of** **depths.** One way to prepare a
model for several inference depths is to use its longest
run to teach it how to make earlier predictions. In Elastic Looped Transformers (ELT), the longest path serves as
the teacher (Goyal et al., 2026, Sec. 4, Figs. 7–8). A sampled intermediate exit shares the initial passes of the full
run and receives both task supervision and a target derived
from the final prediction. Training stops gradients through
that target. The authors test this approach in masked image
generation, image diffusion, and parallel video decoding.


Distill to Loop starts from a separate pretrained generator.



32

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



Each intermediate target lies between the student’s previous estimate of image velocity and the teacher’s estimate.
Training treats the previous estimate as constant when computing gradients. The final target equals the teacher’s output (Wang & An, 2026). As in DéjàView, a continuous
depth coordinate lets the model vary the size of its updates. A change in planned depth can then alter intermediate states even when the sampler takes the same steps.


**Allocating** **passes** **across** **an** **image.** A high-resolution
image may need more work in some regions than in others. LoopHR processes every window to a common minimum depth, then continues on a fraction of the windows
whose image tokens changed most (Liu et al., 2026). The
fraction grows within each sampling stage, and a reference
trajectory helps preserve smooth regions. A useful control
would update a random set of eligible windows of the same
size at each step, keeping the reference trajectory fixed.


**From** **images** **to** **masked** **text.** Masked text generation
poses a similar allocation problem. The model can spend
extra computation on the tokens still to be predicted or on
the context used to predict them. In dLoop, the partially
masked sequence stays fixed while the model repeats six
middle layers. It chooses which tokens to reveal only after
processing the final layers. Reverting selected states just
before those layers tests which positions need to retain the
extra update.


On the first 700 GSM8K test problems, Li et al. (2026a, Table 3) apply this intervention throughout decoding. Retaining the update only at undecided positions gives 73.14%
accuracy in 24.96 denoising steps on average, compared
with 71.43% in 26.10 steps when only prompt and committed positions retain the update. Accuracy reaches 74.43%
with the full update and falls to 70.86% when all positions
revert.


Relative to reverting every position, retaining the update at
undecided positions adds 2.28 points and retaining it elsewhere adds 0.57. The joint gain of 3.57 points exceeds their
sum. Because the experiment discards updates only after
computing them, masked tokens can still read revised features at other positions. Skipping those updates from the
outset would remove that source of information.


**7. Multimodal and Specialized Models**


In masked generation, revising the context can improve predictions at positions the model has yet to fill. In visual question answering, the context includes the image. Two questions about the same scene may call for different details.
Letting the question guide visual processing can bring out
those details, but the model may then have to process the
image again for each question.



Where the recurrent block sits determines both what can
guide its updates and how often it must run. Figure 8
compares three placements, in a visual encoder, a denoiser,
and an action predictor. The same design choice arises in
speech and in models of scientific data.


**7.1. Vision and language**


**Access to the question.** A dual-encoder retrieval system
can index images before the first text query arrives. Recursive CLIP preserves this property by repeating blocks
within the vision encoder or within both encoders separately (Mazurek et al., 2026). The authors vary the number
of distinct blocks and the number of passes while holding
their product fixed. Even when an image passes through
the same four blocks three times, its embedding remains
independent of the query.


A single network that receives both the image and the question can have the same limitation. Suppose the image tokens come first and every operation, including gating and
input injection, respects causal order. On the first pass the
image tokens can then use only the image prefix. By induction, the same holds on each later pass (Hu & Zhang, 2026,
Proposition 1). At any fixed depth the question can influence how the decoder reads the visual states, but it cannot
change their contents.


Even when the question can change the visual states, those
changes may have little bearing on retrieval. Alternating
the order of image and text makes some converted models
sensitive to the query, yet freezing later visual updates has
little effect on their diagnostic scores (Hu & Zhang, 2026,
Fig. 3). In LoopVL, image and instruction tokens can attend to one another from the first pass (Qian et al., 2026,
Sec. 2.1). To test whether the model uses this access, Hu
& Zhang (2026, Fig. 4) keep the text states of a retrievaladapted LoopVL-1B intact. They replace its second-pass
image states with those for the same image paired with a
different query.


The authors construct diagnostic candidate pools from the
Massive Multimodal Embedding Benchmark (MMEB-v2).
Averaged over two seeds, the substitution reduces top-1 retrieval hit rate by 11.1 percentage points on A-OKVQA and
9.8 on RefCOCO. On CIRR, where the query specifies a
change to a reference image, the hit rate changes by only
+0 _._ 1 points.


**Reliance on a trained pass.** A model can learn to rely on
a second pass even when a single pass would have sufficed
under different training conditions. On a 16-dataset subset of MMEB-v2, removing the second pass from a causal
model converted from Qwen3.5-2B costs 1.27 points. Yet
its two-pass score averages 0.47 points below a separately
trained single-pass control (Hu & Zhang, 2026, Tables 1–2).



33

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**


**Input to the model** **State updated each pass** **Readout** **After the loop**




|Visual features|Col2|Col3|
|---|---|---|
|Visual features|Visual features|Visual features|
|Visual features|Visual features||



![](../images/source-p34-1.png)









Generate the

answer



![](../images/source-p34-2.png)

_Figure 8._ **Where recurrence occurs in three applications.** Solid return arrows repeat an update on a fixed input. Dashed arrows lead

to a new input. (a) LoopLook uses the question to guide visual processing (Ye et al., 2026b). (b) Looped-DiT updates image and text
features before the sampler changes the noisy sample (Chng et al., 2026). (c) RD-VLA refines a proposed sequence of actions before
the robot moves (Tur et al., 2026).



Removing the pass measures how much the trained model
relies on it. The control tests what one pass could achieve
on its own.


The full MMEB-v2 evaluation covers 78 datasets. It uses
top-1 hit rates for image and video tasks and normalized
discounted cumulative gain at rank five for document tasks,
all on a 0–100 scale. In one run, the converted model scores
64.14 against 64.60 for the control. The native two-pass
LoopVL-1B scores 43.19 against 38.96 for its single-pass
control, which trained for longer. The two comparisons
differ in architecture and pretraining.


**Conditioning** **the** **visual** **encoder.** One way to give the
question direct influence over image features is to supply
it to the vision encoder itself. LoopLook does this in a
repeated segment of the encoder. The instruction embedding, a summary of the current visual state, and the pass
index jointly determine how the segment processes the image (Ye et al., 2026b). A gate chooses one depth for the
entire image. A separate router then combines states from
the completed passes using different weights for each visual token. Two patches can receive the same number of
updates yet contribute information from different passes to
the final representation.


Running the recurrent block in the visual encoder adds
work before generation begins. On an RTX 5090 at the
300K resolution setting, adding LoopLook to Qwen2.5-VL3B raises time to the first token from 67.2 to 71.6 ms. Decoding takes 21.6 ms per token for the unmodified model
and 21.7 ms for LoopLook. For 64 generated tokens, total



latency rises from 1.425 to 1.435 seconds (Ye et al., 2026b,
Table 4).


**Reusing** **the** **language** **backbone.** When the language
backbone itself recurs, intermediate predictions can guide
both training and the allocation of work. RecursiveVLM
uses separate visual and textual connectors to combine
states from several depths. During training it gives extra
weight to tokens whose cross-entropy increases from one
pass to the next (Xu et al., 2026). MoR-MLLM chooses
which positions to send through each group of shared layers again (Zheng et al., 2026).


LoopZip uses attention patterns from two applications of a
shared layer to decide which visual tokens to keep. It adjusts the retained value vectors to approximate the original
attention outputs (Huang et al., 2026b). Waiting for a second pass can reveal a token overlooked on the first, but it
leaves fewer layers to benefit from the shorter sequence.


**7.2. Speech recognition, audio perception, and**
**synthesis**


**Frame-level** **updates.** An audio encoder faces a similar
choice about which parts of a signal merit further processing. It can revisit an acoustic frame without waiting for
new audio. The Universal Speech Transformer learns when
to stop updating each frame without an explicit depth embedding (Zhao et al., 2020). A different design repeats the
middle segment of a Whisper encoder a fixed number of
times (Rolland et al., 2026, Fig. 1 and Table 2). In the
L1 group, word error rates on LibriSpeech test-other are
4.92%, 4.94%, and 5.30% for five, ten, and twenty passes.



34

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



Each score comes from a separate training run with the
same number and width of distinct layers.


A pass can also deliver information to a neighboring frame.
The Loop Audio Recurrent Model (LARM) uses a shared
connectionist temporal classification (CTC) head to predict a distribution over tokens at each frame (Kaloga et al.,
2026). It projects those distributions and shifts them forward by one frame. The next pass combines the shifted
predictions with encoder outputs and the original acoustic
features. A correction at one frame can then influence how
the model interprets the next.


LARM conditions each update on the current depth and the
position within a four-pass supervision interval. Word error
falls from one supervised exit to the next. With less training
data, however, it can rise between these exits (Kaloga et al.,
2026, Fig. 1). Evaluating only at the supervised depths
would miss the risk of stopping between them.


**Question-conditioned** **audio** **processing.** A transcript
that accurately conveys what was said may omit how fast
or how loudly someone spoke. In AdaLoop, the question guides both the interpretation of the recording and the
amount of computation spent on it (Lee Seung-woo & Qi,
2026). Between the audio encoder and the language model,
audio features attend to the question while groups of attention heads process different temporal windows. Each pass
contributes to a cumulative stopping signal and to the representation that the language model reads.


On MMAR with Qwen2.5-Omni-7B, AdaLoop averages
5.7 passes on questions about signal properties and 2.6 on
questions about semantic content. Removing the question
from the halting unit lowers mean accuracy (Lee Seungwoo & Qi, 2026, Fig. 2 and Table 2). The two categories
can contain different recordings. To isolate the effect of the
question, an experiment could pair several questions about
the same clip, matching answer format and baseline difficulty. Changing the question only at the halting unit would
further separate the choice of depth from the interpretation
of the audio.


**Synthesis with a fixed number of block calls.** Even with
a fixed amount of computation per sample, speech quality can vary with the order in which the blocks run (Section 3.1). Ai et al. (2026) compare two passes through a
stack of nine blocks with two consecutive applications of
each block. In the first schedule, eight other transformations separate the uses of a block. In the second, each block
acts directly on its own output. Both require 18 block evaluations per guidance branch at each sampling step (Equation (17)).


On Seed-TTS at 32 sampling steps, switching from cycling
to consecutive reuse lowers Whisper’s mean word error rate



per synthesized utterance from 2.60% to 2.03%. The predicted speech quality score (UTMOS), however, falls from
3.90 to 3.75. On LibriSpeech-PC, word error rises from
2.14% to 2.26%, with a paired 95% bootstrap interval for
the difference that includes zero. At four steps, the schedules differ by just 0.05 and 0.10 percentage points in word
error rate on Seed-TTS and LibriSpeech-PC, respectively
(Ai et al., 2026, Secs. 4.2–4.3).


The sampling budget also affects which part of the network
benefits most from repetition. Holding size and depth fixed,
the authors move six repeated blocks from the beginning of
the model to the end. At 32 steps this lowers word error by
0.17 points on Seed-TTS and 0.14 on LibriSpeech-PC. At
four steps, the same change raises word error by 3.44 and
5.97 points, respectively (Ai et al., 2026, Secs. 4.2–4.3).


**7.3. Embodied models and action prediction**


A robot can refine a sequence of actions much as a speech
generator refines a sequence of acoustic features. In control, however, spending longer on the same prediction can
change the outcome. The scene may change while a visionlanguage-action (VLA) model computes its next move, and
that move determines what the robot observes next. Evaluating predictions on recorded scenes misses both effects.


**Action** **refinement.** Recurrent-Depth VLA (RD-VLA)
extracts visual and task features once per observation. A
recurrent Transformer head uses these features, learned
queries, and the robot’s proprioceptive state to refine a proposed sequence of actions, called an _action_ _chunk_ (Tur
et al., 2026). The robot can revise the entire sequence several times before taking a new measurement.


RD-VLA makes two decisions before the robot moves.
First, the action head stops refining the proposal when the
squared distance between successive proposals falls below
a tolerance. Second, the binary policy compares the number of iterations with a separate threshold. A high count
prompts the robot to execute a shorter sequence of actions
(Tur et al., 2026, Eqs. 7–8). The robot receives feedback
sooner but may have to call the model more often.


On LIBERO, RD-VLA uses a mean of 7.93 passes under
the binary policy labeled 5 _×_ 10 _[−]_ [4] (Tur et al., 2026, Table II). The mean is about 34% below the twelve fixed
passes used as a reference by Azizi et al. (2026b, Table 16).
Eight fixed passes attain similar success, however, and 7.93
is less than 1% below that baseline (Table 11). Estimating
the cost of a complete episode also requires knowing how
many calls the policy makes and how the reported mean
weights calls, episodes, and tasks (Section 7.5).



35

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**


_Table 11._ Adaptive policies and two fixed depths for each model. LoopLook (Qwen2.5-VL-3B) averages accuracy over MMStar, V _[∗]_,

and HallusionBench and depth over questions (Ye et al., 2026b, Table 5). RD-VLA averages success over four LIBERO suites. Its
adaptive policy uses the binary rule labeled 5 _×_ 10 _[−]_ [4] (Tur et al., 2026, Table II).


**LoopLook** **RD-VLA**


**Policy** Mean visual passes Accuracy (%) Mean action passes Success (%)


Adaptive 1.89 68.5 7.93 92.5

Nearest fixed depth 2.00 67.9 8.00 92.6

Higher fixed depth 4.00 69.1 12.00 93.0



**Revisiting the observation.** Unlike RD-VLA, VeloLoop
updates the visual features. On each pass its encoder returns to the same observation embeddings but interprets
them using memory from the previous pass (Adith, 2026).
The resulting features condition a flow-based action decoder that can reuse them throughout sampling.


On 56 held-out Tabletop-1.1k demonstrations, a single
checkpoint gives the same arm-joint mean absolute error
to two decimal places (3 _._ 24 _[◦]_ ) at one, two, and three passes.
At batch size one on a shared GPU, median latency including ten flow steps rises from 84 to 94 ms between one and
three passes (Adith, 2026, Table 2). A separate experiment
favors training with several supervised readouts, although
the learning-rate schedules also differ and only one training seed is available. The physical robot ran at three passes
in a single session. The effect of the shorter delay on task
success remains unmeasured.


**Scheduling** **vision** **and** **action** **separately.** Dao et al.
(2026) assign separate depths to the video and action experts in LoopedWAM. The model caches video features for
the current observation and runs the action expert at every
sampling step. Increasing the depth of each expert by one
adds a single video pass per observation but _S_ action passes
over _S_ sampling steps. Latency also reflects how long each
expert takes per pass (Dao et al., 2026, Eq. 4).


Yang et al. (2026b) developed a separate model, LoopedWAM, in which the action expert can stop at a different
depth on each denoising step. Its gate learns from the exit
that minimizes action loss plus a depth penalty on each
training example. Both systems can revise an action without a new observation.


**Choosing among candidate trajectories.** A planner that
proposes several trajectories must also decide which one
to follow. In LoopDrive, replacing four independent scoring blocks with one block applied eight times reduces the
model from 21 to 18 million parameters. With a recurrent
scene encoder and trajectory decoder in both systems, the
Predictive Driver Model Score (PDMS) on the NAVSIM
validation split falls from 91.5 to 90.9 (Weng et al., 2026,
Table 5a).



The authors also give both scorers the same 64 candidates
per scene. The recurrent scorer achieves a PDMS of 90.8
versus 91.5 for the untied scorer. Penalties for an at-fault
collision or leaving the drivable area can reduce the score to
zero. The recurrent scorer selects a zero-point trajectory on
618 scenes, compared with 522 for the untied scorer (Weng
et al., 2026, Table 9). As in code generation (Section 5), the
ability to choose among candidates can limit performance
even with the proposals held fixed.


**7.4. Scientific sequences and inverse problems**


**Which** **intermediate** **states** **are** **useful?** An action predictor can use the task description to decide which details
of a scene to retain. A protein encoder often has to produce a representation before the downstream task is known.
The best depth for predicting where a protein is found in a
cell may differ from the best depth for identifying contacts
between residues. In a six-pass version of recAMPLIFY
trained for 100,000 steps, zero-shot recovery of these contacts on CASP16 peaks at the final pass. Supervised probes
for protein fold, cellular localization, and stability peak at
the fourth or fifth pass (Jha et al., 2026, Fig. 3b). The readouts differ as well as the targets, so the experiment gives
only a starting point for choosing the depth of a new prediction.


A model can also combine representations from several
depths. For a given input, let _pr_ be the weight assigned
to state _H_ [(] _[r]_ [)], with _pr_ _≥_ 0 and [∑] _r_ _[p][r]_ [=] [1][.] [The combined]

state and the weighted mean depth are



The weighted mean summarizes how the readout draws
on different depths. Computing the mixture still requires
reaching the deepest state with positive weight. In the
halt-only variant of recAMPLIFY, _r_ ¯ averages 3.57 (Jha
et al., 2026, Sec. 5.1). With eight layers in the block
and two each before and after it, the mean corresponds to
2 + 8 _×_ 3 _._ 57 + 2 _≈_ 33 layers. Computing all six states for
the reported evaluation takes 2 + 8 _×_ 6 + 2 = 52 layer applications. A model able to sample an exit as it runs could



∑ _R_


_r_ =1



_r pr._ (18)



_H_ =



∑ _R_


_r_ =1



_prH_ [(] _[r]_ [)] _,_ _r_ ¯ =



36

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



stop earlier, but its readout would receive one sampled state
in place of the mixture.


For a single target, examining the predictions at each pass
can reveal which errors additional depth corrects. In RNA
base-pair prediction the main gain is in recall. On bpRNA,
Eco-RNA’s F1 score rises from 73.10% at the first pass to
75.40% at the fourth. Recall rises from 65.31% to 68.62%,
while precision moves from 83.00% to 83.67%. Four more
passes bring F1 to 75.48% (Chen et al., 2026b, Table A5).


When only some tokens receive further updates, a gain can
reflect either the choice of tokens or the features computed
for them. The bioMoR study compares four ways to incorporate biological knowledge into a classifier of geneexpression profiles. At four passes, providing this information to the embeddings, attention, and router together gives
the highest macro-F1 on all four datasets. Providing it only
to the router gives a mean rank of 3.5 out of four, with first
place best (Howlader et al., 2026, Fig. 5). The comparison
cannot isolate the value of routing because the other components also change the states the router receives.


**When** **can** **an** **early** **prediction** **be** **supervised?** In image reconstruction, every pass can produce an estimate of
the same unknown image, making it possible to supervise
the entire sequence of estimates. In magnetic resonance
imaging, several images can agree with the measurements
from an undersampled scan. The model must infer missing
detail while remaining consistent with the observed signal.
LoopMR alternates an update that encourages agreement
with the measurements and a shared Transformer that revises the image using the current discrepancy and features
retained from earlier iterations (He et al., 2026b).


At a fixed depth of twelve iterations, sharing the 8.35Mparameter Restormer block raises mean structural similarity (SSIM) from 0.9257 to 0.9265 on ten CC359 test
volumes at tenfold undersampling (He et al., 2026b, Table IV). Sharing a convolutional block of similar size in
E2E-VarNet instead lowers SSIM from 0.9169 to 0.9141.


Models trained for twelve and 24 iterations with a shared
Restormer both attain 0.9265 at their respective endpoints.
Running the twelve-iteration model for another twelve iterations has a different effect. When only the final training
iteration receives supervision, SSIM falls by 0.024 between
iterations twelve and 24 (He et al., 2026b, Fig. 7).


Supervising every intermediate image reduces peak SSIM
from 0.9265 to 0.9255 but limits the subsequent drop to
0.0012. It also improves early estimates. By the fourth
iteration, SSIM is within 0.004 of the best score achieved
with final supervision alone.


The comparison with graph reachability (Section 5.2) suggests when intermediate supervision is likely to help. An



early reconstruction estimates the same image as a later
one, so its errors can guide the next revision. On a graph,
an intermediate state may still be carrying evidence to a
position that cannot yet receive it. Requiring an answer at
that point may reward predictions based on local cues at the
expense of transmitting the evidence.


**7.5. Adaptive depth at a fixed mean pass count**


When a model makes useful predictions at several depths,
it can distribute the available passes unevenly across inputs. Gains can come from spending more on certain tasks
or from recognizing harder examples within a task. How
much of the gain in visual question answering could a policy recover simply by knowing which benchmark a question came from?


We use published LoopLook results (Table 11) to separate
the benefit of allocating passes across benchmarks from
that of selecting questions within each benchmark. Following work on random routing (Ong et al., 2025), we compare
adaptive execution with randomized schedules. We first
match the overall budget, then match each benchmark’s
budget separately.


**One** **rule** **for** **all** **benchmarks.** With a common checkpoint and the exit fixed at one, two, three, or four passes,
LoopLook reports accuracies of 63.2%, 67.9%, 68.0%, and
69.1%, respectively, averaged equally across three benchmarks (Ye et al., 2026b, Table 5 and App. D.6). Even at a
fixed exit, each visual token can weight the available states
differently.


Let _Ar_ denote the score at depth _r_ . If the depth _R_ is drawn
independently of the input with probabilities _wr_ = Pr( _R_ =
_r_ ), the expected depth and score satisfy



Here each question receives one randomly chosen depth. In
Equation (18), by comparison, the model computes several
states and combines them in a single prediction.


The attainable pairs of mean depth and accuracy form the
convex hull of the four measured points. The best score at a
given mean depth lies on its upper boundary, where at most
two depths suffice. At 1.89 passes, the best common rule
chooses one pass with probability 0.11 and two otherwise.
Its expected accuracy is 67.4%, compared with the reported
adaptive score of 68.5% (Figure 9a).


**Allocation** **across** **benchmarks.** The three benchmarks
contribute equally to the score, despite large differences in
size. MMStar has 1,500 questions, V _[∗]_ has 191, and HallusionBench has 951 (Ye et al., 2026b, Tables 5 and 9).



(



E[ _R_ ] _,_ E[ _AR_ ]



=



)



∑4


_r_ =1



_wr_ ( _r, Ar_ ) _._ (19)



37

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



**(a) LoopLook, overall score**


70


68


66


64


62

1 2 3 4
Mean visual passes


**Mean of 1.89 passes** **Accuracy**


One shared schedule 67.4%
Schedule by benchmark 68.3%
Adaptive per question 68.5%



**(b) LoopLook, adaptive minus randomized**


V _[∗]_ _−_ 0 _._ 8


_−_ 4 _−_ 2 0 2 4 6


**(c) RD-VLA, adaptive minus fixed (8 passes)**


Spatial _−_ 4 _._ 4


_−_ 4 _−_ 2 0 2 4 6


Change in score (percentage points)



![](../images/source-p38-1.png)

![](../images/source-p38-2.png)

![](../images/source-p38-3.png)

_Figure 9._ **Adaptive depth compared with randomized and fixed schedules.** (a) Each curve gives the best expected accuracy at a given

mean depth for the indicated set of randomized schedules. We average accuracy over benchmarks and depth over questions. Circles show
fixed depths and the diamond shows LoopLook at a mean of 1.89 passes. (b) Bars show adaptive accuracy minus the best randomized
accuracy at the same mean depth _within_ each benchmark (Ye et al., 2026b, Fig. 5, Tables 5 and 9). (c) On LIBERO we compare the
success rates of the binary RD-VLA policy and eight fixed passes (Tur et al., 2026, Table II). All calculations use rounded published
results, and the mixtures are retrospective comparisons.



Because the budget gives each question equal weight, an
extra pass for every question in V _[∗]_ costs about one-eighth
as much as the same increase for MMStar. A fixed budget can therefore yield different scores depending on how
passes are distributed across benchmarks.


We evaluated all 4 [3] = 64 assignments of one fixed depth
to each benchmark. At a mean of 1.89 passes, the best
random mixture of two assignments reaches 68.3%, within
about 0.2 percentage points of the adaptive policy. Both assignments use two passes for MMStar and four for V _[∗]_ . For
HallusionBench the mixture selects two passes with probability 29.3% and one otherwise.


Weighting accuracy by the number of questions changes
the optimal allocation. At the same mean depth of 1.89,
the best mixture now gives V _[∗]_ two passes instead of four.
Its score is 63.64% against 64.76% for the adaptive policy,
widening the gap from about 0.2 to 1.1 percentage points.
We chose both mixtures retrospectively using rounded published scores. Their performance on new data is unknown.


**Separate** **budgets.** Matching each benchmark’s budget
separately asks how well the adaptive policy selects questions within that benchmark. Ye et al. (2026b, Fig. 5 and accompanying text) report adaptive means of 1.51, 2.62, and



2.35 passes for MMStar, V _[∗]_, and HallusionBench, respectively. Their sample-weighted mean is 1.893. Assuming
the same checkpoint as in the authors’ Table 5, we optimize
a random mixture at each of these three means. On MMStar, a mixture of one and two passes gives 59.1% against
64.5% for adaptive execution. The corresponding differences (adaptive minus randomized) are _−_ 0 _._ 8 points on V _[∗]_

and +0 _._ 2 on HallusionBench (Figure 9b).


Why does the adaptive policy gain 5.4 points on MMStar
but only 0.2 points overall? When the budget is shared
across benchmarks, a policy that knows only the benchmark can give every MMStar question two passes by spending less on HallusionBench. At MMStar’s own mean of
1.51 passes, the best random mixture assigns a second pass
with probability 0.51. Both comparisons match mean pass
counts, although latency can still vary with image resolution.


**Work** **over** **a** **robot** **episode.** Each question above is
scored once. In robotic control, one decision can change
how often the model has to predict again. On LIBERO, the
binary RD-VLA policy scores 4.4 percentage points below
eight fixed passes on Spatial, but 1.0, 2.6, and 0.6 points
higher on Object, Goal, and Long, respectively (Figure 9c).
The four displayed differences average _−_ 0 _._ 05 points. Subtracting the separately rounded overall scores in Table 11



38

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



gives _−_ 0 _._ 1 points. Giving Spatial more weight would favor the fixed policy more strongly.


Translating these scores into a comparison at equal cost requires knowing how often each policy calls the model. Let
_J_ _≥_ 1 count calls in an episode and _R_ [¯] denote their mean
depth. The expected number of passes per episode is


E[ _JR_ [¯] ] = E[ _J_ ]E[ _R_ [¯] ] + Cov( _J,_ _R_ [¯] ) _._ (20)


Averaging over episodes estimates E[ _R_ [¯] ]. Pooling calls instead estimates E[ _JR_ [¯] ] _/_ E[ _J_ ]. Under either convention the
reported mean of 7.93 passes is insufficient to recover expected work per episode. An early success might avert a
later call, while executing a shorter action chunk could increase the number of calls.


Randomizing once per episode among fixed policies preserves the linear relation in Equation (19) if we use each
policy’s expected total work and success rate. Choosing a
depth at every call can produce trajectories that none of the
fixed policies would follow. Since each action can change
the next observation, the success rates of the fixed policies
no longer suffice to predict the outcome of switching between them.


**8. Evaluation and Systems**


The cost of an action policy depends on how often the robot
needs a new prediction. In language generation, even the
cost of a single prediction can be hard to infer from the
chosen depth. A decoder can choose a token at pass two
yet execute passes three and four to prepare keys and values
for later tokens. Even if the decoder skips those passes, the
request may occupy a slot in a batch until other requests
finish. To relate depth to inference time, we examine which
operations a policy saves, how it uses memory, and how a
system schedules the remaining work.


**8.1. Choosing a comparison**


The appropriate comparison changes with the decision to
be made. To allocate computation at inference time, we
can compare policies on a single checkpoint. To choose an
architecture, we must account for the cost of obtaining that
checkpoint as well. Models trained for the same number of
steps on the same tokens can have very different training
costs.


For example, the two deeper untied B/32 denoisers and the
looped denoiser in Table 10 all require 267 GFLOPs per inference call. Supervising intermediate layers of the untied
model raises its training cost from 809 to 1,246 GFLOPs
per sample per step. Only then does its training budget
match that of the fully supervised Looped-DiT configuration (Chng et al., 2026, Tables 2 and 8).



A fixed sampling budget also changes how many calls each
model can afford. At 146 GFLOPs per call, 50 calls to the
shallower MiniT2I model cost 7,300 GFLOPs, enough for
only 27 calls to Looped-DiT. Comparing 50 calls with 27
would approximately match denoiser computation, excluding guidance, image decoding, and sampler overhead.


A fixed quality target reverses the question. Which policy
reaches the target at the lowest cost? Since accuracy is estimated from a finite sample, the treatment of uncertainty
can change which policy appears cheapest.


Using stored Ouro-1.4B predictions on 4,750 test questions,
Pagadala (2026, Tables 2–5) compares a learned probe with
a version of Ouro’s gate that chooses one exit per question.
The study counts every pass after the chosen exit as work
saved and gives the fraction saved on each of three benchmarks equal weight. The estimates exclude the cost of running the probe.


On each benchmark, the goal is to stay within one percentage point of four-pass accuracy. The study selects an exit
threshold and a maximum depth for each policy on development data. When it applies the constraint to the observed
loss of accuracy, estimated test savings average 33.7% for
the probe and 35.9% for the gate. The probe then misses the
accuracy target on all three test benchmarks and the gate on
two.


A more conservative rule applies the same constraint to a
one-sided 95% bootstrap upper bound on the development
loss. Estimated savings fall to 23.9% for the probe and
18.6% for the gate, reversing the ranking. All test point
estimates now meet the target, although some upper bounds
still exceed it. On HellaSwag the observed losses are 0.40
and 0.13 points, with upper bounds of 1.60 and 1.33 points,
respectively (Pagadala, 2026, Table 4).


**8.2. The cost of deciding whether to continue**


The comparison above excludes the overhead of a separate
probe. Even a policy that uses a signal already available in
the model may have to do extra work. In multiple-choice
scoring, the lengths of the prompt and candidate answers
are known in advance. To judge its confidence, however,
the model must first score the candidates (Lu et al., 2026c,
Sec. 4.6). How much is this information worth if the model
can reuse the first pass? How does that value change if it
must start again?


We return to the [question-level](https://github.com/Muuzzziiy/cql-handoff/tree/75b52dbfdb160eb5da59b7e7897bbeb0bb16ec91) records released by Mu &
Wang (2026, Sec. 7). In Section 5.2 we compared two versions of a question. Here we hold the wording fixed and
compare policies for choosing a depth. We use the unmodified predictions for all scored questions before the authors
select errors for intervention.



39

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**


**(a) Accuracy (%)** **(b) Gap rule minus each baseline (percentage points)**


|Ouro Sample n R=1 R=3 Gap rule|Col2|Unif|form r|rando|om|Col7|Col8|Col9|Sh|hortes|st firs|st|Col14|Col15|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|1.4B<br>2Wiki<br>644<br>75.9<br>91.5<br>**89.1**|||||||||||||||
|1.4B<br>2Wiki<br>644<br>75.9<br>91.5<br>**89.1**|||||||||||||||
|1.4B<br>2Wiki<br>644<br>75.9<br>91.5<br>**89.1**|||||||||||||||
|1.4B<br>MuSiQue<br>461<br>81.6<br>95.9<br>**94.4**|||||||||||||||
|1.4B<br>MuSiQue<br>461<br>81.6<br>95.9<br>**94.4**|||||||||||||||
|1.4B<br>MuSiQue<br>461<br>81.6<br>95.9<br>**94.4**|||||||||||||||
|2.6B<br>2Wiki<br>644<br>79.8<br>92.5<br>**91.3**|||||||||||||||
|2.6B<br>2Wiki<br>644<br>79.8<br>92.5<br>**91.3**|||||||||||||||
|2.6B<br>MuSiQue<br>461<br>87.2<br>97.0<br>**96.3**|||||||||||||||
|2.6B<br>MuSiQue<br>461<br>87.2<br>97.0<br>**96.3**|||||||||||||||
|2.6B<br>2Wiki_∗_<br>646<br>77.7<br>93.7<br>**90.9**|||||||||||||||
|2.6B<br>2Wiki_∗_<br>646<br>77.7<br>93.7<br>**90.9**|||||||||||||||
|2.6B<br>2Wiki_∗_<br>646<br>77.7<br>93.7<br>**90.9**|||||||||||||||



Reuse first pass Repeat first pass




_−_ 4 0 4 8 _−_ 4 0 4 8



_Figure 10._ **Depth allocation by first-pass confidence on two-hop questions.** We reanalyze predictions released by Mu & Wang (2026,

Sec. 7). (a) The gap rule assigns three passes to the half of the questions with the smallest gaps between the top two first-pass scores
and one pass to the rest. Both models use the same initial samples of 2WikiMultiHopQA (2Wiki) and MuSiQue. The asterisk marks
an additional sample. (b) For each comparison we match the baseline to the gap rule’s expected number of block evaluations across
positions. Circles assume that computation resumes from the first pass. Squares include the cost of running all three passes again, as in
the released implementation. Bars give pointwise 95% paired bootstrap intervals over questions.



**Paired predictions and allocation rule.** The initial sample pairs predictions from Ouro-1.4B and Ouro-2.6B on
the same questions. It includes 644 development questions
from 2WikiMultiHopQA (Ho et al., 2020) and 461 from the
answerable training split of MuSiQue (Trivedi et al., 2022).
The larger model also answered 646 additional 2WikiMultiHopQA questions. For each original two-hop prompt, the
records give the mean log probability per token for each of
four candidate answers at one and three passes.


We measure confidence by the gap between the two highest
first-pass scores, adapting the margin in CALM (Schuster
et al., 2022, Sec. 3.5) to complete answers. Within each
sample and checkpoint, we give three passes to the half of
the questions with the smallest gaps. The rest keep their
first-pass answer. Questions tied at the cutoff share the remaining allocation equally. For an odd sample size and a
unique median, the median question continues with probability one-half. The rule requires the first-pass scores of the
whole batch but no answer labels.


**Matching** **computational** **budgets.** Half the questions
need not account for half the work. Let _wi_ count the positions needed to score all four candidates for question _i_ in
one pass. The model processes the prompt separately for
each of the four candidates. A candidate of length _L_ adds
_L −_ 1 input positions because the last prompt position predicts its first token. All _L_ tokens contribute to the score.



If _si_ is the probability of continuing on question _i_, the expected fraction of positions selected is



We count one application of the recurrent block at one position as a unit of work. This measure omits the cost of the
readout, scheduling overhead, and the effect of sequence
length on attention.


The cost of the gap rule now depends on whether computation can resume from the first pass. With reuse, the model
pays for one pass on every question and two more on the
selected questions. If resuming reproduces the recorded
three-pass predictions, the rule costs 1 + 2 _ρ_ times as much
as scoring every question once. The released implementation runs each depth separately. A selected question then
requires four passes, one to make the decision and three to
obtain the answer. The same selection costs 1 + 3 _ρ_ times
as much as one pass.


We compare the gap rule with two alternatives that can send
a question directly to a three-pass run. A randomized rule
chooses three passes with the same probability _p_ for every question and one pass otherwise, at an expected cost
of 1 + 2 _p_ . A shortest-first rule assigns three passes in order of increasing _wi_, with equal probabilities for ties at the
boundary.


In Figure 10 we first measure the gap rule’s expected work



∑



_._ (21)



_ρ_ =



~~∑~~ _i_ _[s][i][w][i]_



_i_ _[w][i]_



40

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



on each sample and then give both alternatives that same
budget. For the randomized rule, matching costs requires
_p_ = _ρ_ with reuse and _p_ = 3 _ρ/_ 2 with recomputation. Both
values are feasible in all five comparisons. We also consider
a budget fixed before observing the gaps.


**How much does first-pass confidence help?** The 646 additional questions illustrate why the cost of deciding matters. Three passes correct 110 first-pass errors and introduce seven new ones. The 323 questions with the smallest
gaps contain 90 of the corrections and five of the new errors. Starting with 502 correct answers, the gap rule gives
502 + 90 _−_ 5 = 587, or 90.87%. Those 323 questions account for 50.31% of positions, so the rule costs 2.01 times
as much as a single pass with reuse and 2.51 times as much
with recomputation.


When the first pass can be reused, prioritizing small gaps
gains 5.14 percentage points over random allocation and
2.17 over shortest-first allocation. When the first pass must
be repeated, the gap rule still gives the same answers, but its
competitors can afford to process more questions at depth
three. Its lead over random allocation shrinks to 1.13 points.
The shortest-first rule now gives three passes to about 86%
of questions in expectation and scores 92.41%, ahead of the
gap rule by 1.55 points before rounding.


Across the five comparisons in Figure 10, prioritizing uncertain answers over short inputs gains 2.17 to 3.87 points
when the first pass can be reused. When it must be repeated,
the differences range from _−_ 1 _._ 55 to +0 _._ 47 points. The
shortest-first rule has the higher point estimate for Ouro1.4B on MuSiQue and for Ouro-2.6B on the additional sample.


To estimate the uncertainty in these differences, we drew
10,000 bootstrap samples of questions for each comparison. We kept both depths together and recomputed the
rankings and budgets in each draw. With recomputation,
all five pointwise 95% percentile intervals for the difference
in accuracy (gap minus shortest-first) include zero. On the
additional sample, the interval is [ _−_ 3 _._ 25 _,_ 0 _._ 15] points, compared with [0 _._ 00 _,_ 4 _._ 18] with reuse. The intervals describe
variation across questions conditional on the checkpoints
and candidates. Questions can share evidence, and some
comparisons reuse the same items.


**How** **much** **room** **is** **there** **to** **improve?** A selector with
access to the answer key could solve 612 of the 646 additional questions by choosing a correct prediction whenever
either exit supplies one. The gap rule falls 25 answers short.
It misses 20 of the 110 possible corrections and introduces
five of the seven possible new errors.


Among policies that first score every question once, the
least work needed to reach the ceiling is to continue on just



the 110 correctable items. They account for 16.13% of positions. By the same accounting as above, this requires 1.323
times the work of one pass with reuse or 1.484 times with
recomputation. Reaching either limit requires knowing in
advance which answers would improve.


**Sensitivity to the budget.** Matching costs after selecting
half the questions allows the budget to vary across samples.
A scheduler with a preset budget of twice the cost of one
pass could instead continue on half the _positions_ with reuse
or one-third with recomputation. Selecting whole questions in order of increasing gap and randomizing at the
boundary gives 90.87% accuracy with reuse and 88.39%
with recomputation on the additional sample. The shortestfirst rule achieves 88.70%.


Counting attention work gives long questions more weight.
A sequence of length _m_ has _m_ ( _m_ + 1) _/_ 2 visible query–
key pairs per head under causal attention. We sum this
count across the four candidates and use the result both to
rank questions by cost and to set the budget. When the gap
rule again selects half the questions, it trails the cheapestfirst rule by 0.77 points on the additional sample even with
reuse.


**A** **fixed** **two-pass** **baseline.** A uniform two-pass schedule costs as much in expected position updates as choosing
one or three passes with equal probability. It can give different answers because every question receives the second
update and none receives the third. Only the reformulated
questions in Table 7 have recorded two-pass predictions for
Ouro-2.6B. The original questions have scores at one and
three passes.


We recompute gaps and lengths for the reformulated questions. Two fixed passes score 88.98% on 2WikiMultiHopQA and 96.75% on MuSiQue, compared with 88.28%
and 94.58% for the equal mixtures. At twice the one-pass
budget, the gap rule with reuse gains 4.50 points over two
fixed passes on 2WikiMultiHopQA (95% paired interval

[2 _._ 80 _,_ 6 _._ 52]) and 0.65 points on MuSiQue ([ _−_ 0 _._ 65 _,_ 1 _._ 71]).
With recomputation the differences fall to +2 _._ 77 and _−_ 0 _._ 22
points, respectively.


The choice of baseline matters on MuSiQue. With recomputation, the gap rule yields 445 correct answers in expectation, compared with 436 for the equal mixture and 446
for two fixed passes. The difference of one answer is small
relative to its uncertainty. The released records lack the
two-pass predictions needed to make this comparison on
the original questions.



41

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



**(a) All positions active**


Key position



**(b) Keys at active positions**


Key position



**(c) First-pass keys**


Key position



6



6



6



4



1



4



1



4



1



2



3



5



2



3



5



2



3



5



1


2


3


4


5


6



1


2


3


4


5


6



1


2


3


4


5


6



![](../images/source-p42-1.png)

**21 query–key pairs**



![](../images/source-p42-2.png)

**6 query–key pairs**



![](../images/source-p42-3.png)

**12 query–key pairs**



Key from pass two Key from pass one


_Figure 11._ **Which keys can each query read on pass two?** Rows represent queries and columns represent keys in a causal model. Each

mark counts one visible query–key pair per head. (a) All six positions update. (b) Only positions 2, 4, and 6 update and supply keys.
(c) The same three queries can read first-pass keys at all positions up to their own. Panels (b) and (c) illustrate the policies of Bae et al.
(2025b).



**8.3. Accounting for work and memory**


Counting attention pairs puts more weight on long questions (Section 8.2). Even for one prompt of length _n_, updating equally many positions can incur different costs. Mean
execution depth determines the number _W_ of position–
layer evaluations in Equation (3). It leaves open how many
keys each query reads, how many experts a token activates,
and how many positions run in parallel.


For cached attention, it helps to distinguish how many key–
value pairs the model stores from how many each query can
read. Suppose each layer has _h_ key–value heads of width
_d_, each scalar occupies _s_ bytes, and each recurrent layer
retains _m_ slots per position. With one slot per position in
each unshared layer, the cache payload for _n_ positions is



_P_ + _Q_ + _Bm_



_._ (22)



_M_ KV = 2 _nhds_



(



)



A second policy keeps all first-pass keys available. The
count is now [∑] _[k]_ _j_ =1 _[i][j]_ [,] [where] _[i][j]_ [is] [the] [original] [one-based]

index of the _j_ th active query. The two counts agree if the
first _k_ positions remain active. If only the last _k_ remain
active, the second policy adds _k_ ( _n −_ _k_ ) pairs.


In Figure 11, positions 2, 4, and 6 of a six-token prompt
remain active. A full second pass would have 21 visible
pairs per head. Restricting both queries and keys to active
positions leaves 1 + 2 + 3 = 6 pairs. Keeping all first-pass
keys gives 2 + 4 + 6 = 12, since queries can still read
positions that have exited. A kernel that processes partially
masked tiles may do more work than either count suggests.
The policies can also change which pass supplies the key at
a position that remains visible under both.


**8.4. Which cached states can be shared?**


**Readout** **depth** **and** **cache** **construction.** The need to
supply keys for later tokens can determine how much work
the decoder performs at an earlier position. Suppose a decoder predicts one token after a single pass and the next after four. The two readout depths sum to five. If later tokens
require a four-pass cache at both positions, however, the
decoder executes the recurrent block eight times. Mishra
et al. (2026, Sec. 3) document this behavior in the Ouro implementation they examined. Using the mean exit depths in
Zhu et al. (2025, Fig. 5) to infer a speedup would overlook
these extra evaluations.


Ragged KV stops updating position _j_ at its exit, so _Rj_ =
_Ej_ . A query at pass _r_ reads the key and value stored for
that position at pass min( _r, Ej_ ) (Mishra et al., 2026, Eq. 7).



The factor of two accounts for keys and values. Following Schwethelm et al. (2026b, App. E.1), the count excludes model weights, allocator padding, workspaces, and
metadata. At fixed depth, storing one slot per recurrent
layer in place of _R_ reduces the payload by a factor of
( _P_ + _Q_ + _BR_ ) _/_ ( _P_ + _Q_ + _B_ ). For _R_ _>_ 1, the reduction

reaches a factor of _R_ only in a fully recurrent stack, since
the unshared layers occupy the same space under both policies.


The number of entries a query reads depends on which positions remain visible. Suppose a causal model updates _k_
of the _n_ prompt positions on a given pass. Under one policy in Mixture-of-Recursions, only active positions supply
keys (Bae et al., 2025b, Sec. 2.2.2). Including each query’s
own key gives _k_ ( _k_ +1) _/_ 2 visible query–key pairs per head.



42

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**


_Table_ _12._ GSM8K accuracy with a full cache or a shared cache at the same depth _R_ . Each slot holds a key and a value for one layer

at one position. Changes are in percentage points (alternative minus full). Prompts, checkpoints, and prompt caching can differ across
studies.


**Model** _R_ **Alternative cache policy** **Full (%)** **Alternative (%)** **Change (pp)**


_Reuse during decoding_ (Zhu et al., 2025, Table 14)
Ouro 4 Reuse keys and values from the last pass. 78.92 78.85 _−_ 0 _._ 07


_Shared slots, greedy decoding, and flexible answer matching_ (Schwethelm et al., 2026b, Table 4)
Ouro-1.4B 4 All passes write to one slot. 78.09 0.23 _−_ 77 _._ 86
Ouro-1.4B 4 Reserve one slot for pass one and another for all later passes. 78.09 72.40 _−_ 5 _._ 69
Huginn-3.5B 16 All passes write to one slot. 30.93 32.52 +1 _._ 59



The two positions in our example now require five block
evaluations in total. On its fourth pass, the second position
still reads the first position’s one-pass state. The freezing
experiment in Section 4.6 illustrates why this substitution
can change a later prediction.


**Reusing a cache slot.** Ragged KV retains the states a position actually computed. Another way to save memory is
to overwrite the same cache entry as the position evolves.
On its first pass, a new token may then read the _last_ key of
an earlier token even if the model was trained to read its
first. Attention weights can change despite identical input
tokens and model parameters.


Whether cache sharing begins during prompt processing
or only during decoding may help explain two apparently
conflicting results for Ouro (Table 12), also discussed by
Lu et al. (2026c, p. 33). In the original study, sharing entries during decoding lowers GSM8K accuracy by just 0.07
points. Extending reuse to prompt processing costs more
than ten points (Zhu et al., 2025, Sec. 5.4.2). In the continuous depth batching study, overwriting a single slot drops
accuracy from 78.09% to 0.23%. Reserving a separate slot
for the first pass restores much of the loss, bringing accuracy to 72.40% (Schwethelm et al., 2026b, App. E.1).


Preserving the prompt entries can still leave a model sensitive to changes during decoding. On Ouro-1.4B-Thinking,
sharing the last pass’s cache without further training reduces AIME 2024 pass@1 from 50.2% to zero even with
the original prompt entries intact (Conchello Vendrell et al.,
2026, App. B, Table 6). To resolve the GSM8K discrepancy, an experiment could vary sharing during prompt processing and decoding independently while fixing the checkpoint, prompts, answer format, and scoring procedure. Inspecting the entries read at the first divergent token could
identify the substitution that changed the prediction.


**Reuse across modalities.** In multimodal decoding, a system can also choose which modality to compress. FoldCache retains selected visual entries while keeping separate text entries for each invocation. On LoopVL, sharing



visual entries during prompt processing reduces ChartQA
accuracy by 65.5 points relative to a full cache. If prompt
processing stays intact and the decoder reads the last visual entries of each cycle, accuracy changes by only +0 _._ 04
points (Zhou et al., 2026a, Fig. 2 and Table 3).


**Compression** **and** **precision.** A model can preserve differences between passes by compressing their states jointly.
Looped Latent Attention reconstructs a separate set of keys
and values for each pass from a lower-dimensional representation (O’Neill & Reid, 2026, Secs. 5 and 7, Tables 1 and 5). Most generation experiments store the reconstructed entries. A separate implementation stores only
the compressed states. With a synthetic 4,096-token cache
for Ouro-1.4B on one H200, a fourfold reduction in stored
scalars raises the largest batch from 32 to 128. Reconstructing entries on demand limits throughput.


ResidualQuant stores one pass as an anchor and quantizes
the differences from that anchor at other passes. An early
or late anchor can change both reconstruction error and
accuracy (Kim et al., 2026a, Tables 1–3). A late anchor
also requires the system to hold earlier values until it becomes available. Those temporary values, the quantization
scales, and the reconstruction workspace all contribute to
peak memory.


Even at a fixed average bit width, redistributing precision
across passes can change the quality of the predictions.
With six-bit activations on all six passes, Huginn-0125 has
a WikiText-2 perplexity of 14.02 in the QuaRot setting of
LoopQuant. Using four bits for each of the first three passes
and eight for each of the last three gives 13.59 with the
other components held fixed (Zhao et al., 2026, App. A.3.7,
Table 8). Both schedules average six bits, but the kernels
available at each precision may differ in speed.


In sparse execution, moving data can offset the savings
from computing fewer attention scores, particularly on
short inputs. FlashLoop gathers selected tokens and keys



43

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



into compact buffers and fuses cache updates with quantization in the attention kernel (Yang & Liu, 2026). Comparing it with an optimized dense kernel at the same precision
and with the same cache policy helps isolate the return from
sparse execution.


**8.5. From average depth to service time**


A smaller cache makes room for more requests, but a larger
batch need not keep the hardware busy. Suppose _N_ requests each advance one token synchronously. If all rows
remain in the batch until the last request exits, the fraction
of recurrent row slots used for active updates is



_u_ =



∑ _N_

_i_ =1 _[R][i]_
_N_ max1 _≤i≤N Ri_



_._ (23)



original time and remains unchanged. If the stages run serially and no new overhead arises, accelerating the rest by
a factor _a_ gives an overall speedup of 1 _/_ [ _f_ + (1 _−_ _f_ ) _/a_ ].
Replaying a fixed output length measures execution speed
under controlled conditions. Letting the model finish its
own answer also captures any change in the number of tokens it generates.


**8.6. Parallel execution and speculative decoding**


Independent requests can advance in parallel within a batch.
Within one request, however, each prediction can change
the input to the next. To process several positions in parallel, one can change which earlier states the decoder needs
or draft future tokens and verify them against a reference
decoder. A change to the architecture can alter predictions,
whereas exact speculative decoding must preserve the reference distribution.


**Changing** **the** **architecture.** The Parallel Loop Transformer (PLT) shifts the positions processed on successive
passes so that different positions can share a forward call.
A first-pass cache supplies global context and a gated sliding window restores access to more local information (Wu
et al., 2025). For a two-pass mixture-of-experts model at
batch size four, the position shift reduces decoding time per
token from 9.4 to 5.9 ms. Sharing the cache brings the time
to 4.8 ms but lowers the mean benchmark score. Restoring local attention recovers the original two-pass score at
4.9 ms per token (Wu et al., 2025, Tables 2–3). The timings use one GPU, quantized attention and linear layers, a
prompt of 5,000 tokens, and 256 decoded tokens per run.


**Preserving** **the** **reference** **decoder.** A speculative decoder drafts tokens from early predictions and verifies them
with later passes. PackLoop groups proposals from the
same request so that several positions can share a cache
read during verification (Li & Lu, 2026). One execution
round can advance several positions at different depths.
The number of sequential rounds per committed token can
then fall below one, even when the reference decoder uses
four passes at every position.


On Ouro-1.4B at four passes, packing increases the rounds
per committed token from 0.94 to 1.15 relative to placing
each position in a separate row. In exchange, cache reads
per committed token fall from 6.6 to 2.0. At a context
length of 1,024 with 64 concurrent requests on an H100,
separate rows deliver 0 _._ 49 _×_ the throughput of ordinary autoregressive decoding. The packed layout delivers 1 _._ 50 _×_
(Li & Lu, 2026, Table 1). In this setting, the layout with
fewer sequential rounds has lower throughput.



The schedules (2 _,_ 2 _,_ 2 _,_ 2) and (1 _,_ 1 _,_ 1 _,_ 5) both require eight
useful updates. The first fills every slot. The second fills
only eight of twenty because three requests finish after one
pass and the fourth needs five. Removing idle rows eliminates twelve empty slots but leaves a chain of five dependent passes for the last request. Four passes run at batch
size one unless the scheduler can fill the vacated slots with
other work.


For this reason, timings at a uniform depth can give an optimistic estimate of performance at the same mean depth.
In a 370M model trained with per-step supervision and a
penalty coefficient of 0.1, an exit threshold of 0.7 gives 2.48
steps per token at batch size 32 (Wu et al., 2026, Table 9).
On one H200, this adaptive run decodes 1 _._ 62 _×_ as fast as
fixed eight-step decoding. Interpolating timings from fixeddepth runs would predict a factor of 2 _._ 25.


Continuous depth batching lets a scheduler fill idle slots between successive applications of the shared block. By assigning each request its own cache addresses, the scheduler
can combine requests at different depths (Schwethelm et al.,
2026b). If unshared layers follow the block, another decision remains. Waiting for several requests to finish their
passes can improve utilization in the final layers but delay
the next token for requests that finish early.


Scheduling is simpler when the requested depth is known
in advance. MixLoop trains a separate low-rank adapter for
each supported depth on a frozen backbone and schedules
calls to that backbone across requests (He et al., 2026a).
Pooling requests allows the system to serve a changing mix
of budgets, although accuracy at each depth also reflects
separate adaptation. A comparison with independent models needs to specify how capacity is divided among them
and how quickly the mix of requests changes.


The effect on total latency also depends on how much time
the system spends processing the prompt (Schwethelm
et al., 2026b). Suppose this stage takes a fraction _f_ of the



44

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**


_Table 13._ Conditions and measurements for comparing complete workloads. When a task has a deadline, the denominator for success

includes failures and timeouts. Reporting latency only for successes can understate the cost of an attempt.


**Unit of evaluation** **Conditions to match or report** **Measurements**



Time to first token, distribution of inter-token
latency, generated tokens, and peak memory


Task success, model calls, generated tokens, time
in tools, and total elapsed time


Quality across seeds, network evaluations,
elapsed time, and peak memory per image


Accuracy, visual prefill time, bytes retained per
image, and incremental cost per question


Success, observation-to-action delay distribution,
missed deadlines, and interventions



**Text request**
(Schwethelm et al., 2026b)


**Software agent rollout**
(Zeng et al., 2026b)


**Generated image**
(Chng et al., 2026)


**Image and question**
(Zhou et al., 2026a)


**Robot episode**
(Tur et al., 2026)



Prompt and output lengths, arrival times, exit
rule, cache layout, and concurrency


Repository snapshot, available tools, execution
limits, retries, and test harness


Resolution, sampler, guidance, denoiser calls,
and loop schedule


Resolution, visual prefix length, questions per
image, and prefix reuse


Observation frequency, action horizon, stopping
rule, and time limit



Under greedy decoding, the accelerated and reference decoders must produce identical tokens. PackLoop reproduced the reference tokens in the authors’ FP32 tests with
TF32 disabled (Li & Lu, 2026, Sec. 4 and Table 9). In
reduced precision, batch shape can affect even the reference decoder, and the authors assess task performance separately. For stochastic decoding, the requirement is to preserve the output distribution. Identical seeds need not yield
identical sequences if the implementations assign random
draws to different positions.


**Deferring work in a rollout.** A decoder can also process
several positions together by postponing some of their updates. In ScaleRLT’s mixed-depth policy for Ouro-1.4B,
the first prediction uses four passes over the prompt. Thereafter every fourth input token receives a four-pass readout
and the others a two-pass readout. A later four-pass prediction still needs deeper keys and values at preceding positions, but the decoder can wait and compute them together.
Under the same readout policy, deferral yields 1 _._ 18 to 1 _._ 54
times the rollout throughput of immediate execution. Each
of the four configurations was timed once on a GH200 in
FP32 with CUDA graphs (Lu et al., 2026b, Table 4). Batching saves time even though most tokens eventually receive
all four passes.


When these rollouts supply data for reinforcement learning,
the probabilities used in the loss must reflect the policy that
sampled the tokens. Grouping updates can change those
probabilities through floating-point rounding. ScaleRLT replays the rollout schedule without gradients to recover the
log probabilities of the sampled tokens, then differentiates
through a dense computation (Lu et al., 2026b, Eq. 1 and
Table 2). The replay supplies the numerical values for the
loss, while the dense computation supplies the gradients.



**8.7. Reproducible comparisons across workloads**


The throughput of a decoder captures only part of the cost
of generating a rollout. More generally, the unit of evaluation should reflect the task (Table 13). In robotic control, a
fall in mean depth can leave the longest delays unchanged.
Relating the iterations in RD-VLA (Tur et al., 2026, Table II) to the rate of new observations requires timing the
interval from image capture to action. In visual question answering, several questions may refer to the same image. A
system can share the encoding cost up to the first operation
that uses information specific to a question.


**Runtime** **validation.** A timing comparison is meaningful only if the implementations still perform the intended
computation. In an audit of iterative networks, deployed
versions of Maze and DeepThinking ran without reporting
errors yet solved none of the mazes in their respective tests
(Kolawole et al., 2026). The authors detected divergence
by comparing early hidden states with a reference run.


For a recurrent Transformer, feeding both implementations
the same sequence of tokens prevents differences in earlier
predictions from changing later inputs. Comparing hidden
states at each pass then reveals where cached and uncached
runs first diverge. The tolerance must reflect numerical precision. For deliberately approximate compression, the effect on task quality also matters.


Stochastic initialization complicates this comparison. Huginn can initialize a token from fresh noise or the preceding
token’s final state (Geiping et al., 2025, Sec. 6.3). With
fresh noise, reusing a prefix can change which random
draws reach later tokens. In a study of Huginn-0125 on a
GH200, Lu et al. (2026a, Sec. 4.4) associate the noise with
the request seed, position, and channel. Repeated uncached
runs agree token for token on all 128 prompts. When the
cache supplies 496 of 512 prompt tokens, only 108 outputs



45

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



match the uncached run. The GPU processes a shorter suffix, which can change rounding even when each position
receives the same noise. Reproducing the comparison requires the initialization rule, assignment of random draws,
and prefill chunk size as well as the seed.


**Reproducing** **depth** **comparisons.** A fixed checkpoint
allows several inference policies to be compared without
retraining. [For example, the Huginn implementation (Geip-](https://github.com/seal-rg/recurrent-pretraining)
ing et al., 2025) exposes the pass count at inference, and the
[Ouro](https://ouro-llm.github.io/) checkpoints (Zhu et al., 2025) allow separate depth
sweeps for the base and reasoning models. Even with identical weights, a change in the prompt, tokenizer, or scoring
rule can alter which examples benefit from another pass.


Reproducing a speedup also requires matching how the
policy runs. In [Mixture-of-Recursions,](https://github.com/raymin0223/mixture_of_recursions) the router chooses
which tokens continue and the attention policy determines
which keys remain visible (Bae et al., 2025b). Even with
both choices fixed, the cost of gathering tokens and reading the cache can vary, [as the FlashLoop kernels illustrate](https://github.com/Superone77/FlashLoop)
(Yang & Liu, 2026). Replaying the same routes isolates
this cost. Repeating the evaluation with the router active
tests whether numerical differences also change which tokens continue.


Measuring how much work a system saves establishes
the budget available for harder inputs. Deciding where
to spend it requires predicting which problems the model
could solve with more time.


**9. Challenges and Future Directions**


Can a looped Transformer solve longer problems by repeating a procedure it learned on shorter ones? In the
state-tracking task of Section 4.4, the model must report
the final contents of five slots after a sequence of swaps.
For sequences of 20–40 swaps, allowing about 1.25 passes
per swap instead of one raised exact-match accuracy from
20.0% to 29.4%. For 40–80 swaps, the same model scored
at most 0.2% across the five budgets tested (Jung et al.,
2026, Table D.1).


Longer sequences introduce no new operation, but the
model may have to retain a value through many more updates before it needs that value again. A model that has yet
to complete the last few swaps may benefit from another
pass. One that has overwritten a value may need to reconstruct part of the sequence. The final score cannot distinguish these failures, yet the distinction matters for deciding
which inputs merit more computation.


**9.1. When does a learned operation generalize?**


**Finding and using intermediate results.** A swap can go
wrong because the model selects the wrong slots or because



it has already lost track of their contents. One way to separate these possibilities is to tell the model where to look
without telling it what it should find. In the expression tree
experiments of Section 4.4, directing attention to the correct operand positions raised accuracy from 10% to 63% on
trees of depth five. At depth eight, accuracy remained near
12% with or without that guidance (Guilhot et al., 2026).
Why might the correct positions cease to help?


Consider a model trained to evaluate ( _a_ + _b_ )( _c_ + _d_ ) by storing each sum at its plus sign. Suppose it gives the wrong
product even when the multiplication step can read only
those two positions. We could then supply the correct sums
at the same positions. If the model now succeeds, comparing each original sum immediately after addition and just
before multiplication could help distinguish a calculation
error from the loss of a correct value.


Even if a model retains a value, can it use that value in a
different calculation? One way to extend studies of state
tracking and permutation traversal (Jung et al., 2026; Sesodia et al., 2026) would be to exchange states between calculations. Suppose two calculations both yield seven. The
next instruction doubles that value in one calculation and
subtracts three in the other. If the instructions occupy separate positions, we can exchange the states that encode seven
while leaving the instructions intact. A transferable representation should preserve both answers, 14 and 4. Substituting a state that encodes eight should change them to 16
and 5.


A control would exchange states between computations
with identical next instructions. A failure even in this case
could mean that the intervention disrupted the state or that
it targeted the wrong pass. A failure confined to exchanges
across instructions would suggest that the model encodes a
value differently depending on how it will use it.


**Training for revision and retention.** A model may need
to retain one value while updating the rest of its state. TRM
keeps its current answer separate from the latent state it
uses for further computation (Jolicoeur-Martineau, 2025).
The experiments of Zhou et al. (2026b) suggest why this
separation can help. Freezing a state that already yields a
correct answer can deprive other positions of information
they need on later passes.


In the multiplication task, we could supply the first sum either before the model computes the second or just before it
multiplies them. Only the first condition requires it to retain
the value across a delay. Occasionally correcting the supplied sum during the delay would test whether the model
can revise a value it has learned to protect. With a nonzero
second sum and a reliable multiplication step, the product
distinguishes the original value from the correction.



46

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



**9.2. How much can a stopping policy gain?**


The same tension between preservation and revision arises
when a model chooses which prediction to return. If a later
pass only corrects errors, an early exit can save work but
cannot improve on the later prediction. If that pass also
introduces new errors, a policy that recognizes those cases
can in principle outperform either fixed exit.


**Limits** **of** **aggregate** **accuracy.** Huginn answered 27 of
128 ARC-Challenge questions correctly at pass 24 and 27
at pass 32 (Section 4.6). If the two sets of correct answers
were disjoint, a selector with access to the answer key could
solve 54 questions. In fact, the sets overlap on 24 questions
(Luo & Yu, 2026, Table 7), so even a perfect selector could
solve only 27 + 27 _−_ 24 = 30.


More generally, suppose we score both predictions on each
example as correct or incorrect and weight all examples
equally. Let _Cr_ and _Cs_ denote correct predictions at depths
_r_ _< s_, with accuracies _p_ = Pr( _Cr_ ) and _q_ = Pr( _Cs_ ). An oracle chooses a correct prediction whenever either exit supplies one (Lu et al., 2026c, Sec. 4.6, Eq. 13). Its gain over
always stopping at _r_ is the fraction of examples corrected
at _s_, _b_ = Pr( _¬Cr, Cs_ ). If only _p_ and _q_ are known, the
Fréchet–Hoeffding bounds (Lin et al., 2014, Eq. 1) give


max(0 _, q −_ _p_ ) _≤_ _b_ _≤_ min( _q,_ 1 _−_ _p_ ) _._ (24)


The more often the two exits get the same examples right,
the fewer mistakes the later exit can correct. Maximum
overlap gives the lower bound and minimum overlap the
upper bound.


To assess the benefit of selecting an exit for each input, a
natural baseline uses whichever fixed exit has higher accuracy overall. The oracle gains _p_ + _b −_ max( _p, q_ ) over this
baseline. By Equation (14), the gain equals the smaller of
the correction rate and the new-error rate.


Figure 12 shows why a net gain in accuracy can be misleading. In both panels, accuracy rises from 60% to 70%
between exits. In (a), the later exit corrects one mistake
and introduces none. A selector can save work but cannot
improve on 70%. In (b), the later exit corrects four mistakes and introduces three. Retaining the three earlier answers that would otherwise become incorrect lets the oracle
reach 100%.


The results on two-hop questions in Figure 10 are close to
the first pattern. Across five comparisons, accuracy rises
by 9.76–15.94 percentage points from one pass to three.
So few correct answers are lost that an oracle choosing between the two exits can gain only another 0.43–1.09 points
over three passes.


The overlap needed for this calculation is rarely apparent
from a benchmark score. All 20 checkpoint–benchmark



pairs in Figure 6 score lower at eight passes than at four.
The lower scores are compatible both with no corrections
and with many corrections offset by even more new errors. For binary outcomes, reporting the number of examples both exits solve would suffice to recover that count.
Repeated generations and category averages also require a
rule for pairing and weighting observations. Distributional
metrics such as Fréchet Inception Distance do not assign a
binary outcome to each example.


**Estimating the value of continuing.** To approach the oracle in practice, a controller has to anticipate the effect of
another pass from what it has seen so far. Even defining
that effect requires care when the model knows its budget
in advance. In LoopFormer, the planned depth can affect
the very first update (Section 3.2). Extending a short run
midway can then produce a different answer from a run
planned to be long from the outset. To measure the benefit
of continuing, both choices must start from the same state.


Let _Zr_ denote the information available at depth _r_, _Yt_ the
indicator of a correct answer at exit _t_, and ∆ _c_ the additional
cost of continuing to _s_ . If each unit of cost carries a penalty
_λ ≥_ 0, the expected advantage of continuing is



_Ys −_ _Yr −_ _λ_ ∆ _c | Zr_ = _z_



_._ (25)



]



_g_ ( _z_ ) = E




[



If costs add across inputs and the decision affects no other
prediction, continuing when _g_ ( _z_ ) _>_ 0 maximizes expected
reward after costs. The difficulty is predicting which errors
the model can correct. A model may be uncertain because
it has yet to find a fact in the prompt or because the prompt
omits that fact. A useful controller would distinguish these
cases from the sequence of states it has observed.


An alternative to estimating this gain directly is to predict
whether the current answer is correct. Mu et al. (2026,
Fig. 3 and Table 5) trained two controllers for a conventional 24-layer model. One predicted current correctness
and the other predicted the change in correctness under
a specified continuation policy. At single-query latencies
matched to within 2%, the first policy gave higher task accuracy in 21 of 33 comparisons, the second in 11, with one
tie. The comparisons span 16 combinations of task and random seed.


Estimating _g_ from ordinary deployment logs is particularly
difficult. For each input on which the model stopped, the
outcome of continuing is missing. One option is to run both
paths on held-out inputs. Another is to continue on a random sample of inputs that would otherwise have stopped.
Weighting these observations by the inverse of their sampling probabilities would estimate how often another pass
helps or hurts.



47

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



**(a) One correction, no new errors**



**(b) Four corrections, three new errors**



Item



Item



1 2 3 4 5 6 7 8 9 10



1 2 3 4 5 6 7 8 9 10



![](../images/source-p48-1.png)

Accuracy 60% _→_ 70% **Oracle accuracy 70%**



![](../images/source-p48-2.png)

Accuracy 60% _→_ 70% **Oracle accuracy 100%**



_Figure 12._ **The same gain in accuracy can conceal different numbers of corrections and new errors.** Each column is one item. Dots

denote correct predictions and crosses denote errors. The last row marks a correction (+), a new error ( _−_ ), or unchanged correctness
(=). An oracle keeps a correct prediction from either exit. In (a) it matches the later exit. In (b) it also preserves three earlier correct
answers. The correction rates _b_ = 0 _._ 1 and 0 _._ 4 attain the bounds in Equation (24).



**Interactions** **between** **exit** **decisions.** Early-exit classifiers can bound the risk of error when selecting a prediction (Jazbec et al., 2023; 2024). In recurrent generation,
the decision at one position can also affect other positions
and requests. A later token may need an updated version of
a state that already yielded a correct answer (Section 4.6).
An extra pass can fill an idle slot in a batch or delay every
request in it.


Consider a prompt that states a fact and later asks about it.
Vary the depth at the fact and at the question independently,
using two depths at each position. Comparing all four combinations would show whether more work on the question
can compensate for an early exit at the fact. A decoder that
can revisit the earlier position would also let us measure the
cost of recovering the missing state.


**9.3. How should training and inference budgets be**
**coupled?**


The same model may have time for only a few passes in an
interactive service and many more when processing documents overnight. A controller can choose the depth of each
prediction, but training determines which depths offer useful predictions in the first place. How should a model learn
to make accurate early predictions while retaining the ability to improve them?


**Training** **for** **a** **mix** **of** **requests.** Two training decisions
affect that balance. One is when to introduce a range of
depths (Piterbarg et al., 2026). Training first on short runs
rewards the model for making useful predictions early. The
other is how far to propagate gradients through the recurrent block (Xiong et al., 2026). Truncating backpropagation can prevent the final loss from rewarding an early update whose benefit appears several passes later. Varying
both schedules at fixed pretraining cost would test when
better early predictions come at the expense of later ones.


Training a separate model for each workload avoids this



compromise but requires more storage. A single model
running at variable depth can leave processors idle as requests finish at different times. Comparing these alternatives requires specifying the mix of requests and how many
requests will share the cost of training.


**Reinvesting** **parameter** **savings.** Sharing weights also
frees space for other parameters. At similar parameter
and computation budgets, adding experts or redistributing
capacity between depth and width yields nearly identical
mean validation losses. The preferred design varies across
datasets (Bai et al., 2026). Other uses of the available space
include enlarging the input encoder or learning a small correction for each pass (Bae et al., 2025a). These choices
affect how much training data each parameter sees. The
encoder processes every input, an expert processes only tokens routed to it, and a late correction applies only to tokens
that reach that pass.


In sparse models, the amount of training each expert receives also depends on how often the routers select it across
passes. In MiMiMo, a separate router selects experts on
each pass (Zeng et al., 2026b). The two passes effectively
have separate pools if no expert used on the first pass is
ever used on the second. Even when the pools overlap, an
individual token may visit entirely different experts.


Some tokens will revisit an expert simply because that expert is popular. Shuffling second-pass assignments among
tokens within each layer and sequence would preserve expert frequencies and give the overlap expected from random pairing.


Even overlap above this baseline could arise because both
routers respond to the same feature of a token. To test
whether reusing an expert actually improves prediction,
one could exchange second-pass assignments between tokens with similar router scores. Some exchanges would
preserve the overlap between passes, while others would
reduce it. Both would keep the load on each expert fixed.



48

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



Matching the change in router scores across the two groups
would help distinguish the effect of reuse from the cost of
choosing a less preferred expert.


**9.4. When should the model seek more evidence?**


Changing the number of passes or the choice of experts affects how a model interprets the evidence it has. In an interactive setting, the model may also be able to gather more evidence. A model examining a partly occluded scene could
run another pass over the image or request a view from
another angle. If the relevant detail is visible but hard to
recognize, more computation may suffice. If it is hidden, a
new view could reveal it. The model has to choose before
it sees the second view.


**Additional views or additional depth.** To separate these
cases, an experiment could pair each initial image with
three alternative views. One would repeat the visible information, another would reveal the answer directly, and
a third would supply a clue that requires both views to interpret. Varying encoder depth for each pair would show
when a model needs additional computation to use the new
evidence.


A policy trained to choose among answering, running another pass, and requesting a new image may rely on how
much of the scene is occluded. Changing the relation between occlusion and the usefulness of a second view at test
time would reveal that reliance. Varying whether the visual encoder sees the question, as in Section 7.1, could test
whether the model can identify the particular information it
lacks (Hu & Zhang, 2026; Ye et al., 2026b).


**The** **cost** **of** **delayed** **action.** For a robot, a more accurate action may arrive too late. Suppose two controllers
see the same frame at time _t_ . The shallow controller takes
_dr_ seconds to choose an action and the deeper one takes
_ds_ seconds, with _dr_ _<_ _ds_ for depths _r_ _<_ _s_ . A third condition would delay the shallow controller’s action until _t_ + _ds_ .
Comparing both controllers at this common execution time
measures the benefit of greater depth at a fixed delay. Comparing the shallow controller with and without the delay
measures the cost of waiting.


Such a test would extend existing comparisons of recurrent
action heads (Tur et al., 2026). In a simulator, the policies could start from identical states, face the same external
disturbances, and execute action sequences of equal length.
Once their actions diverge, they receive different observations. Success over the full episode then captures the consequences of that divergence. Repeating the experiment at
different scene speeds would reveal when the cost of acting
on stale evidence outweighs the gain in prediction quality.



**Feedback** **through** **a** **generative** **trajectory.** In a robot,
an action changes the scene the model will see next. A
similar dependence arises in image generation, where each
denoising step produces the input to the next. To track its
effect, two runs could start with the same noisy image and
differ only in the number of passes at one step. Comparing the immediate predictions and then the final images
would show how much of the change survives sampling.
In a stochastic sampler, using the same later noise draws reduces the variance of paired differences when the outcomes
are positively correlated. Moving a pass from a later step
to an earlier one would test the allocation of a fixed budget.


The effect may also depend on what the evaluation rewards.
In Figure 7, lower Fréchet Inception Distance sometimes
coincides with lower recall (Wang et al., 2026g). Improving the quality of individual images may favor typical examples at the expense of rare combinations of attributes.
With the distribution of requested classes held fixed, comparing the effects of depth on common and rare combinations could reveal which images become less frequent.


**9.5. Reliability across exits**


**How safety varies with depth.** An average improvement
in quality may hide failures on particular inputs or at particular exits. In language generation, one concern is whether
safeguards learned at the final exit also apply at earlier exits. On 330 HEx-PHI prompts, an automated judge rates
Ouro’s responses as less harmful at greater depths (Zhu
et al., 2025, Sec. 7.1 and Fig. 8). The base and Thinking
variants use different decoding settings and output limits,
so the trend is clearest within each variant. On adversarially modified prompts, Wang et al. (2026d, Fig. 3) report
higher attack success at an intermediate exit than at the final
exit for some policies on Ouro-2.6B. Evaluating all exits on
the same requests with the same scoring rule would show
which inputs account for the differences.


The information needed to recognize a harmful request may
become available before the model gives a reliable refusal.
On a tuned Ouro-2.6B-Thinking checkpoint, a linear score
distinguishes harmful from benign prompts at the first readout with a cross-validated area under the ROC curve of
0.781 (Wang, 2026). The output head’s preference for refusal tokens continues to change across readouts. The implementation computes all four passes even when evaluating the first readout, leaving any potential time savings unmeasured.


Changing where a model receives supervision can also
affect its responses to benign requests. Two low-rank
adapters for Ouro-1.4B use the same refusal data and training schedule (Azizi et al., 2026a, Sec. 7 and Table 15).
At the first exit, the model refuses 89.9% of benign requests with supervision at the final pass and 54.9% when



49

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



the supervised depth is sampled uniformly for each example. Both rates average three runs after filtering for text
quality. The filter retains different subsets of requests for
the two adapters.


Scoring every response on the same set of requests would
distinguish inappropriate compliance, unnecessary refusal,
and unintelligible text. The choice of exit can introduce
another source of error. A policy may select an exit disproportionately often on requests it handles poorly, and it can
change depths within a response.


**Replaying** **exit** **decisions.** Small numerical changes due
to precision, batching, or cache layout can push a gate score
across its threshold. To locate the first discrepancy between
runs, one can compare states and gate scores with the tokens and exits fixed. Letting the gate choose the exit while
keeping the tokens fixed reveals the first change in depth.
Free generation with paired random draws can then reveal
the effect on the response.


The cache discrepancies in Table 12 and the deployment
failures studied by Kolawole et al. (2026) motivate releasing reference inputs, predictions, exit decisions, and numerical tolerances alongside model weights. Reference cases
would help detect a change in an implementation. Estimating how often users would encounter the resulting errors
requires a separate sample from the intended workload.


**9.6. Limits of the available evidence**


Many of these questions require knowing how the same input fares at different depths. Published results often permit only part of that comparison. In visual question answering, the scores in Section 7.5 support comparisons at
a common budget but do not reveal which individual questions benefit from depth. The records in Section 8.2 include paired predictions, but the answer choices are fixed
and the records contain no timings. Extending the comparison to free generation would require complete responses to
the same prompts and the time each policy took to produce
them.


Even a complete record of one run leaves open how reliably training produces the observed behavior. Evaluating
a single checkpoint at several depths isolates the effect of
changing its inference budget, as in Figures 6, 7, and 9. Repeating this procedure across tasks reveals how the value of
depth varies with the input. To establish whether a training
objective reliably improves the use of depth, the comparison must also span independently trained models.



**10. Conclusion**


Early work on looped Transformers asked whether a small
set of shared layers could match a deeper network with independent weights. As the emphasis shifted from parameter efficiency to inference-time scaling, the comparison
changed. Once the weights are fixed, what can a model
accomplish by running the same layers again?


Varying the length of a problem independently of the number of passes helps separate two possible gains. In camera pose estimation, a model learned to combine rotations
along paths longer than those seen in training. Extra passes
also helped when a single view already overlapped every
other view. Likewise, a question answering model benefited from more passes even when the question named the
entity that the first lookup would have identified. In both
tasks, extra passes may help refine an estimate even when
the model has no further relations to compose.


The distinction between composing operations and refining an estimate matters for training. In image reconstruction, supervising successive estimates helped preserve image quality over a wider range of depths. In a graph task
where evidence could move only one edge per pass, requiring a prediction before the evidence could arrive impaired
generalization to longer paths. The usefulness of an intermediate state depends as much on what the next pass can
do with it as on the answer it gives immediately.


When several depths give useful predictions, how much
does a model gain by choosing a depth for each input? Our
two reanalyses show why the answer is sensitive to how
we measure accuracy and cost. In visual question answering, a schedule fitted retrospectively by benchmark came
close to the adaptive policy when each benchmark counted
equally toward accuracy. The gap widened when each question counted equally. On two-hop text questions, allocating
extra passes by confidence lost much of its advantage over
prioritizing short questions when the model had to repeat
its first pass.


Even a carefully matched budget for a single prediction
may give a misleading picture of the cost of a complete
task. A software agent can spend more computation per token yet finish in fewer interactions. A robot can lose the
benefit of a better prediction if the scene changes while it
waits. Measuring both the outcome and the time to achieve
it makes it possible to compare another pass with gathering
new evidence or acting on the current estimate.



50

**References**



**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**


Banino, A., Balaguer, J., and Blundell, C. PonderNet:



Adith, A. VeloLoop: Mixture-of-Loops Observation

Encoders for Flow-Matching Manipulation Policies.
[arXiv:2611.39287v1, 2026.](https://arxiv.org/abs/2611.39287v1)


Ai, J., Han, P., Song, Y., and Yue, Z. Depth through

recurrence: Looped transformers for flow-matching
TTS. [arXiv:2609.29768v2, 2026.](https://arxiv.org/abs/2609.29768v2)


An, J., Luo, M., and Grauman, K. Thinking Deeper, Not

Longer: Adaptive Looped Latent Reasoning for Video.
[arXiv:2611.40542v1, 2026a.](https://arxiv.org/abs/2611.40542v1)


An, X., Jiao, Z., and Chen, A. loopxDINO: Dense Visual

Prediction via Iterative Latent Reasoning.
[arXiv:2611.29180v2, 2026b.](https://arxiv.org/abs/2611.29180v2)


Azizi, S., Baghaei Potraghloo, E., Fayyazi, A., Shokoufa,

S., and Pedram, M. Running Fewer Loops Removes
Refusal Behaviour in Recurrent-Depth Language
Models. [arXiv:2610.15218v1, 2026a.](https://arxiv.org/abs/2610.15218v1)


Azizi, S., Baghaei Potraghloo, E., and Pedram, M. Looped

Language Models: A Survey and Meta-Analysis of
Recurrent-Depth Transformers. [Preprints.org,](https://www.preprints.org/manuscript/202610.1404/v1)
[202610.1404v1, 2026b.](https://www.preprints.org/manuscript/202610.1404/v1)


Back de Luca, A. and Fountoulakis, K. Simulation of

Graph Algorithms with Looped Transformers. In
_[Proceedings of the 41st International Conference on](https://proceedings.mlr.press/v235/back-de-luca24a.html)_
_[Machine Learning](https://proceedings.mlr.press/v235/back-de-luca24a.html)_, volume 235 of _Proceedings of_
_Machine Learning Research_, pp. 2319–2363, 2024.
[arXiv:2402.01107v3.](https://arxiv.org/abs/2402.01107v3)


Bae, S., Fisch, A., Harutyunyan, H., Ji, Z., Kim, S., and

Schuster, T. Relaxed Recursive Transformers: Effective
Parameter Sharing with Layer-wise LoRA. In
_[International Conference on Learning Representations](https://proceedings.iclr.cc/paper_files/paper/2025/hash/54d6a55225cebbdc16fbb0e45c5bdf2b-Abstract-Conference.html)_,
pp. 34282–34327, 2025a. [arXiv:2410.20672v3.](https://arxiv.org/abs/2410.20672v3)


Bae, S., Kim, Y., Bayat, R., Kim, S., Ha, J., Schuster, T.,

Fisch, A., Harutyunyan, H., Ji, Z., Courville, A., and
Yun, S.-Y. Mixture-of-Recursions: Learning Dynamic

Recursive Depths for Adaptive Token-Level
Computation. In _[Advances in Neural Information](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8b08bbf8b420faa6eeb4020720582ec7-Abstract-Conference.html)_
_[Processing Systems](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8b08bbf8b420faa6eeb4020720582ec7-Abstract-Conference.html)_, volume 38, pp. 96572–96617,
2025b. [arXiv:2507.10524v3.](https://arxiv.org/abs/2507.10524v3)


Bai, S., Kolter, J. Z., and Koltun, V. Deep Equilibrium

Models. In _[Advances in Neural Information Processing](https://proceedings.neurips.cc/paper_files/paper/2019/hash/01386bd6d8e091c2ab4c7c7de644d37b-Abstract.html)_
_[Systems](https://proceedings.neurips.cc/paper_files/paper/2019/hash/01386bd6d8e091c2ab4c7c7de644d37b-Abstract.html)_, volume 32, pp. 690–701, 2019.
[arXiv:1909.01377v2.](https://arxiv.org/abs/1909.01377v2)


Bai, S., Qin, J., Liu, H., Wang, X., Tan, J., Li, J., Zhang,

H., Lu, Y., Zhang, J., Zhang, K., Xie, Y., and Cai, X.
Scaling Looped MoE Language Models under Matched
Budgets: Information Flow and Parameter Allocation.
[arXiv:2611.34276v2, 2026.](https://arxiv.org/abs/2611.34276v2)



Learning to Ponder. [arXiv:2107.05407v2, 2021.](https://arxiv.org/abs/2107.05407v2)


Blayney, H., Arroyo, Á., Obando-Ceron, J., Castro, P. S.,

Courville, A., Bronstein, M., and Dong, X. A
Mechanistic Analysis of Looped Reasoning Language
Models. In _[Conference on Neural Information](https://neurips.cc/virtual/2026/loc/sydney/poster/153805)_
_[Processing Systems](https://neurips.cc/virtual/2026/loc/sydney/poster/153805)_, 2026. [arXiv:2604.11791v2.](https://arxiv.org/abs/2604.11791v2)


Bulat, A., Ouali, Y., and Tzimiropoulos, G. One Block,

Multiple Depths: Recurrent Vision Transformers with
Depth-Programmed Experts.
[arXiv:2610.12448v1, 2026.](https://arxiv.org/abs/2610.12448v1)


Burzio, A., Fischer, T., Elflein, S., Zhou, Q., de Lutio, R.,

Ren, J., Huang, J., Huang, S., Pollefeys, M., Leal-Taixé,
L., Gojcic, Z., and Turki, H. Déjà View: Looping
Transformers for Multi-View 3D Reconstruction. In
_[Conference on Neural Information Processing Systems](https://neurips.cc/virtual/2026/loc/sydney/poster/154303)_,
2026. [arXiv:2605.30215v3.](https://arxiv.org/abs/2605.30215v3)


Byra, M., Olszowiec, P., Stefanski, G., Gruszczynski, G.,

and Presta, A. Investigating Single-Block Recurrence in
Vision Transformers for Image Recognition.
[arXiv:2605.10661v2, 2026.](https://arxiv.org/abs/2605.10661v2)


Chen, B., Li, X., Liang, Y., Shi, Z., and Song, Z.

Bypassing the Exponential Dependency: Looped
Transformers Efficiently Learn In-context by Multi-step
Gradient Descent. In _[Proceedings of the 28th](https://proceedings.mlr.press/v258/chen25i.html)_
_[International Conference on Artificial Intelligence and](https://proceedings.mlr.press/v258/chen25i.html)_
_[Statistics](https://proceedings.mlr.press/v258/chen25i.html)_, volume 258 of _Proceedings of Machine_
_Learning Research_, pp. 4447–4455, 2025.


Chen, H.-H. Thinking Deeper, Not Longer:

Memory-Efficient Latent Chain-of-Thought with
Depth-Recurrent Transformers for Compositional
Generalization. [arXiv:2603.21676v3, 2026.](https://arxiv.org/abs/2603.21676v3)


Chen, L., Li, J., Liang, C., Lao, N., and Liu, Q.

Training-Free Looped Transformers.
[arXiv:2605.23872v1, 2026a.](https://arxiv.org/abs/2605.23872v1)


Chen, P., Hong, L., Liu, X., Huang, H., Lin, Z., Chen, J.,

Fan, Y., Jiang, J., and Li, Y. Scaling RNA Foundation
Models through Iterative Refinement.
[arXiv:2610.13106v1, 2026b.](https://arxiv.org/abs/2610.13106v1)


Chen, X., Zhao, A., Xia, H., Lu, X., Wang, H., Chen, Y.,

Zhang, W., Wang, J., Li, W., and Shen, X. Reasoning
Beyond Language: A Comprehensive Survey on Latent
Chain-of-Thought Reasoning. In _[Findings of the](https://aclanthology.org/2026.findings-emnlp.55/)_
_[Association for Computational Linguistics:](https://aclanthology.org/2026.findings-emnlp.55/)_ _EMNLP_
_[2026](https://aclanthology.org/2026.findings-emnlp.55/)_, pp. 1125–1143, 2026c. [arXiv:2505.16782v3.](https://arxiv.org/abs/2505.16782v3)


Chen, Z., Zou, Z., Sun, X., Liu, L., Zhang, D., and Su, Z.

Looped Foundation Transformer for Video Geometry.
[arXiv:2612.12494v1, 2026d.](https://arxiv.org/abs/2612.12494v1)



51

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



Chng, Y. X., Chen, T., Tong, W., Diao, H., Cai, Z., Yang,

L., Liu, Z., Lu, L., Lin, D., and Huang, G. Looped
Diffusion Transformer. [arXiv:2609.40305v1, 2026.](https://arxiv.org/abs/2609.40305v1)


Conchello Vendrell, V., Padrés Masdemont, A., Grillo, N.,

Ros-Giralt, J., Behboodi, A., and Massoli, F. V.
Memory-Efficient Looped Transformer: Decoupling
Compute from Memory in Looped Language Models.
[arXiv:2605.07721v3, 2026.](https://arxiv.org/abs/2605.07721v3)


Csordás, R., Irie, K., Schmidhuber, J., Potts, C., and

Manning, C. D. MoEUT: Mixture-of-Experts Universal
Transformers. In _[Advances in Neural Information](https://proceedings.neurips.cc/paper_files/paper/2024/hash/321387ba926b8e58d3591c0aeb52ffc2-Abstract-Conference.html)_
_[Processing Systems](https://proceedings.neurips.cc/paper_files/paper/2024/hash/321387ba926b8e58d3591c0aeb52ffc2-Abstract-Conference.html)_, volume 37, pp. 28589–28614,
2024. [arXiv:2405.16039v2.](https://arxiv.org/abs/2405.16039v2)


Dabre, R. and Fujita, A. Recurrent Stacking of Layers for

Compact Neural Machine Translation Models. In
_[Proceedings of the AAAI Conference on Artificial](https://ojs.aaai.org/index.php/AAAI/article/view/4590)_
_[Intelligence](https://ojs.aaai.org/index.php/AAAI/article/view/4590)_, volume 33, pp. 6292–6299, 2019.


Dao, A., Liu, X., Yu, H., Chan Santiago, J. A., and Shang,

Y. LoopedWAM: Looped World Action Models for

Elastic Inference. [arXiv:2611.25595v3, 2026.](https://arxiv.org/abs/2611.25595v3)


Dehghani, M., Gouws, S., Vinyals, O., Uszkoreit, J., and

Kaiser, Ł. Universal Transformers. In _[International](https://iclr.cc/virtual/2019/poster/1068)_
_[Conference on Learning Representations](https://iclr.cc/virtual/2019/poster/1068)_, pp.
4274–4296, 2019. [arXiv:1807.03819v3.](https://arxiv.org/abs/1807.03819v3)


Fan, Y., Du, Y., Ramchandran, K., and Lee, K. Looped

Transformers for Length Generalization. In
_[International Conference on Learning Representations](https://proceedings.iclr.cc/paper_files/paper/2025/hash/25cc3adf8c85f7c70989cb8a97a691a7-Abstract-Conference.html)_,
pp. 14502–14520, 2025. [arXiv:2409.15647v5.](https://arxiv.org/abs/2409.15647v5)


Fan, Y., Svete, A., and Lee, K. Bridging the Gap Between

Latent and Explicit Reasoning with Looped
Transformers. [arXiv:2606.31779v2, 2026.](https://arxiv.org/abs/2606.31779v2)


Fu, T., You, Y., Chen, Z., Dai, G., Yang, H., and Wang, Y.

Think-at-Hard: Dynamic Looped Transformers for
Improved Reasoning. In _[Proceedings of the 43rd](https://proceedings.mlr.press/v306/fu26t.html)_
_[International Conference on Machine Learning](https://proceedings.mlr.press/v306/fu26t.html)_, volume
306 of _Proceedings of Machine Learning Research_, pp.
32129–32154, 2026.


Gatmiry, K., Saunshi, N., Reddi, S. J., Jegelka, S., and

Kumar, S. Can Looped Transformers Learn to
Implement Multi-step Gradient Descent for In-context
Learning? In _[Proceedings of the 41st International](https://proceedings.mlr.press/v235/gatmiry24b.html)_
_[Conference on Machine Learning](https://proceedings.mlr.press/v235/gatmiry24b.html)_, volume 235 of
_Proceedings of Machine Learning Research_, pp.
15130–15152, 2024. [arXiv:2410.08292v1.](https://arxiv.org/abs/2410.08292v1)


Geiping, J., McLeish, S., Jain, N., Kirchenbauer, J., Singh,

S., Bartoldson, B. R., Kailkhura, B., Bhatele, A., and
Goldstein, T. Scaling up Test-Time Compute with
Latent Reasoning: A Recurrent Depth Approach. In



_[Advances in Neural Information Processing Systems](https://proceedings.neurips.cc/paper_files/paper/2025/hash/3b01972cf31e6fa0fe29e4b8b5c2a0a1-Abstract-Conference.html)_,
volume 38, pp. 41340–41391, 2025.
[arXiv:2502.05171v2.](https://arxiv.org/abs/2502.05171v2)


Giannou, A., Rajput, S., Sohn, J.-y., Lee, K., Lee, J. D.,

and Papailiopoulos, D. Looped Transformers as
Programmable Computers. In _[Proceedings of the 40th](https://proceedings.mlr.press/v202/giannou23a.html)_
_[International Conference on Machine Learning](https://proceedings.mlr.press/v202/giannou23a.html)_, volume
202 of _Proceedings of Machine Learning Research_, pp.
11398–11442, 2023. [arXiv:2301.13196v1.](https://arxiv.org/abs/2301.13196v1)


Goyal, S., Agrawal, S., Anil, G. G., Jain, P., Paul, S., and

Kusupati, A. ELT: Elastic Looped Transformers for
Visual Generation. In _[Computer Vision – ECCV 2026](https://link.springer.com/chapter/10.1007/978-3-032-37324-3_17)_,
volume 17056 of _Lecture Notes in Computer Science_,
pp. 308–326, 2026. [arXiv:2604.09168v3.](https://arxiv.org/abs/2604.09168v3)


Grau García, G., Padrés Masdemont, A., Grillo, N.,

Ros-Giralt, J., Behboodi, A., and Conchello Vendrell, V.
From Chain-of-Thought to Loops: Non-Autoregressive
Latent Reasoning via Looped Transformers.
[arXiv:2610.11472v1, 2026.](https://arxiv.org/abs/2610.11472v1)


Graves, A. Adaptive Computation Time for Recurrent

Neural Networks. [arXiv:1603.08983v6, 2016.](https://arxiv.org/abs/1603.08983v6)


Gu, J., Wang, C., and Zhao, J. Levenshtein Transformer.

In _[Advances in Neural Information Processing Systems](https://proceedings.neurips.cc/paper_files/paper/2019/hash/675f9820626f5bc0afb47b57890b466e-Abstract.html)_,
volume 32, pp. 11149–11159, 2019.
[arXiv:1905.11006v2.](https://arxiv.org/abs/1905.11006v2)


Guilhot, Q., Blayney, H., and Dong, X. Depth Is Not

Enough: Compositional Generalization in Looped
Transformers. [arXiv:2612.12889v1, 2026.](https://arxiv.org/abs/2612.12889v1)


Gülbahar, S., Edman, L., and Fraser, A. Squeezing More

from Limited Data with Recursive Transformers.
[arXiv:2608.26973v1, 2026.](https://arxiv.org/abs/2608.26973v1)


Hao, C., Yue, W., Wu, Y., Gao, B., Lai, T., Wang, M., Ni,

Y., Du, H., and Li, Y. Depth as a Candidate Source:

Portfolio Allocation for Recurrent Test-Time Scaling in
Large Language Models. [arXiv:2611.12293v1, 2026.](https://arxiv.org/abs/2611.12293v1)


Hao, S., Sukhbaatar, S., Su, D., Li, X., Hu, Z., Weston, J.,

and Tian, Y. Training Large Language Models to
Reason in a Continuous Latent Space. In _[Conference on](https://proceedings.colm.cc/paper_files/paper/2025/hash/ed032b08a8822c3635cdcd961012ce60-Abstract-Conference.html)_
_[Language Models](https://proceedings.colm.cc/paper_files/paper/2025/hash/ed032b08a8822c3635cdcd961012ce60-Abstract-Conference.html)_, 2025. [arXiv:2412.06769v4.](https://arxiv.org/abs/2412.06769v4)


He, Y., Han, B., Yu, A., Huang, Y., Zhang, X., Wang, B.,

and Zhang, S. MixLoop: Mixed-Depth Serving of
Looped Language Models via Model-System
Co-Design. [arXiv:2612.15467v1, 2026a.](https://arxiv.org/abs/2612.15467v1)


He, Y., Xie, Y., Zheng, Y., Gao, Y., Wang, L., Hsu, Y.-C.,

Wang, Y., Lu, M., Li, D., and Huang, X. One Block Is
Enough: LoopMR for Accelerated MRI Reconstruction.
[arXiv:2611.14947v2, 2026b.](https://arxiv.org/abs/2611.14947v2)



52

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



Ho, X., Duong Nguyen, A.-K., Sugawara, S., and Aizawa,

A. Constructing A Multi-hop QA Dataset for
Comprehensive Evaluation of Reasoning Steps. In
_[Proceedings of the 28th International Conference on](https://aclanthology.org/2020.coling-main.580/)_
_[Computational Linguistics](https://aclanthology.org/2020.coling-main.580/)_, pp. 6609–6625, 2020.


Howlader, K., Roy, T., Islam, M. T., and Le, W. bioMoR:

Biology-Guided Mixture-of-Recursions for Effective
Genomic Learning. [arXiv:2608.06727v2, 2026.](https://arxiv.org/abs/2608.06727v2)


Hu, Z. and Zhang, Y. When Does Reusing Layers Help

Multimodal Embeddings? [arXiv:2611.19827v1, 2026.](https://arxiv.org/abs/2611.19827v1)


Huang, B., Shi, C., Chen, J., Wen, S., Liu, Z., Xing, E.,

and Ma, X. Towards Looped Models Done Right, Part I:
Topology, Input Injection, Recurrent-State Design.
[arXiv:2610.23036v1, 2026a.](https://arxiv.org/abs/2610.23036v1)


Huang, W., Liu, Z., Zhang, Y., Chao, F., Zheng, X., and

Cao, L. LoopZip: Visual Token Compression for
Efficient Looped Vision-Language Models.
[arXiv:2611.22728v3, 2026b.](https://arxiv.org/abs/2611.22728v3)


Jaegle, A., Gimeno, F., Brock, A., Zisserman, A., Vinyals,

O., and Carreira, J. Perceiver: General Perception with
Iterative Attention. In _[Proceedings of the 38th](https://proceedings.mlr.press/v139/jaegle21a/jaegle21a.pdf)_
_[International Conference on Machine Learning](https://proceedings.mlr.press/v139/jaegle21a/jaegle21a.pdf)_, volume
139 of _Proceedings of Machine Learning Research_, pp.
4651–4664, 2021.


Jazbec, M., Allingham, J. U., Zhang, D., and Nalisnick, E.

Towards Anytime Classification in Early-Exit
Architectures by Enforcing Conditional Monotonicity.
In _[Advances in Neural Information Processing Systems](https://proceedings.neurips.cc/paper_files/paper/2023/hash/af2d9fb5bcee19ef2dfa70d843520c97-Abstract-Conference.html)_,
volume 36, pp. 56138–56168, 2023.


Jazbec, M., Timans, A., Hadži Veljković, T., Sakmann, K.,

Zhang, D., Naesseth, C. A., and Nalisnick, E. Fast yet
Safe: Early-Exiting with Risk Control. In _[Advances in](https://proceedings.neurips.cc/paper_files/paper/2024/hash/ea5a63f7ddb82e58623693fd1f4933f7-Abstract-Conference.html)_
_[Neural Information Processing Systems](https://proceedings.neurips.cc/paper_files/paper/2024/hash/ea5a63f7ddb82e58623693fd1f4933f7-Abstract-Conference.html)_, volume 37, pp.
129825–129854, 2024.


Jeddi, A., Ciccone, M., and Taati, B. LoopFormer:

Elastic-Depth Looped Transformers for Latent
Reasoning via Shortcut Modulation. In _[International](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4edfc7fb472789e31de455f8735ecbc3-Abstract-Conference.html)_
_[Conference on Learning Representations](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4edfc7fb472789e31de455f8735ecbc3-Abstract-Conference.html)_, pp.
47529–47546, 2026. [arXiv:2602.11451v1.](https://arxiv.org/abs/2602.11451v1)


Jha, S., Liao, Q., Vernon, R., Chandar, S., and Fournier, Q.

recAMPLIFY: Large-Scale Pretraining of Recursive
Protein Language Models. [arXiv:2610.26747v1, 2026.](https://arxiv.org/abs/2610.26747v1)


Jolicoeur-Martineau, A. Less is More: Recursive

Reasoning with Tiny Networks.
[arXiv:2510.04871v1, 2025.](https://arxiv.org/abs/2510.04871v1)


Jung, Y., Jung, S., Koh, L. N., and Choi, Y. What Makes

Recurrence Generalize Across Lengths?
[arXiv:2611.29171v1, 2026.](https://arxiv.org/abs/2611.29171v1)



Kaloga, Y., Kumar, S., Sheikh, S. A., Khalil, D., Motlicek,

P., and Kodrasi, I. Test-Time Compute Scaling for ASR
with Depth-Conditioned Looped Transformers.
[arXiv:2606.04678v2, 2026.](https://arxiv.org/abs/2606.04678v2)


Kim, H., Lee, J., Cho, S., Han, D., Han, I., and Kim, S.

ResidualQuant: KV Cache Quantization for Looped
Transformers with 2-Bit Residuals.
[arXiv:2610.10381v2, 2026a.](https://arxiv.org/abs/2610.10381v2)


Kim, J., Odyurt, U., and Yousefzadeh, A. MergeOver:

Post-Training Token Merging for Recursive Vision
Transformers. [arXiv:2608.13141v1, 2026b.](https://arxiv.org/abs/2608.13141v1)


Knupp, J., Metzen, J. H., Bohn, J., Groh, G., and Kersting,

K. Depth-Recurrent Attention Mixture (Dreamer):
Giving Latent Reasoning the Attention it Deserves. In
_[Conference on Neural Information Processing Systems](https://neurips.cc/virtual/2026/poster/150663)_,
2026. [arXiv:2601.21582v2.](https://arxiv.org/abs/2601.21582v2)


Kolawole, S., Jim, P., Busoye, O. M., and Smith, V.

Intelligence per Iteration: Auditing the Inference Cost
of Looped Models on Edge Devices.
[arXiv:2611.39471v2, 2026.](https://arxiv.org/abs/2611.39471v2)


Labovich, A. Stability and Generalization in Looped

Transformers. In _[Conference on Neural Information](https://neurips.cc/virtual/2026/loc/sydney/poster/154011)_
_[Processing Systems](https://neurips.cc/virtual/2026/loc/sydney/poster/154011)_, 2026. [arXiv:2604.15259v3.](https://arxiv.org/abs/2604.15259v3)


Lan, Z., Chen, M., Goodman, S., Gimpel, K., Sharma, P.,

and Soricut, R. ALBERT: A Lite BERT for
Self-supervised Learning of Language Representations.
In _[International Conference on Learning](https://iclr.cc/virtual_2020/poster_H1eA7AEtvS.html)_
_[Representations](https://iclr.cc/virtual_2020/poster_H1eA7AEtvS.html)_, pp. 11574–11590, 2020.
[arXiv:1909.11942v6.](https://arxiv.org/abs/1909.11942v6)


Le, M., Doan, T. G., Dao, B.-N., Xuan, M. C., Nguyen,

B. A., Long, P. C., Nguyen, H. H., Tran, Q., Dao, Q.,
Liu, Y., Metaxas, D. N., Chen, J., Lin, Y. C., and Van,
L. N. Looped Transformers: Architecture, Training, and
Inference. [arXiv:2611.35712v2, 2026.](https://arxiv.org/abs/2611.35712v2)


Lee, S. I. and Park, J. Soft Mixture-of-Recursions: Going

Deeper with Recursive Vision Transformers.
[arXiv:2607.00774v2, 2026.](https://arxiv.org/abs/2607.00774v2)


Lee Seung-woo and Qi, B. AdaLoop: Adaptive-Depth

Latent Reasoning for Audio Language Models.
[arXiv:2610.06949v1, 2026.](https://arxiv.org/abs/2610.06949v1)


Li, H., Li, P., Cao, M., Wang, X., Shen, L., Li, D., and Yin,

L. dLoop: Looped Diffusion Language Models via
Recurrent Latent Refinement.
[arXiv:2611.26275v1, 2026a.](https://arxiv.org/abs/2611.26275v1)


Li, P., Muhtar, D., He, D., Su, G., Yin, L., and Liu, S.

Scaling to Tens of Thousands of Test-Time Iterations
with Loop-Native Attention Residuals.
[arXiv:2610.11570v2, 2026b.](https://arxiv.org/abs/2610.11570v2)



53

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



Li, R. and Lu, D. PackLoop: Row-Packed

Self-Speculative Decoding for Looped Language
Models under Concurrency. [arXiv:2611.30205v1, 2026.](https://arxiv.org/abs/2611.30205v1)


Lin, G. D., Dou, X., Kuriki, S., and Huang, J.-S. Recent

developments on the construction of bivariate
distributions with fixed marginals. _[Journal of Statistical](https://link.springer.com/article/10.1186/2195-5832-1-14)_
_[Distributions and Applications](https://link.springer.com/article/10.1186/2195-5832-1-14)_, 1:14, 2014.


Liu, C., Zhang, Y., He, Y., Ma, Y., Rao, A., and Jin, Y.

LoopHR: Efficient High-Resolution Image Generation
via Detail-Aware Loop Allocation.
[arXiv:2612.09152v1, 2026.](https://arxiv.org/abs/2612.09152v1)


Lu, D., Li, R., Ni, Z., Tang, Y., Kong, X., Yang, J., Guo, J.,

and Gao, L. What Sets the Serving Speed of Looped
Language Models? Measurements and Optimizations
Graded by Exactness. [arXiv:2611.05150v1, 2026a.](https://arxiv.org/abs/2611.05150v1)


Lu, D., Ni, Z., and Li, R. ScaleRLT: Exact

Log-Probabilities and Fast Deferred Rollouts for
Reinforcement Learning on Looped Transformers.
[arXiv:2610.34427v1, 2026b.](https://arxiv.org/abs/2610.34427v1)


Lu, W., Yang, Y., Lee, K., Li, Y., and Liu, E. Latent

Chain-of-Thought? Decoding the Depth-Recurrent
Transformer. [arXiv:2507.02199v2, 2025.](https://arxiv.org/abs/2507.02199v2)


Lu, X., Huang, Z., Wang, Y., Wen, C., Chen, H., Yu, Y.,

Meng, J., Deng, B., Zhao, R., Lin, H., Kan, Y., Chen,
W., Liang, L., and Liu, Q. Looped Transformers:
Architectures, Reusable Computation, and Evidence.
[Preprints.org, 202611.3082v1, 2026c.](https://www.preprints.org/manuscript/202611.3082/v1)


Luo, X. and Yu, F. Prediction Dynamics in

Depth-Recurrent Language Models.
[arXiv:2609.21383v1, 2026.](https://arxiv.org/abs/2609.21383v1)


Mazurek, S., Presta, A., and Byra, M. Recursive CLIP:

Vision-Language Distillation with Looped Transformer
Blocks. [arXiv:2610.34563v1, 2026.](https://arxiv.org/abs/2610.34563v1)


McLeish, S., Li, A., Kirchenbauer, J., Kalra, D. S.,

Bartoldson, B. R., Kailkhura, B., Schwarzschild, A.,
Geiping, J., Goldstein, T., and Goldblum, M. Teaching
Pretrained Language Models to Think Deeper with
Retrofitted Recurrence. In _[Conference on Language](https://proceedings.colm.cc/paper_files/paper/2026/hash/50ee6db59fca8643dc625829d4a0eab9-Abstract-Conference.html)_
_[Models](https://proceedings.colm.cc/paper_files/paper/2026/hash/50ee6db59fca8643dc625829d4a0eab9-Abstract-Conference.html)_, 2026. [arXiv:2511.07384v1.](https://arxiv.org/abs/2511.07384v1)


Merin, A. S. How Much Gradient Does Truncated

Backprop Lose in Looped Transformers?
[arXiv:2610.28871v1, 2026.](https://arxiv.org/abs/2610.28871v1)


Merrill, W. and Sabharwal, A. A Little Depth Goes a

Long Way: The Expressive Power of Log-Depth
Transformers. In _[Advances in Neural Information](https://proceedings.neurips.cc/paper_files/paper/2025/hash/88dd7aa6979e352fda7c4952ca8eac59-Abstract-Conference.html)_
_[Processing Systems](https://proceedings.neurips.cc/paper_files/paper/2025/hash/88dd7aa6979e352fda7c4952ca8eac59-Abstract-Conference.html)_, volume 38, pp. 95315–95339,
2025. [arXiv:2503.03961v3.](https://arxiv.org/abs/2503.03961v3)



Mishra, A., Padrés Masdemont, A., Conchello Vendrell,

V., Ros Giralt, J., Behboodi, A., and Massoli, F. V.
Enabling Dynamic Computation in Looped LMs.
[arXiv:2610.09013v1, 2026.](https://arxiv.org/abs/2610.09013v1)


Mu, Y., Guan, W., and Lin, F. Now, Not Next:

Current-Correctness Supervision for Adaptive
Computation. [arXiv:2612.09641v1, 2026.](https://arxiv.org/abs/2612.09641v1)


Mu, Z. and Wang, Z. Cross-Loop Query Handoff: How

Later Loops Redirect Two-Hop Retrieval in the Ouro
Looped Language Models. [arXiv:2610.34639v1, 2026.](https://arxiv.org/abs/2610.34639v1)


Olszowiec, P., Tomaszewska, P., [Ż] elaszczyk, M., Byra, M.,

and Chung, N. C. Monitoring latent reasoning in looped
language models. [arXiv:2610.18127v1, 2026.](https://arxiv.org/abs/2610.18127v1)


O’Neill, J. and Reid, F. Looped Latent Attention:

Cross-Loop KV Compression for Looped Transformers.
[arXiv:2607.15456v2, 2026.](https://arxiv.org/abs/2607.15456v2)


Ong, I., Almahairi, A., Wu, V., Chiang, W.-L., Wu, T.,

Gonzalez, J. E., Kadous, M. W., and Stoica, I.
RouteLLM: Learning to Route LLMs with Preference
Data. In _[International Conference on Learning](https://proceedings.iclr.cc/paper_files/paper/2025/file/5503a7c69d48a2f86fc00b3dc09de686-Paper-Conference.pdf)_
_[Representations](https://proceedings.iclr.cc/paper_files/paper/2025/file/5503a7c69d48a2f86fc00b3dc09de686-Paper-Conference.pdf)_, pp. 34433–34448, 2025.


Pagadala, M. R. When Does Adaptive Halting Win?

Selection Rules Matter in Looped Language Models.
[arXiv:2611.02333v1, 2026.](https://arxiv.org/abs/2611.02333v1)


Pan, L., Rota Bulò, S., Keetha, N., Zauss, D., Zhang, Y.,

Lopez-Antequera, M., Hedman, P., Kontschieder, P.,
and Schönberger, J. Structure-from-Motion by Looping
a Feedforward Transformer.
[arXiv:2612.10865v1, 2026.](https://arxiv.org/abs/2612.10865v1)


Pfau, J., Merrill, W., and Bowman, S. R. Let’s Think Dot

by Dot: Hidden computation in transformer language
models. In _[Conference on Language Models](https://proceedings.colm.cc/paper_files/paper/2024/hash/a20c4234e65654396bc1066032dbeabb-Abstract-Conference.html)_, 2024.
[arXiv:2404.15758v1.](https://arxiv.org/abs/2404.15758v1)


Piterbarg, A., McLeish, S., Pai, D., and Keigwin, B.

Adaptive-Depth Is a Finishing Stage.
[arXiv:2610.14252v1, 2026.](https://arxiv.org/abs/2610.14252v1)


Popescu, A. C., Sáez de Ocáriz Borde, H., and Liò, P.

Adaptive Depth in Looped Transformers: Diagnosing
Learned Halting Gates and Trajectory Readouts.
[arXiv:2607.20519v2, 2026a.](https://arxiv.org/abs/2607.20519v2)


Popescu, A. C., Sáez de Ocáriz Borde, H., and Liò, P.

Looped Language Models Improve Compositional Tool
Calling. [arXiv:2608.18171v2, 2026b.](https://arxiv.org/abs/2608.18171v2)


Prairie, H., Novack, Z., Berg-Kirkpatrick, T., and Fu, D. Y.

Parcae: Scaling Laws For Stable Looped Language
Models. In _[Conference on Language Models](https://proceedings.colm.cc/paper_files/paper/2026/hash/881259965dacb9f42967aae84a157283-Abstract-Conference.html)_, 2026.
[arXiv:2604.12946v1.](https://arxiv.org/abs/2604.12946v1)



54

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



Qian, Z., Gong, Z., Xu, Z., Li, H., Wang, Z., Liu, H., Qian,

L., Pei, X., Xu, P., Luo, F., Wang, M., Yang, X., Liu, S.,
Ma, Y., Yan, J., and Han, J. LoopVL: Recurrent Visual
Intelligence. [arXiv:2609.38426v2, 2026.](https://arxiv.org/abs/2609.38426v2)


Qiu, E. S., Acikalin, U. U., Lovelace, J., Belardi, C.,

Mulchandani, A. B., Gomes, C. P., and Weinberger,
K. Q. MoRE: Mixture of Reused Experts. In
_[Conference on Language Models](https://proceedings.colm.cc/paper_files/paper/2026/hash/52a599ccd90f6830ef316c65a60de0a7-Abstract-Conference.html)_, 2026.
[arXiv:2609.18176v2.](https://arxiv.org/abs/2609.18176v2)


Rolland, T., Carvalho, C., and Abad, A. Rethinking Depth:

A study of the Recursive-Transformer for Speech
Recognition. [arXiv:2606.09357v1, 2026.](https://arxiv.org/abs/2606.09357v1)


Saunshi, N., Dikkala, N., Li, Z., Kumar, S., and Reddi,

S. J. Reasoning with Latent Thoughts: On the Power of
Looped Transformers. In _[International Conference on](https://proceedings.iclr.cc/paper_files/paper/2025/hash/2676109d49d1eb26d6bc584a8f556305-Abstract-Conference.html)_
_[Learning Representations](https://proceedings.iclr.cc/paper_files/paper/2025/hash/2676109d49d1eb26d6bc584a8f556305-Abstract-Conference.html)_, pp. 14855–14881, 2025.


Schuster, T., Fisch, A., Gupta, J., Dehghani, M., Bahri, D.,

Tran, V. Q., Tay, Y., and Metzler, D. Confident Adaptive
Language Modeling. In _[Advances in Neural](https://proceedings.neurips.cc/paper_files/paper/2022/hash/6fac9e316a4ae75ea244ddcef1982c71-Abstract-Conference.html)_
_[Information Processing Systems](https://proceedings.neurips.cc/paper_files/paper/2022/hash/6fac9e316a4ae75ea244ddcef1982c71-Abstract-Conference.html)_, volume 35, pp.
17456–17472, 2022.


Schwarzschild, A., Borgnia, E., Gupta, A., Huang, F.,

Vishkin, U., Goldblum, M., and Goldstein, T. Can You
Learn an Algorithm? Generalizing from Easy to Hard
Problems with Recurrent Networks. In _[Advances in](https://proceedings.neurips.cc/paper_files/paper/2021/hash/3501672ebc68a5524629080e3ef60aef-Abstract.html)_
_[Neural Information Processing Systems](https://proceedings.neurips.cc/paper_files/paper/2021/hash/3501672ebc68a5524629080e3ef60aef-Abstract.html)_, volume 34, pp.
6695–6706, 2021. [arXiv:2106.04537v2.](https://arxiv.org/abs/2106.04537v2)


Schwethelm, K., Rückert, D., and Kaissis, G. How Much

Is One Recurrence Worth? Iso-Depth Scaling Laws for
Looped Language Models. In _[Conference on Neural](https://neurips.cc/virtual/2026/loc/sydney/poster/150418)_
_[Information Processing Systems](https://neurips.cc/virtual/2026/loc/sydney/poster/150418)_, 2026a.
[arXiv:2604.21106v4.](https://arxiv.org/abs/2604.21106v4)


Schwethelm, K., Rückert, D., and Kaissis, G.

Depth-adaptive Inference of Looped Language Models
via Continuous Depth Batching.
[arXiv:2608.09444v2, 2026b.](https://arxiv.org/abs/2608.09444v2)


Sesodia, M., Sock, J., Torr, P., and Schroeder de Witt, C.

Inside the Loop: A Mechanistic Study of Looped
Transformers on Permutation Traversal. In _[Conference](https://neurips.cc/virtual/2026/loc/sydney/poster/150577)_
_[on Neural Information Processing Systems](https://neurips.cc/virtual/2026/loc/sydney/poster/150577)_, 2026.
[arXiv:2610.24135v2.](https://arxiv.org/abs/2610.24135v2)


Sharma, R. and Vu, T. Dense Supervision Is Not Enough:

The Readout Blind Spot in Looped Language Models.
[arXiv:2606.24898v1, 2026.](https://arxiv.org/abs/2606.24898v1)


Shen, Z., Liu, Z., and Xing, E. Sliced Recursive

Transformer. In _[Computer Vision – ECCV 2022](https://link.springer.com/chapter/10.1007/978-3-031-20053-3_42)_,
volume 13684 of _Lecture Notes in Computer Science_,
pp. 727–744, 2022. [arXiv:2111.05297v3.](https://arxiv.org/abs/2111.05297v3)



Shu, W.-J., Qiu, X., Zhu, R.-J., Chen, H. H., Liu, Y., and

Yang, H. LoopViT: Scaling Visual ARC with Looped
Transformers. In _[Findings of the Association for](https://aclanthology.org/2026.findings-emnlp.1005/)_
_[Computational Linguistics:](https://aclanthology.org/2026.findings-emnlp.1005/)_ _EMNLP 2026_, pp.
21271–21280, 2026.


Sturm, J., Azizi, A., Luckow, A., and Groh, G. Loop2Vec:

Depth-Recurrent LLMs as Reasoning Retrievers.
[arXiv:2612.07682v1, 2026.](https://arxiv.org/abs/2612.07682v1)


Sutskever, I., Vinyals, O., and Le, Q. V. Sequence to

Sequence Learning with Neural Networks. In _[Advances](https://proceedings.neurips.cc/paper_files/paper/2014/hash/5a18e133cbf9f257297f410bb7eca942-Abstract.html)_
_[in Neural Information Processing Systems](https://proceedings.neurips.cc/paper_files/paper/2014/hash/5a18e133cbf9f257297f410bb7eca942-Abstract.html)_, volume 27,
pp. 3104–3112, 2014. [arXiv:1409.3215v3.](https://arxiv.org/abs/1409.3215v3)


Takase, S. and Kiyono, S. Lessons on Parameter Sharing

across Layers in Transformers. In _[Proceedings of the](https://aclanthology.org/2023.sustainlp-1.5/)_
_[Fourth Workshop on Simple and Efficient Natural](https://aclanthology.org/2023.sustainlp-1.5/)_
_[Language Processing (SustaiNLP)](https://aclanthology.org/2023.sustainlp-1.5/)_, pp. 78–90, 2023.


Tan, S., Shen, Y., Chen, Z., Courville, A., and Gan, C.

Sparse Universal Transformer. In _[Proceedings of the](https://aclanthology.org/2023.emnlp-main.12/)_
_[2023 Conference on Empirical Methods in Natural](https://aclanthology.org/2023.emnlp-main.12/)_
_[Language Processing](https://aclanthology.org/2023.emnlp-main.12/)_, pp. 169–179, 2023.


Tang, G., Jiang, S., Chang, H., Zhang, Z., Chen, N., Li, Y.,

Fan, H., Li, J., Liu, M., and Qin, B. LoopRPT:
Reinforcement Pre-Training for Looped Language
Models. In _[Conference on Neural Information](https://neurips.cc/virtual/2026/poster/150580)_
_[Processing Systems](https://neurips.cc/virtual/2026/poster/150580)_, 2026. [arXiv:2603.19714v2.](https://arxiv.org/abs/2603.19714v2)


Trivedi, H., Balasubramanian, N., Khot, T., and Sabharwal,

A. ♫ MuSiQue: Multihop Questions via Single-hop
Question Composition. _[Transactions of the Association](https://aclanthology.org/2022.tacl-1.31/)_
_[for Computational Linguistics](https://aclanthology.org/2022.tacl-1.31/)_, 10:539–554, 2022.


Tur, Y., Naghiyev, J., Fang, H., Tsai, W.-C., Duan, J., Fox,

D., and Krishna, R. Recurrent-Depth VLA: Implicit
Test-Time Compute Scaling of Vision-Language-Action
Models via Latent Iterative Reasoning.
[arXiv:2602.07845v1, 2026.](https://arxiv.org/abs/2602.07845v1)


Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones,

L., Gomez, A. N., Kaiser, Ł., and Polosukhin, I.
Attention Is All You Need. In _[Advances in Neural](https://proceedings.neurips.cc/paper/2017/hash/3f5ee243547dee91fbd053c1c4a845aa-Abstract.html)_
_[Information Processing Systems](https://proceedings.neurips.cc/paper/2017/hash/3f5ee243547dee91fbd053c1c4a845aa-Abstract.html)_, volume 30, pp.
5999–6009, 2017. [arXiv:1706.03762v7.](https://arxiv.org/abs/1706.03762v7)


Wang, C. and An, S. Distill to Loop: Turning Pretrained

Diffusion Transformers into Looped Models with
Adjustable Depth. [arXiv:2611.31977v1, 2026.](https://arxiv.org/abs/2611.31977v1)


Wang, G., Li, J., Sun, Y., Chen, X., Liu, C., Wu, Y., Lu,

M., Song, S., and Abbasi Yadkori, Y. Hierarchical
Reasoning Model. [arXiv:2506.21734v4, 2025.](https://arxiv.org/abs/2506.21734v4)


Wang, H., Balappanawar, I. B., and Zhang, H. On the

Chain-of-Thought Monitorability of Looped Language
Models. [arXiv:2610.02741v1, 2026a.](https://arxiv.org/abs/2610.02741v1)



55

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



Wang, R. Depth as a Unified Knob: Hidden-State

Rotation Co-Governs Reasoning and Safety in Loop
LMs. [arXiv:2612.09976v1, 2026.](https://arxiv.org/abs/2612.09976v1)


Wang, S., Li, B., Zhu, T., Zhang, G., Huang, W., Yan, S.,

and Li, J. Loop- _µ_ P: Residual Scaling and
Hyperparameter Transfer in Looped Transformers.
[arXiv:2606.18524v3, 2026b.](https://arxiv.org/abs/2606.18524v3)


Wang, S., Zhang, G., Luo, K., Wu, Y., Liu, S., Liu, J.,

Huang, W., Yan, S., and Li, J. SMELT: Scaling Laws
for Compute-Matched MoE Looped Transformers.
[arXiv:2609.01343v3, 2026c.](https://arxiv.org/abs/2609.01343v3)


Wang, Y., Qi, X., Han, D., Li, D., and Wang, W. Safe at

One Loop, Risky at Another: Aligning Safety Across
Recurrent Depths in Looped Language Models.
[arXiv:2610.10625v2, 2026d.](https://arxiv.org/abs/2610.10625v2)


Wang, Y., Qian, R., Li, Y., Yao, H., and Wang, W.

Recurrent Self-Improvement: Dynamic Cross-Loop
On-Policy Distillation for Looped Language Models.
[arXiv:2610.10623v2, 2026e.](https://arxiv.org/abs/2610.10623v2)


Wang, Z., Wu, M., Zhao, J., Li, A.-S., and Luo, J.

LoopSight: Looped Vision Transformers with Gated
Prediction Memory. [arXiv:2611.28575v1, 2026f.](https://arxiv.org/abs/2611.28575v1)


Wang, Z., Xiong, A., Zhang, J., Zhu, X., Jiang, Y., Xiao,

Y., Zeng, Z., Chen, Z., Liu, X., Hu, H., Chen, P., Wang,

K., Liu, Z., Lian, S., LV, Y., Zhao, F., Gao, H., Huang,
Z., Shen, B., and You, Y. LoopREG: Representation
Supervision Enables Test-Time Recurrent Depth in
Diffusion Transformers. [arXiv:2610.17877v1, 2026g.](https://arxiv.org/abs/2610.17877v1)


Wei, J., Wang, X., Schuurmans, D., Bosma, M., Ichter, B.,

Xia, F., Chi, E. H., Le, Q. V., and Zhou, D.
Chain-of-Thought Prompting Elicits Reasoning in
Large Language Models. In _[Advances in Neural](https://proceedings.neurips.cc/paper/2022/hash/9d5609613524ecf4f15af0f7b31abca4-Abstract-Conference.html)_
_[Information Processing Systems](https://proceedings.neurips.cc/paper/2022/hash/9d5609613524ecf4f15af0f7b31abca4-Abstract-Conference.html)_, volume 35, pp.
24824–24837, 2022. [arXiv:2201.11903v6.](https://arxiv.org/abs/2201.11903v6)


Weng, H., Li, B., Zhao, T., Luo, D., Diao, Z., Chen, X.,

Tan, F., Zhou, H., and Zhao, H. LoopDrive: Compact
End-to-End Autonomous Driving with Selectively
Looped Transformers. [arXiv:2612.06316v1, 2026.](https://arxiv.org/abs/2612.06316v1)


Williams, J., Russakovsky, O., and Tureci, E. Prioritize

the Process, Not Just the Outcome: Rewarding Latent
Thought Trajectories Improves Reasoning in Looped
Language Models. In _[Proceedings of the 43rd](https://proceedings.mlr.press/v306/williams26b.html)_
_[International Conference on Machine Learning](https://proceedings.mlr.press/v306/williams26b.html)_, volume
306 of _Proceedings of Machine Learning Research_, pp.
135054–135093, 2026.


Wu, B., Chen, M., Luo, X., Yan, S., Yu, Q., Xia, F., Zhang,

T., Zhan, H., Zhong, Z., Zhou, X., Qiao, S., and Bin, X.
Parallel Loop Transformer for Efficient Test-Time
Computation Scaling. [arXiv:2510.24824v1, 2025.](https://arxiv.org/abs/2510.24824v1)



Wu, T.-H., Heo, M., and Tan, K. Do Halting Heads Really

Save Compute in Looped Language Models?
[arXiv:2610.32246v1, 2026.](https://arxiv.org/abs/2610.32246v1)


Xie, Q., Niu, F., He, J., Qiu, H., Zheng, Q., Wu, X.,

Chong, B., and He, T. Expressivity Gains and
Frozen-KV Bottlenecks in Looped Transformers.
[arXiv:2612.12433v1, 2026.](https://arxiv.org/abs/2612.12433v1)


Xiong, X., Chen, S., Shao, Z., Su, Y., Jin, W., Luo, P.,

Yang, Z., and Liu, X. Truncate or Not? A Scaling Study

of Looped Transformers with Truncated
Backpropagation. [arXiv:2610.26030v2, 2026.](https://arxiv.org/abs/2610.26030v2)


Xu, K. and Sato, I. On Expressive Power of Looped

Transformers: Theoretical Analysis and Enhancement
via Timestep Encoding. In _[Proceedings of the 42nd](https://proceedings.mlr.press/v267/xu25x.html)_
_[International Conference on Machine Learning](https://proceedings.mlr.press/v267/xu25x.html)_, volume
267 of _Proceedings of Machine Learning Research_, pp.
69613–69646, 2025. [arXiv:2410.01405v7.](https://arxiv.org/abs/2410.01405v7)


Xu, K. and Sato, I. A Formal Comparison Between Chain

of Thought and Latent Thought. In _[Proceedings of the](https://proceedings.mlr.press/v306/xu26ar.html)_
_[43rd International Conference on Machine Learning](https://proceedings.mlr.press/v306/xu26ar.html)_,
volume 306 of _Proceedings of Machine Learning_
_Research_, pp. 141657–141685, 2026.


Xu, R., Gao, Y., Wang, L., Li, J., Chen, W., Guo, Q., Yang,

M., and Zhang, S. Looping Back to Move Forward:
Recursive Transformers for Efficient and Flexible Large
Multimodal Models. [arXiv:2602.09080v1, 2026.](https://arxiv.org/abs/2602.09080v1)


Yang, J., Guo, S., Zhang, W., Zheng, T., Du, Y., Li, H.-S.,

Wu, J., Song, Y., Xing, Y., Cai, Q., Huang, Z., Hao, C.,
Tao, R., Liu, X., Zhao, W. X., Tang, M., Lv, W., Zhou,
M., and Dai, B. LoopCoder-v2: Only Loop Once for
Efficient Test-Time Computation Scaling.
[arXiv:2606.18023v1, 2026a.](https://arxiv.org/abs/2606.18023v1)


Yang, J., Wang, Y., Liu, P., Zhuang, X., Xu, W., Deng, J.,

Zhou, W., and Li, H. Looped-WAM: Efficient Robotic
Manipulation via Looped World Action Modeling.
[arXiv:2611.36219v1, 2026b.](https://arxiv.org/abs/2611.36219v1)


Yang, J., Zhang, W., Guo, S., Li, Y., Jing, L., Ye, Z., Liu,

S., Song, Y., Wu, J., Liu, C., Zheng, T., L, L., Lin, X.,
Hao, C., Tao, R., Xing, Y., Wang, J., Tang, M., Liu, A.,
Li, Z., Liu, X., Lv, W., and Dai, B. LoopCoder: Scaling
Code Intelligence via Looped Language Models. In
_[Findings of the Association for Computational](https://aclanthology.org/2026.findings-acl.796.pdf)_
_[Linguistics:](https://aclanthology.org/2026.findings-acl.796.pdf)_ _ACL 2026_, pp. 16209–16223, 2026c.


Yang, L., Lee, K., Nowak, R., and Papailiopoulos, D.

Looped Transformers are Better at Learning Learning
Algorithms. In _[International Conference on Learning](https://proceedings.iclr.cc/paper_files/paper/2024/hash/b8402301e7f06bdc97a31bfaa653dc32-Abstract-Conference.html)_
_[Representations](https://proceedings.iclr.cc/paper_files/paper/2024/hash/b8402301e7f06bdc97a31bfaa653dc32-Abstract-Conference.html)_, pp. 42195–42214, 2024.
[arXiv:2311.12424v3.](https://arxiv.org/abs/2311.12424v3)



56

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**



Yang, W. and Liu, S. FlashLoop: Fast and

Memory-Efficient Looped Transformers via Lazy
Updates. [arXiv:2609.29812v2, 2026.](https://arxiv.org/abs/2609.29812v2)


Yang, X.-W., Han, Z., Zhang, X.-H., Wei, W.-D., Shao,

J.-J., Guo, L.-Z., and Li, Y.-F. Stabilizing Recurrent
Dynamics for Test-Time Scalable Latent Reasoning in
Looped Language Models. In _[Proceedings of the 43rd](https://proceedings.mlr.press/v306/yang26t.html)_
_[International Conference on Machine Learning](https://proceedings.mlr.press/v306/yang26t.html)_, volume
306 of _Proceedings of Machine Learning Research_, pp.
144670–144682, 2026d. [arXiv:2605.26733v1.](https://arxiv.org/abs/2605.26733v1)


Ye, D., Xu, J., Zhang, W., Mei, Y., and Patel, V. M.

Recurrent Vision Language Models Solve the Shell
Game. [arXiv:2611.25210v1, 2026a.](https://arxiv.org/abs/2611.25210v1)


Ye, W., Hu, A., Fang, H., Wang, T., and Yan, J. Loop to

Look Better: Learning Adaptive Depth for
Question-Guided Perception in Vision-Language
Models. [arXiv:2610.30824v1, 2026b.](https://arxiv.org/abs/2610.30824v1)


You, Y., Fu, T., Feng, A., Lv, X., Ning, X., Ding, N., and

Wang, Y. Improving Test-Time Scaling with Adaptive
Looped Transformers. [arXiv:2609.35748v1, 2026.](https://arxiv.org/abs/2609.35748v1)


Zeng, B., Song, S., Huang, S., Wang, Y., Li, H., He, Z.,

Wang, X., Li, Z., and Lin, Z. PonderLM: Pretraining
Language Models to Ponder in Continuous Space. In
_[International Conference on Learning Representations](https://proceedings.iclr.cc/paper_files/paper/2026/hash/94572a66c6b0710c5263f15d8ef6b463-Abstract-Conference.html)_,
pp. 91874–91893, 2026a. [arXiv:2505.20674v3.](https://arxiv.org/abs/2505.20674v3)


Zeng, B., Wei, J., Yang, B., Li, Z., Cao, S., Lin, Z., and

Luo, F. Scaling Looped Language Models:
Regularization and Efficiency in Depth.
[arXiv:2612.13385v1, 2026b.](https://arxiv.org/abs/2612.13385v1)


Zhang, H. Chain-of-Thought and Compressed Looped

Transformers: A Memory-Budget Separation.
[arXiv:2605.30757v1, 2026.](https://arxiv.org/abs/2605.30757v1)


Zhang, H., Li, Y., Chen, L., Zhuo, C., and Li, Z. LoopGR:

Parameter-Efficient Scaling for Generative
Recommendation via Recurrent Depth.
[arXiv:2610.34157v1, 2026.](https://arxiv.org/abs/2610.34157v1)



Zhang, T. and Chen, F. Latent Fact Composition under

Next-Token Training. [arXiv:2611.21921v1, 2026.](https://arxiv.org/abs/2611.21921v1)


Zhao, Y., Ni, C., Leung, C.-C., Joty, S., Chng, E. S., and

Ma, B. Universal Speech Transformer. In _[Interspeech](https://www.isca-archive.org/interspeech_2020/zhao20i_interspeech.html)_
_[2020](https://www.isca-archive.org/interspeech_2020/zhao20i_interspeech.html)_, pp. 5021–5025, 2020.


Zhao, Z., Xu, Z., Hu, X., Liu, L., Sun, G., and Yang, D.

LoopQuant: Accurate and Efficient Post-Training
Quantization for Looped Transformers.
[arXiv:2610.16368v1, 2026.](https://arxiv.org/abs/2610.16368v1)


Zheng, P., Zhang, C., Yan, J., Cao, S., Zhang, J., Wang, X.,

Zhang, J., Lee, J., Kim, T.-H., Yang, Y., and Shen, H. T.
MoR-MLLM: Mixture of Recursions for Efficient
Multimodal Large Language Models. _[IEEE](https://doi.org/10.1109/TMM.2026.3744102)_
_[Transactions on Multimedia](https://doi.org/10.1109/TMM.2026.3744102)_, 28:18101–18113, 2026.

[arXiv:2610.08830v1.](https://arxiv.org/abs/2610.08830v1)


Zhou, K. and Lu, P. Internalizing Chain-of-thought into

Looped Transformers. [arXiv:2610.25998v2, 2026.](https://arxiv.org/abs/2610.25998v2)


Zhou, K., Yang, W., Wang, Z., Li, Y., and Jia, W. Fold the

Loop: Decoding-Time KV Memory for Looped
Vision-Language Models. [arXiv:2611.25369v2, 2026a.](https://arxiv.org/abs/2611.25369v2)


Zhou, P., Zhang, H., Huang, Y., Li, C., Chen, M., and

Wang, Y. Learning to Compute Is Not Learning to
Retain or Reuse in Looped Transformers.
[arXiv:2610.19768v1, 2026b.](https://arxiv.org/abs/2610.19768v1)


Zhu, R.-J., Wang, Z., Hua, K., Zhang, T., Li, Z., Que, H.,

Wei, B., Wen, Z., Yin, F., Xing, H., Li, L., Shi, J., Ma,
K., Li, S., Kergan, T., Smith, A., Qu, X., Hui, M., Wu,
B., Min, Q., Huang, H., Zhou, X., Ye, W., Liu, J., Yang,
J., Shi, Y., Lin, C., Zhao, E., Cai, T., Zhang, G., Huang,
W., Bengio, Y., and Eshraghian, J. Scaling Latent
Reasoning via Looped Language Models.
[arXiv:2510.25741v6, 2025.](https://arxiv.org/abs/2510.25741v6)


Zhuang, X., Wang, S., Razzak, I., and Liu, W. What

Makes Recurrence Effective in Looped Language
Models? [arXiv:2609.36636v1, 2026.](https://arxiv.org/abs/2609.36636v1)



57

