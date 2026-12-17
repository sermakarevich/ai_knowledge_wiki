> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Design, Training, and Optimization

**In one sentence:** Whether looping helps depends jointly on initialization and low-rank adaptation, truncated gradients, residual growth and stability, intermediate supervision and halting, token routing, and how saved capacity is reallocated — and different depth-scaling laws can implement different algorithms.

## Key points
- Among strictly tied Gemma, TinyLlama, and Pythia variants further trained on SlimPajama, selecting layers at intervals through the original stack gave the best mean few-shot performance; with low-rank corrections, mean initialization plus approximating the residual could outperform layer selection, but adding corrections to selected layers sometimes reduced accuracy.
- A frozen block applied $R$ times can be damped as $h \leftarrow h + [g(h)-h]/R$ (Eq. 5): if $g(h)-h$ stayed constant, the $R$ updates would exactly equal one application of $g$, but in general the total displacement is the mean of the $R$ residuals and changing $R$ can change every subsequent residual.
- Detaching before the last $k$ passes removes all gradient terms with $r \le R-k$; for Ouro-1.4B at four passes with $k=2$, the median relative gradient discrepancy $\|g-g_k\|_2/\|g\|_2$ was 0.81 over 16 held-out GSM8K sequences, yet Xiong et al.'s cost-matched comparison still favored the four-pass fullbackprop model (2.2642 nats/token) over the eight-pass last-two model (2.2778) at nominal 240M scale after 17.2 billion tokens.
- Even weak positive alignment of residual increments changes growth: for unit increments with mean pairwise inner product $\epsilon>0$, $\|\sum_r\delta_r\|^2 = R+\epsilon R(R-1)$, so for fixed $\epsilon$ the norm eventually grows linearly with $R$ rather than as $\sqrt{R}$.
- Local stability is not the same as useful prediction: Parcae's multipliers $\exp(-a_j\Delta_j)\in(0,1)$ attenuate a perturbation along the linear path, STARS estimates dynamics with one Jacobian–vector-product power iteration, a perturbation near an attracting fixed point can still grow transiently, and suppressing perturbations can erase an intermediate result the readout needs.
- Learned halting redistributes, not just weights, supervision: with $q_1=q_2=q_3=1/2$ over four passes only one-eighth of exit mass reaches pass 4, and "Encouraging a spread of exit depths need not encourage early exits."
- Simple exit rules can match learned gates: hidden-state change thresholding gave Ouro-1.4B 72.9% on held-out HellaSwag at mean readout depth 3.13 versus the gate's 72.8% at 3.94.
- Depth is not free capacity: Schwethelm et al. fit $N_{\mathrm{eff}} = N_{\mathrm{once}} + R^{\phi}N_{\mathrm{rec}}$ with $\phi=0.46$ for dense models, so four passes give a recurrent block $4^{0.46}\simeq1.89$ times its parameter count in fitted capacity while still storing one copy and executing it four times.

---
## Initialization, low-rank corrections, and extending depth

The chunk opens mid-argument. Among strictly tied variants of Gemma, TinyLlama, and Pythia, **selecting layers at intervals through the original stack** gave the best mean few-shot performance after further training on SlimPajama (Bae et al., 2025a, Sec. 3.4). With low-rank corrections available, **initializing from the mean and approximating the residual could outperform layer selection**; adding corrections to the selected layers sometimes reduced accuracy.

**Extending the depth of a pretrained model.** To add depth while retaining existing layers, McLeish et al. (2026) gradually increase the mean pass count during continued training. A training-free alternative scales the change in state at each pass (Chen et al., 2026a, Eq. 10). For a frozen block $g$ applied $R$ times, a damped Euler update replaces $h \leftarrow g(h)$ with

$$h \leftarrow h + \frac{g(h)-h}{R}. \qquad (5)$$

If $g(h)-h$ stays constant, the $R$ updates together give exactly the result of applying $g$ once. In general the residual changes at each step and the total displacement equals the mean of the $R$ residuals. Changing $R$ alters the first step and can change all subsequent residuals.

