> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Origins: Recurrence and Parameter Sharing
**In one sentence:** Sharing weights across passes saves parameters, but a looped model learns a depth-specific procedure — what is shared, what repeatable operation it learns, how intermediate results are carried, and who chooses the depth determine whether extra passes help or hurt.
## Key points
- Recurrent stacking is depth-specific: on English-to-Japanese translation, a model trained for 1 pass scores 23.89 BLEU at 1 pass but only 0.88 at 6 passes, while a model trained for 6 passes scores 25.84 at 6 passes, falls to 24.87 at 8, and collapses to 2.56 at 1 (Table 1).
- Which weights to share matters more than sharing everything: ALBERT-base with distinct layers had 89M parameters and a mean score of 81.6; sharing attention alone saved 25M with score 81.7, sharing only feedforward layers saved 51M but dropped the score to 80.2, and sharing both left 12M parameters at 80.1.
- A shared block must learn a repeatable operation, not just a fixed-depth function: e.g. a maze solver repeatedly marks newly reachable adjacent cells, and probes of looped Transformers recovered quantities used in least-squares estimation, while a simpler linear-attention analysis identifies preconditioned gradient descent.
- Depth can be set at different times by different actors: Huginn samples the number of passes during pretraining and lets the user choose depth at inference, Ouro learns a distribution over exits, and Mixture-of-Recursions routes individual tokens through shared layers.
- Intermediate results can be carried in extra positions, in the vocabulary distribution, or in a separate latent state: PonderLM's full-vocabulary feedback is $\sum_v p_v u_v$ (restricted to the top 100 tokens in the main experiments, costing $s+1$ model calls for $s$ feedback steps), and TRM refines a latent state before revising a provisional answer.
- Execution order changes the computation even with the same block and passes: in MiMiMo, a cycle $U,V,U,V$ beat applying each layer twice in succession $U,U,V,V$ (DeepSWE pass rate 38.9% vs 22.7%, validation loss 0.560 vs 0.587, both at 69 layer evaluations after 67B tokens), while in English-to-German translation the order difference was small and changed sign with depth.
- Selective sharing recovers most of the benefit of independent copies: MiMiMo shares experts (98% of parameters in the repeated layers, limiting size growth to 0.74% vs 38% for independent copies) but keeps per-pass attention, routing, and normalization, reaching 44.0% DeepSWE vs 37.2% for full sharing and 45.1% for independent copies.
- Access to the input, earlier states, and a depth/budget signal shapes what passes can do: rereading the prelude raised HumanEval+ pass@1 from 28.66% to 34.15% but lowered MATH500 from 32.8% to 29.2% in one fixed-layout comparison, and a depth curriculum (2 passes for the first 67% of training, then uniform 1–16) cut estimated training computation by 45.3% while keeping mean negative log-likelihood over depths 1–16 within 0.5% of uniform sampling.
---
## Reading across a row: recurrent stacking (Table 1)

Reading across a row (weights fixed, test-time passes varied) gives a different picture from reading down a column. The model trained for one pass scores only 0.88 BLEU when run for six. Even the model trained for six passes falls to 24.87 at eight passes and 2.56 at one. Sharing weights made these models compact, but each performed best at the depth it had learned to use.

_Table 1._ English-to-Japanese translation on the Global Communication Plan corpus (Dabre & Fujita, 2019, Fig. 3(1), AAAI version). Bold scores give BLEU at the depth used for training. Each row holds the weights fixed.

| Training passes \ Test passes | 1 | 3 | 6 | 8 |
| --- | --- | --- | --- | --- |
| 1 | **23.89** | 12.33 | 0.88 | 0.21 |
| 3 | 11.32 | **25.02** | 22.63 | 20.03 |
| 6 | 2.56 | 20.61 | **25.84** | 24.87 |

## Which weights to share

The savings from sharing depend on which parts of a layer carry the most parameters. ALBERT factorized the embedding matrix and tested several ways of sharing the remaining weights across depth (Lan et al., 2020, Table 4). With 128-dimensional embeddings and distinct layers, ALBERT-base had 89 million parameters and a mean score of 81.6 across five benchmarks.

