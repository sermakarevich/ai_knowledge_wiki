> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Introduction: Composition vs. Refinement — What Extra Passes Do

**In one sentence:** Looped Transformers decouple computational depth from parameter count by repeatedly applying the same block, but an extra pass only helps a longer problem if it *composes* new operations rather than merely *refining* an estimate — a distinction that explains why supervising intermediate predictions can aid refinement yet hinder generalization to longer chains.

## Key points
- Three passes through a four-layer block give a computational depth of twelve layers with only four sets of weights; in general, with `P` unshared layers before and `Q` after a block of `B` distinct layers run for `R` passes, distinct layers are `L = P + B + Q` while executed depth is `D = P + BR + Q`.
- In *composition*, an intermediate result is essential to the next step yet reveals little about the final answer: to answer a two-lookup question the first pass must identify the entity to search for in the second lookup, connecting entities never directly linked in the input.
- In *refinement*, each pass updates an estimate of the final output: in image segmentation the first pass may already produce a plausible outline, which subsequent passes use to guide attention as they refine the boundary.
- Because of this difference, supervising intermediate predictions can aid refinement but hinder generalization to longer chains of operations, and when a task involves both processes, accuracy gains from additional passes may reflect refinement alone.
- A depth-generalization study must specify which quantity exceeds its training range: varying the number of views needed to connect two cameras tests how many rotations the model can compose, whereas varying passes on a fixed set of views tests only whether extra computation improves the estimate — a model can run for more passes without solving a longer problem.
- Passes can be allocated adaptively within a sentence: the Universal Transformer learned to give different tokens different numbers of passes, and tokens taking one, two, and three passes through four layers (`P = Q = 0`) need the same total work `W = 24` position–layer evaluations as two passes per token, yet a synchronous implementation needs three rounds instead of two.
- The camera example makes both operations concrete: two paths give rotation estimates of 20° (via camera B) and 24° (via camera D) from A to C, their mean is 22°, and starting at 20° each update moves halfway toward 22°.
- Early recurrent stacking already showed the parameter-efficiency trade-off: increasing both training and test depth from one to six passes raised BLEU from 23.89 to 25.84, close to a Transformer with six distinct layers on each side scoring 26.22.

---
## Abstract

> "When a model composes a sequence of operations, an intermediate result may be essential to the next step yet reveal little about the final answer. During iterative refinement, by contrast, each pass updates an estimate of the final output. This distinction helps explain why supervising intermediate predictions can aid refinement but hinder generalization to longer chains of operations."

The paper examines how architecture and training shape the use of intermediate results in language modeling, computer vision, multimodal reasoning, and embodied control. Its stated key challenge for evaluating inference-time scaling is: "to determine whether the model can also execute longer sequences of operations than those seen during training."

## 1. Introduction

In a conventional Transformer, increasing depth means learning and storing a new set of weights for each additional layer (Vaswani et al., 2017). Early machine-translation work instead fed the output of a block back into the same block: each application is one *pass*, and three passes through a four-layer block give depth twelve with only four sets of weights.

Once layers are shared, the number of passes can vary even within a sentence. The Universal Transformer learned to allocate different numbers of passes to different tokens (Dehghani et al., 2019). A chain-of-thought model extends computation by writing intermediate steps as additional tokens (Wei et al., 2022); a looped model can additionally devote more computation to each such step by re-running the shared block before predicting the next token (Geiping et al., 2025; Zhu et al., 2025).

The central difficulty is learning an update that remains useful as the number of passes grows. Training to predict an answer after a fixed number of passes gives little incentive to improve that answer on the next pass. Accordingly, in translation and image segmentation looped models can approach the accuracy of equally deep models with distinct weights, yet lose accuracy when run beyond their training depth (Dabre & Fujita, 2019; An et al., 2026b), whereas on some reasoning tasks accuracy continues to improve over a wide range of depths (Geiping et al., 2025; Zhuang et al., 2026).

### 1.1. What additional passes accomplish

|  | Composition | Refinement |
|---|---|---|
| Role of the intermediate result | Essential to the next step, but reveals little about the final answer | Already an estimate of the final output, improved on each pass |
| Example in the text | Two chained lookups: the first result identifies the entity for the second lookup (Zhang & Chen, 2026; Xie et al., 2026) | Segmentation: a plausible outline from pass one guides attention while the boundary is refined (An et al., 2026b) |
| Effect of supervising intermediates | Can hinder generalization to longer chains | Can aid refinement |

A single task can require both. Two cameras with no landmarks in common may each share landmarks with a third camera, so their relative orientation is estimated by composing two rotations (Pan et al., 2026); other cameras give alternative paths whose estimates need not agree, and reconciling them can improve accuracy (Chen et al., 2026d). Varying the number of views needed to connect two cameras tests how many rotations a model can compose; varying passes on fixed views tests only estimate improvement. Even when pass count varies during training, a test well above the mean may still fall within the training range (Geiping et al., 2025).

![Figure 3a: one model evaluation — the shared block is applied R times before readout, with the external input fixed](images/source-p6-1.png)

![Figure 3b: composing camera rotations — adding planar rotations along paths through B and D gives two estimates of the rotation from A to C](images/source-p6-2.png)

![Figure 3c: refining the rotation from A to C — starting at 20°, each update moves halfway toward the mean of 22°](images/source-p6-3.png)

*Figure 3 (panels a–c), as captioned in the source: "(b) Adding planar rotations along the paths through B and D gives two estimates of the rotation from A to C. (c) Starting at 20°, each update moves halfway toward their mean of 22°. The angles and update rule are illustrative."*

