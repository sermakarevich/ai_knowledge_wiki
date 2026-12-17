# With a shared permutation, transferring an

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
