> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Mutable and read-only context, learnability, and depth generalization
**In one sentence:** Letting records themselves update in parallel makes pointer chasing exponential — up to $2^R-1$ hops (or $\lceil\log_2(k+1)\rceil$ passes for $k$ hops) instead of at least $k$ frozen passes — but whether a trained looped model realises that gain, and generalizes it to longer chains, depends on its mutable memory, its ability to find the right operands, and its position encoding.
## Key points
- Parallel record updates double the pointer jump each round: after $r$ rounds $a_r(i)=f^{\circ 2^r}(i)$, whereas a separate query on frozen records must spend one pass per hop.
- Xie et al. (2026, Theorems 4–5): in $R$ passes a query can cover up to $2^R-1$ edges if all records update in parallel, so a constant-width, single-head model at logarithmic precision traverses $k$ hops in $\lceil\log_2(k+1)\rceil$ passes; with a frozen cache at least $k$ passes are necessary under the stated bandwidth bound.
- Freezing records after $u$ of those passes still works — $u$ updating passes plus $\lfloor k/2^u\rfloor$ query passes (Xie et al., 2026, Corollary 4) — and can save total attention work, $O(un^2+n\lfloor k/2^u\rfloor)$ scores per head, even when it saves no rounds.
- Working memory is not the input length: simulating $R$ passes on a read-only input of length $n$ with $m$ mutable slots of width $d$ at $b$ bits per coordinate needs $O(mdb+\log n+\log R)$ bits (Zhang, 2026, Theorems 4.2 and 4.4), so a compressed loop cannot solve P-complete Boolean circuit evaluation if some polynomial-time problems need more space — while a chain-of-thought trace of polynomial length can.
- Zhou & Lu (2026) trade generated tokens for a smaller window: for a space-$s$, time-$t$ machine, $R=O(s^{1/k})$ passes per token give a window of $O(s/R)$ and $O(ts^{1/k}/R)$ generated tokens, yet each pass keeps its own cache and the caches together still occupy $\Theta(s)$ bits.
- Representability does not settle learnability: in Chen et al.'s (2025) vector-generation task the error after $R$ preconditioned gradient updates decays as $|\alpha|e^{-R/\kappa}$ ($\kappa=\lambda_{\max}/\lambda_{\min}$), a rate that is testable per eigenvector but that says nothing about how long learning those weights takes.
- Empirically, a repeated two-layer block beats its shallow control by 19.6–60.7 points and matches a deep untied control within half a point across four Saunshi et al. (2025) tasks — yet depth generalization fails sharply when chains exceed training length or position encodings interfere (e.g. 18.0% vs 90.6% exact match on 11–19 swaps, with vs without absolute sinusoidal encodings; Jung et al., 2026, Table 1).
---
## Mutable and read-only context
In the list example, let $f$ map each record to its successor and let the last record point to itself. Write $a_r(i)$ for the destination stored at record $i$ after $r$ rounds. Starting from $a_0(i)=f(i)$, the parallel update (Equation 11) applies the current pointer twice, so by induction $a_r(i)=f^{\circ 2^r}(i)$: the exponent counts successive applications of $f$.

In Figure 5b, A initially points to B. In the first round, A reads B's pointer to C while C builds a shortcut to E. The second round brings A's pointer to E and the third to I.

A separate query that starts at A needs one more round to reach I. It spends its first pass reading the pointer from A to B. As the records update in parallel, the query advances two hops to D and then four more to H. On its fourth pass it follows the eight-hop pointer at H. One hop reaches I and the remaining seven stay there because I points to itself. Reaching an interior record would require limiting the length of the jumps.

For layered pointer chasing with bidirectional attention, Xie et al. (2026, Theorems 4–5) prove that allowing the model to update the records can reduce the required depth. In $R$ passes, a query can cover up to $2^R-1$ edges if all records update in parallel. A constant-width, single-head model at logarithmic precision can then traverse $k$ hops in $\lceil\log_2(k+1)\rceil$ passes. With a frozen cache, only the query changes. At least $k$ passes are necessary if the records have not been contextualized and communication satisfies the authors' bandwidth bound for finite-precision tiled softmax.

