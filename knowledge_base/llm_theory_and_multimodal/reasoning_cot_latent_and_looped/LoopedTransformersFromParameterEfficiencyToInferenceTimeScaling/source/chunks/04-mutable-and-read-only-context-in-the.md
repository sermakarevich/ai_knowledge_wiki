# **Mutable and read-only context.** In the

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
