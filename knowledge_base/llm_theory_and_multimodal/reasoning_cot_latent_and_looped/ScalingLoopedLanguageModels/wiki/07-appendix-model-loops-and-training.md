> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix: A Model, Loops, and Training
**In one sentence:** The appendix specifies the 700B MoE base model, the expert-tied loop over layers 2–23 that shares only routed experts, the compared upcycling/model/layer loops, and the exact SFT, data, evaluation, 12-layer, and no-repetition protocols used to test them.
## Key points
- Base model is ~700B MoE (708.9B total, ~139B in hashed n-gram tables plus small vision/audio encoders, ~24B active per token) with 47 transformer layers (0–46), hidden size 4096.
- Layer 0 has a dense MLP and layers 1–46 are MoE layers with 384 routed experts (8 per token) plus one expert every token uses, with four hyper-connection residual streams and hashed 2-/3-gram embeddings added at input and at layers 11 and 23.
- Attention is HySparse2: layers 0–23 (self-decoder) are sliding-window (window 512) except global layers 11 and 23; layers 24–46 (cross-decoder) build keys/values via bridging from layer-11/23 inputs at global layers 29, 35, 41 and KV-reuse in sparse groups.
- The expert-tied loop makes a second pass over layers 2–23 that shares only each layer's routed experts, keeps a separate copy of attention, router, shared expert, expert I/O projections, normalization, and residual-mixing, and adds 5.26B parameters (0.74%).
- Compared models are upcycling (separate copy of every layer including experts: +271.0B / 38.2%, of which 265.8B routed experts), a model loop sharing all parameters, and a layer loop applying each block layer twice with identical weights.
- SFT uses global batch 64 × 2²⁰ (1M) tokens (67M/step), Muon for matrix parameters and AdamW otherwise, peak LR 5×10⁻⁵ after 75 warmup steps decaying to 5×10⁻⁶ at step 1300 (87B tokens), weight decay 0.1, grad clip norm 2.0; model-loop step costs ~1.7× vanilla versus 69/47 ≈ 1.5× in layer executions.
- SFT data are 158 sources (mean sample ~84K tokens, ~one-third supervised) with 1–8 epochs per source and a fixed ~one-fifth subset per source; validation is 8,555 undrawn trajectories (157/158 sources) and held-out is 5,047 trajectories from 36 outside sources, both deduplicated by query/long tool output.
- Control runs confirm the pattern outside the main setting: 12-layer continued-pretraining/from-scratch runs (162B tokens) and a one-epoch no-repetition SFT (100B tokens) where the model loop stays below vanilla from 20B tokens onward, ends 0.025 lower, and after 67B tokens solves 18.6% vs 5.1% DeepSWE rollouts with 0.041 lower held-out loss.
---
## Base model
**Covers:** Appendix A — Base model

The base model is a mixture-of-experts (MoE) language model with about 700B parameters (708.9B, including about 139B in hashed n-gram embedding tables and small vision and audio encoders), about 24B of them active per token. It has 47 transformer layers, numbered 0–46, with hidden size 4096.

| Component | Specification |
|---|---|
| Total parameters | 708.9B (about 139B in hashed n-gram embedding tables and small vision/audio encoders) |
| Active per token | about 24B |
| Layers | 47 (0–46), hidden size 4096 |
| Layer 0 | dense MLP |
| Layers 1–46 | MoE layers with 384 routed experts (each token uses 8) and one expert that every token uses |
| Residuals | four hyper-connection streams |
| N-gram embeddings | hashed 2-gram and 3-gram embeddings added at the input and again at layers 11 and 23 |
| Attention | HySparse2: layers 0–23 (self-decoder) sliding-window (window 512) except global layers 11 and 23; layers 24–46 (cross-decoder) compute no keys/values from own hidden states — global layers 29, 35, 41 build theirs from inputs of layers 11 and 23; each group of five sparse layers reuses keys, values, and selected tokens of the global layer below |
| SFT start | pretraining checkpoint at 256K context |

