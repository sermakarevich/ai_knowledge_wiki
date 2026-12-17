# Reading across a row gives a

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
