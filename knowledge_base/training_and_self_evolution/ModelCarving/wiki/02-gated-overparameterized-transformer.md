> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Gated Overparameterized Transformer
**In one sentence:** Model Carving starts from an overparameterized (optionally looped ×R) Transformer where every sublayer writes through a learned non-negative gate and layers are joined by learned connections, and a gate closes when its sublayer's contribution to the loss falls below its compute pressure so freed FLOPs buy more training tokens.
## Key points
- Training starts overparameterized: every sublayer writes through a gate (dot in Figure 1) and learned connections (arcs) join each pair of layers; a looped Transformer repeats the same weight-tied stack for R loops with its own gates per loop.
- Each sublayer application `u` is scaled to the stream size and multiplied by a learned gate `gu ≥ 0` per Eq. (1); a gate at zero removes that sublayer's output from the residual stream.
- Gates are initialized at 0.1; starting at 0.2 or above removes few or no sublayers and keeps nearly the full inference cost (swept in Appendix B.1).
- Learned connections reuse earlier-layer outputs via coefficients `ckj` with `||ck||1 ≤ 1`, train with the weights, carry no pressure of their own, and grow or shrink as the loss requires.
- The training objective adds per-sublayer pressure `πu(t) 1[gu > 0]` to next-token loss (Eq. 3), so removal is preferred exactly when quality cost is below pressure, replacing a penalty sweep with online estimation from the run's own learning curve.
- Pressure is `πu(t) = v(T) ln(1 + ρt φu/(1 − φu))` (Eq. 5), reducing to `v(T) ρt φu` for small `φu`; early in training `ρt ≈ 1` so pressure is high, late `ρt → 0` so pressure falls, and during final learning-rate decay pressure is set to zero.
- The end-of-run learning rate `v(T)` is estimated by reading the current rate from a snapshot rescore `rt` (Eq. 6, one extra forward pass at 101 to 204 updates per run) and forecasting with a log-linear power law `ln v(D) = b − a ln D` (Eq. 7) fit by least squares with a published-law prior replaced after ~4000 updates by the run's own exponent.
---
## Figure 1: carving schematic (×R loops, gate closes if value < pressure)
**Covers:** Figure 1 and diagram labels, pp. 3–4

| Element | Chunk text |
|---|---|
| Diagram labels | `ATTN gate closes if`, `value < pressure`, `freed FLOPs → more tokens`, `value vs. pressure`, `learned connection (width = weight)`, `gate`, `closed (gate = 0)`, `×R looped: gates per loop` |
| Left | Training starts from an overparameterized Transformer with per-sublayer gates and per-loop gates in the looped case. |
| Middle | During training, a gate falls when its sublayer's contribution to the loss (green) is below its pressure (orange), and a gate at zero closes its sublayer. |
| Right | Closed sublayers are removed from the computation graph and freed FLOPs buy more training tokens, leaving a smaller Transformer with a heterogeneous set of layers. |

Verbatim caption claims:
> "Training starts from an overparameterized Transformer: every sublayer writes through a gate (dot), and learned connections (arcs) join each pair of layers."
> "A looped Transformer repeats the stack for R loops, with its own gates in each loop."
> "During training, a gate falls when its sublayer's contribution to the loss (green) is below its pressure (orange), and a gate at zero closes its sublayer."
> "The trainer removes the closed sublayers from the computation graph, and the freed FLOPs buy more training tokens, resulting in a smaller Transformer with a heterogeneous set of layers."

## Gated sublayer write (Eq. 1) and looped Transformer
**Covers:** Section 2.1 text, Figure 1 context

- "We demonstrate Model Carving on both standard and looped Transformers (Dehghani et al., 2019; Fu et al., 2026), where a looped Transformer is weight-tied across depth, and applies the same stack of layers in each of R loops."
- "In a looped Transformer, each loop has its own set of gates and learned connections which can also read the outputs from previous loop layers."
- "Fundamentally, a Transformer layer applies an attention sublayer and then an MLP sublayer, each added to the residual stream z."
- Gate rule (Eq. 1): `z ← z + gu · rms(z)/rms(yu) · yu`, where `yu` is the sublayer output and `gu ≥ 0` is the learned gate for one sublayer in one loop (`u`).
- "We initialize each gate at 0.1 (Appendix B.1)."
- "Starting the gates at 0.2 or above removes few or no sublayers and keeps nearly the full inference cost (swept and tested in Appendix B.1)."
- "This normalization allows the gate alone to set the size of the write relative to the stream, and a gate at zero removes the sublayer's output from the residual stream (Section 2.4)."

## Learned inter-layer connections (Eq. 2)
**Covers:** Section 2.1 connections paragraph

- "The learned connections (Huang et al., 2017; Pagliardini et al., 2024) allow each layer to reuse and add the outputs of earlier layers to the current residual stream."
- "Each is scaled through a learned coefficient c that gates the connection itself."
- Rule (Eq. 2): `hk ← hk + rms(hk) · Σj ckj (N(xj) − N(hk))`, with `N(x) = x/rms(x)`, after layer `k` with output `hk` and earlier-layer outputs `xj`, and bound `||ck||1 ≤ 1`.
- "The coefficients ckj train with the weights and carry no pressure of their own, so each connection grows or shrinks as the loss requires."
- "The bound ||ck||1 ≤ 1 limits the total magnitude of the coefficients from inflating the residual stream through the connections themselves (Appendix B gives their initialization and how we enforce the bound)."