## The expert-tied loop
**Covers:** Appendix A — The expert-tied loop

The second pass over layers 2–23 takes the output of the first pass as its input. The two passes share the routed experts of each layer. Each pass has its own copy of everything else in the layer:

- attention
- the router
- the expert that every token uses
- the projections into and out of the latent space of the experts
- normalization
- residual-mixing parameters

Both copies start from the pretrained layer, and the extra copy adds 5.26B parameters (0.74%).

Each pass computes its own keys and values, and the layers after the block read only the second pass: their global layers build their keys and values from the inputs that layers 11 and 23 receive in that pass.

![Unrolled looped model showing two passes over layers 2–23, KV bridging, and KV reuse](images/source-p14-1.png)

![One block layer in its two passes, sharing routed experts with separate attention and router copies](images/source-p14-2.png)

Verbatim caption:

> **Figure A.1** **MiMiMo, unrolled.** **(a)** The model of Figure 2a unrolled: the layers in their order of execution, from bottom to top; the attention layout follows HySparse2 (Wei et al., 2026). Layers 2–23 are executed twice, and the second pass reads the output of the first. Each pass computes its own keys and values, and the cross-decoder reads only the second pass: its global layers build their keys and values from the input that layer 11 or 23 receives in that pass (KV bridging), and each group of sparse layers reuses the keys, values, and selected tokens of the global layer below it (KV reuse). **(b)** Both passes of a layer use the same routed experts. Everything else in the layer exists once per pass; of these copies, only attention and the router are drawn.

## Compared models
**Covers:** Appendix A — Compared models

| Model | Construction | Added parameters |
|---|---|---|
| Upcycling | each pass gets its own copy of every layer of the block, routed experts included | 271.0B (38.2%), 265.8B of them routed experts |
| Model loop | shares every parameter between the passes | not quantified here |
| Layer loop | applies each layer of the block twice in a row with the same weights | not quantified here |

## Training
**Covers:** Appendix A — Training (p. 13)

| Setting | Value |
|---|---|
| Global batch | 64 packed sequences of 2²⁰ (1M) tokens, 67M tokens per step |
| Optimizers | Muon for matrix parameters; AdamW for all others |
| Learning rate | peak 5×10⁻⁵ after 75 warm-up steps, decayed linearly to 5×10⁻⁶ at end of training (step 1300, 87B tokens) |
| Weight decay | 0.1 |
| Gradient clipping | norm 2.0 |
| Layer loop | stopped at step 1084; last checkpoint at step 1000 (67B tokens) |
| Step cost (same GPU count) | model-loop step ~1.7× vanilla step, against 69/47 (~1.5×) in layer executions |

## Data and evaluation
**Covers:** Appendix B — Data and Evaluation (p. 14)

### Data
- SFT data come from 158 sources covering software engineering, web and visual design and other content creation, general-assistant and computer-use tasks, and research.
- A sample averages about 84K tokens, about a third of which are supervised (reasoning, tool calls, and final responses).
- The recipe assigns each source between one and eight epochs, and each source contributes a fixed subset of about a fifth of its samples.
- Mean times drawn samples have been seen (current draw included) reaches 2, 3, 4, and 5 after 24B, 46B, 62B, and 82B tokens.

### Validation and held-out sets
- Validation: samples of each training source never drawn (about 80% of each source), after removing any sample sharing its user query or a long tool output with a trained sample; 8,555 trajectories covering 157 of 158 sources (28 sources trained once, 72 trained two to three times, 35 trained four to six times, 22 trained eight times).
- Held-out: 5,047 trajectories from 36 sources outside the training mixture, produced by a different data pipeline, in design, general assistance, research, robotics, and code; most domains also occur in training; deduplicated against training data the same way.

