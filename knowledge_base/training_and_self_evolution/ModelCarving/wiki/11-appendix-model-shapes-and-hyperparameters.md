[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix: Model Shapes, Hyperparameters and Method Details
**In one sentence:** The chunk lists the exact shape and training budget of every model scale plus the optimizer, hardware, and step-by-step Model Carving method details including cost model, gate handling, and observed gate behavior.
## Key points
- At each scale standard and looped Transformers share width, layers, heads, 49,152-token vocabulary, 2,048-token context, 4x-width GELU MLPs, learned LayerNorm and rotary position encoding; the only difference is a looped Transformer applies its layers four times.
- Full-depth runs span 140M (16 layers, 768 width, 12 heads, 151M params, 7.6B tokens, 7,201 updates) to 2.7B (32 layers, 2,560 width, 32 heads, 2,642M params, 132.1B tokens, 126,001 updates) at 512 sequences of 2,048 tokens per update.
- Optimizer uses Muon for weight matrices (momentum 0.95, five Newton–Schulz steps) and AdamW for embeddings, unembedding and norms (β1 = 0.8, β2 = 0.95), with learning rate 0.02 standard and 0.0283 looped, embedding at 0.15x, unembedding at 0.2x, no warmup, linear cooldown to zero over last 20% of updates.
- Weight decay is set inversely proportional to run length via learning-rate-times-weight-decay equals 12.5 divided by planned updates (0.087 at standard 140M, 0.010 at standard 1.3B); carved runs adjust it as sublayers leave, and every run used 1,048,576 tokens per update on NVIDIA H100, H200 and B200 GPUs.
- One training update runs forward/backward with the current graph, updates the rate-of-learning fit, projects end T from remaining budget and current cost per update, sets each open gate pressure via Equation (5) plus Adam plus penalty/clip step, removes zero-gate sublayers at removal steps, and charges executed FLOPs until budget is reached.
- Fixed carving settings for both families and all scales are gate init 0.1, pressure start at update 340, penalty constant ln 20, removal every 300 updates compiled in background with switch 400 updates later, and 20% cooldown after which pressure is zero and no sublayers are removed.
- Once removed a sublayer never returns: across nine carved runs 193 sublayers were removed before the cooldown freeze and none returned, while of 671 kept gates 184 fell below half their peak (141 later doubled) and 35 fell below a tenth of their peak (33 later doubled); starting gates at 0.1 removes 3–5 of 32 applications (standard 140M) and 11 of 128 (looped 140M).
---
## Model shapes (Table 4)
**Covers:** Appendix A, Table 4 — model shapes and full-depth training runs

> "We list the shape of every model in Table 4. At each scale, standard and looped Transformers share the same width, number of layers and heads, a 49,152-token vocabulary, a 2,048-token context, MLPs four times the width with GELU, learned LayerNorm, and rotary position encoding (the only difference being a looped Transformer applies its layers four times)."

> "Table 4: Model shapes and the full-depth training runs. Tokens and updates are measured with respect to the full-depth runs, at 512 sequences of 2,048 tokens per update."

| Size | Layers | Width | Heads | Parameters (M) | Training tokens (B) | Updates |
|---|---|---|---|---|---|---|
| 140M | 16 | 768 | 12 | 151 | 7.6 | 7,201 |
| 370M | 20 | 1,152 | 18 | 375 | 18.8 | 17,889 |
| 770M | 20 | 1,728 | 27 | 802 | 40.1 | 38,223 |
| 1.3B | 24 | 2,048 | 32 | 1,309 | 65.4 | 62,401 |
| 2.7B | 32 | 2,560 | 32 | 2,642 | 132.1 | 126,001 |

## Optimizer settings and hardware
**Covers:** Appendix A — optimizer settings, weight decay, hardware

> "We use Muon (Jordan et al., 2024) for the weight matrices with momentum 0.95 and five Newton–Schulz steps, and AdamW (Loshchilov & Hutter, 2019) for the embeddings, unembedding, and norms with β1 = 0.8 and β2 = 0.95."

- Learning rate 0.02 for standard and 0.0283 for looped Transformers, embedding at 0.15 times that rate and unembedding at 0.2 times that rate, no warmup, linear cooldown to zero over last 20% of updates.
- Weight decay inversely proportional to run length: learning-rate-times-weight-decay equals 12.5 divided by planned updates, giving 0.087 at standard 140M and 0.010 at standard 1.3B; carved runs adjust this value as sublayers leave (Appendix B).
- Hardware: NVIDIA H100, H200 and B200 GPUs of a university cluster, a cloud provider, and an industry research cluster; every run used 1,048,576 tokens per update.

## Method details — one training update
**Covers:** Appendix B — one training update (steps 1–6)

1. Run forward and backward pass on the batch with current graph and update weights and connections.
2. Compute rate of learning rt of Equation (6) from snapshot θs and add it to fit of Equation (7).
3. Project end of run T from remaining budget and cost per update of current graph, and set end rate v(T) = exp(b − a ln T).
4. For each open gate, use Equation (5) to set its pressure, take Adam step, then penalty step and clip at zero of Equation (8).
5. At each removal step, remove sublayers whose gates are at zero in executed graph.
6. Charge executed FLOPs and stop when charge reaches budget.

## Cost model, projected end, snapshots, exponent fit
**Covers:** Appendix B — cost model, projected end, snapshots, exponent fit Equation (9)

- Cost model: count every executed sublayer application, connection, and readout; training FLOPs are three times forward FLOPs. Attention application costs 24d² + 12Td forward-and-backward FLOPs per token at width d and context T, MLP application 48d². φu in Equation (5) is sublayer u's share of training FLOPs per token of executed graph without zero-gate sublayers.
- Projected end: at each update project last update from remaining budget and cost per update of current graph; T in Equation (5) is token count at that update, ρt is fraction of T still remaining.
- Snapshots: two snapshots retain weights and gates in float32 for updating learning exponent; snapshot from earlier point Ds a quarter to half an e-fold of tokens back.
- Exponent fit Equation (9): place each snapshot reading at midpoint xt = 1/2 (ln Ds + ln Dt) and solve by least squares with prior a0 from published loss curves; prior weight Λ equals data weight on slope at first fit; early transient readings removed; fitting starts around update 1,400 at 1.3B. Learned exponents end between 0.4 and 0.65, within or very closely near 0.42–0.62 reported by Tissue et al. (2025) and Luo et al. (2025).

## Gates, removal schedule, connections, decay, fixed settings
**Covers:** Appendix B — gates, removal, connections, weight decay and cooldown, fixed settings

- Gates: every gate starts at 0.1 and takes Adam steps with learning rate 10⁻³ per 220 tokens, β1 = 0.9, β2 = 0.99. Looped model gets one gate per sublayer per loop, so a sublayer decreases stored parameters only when closed in each loop.
- Removal schedule: every 300 updates trainer compiles smaller execution graph in background thread without zero-gate sublayers, switches to it 400 updates later.
- Connections: each connection row starts with sum 0.5 and trains with Adam at learning rate 10⁻³, β1 = 0.9, β2 = 0.99; row with L1 norm above one rescaled to norm one, row with signed sum above 0.95 rescaled to 0.95; connections carry no pressure.
- Weight decay and cooldown: weight decay normalized to projected run length which adjusts as sublayers leave; cooldown covers last 20% of projected run, after which pressure set to zero and no sublayers removed.
- Fixed settings for both families and all scales: initialized gate value (0.1), update at which pressure starts (340), penalty constant ln 20, removal intervals, cooldown (20%).

## Carved model at inference
**Covers:** Appendix B — carved model at inference

> "After training, the carved model is a static Transformer with fewer (and heterogeneous) sublayers. The same graph runs for every token, so serving does not require any routing or masking, and runs on any standard kernel."

- Each kept attention application keeps standard key–value cache; learned connections only act as gates to current token's earlier layer outputs, so they add no state across tokens.

## Gate falling and rising behavior, starting gate sweep
**Covers:** Appendix B.1, Figure 8, Table 5 — gate behavior and starting-gate sweep at 140M

> "Notably, once a sublayer is removed (gate shrinks to zero), it does not return. Across the nine carved runs, 193 sublayers were removed before the cooldown freeze and none returned."

- Of 671 kept gates, 184 fell below half their peak and 141 of them later doubled; 35 fell below a tenth of their peak and 33 of those doubled; once a gate falls nearly to zero, zero follows quickly by pressure construction.
- Figure 8: (a) lowest reading before cooldown freeze vs highest later reading for every gate of nine carved runs, crosses are removed zero-gate sublayers; (b) gates that fell below a tenth of peak, by run.
- Table 5 starting gate value at 140M (Removed of 32 standard / 128 looped; FLOPs per token as fraction of full-depth; Lead in bpb over full-depth):

| Starting gate | Standard Removed | Standard FLOPs/token | Standard Lead | Looped Removed | Looped FLOPs/token | Looped Lead |
|---|---|---|---|---|---|---|
| 0.05 | 3 | 0.90 | 0.0016 to 0.0034 | 21 | 0.83 | 0.0148 |
| 0.1 | 3 to 5 | 0.84 to 0.90 | 0.0005 to 0.0043 | 11 | 0.91 | 0.0149 |
| 0.2 | 0 to 2 | 0.93 to 1.00 | 0.0070 to 0.0076 | 2 | 0.99 | 0.0161 |
| 0.4 | 0 | 1.00 | 0.0100 to 0.0110 | 3 | 0.98 | 0.0178 |

- Paper default 0.1 removes 3 to 5 of 32 applications in standard runs and 11 of 128 in looped run; initializing at 0.2 and above removes few or none while keeping nearly full inference cost.

## What the runs learned
**Covers:** Appendix C — learning process, Figure 9 (partial in chunk)

- Readings of rate of learning lie on one power law per run; learned exponent settles within or very closely near published range.
- As sublayers leave, projected end moves later by design and trainer rescales pressure on every sublayer, and without a hand-set schedule pressure falls to under [chunk cuts off here].