| ALBERT-base variant (128-dim embeddings) | Parameters | Mean score (5 benchmarks) |
| --- | --- | --- |
| Distinct layers | 89M | 81.6 |
| Share attention only (saves 25M) | — | 81.7 |
| Share feedforward only (saves 51M) | — | 80.2 |
| Share both | 12M | 80.1 |

ALBERT learns the shared transformations from the outset. The layers of a pretrained model may already serve distinct purposes. Relaxed Recursive Transformers preserve part of that specialization through depth-specific corrections to a shared matrix (Bae et al., 2025a). In a sparse model, layers can share the same experts and specialize through the parameters that select and combine them (Qiu et al., 2026; Zeng et al., 2026b). Section 3.1 examines how these choices interact with the execution order.

## 2.4. Learning a repeatable computation

Choosing which weights to share leaves open what the shared layers should learn to do. In some tasks the structure of the problem suggests an operation that remains useful as the problem grows. A maze solver, for example, can mark the cells it can reach from the start. At each step it marks every adjacent cell it can enter without crossing a wall. Schwarzschild et al. (2021) studied whether recurrent convolutional networks trained on easy instances could exploit such regularities to solve harder ones.

More generally, the operation a block repeats can be the execution of a single instruction. In the construction of Giannou et al. (2023), each pass reads the next instruction in a program and updates the machine state. When only examples are available, the model must infer the procedure. Several procedures may agree on all training examples yet diverge on harder inputs.

Intermediate states can help narrow the possibilities. Yang et al. (2024) trained looped Transformers to predict function values from examples in a prompt. Some models continued to make stable predictions beyond the training depth. The authors fitted auxiliary predictors, or _probes_, to the hidden states and recovered quantities used in least-squares estimation. Several algorithms could produce these quantities. For a simpler linear-attention model, Gatmiry et al. (2024) identify conditions under which training yields a specific algorithm, a form of preconditioned gradient descent.

On discrete tasks we can often test a proposed algorithm one step at a time. For binary addition, it specifies the carry at each step (Fan et al., 2025). For an arithmetic expression, it specifies where to find the operands of each operation. The experiments in Section 4.4 direct attention to those positions while leaving the model to compute the values (Guilhot et al., 2026).

## 2.5. Recurrent language models at inference time

A language model working through a calculation can write down a partial result or retain it in a hidden state (Azizi et al., 2026b, Sec. 3.6). A chain of thought appends tokens that later positions can read (Wei et al., 2022). Coconut passes the preceding hidden state to the next reasoning position (Hao et al., 2025). A looped block updates existing positions. Unless it caches earlier states, it must retain what it needs in the evolving representation or recover it from the input.

Language models also differ in who sets the depth and when. Huginn samples the number of passes through a recurrent middle block during pretraining and lets the user choose a depth at inference (Geiping et al., 2025). Ouro learns a distribution over exits, the points at which the model can return a prediction (Zhu et al., 2025). Mixture-of-Recursions routes individual tokens through shared layers (Bae et al., 2025b). When tokens take different paths, the model must specify which versions of their keys and values remain visible to others.

## 2.6. Representations of intermediate results

Whether the depth is fixed or chosen at run time, a model needs a way to carry useful information from one step to the next (Chen et al., 2026c). Some models reserve additional positions for partial results. Others feed a distribution over words back to the same positions or keep a working state separate from the current answer.

**Additional sequence positions.** Even identical filler tokens give a model distinct positions at which to store intermediate results. On two synthetic tasks, 3SUM and 2SUM-Transform, Pfau et al. (2024) found that the benefit of these positions varied with training. On 3SUM, for example, filler tokens improved performance under some training conditions but offered no advantage over answering immediately when demonstrations showed the steps in sequence.

**Feedback through the vocabulary.** PonderLM keeps the tokens fixed and uses the next-token distribution to revise their input embeddings (Zeng et al., 2026a, Eqs. 4–7 and footnote 1). For probabilities $p_v$ and token embeddings $u_v$, the full-vocabulary feedback vector is $\sum_v p_v u_v$. The main experiments restrict this sum to the 100 most probable tokens at each position and add the resulting vectors to the running input embeddings. Including the initial prediction, $s$ feedback steps require $s+1$ model calls.