### Seen and unseen samples
- For Figure 6a, after 87B tokens: one drawn training sample from each of 75 sources and one validation sample from each of 89 sources; models compared on the same samples, never the two kinds against each other.
- Figure 1b training-loss curve is a 51-step centered mean of the difference on the same batches, from 17B tokens on.

### Agentic benchmarks
- Served in 8-bit floating point (FP8) with 512K-token context, sampled with server defaults.
- DeepSWE: 113 repository-level software-engineering tasks graded by hidden tests; three rollouts per task, four-hour limit.
- AutomationBench: multi-application business workflows through REST APIs; public 600-task set, one rollout per task, at most 50 steps.
- Internal benchmark: 200 feature requests in 167 repositories graded by hidden tests; three rollouts per task, three-hour limit.
- Two public benchmarks run with own agent harness.
- Tokens per rollout are all tokens the model generates over a rollout's requests (reasoning included), averaged over all rollouts of a benchmark.
- For Figure 9c, a model solves a task if at least one rollout passes; on tasks both models solve (47 of 113 DeepSWE, 170 of 600 AutomationBench, 98 of 200 internal), average passing-rollout tokens within a task then over tasks.

## The 12-layer runs
**Covers:** Appendix C — The 12-Layer Runs (pp. 14–15)

### Model and loops
- Both 12-layer runs use a text-only model of the same family without hashed n-gram embeddings: 12 layers, hidden size 1408, 24.1B parameters.
- Layer 0 has a dense MLP; layers 1–11 are MoE layers with 512 routed experts (each token uses 8).
- Layer 6 attends to the whole context; other layers use sliding-window attention (window 512); layers 7–11 compute keys/values from the input of layer 6.
- Second pass covers layers 1–6 (18 layer executions instead of 12); layers after the block read the second pass.
- Loops and upcycling defined as in the SFT run: expert-tied loop adds 0.5% to parameter count; upcycling adds 53%.
- From-scratch run: every model initialized randomly; its 18-layer model has the upcycled architecture with two copies of layers 1–6 initialized independently, and the expert-tied loop's two per-pass copies of other weights also initialized independently.

### Data and training
- Continued-pretraining start: checkpoint pretrained for 162B tokens on web and code text with every document read once.
- Both runs train 162B tokens (2,416 steps of 2,048 sequences of 2¹⁵ / 32K tokens) on the same data: a fixed high-quality web+code subset (~20B tokens) supplies 85% of tokens and is read 6.9 times; the other 15% are once-read documents from other sources.
- All models of a run see the same batches.
- Continued-pretraining LR: rises over 242 steps to peak 1.5×10⁻³ (0.56× pretraining peak), decays linearly to 10⁻⁵.
- From-scratch LR: schedule of original pretraining (same warmup/decay) with peak 2.66×10⁻³.

### Evaluation
- Validation losses on 668M tokens of untrained documents: one quarter each from high-quality web, high-quality code, other web, and other code; for high-quality and other sources report mean of web and code loss.
- Held-out loss is mean over four test sets: academic documents in English, in Chinese, and in several languages, plus 1,458 code repositories.

### Distance between the two copies
- For Figure 7c, compare upcycled routed-expert copies W₁ (first pass) and W₂ (second) by ‖W₁ − W₂‖/‖W₂‖ (Frobenius norms over expert weight matrices of all block layers), read from full-precision training-checkpoint weights.
- Continued-pretraining run measured on all experts of layers 1–6; SFT run on 24 of the 384 experts of each of layers 2–23.

## SFT without repetition
**Covers:** Appendix D — SFT without Repetition (p. 16)

- Separate SFT run on the same 158 sources for one epoch, drawing on all samples of a source where needed so no sample is seen twice; starts from a later pretraining checkpoint.
- Only vanilla and model loop trained here.
- Model loop's training loss is below vanilla's at every step from 20B tokens to the end at 100B tokens, by 0.025 at the end.
- After 67B tokens it solves 18.6% of DeepSWE rollouts against 5.1% (five rollouts per task), and its held-out loss is 0.041 lower.