## Gradient propagation across passes

During training, the cost of additional forward passes can be offset by shortening backpropagation. Consider a fixed sequence of differentiable updates with a terminal loss $\ell_R$ that depends on $\theta$ only through $H^{(R)}$. Assume $C$ and $H^{(0)}$ are independent of $\theta$. For vectorized states, let $J_r = \partial H^{(r)}/\partial H^{(r-1)}$, and let $K_r$ be the derivative of $F_\theta$ with respect to $\theta$ at pass $r$ with the incoming state held fixed. Each term measures the contribution of one use of the shared weights; for $r=R$, the empty product of state Jacobians is the identity.

**Detaching the state before the last $k$ passes removes all terms with $r \le R-k$.** The earlier passes still determine what the last $k$ passes receive, but the loss no longer differentiates through those earlier updates. If a separate encoder produces $C$, the final passes can still train it through their direct access to $C$, as in Huginn's prelude (Geiping et al., 2025).

The discrepancy between the full gradient $g$ and its truncated counterpart $g_k$ can be large. Merin (2026, Sec. 2 and Table 1) measures $\|g-g_k\|_2/\|g\|_2$ over all model parameters, one sequence at a time. **For Ouro-1.4B with four forward passes and $k=2$, the median discrepancy is 0.81 over 16 held-out GSM8K sequences.** The measurement uses a terminal loss at a fixed checkpoint; during training, Ouro also supervises earlier predictions.

Whether truncation improves the final model depends on how the savings are used:

| Study / setting | Comparison | Result |
|---|---|---|
| Xiong et al. (2026, Fig. 10) | Fixed 4 or 8 forward passes; fitted loss curves | Favor backpropagating through the last two passes and using part of the savings to train a larger model |
| Xiong et al. (2026, Table 6) | Model size fixed; savings spent on more forward passes. If backpropagating through a pass costs twice executing it, 8 forward passes with gradients through the last 2 cost as much as 4 with full backprop | Four-pass schedule achieves lower loss in **all five** comparisons at matched model size, token count, and training FLOPs |
| Xiong et al. (2026, Table 6) | Nominal 240M scale, after 17.2 billion tokens | Four-pass validation loss **2.2642 nats/token** vs eight-pass **2.2778** |

Activation memory and inference cost can still differ in the truncated-gradient comparisons.

## Accumulation of residual updates

Sharing weights can also affect the scale of the state during the forward computation. Even small residual updates can accumulate rapidly if they point in similar directions. For increments $\delta_1,\ldots,\delta_R$ at one position,

$$\Bigl\|\sum_{r=1}^{R}\delta_r\Bigr\|^2 = \sum_{r=1}^{R}\|\delta_r\|^2 + 2\sum_{r<s}\langle\delta_r,\delta_s\rangle. \qquad (7)$$

If the increments have norms bounded above and away from zero and the cross term is negligible relative to the sum of squared norms, the norm of the sum grows as $\sqrt{R}$. **Even weak alignment can change this rate.** For unit increments with mean pairwise inner product $\epsilon > 0$, the squared norm is $R + \epsilon R(R-1)$; for fixed $\epsilon$, the quadratic term eventually dominates and the norm grows linearly with $R$.

At initialization, Wang et al. (2026b) observe positive alignment in a tied model and much weaker correlations in an untied counterpart. They use separate scaling factors for the number of distinct layers and the number of repetitions; these factors affect the updates learned during training. Damping in Equation (5) rescales an update after training.

## Local stability

The Jacobians that carry gradients backward also determine whether successive passes amplify or attenuate a small perturbation to the recurrent state.

**Parcae** (Prairie et al., 2026) controls how much of the preceding state enters the residual stream. It uses a negative diagonal matrix in continuous time; discretization with positive step sizes gives multipliers $\exp(-a_j\Delta_j)$ with $a_j,\Delta_j>0$. Each multiplier lies between zero and one, so the linear term attenuates a perturbation along this path. The nonlinear Transformer layers can still amplify the perturbation enough to offset that effect.

