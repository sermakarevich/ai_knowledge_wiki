> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Setup — Base Model, Loops, and Evaluation
**In one sentence:** The setup loops layers 2–23 of a ~700B-parameter (24B active) 47-layer HySparse2 MoE twice — 69 instead of 47 layer executions per token — comparing three weight-sharing loops against vanilla and depth-upcycled baselines at equal training tokens, fine-tuned on long-horizon agentic trajectories and judged by agentic benchmarks plus validation/held-out trajectory loss.
## Key points
- Base model is an MoE with about 700B parameters (about 24B active per token) and 47 layers numbered 0–46, built on HySparse2 architecture.
- First half (layers 0–23) is the self-decoder of a YOCO-style design, with sliding-window attention everywhere except two global layers, 11 and 23; the cross-decoder builds its global-layer keys/values from inputs of layers 11 and 23 (KV bridging) and reuses them in sparse layers (KV reuse).
- In each looped MoE layer a router sends each token to 8 of 384 experts, which hold 98% of the parameters of the layers looped over.
- Each loop starts from the pretrained model and executes layers 2–23 twice, giving 69 layer executions per token instead of 47, differing only in execution order and what the two passes share.
- The expert-tied loop (MiMiMo) shares only the experts between passes, keeps a separate copy of attention, router, and norms per pass, adds 0.74% parameters, and is the loop reported in the main results.
- Depth upcycling copies layers 2–23 and trains the copies separately, executes 69 layers per token in loop order, shares no layer weights, and has 38% more parameters; all models are compared at equal training tokens.
- SFT trains all models on long-horizon agentic trajectories (about 84K tokens on average) from 158 sources for 87B tokens with identical samples, order, and hyperparameters, evaluating checkpoints at 27B, 40B, 54B, 67B, and 87B tokens; from 50B tokens on, 92% of samples in a batch are repeats, and the layer loop was stopped early at 67B tokens.
- Evaluation uses DeepSWE (113 repository-level software-engineering tasks), AutomationBench (600 business workflow tasks), and an internal 200-task / 167-repository feature-request benchmark (pass rate, mean generated tokens per rollout, mean model requests), plus next-token cross-entropy loss on 8555 unseen validation trajectories grouped by source repetition (once, 2–3, 4–6, 8 times) and 5047 held-out trajectories from 36 sources outside the training mixture.
---
## Base model
**Covers:** Section 2 Setup — Base model; Figure 2

The studied model is an MoE language model with about 700B parameters (about 24B active per token) and 47 layers, numbered 0–46, built on the HySparse2 architecture (Wei et al., 2026).

The first half, layers 0–23, is the self-decoder of a YOCO-style design (Sun et al., 2024), with sliding-window attention everywhere except at two global layers, 11 and 23. The second half, the cross-decoder, computes no keys and values from its own hidden states: its global layers build theirs from the inputs of layers 11 and 23 (KV bridging), and its sparse layers reuse those of the global layer below them (KV reuse; Figure 2a).

In an MoE layer a router sends each token to 8 of 384 _experts_, which hold 98% of the parameters of the layers we loop over.

![Figure 2 — The MiMiMo architecture and the models compared: (a) attention layout with layers 2–23 executed twice and (b) execution order and weight sharing](images/source-p3-1.png)

> Verbatim caption from the chunk: “**Figure 2** **The MiMiMo architecture and the models we compare.** **(a)** MiMiMo has the attention layout of HySparse2 and executes layers 2–23 of its self-decoder twice: the arrow sends the output of layer 23 back to layer 2, and the two passes share the experts. Without the arrow this is the vanilla model. The cross-decoder reads the second pass through KV bridging (blue) and KV reuse (green). **(b)** The layers of each model in their order of execution. A color is a set of weights: a cell that is orange again is the same weights executed again, and purple is a second copy with weights of its own. The layer loop repeats each layer in place. The model loop, the expert-tied loop, and upcycling repeat the block as a whole, and their two passes share every weight, only the experts, and nothing, respectively. The expert-tied loop, framed, is the loop of MiMiMo and ‘the loop’ of the text.”

