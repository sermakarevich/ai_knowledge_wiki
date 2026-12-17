# - **Reconstruction:** the network is sliced

- **Reconstruction:** the network is sliced into 2,048-token windows (in `state_dict` order), every window is
encoded and decoded with no text description, and the decoded network is evaluated as it is on the test
set of the original network. Networks with BatchNorm get their statistics recomputed on a few unlabeled
batches.

 - **Refinement:** Adam on the latents through the frozen decoder (learning rate 0.05, constant), matching the
original weights only (Equation (2)); no training data. The default is 10 steps.

 - **GPT-2 checkpoint:** trained by us on LM1B in NiNo’s language-model setup (Knyazev et al., 2025), but
with Muon (learning rate 0.01 for the weight matrices and 0.0002 for the other parameters), a constant

27

schedule, and batch size 32. It reaches a loss of 4.75 on the LM1B test file; a uniform guess over the
vocabulary scores 10.8.

 - **Evaluation:** single runs; ImageNet accuracy is measured on a validation set.

Table 9 lists the results for 0, 10, 50, and 200 refinement steps, including the Theta-200M pretrained for 320k
steps.

**Table 9.** **Refinement steps.** Top-1 accuracy (%) after 0 (encoder latents), 10, 50, and 200 refinement steps; last row:
next-token loss (lower is better). “200M-4×” is Theta-200M trained for 320k steps.

Theta-200M Theta-200M-4× Theta-1B Theta-3B

Network Orig. 0 10 50 200 0 10 50 200 0 10 50 200 0 10 50 200

ResNet-18, CIFAR-10 (unseen) 86.3 79.0 80.6 82.2 82.7 75.3 82.0 82.7 83.4 82.0 82.7 83.0 84.3 83.0 84.4 84.4 84.7
ResNet-18, CIFAR-100 (unseen) 69.6 59.1 63.2 65.4 66.3 58.1 65.0 66.6 67.0 58.2 65.9 67.0 67.7 60.3 65.4 67.2 67.9
ViT-S, CIFAR-10 (unseen) 85.1 39.2 60.9 63.0 75.3 62.5 72.6 77.3 80.7 64.1 74.7 81.0 82.7 73.3 81.8 83.2 84.0
ResNet-18, ImageNet 69.7 34.0 42.6 54.5 58.3 29.4 51.2 59.4 61.6 45.8 54.1 59.4 62.1 52.3 62.4 64.5 63.2
ResNet-50, ImageNet 76.3 16.2 19.9 41.9 53.4 15.8 42.6 62.3 68.5 35.8 52.7 66.6 68.8 60.4 67.4 71.3 72.3
ViT-S, ImageNet 79.4 0.1 0.1 0.1 0.2 0.3 0.5 1.4 3.8 0.3 0.6 2.4 11.1 0.8 30.6 40.4 46.8

Average 77.7 37.9 44.6 51.2 56.0 40.2 52.3 58.3 60.8 47.7 55.1 59.9 62.8 55.0 65.3 68.5 69.8

GPT-2, LM1B (unseen; loss ↓) 4.75 7.69 6.28 5.94 5.68 8.52 6.58 6.11 5.73 7.55 6.21 5.65 5.60 6.49 5.75 5.25 5.19

**D.3** **Latent optimization**

**Tasks.**

 - **CIFAR-10 CNN** (the C10-16 task of NiNo (Knyazev et al., 2025)): three 3 × 3 convolutional layers (16,
32, 32 channels, ReLU, no normalization), global average pooling, and a linear classifier; 14,666 weights.
Target: 66% test accuracy within 10,000 steps.

 - **Tiny ViT on CIFAR-10:** patch size 4, width 64, 3 blocks, 4 heads; 108,554 weights. Target: 64.8% test
accuracy, the final level of Adam at a constant rate of 0.001 after 4,000 steps.

 - **Higgs MLP:** an MLP on the Higgs tabular task (Baldi et al., 2014) with 28 input features, two hidden
layers of width 64, and 2 outputs; 6,146 weights. Target: 71.6% test accuracy, the final level of Adam at a
constant rate of 0.003 after 3,000 steps.

**Protocol.** Batch size 128; the test accuracy is evaluated during training, and the metric is the first step at
which it reaches the target, as a median over 10 fresh random initializations (seeds 2000–2009). All settings
(learning rates, schedules, and the shell schedule) were chosen on separate seeds. Figure 11 shows seed 2005,
the seed closest to both medians, as the best test accuracy so far.

**Adam on the weights.** CNN: the published rate 0.003 (7,934 steps) and the tuned rate 0.006 (5,804), both
constant, as in NiNo’s protocol. Tiny ViT: 0.005 with a cosine decay and 800 warm-up steps (3,060). Higgs
MLP: 0.006 with a cosine decay (1,730). As a control for the CNN, we also ran Adam with a cosine decay on
the tuning seeds: at rate 0.006 it needs the full 10,000-step budget to pass 66% (median at step 6,860) and ends
at 62.7% with a 5,000-step budget, so a decay does not help Adam on this task, where the network is still far
from converged.

