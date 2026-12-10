> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Related Work
**In one sentence:** This section positions MiMiMo — a whole-block loop sharing only experts between its two passes — against prior work on looped language models, what to repeat/share, depth upcycling/growth, and looping as regularization, and concludes it is parameter-efficient, self-regularizing, and token-efficient at 700B scale.
## Key points
- Looped models build on layer sharing since Universal Transformer (Dehghani et al., 2019) and ALBERT (Lan et al., 2020), with recent work on what looping adds computationally and on converting pretrained models into looped ones.
- PonderLM and PonderLM-2 run the whole model more than once per token and feed a continuous state from each pass into the next pass's input.
- A recurring argument is that "iterating in depth can stand in for reasoning spelled out in tokens," and the shorter rollouts of Section 5 are in line with it.
- For sharing order, Takase and Kiyono (2023) found neither Sequence order (1, 1, 2, 2, 3, 3) nor Cycle order (1, 2, 3, 1, 2, 3) consistently better, while this work finds the Cycle order (model loop) better in all three runs, from scratch included.
- In depth upcycling, Du et al. (2024) found stacking copies of trained layers best, and better when the model is repeated as a whole than when each layer is copied in place — the same ordering found here between model loop and layer loop.
- As regularization, classical structural regularizers cited are soft weight sharing (Nowlan and Hinton, 1992) and tied embeddings, memorization grows with duplication and precedes overfitting, and a looping-derived penalty pulls weights of different blocks together (Saunshi et al., 2025).
- The conclusion restates the result at 700B: the expert-shared whole-block loop (MiMiMo) adds less than 1% parameters versus 38% for depth upcycling, ends with lower validation and held-out losses in fine-tuning, matches upcycling on three agentic benchmarks, fits repeated training data less closely but generalizes better, and passes more agentic tasks with fewer tokens per rollout.
---
## Looped language models
**Covers:** Section 6, "Looped language models" paragraph

Layers have been shared across depth since the Universal Transformer (Dehghani et al., 2019) and ALBERT (Lan et al., 2020).

Recent work studies what looping adds computationally (Fan et al., 2025; Geiping et al., 2025; Giannou et al., 2023; Saunshi et al., 2025; Yang et al., 2024; Zhu et al., 2025b) or converts pretrained models into looped ones (Chen et al., 2026a; McLeish et al., 2026).

PonderLM and PonderLM-2 (Zeng et al., 2026a,b) pretrain language models that run the whole model more than once per token and feed a continuous state from each pass into the input of the next.

A recurring argument is that iterating in depth can stand in for reasoning spelled out in tokens (Geiping et al., 2025; Saunshi et al., 2025; Zhu et al., 2025b); the shorter rollouts of Section 5 are in line with it.

Shared-layer and looped MoE models have been trained from scratch (Csordás et al., 2024; Gao et al., 2026; Wang et al., 2026b), and closest to MiMiMo is a looped YOCO self-decoder (Sun et al., 2026).

## What to repeat and what to share
**Covers:** Section 6, "What to repeat and what to share" paragraph

Takase and Kiyono (2023) compare a Sequence order of shared layers (1, 1, 2, 2, 3, 3), described as "our layer loop," with a Cycle order (1, 2, 3, 1, 2, 3), described as "our model loop," and find neither consistently better; this work finds the Cycle order better in all three runs, from scratch included.

Bae et al. (2025) add low-rank modules for each repetition, which loosen the tie between the passes.

In much smaller MoE models trained from scratch, the experts have been tied across layers while attention and routers stay separate (Jaggi, 2026), and across the passes of a loop in which each pass has attention of its own (Wang et al., 2026a).

## Upcycling and model growth
**Covers:** Section 6, "Upcycling and model growth" paragraph

Upcycling initializes a larger model from a trained one, originally an MoE from a dense checkpoint (Komatsuzaki et al., 2023).

In depth, Du et al. (2024) find stacking copies of the trained layers to be the best of the growth operators they compare, and better when the model is repeated as a whole than when each layer is copied in place, the ordering found here between the model loop and the layer loop.

Depth up-scaling duplicates a block of a pretrained LLM and continues pretraining (Kim et al., 2024).

## Looping as regularization
**Covers:** Section 6, "Looping as regularization" paragraph

Soft weight sharing (Nowlan and Hinton, 1992) and tied embeddings (Inan et al., 2017; Press and Wolf, 2017) are classical structural regularizers.

Memorization grows with duplication and precedes overfitting (Carlini et al., 2023; Tirumala et al., 2022).

A penalty derived from looping pulls the weights of different blocks together (Saunshi et al., 2025).

## Conclusion tail present in chunk
**Covers:** Section 7 Conclusion as included in this chunk body

The authors state they scaled looped language models to 700B parameters and compared three loops under controlled conditions.

The loop that works best there repeats the whole block and shares only the experts between its two passes; HySparse2 with this loop is MiMiMo.

At this scale looping is parameter efficient: this loop adds less than 1% to the parameter count and, in fine-tuning, ends with lower validation and held-out losses than depth upcycling, which adds 38%, and matches it on three agentic benchmarks.

It is self-regularizing: in fine-tuning on repeated data the looped model fits the training data less closely than the unlooped model but generalizes better, and under heavier training of a smaller model, where depth without shared weights overfits, the loop overtakes depth upcycling.

And it is token-efficient: the looped model passes more agentic tasks while generating fewer tokens per rollout.
