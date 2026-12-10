> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Scaling Looped Language Models: Regularization and Efficiency in Depth — Intermediate

## The problem

Large language models are now trained for long-horizon agentic work, where a single sample is a whole
trajectory of reasoning, tool calls, and replies averaging tens of thousands of tokens from few sources.
Because good agentic data are scarce, the same trajectories are trained on repeatedly, with some sources read
as many as eight times against once for abundant data, so repetition rather than novelty dominates late batches.

Repeated samples are easy to memorize, so training loss keeps falling while loss on unseen trajectories first falls
and then turns upward, which is the classic overfitting signature that appears once roughly nine out of ten samples
in each batch are repeats, as observed from about the midpoint of the fine-tuning run onward.
The engineering question is therefore how to add depth that helps agentic pass rates without paying for memorization.

Prior controlled studies had not answered that at frontier scale, reaching at most tens of billions of parameters against
the roughly seven-hundred-billion-parameter class studied here, and mostly training from scratch against fine-tuning a
pretrained checkpoint on repeated agentic trajectories.
The paper isolates the choice by starting every candidate from the same pretrained mixture-of-experts checkpoint,
executing the same early self-decoder block twice for about sixty-nine layer executions per token against about
forty-seven without the second pass, and training all variants on the same trajectories in the same order at equal tokens.
It judges them jointly by agentic pass rates together with validation loss on unseen trajectories from training sources
against held-out loss on sources outside the training mixture, including depth upcycling with its own weights at the same
compute so order and sharing separate cleanly from added depth and parameters.

## Main ideas

1. **Expert-tied whole-block loop (MiMiMo).** The central design repeats the whole early self-decoder block as one
block with the second pass reading the first, and shares only each layer's routed experts between the two passes.
Each pass keeps its own attention, router, always-used expert, projections, normalization, and residual mixing, both
starting from the same pretrained layer, and because experts dominate the block this adds under one percent to parameters
against about thirty-eight percent for a full independent copy, or roughly one-fiftieth of the added parameters.

2. **Order-and-sharing study at large scale.** The work separates what to repeat from what to share by comparing in-place
repetition of each layer against whole-block repetition with identical weights and compute, and full sharing against
expert-only sharing against no sharing at equal training tokens and equal compute.
The large fine-tuning run is complemented by heavier-training smaller-model runs on repeated text, continued and from-scratch,
plus a no-repetition fine-tuning control, so depth without sharing is tested through upcycling and deeper unshared models
and initialization is tested when per-pass weights start independent rather than from the same pretrained layer.

3. **Sharing-as-regularizer account of looping.** The authors frame the second pass as regularizing through the tie between
its weights and the first pass, a tie the loop keeps by construction while upcycling lets copies drift apart.
They test it by tracking training loss against validation and held-out loss as repetition grows, splitting validation by how
often each source is trained, comparing seen-sample loss against unseen-sample loss from the same heavily repeated sources,
and measuring how far apart the two expert copies drift after fine-tuning against heavier continued pretraining.

## How it works

The base model is a mixture-of-experts transformer with about four dozen layers where each sparse layer routes each token
to a handful of experts out of several hundred, so experts dominate the parameters of any looped block, with about twenty-four
billion active parameters per token against about seven hundred billion total.
The loop covers the early self-decoder up to its second global-attention layer and sends the region output back to its start
for one additional pass; each pass computes its own keys and values and downstream layers read only the second pass.

The three loop candidates differ only in order and sharing, not coverage or execution count.
The layer loop applies each layer twice in place before moving on, while the model loop and expert-tied loop each run the whole
block once and then again from its start, the former reusing every weight for no added parameters against a small second copy
of non-expert weights for the latter and a full second copy including experts for upcycling.
All variants execute the same layer evaluations per token at the same training-token budget, so validation and pass-rate gaps
read as consequences of order and sharing rather than data or compute.

Training makes the regularization test possible because sources repeat between a single reading against eight readings while unseen trajectories from the same
sources and separate outside sources are held out, with about ninety-two percent repeats against about eight percent new samples per batch from the midpoint onward.
Early on, when most samples are new, looped models fit at least as closely as the unlooped model; once repeats dominate, the loop's
training loss crosses above the unlooped model's, near forty-six billion tokens against eighty-seven billion total, while validation
stays below, the expected signature if sharing constrains memorization rather than adding free capacity.
The no-repetition control confirms it: with no sample seen twice, the loop's training loss stays below throughout, by about 0.025
at the end against above by about 0.014 with repetition, so higher training loss is caused by repetition.

## Evidence