Between these extremes, a model can update the records for $u$ passes and then freeze them. For $0\le u\le\lceil\log_2(k+1)\rceil$, another $\lfloor k/2^u\rfloor$ passes on the query suffice (Xie et al., 2026, Corollary 4). In our example, two full passes take the query to D. Two jumps of up to four hops each take it to H and then I. Keeping all records active would also take four rounds.

Freezing the records halfway through saves work even though it saves no rounds. With dense attention over $n$ positions including the query, the first evaluates $2n^2+2n$ query–key pairs per head and the second $4n^2$. In general, freezing after $u$ rounds gives $O(un^2+n\lfloor k/2^u\rfloor)$ scores per head. Minimizing the number of rounds and minimizing total work can favor different schedules.

The bandwidth assumption matters when interpreting the experiments in the same study. The authors trained models with ten vertices per layer, a size at which the asymptotic lower bound need not apply. A causal decoder whose prefix already encodes relations among records also lies outside the setting of the lower bound.

_Table 3._ Computational resources and assumptions behind theoretical results on looped Transformers.

| Problem | Result | Assumptions and costs |
|---|---|---|
| **Graph algorithms** (Back de Luca & Fountoulakis, 2024) | A fixed-width block can simulate graph search and shortest-path algorithms. | Extra heads read the adjacency matrix or its transpose. Numerical precision limits the instances the model can represent. |
| **Reachability** (Merrill & Sabharwal, 2025) | For $n$ vertices, 17 initial layers, $\lceil\log_2 n\rceil$ passes through two layers, and one final layer suffice. | The model uses $n^3$ extra positions, causal and unrestricted heads, averaging over ties, and masked pre-normalization. |
| **Computation graphs** (Xu & Sato, 2026) | A looped model approximates a polynomial-size graph of depth $d_G$ in $O(d_G)$ passes. | At logarithmic precision, $O(Sf)$ parameters suffice for $S$ nodes if $f$ parameters suffice to approximate each operation. |
| **Layered pointer chasing** (Xie et al., 2026) | For $k$ hops, $\lceil\log_2(k+1)\rceil$ parallel passes suffice. A frozen context can require $k$ passes. | The lower bound assumes bidirectional attention, limited communication, one evolving query, and records with no prior contextualization. |
| **State compression** (Zhang, 2026) | Simulating $R$ passes on a read-only input of length $n$ with $M$ mutable bits takes $O(M+\log n+\log R)$ bits. | The bound assumes uniformity, logarithmic precision, and space-efficient arithmetic. |
| **Machine simulation** (Zhou & Lu, 2026) | For a machine using space $s$, $R$ passes per token can reduce the window to $O(s/R)$ under the conditions in Section 4.1. | Each pass has its own cache. Together the caches occupy $\Theta(s)$ bits under a specialized prompt encoding. |

## Working memory and generated tokens
Updating a single query illustrates the difference between the information a model can read and the information it can retain. A written derivation creates storage with every generated token. An internal computation may instead have to fit in a fixed number of mutable slots, regardless of how much input it can read.

Consider a read-only input of length $n$ and $m$ mutable slots of width $d$, each coordinate stored in $b$ bits. Under logspace uniformity, logarithmic precision, and arithmetic using $O(b)$ space on $b$-bit values, a deterministic simulation needs $O(mdb+\log n+\log R)$ bits of working space (Zhang, 2026, Theorems 4.2 and 4.4). The three terms account for the contents of the slots, a position in the input, and a counter for the passes.

