> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# A longer run for the small
**In one sentence:** Training Theta-200M four times as long (320k steps, about 670B tokens, 1.08 × 10²¹ FLOPs) matches Theta-1B's compute (1.11 × 10²¹ FLOPs) and final loss (0.236) but not its downstream performance, while across Theta sizes, unlabeled latent embedding, reconstruction, and 10-step latent refinement all improve monotonically from 200M to 1B to 3B.

## Key points
- **The longer small run:** Theta-200M trained on a 4× longer schedule uses 320k steps, about 670B tokens, and 1.08 × 10²¹ FLOPs — about as much as Theta-1B (1.11 × 10²¹) — and reaches a final loss of 0.236, level with Theta-1B, but it has seen the collection about four times, so its training loss no longer stands in for a held-out loss.
- **Unlabeled embedding sorts models by function:** the mean of the per-weight-token latents is a single 128-dimensional vector per model; in Theta-3B's latent space the nearest other model (exact search with cosine distance on the pooled vectors, not on the 2D t-SNE map) shares the query's domain 94.3% of the time and its model family 90.9% of the time, against 89.5% and 86.0% for the mean of the raw weight tokens and chance of about 40% (domain) and below 1% (family, one of about 1,800) — with no labels used for either the embedding or the projection.
- **Reconstruction protocol:** a network is sliced into 𝑛 = 2,048-token windows, encoded, and decoded back with no text description (unconditionally); the latents are a 2× compression of the weights, and for BatchNorm networks the statistics are recomputed on a few unlabeled batches, without which small weight errors shift the activation statistics and accuracy collapses to chance even when the weights are reconstructed closely.
- **A larger Theta reconstructs better:** from encoder latents alone, decoded networks reach 37.9% → 47.7% → 55.0% average top-1 accuracy with Theta-200M, 1B, and 3B against 77.7% for the originals, rising with size on 5 of the 6 networks; the largest gain is on ImageNet ResNet-50 (16.2% → 35.8% → 60.4%, original 76.3%), while ImageNet ViT-S is not recovered from encoder latents by any size (0.1%, 0.3%, 0.8%).
- **All 50,000 training models:** with Theta-3B the median model is reconstructed with 𝑅² = 0.87 and 80% of models lie between 0.68 and 0.95 (vision 0.91, text and audio 0.86), against median 𝑅² of 0.80 with Theta-1B and 0.70 with Theta-200M; 682 models fall below zero, mostly time-series (TimesFM) and Florence-2 models.
- **Latent refinement (Equation 2):** with the decoder frozen, Adam optimizes the latents of a single network initialized at **z**₀ = enc(**w**) to minimize the squared weight error normalized per window, using only the original weights — no data from the original model's training — while remaining a 2× compression; 10 steps is the default.
- **Ten refinement steps recover much of the accuracy:** averaged over the six vision networks, 10 steps reach 44.6% → 55.1% → 65.3% top-1 for Theta-200M, 1B, and 3B (originals 77.7%) — e.g., ImageNet ResNet-50 with Theta-3B goes from 60.4% to 67.4% (original 76.3%) — and ImageNet ViT-S reaches 30.6% with Theta-3B after 10 steps versus 0.1% and 0.6% for Theta-200M and Theta-1B; on the unseen GPT-2-style LM1B model, 10 steps bring next-token loss from 6.5–7.7 to 5.8–6.3 toward the original 4.75 (a uniform guess scores 10.8).
- **Model size (𝑁) or pretraining tokens (𝐷)?** The 4× longer Theta-200M, with about Theta-1B's compute, is better than the standard 80k-step Theta-200M at every refinement step count (52.3% against 44.6% after 10 steps) but stays below Theta-1B (55.1% after 10 steps).

---
## A longer run for the small model

> "To separate the effect of model size (𝑁) from that of pretraining tokens (𝐷), we also train Theta-200M on a 4× longer schedule (320k steps, about 670B tokens)."