From about 40B training tokens onward the expert-tied loop holds the lowest validation loss at equal tokens, ending at
about 0.571 against about 0.573 for upcycling, against about 0.582
for the fully shared model loop, and against about 0.643 for the unlooped model.
Held-out loss ranks the same way at about 1.699 against about 1.702 for upcycling, against about
1.710 for the model loop, and against about 1.756 for the unlooped model.

No agentic benchmark separates the loop from upcycling despite the parameter gap: about 44.0% against about
45.1% on software engineering, about 44.3% against about 44.8%
on workflows, and about 49.7% against about 47.2% on the internal feature-request set,
with the unlooped model far behind at about 23.0% against about 44.0% for the loop.
The prices differ greatly at about 5.3B added parameters, under 1%, against about 271B
added parameters, about 38%, for the same second pass at the same compute.

Whole-block repetition beats in-place repetition with identical weights and compute: at the layer loop's final checkpoint it sits about
0.027 below the unlooped model in validation loss against about 0.053 below for the model loop,
about half the gain, trailing on software engineering at about 22.7% against about 38.9%.
The ordering holds at all six checkpoints of the smaller continued-pretraining runs in both validation and held-out loss, the loop ahead
against the layer loop behind at each checkpoint.
Sharing only experts then beats sharing everything from the same pretrained start: below the model loop at every large-run checkpoint and all
six continued-pretraining checkpoints, ending ahead on all three benchmarks including about 44.0% against about
37.2%, near seven points; from random initialization with independent per-pass starts the order reverses against the model loop by about
0.016 in validation loss on repeated-data sources.

The loop fits repeated data less closely but generalizes better, increasingly with repetition.
It ends about 0.014 higher than the unlooped model in training loss against about 0.072, about 11%,
lower in validation and about 0.057 lower in held-out loss.
From its early minimum the unlooped validation loss rises by about 0.082 against only about 0.042 for
the loop; between early and final checkpoints the gain grows from about 0.036 to about 0.105 on 8-times
sources against only about 0.023 to about 0.030 on once-trained sources.
On 8-times sources it ends about 0.029 higher on seen samples against about 0.089 lower on unseen ones,
and best of the three loops at about 0.057 below in held-out against about 0.046 below, and about 0.105
below on 8-times validation against about 0.090 below.

Sharing rather than depth explains it under heavier training.
Upcycling fits progressively closer until about 0.092 below the loop in training loss, yet ends about 0.020 above
the unlooped model in repeated-source validation against about 0.060 below for the loop.
From scratch the deeper unshared model reaches about 0.729 in training loss against about 0.851 for the loop, yet ends
about 0.106 above the unlooped model on repeated-source validation against about 0.020 to 0.053 below
for the loops; upcycling copies end about 5.2% apart after fine-tuning, where it nearly matches the loop, against about 79%
apart after continued pretraining, where it ends above the unlooped model.

The loop is also token-efficient, solving more tasks with fewer generated tokens per attempt: pass rates about 8 to 21 points higher than the
unlooped model with about 11% to 36% fewer tokens per rollout, including about 44.0% against about 23.0%
solved on software-engineering rollouts.
That matches the argument that iterating in depth can stand in for some reasoning otherwise spelled out in tokens, reported here as an empirical rollout
property with reasoning tokens included in the per-rollout counts.

## How to apply it

When fine-tuning a large pretrained mixture-of-experts model on scarce agentic data that must be repeated, prefer a second pass over an early block with
shared routed experts over adding an independent copy of the block.
The evidence says it reaches essentially the same software-engineering and workflow pass rates as full upcycling at roughly one-fiftieth of the added
parameters while generalizing better on unseen trajectories from heavily repeated and fully held-out sources.
Treat full duplication as paying for training-set fit without unseen-data gains once repetition is heavy, since its training loss falls further below while
validation ends above the baseline.

Implement the loop by repeating the block as a whole rather than each layer in place, sharing only routed experts with per-pass attention, router, and norms
initialized from the same pretrained layer, and route downstream attention only from the second pass.
Compare candidates at equal training tokens and equal compute rather than equal parameters, since the win is efficiency in depth, and do not carry the
pretrained ranking to random initialization, where independent per-pass starts reverse expert-tied against fully shared.
Diagnose with training loss against repetition-split validation and held-out loss plus expert-copy distance and pass rate jointly with mean tokens per rollout:
expect training above baseline once repeats dominate with validation below and widening on the most-repeated sources, small single-digit-percent drift when
healthy against many tens of percent when memorizing, and more tasks solved with substantially fewer tokens per attempt.