If $mdb$ and $\log R$ are polylogarithmic in $n$, the simulation uses polylogarithmic space. Suppose some polynomial-time problems require more space. The compressed model then cannot solve a P-complete problem such as Boolean circuit evaluation. Otherwise, reductions using logarithmic space would put every polynomial-time problem within the same space bound. A chain-of-thought model can evaluate the circuit by writing a trace of polynomial length. A recurrent model with $ndb$ mutable bits across all input positions also falls outside this compressed regime.

With a larger memory budget, a complementary result trades generated tokens for internal computation. Zhou & Lu (2026, Theorem 4.3, Corollary 4.5, and Proposition 5.1) simulate a multitape Turing machine running for $t$ steps in space $s$ with a constant-precision looped Transformer. For fixed integer $k\ge1$ and $R=O(s^{1/k})$, the construction uses a context window of size $O(s/R)$ and generates $O(ts^{1/k}/R)$ tokens under a specific prompt encoding. The hardmax construction extends to the authors' finite-precision softmax implementation because scores sufficiently far below the maximum receive exactly zero weight.

The window can shrink because the model stores information elsewhere. Each pass retains a separate cache, and the combined caches still occupy $\Theta(s)$ bits. The encoded prompt itself has $\Theta(s)$ tokens. In practical decoders, too, the visible sequence length can be a poor guide to the memory needed to serve a request (Section 8).

## Sampling during a computation
A written derivation also lets each sampled token guide subsequent computation. Sampling only the final answer leaves the preceding computation unchanged. Xu & Sato (2026, Sec. 4 and Lemma C.17) study this difference on the problem of estimating the number of valid completions of a prefix. Both models use a single parameter set across input lengths, logarithmic precision, and polynomially many steps. The chain-of-thought model samples intermediate tokens, while the recurrent model is deterministic until the final draw.

The comparison concerns the estimate available to a linear readout before the final draw. The authors consider self-reducible counting problems, where fixing a prefix gives a smaller instance of the same problem. They assume that some such problems admit a fully polynomial randomized approximation scheme but no deterministic counterpart. Under this assumption, intermediate samples give the trace model an approximation guarantee unavailable to the deterministic loop. The result leaves open what a recurrent model could achieve by drawing fresh randomness on every pass.

## Approximation of continuous functions
For inputs of a fixed length, another way to measure expressivity is to ask how closely a model can approximate a target function. Xu & Sato (2025) establish density in the $L_p$ norm for continuous permutation-equivariant maps on a unit cube. Their construction allows real-valued weights to vary with the desired accuracy and considers scaling factors that change with the pass index. A more accurate approximation at greater depth may therefore require new weights.

These constructions establish what a model with particular resources can compute. When several procedures fit within the same budget, their intermediate results can reveal which one training selected.

The final inequality follows from $(1-1/\kappa)^R\le e^{-R/\kappa}$. For the step size above, this gives a tighter decay factor than $e^{-R/(2\kappa)}$ in Chen et al. (2025, Theorem 4.5). Both bounds limit the error after a given number of updates with fixed weights. They do not specify how long it takes to learn those weights.

In particular, two inputs of the same length can require different depths. When $\lambda_j$ is small relative to $\lambda_{\max}$, the error along that direction can persist long after the other components have nearly vanished.

## 4.2. From representability to learnability
In linear regression, a candidate algorithm makes a quantitative prediction about how a model should refine its estimate on each pass. Let $X$ be a design matrix with $n$ examples as rows and $y$ the vector of targets. For the least-squares loss $\|Xw-y\|_2^2/(2n)$, a preconditioned gradient step with the step size absorbed into the matrix $A$ takes the form

$$w_{r+1}=w_r-\frac1n AX^\top(Xw_r-y), \tag{12}$$

where $A$ rescales and mixes directions in coefficient space. The data stay fixed while the residual $Xw_r-y$ changes with each estimate. A network can represent the residuals and the prediction at a query point without explicitly returning the coefficients.