**STARS** (Yang et al., 2026d) penalizes instability in the learned transition at sampled depths. For a differentiable update that is the same at every step, a fixed point is locally attracting if the Jacobian there has spectral radius below one — equivalently, all eigenvalues must have modulus below one. Even near an attracting fixed point, a perturbation can grow for several passes before decaying. STARS estimates the local dynamics with one power iteration using a Jacobian–vector product. A single iteration can miss directions of transient growth, and the sampled states may be far from a fixed point.

To relate stability to prediction, let $J_{r\to R} = J_R \cdots J_{r+1}$; its transpose appears in Equation (6). To first order, a perturbation $\Delta H$ at pass $r$ changes the terminal state by $J_{r\to R}\Delta H$ and the loss by the inner product of this vector with the terminal loss gradient. A small displacement can matter greatly in a direction to which the readout is sensitive. Conversely, a block that suppresses perturbations can erase an intermediate result needed to complete the computation.

## 3.4. Intermediate supervision and learned halting

Stability gives little assurance about the quality of early predictions when only the last pass receives supervision. To train several exits, one can assign a fixed weight to each loss or learn a gate that weights the losses and selects an exit at inference time.

### Supervision at multiple depths

For a common target $y$, let $\ell_r$ denote the loss at pass $r$. With fixed nonnegative weights $a_r$ summing to one, the objective $\sum_r a_r\ell_r$ supervises each exit for which $a_r>0$. Matching the predictions at two exits still leaves the model free to represent those predictions in different ways.

Suppose the readout uses only the direction $h/\|h\|_2$ of a nonzero state $h$. Doubling $h$ leaves the prediction unchanged but halves the relative size of a fixed residual update; a later pass may then have less influence on the prediction. Sharma & Vu (2026) demonstrate this effect in pre-normalized residual networks without normalization between passes, and compare changes to the readout, norm penalties, and alternative state transitions.

### Learning a distribution over exits

PonderNet and Ouro allow the training loss to depend on the probability of exiting at each pass (Banino et al., 2021; Zhu et al., 2025). Let $q_r$ be the conditional probability of stopping upon reaching pass $r$. Under the convention that any remaining probability goes to the last pass ($q_R=1$), the probability of first exit at $r$ is

$$\pi_r = q_r \prod_{s<r}(1-q_s). \qquad (8)$$

With four passes and $q_1=q_2=q_3=1/2$, only one-eighth of the mass reaches the fourth pass. If $\pi_r$ also determines the weight of $\ell_r$, an exit that performs well early in training can attract still more supervision.

Regularization can keep other exits from losing nearly all their training signal. Fix the losses for one example; let $u$ be a positive reference distribution over exits and $\beta>0$ control the penalty for departing from it. Minimizing $\sum_r \pi_r\ell_r + \beta\,\mathrm{KL}(\pi\|u)$ over all exit distributions gives

$$\pi_r^{\star} = \frac{u_r \exp(-\ell_r/\beta)}{\sum_{j=1}^{R} u_j \exp(-\ell_j/\beta)}. \qquad (9)$$

The optimum favors exits with low loss or high prior probability: expanding $\beta\,\mathrm{KL}(\pi\|\pi^{\star})$ gives the objective plus a constant independent of $\pi$, and the divergence vanishes at $\pi=\pi^{\star}$. At inference, the gate must estimate which exits to favor from the available states without knowing the target.

PonderNet uses a truncated geometric prior and samples an exit (Banino et al., 2021, Secs. 2.3–2.5). Ouro subtracts a multiple of the entropy of $\pi$ from the expected loss (Zhu et al., 2025, Sec. 3.3). For fixed $R$, this is equivalent up to a constant to using a uniform $u$ in Equation (9). At the optimum, two exits with equal losses then receive equal mass, even if one takes many more passes to reach. **Encouraging a spread of exit depths need not encourage early exits.**

### When to continue

