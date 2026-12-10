[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Training Objective and Pressure: The Penalty on Gates
**In one sentence:** Model Carving replaces the discrete count of remaining sublayers with a logarithmic gate penalty that pushes with constant pressure per relative gate change, removes gates that fall to zero via a modified Adam step with clipping plus periodic graph recompilation, and tests this in a broad experimental setup across standard and looped Transformers.
## Key points
- The discrete count term πu 1[gu > 0] in Equation (3) has no gradient, so each count is replaced by the logarithmic penalty P(gu) = ln πu / ln 20 ln gu, the smooth replacement for a count of nonzero entries from Candès et al. (2008) but with no ϵ inside the logarithm so P has no lower bound.
- Each gate's quality cost is defined as Cu = −gu ∂L/∂gu, the first-order increase in loss from removing the sublayer, i.e. the loss gradient per relative change of the gate.
- A linear (L1) penalty λgu pushes with λgu which shrinks as the gate shrinks, while the logarithmic penalty pushes with the constant πu / ln 20 at every size, so pressure can be compared directly with quality cost.
- Ignoring Adam's momentum, when πu / ln 20 exceeds Cu the gate falls and keeps falling until clipped to exactly zero per Equation (8); when Cu exceeds πu / ln 20 the gate is kept and settles at the tension point.
- A gate falls only when its quality cost is below πu / ln 20 (about a third of its pressure), because falling to one twentieth of its value decreases the penalty by exactly πu; the ln 20 sets how far a gate must fall before the penalty charges its full pressure.
- The Adam step is modified so the loss gradient takes an ordinary Adam step and then the penalty gradient P′(gu) divided by Adam's denominator ŝu + ϵ is subtracted, with gu clipped to max(..., 0) so a falling gate becomes exactly zero rather than a small value that would still cost compute.
- Once a gate reaches zero its sublayer contributes nothing but still runs until removal: every 300 updates the trainer collects zero-gated sublayers and compiles the graph without them in a background thread while training continues, switching to the new graph 400 updates later, so the final graph is a static Transformer with heterogeneous layers runnable on any standard kernel.
- Experimental setup covers standard Transformers at 140M, 370M, 770M, 1.3B and 2.7B parameters and looped Transformers at 140M, 370M, 770M and 1.3B (fully looped 4 times), compared against full-depth and shallower-depth baselines at equal data, recipe and training FLOPs, plus S5/ListOps/modular-addition symbolic tasks, Sheared-LLaMA/Minitron/ShortGPT pruning and distillation baselines, scaling analysis and bpb/CORE/generative/throughput evaluation.
---
## The pressure as a penalty on the gates
**Covers:** Section 2.3(?) penalty construction, pp. 5–6

Model Carving trains the gates jointly with the weights, but:

> "the second term of our objective, Equation (3), is in part a discrete count of the sublayers that remain, so it has no gradient. Therefore, we replace each count πu 1[gu > 0] by the logarithmic penalty P(gu) = ln πu / ln 20 ln gu, which is the smooth replacement for a count of nonzero entries in Candès et al. (2008) (but unlike Candès et al., we add no ϵ inside the logarithm, so P has no lower bound.)"

### Quality cost vs pressure
Each gate scales how much of the sublayer's write gets written to the stream with a quality cost:

- Quality cost: `Cu = −gu ∂L/∂gu` — "the first-order increase in loss from removing the sublayer" and "the loss gradient per relative change of the gate".
- Right measure of penalty: "how hard it pushes per relative change of the gate, gu P′(gu), which is in the same units of loss as Cu."
- Linear (L1) penalty contrast: "a linear (L1) penalty λgu pushes with λgu which decreases as the gate shrinks and likewise shrinking the quality cost with it, so the two only compare λ with the gradient ∂L/∂gu (a coefficient in loss per unit of gate, which would have to be swept)."
- Logarithmic penalty: "pushes with the constant πu / ln 20 at every size, so we compare the pressure with the quality cost directly."
- Decision rule (ignoring Adam's momentum): "when πu / ln 20 exceeds Cu, the gate falls, Cu shrinks with it, and the gate falls all the way until we clip it to exactly zero as in Equation (8). When Cu exceeds πu / ln 20, the gate is kept and settles at the tension point."

### The ln 20 margin
> "The ln 20 sets how far a gate must fall before the penalty charges its full pressure. In this case, when a gate falls to one twentieth of its value, the penalty decreases by exactly πu, because P(gu/20) = P(gu) − πu."

Consequence stated in chunk:

> "A gate therefore falls only when its quality cost is below πu / ln 20 (about a third of its pressure) which is the rule of Section 2.2 applied with a slight margin to keep removal conservative."

## Modified Adam step and clipping (Equation 8)
**Covers:** p. 5, Equation (8)

> "We apply our rule with one change to the Adam step. First, the loss gradient takes an ordinary Adam step. Second, we subtract from that the penalty gradient P′(gu), divided by Adam's denominator ŝu + ϵ for that gate. If the gate is now below zero, we clip it to zero:"

`gu ← max(gu − η m̂u / √(ŝu + ϵ) − η P′(gu) / √(ŝu + ϵ), 0)  (8)`

with m̂u and ŝu the bias-corrected first and second moments.

> "Therefore, the clipping sets a falling gate to exactly zero rather than to a small value that would still cost compute."

## Removing sublayers inside the run
**Covers:** p. 5, graph recompilation

> "Once a gate shrinks to zero, its sublayer contributes nothing, but it still runs until we remove it from the computation graph. Each graph is a static compiled program, so every 300 updates the trainer collects the sublayers whose gates reached zero and compiles the graph without them in a background thread while training continues. 400 updates later, training switches to the new graph."

> "Finally, the graph at the end of the budget is the final carved model: a static Transformer with a heterogeneous set of layers that runs on any standard kernel."

## Experimental setup: construction
**Covers:** Section 3, p. 6

| Item | Detail from chunk |
|---|---|
| Standard sizes | 140M, 370M, 770M, 1.3B and 2.7B parameters |
| Looped sizes | 140M, 370M, 770M and 1.3B parameters |
| Labeling | "we label each pair by the size of the full-depth model it was carved from" |
| Standard construction | "standard GPT-2/3 construction (Radford et al., 2019; Brown et al., 2020), with learned LayerNorm, GELU MLPs, and rotary position encoding (Su et al., 2021)" |
| Looped construction | "Fully Looped Transformers (Fu et al., 2026), looped four times. Each loop restarts the residual stream from the normalized token embeddings and, from the second loop on, every attention sublayer takes its queries from the previous loop's normalized output to stabilize a known residual-norm explosion with standard looped Transformers." |
| Shared at each size | width, number of layers and heads ("24 layers of width 2,048 with 32 heads at 1.3B"), rotary position encoding and 4× MLPs; shapes in Appendix A |

## Experimental setup: baselines and training recipe
**Covers:** Section 3, pp. 6–7

Each carving run compares against two standard baselines "trained on the same data, the same recipe, and with the same training FLOPs":

1. a "full-depth" baseline from which the carved run starts;
2. a "shallower-depth" baseline with fewer layers to match the inference FLOPs per token of the final carved model.

| Item | Detail from chunk |
|---|---|
| Optimizers | "We use Muon (Jordan et al., 2024) for the weight matrices and AdamW (Loshchilov & Hutter, 2019) for the other parameters" |
| Learning rates | "nanochat's default learning rates (0.02 for standard and 0.0283 for looped Transformers (Karpathy, 2025)), no warmup, a linear cooldown to zero over the last 20% of training" |
| Weight decay | "inversely proportional to the length of the run (all values in Appendix A)" |
| Data | "shuffled sample of FineWeb-Edu (Penedo et al., 2024), with sequences of 2,048 tokens, a 49,152-token vocabulary and 220 tokens per update" |
| FLOP budget F | "the amount of training FLOPs needed to train each 'full-depth' baseline for 50 tokens per parameter" |

## Symbolic tasks
**Covers:** Section 3, p. 6

Purpose: "check whether Model Carving during training removes exactly the computation that the task does not need (known for certain symbolic tasks)."

| Item | Detail from chunk |
|---|---|
| Model | "three-layer looped Transformer with four loops, so 24 sublayer applications" |
| Tasks | "S5 composition (trained length of 8), ListOps, and modular addition modulo 113 (Liu et al., 2023; Nangia & Bowman, 2018; Nanda et al., 2023)" |
| Pressure | "we do not forecast the rate of learning... and instead select a fixed value λ which we swept (0.28 for S5, 0.4 for ListOps, and 0.5 for modular addition). Therefore, the pressure on sublayer u is πu(t) = λ ln 1 + ρt ϕu/(1 − ϕu)" |
| Budget | "the full-depth model's training FLOPs over about 1.05B tokens"; "We repeat each run with three seeds." |

## Pruning and distillation baselines
**Covers:** Section 3, pp. 6–7

On the 1.3B standard Transformer, pruning comparison prunes "the trained full-depth model's last save before its cooldown to approximately the same inference FLOPs per token as the carved model and continue training with the remaining budget until it matches the carved run's training FLOPs":

- Sheared-LLaMA-style (Xia et al., 2024): "learns hard-concrete masks on whole attention and MLP sublayers under a Lagrangian constraint on the expected inference FLOPs, then continues pretraining."
- Minitron-style width pruning (Muralidharan et al., 2024): "cuts the hidden and MLP widths uniformly by activation importance on 1,024 sequences, keeping every layer and head, then retrains with distillation from the full-depth model plus the language-modeling loss."
- ShortGPT-style layer removal (Men et al., 2024): "defines a layer's Block Influence (BI) as how much the layer changes its input, and removes the seven layers with the lowest BI. We measure BI on 1,024 sequences, and then continue pretraining the rest."

Distillation baseline: "at every standard size from 140M to 1.3B and at looped 140M and 370M, by distilling the trained full-depth model of the same size into a freshly initialized student with the shallower-depth shape, whose inference cost matches the carved model's" on "the forward KL divergence to the teacher's next-token distribution, following Hinton et al. (2015)."

## Scaling analysis
**Covers:** Section 3, p. 7

> "Following Approach 2 of Hoffmann et al. (2022), we compare carved and full-depth Transformers of both types at five training budgets from 1.2 × 10¹⁹ to 1.2 × 10²⁰ FLOPs. At each budget, we fit a parabola through our trained compute-optimal points to compare compute-optimal sizes and losses, and train the full cooldown of both models at these compute-optimal sizes of each budget."

Two compute multipliers:

- k: "the training compute at which a power law L(C) = E + A C^−α (Henighan et al., 2020) fit to the final losses of the trained full-depth models (50 tokens per parameter) reaches the carved loss."
- k*: "compares their compute-optimal frontiers, that is, the compute at which the full-depth compute-optimal loss reaches the carved compute-optimal loss."

## Evaluation
**Covers:** Section 3, p. 7

- Bits per byte (bpb) "on the same 16,384 held-out validation sequences for every model", and "the CORE score over 22 downstream tasks (Li et al., 2024; Wang et al., 2026) (Appendix D)".
- Generative tasks: "math problems (GSM8K, MATH-500), knowledge recall (TriviaQA), reading comprehension (SQuAD), and last-word prediction (LAMBADA) (Cobbe et al., 2021; Hendrycks et al., 2021; Lightman et al., 2024; Joshi et al., 2017; Rajpurkar et al., 2016; Paperno et al., 2016)", sampling "free-form answers at temperature 0.7 and evaluate pass@k (Chen et al., 2021)... with paired 95% bootstrap intervals over prompts", comparing "equal sample counts and equal inference budget, where the carved model can draw as many samples as the full-depth model's inference FLOPs allow."
- Throughput: "decoding throughput on one H100 GPU at contexts of 1,024 to 8,192 tokens, at equal batch sizes, and at each model's largest tested batch (Appendix D)"; public models rescored "with the same harness, prompts, few-shot examples, their own tokenizers, and seed"; hardware per run in Appendix A.
- Instruct-tuning check: "our three largest scales (standard 1.3B and 2.7B, looped 1.3B) for one epoch on chat data with nanochat's default recipe (Karpathy, 2025)", repeated "with a gentler recipe, at 0.02 or 0.1 times the pretraining rate with a 3% warmup, the range used for Llama 2 and Tülu 2 (Touvron et al., 2023; Ivison et al., 2023), and each model takes the rate with its lower chat validation loss."

## Results opening (Section 4.1 lead-in present in chunk)
**Covers:** Section 4–4.1, p. 7

> "Model Carving sets a new compute-quality frontier for both training and inference. Across both looped and standard Transformers up to 2.7B parameter scale, Model Carving produces models with lower validation loss than the full-depth model it was carved from at both isoToken and isoFLOP comparisons, while costing 8–34% fewer FLOPs per token at inference (Table 1, Figures 2 and 4). Every carved model is also smaller and cheaper to run than the full-depth model it starts from, with 66% to 86% of the parameters in the standard Transformer family, and up to 26% fewer FLOPs per token in the looped Transformer family (Table 1)."

**Covers:** Chunk 03-the-pressure-as-a-penalty-on (pp. 5–7: log-penalty P(gu), quality cost Cu, Equation 8 Adam update with clipping, 300/400-update graph recompilation, Section 3 experimental setup through Section 4.1 opening sentence). Planned page 03-training-objective-and-pressure.md per plan.md.
