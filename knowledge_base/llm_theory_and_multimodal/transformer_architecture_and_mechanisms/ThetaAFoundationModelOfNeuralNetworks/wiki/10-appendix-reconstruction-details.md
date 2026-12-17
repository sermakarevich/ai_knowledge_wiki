> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix: Reconstruction Details — The Network Is Sliced

**In one sentence:** Networks are sliced into 2,048-token windows in `state_dict` order for text-free reconstruction, latent refinement through the frozen decoder improves the decoded weights without training data, and the appendix's latent-optimization protocol shows that holding tokens on the shell for the first 1,500 steps is the best or tied-best shell variant on both CIFAR-10 and FashionMNIST.

## Key points
- Reconstruction slices the network into **2,048-token windows in `state_dict` order**; every window is encoded and decoded with **no text description**, and the decoded network is evaluated **as it is** on the original network's test set.
- Networks with BatchNorm have their statistics **recomputed on a few unlabeled batches** before evaluation of the decoded network.
- Refinement runs **Adam on the latents through the frozen decoder** at a **constant learning rate of 0.05**, matching the original weights only (Equation (2)) with **no training data**; the default is **10 steps**.
- The GPT-2 checkpoint was trained on LM1B with Muon (learning rate **0.01** for weight matrices, **0.0002** for other parameters), a constant schedule, and batch size **32**, reaching LM1B test loss **4.75** versus **10.8** for a uniform guess over the vocabulary.
- In Table 9, average accuracy rises with refinement for every model — e.g., Theta-3B goes from **55.0** at 0 steps to **69.8** at 200 steps, against an original-network average of **77.7** — while ViT-S on ImageNet stays near zero for Theta-200M/200M-4×/1B but reaches **46.8** for Theta-3B at 200 steps.
- For latent optimization, the CNN reaches its 66% target in a median of **5,804** steps with tuned Adam (rate 0.006) versus **7,934** at the published rate 0.003, and the shell constraint used in the main text (shell for the first 1,500 steps, then decoder-side rescaling) reaches it in **2,822** steps, a **2.81×** speedup over published-rate Adam.
- The shell matters because plain latent optimization drifts off the shell — token norm **11.1 → 21.0** after 5,000 steps and **24.9** after 10,000 on the CNN — whereas re-encoding the resulting weights returns tokens to norm **12.3**, so "the growth of the norm is a drift of the latents, not of the weights."
- In the noise sweep (D.4), Theta-3B with and without the KL term (both 80k steps) differ only by the KL term; noise uses each model's own latent RMS (**0.95** with KL, **1.68** without), one sample per level over **21 levels** from *a* = 0.4 to *a* = 0.

---
## Reconstruction protocol

- **Reconstruction:** the network is sliced into **2,048-token windows (in `state_dict` order)**, every window is encoded and decoded with **no text description**, and the decoded network is evaluated **as it is** on the test set of the original network.
- **BatchNorm:** networks with BatchNorm get their statistics recomputed on **a few unlabeled batches**.

## Refinement

- **Refinement:** Adam on the latents through the frozen decoder (**learning rate 0.05, constant**), matching the original weights only (Equation (2)); **no training data**. The default is **10 steps**.

## GPT-2 checkpoint and evaluation

- **GPT-2 checkpoint:** trained by the authors on **LM1B** in NiNo's language-model setup (Knyazev et al., 2025), but with **Muon** (learning rate **0.01** for the weight matrices and **0.0002** for the other parameters), a **constant schedule**, and **batch size 32**. It reaches a loss of **4.75** on the LM1B test file; a uniform guess over the vocabulary scores **10.8**.
- **Evaluation:** single runs; ImageNet accuracy is measured on a validation set.

## Table 9. Refinement steps

Top-1 accuracy (%) after 0 (encoder latents), 10, 50, and 200 refinement steps; the GPT-2 row is next-token loss (lower is better). "200M-4×" is Theta-200M trained for 320k steps.

