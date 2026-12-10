> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# What to Repeat and What to Share
**In one sentence:** How a loop is built matters — looping over the whole block generalizes better than repeating each layer in place, and in a pretrained model sharing only the experts gives better results than sharing every weight, ending with the lowest validation and held-out losses of all models and matching upcycling on benchmarks with one-fiftieth of the added parameters.
## Key points
- The layer loop and the model loop execute the same layers the same number of times with the same weights and compute, differing only in order of execution, yet repeating the whole block generalizes better than repeating each layer in place.
- At its last checkpoint at 67B tokens, the layer loop is 0.027 below the vanilla model in validation loss — half of the model loop's gain of 0.053 — and behind it on all three benchmarks, with 22.7% against 38.9% on DeepSWE.
- The model loop is also ahead of the layer loop in validation and held-out loss at all six checkpoints of both runs of the 12-layer model.
- In the SFT run the expert-tied loop's validation and held-out losses are lower than the model loop's at every checkpoint, and it ends ahead on all three benchmarks, on DeepSWE by 6.8 points (44.0% against 37.2%).
- In continued pretraining the expert-tied loop's validation and held-out losses are likewise below the model loop's at all six checkpoints — but from scratch, where per-pass weights start from independent random initializations rather than the same pretrained layer, the model loop ends ahead instead, by 0.016 in validation loss on the sources of the repeated data.
- Upcycling adds the same second pass at the same compute but shares nothing — giving the second pass its own experts — adding 271B parameters (38%), against 5.3B (0.74%) for the loop and none for the model loop.
- From 40B tokens on, the loop has the lowest validation loss and the lowest held-out loss of all models; after 87B tokens its validation loss is 0.571 (against 0.573 for upcycling, 0.582 for the model loop, 0.643 for vanilla) and its held-out loss is 1.699 (against 1.702, 1.710, and 1.756).
- No benchmark separates the loop from upcycling — 44.0% against 45.1% on DeepSWE, 44.3% against 44.8% on AutomationBench, and 49.7% against 47.2% on the internal benchmark — while the second copy of the experts buys upcycling a closer fit to training data by 0.017 in training loss but no gain on unseen data.
---
## Repeat the whole block, not each layer
**Covers:** Section 3, layer loop vs model loop (SFT run to 67B tokens; continued-pretraining 12-layer runs)

The layer loop and the model loop execute the same layers the same number of times, with the same weights and compute; they differ only in the order of execution.

> "At its last checkpoint, at 67B tokens, the layer loop is 0.027 below the vanilla model in validation loss, half of the model loop's gain of 0.053, and behind it on all three benchmarks, with 22.7% against 38.9% on DeepSWE (Figure 3, Table E.1)."

> "The model loop is also ahead of the layer loop in validation and held-out loss at all six checkpoints of both runs of the 12-layer model (Figure 4, Tables E.2 and E.3)."

| Comparison | Metric | Layer loop | Model loop |
|---|---|---|---|
| SFT run, last checkpoint at 67B tokens | Validation-loss gain vs vanilla | 0.027 | 0.053 |
| SFT run | DeepSWE pass rate | 22.7% | 38.9% |
| SFT run | Benchmarks overall | behind on all three | ahead on all three |
| Continued pretraining, 12-layer model, both runs | Validation + held-out loss, all six checkpoints | behind | ahead |

The layer loop was stopped after its checkpoint at 67B tokens.

![Figure 3a — validation loss in the SFT run, where the expert-tied loop generalizes best and the layer loop worst](images/source-p5-1.png)

![Figure 3b — held-out loss in the SFT run](images/source-p5-2.png)

![Figure 3c — DeepSWE pass rate in the SFT run](images/source-p5-3.png)

**Figure 3 — In the SFT run the expert-tied loop generalizes best of the three loops, and the layer loop worst.** (a) Validation loss. (b) Held-out loss. (c) Pass rate on DeepSWE.

In continued pretraining the three loops rank as in the SFT run (Figure 4): losses are differences from the vanilla model, with top labels marking 2, 4, and 6 completed readings of the repeated data — (a, b) validation loss on the sources of the repeated data and on the other sources, (c) held-out loss.

## In a pretrained model, share only the experts
**Covers:** Section 3, expert-tied loop vs model loop (SFT run; continued-pretraining run; from-scratch contrast)

> "In the SFT run the expert-tied loop's validation and held-out losses are lower than the model loop's at every checkpoint (Figure 3a, b), and it ends ahead on all three benchmarks, on DeepSWE by 6.8 points (44.0% against 37.2%; Figure 3c)."

> "In the continued-pretraining run its validation and held-out losses are likewise below the model loop's at all six checkpoints (Figure 4)."

Contrast from scratch:

> "From scratch, where the per-pass weights of the expert-tied loop start from independent random initializations rather than from the same pretrained layer, the model loop ends ahead instead, by 0.016 in validation loss on the sources of the repeated data (Table E.3)."

| Setting | Metric | Expert-tied loop | Model loop |
|---|---|---|---|
| SFT run, every checkpoint | Validation and held-out loss | lower | higher |
| SFT run, final | DeepSWE | 44.0% | 37.2% (gap 6.8 points) |
| SFT run, final | Benchmarks overall | ahead on all three | behind on all three |
| Continued pretraining, all six checkpoints | Validation and held-out loss | below | above |
| From scratch | Validation loss on sources of repeated data | behind by 0.016 | ahead by 0.016 |

## With one-fiftieth of the added parameters, the loop has the lowest losses and matches upcycling on the benchmarks
**Covers:** Section 3, expert-tied loop vs upcycling (SFT run, 27–87B tokens; pass rates after 87B tokens)

> "Upcycling adds the same second pass, at the same compute, but shares nothing: it gives the second pass its own experts as well and adds 271B parameters (38%), against 5.3B (0.74%) for the loop and none for the model loop (Figure 1a)."

> "From 40B tokens on, the loop has the lowest validation loss and the lowest held-out loss of all models."

After 87B tokens:

| Metric | Loop (expert-tied) | Upcycling | Model loop | Vanilla |
|---|---|---|---|---|
| Validation loss | 0.571 | 0.573 | 0.582 | 0.643 |
| Held-out loss | 1.699 | 1.702 | 1.710 | 1.756 |

> "No benchmark separates the loop from upcycling: 44.0% against 45.1% on DeepSWE, 44.3% against 44.8% on AutomationBench, and 49.7% against 47.2% on the internal benchmark."

| Benchmark (after 87B tokens) | Loop | Upcycling |
|---|---|---|
| DeepSWE | 44.0% | 45.1% |
| AutomationBench | 44.3% | 44.8% |
| Internal benchmark | 49.7% | 47.2% |

> "The second copy of the experts buys upcycling a closer fit to the training data, by 0.017 in training loss, but no gain on unseen data."

**Figure 5 — In the SFT run the loop ends with lower losses than upcycling and matches it on the benchmarks, with one-fiftieth of the added parameters.** (a) Validation loss. (b) Held-out loss. (c) Pass rates after 87B tokens.
