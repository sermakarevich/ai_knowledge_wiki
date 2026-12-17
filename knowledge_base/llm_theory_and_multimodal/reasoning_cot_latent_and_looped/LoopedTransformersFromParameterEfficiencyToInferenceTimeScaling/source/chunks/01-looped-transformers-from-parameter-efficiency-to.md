# **Looped Transformers:** **From Parameter Efficiency to Inference-Time Scaling**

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
