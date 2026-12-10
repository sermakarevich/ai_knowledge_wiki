[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Scaling Looped Language Models: Regularization and Efficiency in Depth — Overview
**In one sentence:** Scaling looping to a 700B-parameter HySparse2 MoE via a second pass over a 22-layer self-decoder block shows the expert-tied loop (MiMiMo) is parameter-efficient (+0.74% params), self-regularizing, and token-efficient.
## Key points
- Looped models execute a block of layers more than once with shared weights, adding computational depth without adding parameters; controlled studies so far stopped at tens of billions of parameters.
- This work scales looping to a ~700B-parameter mixture-of-experts (MoE) model built on the HySparse2 architecture by adding a second pass over a 22-layer block of its self-decoder, fine-tuned on agentic trajectories.
- Three loops are compared against the unlooped model and depth upcycling (which gives the second pass its own copy of the block); the best, the expert-tied loop, shares only the experts between its two passes.
- HySparse2 with the expert-tied loop is called **MiMiMo**; it adds 0.74% to the parameter count versus 38% for depth upcycling for the same second pass at the same compute.
- The loop ends with the lowest validation and held-out losses of all models and matches depth upcycling on three agentic benchmarks with one-fiftieth of the added parameters.
- It is self-regularizing: on trajectories seen up to eight times, it ends with a higher training loss than the unlooped model but an 11% lower validation loss (0.072 lower), a gain that grows with repetition.
- It is token-efficient: pass rates are 8.5 to 20.9 points higher than the unlooped model with 11% to 36% fewer generated tokens per rollout, including 44.0% vs 23.0% on DeepSWE rollouts.
---
## Abstract — loop to 700B MoE, three loops vs vanilla vs upcycling
**Covers:** Abstract (Figure 1)

> "Looped language models execute a block of layers more than once with shared weights, which adds computational depth without adding parameters."

The authors scale looping to a **700B-parameter mixture-of-experts (MoE) language model** built on the **HySparse2** architecture: they add a second pass over a 22-layer block of its self-decoder, fine-tune on agentic trajectories, and compare three loops with the unlooped model and depth upcycling, which gives the second pass its own copy of the block.

The best of the three, the _expert-tied loop_, shares only the experts between its two passes; HySparse2 with this loop is called **MiMiMo**.

![Figure 1: Looping in a 700B-parameter model is parameter-efficient, self-regularizing, and token-efficient](images/source-p1-1.png)

**Figure 1 — Looping in a 700B-parameter model is parameter-efficient, self-regularizing, and token-efficient.** Supervised fine-tuning (SFT) of an MoE model on agentic trajectories seen up to eight times, for 87B tokens. (a) Three ways to add a second pass over a 22-layer block, at equal FLOPs: the model loop shares every weight between the two passes, depth upcycling nothing, and the expert-tied loop (the loop of MiMiMo) only the experts. (b, c) The expert-tied loop against the vanilla model: (b) differences in training (+0.014) and validation (−0.072) loss; (c) pass rates, and tokens generated per rollout relative to the vanilla model.

## Introduction — what was open and what MiMiMo finds
**Covers:** Section 1 Introduction

Controlled comparisons of looped models reached at most tens of billions of parameters, and most were trained from scratch. Two questions remained open:

> "which loop one should build in a model an order of magnitude larger, and whether it still pays off there, on the agentic tasks that such models are trained for."

Setup per the chunk:

- Each loop adds a second pass over a 22-layer block of the pretrained model's self-decoder.
- All models are fine-tuned on the same long-horizon agentic trajectories (Figure 1).
- Loops differ in the order of execution and in what the two passes share (Figure 2b, not in this chunk).
- Comparison includes the unlooped model and depth upcycling, which adds the same second pass but with weights of its own; the comparison is repeated under heavier training of a smaller model, in continued pretraining and from scratch.

How a loop is built matters: looping over the whole block generalizes better than repeating each layer in place, and in the 700B model the loop that works best shares only the experts between its two passes (details in Section 3). Below, "the loop" refers to the expert-tied loop. MiMiMo combines HySparse2 attention, a loop over the self-decoder, and experts tied between the two passes.

Three findings at this scale:

- **Parameter-efficient (Section 3).** The loop adds 0.74% to the parameter count; depth upcycling adds 38% for the same second pass at the same compute. After fine-tuning, the loop has the lowest validation and held-out losses of all models and matches upcycling on all three benchmarks, with one-fiftieth of the added parameters.
- **Self-regularizing (Section 4).** High-quality data are scarce and therefore trained on repeatedly; on trajectories seen up to eight times, the loop ends with a _higher_ training loss than the unlooped (vanilla) model, yet its validation loss is 0.072 (11%) _lower_, and the gain grows with repetition. What regularizes is the sharing, not the depth: under heavier training of a smaller model, depth without shared weights overfits, and the loop overtakes depth upcycling.
- **Token-efficient (Section 5).** With the loop, the model solves 44.0% of DeepSWE rollouts against 23.0% for the vanilla model and is ahead on two further benchmarks, with 11% to 36% fewer generated tokens per rollout.
