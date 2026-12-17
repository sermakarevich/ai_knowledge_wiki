> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Evidence on intermediate states, convergence, and depth in language and reasoning
**In one sentence:** Intervention and depth experiments show that later passes can carry an intermediate entity, correct earlier errors, and change answers, but they can also drift, introduce new errors, and help only up to a task- and prompt-dependent number of passes.

## Key points
- A shared-permutation transfer test gave only mixed support for advancing exactly one hop per pass: the predicted answer appeared in 19% of retained cases in one run (above the 1/16 chance level), but in at most 6% in the other runs, and a model combining several hops per pass could use intermediate nodes yet fail this timing-specific test (Sesodia et al., 2026, Fig. A6 and App. C).
- Transferring pass-3 attention queries from a donor synthetic scene to pass 1 of a recipient scene made box identity the most frequent outcome across 600 pairs: in Ouro-2.6B, responses following the box identity rose from 10.3% to 48.0%, ahead of the donor's line position (34.8%, above a 25% chance level), the donor's answer (8.2%), and the recipient's answer (9.0%); for Ouro-1.4B, box identity was also most frequent at 45.0%, but this was fewer than half of responses in either model (Mu & Wang, 2026, Table 3).
- Convergence is layer- and input-specific: for a deterministic block, the fixed point is `H⋆ = Fθ(H⋆, C)`, after which every pass repeats the same output under a fixed readout; Blayney et al. (2026) found three of four models approaching stable layer-specific states well before pass 128, while Ouro continued to drift, and conditioning the transition on the context `C` is what allows different prompts to have different fixed points (Bai et al., 2019; Labovich, 2026).
- Freezing a correct prediction's state can destroy later predictions: on length-32 Mealy-machine sequences, letting all states evolve left all twelve Zhou et al. (2026b) models correct at all 32 positions, whereas freezing each state when its answer was recorded left at most 2% of sequences entirely correct, with the earliest failure at position 3, whose pass-3 accuracy fell to 68% for models trained only on the final position.
- Extra passes both correct and create errors: between pass 24 and pass 32 Huginn-3.5B stayed at 27/128 on ARC-Challenge (128 questions scored by option label) while making eleven changes — three corrections, three new errors, and five switches between incorrect options, for a possible 30/128 if continuing only on the corrections and preserving the answers at risk; between passes 1 and 6, Ouro-1.4B and its Thinking variant both corrected 7.0% of next-token predictions but introduced errors at 2.4% and 9.1% of positions, giving +4.6 and −2.1 percentage points respectively (Luo & Yu, 2026, Table 7; Olszowiec et al., 2026, Table 6).
- On ARC-Challenge, Huginn scored 23.72% with one pass and 29.18% with 32 passes versus 26.96% for a conventional Transformer (each trained on 180 billion tokens), and its unnormalized accuracy levelled off after roughly 8–12 passes with no examples, after 20 passes with one example, and after 32 passes with 25–50 examples (Geiping et al., 2025, Table 4 and Fig. 9).
- Naming the bridge entity did not remove most of the depth gain: three passes improved Ouro-2.6B on both original and bridge-named reformulations of 2WikiMultiHopQA and MuSiQue (Table 7 below), and in 191 tightly matched 2WikiMultiHopQA pairs pass-3 accuracy was 182 originals versus 181 reformulations, even though pass 1 answered 166 correctly in each version.
- Depth response varies sharply by task and checkpoint: both base Ouro models peak on five-shot MMLU at four passes, the Thinking models peak on OlympiadBench at five passes (1.4B) and four passes (2.6B), and on the same 2.6B Thinking checkpoint the fourth pass raised OlympiadBench from 75.56% to 76.44% but lowered 2024 AIME from 70.33% to 64.70% (Zhu et al., 2025, Tables 10–13).

---
## Transferring an intermediate node with a different permutation