| Network | Model | Orig. | 0 | 10 | 50 | 200 |
|---|---|---:|---:|---:|---:|---:|
| ResNet-18, CIFAR-10 (unseen) | Theta-200M | 86.3 | 79.0 | 80.6 | 82.2 | 82.7 |
| ResNet-18, CIFAR-10 (unseen) | Theta-200M-4× | 86.3 | 75.3 | 82.0 | 82.7 | 83.4 |
| ResNet-18, CIFAR-10 (unseen) | Theta-1B | 86.3 | 82.0 | 82.7 | 83.0 | 84.3 |
| ResNet-18, CIFAR-10 (unseen) | Theta-3B | 86.3 | 83.0 | 84.4 | 84.4 | 84.7 |
| ResNet-18, CIFAR-100 (unseen) | Theta-200M | 69.6 | 59.1 | 63.2 | 65.4 | 66.3 |
| ResNet-18, CIFAR-100 (unseen) | Theta-200M-4× | 69.6 | 58.1 | 65.0 | 66.6 | 67.0 |
| ResNet-18, CIFAR-100 (unseen) | Theta-1B | 69.6 | 58.2 | 65.9 | 67.0 | 67.7 |
| ResNet-18, CIFAR-100 (unseen) | Theta-3B | 69.6 | 60.3 | 65.4 | 67.2 | 67.9 |
| ViT-S, CIFAR-10 (unseen) | Theta-200M | 85.1 | 39.2 | 60.9 | 63.0 | 75.3 |
| ViT-S, CIFAR-10 (unseen) | Theta-200M-4× | 85.1 | 62.5 | 72.6 | 77.3 | 80.7 |
| ViT-S, CIFAR-10 (unseen) | Theta-1B | 85.1 | 64.1 | 74.7 | 81.0 | 82.7 |
| ViT-S, CIFAR-10 (unseen) | Theta-3B | 85.1 | 73.3 | 81.8 | 83.2 | 84.0 |
| ResNet-18, ImageNet | Theta-200M | 69.7 | 34.0 | 42.6 | 54.5 | 58.3 |
| ResNet-18, ImageNet | Theta-200M-4× | 69.7 | 29.4 | 51.2 | 59.4 | 61.6 |
| ResNet-18, ImageNet | Theta-1B | 69.7 | 45.8 | 54.1 | 59.4 | 62.1 |
| ResNet-18, ImageNet | Theta-3B | 69.7 | 52.3 | 62.4 | 64.5 | 63.2 |
| ResNet-50, ImageNet | Theta-200M | 76.3 | 16.2 | 19.9 | 41.9 | 53.4 |
| ResNet-50, ImageNet | Theta-200M-4× | 76.3 | 15.8 | 42.6 | 62.3 | 68.5 |
| ResNet-50, ImageNet | Theta-1B | 76.3 | 35.8 | 52.7 | 66.6 | 68.8 |
| ResNet-50, ImageNet | Theta-3B | 76.3 | 60.4 | 67.4 | 71.3 | 72.3 |
| ViT-S, ImageNet | Theta-200M | 79.4 | 0.1 | 0.1 | 0.1 | 0.2 |
| ViT-S, ImageNet | Theta-200M-4× | 79.4 | 0.3 | 0.5 | 1.4 | 3.8 |
| ViT-S, ImageNet | Theta-1B | 79.4 | 0.3 | 0.6 | 2.4 | 11.1 |
| ViT-S, ImageNet | Theta-3B | 79.4 | 0.8 | 30.6 | 40.4 | 46.8 |
| Average | Theta-200M | 77.7 | 37.9 | 44.6 | 51.2 | 56.0 |
| Average | Theta-200M-4× | 77.7 | 40.2 | 52.3 | 58.3 | 60.8 |
| Average | Theta-1B | 77.7 | 47.7 | 55.1 | 59.9 | 62.8 |
| Average | Theta-3B | 77.7 | 55.0 | 65.3 | 68.5 | 69.8 |
| GPT-2, LM1B (unseen; loss ↓) | Theta-200M | 4.75 | 7.69 | 6.28 | 5.94 | 5.68 |
| GPT-2, LM1B (unseen; loss ↓) | Theta-200M-4× | 4.75 | 8.52 | 6.58 | 6.11 | 5.73 |
| GPT-2, LM1B (unseen; loss ↓) | Theta-1B | 4.75 | 7.55 | 6.21 | 5.65 | 5.60 |
| GPT-2, LM1B (unseen; loss ↓) | Theta-3B | 4.75 | 6.49 | 5.75 | 5.25 | 5.19 |