## Three loops
**Covers:** Section 2 Setup — Three loops

Each loop starts from the pretrained model and executes layers 2–23 twice, 69 layers per token instead of 47. The loops differ in the order of execution and in what the two passes share (Figure 2b).

| Loop | Execution order | What the two passes share | Added parameters |
|---|---|---|---|
| Layer loop | Each layer of the block twice in place (Sequence order of Takase and Kiyono, 2023; cf. Gao et al., 2026) | Same weights | None |
| Model loop (standard looped transformer) | Block twice as a whole; second pass reads output of first | Every weight | None |
| Expert-tied loop (MiMiMo / “the loop”) | Block twice as a whole, in model-loop order | Only the experts; each pass has its own copy of attention, router, normalization, etc., both starting from the pretrained layer | +0.74% |

The chunk states: “The expert-tied loop gives the best results in the 700B model (Section 3), so we report the main results for it. MiMiMo is the HySparse2 model with this loop (Figure 2a; Figure A.1 shows it unrolled).”

## Models compared with the loops
**Covers:** Section 2 Setup — Models we compare with

Two models start from the same pretrained checkpoint as the loops:

- _Vanilla_ model: no second pass.
- _Depth upcycling_ (_upcycling_): applies upcycling (Komatsuzaki et al., 2023) to depth — copies layers 2–23 and trains the two copies separately, as in depthwise stacking (Du et al., 2024) and depth up-scaling (Kim et al., 2024). It executes 69 layers per token in the order of the loop, but its two passes share no layer weights, and it has 38% more parameters.

Comparison rule stated in the chunk: “We compare all models at equal training tokens.”

## Fine-tuning on agentic trajectories
**Covers:** Section 2 Setup — Fine-tuning on agentic trajectories

All models are trained by supervised fine-tuning (SFT) on long-horizon agentic trajectories (about 84K tokens on average) from 158 sources in software engineering, design, general assistance, computer use, and research.

- Data recipe trains each source between one and eight times; such data are scarce.
- All models see the same samples in the same order with the same hyperparameters.
- Training runs for 87B tokens; checkpoints evaluated at 27B, 40B, 54B, 67B, and 87B tokens.
- From 50B tokens on, 92% of the samples in a batch are repeated ones.
- The layer loop was stopped early; its last checkpoint is at 67B tokens.

## Evaluation
**Covers:** Section 2 Setup — Evaluation

Three agentic benchmarks:

- DeepSWE (Huang et al., 2026): 113 repository-level software-engineering tasks.
- AutomationBench (Shepard and Salimans, 2026): 600 business workflow tasks.
- Internal feature-request benchmark: 200 tasks in 167 repositories.

A rollout is one attempt at a task. Reported measures: pass rate, mean number of tokens generated per rollout (reasoning included), and mean number of model requests.

Trajectory-loss sets that no model is trained on:

- _Validation_ set: 8555 unseen trajectories from the training sources, grouped by how often the recipe trains their source (once, 2–3, 4–6, or 8 times).
- _Held-out_ set: 5047 trajectories from 36 sources outside the training mixture.

Losses are next-token cross-entropies (natural logarithm) averaged over all supervised tokens of a set. Appendices A and B give details, and Appendix E the full results.

## Continued pretraining and pretraining from scratch
**Covers:** Section 2 Setup — Continued pretraining and pretraining from scratch

Two further runs train a smaller model more heavily, on repeated text:

- Model: 12-layer model of the same family (24B parameters), trained on 162B tokens of web and code text, 85% of them from a high-quality subset read about seven times.
- _Continued-pretraining run_: starts from the model’s pretrained checkpoint.
- _From-scratch run_: starts from random initialization.
- Second pass covers layers 1–6; loops are defined as in the SFT run.
- Continued-pretraining run also trains upcycling.
- From-scratch run, with no trained block to copy, trains instead an _18-layer model_: each of its 18 layer executions per token has weights of its own, all initialized independently.
- For both runs the reported measures are validation loss on the sources of the repeated data and on the other sources, and the held-out loss (Appendix C).
