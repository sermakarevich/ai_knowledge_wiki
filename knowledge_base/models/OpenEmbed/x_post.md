> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]] | [[expert|Expert]]

# OpenEmbed: A Family of Frontier Multimodal Embedding Models with Open Data, Code, and Weights — X post

## Post

Interesting read on multimodal search from UC Santa Cruz: OpenEmbed, open models matching closed ones on photos and pages.
One encoder for 8 search types.
2B ties WeMM 79.1 vs 79.7; prior open best 14 pts behind.
Weight-only open reads partial now. Fair?

https://arxiv.org/abs/2612.02432

## Long version

Interesting read on multimodal search from UC Santa Cruz: OpenEmbed, open models matching closed ones on photos and pages.
One encoder handles all 8 search types.
Recipe is coverage first (109 sets), then small vision adapters, then teaching from bigger models.
2B ties WeMM 79.1 vs 79.7 on images; prior open best was 14 pts behind.
Grounding is the standout: 98.9 on RefCOCO, 99.2 on Visual7W.
Strict zero-shot and word-order tests still trail, and teaching copies teacher mistakes.
Data, code, weights, even teacher scores all out. Weight-only open reads partial now. Should releases include training data by default?

https://arxiv.org/abs/2612.02432

## Reply

Liu et al., UC Santa Cruz / UNC Chapel Hill / Berkeley, 2026.

## Media

Figure showing one OpenEmbed-2B encoder's top-1 matches across all eight query-target combinations (or Figure 2 unification diagram).

## Why this angle

The source's core idea is that a fully open 0.8B-9B model family can match closed industry models at multimodal search, carried by the post's line "open models matching closed ones on photos and pages".
The tie-vs-WeMM evidence was chosen because it is a same-size controlled comparison (79.1 vs 79.7, prior open best 14 pts back), while the API-beating numbers were skipped as fragile (reported, not measured under one protocol).
The take (weight-only open reads partial) comes straight from the expert verdict that this release sets a new completeness bar of records plus teacher embeddings plus configs.