With a shared permutation, transferring an intermediate node can look the same as copying the donor's answer. Repeating the experiment with different permutations separates the explanations: if the model advances one hop per pass, a transfer after pass five should leave one edge to follow in the recipient's permutation. The evaluation keeps cases where following that edge gives an answer different from both original answers.

The timing-specific result was positive in one run only: 19% of retained cases matched the one-hop prediction, above the 1/16 chance level, but at most 6% in the other runs (Sesodia et al., 2026, Fig. A6 and App. C). As the source puts it:

> "A model that combines several hops per pass could use intermediate nodes and still fail this timing-specific test."

## Transfer of attention queries

A two-hop retrieval task separates three kinds of information that might guide the second lookup. In the synthetic scenes of Mu & Wang (2026), a person is associated with a box and the box has a color. A model asked for the color might carry the identity of the box, the location of the line describing it, or the color itself; on the original prompt, all three lead to the same answer.

The authors transfer attention queries at the final prompt position from the third pass on one scene (the donor) to the first pass on another (the recipient). Suppose a person holds a yellow box A in the donor scene and a blue box B in the recipient scene. In the recipient scene A is red, and the line that described A in the donor scene now describes a green box. Then:

| What the transferred query identifies | Expected answer |
|---|---|
| The box identity (A) | red |
| The same line | green |
| The donor's answer (copied) | yellow |
| Solving the recipient's task | blue |

Across 600 pairs, box identity rose from 10.3% to 48.0% after transfer in Ouro-2.6B; the donor's line position matched in 34.8% of cases, the donor's answer in 8.2%, and the recipient's answer in 9.0% (Mu & Wang, 2026, Table 3). Box identity was also the most frequent outcome for Ouro-1.4B (45.0%), but it accounted for fewer than half of responses in either model, and line position also predicted more responses than the 25% chance level in Ouro-2.6B. The same transfer test can be adapted to natural questions (Section 5.2 below).

## 4.6. Convergence, correctness, and stopping

### Convergence across layers

If later passes can use an intermediate result, what happens when the model stops updating it? "An answer can stabilize long before the state that produced it." For a deterministic block with fixed context and no varying step signal, the state is fixed once

`H⋆ = Fθ(H⋆, C)`.

Every subsequent pass then gives the same answer under a fixed readout. Each layer repeats its own output from pass to pass, although different layers can produce different outputs.

Blayney et al. (2026) compare each layer's state with its own state at pass 128 (the distance is zero at pass 128 by construction) and ask whether it becomes small well before that point and stays small. Three of four models approach stable layer-specific states over the observed range; Ouro continues to drift.

Equilibrium models explicitly solve a fixed-point equation and differentiate the solution implicitly (Bai et al., 2019). A model trained for a finite number of passes may reach its best prediction at a transient state, so a root finder is a viable substitute only if the prediction is still accurate at the fixed point it reaches.

### Dependence on the input

Suppose the prompt affects only the initial state and every prompt induces the same contraction on a complete metric space. The map has a unique fixed point, so a readout of that point would give the same answer to every prompt, even if trajectories differ at every finite depth.

Conditioning the transition on `C` allows the fixed point to vary across inputs. A map with several attracting fixed points can also preserve information about its initialization, with different prompts placing the initial state in different basins of attraction. Labovich (2026) studies how access to the input and the choice of normalization affect local attraction and sensitivity to the prompt; for an early exit, it also matters whether the information needed for a prediction remains available at later passes.

### Prediction retention and state freezing

Zhou et al. (2026b) train models to simulate a Mealy machine, predicting at each input position the machine's output symbol and next state, both supplied by a simulator for evaluation. An answer correct at the prescribed exit can become wrong several passes later. Sampling a position uniformly from the sequence and supervising it at the final pass can improve retention, because it exposes the model to more prefixes than training on the last position alone.

Saving a prediction and freezing the state that produced it have different consequences. On sequences of length 32, the authors record the answer at position `k` after pass `k`:

