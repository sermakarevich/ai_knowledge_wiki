> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Model Carving: Training Transformers That Optimize Their Own Topology — Intermediate

## The problem

Standard Transformer training treats the architecture as fixed before the first gradient step
and learns only the weights inside it. Every layer repeats the same attention sublayer followed
by the same MLP sublayer in the same order, so depth, width, and ordering are chosen by
convention and held constant while training runs. This separation persists even though uniform
repetition is known to be wasteful: reordering sublayers alone can improve perplexity, whole
trained layers can be deleted with only modest damage, and shipped models already break
uniformity by hand, for example by interleaving local and global attention or by mixing
attention layers with state-space layers. Architecture search exists, but it lives outside
training, either by training thousands of candidates or by optimizing separate architecture
parameters on held-out data in a weight-sharing supernet, which keeps structure learning as a
second optimization problem rather than part of weight learning.

Model Carving starts from the observation that this split has no principled justification and
that biology does it differently. The developing brain overproduces synapses and then prunes
those whose metabolic cost outweighs their functional contribution, so the computing
architecture is shaped by its own use during learning. The paper applies the same idea to
language models: begin with a larger network than needed, attach a learnable scalar gate to
every attention and MLP sublayer application plus learned connections between layers, and let
the training objective itself switch off whatever does not earn its compute. Compute freed by
a removal buys extra training tokens under the same total training-FLOP budget, so the run ends
with a smaller, heterogeneous, static Transformer that runs on ordinary kernels with no router.

## Main ideas

1. **Gated overparameterized Transformer with learned inter-layer connections.** Each
sublayer application writes into the residual stream through a non-negative gate initialized
at 0.1, scaled so the gate alone sets the write size, and a gate at zero removes that output
entirely. Each layer can additionally reuse earlier-layer outputs through learned coefficients
with bounded norm that train with the weights, carry no cost pressure of their own, and grow
or shrink as the loss requires. A looped Transformer variant, which reuses one weight-tied
stack for four loops, gets its own gates and connections per loop. Starting gates at 0.2 or
above was found to remove almost nothing, so the small 0.1 initialization matters.

2. **Compute pressure as the value of one FLOP at the end of the run.** Removing a sublayer
partway through training makes every later update cheaper and grants more tokens for the same
budget, with the gained tokens arriving at the end of the run where learning is slowest. The
objective adds a per-sublayer pressure term to the usual next-token loss, so the optimizer
prefers removal exactly when the loss increase from deletion falls below that pressure. The
pressure combines the forecasted end-of-run learning rate, the fraction of tokens remaining,
and the sublayer's share of training FLOPs, and it needs no penalty sweep or target size: high
early when saved compute buys many tokens, falling late, and zero during final decay.

3. **Online learning-curve forecasting from snapshot rescores.** The end-of-run learning rate
cannot be observed directly, so the run reads its current rate by scoring the same batch under
an old parameter snapshot and the current parameters, which cancels batch difficulty and yields
a finite-difference estimate of loss reduction per e-fold of tokens at negligible cost (about
one extra forward pass at only 101 to 204 updates per run). It extrapolates that rate to the
projected end of the run with a log-linear power law fitted by least squares, starting from a
published-law prior and switching to the run's own exponent after a few thousand updates. As
sublayers leave, the projected end moves later and every pressure is rescaled accordingly.

4. **Logarithmic gate penalty with a modified Adam step and in-run graph removal.** The count
of open sublayers has no gradient, so each count is replaced by a logarithmic penalty whose push
per relative gate change is constant and directly comparable to the sublayer's quality cost, the
first-order loss increase from removal. A gate falls only when its quality cost drops below about
a third of its pressure (the margin set by ln 20), the loss gradient takes an ordinary Adam step
while the penalty gradient divided by Adam's denominator is subtracted with clipping to exactly
zero, and every 300 updates the trainer recompiles the graph without zero-gated sublayers in a
background thread, switching over about 400 updates later. The final model is a plain static
Transformer with fewer sublayers and a smaller key-value cache for each removed attention block.

## How it works

Training begins with the full-depth starting model plus gates and connections, using the nanochat
recipe (a popular open training setup) on a shuffled sample of FineWeb-Edu (a large filtered
educational web-text dataset) with 2,048-token sequences, learning rates of 0.02 for standard
and 0.0283 for looped models with no warmup, a linear cooldown over the last 20% of training,
Muon (a modern matrix optimizer) for weight matrices and AdamW (the standard adaptive optimizer)
elsewhere, and a FLOP budget equal to training the full-depth baseline for 50 tokens per
parameter. Every open sublayer carries its pressure, recomputed as the forecast and the
remaining-token fraction evolve, while weights, connections, and gates train jointly.

When a sublayer stops pulling its weight, its gate slides down the logarithmic penalty until it
clips to zero, and the next recompilation removes it for good. Most removals happen in the first
20% of training, and each removal lowers the FLOPs per token and stretches the token budget
further (carved runs see roughly 1.04x to 1.49x the tokens of full-depth at equal training
FLOPs). Gates that stay open settle where quality cost balances pressure, and a gate that
reaches zero never returns, which keeps the final graph clean. Because the penalty needs no
sweep and the pressure needs no target size, the same settings apply unchanged at every scale.

The practical consequence is that compute allocation moves inside the run and down to the
sublayer level. Instead of picking one model size per budget before training from loss fits
across many runs, each sublayer continuously faces the question of whether its compute would
lower the loss more if spent as extra training tokens at the end. Fast learners face high
pressure and shed aggressively, models near convergence stabilize, and the cooldown runs with
zero pressure so the surviving structure can settle. The method generalizes in principle to any
gated compute unit with a known FLOP share, though only whole attention and MLP blocks are tested.