If nearly all the probability mass lies on one token, the feedback vector approaches that token's embedding. Otherwise, redistributing mass among alternatives can change the update without changing the most likely token. The Baton models in Section 5.2 use this property to carry evidence about a candidate entity across lookups.

**Latent state and answer refinement.** In the Hierarchical Reasoning Model, a lower module updates its state several times before an upper module updates its own (Wang et al., 2025). The Tiny Recursive Model (TRM) separates the updates in time while using a single network (Jolicoeur-Martineau, 2025). Given the problem and a provisional answer, the network first refines a latent state over several iterations. It then uses the resulting state to revise the answer. The model can keep a prediction intact while it works out how to improve it.

TRM implements the same schedule with either attention or a multilayer perceptron to mix information across positions. Only the attention-based variant is a looped Transformer.

## 2.7. Depth beyond language

In speech and vision, the positions that hold intermediate results may correspond to acoustic frames, image patches, or latent features. A speech encoder can stop updating some frames while it continues to process others (Zhao et al., 2020). A vision encoder can keep every patch active but change which patches exchange information on each pass (Shen et al., 2022). A third option is to move the computation to a smaller set of latent positions that can repeatedly consult the image (Jaegle et al., 2021).

The information carried from one pass to the next can include features used to predict a grid (Wang et al., 2026f) or an explicit estimate of camera pose (Chen et al., 2026d). In generation and control, several passes may precede a single change in the external input. A denoiser can revise its image and text representations before the sampler updates the noisy image (Chng et al., 2026). A robot can revise a proposed action sequence before it moves (Tur et al., 2026).

## 2.8. Boundaries of the model family

**Partial weight sharing.** "We call a Transformer _looped_ when it repeatedly updates states at existing positions or latent slots while the external input stays fixed. At least part of the transformation must be shared across passes." Tying the input embeddings to the output classifier falls outside this definition. The same weights serve two functions, but neither updates the result of the other through a shared block.

**Iteration across model evaluations.** A model may generate a token, edit a sequence by inserting or deleting tokens (Gu et al., 2019), or receive the result of a tool call. In each case the next evaluation begins with a changed input. Similarly, a diffusion sampler can change both the sample and the noise level. For $S$ denoiser evaluations with $R_s$ internal passes in evaluation $s$, the total is $\sum_{s=1}^{S} R_s$. Two schedules with the same total can produce different outputs because only the sampler changes the noisy input.

**Equilibrium models.** A deep equilibrium model defines its output through a solution of $H^\star = F_\theta(H^\star, C)$ (Bai et al., 2019). To find that solution, a numerical solver may combine residuals from earlier steps and evaluate the transition several times per iteration. In Equation (1), the last state in a prescribed sequence defines the prediction. A finite sequence can yield a useful answer before the state converges (Section 4.6).

## 3. Designing and Training Looped Transformers

Section 2 defined a looped Transformer by the reuse of a block within a single evaluation. Even with the block and the number of passes fixed, the order in which the layers run can change the computation. For instance, a layer that retrieves candidates may be able to refine its search on a second pass if another layer has already compared the first set of candidates. Table 2 compares how models share weights, supply inputs to the block, and read out predictions. We examine how these choices and the training procedure shape the updates a block learns.

_Table 2_ groups models as follows: full and partial weight sharing (Recurrent stacking, ALBERT, Relaxed Recursive Transformers, MiMiMo); control of recurrent depth (Universal Transformer, Huginn, Ouro, Mixture-of-Recursions, LoopFormer); retention of intermediate results (PonderLM, Dreamer, TRM with attention); and task-specific refinement (LoopSight, Looped-DiT, LoopLook, RD-VLA).

## 3.1. Order of execution and parameter sharing