For a restricted class of looped linear-attention models, Gatmiry et al. (2024, Theorems 3.2–3.4) construct weights that implement several such updates. Under Gaussian assumptions and a condition relating sample size, dimension, and depth, they characterize an optimum of the population risk. Its preconditioner approximates the inverse population covariance. A separate bound on the loss reached by gradient flow requires isotropy and a restricted parameterization. Extending that optimization guarantee to softmax attention would require a new argument.

A related problem makes the effect of refinement explicit. In the vector generation task of Chen et al. (2025, Theorems 4.2, 4.5, and 5.8), $X$ is a real $n\times d$ matrix of full column rank with $n>d$, and $y=X\theta_\star$ for a hidden unit vector $\theta_\star$. Given a nonzero scalar $\alpha$, the model must produce a vector $v_R$ whose inner product with $\theta_\star$ approximates $\alpha$.

Starting from $w_0=0$, the linear-attention construction returns $v_R=\alpha w_R$ after $R$ updates of Equation (12) with $A=nI/\lambda_{\max}(X^\top X)$. Write $\kappa=\lambda_{\max}/\lambda_{\min}$ for the condition number of $X^\top X$. Along an eigenvector with eigenvalue $\lambda_j$, one update multiplies the coefficient error by $1-\lambda_j/\lambda_{\max}$. Each of these factors lies between zero and $1-1/\kappa$. Since $\theta_\star$ has unit norm, the resulting prediction error satisfies

$$|\langle v_R,\theta_\star\rangle-\alpha|\le|\alpha|\,\|w_R-\theta_\star\|_2\le|\alpha|e^{-R/\kappa}. \tag{13}$$

Measuring the decay rate along each eigenvector could test whether a trained model applies this particular update. Varying access to the data gives less specific evidence. Yang et al. (2024, Fig. 3) train models with and without repeated access to the prompt. Beyond the training depth, prediction error grows rapidly in the model trained without this access. Many algorithms could benefit from rereading the prompt. Conversely, a model that retained $X^\top X$ and $X^\top y$ could implement Equation (12) without rereading $X$.

## 4.3. Evidence from tasks with known dependencies
The regression example relates prediction error to a specified update rule. On tasks with known dependencies we can also compare models at different depths without assuming that they have learned the same rule. Saunshi et al. (2025) compare a repeated two-layer block with two separately trained controls. The shallow control executes the block once. The deep control executes the same number of layers as the recurrent model, with separate weights for each layer. Across four experiments, the recurrent model gains 19.6–60.7 percentage points over the shallow control and scores within half a point of the deep control (Table 4).

On addition, the models train on sums of 2, 4, 8, 16, and 32 three-digit operands. The 24-operand test therefore measures interpolation between two training sizes. Testing extrapolation would require more than 32 operands.

In the induction task, each hop retrieves the symbol following the most recent earlier occurrence of the current symbol. The generator supplies a valid chain in a length-256 sequence over four symbols. The recurrent model solves the 32-hop problems at 99.8% accuracy with just three passes through a two-layer block. Counting hops in the reference solution would greatly overestimate the number of passes the model needs. In the final row, symbolic i-GSM, the model computes arithmetic expressions modulo seven on dependency graphs of depth four.

The synthetic tasks supply all the facts needed for a solution. In language modeling the advantage of sharing can change when the model must recall facts from its weights. After 250 billion tokens from the Pile, a twelve-layer block applied twice scores 51.2 on the reasoning primitives of Saunshi et al. (2025, Table 2, ICLR version), compared with 47.5 for 24 independent layers. On closed-book question answering, the ordering reverses. The shared model scores 9.3 and the untied model 11.2.

_Table 4._ Accuracy at matched block size or matched execution depth (Saunshi et al., 2025, Table 1 and App. B.1, ICLR version). The three models are trained separately. The shallow model has two layers, the repeated model applies two layers $D/2$ times, and the deep model has $D$ distinct layers. For addition, the authors select the best of three seeds per model by mean accuracy. Differences are in percentage points (pp).