A gate deciding whether to continue needs to estimate a benefit that may emerge several passes later. In a subsequent training stage, Ouro freezes the language model and fits its gate to changes in token loss. For $r\ge2$, the soft target for continuing increases with $\max(0,\ell_{r-1}-\ell_r)$ (Zhu et al., 2025, Eqs. 5–6). This quantity measures the gain from the pass just completed. When a question requires two lookups, the first can identify the right entity without reducing the answer loss; the gain may appear only after the next pass retrieves the requested fact.

At inference, Ouro reads out its answer at the first pass where the cumulative exit probability reaches a threshold. On MMLU the refitted gate performs best among the reported rules at comparable mean depths, although a threshold on changes in hidden states is competitive at intermediate budgets (Zhu et al., 2025, Fig. 5). The resulting depths describe when the decoder reads out its predictions — "Whether it can omit the remaining updates is a separate question (Section 8.4)."

A gate can learn to select among existing predictions, but training it jointly with a model can also change the predictions themselves. On the MANO modular arithmetic task, Popescu et al. (2026a, Sec. 5.4) freeze the backbone and prediction head before fitting a new gate. When the model was originally trained with a fixed prior, the new gate recovers useful early exits. When the original gate and model were trained together, refitting yields little further improvement.

Simple rules can match a learned gate in some settings. On fixed Ouro trajectories, the same authors calibrate thresholds on validation data (Popescu et al., 2026a, Table 3):

| Model / task | Simple rule | Learned gate |
|---|---|---|
| Ouro-1.4B, held-out HellaSwag | Euclidean change in hidden states: **72.9% at mean readout depth 3.13** | **72.8% at 3.94** |
| Ouro-1.4B, MMLU | Cosine rule: 67.3% | Gate slightly exceeds it: **67.6%** |
| Ouro-2.6B, MMLU | Largest predicted probability: **74.7% at 3.30** | **74.4% at 3.33** |

### Assigning credit to intermediate predictions

Learning when to exit requires comparing predictions across passes. Learning from a completed solution raises a related problem of assigning credit to the passes that produced it. RLTT computes a single advantage from the reward for the whole solution (Williams et al., 2026) and applies the advantage to the log probabilities of the emitted tokens at several depths. A successful solution can reinforce predictions at several exits even if only one of them changed the answer.

LoopRPT gives each pass its own reward during continued pretraining (Tang et al., 2026, Sec. 3.3). A teacher formed by averaging past model weights selects a reference depth for each token. At every pass, the reward compares the student's log probability for the target token with the teacher's at the reference depth. A second term favors earlier predictions and penalizes later ones; its magnitude scales with the distance from the reference depth and is weighted by the teacher's uncertainty.

| LoopRPT vs continued next-token training from same checkpoint (Tang et al., 2026, Table 3) | 1.4B parameters | 2.6B parameters |
|---|---|---|
| MATH500 accuracy: next-token baseline → LoopRPT | 29.4% → **37.0%** | 43.2% → **43.5%** |

The runs use the same data and number of steps, but generating the teacher's predictions and the noisy training trajectories also costs computation.

LoopOPD uses the final pass as the teacher. On prefixes generated by the student, it distills the terminal next-token distribution into earlier passes; one variant freezes the teacher and another updates it during training (Wang et al., 2026e). The usefulness of the final prediction as a target depends in part on how often it corrects an earlier error and how often it overturns a correct answer. The difference in mean accuracy can conceal high rates of both events (Section 4.6).

## 3.5. Token-level routing and context access

A decision to stop updating one token affects the context available to others. In the adaptive Universal Transformer, other positions can still attend to the state a token retains when it stops (Dehghani et al., 2019). Mixture-of-Recursions separates the choice of which positions to update from the choice of which states those positions can read.

Under **token-choice** routing, each position selects its depth at the outset. Under **expert-choice** routing, each depth receives a fixed number of positions (Bae et al., 2025b). The latter makes batch sizes predictable but can leak information about future tokens during autoregressive training: if only the highest-scoring token receives a second pass, a later token can displace an earlier one even with a causal attention mask. Auxiliary routing and regularization help the model approximate these selections at inference without reading future tokens.