**Latent optimization.** Each Theta is frozen and decodes the weights as in Equation (3); the network’s tokens
form one unpadded window (126 latent tokens of 128 numbers for the CNN, i.e., 16,128 trained numbers for
14,666 weights), and the same mini-batches and loss are used as for Adam. The learning rate and the schedule
of each Theta are tuned per task on separate seeds (e.g., a constant rate of 0.03 for Theta-200M on the CNN).
The _random decoder_ baseline uses one setting per task (CNN: constant rate 0.006; ViT: 0.003 with a cosine
decay and 400 warm-up steps; Higgs: a cosine decay).

**NiNo.** We run the published NiNo checkpoint with its own code and protocol: Adam is the base optimizer,
the weights are recorded every 200 steps, and after five records the NiNo model replaces one Adam step by a
jump several intervals ahead, with the horizon decaying from _𝐾_ = 40 to 1 over training (published defaults:

28

period 1,000, _𝐾_ = 40). On the CNN, NiNo needs 3,542 steps on top of Adam at the tuned rate 0.006 and 3,854
at the published rate 0.003; a repeat of the first run gave 3,752 steps, which indicates the run-to-run variation
of this task under non-deterministic GPU kernels. On the Higgs MLP and the tiny ViT, Table 5 reports the
published defaults on top of the tuned Adam; choosing _𝐾_ and the period by validation per task gives 1,450 and
3,140 steps. For the tiny ViT, NiNo relies on a graph builder for vision transformers that its code marks as
experimental, and the 4 × 4 patch embedding has to be declared as an equivalent 1 × 1 convolution because the
published model reads at most a 3 × 3 kernel per edge; these results are therefore outside the scope NiNo was
published for.

**Shell** **constraint:** **ablation.** Table 10 compares variants of the constraint on the CNN and on NiNo’s
FashionMNIST variant of the task (FM-16: the same CNN with 14,378 weights, published Adam rate 0.006,
target 89.5%), with Theta-200M and a learning rate of 0.03. Keeping every token on the shell for the whole run,
the most direct reading of Asefaw et al. (2026), helps on CIFAR-10 but is slower than Adam on FashionMNIST.
Holding the tokens on the shell only for the first 1,500 steps, and afterwards rescaling only the decoder’s input,
is the best or tied-best variant on both tasks, which is why we use it as the shell constraint in the main text. A
padded 512-token window improves the results further (2,410 steps on the CNN, 3.3× fewer than Adam); the
main text reports the unpadded setting for all models.

**Table 10.** **Variants of the shell constraint** with Theta-200M: steps to the target (median of 10 seeds) and speedup over
Adam at the published rate (7,934 steps on CIFAR-10; 8,628 on FashionMNIST, where 8 of 10 Adam runs reach the target).
The row marked with [†] is the shell constraint of the main text.

Window Latent norm CIFAR-10 CNN FashionMNIST CNN

Unpadded (126 tokens) free (plain) 3,534 (2.25×) 6,948 (1.24×)
shell for the whole run 3,276 (2.42×)              shell for the first 1,500 steps, then free 2,924 (2.71×) 6,382 (1.35×)
shell for the first 1,500 steps, then decoder-side rescaling [†] 2,822 (2.81×)               

Padded (512 tokens) free (plain) 3,132 (2.53×) 5,666 (1.52×)
shell for the whole run 2,809 (2.82×) 8,846 (0.98×)
decoder-side rescaling only 2,964 (2.68×) 5,175 (1.67×)
shell for the first 1,500 steps, then free **2,410** ( **3.29** ×) 5,160 (1.67×)
shell for the first 1,500 steps, then decoder-side rescaling **2,410** ( **3.29** ×) **4,903** ( **1.76** ×)

**Why the shell matters.** Networks trained by Adam in weight space stay on the shell when they are encoded
(token norm 11.1–11.5 over 10,000 steps of the CNN with Theta-200M), whereas the latents trained by plain
latent optimization leave it (norm 11.1 → 21.0 after 5,000 steps and 24.9 after 10,000). Re-encoding the
weights that plain latent optimization produces gives tokens back on the shell (norm 12.3 after 10,000 steps),
so the growth of the norm is a drift of the latents, not of the weights.

Figure 15 shows the results of Table 5 as bars.

**D.4** **Noise sweep**

 - **Models:** Theta-3B with and without the KL term, both at 80k steps; the KL term is the only difference.

 - **Noise:** Equation (4) with _𝜎_ the root mean square of each model’s own latents (0.95 with the KL term, 1.68
without); one noise sample per level, 21 levels from _𝑎_ = 0 _._ 4 to _𝑎_ = 0.

 - **Decoded part:** the first window of an ImageNet ResNet-18, its first 41 tensors ( `conv1` to `layer2.1.conv1` );
the rest of the network is kept as it is.

 - **Evaluation:** ImageNet top-1 accuracy on a validation set; the original network reaches 69.7%.

29

**(b) Tiny ViT, CIFAR-10**

**(c) Higgs MLP**

**(a) CIFAR-10 CNN**

|3|5,804<br>,542 (2.24×<br>5,656<br>,534 (2.25×<br>5,037 (1<br>3,766 (2.11<br>22 (2.81×)<br>4,614 (1.<br>,534 (2.25×|
|---|---|
|||
|3<br>**2,8**|3<br>**2,8**|
|||
|3|3|
|||

|–|Col2|Col3|
|---|---|---|
||||
||<br>**2,5**<br>2,|<br>**2,5**<br>2,|
||||
||||
||||
||2|2|
||||