| Task | Depth $D$ | Shallow | Repeated | Deep | Repeated − shallow | Repeated − deep |
|---|---|---|---|---|---|---|
| Addition, 24 operands | 12 | 49.3 | 99.7 | 100.0 | +50.4 | −0.3 |
| Addition, 32 operands | 12 | 38.8 | 99.5 | 100.0 | +60.7 | −0.5 |
| Induction, 32 hops | 6 | 59.4 | 99.8 | 99.6 | +40.4 | +0.2 |
| Symbolic i-GSM | 8 | 54.0 | 73.6 | 73.2 | +19.6 | +0.4 |

## 4.4. Depth generalization and operand selection
If a model can follow 32 links in three passes, can it also follow chains longer than those seen in training? Testing this ability requires distinguishing the length of a dependency chain from the length of the input. Reshaping a balanced expression tree into a chain can increase the number of dependent steps without adding an operation. Inserting distractors can make the operands harder to find without adding a step. Table 5 summarizes experiments that separate these demands and test whether a model retains earlier results.

### Generalization at prescribed depths
To separate executing a rule from choosing a depth, Fan et al. (2025) specify the number of steps for each training example in copying, parity, and addition but withhold the intermediate results. The main evaluations also supply the step count. They test whether the model can solve a longer problem given a suitable budget. Choosing the most confident prediction across passes removes the need to specify the exit in advance, but the model must still run to the end to find it.

### Serialization and positional information
Even when the sequence of operations is known, the model must identify their arguments. In the state-tracking task of Jung et al. (2026), a series of swaps changes the assignment of values to five slots. The model must recover all five final values. A single token can specify a swap, or several tokens can describe the same operation and its participants. These encodings present different parsing problems to a model learning the same transition rule.

Position encodings make a large difference even when each swap takes a single token. A recurrent layer of width 128 trained to make one pass per swap solves every example with 2–10 swaps, with or without sinusoidal position encodings. On 11–19 swaps, mean exact match over three seeds falls to 18.0% with absolute sinusoidal encodings but remains at 90.6% without them. On 20–40 swaps, even the latter model gets all five slots right in just 4.6% of examples, although it recovers 36.1% of individual slots (Jung et al., 2026, Table 1).

Extra passes recover some of the lost accuracy over a limited range of problem sizes. Consider a two-layer block of width 256 trained with one pass per swap and no explicit position encoding. On $N=20$–$40$ swaps, increasing the budget from $N$ to $\lceil1.25N\rceil$ passes raises exact match from 20.0% to 29.4%. Tripling the original budget yields 24.4%. On 40–80 swaps, none of the five budgets tested in this run gives more than 0.2% exact match (Jung et al., 2026, Table D.1).

### Structural dependencies
In a sequential scan, each operation combines the running result with the next input. A short attention window can suffice if the two are close together.

In a tree, the positions of earlier results depend on the structure of the expression. Consider $(a+b)(c+d)$ in postfix notation, where each operator follows its operands. The model sees $a\ b\ +\ c\ d\ +\ \times$. If the model stores each sum at its plus sign, multiplication requires reading both positions. Extending the sum on the right moves $a+b$ farther from the multiplication sign, but the last addition still immediately precedes multiplication.

Guilhot et al. (2026, Fig. 4) test this distinction on tasks that compose permutations. They restrict attention to the positions a reference algorithm would read, without supplying the values it would compute. On scans of depth 32, accuracy rises from 21% to 95% with the reference mask. Selecting the same number of positions by attention score leaves accuracy at 21%, whereas a window over recent tokens also achieves 95%. The nearby operands make the local window sufficient in this setting.

On complete trees of depth five, supplying the correct positions raises accuracy from 10% to 63%. At depth eight, accuracy stays close to 12% with or without the mask. By that depth, telling the model where to look is no longer enough.