At each depth, attention can be restricted to active positions or use first-pass keys and values from all causally available positions. Using first-pass states preserves a wider context but can require more attention scores and leaves the model reliant on earlier features (Section 8). In the 360M-scale ablation of Bae et al. (2025b, Fig. 4c), sharing first-pass keys and values **raises** negative log likelihood under expert-choice routing but **lowers** it under token-choice routing; wider access to earlier context may compensate for routing errors, as the authors suggest. Because the cache policy also applies during training, it can change which routes the model learns in the first place.

One way to test whether the router chooses the right tokens is to shuffle their assigned depths while preserving the number of tokens at each depth. For a 140M-parameter model supervised at each pass, shuffling raises loss from **1.2202 to 1.2285 bits per byte** (Wu et al., 2026, Table 5) — a difference of 0.0083 bits per byte that includes any effect on the context available to other positions.

## 3.6. Scaling under resource constraints

Routing determines how much of a model each token uses. Across models, scaling studies ask how far repeating a block can substitute for adding parameters and how best to use the space that sharing frees up.

One approach fits validation loss as a function of data and a proxy for model capacity. In comparisons at a fixed execution depth, Schwethelm et al. (2026a) use the proxy

$$N_{\mathrm{eff}} = N_{\mathrm{once}} + R^{\phi}N_{\mathrm{rec}}, \qquad (10)$$

where $N_{\mathrm{rec}}$ counts distinct parameters in the recurrent component, including those used for input injection, and $N_{\mathrm{once}}$ counts the remaining non-embedding parameters. For the dense models in this study, $\phi = 0.46$. With four passes, the recurrent block contributes $4^{0.46}\simeq1.89$ times its parameter count to the fitted capacity. The model still stores one copy of the block and executes it four times.

In a sparse model, the space saved by sharing can accommodate more experts. SMELT studies this trade-off (Wang et al., 2026c): the authors vary width, expert count, and recurrent middle stack to approximately match a conventional MoE in operations per token, non-embedding parameters, and cache size. They estimate a lower limit on the loss for each architecture and subtract it from the observed loss; the remaining loss declines more steeply with training compute for the recurrent design, although the slope is sensitive to those estimates and the limited range of runs. As Lu et al. (2026c, Sec. 6.6) emphasize, the sparse comparison changes both the use of recurrence and the allocation of the saved capacity.

At similar parameter and operation budgets, Bai et al. (2026, Tables 1–2) compare three ways to allocate capacity:

| Allocation vs adding experts (Bai et al., 2026) | Effect on mean loss |
|---|---|
| Adjusting depth and width | Lowers mean loss by **0.0007** across 20 validation sets |
| Redistributing capacity between attention and feedforward layers | Raises mean loss by **0.0112** |

The ranking varies across datasets. In larger runs trained on a trillion tokens, two architectures improve mean scores across four benchmarks by **1.16 and 2.29 percentage points** over paired nonrecurrent baselines. Both combine additional experts, gated recurrent updates, and a residual connection between stages, leaving the contribution of each change unresolved.

### Data-limited training

When data are scarce, a model can spend additional computation on each example or read the corpus more times. Gülbahar et al. (2026, Table 1) compare two models with factorized embeddings over ten epochs on a 10% subset of the 100-million-word BabyLM corpus:

| Model (Gülbahar et al., 2026) | Mean across BLiMP, COMPS, and LAMBADA pass@5 |
|---|---|
| 27.6M parameters, 16 passes | **45.80** |
| 28.7M standard model | 45.07 |
| Standard model extended to 146 epochs (to match estimated cost of the recursive model; Table 6) | 41.47 |

On this small corpus, spending more computation on each example proved more effective than rereading the data. Scaling curves describe how loss changes on average as models grow; explaining why an extra pass helps on one task and hurts on another requires a closer look at the operations the block learns.

## 4. Capabilities and Mechanisms