Suppose layer $U$ retrieves candidate answers and layer $V$ compares them. Using the terminology of Takase & Kiyono (2023), a _cycle_ applies the layers in the order $U, V, U, V$, while a _sequence_ uses $U, U, V, V$. In the cycle, the first comparison can guide the second search. In the sequence, both searches finish before the first comparison. Even for linear maps, the products $VUVU$ and $V^2U^2$ generally differ.

In English-to-German translation, the difference in BLEU between the two orders was small and changed sign with depth (Takase & Kiyono, 2023, Table 1). With six distinct layers per stack and twelve layer evaluations, the sequence scored 27.13 and the cycle 27.04. At eighteen evaluations, the same two orders scored 27.02 and 27.25, respectively. The scores average three runs and seven test sets.

**Selective weight sharing.** In the MiMiMo study, the authors compared the same two schedules on a software engineering task (Zeng et al., 2026b, Fig. 3 and Table E.1). Its pretrained mixture-of-experts (MoE) decoder has 47 layers numbered 0 through 46. Repeating layers 2 through 23 gives 69 layer evaluations in either order. After 67 billion tokens of fine-tuning on agent trajectories with full sharing, the cycle achieved a validation loss of 0.560 and a DeepSWE pass rate of 38.9%. Applying each layer twice in succession gave a loss of 0.587 and a pass rate of 22.7%.

A second comparison holds the cyclic order fixed and varies which parameters the two passes share. After 87 billion tokens, the DeepSWE pass rate is 37.2% with full sharing and 45.1% with independent copies (Zeng et al., 2026b, Sec. 3 and Table E.1). MiMiMo shares the experts but gives each pass its own attention, routing, and normalization parameters. It scores 44.0%, recovering 6.8 of the 7.9 percentage points gained by duplicating the entire block.

Experts account for 98% of the parameters in the repeated layers. Sharing them limits the increase in model size to 0.74%, compared with 38% for independent copies.

**Routing through shared experts.** Sharing experts still leaves room for specialization. A router chooses which experts process a token and how to combine their outputs. For a token with representation $h$ at pass $r$, the selected experts contribute

$$M_r(h) = \sum_{j \in S_r(h)} w_{rj}(h) f_j(h). \qquad (4)$$

Here $S_r(h)$ indexes the selected experts $f_j$ and $w_{rj}(h)$ gives the weight of expert $j$. Even a shared router can select different experts as $h$ evolves. To isolate the effect of specializing the routers themselves, we can compare their choices on the same token representation.

The Sparse Universal Transformer extends routing to attention. Its attention experts use distinct query projections and share the key and value projections (Tan et al., 2023). MoEUT also routes both attention and feedforward computation, grouping several layers into one recurrent unit (Csordás et al., 2024). In MoRE, adjacent layers draw on a common expert pool using separate routers and learned depth information (Qiu et al., 2026).

## 3.2. Information available across passes

**Persistent access to the input.** Which expert a router selects and what a layer retrieves both depend on the information available at the start of a pass. A block that can reread the input may recover details it has lost. In Huginn, a short stack called the _prelude_ computes the context $C$ in Equation (1) once. A linear adapter combines $C$ with the current state on each pass. A final stack, the _coda_, transforms the result for prediction (Geiping et al., 2025).

Reserving layers for the prelude and coda need not entail rereading the input. To examine the layout first, consider two models with 112 layer evaluations, 28 distinct layers, about 730 million parameters, and 336 billion training tokens (Huang et al., 2026a, Table 2). Repeating the full stack four times ($28 \times 4$) gives 20.8% on MATH500. Repeating twelve middle layers eight times, with eight independent layers on either side ($8 + 12 \times 8 + 8$), gives 32.8%. The second layout changes both the placement of the block and the number of passes.

A second comparison fixes the $8 + 12 \times 8 + 8$ layout and varies only whether the block rereads the output of the prelude (Huang et al., 2026a, Table 3). Restoring access on each pass raises HumanEval+ pass@1 from 28.66% to 34.15% but lowers MATH500 accuracy from 32.8% to 29.2%. On MATH500, the advantage of the recurrent middle block over the repeated full stack persists even though rereading the input hurts performance.