| Run | Steps | Tokens | Compute (FLOPs) | Final loss |
|---|---|---|---|---|
| Theta-200M, 4× longer | 320k | about 670B | 1.08 × 10²¹ | 0.236 |
| Theta-1B | (standard, 80k steps) | — | 1.11 × 10²¹ | level with 0.236 |

> "Its final loss (0.236) is level with that of Theta-1B, but it has seen the collection about four times, so its training loss no longer stands in for a held-out loss. We compare it with the released models on downstream tasks in Section 6.3."

The released models are compared at the end of pretraining (80k steps); all three are cVAEs used without a text description, i.e., unconditionally.

**Figure 8.** Pretraining Theta-200M, 1B, and 3B — reconstruction loss (running median) against steps (left) and against compute (right), on log scales; the final loss of each run is printed at its end. "Dashed red: Theta-200M trained four times as long (320k steps), with about the compute of Theta-1B." The steps axis spans 1k–320k (log scale) and the compute axis 10¹⁹–10²² FLOPs (log scale).

## 6 Experiments

> "Evaluation in weight space learning is still fragmented, with almost every paper using its own models, tasks, and metrics (Ettling et al., 2026)."

Theta is therefore evaluated on standard, publicly available networks such as ImageNet classifiers (Deng et al., 2009), and also on unseen networks from the zoo of Schürholt et al. (2022b) and the authors' own vision and language model zoos released for reproducibility. Detailed setups are in Section D.

## 6.1 Embedding models

Theta's encoder turns any network into latent embeddings, one per weight token. Their mean is a single 128-dimensional vector per model: "a compact fingerprint that can be compared, searched, and clustered, regardless of the architecture." The training collection is embedded and projected to 2D with t-SNE (van der Maaten and Hinton, 2008) (Figure 9), with no labels used for either the embedding or the projection; the visualization is inspired by the Model Atlas (Horwitz et al., 2025b).

### Without labels, the latent space sorts the collection by what the models do

Every model is used as a query and its nearest other model is checked for the same label. In Theta-3B's latent space the nearest neighbor shares the query's domain 94.3% of the time and its model family 90.9% of the time, against 89.5% and 86.0% for the mean of the model's raw weight tokens. Chance is about 40% for the domain and below 1% for the model family, one of about 1,800. The raw tokens already score high because fine-tunes of the same base model sit next to each other in any space; Theta's latent space adds a few points on top without being trained for that, while also compressing the model further.

**Table 3.** Nearest-neighbor agreement (%) over the training collection: how often the nearest other model has the same domain (six values) or model family (the Hugging Face config `model_type`, about 1,800 values) as the query. One vector per model: the mean of its raw 256-weight tokens, or the mean of its 128-dimensional Theta latents.

| Representation | Dimensions | Same domain | Same model family |
|---|---|---|---|
| Chance | - | ≈40 | <1 |
| Raw weight tokens (mean) | 256 | 89.5 | 86.0 |
| Theta-200M latents (mean) | 128 | 93.7 | 90.8 |
| Theta-1B latents (mean) | 128 | 94.0 | 90.7 |
| Theta-3B latents (mean) | 128 | **94.3** | **90.9** |