Several algorithms can solve the same task, sometimes at very different depths. To find the eighth successor of A in a linked list, a query can follow eight links in sequence (Figure 5). If the records themselves can change, each record can replace its pointer with the one stored at its destination. Updating the records in parallel doubles the distance covered by each pointer in every round. After three rounds, the pointer at A leads directly to the answer.

![Figure 5 — Two ways to find the eighth successor of A: eight sequential lookups with fixed links, versus three rounds of parallel shortcut updates doubling hops from 1 to 2 to 4 to 8](images/source-p16-1.png)

*Figure 5 (chunk caption): (a) With fixed links, a query follows eight pointers to reach I. (b) Each record replaces its pointer with the one stored at its destination (Equation (11)). The distance covered by a pointer doubles each round. Only the updates needed to construct the shortcut from A to I are shown. The three rounds count updates to the records after initialization.*

Freezing the records rules out this parallel algorithm while leaving sequential traversal intact. Such differences in the resources that algorithms require offer a way to test which procedure a model has learned. The chunk first examines what is possible under different constraints on computation and memory, then considers how to identify a learned procedure by intervening on intermediate states.

### 4.1. Expressivity under computational constraints

**State-dependent control flow.** A shared block can execute different instructions on successive passes. In the construction of Giannou et al. (2023), attention retrieves an instruction and its operands by address. The block updates memory and advances a program counter that identifies the next instruction. The weights implement an interpreter, while the program supplied in the input determines which operations it performs.

The input format determines how a model can find its operands. For graphs, Back de Luca & Fountoulakis (2024) give additional attention heads access to the adjacency matrix and its transpose, so an edge can then be read directly. Subject to limits on numerical precision and graph size, the resulting constant-width block can simulate breadth-first search, depth-first search, and Dijkstra's algorithm.

**Parallel work and sequential depth.** A computation may require many operations but only a few sequential steps. A balanced expression tree with $n$ leaves and a binary operation at every internal node contains $n-1$ operations. With enough storage, a model can evaluate all nodes at one level in parallel and finish in $O(\log n)$ stages. A written trace that records each result separately takes $O(n)$ steps. A chain evaluated in its prescribed order offers no such opportunity for parallelism because each operation needs the preceding result.

For polynomial-size computation graphs, Xu & Sato (2026, Theorems 3.5–3.6) quantify the cost of this parallelism. Suppose a network with at most $f$ parameters can approximate each node operation to the required accuracy at logarithmic precision, where $f$ is polynomial in input length and inverse error. For a graph of size $S$ and depth $d_G$, a chain-of-thought model can simulate one node at a time in $O(S)$ steps using $O(f)$ parameters. The looped construction reserves enough parameters to process an entire level at once: it takes $O(d_G)$ passes with $O(Sf)$ parameters. Both results give sufficient resources and allow a different model at each input length.

Another way to process more operations at once is to add positions while keeping the width fixed. To decide whether one vertex can reach another in a graph with $n$ vertices, Merrill & Sabharwal (2025, Theorem 2) use the adjacency matrix, unary encodings of the two vertices, and $n^3$ extra positions. The model maintains a matrix of known connections, initially linking each vertex to itself and its immediate neighbors. Position $(i,k,j)$ tests whether the matrix records paths from $i$ to $k$ and from $k$ to $j$; taking the logical OR over $k$ doubles the maximum path length covered by the matrix. With 17 initial layers, a two-layer block repeated $\lceil\log_2 n\rceil$ times, and one final layer, Equation (2) gives $D = 18 + 2\lceil\log_2 n\rceil$. The number of passes grows logarithmically with $n$, but the workspace grows cubically. Table 3 in the source summarizes how different constructions trade space and computation within a pass for fewer sequential steps.

**Covers:** Opening fragment on low-rank corrections and initialization through "Extending the depth of a pretrained model," gradient propagation, residual accumulation, and local stability; Sec. 3.4 (intermediate supervision and learned halting), Sec. 3.5 (token-level routing and context access), Sec. 3.6 (scaling under resource constraints, including data-limited training); and the start of Sec. 4 (Capabilities and Mechanisms) and Sec. 4.1 (expressivity under computational constraints), including Figure 5.