| Condition | Result |
|---|---|
| All states continue to evolve | All twelve models predict the correct pairs at all 32 positions (Fig. 4b) |
| Each position's hidden state frozen as soon as its answer is recorded | At most 2% of sequences entirely correct |

The earliest affected prediction is at position three: on pass three it reads the pass-two states of positions one through three, and under freezing position one has missed its second update. For models trained solely on the final position, accuracy at position three falls to 68% (Fig. 4c).

A separate experiment delays freezing at position `k` to pass `k + d` and scores the last position at pass `32 + d`. Models trained by sampling prefixes reach 99.8% accuracy at `d = 2`; models trained with an additional loss at a random exit and gradients through all preceding passes reach that level at `d = 4` (Fig. 4d and App. D.3). Allowing a state to evolve briefly after its own answer is available helps later positions — the same issue arises for early exit in a language model when it limits which representations future tokens can retrieve from the cache (Section 8.4).

### Corrections and new errors

The oracle in Think-at-Hard allocates extra computation to initially incorrect token predictions (Fu et al., 2026). A policy without access to the target risks revising answers that were already correct. Following Luo & Yu (2026, Eq. 21), let `Cr` denote a correct prediction at pass `r` and `Ar = Pr(Cr)`. For predictions scored on the same items and targets,

`As − Ar = Pr(¬Cr, Cs) − Pr(Cr, ¬Cs)`,  (14)

where the first term is the fraction of items corrected and the second is the fraction with new errors.

On 128 ARC-Challenge questions scored by option label, Huginn-3.5B answered 27 correctly at pass 24 and 27 at pass 32 (Luo & Yu, 2026, Table 7) — eleven changes hidden by equal totals: three corrected an error, three introduced one, and five switched between incorrect options. A policy that continued on all three corrections and preserved all three answers at risk could reach 30/128 across these exits.

The two terms in Equation (14) also explain why extra passes help one model and hurt another. Between passes one and six, Ouro-1.4B and its Thinking variant both correct 7.0% of next-token predictions, but they introduce errors at 2.4% and 9.1% of positions respectively (Olszowiec et al., 2026, Table 6), giving changes of +4.6 and −2.1 percentage points for predictions given the true prefix. In free generation, an early change can also alter the inputs to every subsequent prediction, since each rate uses all scored positions within a prompt set and then averages over five sets.

## 5. Language, Reasoning, and Agents

To isolate the effect of depth on a single prediction, give a language model a fixed context and ask it to score several answers. Once it generates its own text, changing one prediction changes the context for all subsequent predictions; in an agent, changing a tool call can even alter the evidence available to the model. Table 6 distinguishes experiments that vary inference depth from those that change how the model learns or represents a solution.

_Table 6._ What comparisons of recurrent language models reveal about the use of depth.

| Model | Experimental comparison | Question addressed |
|---|---|---|
| Huginn (Geiping et al., 2025) | Vary depth and the number of examples in the ARC-Challenge prompt | How do examples in the prompt affect the depth at which accuracy levels off? |
| Ouro (Mu & Wang, 2026) | Replace early attention queries with later ones from the same or a different two-hop question | Can a later query correct an error or redirect retrieval to a particular entity? |
| LOTUS (Fan et al., 2026) | Train on GSM8K derivations represented in parallel latent positions or in words | How do training and the representation of a solution affect accuracy and latency? |
| LoopCoder-v2 (Yang et al., 2026a) | Train and evaluate a separate model at each depth on software tasks | Which combination of training and test depths solves the most tasks? |
| MiMiMo (Zeng et al., 2026b) | On DeepSWE, share experts across passes or use separate experts at the same execution depth | How does sharing affect success at fixed depth per token when response lengths can vary? |

## 5.1. Language modeling and the use of context

An extra pass can raise the probability of a correct answer without changing which option ranks first; accuracy increases only when the model promotes the correct option to first place more often than it displaces it.

