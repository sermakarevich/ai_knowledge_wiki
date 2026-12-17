# The availability of low-rank corrections also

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