## Training objective and the value of compute (Eqs. 3–5)
**Covers:** Section 2.2

- "Let F be the training FLOP budget. A sublayer removed at update t makes every later update cheaper, which lowers the FLOPs per token and grants the run more tokens for the same F."
- Objective (Eq. 3): `Lt = L(θ, c, g; Bt) + Σu πu(t) 1[gu > 0]`, where `L` is next-token loss on batch `Bt` and every sublayer still in the graph carries pressure `πu`.
- "This pressure is the penalty on the gates, and serves as the opposing force of the quality loss."
- "Removing u raises the first term by its quality cost and lowers the second by πu, so the objective prefers removal exactly when the quality cost is below the pressure."
- "This moves the compute budget into the loss, replacing the need for a penalty sweep with online estimation instead, which Model Carving does by extrapolating the run's own learning curve (Domhan et al., 2015)."
- Rate of learning (Eq. 4): `v(D) = −dL/d ln D`.
- "The loss improves with each multiplication of the token count rather than with each added token, so we measure progress in e-folds of tokens: one e-fold multiplies the token count by e ≈ 2.72, that is, it raises ln D by one."
- "The rate of learning v is then the reduction in loss per e-fold of tokens (so that doubling the tokens — ln 2 ≈ 0.69 e-folds — lowers the loss by about v ln 2)."
- "Suppose the run is at Dt tokens and will reach T tokens when the budget is spent with the current model graph. Then, a fraction ρt = (T − Dt)/T of its tokens still remains."
- "If u uses a fraction φu of the training FLOPs per token, the removal of u makes every later token cost 1 − φu as much, and the run ends at T(1 + ρt φu/(1 − φu)) tokens instead of T."
- "The gained tokens come at the end of the run, where the rate of learning is v(T) per e-fold of tokens, so the pressure on u is v(T) times the e-folds gained:"
- Pressure (Eq. 5): `πu(t) = v(T) ln(1 + ρt φu/(1 − φu))`.
- "For small φu, this reduces to v(T) ρt φu: the value of one FLOP at the end of the run, namely v(T)/(f T) with f training FLOPs per token, times the compute f φu (T − Dt) that u would use for the rest of the run."
- "This value of one FLOP is the Lagrange multiplier of the budget in Equation (3)."
- "By construction, Model Carving's pressure formulation naturally follows a nice decay schedule (Appendix C). Early in training, ρt is close to one, and compute saved now buys tokens over the whole remaining run. Late in training, ρt falls toward zero (and the pressure with it), because compute saved near the end buys almost no tokens."
- "Therefore, through v(T), a model that is still learning fast faces a high pressure on its compute, and a model near convergence faces a low one, and it learns to close gates early and less so as training proceeds."
- "During the final learning-rate decay, we set the pressure to zero."

## Reading and forecasting the rate of learning (Eqs. 6–7)
**Covers:** Section 2.3 (up to start of 2.4)

- "The one quantity the pressure relies on that the run cannot observe directly is the rate of learning at the end of training, v(T)."
- "Model Carving estimates it in two steps: it reads the current rate of learning (the slope of the learning curve) by evaluating the same batch twice, and it forecasts that rate to the end of the run with a power law."
- "Reading the current rate. The slope of the logged training loss is mostly noise (consecutive batches differ in difficulty by more than the loss improves between them)."
- Snapshot rescore (Eq. 6): `rt = (L(θs; Bt) − L(θt; Bt)) / ln(Dt/Ds)`, where `θs` is a parameter snapshot from earlier point `Ds` and `L(θt; Bt)` is the loss the training step already computed on batch `Bt`.
- "Both losses see the same tokens, so the difficulty of the batch cancels, and rt is a finite-difference estimate of the rate v of Equation (4) between Ds and Dt."
- "Each batch calculation costs one forward pass at specific updates (101 to 204 per run), which is a negligible overhead (though also charged to the training FLOP budget)."
- "Forecasting the rate to the end of the run. Within a run at a constant learning rate, the loss is well described by a power law in tokens that approaches a floor with exponent a (Tissue et al., 2025; Luo et al., 2025), so the rate is a straight line in log–log coordinates:"
- Power law (Eq. 7): `ln v(D) = b − a ln D`.
- "We fit this line to the readings by least squares, with a prior on the exponent a taken from published scaling laws (Tissue et al., 2025; Luo et al., 2025), which we replace after approximately 4000 updates by an exponent fit from the run's own rate of learning (Appendix B)."
- "The forecast is the constant-learning-rate fit at the projected end of the run, v(T) = exp(b − a ln T), and T moves later as sublayers are removed."

**Covers:** Figure 1 through Section 2.3 (chunk 02-r-loops-attn-gate-closes-if.md, lines 1–138; Section 2.4 header only, body not in chunk)