On ARC-Challenge, Huginn scores 23.72% with one pass and 29.18% with 32 passes, compared with 26.96% for the conventional model, with each model receiving 180 billion tokens of training data (Geiping et al., 2025, Table 4). Only the comparison within Huginn isolates inference depth, since the models also differ in architecture and may differ in training cost per token.

The point at which further passes cease to help varies with the prompt: Huginn's unnormalized ARC-Challenge accuracy levels off after roughly 8–12 passes without any examples, after 20 with one example, and after 32 with 25–50 examples (Geiping et al., 2025, Fig. 9). A longer prompt gives the model more examples to draw on and more text to search; either change could increase the value of another pass.

### Retrieval and recommendation

In retrieval, an encoder can revisit the same query or process a longer one that includes a written reasoning trace, and Loop2Vec tests how much the trace adds in each case. On Bright, ranking quality for the first ten results is measured with nDCG@10:

| Setting | Single-pass Ouro-1.4B encoder | Separately trained multipass counterpart |
|---|---|---|
| Contrastively trained, trace added | +0.0485 | +0.0140 |
| With trace distillation | +0.0220 | −0.0088 |

(Sturm et al., 2026, Tables 2 and 5.) In both settings, the 95% bootstrap interval includes zero for the multipass gain but excludes it for the difference in gains. As Sturm et al. (2026) point out, the trace may contribute less because the recurrent encoder can already infer its content, or because the encoder makes poor use of additional text; one test would put an essential fact only in the added text, so that changing it should change which document ranks first if the encoder uses it.

A recommendation model can generate its own query to search a user's history: LoopGR predicts a likely next item and uses that prediction to revise its representation of past interactions (Zhang et al., 2026, Sec. 4). An encoder trained for fewer cycles can learn these revisions from a longer-running teacher. On Sports and Outdoors, a four-cycle student distilled from a 16-cycle teacher achieves Recall@10 of 0.0479 against the teacher's 0.0456 (Zhang et al., 2026, Table 6); at batch size one the student takes 49.82 ms and the teacher 211.08 ms. A four-cycle evaluation of the teacher would help separate the effect of distillation from that of running fewer cycles.

## 5.2. Composing facts and executing algorithms

In multi-hop retrieval, the result of one search determines which fact to look for next: a model may know both `a → b` and `b → c` yet fail to retrieve `c` when asked about `a`. On the synthetic CAPO task, recurrent and conventional models of comparable size store similar numbers of individual facts (Zhu et al., 2025, Sec. 6); the recurrent models have a clearer advantage on MANO, where a small set of arithmetic operations generates many chains of dependent computations.

### Learning to use an intermediate result

Zhang & Chen (2026) withhold selected intermediate entities from two-hop training examples but retain the individual facts. Their Baton models use the distribution from the first lookup to form a weighted average of token embeddings for the second; even when the distribution concentrates on the correct entity, the next step can fail to use its embedding to retrieve the answer.

How well Baton-Q0 uses the intermediate entity varies with its training objective:

| Training | Held-out compositions, peak | Held-out compositions, final |
|---|---|---|
| Absolute positions, loss on the answer alone | 99% | 99% |
| Next-token training | 78% | 49% |

Averages are across six seeds (Zhang & Chen, 2026, Table 2), with the peak measured by a 250-epoch moving average and the final score over the last 500 epochs. Even supplying the correct intermediate embedding fails to prevent the decline (Sec. 5.3).

### When the question names the intermediate entity

In a two-hop question, the first lookup identifies an intermediate entity — often called the _bridge_ — and the second retrieves a fact about it. If extra passes help mainly with the first lookup, naming the bridge in the question should remove much of the gain.

The test uses the initial Ouro-2.6B results released by Mu & Wang (2026, Sec. 7) for 2WikiMultiHopQA and MuSiQue. Each original question comes with a reformulation intended to supply the bridge; the two versions have the same two passages in the same order and the same four candidate answers. Candidates are ranked by mean log probability per answer token and the top choice is scored against the released key.

