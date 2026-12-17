---
type: index
title: "Theta: A Foundation Model of Neural Networks"
description: "Index for Theta, a family of transformer autoencoders pretrained on the weights of 50,000 neural networks to embed, reconstruct, refine, and help train other networks through a shared latent space."
generated:
  by: claude/muse-ember-1.1
  at: 2026-12-17T09:57:15Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2612.25075
  - id: local-copy
    resource: source/source.md
tags:
  - neural-networks
  - foundation-models
  - weight-space-learning
  - transformers
---

# Theta: A Foundation Model of Neural Networks

Theta is a family of transformer autoencoders — Theta-200M, Theta-1B, and Theta-3B — pretrained without labels to reconstruct the weights of other neural networks. Trained on about 170B weight tokens from 50,000 curated Hugging Face models, it compresses networks twofold into a smooth latent space that already supports searching for similar models, rebuilding and refining networks, and training new networks through its frozen decoder. Larger Theta models work best overall, but reconstruction is still lossy and functional tests so far cover only relatively small networks.

## How to work through this

summary ~2 min → beginner ~5 min → intermediate ~10 min → expert ~10 min → wiki pages

Start with the summary for the whole story, use the beginner page for plain-word foundations, then the intermediate and expert pages for mechanisms, evidence, and caveats, and finally the wiki pages for section-by-section detail.

## Read This Folder

- [Summary](summary.md)
- [Beginner](beginner.md)
- [Intermediate](intermediate.md)
- [Expert](expert.md)

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-theta-overview.md) | Overview of the Theta family: 200M/1B/3B transformer autoencoders, 170B weight tokens from 50,000 open-weight models, 2× compression, and emergent embedding, reconstruction/refinement, and latent optimization. |
| [02](wiki/02-related-work-latent-space-and-learned-optimization.md) | Related work on latent-space methods and learned optimization, and how Theta's 256-weight tokenization, Gaussian latent, positional/LAPE and text conditioning distinguish it. |
| [03](wiki/03-dataset-hub-growth-and-curation.md) | Hugging Face hub growth and dataset curation from 3,230,084 repositories down to 50,000 top-scored, screened models totaling about 170B weight tokens. |
| [04](wiki/04-scaling-and-pretraining.md) | Scaling and pretraining: training Theta-200M four times as long matches Theta-1B compute and loss but not downstream performance, while embedding, reconstruction, and refinement improve monotonically with size. |
| [05](wiki/05-reconstruction-and-latent-refinement.md) | Reconstruction, latent refinement, and latent optimization, including the shell constraint, KL-smoothed latent space, and why the learned decoder — not reparametrization alone — carries the speedup. |
| [06](wiki/06-theta-3b-results-and-discussion.md) | Theta-3B results, limitations, and conclusion: best on most tasks but still lossy, evaluated functionally only on small networks, and latent steps cost 5–35× Adam steps in wall-clock time. |
| [07](wiki/07-references.md) | References (partial): Deng et al. through a mid-entry break in Korthikanti et al., with titles, venues, years, URLs, and citing pages. |
| [08](wiki/08-references-continued.md) | References continued: bibliography fragment from the tail of Catanzaro et al. through Koutník to a truncated Team Wan entry. |
| [09](wiki/09-references-continued.md) | References closing Zhao et al. through Zhou et al., plus Appendices A–D on the FLOP cost of reading/writing weights as text versus Theta, dataset, compute, and experimental details. |
| [10](wiki/10-appendix-reconstruction-details.md) | Appendix reconstruction details: slicing networks into 2,048-token windows in `state_dict` order, text-free reconstruction and refinement, and the 1,500-step shell protocol on CIFAR-10 and FashionMNIST. |
| [11](wiki/11-appendix-latent-optimization-baselines.md) | Appendix latent-optimization baselines (Figure 15): steps to target accuracy for Adam, NiNo, a random decoder, and Theta with/without the shell constraint across three tasks. |

## Original Source

- Original paper: [https://arxiv.org/pdf/2612.25075](https://arxiv.org/pdf/2612.25075)
- Local copy: [source/source.md](source/source.md)