### 1.2. Scope and contributions

Previous surveys examined architecture–training–inference interaction (Le et al., 2026), comparisons under different resource constraints (Azizi et al., 2026b), and evidence for reusable computation (Lu et al., 2026c). This paper brings these together by tracing how models use intermediate results to compose operations and refine estimates across tasks (Figure 2 groups the research questions under Foundations, Applications, and Evaluation).

The role of an intermediate result has consequences for training: an early boundary estimate can be compared with the target, but an intermediate lookup may provide exactly what the next pass needs while revealing little about the final answer, so architecture and training must be examined for how they shape these intermediate states (Sections 2–4). The value of another pass also depends on the alternative use of the same time — generating another token (You et al., 2026), another denoising step (Chng et al., 2026), or acting before the scene changes (Tur et al., 2026) — compared in Sections 5–7, with quality-and-cost measurement over a complete task in Section 8. For visual and textual question answering the paper reanalyzes published results to ask how much a model gains by choosing a depth per question under a common budget (Sections 7.5 and 8.2), closing with open problems in learning reusable operations, allocating computation, and deciding when to seek new evidence (Section 9).

## 2. Origins and Evolution

Two machine-translation studies released in July 2018 illustrate the different aims of early weight sharing: recurrent stacking reduced model size by replacing a deep encoder and decoder with one shared layer in each (Dabre & Fujita, 2019), while the adaptive Universal Transformer used sharing to vary computation within a sentence, learning to stop updating some tokens while continuing others (Dehghani et al., 2019).

### 2.1. Recurrent computation and effective depth

Within one evaluation the external input `X` stays fixed (a token prefix, image patches, or a noisy sample with its conditioning at one diffusion step), while the state `H` is updated repeatedly — possibly in the input positions or in separate latent slots for intermediate results, and possibly including a separate memory for a provisional answer. The encoder `E` constructs a fixed representation `C = E(X)`; `I` initializes the state, the shared block `Fθ` updates it at each pass `r` using the same parameters, optionally receiving a pass signal `er` (as in the Universal Transformer) that may also specify the requested depth `R`, and `G` maps the final state to a prediction:

```
C = E(X),   H(0) = I(C),
H(r) = Fθ(H(r−1), C, er)   for 1 ≤ r ≤ R,
ŷ = G(H(R)).
```

Models vary in their use of `C`: Huginn supplies the encoded input on every pass and allows random state initialization (Geiping et al., 2025). If the block cannot revisit `C`, its state must retain any input information it will later need; access to `C` frees the state to represent a partial solution. For partial sharing the block is written `Fθ,ϕr` (shared `θ`, pass-specific `ϕr`), and running beyond the last assigned pass then requires a rule for reusing or extending the adapters (Lu et al., 2026c, Sec. 2.3).

**Parameter sharing and computational cost.** Let `Ei` be the pass used for prediction at position `i` and `Ri` the count of all passes executed there (including work done for other positions); for consecutive updates starting at pass one, `Ei ≤ Ri`. With `P` unshared layers before and `Q` after a block of `B` distinct layers:

```
L = P + B + Q,        D = P + BR + Q,        W = n(P + Q) + B · Σᵢ Rᵢ
```

where `W` is the total number of position–layer evaluations over `n` positions. The three tokens of Figure 1c take one, two, and three passes through four layers (`P = Q = 0`); that schedule and two passes per token both require `W = 24` evaluations, yet a synchronous implementation needs three rounds for the variable schedule and two for the uniform one, and the schedules can differ in how many query–key pairs attention must process. The counts also have limits: when position `i` attends to a deeper state elsewhere, the chain of operations behind its prediction can exceed `Di`, and `L` says little about storage if only part of a layer recurs or several layers share a bank of experts.

### 2.2. From recurrence in time to recurrence in depth

In a conventional recurrent encoder each update processes the next source word (Sutskever et al., 2014). Adaptive Computation Time (ACT, Graves, 2016) allowed updating the state several times before moving on, with a learned halting rule and a penalty discouraging unnecessary updates. Self-attention lets a position consult others on each pass, and as representations evolve the queries and keys change even though projection matrices stay fixed, so the result of one lookup can guide the next. In the adaptive Universal Transformer a position that stops updating retains its state so others can still attend to it, but freezing limits what they can retrieve: a state sufficient for the current token's prediction may still need to change to supply information to a later token. PonderNet instead combines expected prediction loss with a penalty for deviating from a prior over stopping times (Banino et al., 2021).

### 2.3. Sharing parameters under a storage constraint (opening)

Weight sharing can also reduce model size when all tokens receive the same number of passes. Each row of the source's Table 1 follows one model repeating a single encoder layer and a single decoder layer, with the pass count applied to each side separately:

| Configuration | BLEU |
|---|---|
| Train and test at 1 pass, rising along the diagonal to 6 passes | 23.89 → 25.84 |
| Transformer with six distinct layers on each side | 26.22 |

Along the diagonal, increasing both training and test depth from one pass to six raises BLEU from 23.89 to 25.84, against 26.22 for the six-distinct-layers-per-side Transformer (Dabre & Fujita, 2019).

**Covers:** Title, abstract, contents, §1–§1.2 (Introduction: what additional passes accomplish; scope and contributions) and §2–§2.3 opening (Origins and Evolution: recurrent computation and effective depth, recurrence in time vs. depth, sharing parameters under a storage constraint), preprint pp. 1–6.