Three passes improve accuracy over one on both versions (Table 7). Of the 87 original 2WikiMultiHopQA questions on which the model corrects a first-pass error, 64 also show a correction after reformulation; on MuSiQue the count is 27 of 47.

On MuSiQue the gain from depth is 3.25 percentage points larger on the original questions, partly because of how many errors are correctable: at the first pass the model misses 59 originals and 40 reformulations. For the 39 pairs it misses in both forms, the third pass recovers 28 originals and 29 reformulations. In 20 pairs it misses only the original and corrects 19 of these errors; in just one pair it misses only the reformulation.

A reformulation can change more than the need for a first lookup — one MuSiQue item asks about term limits in the original and the length of a term in the reformulation, yet both versions share an answer key. In the narrower check of 191 pairs in 2WikiMultiHopQA where a passage title replaces a single span and all surrounding text is identical, at pass one the model answers 166 questions correctly in each version, and at pass three it answers 182 originals and 181 reformulations correctly. Even here, much of the gain from depth persists when the question names the bridge.

_Table 7._ Ouro-2.6B accuracy (%) at one and three passes on paired questions (Mu & Wang, 2026, Sec. 7). Each reformulation aims to name the intermediate entity. Gains are in percentage points; the difference in gains subtracts before rounding. Pointwise 95% percentile intervals use 10,000 paired bootstrap samples. Some pairs share passages or wording.

| Dataset | Pairs | Original Pass 1 | Original Pass 3 | Original Gain | Reformulation Pass 1 | Reformulation Pass 3 | Reformulation Gain | Difference in gains | 95% CI |
|---|---|---|---|---|---|---|---|---|---|
| 2WikiMultiHopQA | 644 | 79.81 | 92.55 | 12.73 | 81.52 | 95.03 | 13.51 | −0.78 | [−2.95, 1.40] |
| MuSiQue | 461 | 87.20 | 96.96 | 9.76 | 91.32 | 97.83 | 6.51 | +3.25 | [1.30, 5.42] |

### What does a later query encode?

Mu & Wang (2026) test whether attention queries from pass three can correct errors when inserted into pass one, and whether those queries encode the bridge by transferring them to a different question.

First test — same-question correction. The authors select questions answered incorrectly at pass one and correctly at pass three, and at the final prompt position in every layer replace first-pass queries with third-pass queries from the same question or from a randomly reassigned question. Among the initial 1,105 questions, 134 errors qualify for Ouro-2.6B and 176 for Ouro-1.4B. Using the same question instead of a reassigned one raises the correction rate by 14.2 percentage points for the larger model and 1.1 points for the smaller one (Mu & Wang, 2026, Table 6). On 646 additional 2WikiMultiHopQA questions, 110 errors qualify for the larger model: same-question queries correct 31.8% of them versus 23.6% for reassigned queries, a difference of 8.2 percentage points (Bonferroni-adjusted 95% interval [1.8, 15.5]).

Second test — donor-bridge redirection. The authors pair questions that Ouro-2.6B answers correctly at pass three, add the donor's second passage to the recipient's prompt, and replace the answer in that passage, so following the donor's bridge, copying its original answer, and answering the recipient's question lead to distinct candidates. Across 711 pairs, the model selects the replacement answer 25.7% of the time with the edited passage alone, 26.2% with queries from an unrelated question, and 27.7% with the donor's queries (Mu & Wang, 2026, Sec. 7). The donor's advantage over unrelated queries is 1.5 percentage points, with a Bonferroni-adjusted 95% interval from −0.1 to 3.2 points. A late query can help correct an earlier error on the same question, but the evidence that it identifies the bridge is weaker.

### From relations to computational steps