## Evidence & results

At matched training FLOPs, every carved model reaches lower validation bits per byte (a
compression-style quality measure where lower is better) than the full-depth model it started
from, at both equal FLOPs and equal tokens. Looped carved models from 140M to 1.3B cut
inference cost to 0.92x–0.74x of full-depth for gains of 0.015–0.021 bits per byte, equivalent
to training the dense model with 1.33x–1.71x the compute, with the multiplier growing with size.
Standard carved models from 140M to 2.7B cut parameters and inference cost to 0.87x–0.66x for
smaller gains of 0.001–0.004 bits per byte and multipliers around 1.03–1.07. Compute-optimal
fits across five budgets from 1.2e19 to 1.2e20 FLOPs show the carved optimum below the dense
optimum everywhere with a widening gap, and an overtrained 370M looped pair at 2.5x budget keeps
the same lead, so the effect is not an artifact of undertraining.

Carved models also beat every size-matched alternative on the same data, recipe, and training
compute. Shallower-depth baselines built at the carved inference cost end with higher loss and
usually lower CORE-22 (a 22-task downstream aggregate) at every scale, and students distilled
from the trained full-depth teacher into those shallower shapes with forward KL (matching the
teacher's next-token distribution) do worse still. At 1.3B, Sheared-LLaMA-style masking, Minitron-
style width pruning with distillation recovery, and ShortGPT-style removal of low-influence
layers, each retrained to the same budget, all finish with higher loss and 1.9–3.7 lower CORE-22
than carving. The standard 1.3B carved model outscores the public OPT-1.3B and Pythia-1.4B
baselines (open models trained with an estimated 2.8x and 4.6x its compute), and the 2.7B carved
model outscores the larger Delphi-3.4B system.

The gains are structural and measured on hardware. Carved models run 8–34% fewer inference FLOPs
per token and keep 5–31% less key-value cache, decoding up to 1.45x faster at equal batch size
and up to 1.61x faster at each model's largest batch on one H100 processor, plus 1.3–1.4x on an
RTX PRO 6000 workstation card. At equal inference budget the carved 2.7B draws about 1.5x the
samples (24 versus 16) and solves up to 37% more problems across GSM8K and MATH-500 (math),
TriviaQA (fact recall), SQuAD (reading comprehension), and LAMBADA (last-word prediction), while
at equal samples the two sit within about two points. Symbolic controls confirm minimal circuits:
modular addition keeps 2 of 24 sublayers (attention-only, full accuracy), ListOps keeps 4–7, S5
keeps 11, and knockout tests show kept carved sublayers are 2.4x–5.5x more critical than dense ones.

## How to apply it

Use carving when you want a small, fast edge model and can train from scratch under a fixed
training-FLOP budget rather than compressing afterward. Start from a somewhat larger depth than
your inference budget allows, add a per-sublayer gate near 0.1 with normalized writes plus light
learned connections, and attach a pressure term reflecting what each sublayer's compute would buy
as extra end-of-run tokens instead of a hand-tuned sparsity coefficient. Keep the published
operating points as defaults: a margin near a third of pressure, rescores costing about a hundred
extra forward passes per run, and background recompilation every few hundred updates, since these
transferred unchanged across both families and all scales. Track validation bits per byte at equal
FLOPs and equal tokens plus a broad aggregate like CORE-22 and at least one generative pass@k
suite (fraction of problems solved within k samples), because the generative wins appear only when
cheaper tokens are converted into extra samples.

Expect removals to concentrate in one early segment ending around a third of depth in standard
models, a pattern that repeats across seeds and predicts removals across sizes, so do not force
late-layer pruning heuristics onto the run. Fine-tune the carved shape directly with your normal
chat recipe afterward (one epoch at either the default or a gentler rate preserved the lead) and
quantize as usual, since the lead survives to 4-bit weights and to 3-bit in looped models when
embeddings, norms, gates, and connections stay in full precision. Treat carving as complementary
to per-token adaptive methods such as halting, early exits, or routed blocks: carve first to a
static graph with no cache for removed attention, then add input-dependent compute on top.

## Limitations & open questions

The largest tests stop at 2.7B parameters for standard and 1.3B for looped models on a single
data distribution, so whether the widening multiplier trend holds at frontier scales, longer
horizons, and different data remains untested. The pressure assumes a constant learning rate and
is switched off during decay, leaving carved models gaining 10–16% less from the cooldown than
dense models (a shallower dense control gains normally, ruling out size as the cause). Future
pressure should account for the schedule and possibly prune during cooldown, alongside batch-size
and learning-rate schedules that adapt as the model shrinks — a first dynamic batch schedule
already matched the carved 140M loss with 38% fewer updates.

Two hyperparameters carry most early-training behavior without theoretical derivation: the 0.1
gate initialization and the ln 20 margin demanding quality cost fall below a third of pressure.
Most pruning happens in the first fifth of training on this prior, removal is irreversible once a
gate hits zero, and there is no re-insertion rule, so an early mistake cannot be undone. Granularity
is coarse — only whole attention and MLP applications, not heads, widths, or layer types — and the
pressure counts FLOPs rather than device latency or memory, which actually constrain deployment.
Finally, every experiment trains from random initialization, so adding gates plus pressure to prune
or fine-tune an already-pretrained model, the most common industrial starting point, is future work.