**Figure 9.** The training models in Theta's latent space. One dot per model: the mean of its Theta-1B latents, projected to 2D with t-SNE (cosine distance). The same map is colored by domain, by model family (the seven most common ones), and by the number of parameters (log scale); the legends give the number of models per group. The domain comes from each model's Hugging Face metadata (e.g., model's architecture class), slightly different from the four curation sub-collections of Section 4.

![Figure 9 — by domain: text 24,653, vision 19,308, audio 4,043, multimodal 245, tabular 13, untyped 1,738](images/source-p11-1.png)

![Figure 9 — by model family: other / none 32,116, whisper 1,903, vision enc.-dec. 1,594, qwen3 1,588, vit 3,947, llama 3,233, bert 2,843, qwen2 2,502](images/source-p11-2.png)

![Figure 9 — by parameters per model (log scale): 20M to 3.1B](images/source-p11-3.png)

## 6.2 Reconstruction

> "Can a model survive a round trip through Theta?"

A trained neural network is sliced into 𝑛 = 2,048-token windows, every window is encoded, decoded back with no text description, and the decoded network is evaluated as it is, on the test set of the original network. The latents are a 2× compression of the weights. For networks with BatchNorm (Ioffe and Szegedy, 2015) the BatchNorm statistics are recomputed on a few unlabeled images; without this step, "small weight errors shift the activation statistics and accuracy collapses to chance, even when the weights themselves are reconstructed closely."

### Networks

Six vision networks with three architectures (He et al., 2016; Dosovitskiy et al., 2021) are evaluated:

- Three "unseen" networks, not part of Theta's training collection: two from the zoos of Schürholt et al. (2022b) (ResNet-18 on CIFAR-10 and CIFAR-100) and one trained and collected by the authors (ViT-S on CIFAR-10).
- Three public ImageNet classifiers — a ResNet-18, a ResNet-50, and a ViT-S (torchvision and timm weights) — which may well be in the training collection.

Theta should reconstruct seen and unseen networks about equally well: it trains in the infinite-data regime and sees each model about once (Section 5), so it cannot memorize individual models. A small GPT-2-style language model (6 layers, width 128, 7.75M parameters) trained on LM1B (Chelba et al., 2014), following the language model setup of NiNo (Knyazev et al., 2025) but with Muon (Jordan et al., 2024), is also evaluated; it is released as the authors' language model zoo and is likewise not part of the training collection.

### A larger Theta reconstructs better

> "From the encoder latents alone, the decoded networks reach 37.9% → 47.7% → 55.0% top-1 accuracy on average with Theta-200M, 1B, and 3B, against 77.7% for the originals (Table 4). Accuracy rises with size on 5 of the 6 networks. The gain is largest on ImageNet ResNet-50: 16.2% → 35.8% → 60.4% top-1 (original 76.3%). ImageNet ViT-S is not recovered from the encoder latents by any size, but refinement, discussed next, changes that."

**Table 4.** Reconstruction and latent refinement. Top-1 accuracy (%) of the network decoded from the encoder latents ("enc.") and after 10 refinement steps on the latents ("+10"); last row: next-token loss, where lower is better (a uniform guess over the vocabulary scores 10.8). "Unseen" networks come from the zoos of Schürholt et al. (2022b) and the authors' own vision and language model zoos, and are not in Theta's training collection. Single runs. Best result per row and setting in bold.

| Network | Dataset | Original | 200M enc. | 200M +10 | 1B enc. | 1B +10 | 3B enc. | 3B +10 |
|---|---|---|---|---|---|---|---|---|
| ResNet-18 | CIFAR-10 (unseen) | 86.3 | 79.0 | 80.6 | 82.0 | 82.7 | **83.0** | **84.4** |
| ResNet-18 | CIFAR-100 (unseen) | 69.6 | 59.1 | 63.2 | 58.2 | **65.9** | **60.3** | 65.4 |
| ViT-S | CIFAR-10 (unseen) | 85.1 | 39.2 | 60.9 | 64.1 | 74.7 | **73.3** | **81.8** |
| ResNet-18 | ImageNet | 69.7 | 34.0 | 42.6 | 45.8 | 54.1 | **52.3** | **62.4** |
| ResNet-50 | ImageNet | 76.3 | 16.2 | 19.9 | 35.8 | 52.7 | **60.4** | **67.4** |
| ViT-S | ImageNet | 79.4 | 0.1 | 0.1 | 0.3 | 0.6 | **0.8** | **30.6** |
| Average over the six networks | | 77.7 | 37.9 | 44.6 | 47.7 | 55.1 | **55.0** | **65.3** |
| GPT-2 (6 layers × 128) | LM1B (unseen; ↓) | 4.75 | 7.69 | 6.28 | 7.55 | 6.21 | **6.49** | **5.75** |

### Reconstructing all 50,000 training models

> "We also encode and decode every model of the training collection and measure how close the decoded weights are to the originals (𝑅² per model)."

With Theta-3B, the median model is reconstructed with 𝑅² = 0.87, and 80% of the models lie between 0.68 and 0.95. Vision reconstructs best (0.91), followed by text and audio (0.86). The smaller models are somewhat worse (median 𝑅² of 0.80 with Theta-1B and 0.70 with Theta-200M), and text gains the most from size. With Theta-3B, 682 models fall below zero, mostly time-series models (TimesFM) and Florence-2 models. A functional analysis of other domains is left to future studies.

## 6.3 Latent refinement

> "The encoder's latents are a starting point, not the final result. Theta's decoder is differentiable, so we can optimize the latents of a single network until the decoded weights match the original weights more closely."

Given the tokens **w** of a network and its encoder latents **z**₀ = enc(**w**), Adam (Kingma and Ba, 2015) is run on the latents through the *frozen* decoder:

**z**★ = arg min_**z** ‖**w** − dec(**z**)‖², **z** initialized at **z**₀, (2)

with the squared weight error normalized per window. This *latent refinement* uses only the original weights: no data from the original model's training, and Theta's parameters stay frozen. The refined latents are still a 2× compression of the network. Ten optimization steps already give a large part of the gain, so 10 steps is the default; Figure 10 also shows how far 50 and 200 steps go. As before, ResNets get their BatchNorm statistics re-estimated on unlabeled images.

### Ten steps recover much of the accuracy, and a larger Theta model recovers more

With Theta-3B, ImageNet ResNet-50 goes from 60.4% to 67.4% top-1 after 10 steps (original 76.3%). Averaged over the six networks, 10 steps reach 44.6% → 55.1% → 65.3% top-1 for Theta-200M, 1B, and 3B (originals 77.7%). ImageNet ViT-S shows the biggest effect of size: it stays out of reach for Theta-200M (0.1%) and Theta-1B (0.6%), while Theta-3B brings it to 30.6% in 10 steps. A larger Theta also needs fewer steps (Figure 10).

### Theta generalizes to other domains, too

The same refinement works on the small GPT-2-style language model from the authors' language model zoo, which Theta has also never seen (last row of Table 4). Ten refinement steps bring its next-token loss from 6.5–7.7 with the encoder latents to 5.8–6.3, toward the original 4.75; a uniform guess over the vocabulary scores 10.8. Here too the larger Theta is better, most clearly Theta-3B.

### Model size (𝑁) or pretraining tokens (𝐷)?

> "The dashed red curves in Figure 10 are the Theta-200M trained four times as long (Section 5), which used about as much compute as Theta-1B. This longer run is better than the 80k-step Theta-200M at every step count (52.3% against 44.6% after 10 steps), but stays below Theta-1B …"

The chunk ends mid-sentence here; Figure 10 (average top-1 over the six vision networks, originals 77.7%; and the small GPT-2 on LM1B, lower is better) gives refinement-step results:

| Model | 0 steps | 10 steps | 50 steps | 200 steps |
|---|---|---|---|---|
| Theta-3B | 55.0 | 65.3 | 68.5 | 69.8 |
| Theta-1B | 47.7 | 55.1 | 59.9 | 62.8 |
| Theta-200M, 4× longer | 40.2 | 52.3 | 58.3 | 60.8 |
| Theta-200M | 37.9 | 44.6 | 51.2 | 56.x (truncated in chunk) |

**Covers:** Section 5 conclusion ("A longer run for the small model") and Figure 8; Section 6 Experiments (introduction), 6.1 Embedding models, 6.2 Reconstruction (including Table 4 and reconstruction of all 50,000 training models), and 6.3 Latent refinement up to its discussion of model size (𝑁) vs. pretraining tokens (𝐷) and Figure 10, where the chunk ends mid-sentence.