These comparisons hold the weights and iteration limit fixed but allow early stopping. In a separate experiment with early stopping disabled, the unmodified model reaches 55% accuracy at 16 iterations on scans with distractors and falls to 41% at 128 (Guilhot et al., 2026, Fig. 5 and App. D.1). The decline in accuracy leaves open whether the model repeatedly selects the wrong operands or loses a result it computed correctly.

_Table 5._ How experiments distinguish applying a rule, finding the values it acts on, and preserving a result for later use.

| Property | What changes in the experiment | What the comparison reveals |
|---|---|---|
| **Rule reuse** (Fan et al., 2025) | Increase the number of operations while keeping the input format and the rule for assigning steps fixed. | Errors can accumulate even when the model executes individual operations accurately. |
| **Input encoding** (Jung et al., 2026) | Express each operation with a single symbol or a longer template. Keep the number of updates per operation fixed. | How an operation is written can change how hard it is to locate its arguments. |
| **Operand selection** (Guilhot et al., 2026) | Allow attention to read the correct operand positions or the same number chosen by attention score. | A model can benefit from knowing where to look even when its weights and iteration limit stay fixed. |
| **Prediction retention** (Zhou et al., 2026b) | Read the answer at the trained exit and again after further passes on the same input. | A correct answer can become incorrect as the state evolves. |
| **State freezing** (Zhou et al., 2026b) | Save a copy of the answer or freeze the hidden state that produced it. | A state may still need to evolve to support predictions at other positions. |

## 4.5. Decoding and intervening on intermediate states
### Evidence from readouts
A written solution suggests which intermediate values to look for in a model's state. If a value cannot be read out, the model may have lost it, encoded it in a form the readout cannot interpret, or solved the problem without ever computing it.

In Huginn, numerical tokens are easier to recover from some layers than from others. The results also depend on whether the output head reads the state directly or after the coda (Lu et al., 2025). The authors find little evidence for a sequence of readable numbers matching the steps of a written calculation. Even a probe that recovers every expected value would leave open whether a later pass uses it. Intervening on the state lets us ask whether changing an intermediate value changes the answer in the predicted way.

### Permutation traversal
In a permutation walk, each node has a unique successor. Given the starting node, we know which node the walk should visit at each hop. On eight-hop walks, Sesodia et al. (2026, Fig. 5) fit linear probes to predict these nodes. They measure selectivity by subtracting the held-out accuracy of a probe trained on shuffled labels from that of one trained on true labels. The authors compare two architectures with 32 layer evaluations each. Of five runs per architecture, three with a four-layer block and two with an eight-layer block meet the 95% answer accuracy threshold for inclusion.

The timing of these predictions varies within a walk. With four layers repeated eight times, selectivity for the first successor typically reaches 0.5 after about two passes. Two later successors can cross that threshold in a single pass. With eight layers repeated four times, several nodes become readable in the same pass. In neither architecture does one pass consistently correspond to one hop.

To test what information passes between steps, the authors transfer states between two _six-hop_ walks in the four-layer model. They first pair walks that use the same permutation but start at different nodes. Given the correct preceding answers, they replace states at the readout position and the first answer digit of one walk with those from the other. In three of five runs, late transfers elicit the donor's answer on all 2,000 queries, five per prompt pair. A fourth run reaches at least 99.8% at late passes. In the fifth, rates vary from 46% to 70% across intervention depths (Sesodia et al., 2026, Fig. 6 and App. C).

**Covers:** Mutable and read-only context (pointer-chasing example, Figure 5b, Equation 11), Table 3, Working memory and generated tokens, Sampling during a computation, Approximation of continuous functions, §4.2 From representability to learnability (Equations 12–13), §4.3 Evidence from tasks with known dependencies (Table 4), §4.4 Depth generalization and operand selection (Table 5), and §4.5 Decoding and intervening on intermediate states through the permutation-traversal transfer experiment (chunk ends mid-section).