**Access to earlier states.** Rereading the input may recover a fact, but reconstructing an intermediate result can take several passes. In Dreamer, each token can attend directly to its earlier states (Knupp et al., 2026, Sec. 3.3). A later query chooses which of these states to retrieve. Their storage grows with depth, but the decoder can release them when it finishes processing the token. Keys and values used in causal attention must remain available to later tokens.

To keep memory use independent of depth, InfiLoop stores a weighted average of past states, scoring each state as it arrives and discounting earlier contributions geometrically (Li et al., 2026b, Sec. 3). A vector and a scalar per position suffice to update the average exactly, at the cost of some flexibility. Once two states enter the average, each later pass discounts them by the same factor, fixing their relative weight before the next query arrives.

**Depth and budget information.** Without a step signal or pass-specific weights, a deterministic block produces the same update whenever it receives the same state and context. To make its behavior depend on which pass it is executing, the Universal Transformer encodes the step index separately from token position (Dehghani et al., 2019). A pass-specific adapter can serve a similar purpose.

Some models also receive the planned depth. LoopFormer supplies a normalized time and a step size and encourages short and long runs to agree on the final prediction (Jeddi et al., 2026). A run planned for four passes can then differ from the first four passes of a run planned for eight. Comparing predictions at passes four and eight of the longer run measures the benefit of continuing. Comparing the final predictions of the two runs measures the effect of choosing a budget in advance.

## 3.3. Initializing and optimizing repeated layers

**Training depth and supervision.** Learning to work with different budgets involves three choices. The _forward horizon_ determines how many passes the model executes during training. The _backward horizon_ determines how many of those passes receive gradients from a given loss through the recurrent state. A third choice is where to apply that loss. Even a loss applied only at the last pass can send gradients through every preceding pass.

Huginn varies the forward horizon by drawing the number of passes as one plus a Poisson variable with a lognormally distributed rate (Geiping et al., 2025). Short runs are common, but some runs are much longer than the mean. A test run can exceed the mean training depth and still lie within the range of depths seen in training. Raising the mean also reduces the number of training tokens that fit in a fixed compute budget.

**Depth curricula.** One way to limit this cost is to introduce variable depth late in training. In experiments on 200M-parameter models trained on 2.52 billion tokens, Piterbarg et al. (2026) use two passes for the first 67% of training and then sample uniformly from one to 16 passes. Compared with uniform sampling throughout, this schedule reduces estimated training computation by 45.3%. Mean negative log likelihood over evaluation depths 1 through 16 stays within 0.5% of the baseline (Piterbarg et al., 2026, Fig. 2).

The average conceals a trade-off. With the same switch at 67%, starting with one pass gives a better first prediction than starting with two or four. From the third pass onward, the ranking reverses. An evaluation that gives equal weight to every depth may favor a poor curriculum for a service where most requests finish early.

**Adapting a pretrained stack.** A depth curriculum can shape a shared block from the start. Converting a pretrained model poses a different problem because the layers to be combined have already specialized. For matrices $W_1, \dots, W_R$ of the same shape, the mean $\bar{W}$ minimizes $\sum_r \|W_r - \bar{W}\|_F^2$. This criterion weights all directions equally, even those the inputs rarely activate. It also treats each error separately, although changing one layer changes the inputs to the next.

Relaxed Recursive Transformers combine a shared matrix with low-rank, depth-specific corrections (Bae et al., 2025a). One initialization truncates the singular value decomposition of $W_r - \bar{W}$ and stores the resulting low-rank approximation as a product $A_r D_r$. The effective matrix $\bar{W} + A_r D_r$ preserves the leading singular directions of the residual at the cost of storing a pair of factors for each layer.

The chunk ends mid-derivation here: the chain-rule gradient (Eq. 6) through the passes is only partially legible in the extraction, and the low-rank paragraph repeats at the end of the fragment.

**Covers:** Mid-§2 (Table 1 recurrent stacking; "Which weights to share") through §2.4–§2.8, and §3 introduction through §3.3 (partial, ending in Eq. 6).