Two patterns stand out in the numbers: longer pretraining of Theta-200M (the 4× row) sometimes *lowers* 0-step accuracy (ResNet-18 ImageNet 34.0 → 29.4; ResNet-50 ImageNet 16.2 → 15.8) while raising refined accuracy; and ViT-S on ImageNet is essentially unreconstructed at 0 steps by every model (0.1–0.8) yet Theta-3B jumps to 30.6 already at 10 refinement steps.

## D.3 Latent optimization

### Tasks

| Task | Architecture | Weights | Target |
|---|---|---:|---|
| CIFAR-10 CNN (NiNo's C10-16 task, Knyazev et al., 2025) | three 3 × 3 convolutional layers (16, 32, 32 channels, ReLU, no normalization), global average pooling, linear classifier | 14,666 | 66% test accuracy within 10,000 steps |
| Tiny ViT on CIFAR-10 | patch size 4, width 64, 3 blocks, 4 heads | 108,554 | 64.8% test accuracy, the final level of Adam at constant rate 0.001 after 4,000 steps |
| Higgs MLP (Baldi et al., 2014) | 28 input features, two hidden layers of width 64, 2 outputs | 6,146 | 71.6% test accuracy, the final level of Adam at constant rate 0.003 after 3,000 steps |

### Protocol

- Batch size **128**; test accuracy is evaluated during training, and the metric is the **first step** at which it reaches the target, as a **median over 10 fresh random initializations (seeds 2000–2009)**.
- All settings (learning rates, schedules, and the shell schedule) were chosen on **separate seeds**. Figure 11 shows seed 2005, the seed closest to both medians, as the best test accuracy so far.

### Adam on the weights

- **CNN:** the published rate **0.003** (**7,934 steps**) and the tuned rate **0.006** (**5,804**), both constant, as in NiNo's protocol.
- **Tiny ViT:** **0.005** with a cosine decay and **800 warm-up steps** (**3,060** steps).
- **Higgs MLP:** **0.006** with a cosine decay (**1,730** steps).
- Control for the CNN: Adam with a cosine decay on the tuning seeds at rate 0.006 needs the full **10,000-step** budget to pass 66% (median at step **6,860**) and ends at **62.7%** with a 5,000-step budget, so a decay does not help Adam on this task, where the network is still far from converged.

### Latent optimization

- Each Theta is frozen and decodes the weights as in Equation (3); the network's tokens form **one unpadded window** (**126 latent tokens of 128 numbers** for the CNN, i.e., **16,128 trained numbers for 14,666 weights**), and the same mini-batches and loss are used as for Adam.
- The learning rate and schedule of each Theta are tuned per task on separate seeds (e.g., a **constant rate of 0.03 for Theta-200M on the CNN**).
- The **random decoder** baseline uses one setting per task: CNN constant rate **0.006**; ViT **0.003** with a cosine decay and **400 warm-up steps**; Higgs a cosine decay.

### NiNo baseline

- The published NiNo checkpoint is run with its own code and protocol: Adam is the base optimizer, weights are recorded every **200 steps**, and after five records the NiNo model replaces one Adam step by a jump several intervals ahead, with the horizon decaying from *K* = 40 to 1 over training (published defaults: period 1,000, *K* = 40).
- On the CNN, NiNo needs **3,542 steps** on top of Adam at the tuned rate 0.006 and **3,854** at the published rate 0.003; a repeat of the first run gave **3,752 steps**, indicating the run-to-run variation of this task under non-deterministic GPU kernels.
- On the Higgs MLP and the tiny ViT, Table 5 reports the published defaults on top of the tuned Adam; choosing *K* and the period by validation per task gives **1,450** and **3,140 steps** respectively.
- For the tiny ViT, NiNo relies on a graph builder for vision transformers that its code marks as experimental, and the 4 × 4 patch embedding has to be declared as an equivalent 1 × 1 convolution because the published model reads at most a 3 × 3 kernel per edge; these results are therefore outside the scope NiNo was published for.

### Shell constraint: ablation

Table 10 compares variants of the constraint on the CNN and on NiNo's FashionMNIST variant of the task (**FM-16**: the same CNN with **14,378 weights**, published Adam rate **0.006**, target **89.5%**), with Theta-200M and a learning rate of **0.03**. Keeping every token on the shell for the whole run, the most direct reading of Asefaw et al. (2026), helps on CIFAR-10 but is slower than Adam on FashionMNIST. As the text puts it:

> "Holding the tokens on the shell only for the first 1,500 steps, and afterwards rescaling only the decoder's input, is the best or tied-best variant on both tasks, which is why we use it as the shell constraint in the main text."

A padded 512-token window improves the results further (**2,410 steps** on the CNN, **3.3×** fewer than Adam); the main text reports the unpadded setting for all models.

**Table 10.** Variants of the shell constraint with Theta-200M: steps to the target (median of 10 seeds) and speedup over Adam at the published rate (**7,934 steps** on CIFAR-10; **8,628** on FashionMNIST, where 8 of 10 Adam runs reach the target). The row marked † is the shell constraint of the main text.

| Window | Latent norm | CIFAR-10 CNN | FashionMNIST CNN |
|---|---|---:|---:|
| Unpadded (126 tokens) | free (plain) | 3,534 (2.25×) | 6,948 (1.24×) |
| Unpadded (126 tokens) | shell for the whole run | 3,276 (2.42×) | — |
| Unpadded (126 tokens) | shell for the first 1,500 steps, then free | 2,924 (2.71×) | 6,382 (1.35×) |
| Unpadded (126 tokens) | shell for the first 1,500 steps, then decoder-side rescaling † | 2,822 (2.81×) | — |
| Padded (512 tokens) | free (plain) | 3,132 (2.53×) | 5,666 (1.52×) |
| Padded (512 tokens) | shell for the whole run | 2,809 (2.82×) | 8,846 (0.98×) |
| Padded (512 tokens) | decoder-side rescaling only | 2,964 (2.68×) | 5,175 (1.67×) |
| Padded (512 tokens) | shell for the first 1,500 steps, then free | **2,410 (3.29×)** | 5,160 (1.67×) |
| Padded (512 tokens) | shell for the first 1,500 steps, then decoder-side rescaling | **2,410 (3.29×)** | **4,903 (1.76×)** |

The two "—" cells above mark FashionMNIST values that are not legible in the chunk text; the prose states only that the whole-run shell variant is slower than Adam on FashionMNIST (consistent with the padded row's 0.98×).

### Why the shell matters

Networks trained by Adam in weight space stay on the shell when they are encoded (**token norm 11.1–11.5** over 10,000 steps of the CNN with Theta-200M), whereas the latents trained by plain latent optimization leave it (**norm 11.1 → 21.0 after 5,000 steps and 24.9 after 10,000**). Re-encoding the weights that plain latent optimization produces gives tokens back on the shell (**norm 12.3 after 10,000 steps**), so the growth of the norm is a drift of the latents, not of the weights. Figure 15 shows the results of Table 5 as bars.

## D.4 Noise sweep

- **Models:** Theta-3B **with and without the KL term**, both at **80k steps**; the KL term is the only difference.
- **Noise:** Equation (4) with *σ* the root mean square of each model's own latents (**0.95 with the KL term, 1.68 without**); **one noise sample per level, 21 levels** from *a* = 0.4 to *a* = 0.
- **Decoded part:** the first window of an ImageNet ResNet-18, its **first 41 tensors** (`conv1` to `layer2.1.conv1`); the rest of the network is kept as it is.
- **Evaluation:** ImageNet top-1 accuracy on a validation set; the original network reaches **69.7%**.

No noise-sweep results are given in this chunk beyond the protocol above. The chunk ends with a garbled figure/table fragment whose panel labels — (a) CIFAR-10 CNN, (b) Tiny ViT, CIFAR-10, (c) Higgs MLP — are legible but whose cell values are not reliably recoverable, so no numbers are taken from it.

**Covers:** Reconstruction slicing/refinement protocol and GPT-2 checkpoint (p. 27), Table 9 refinement results (p. 27), Appendix D.3 Latent optimization including the shell-constraint ablation/Table 10 and "Why the shell matters" (pp. 27–29), and Appendix D.4 Noise sweep protocol (p. 29).