One difficulty in interpreting the two-hop results is that the model can attend to both facts on its first pass. In the experiments of Chen (2026), a graph task imposes a strict order: an attention mask allows evidence to move at most one edge per pass, so on a ten-edge path the answer position cannot receive evidence from the far end in the first few passes. Supervising the answer at these early steps can interfere with learning to propagate that evidence. At width 256, mean accuracy over five runs on unseen ten-hop paths is:

| Supervision | Mean accuracy on unseen ten-hop paths |
|---|---|
| Final supervision | 84% |
| Supervision at every step | 51% |
| Intermediate losses weighted by 0.1 | 50% |

(Chen, 2026, Table 4.) In text, a model can attend to several links of a chain at once but must infer which ones belong together, so the number of steps in a written solution can differ substantially from the depth of the computation that produced it.

## 5.3. Mathematics and explicit intermediate steps

A mathematical derivation records partial results that a model might otherwise carry in its hidden state. This section first examines how accuracy varies with depth at a fixed output format, then asks how much of the derivation the model can perform internally.

Ouro illustrates why a depth comparison must specify which layers a pass includes. In Stage 1a of pretraining, both model sizes ran a 24-layer block eight times for three trillion tokens; following training instability, the authors reduced the number of passes to four. The 1.4B model retained the 24 layers, while the 2.6B model used two copies to form a 48-layer block (Zhu et al., 2025, Table 1 and Sec. 4.3.1). For the larger model, returning to eight passes at inference doubles the number of layer evaluations relative to Stage 1a, from 192 to 384.

![Figure 6. Varying inference depth in Ouro: (a) five-shot MMLU scores of the base models, (b) OlympiadBench scores of the Thinking models, (c) checkpoint–benchmark pairs exceeding their own four-pass scores.](images/source-p25-1.png)

_Figure 6._ **Varying inference depth in Ouro.** (a) Five-shot MMLU scores of the base models. (b) OlympiadBench scores of the Thinking models. The dotted line marks the four passes used from Stage 1b of pretraining. (c) We count checkpoint–benchmark pairs that exceed their own four-pass scores across six tasks per base model and four per Thinking model (Zhu et al., 2025, Tables 10–13). Counts use reported scores without a significance test.

Figure 6 shows how much the response to depth varies across tasks. Both base models attain their highest five-shot MMLU scores at four passes. On OlympiadBench, the 1.4B Thinking model peaks at five passes and the 2.6B Thinking model at four. Even the two math benchmarks evaluated with the same 2.6B Thinking checkpoint favour different depths: the fourth pass takes OlympiadBench accuracy from 75.56% to 76.44% but lowers accuracy on the 2024 American Invitational Mathematics Examination (AIME) from 70.33% to 64.70% (Zhu et al., 2025, Tables 10–13).

Among the 20 checkpoint–benchmark pairs, six exceed their own four-pass scores at five passes, two at six, two at seven, and none at eight. The count treats a 0.01-point increase on HellaSwag like any larger gain, and several comparisons share a checkpoint.

A small change in the mean can also conceal large shifts in opposite directions across tasks. For the 517M-parameter BaseLoop model trained with five passes through four layers, doubling inference depth changes the mean score across eleven benchmarks only from 37.87 to 37.11; under the authors' grouping, the mean drops from 62.80 to 52.11 on three knowledge benchmarks but rises from 28.52 to 31.49 on eight reasoning benchmarks (Zhuang et al., 2026, Tables 8 and 11).

**Covers:** Continuation of the permutation-transfer test before Section 4.6; Sec. 4.6 "Convergence, correctness, and stopping" (convergence across layers, dependence on the input, prediction retention and state freezing, corrections and new errors); Sec. 5 introduction; Sec. 5.1 "Language modeling and the use of context" including retrieval and recommendation; Sec. 5.2 "Composing facts and executing algorithms" including Table 7; opening of Sec. 5.3 "Mathematics and explicit intermediate steps" including Figure 6.
