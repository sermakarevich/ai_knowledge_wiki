# Zhao, Jianxiao Yang, et al. Wan:

Zhao, Jianxiao Yang, et al. Wan: Open and advanced large-scale video generative models. _arXiv preprint_
_arXiv:2503.20314_, 2025. [URL https://arxiv.org/abs/2503.20314.](https://arxiv.org/abs/2503.20314) 2

Dmitry Ulyanov, Andrea Vedaldi, and Victor Lempitsky. Deep image prior. In _IEEE/CVF Conference on_

_Computer Vision and Pattern Recognition (CVPR)_, 2018. [URL https://arxiv.org/abs/1711.10925.](https://arxiv.org/abs/1711.10925) 3

Thomas Unterthiner, Daniel Keysers, Sylvain Gelly, Olivier Bousquet, and Ilya Tolstikhin. Predicting neural

network accuracy from weights. _arXiv preprint arXiv:2002.11448_, 2020. [URL https://arxiv.org/abs/2002.](https://arxiv.org/abs/2002.11448)
[11448.](https://arxiv.org/abs/2002.11448) 3

Laurens van der Maaten and Geoffrey Hinton. Visualizing data using t-SNE. _Journal of Machine Learning_

_Research_, 9:2579–2605, 2008. [URL https://www.jmlr.org/papers/v9/vandermaaten08a.html.](https://www.jmlr.org/papers/v9/vandermaaten08a.html) 10

Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Łukasz Kaiser,

and Illia Polosukhin. Attention is all you need. In _Advances in Neural Information Processing Systems_
_(NeurIPS)_, 2017. [URL https://arxiv.org/abs/1706.03762.](https://arxiv.org/abs/1706.03762) 3, 5

Kai Wang, Dongwen Tang, Boya Zeng, Yida Yin, Zhaopan Xu, Yukun Zhou, Zelin Zang, Trevor Darrell,

Zhuang Liu, and Yang You. Neural network diffusion. _arXiv_ _preprint_ _arXiv:2402.13144_, 2024. URL
[https://arxiv.org/abs/2402.13144.](https://arxiv.org/abs/2402.13144) 3

Kai Wang, Dongwen Tang, Wangbo Zhao, Konstantin Schürholt, Zhangyang Wang, and Yang You. Scaling

up parameter generation: A recurrent diffusion approach. In _Advances in Neural Information Processing_
_Systems (NeurIPS)_, 2025. [URL https://arxiv.org/abs/2501.11587.](https://arxiv.org/abs/2501.11587) 3

Zhangyang Wang, Peihao Wang, and Kai Wang. Position: Weight space should be a first-class generative AI

modality. In _International Conference on Machine Learning (ICML)_, 2026. [URL https://arxiv.org/abs/2605.](https://arxiv.org/abs/2605.18632)
[18632.](https://arxiv.org/abs/2605.18632) 2, 3

Yonathan Wolanowsky, Guy Bar-Shalom, Fabrizio Frasca, and Haggai Maron. Graph metanetworks for

transformer based language models. _arXiv preprint arXiv:2610.18471_, 2026. [URL https://arxiv.org/abs/](https://arxiv.org/abs/2610.18471)
[2610.18471.](https://arxiv.org/abs/2610.18471) 3

23

An Yang, Anfeng Li, Baosong Yang, et al. Qwen3 technical report. _arXiv preprint arXiv:2505.09388_, 2025.

[URL https://arxiv.org/abs/2505.09388.](https://arxiv.org/abs/2505.09388) 8

Chris Zhang, Mengye Ren, and Raquel Urtasun. Graph HyperNetworks for neural architecture search. In

_International Conference on Learning Representations (ICLR)_, 2019. [URL https://arxiv.org/abs/1810.05749.](https://arxiv.org/abs/1810.05749)
3

Allan Zhou, Kaien Yang, Kaylee Burns, Adriano Cardace, Yiding Jiang, Samuel Sokota, J. Zico Kolter, and

Chelsea Finn. Permutation equivariant neural functionals. In _Advances in Neural Information Processing_
_Systems (NeurIPS)_, 2023. [URL https://arxiv.org/abs/2302.14040.](https://arxiv.org/abs/2302.14040) 3, 5

24

**A** **Cost of Reading and Writing Weights with an LLM**

This appendix gives the rough estimates behind the comparisons with weight space programming (Takehi
et al., 2026a) in Sections 1 and 6.4. They are order-of-magnitude estimates: the size of the LLMs involved is
not public, and we _assume_ about 10 [12] active parameters, i.e., 2 × 10 [12] FLOPs per processed token.

**Reading weights as text.** The released weight space programming logs (Takehi et al., 2026b) record 355,201
input tokens for the single-turn repair of the 171,664-weight car policy, about 2.1 tokens per weight. In the
Qwen3.5-0.8B editing experiment, one conversation (the 50-forward-pass budget, one of four) accumulated
1.51M input tokens, 97% of them cached. At 2 tokens per weight, reading all 0.8B weights of that model would
take ≈1 _._ 7B tokens, or ≈ 2 × 10 [12] - 1 _._ 7 × 10 [9] ≈ 3 × 10 [21] FLOPs under the assumption above. Fine-tuning the
same model on 1B tokens costs ≈ 6 · 0 _._ 8 × 10 [9] - 10 [9] ≈ 5 × 10 [18] FLOPs, roughly 1,000× less. Encoding the
whole model with Theta-3B’s encoder (3.1M tokens of 256 weights) costs ≈10 [16] FLOPs, under a minute on
one H100.

**Writing a small CNN.** For the CNN of Figure 11, we measured the cost of the LLM-written network from
the agent’s session log: 23 model calls and about 38.5k output tokens (reasoning, code, and messages), of
which about 31.6k went into writing the weights, plus 9 forward-pass runs on a laptop CPU and no gradient
steps. Run on its own, the task would read roughly 0.5–1M input tokens. With 2 × 10 [12] FLOPs per token over
0.05–1M processed tokens, this gives ≈10 [17] –2 × 10 [18] FLOPs. For comparison, GPT-6 Astra used 20–29k
output tokens per MinAtar policy it wrote from scratch (Takehi et al., 2026b).

**Latent optimization of the same CNN.** Per step, Adam on Theta’s latents needs a forward and a backward
pass of Theta-200M’s decoder (∼10 [8] parameters) over the CNN’s 126 tokens, ≈ 6 × 10 [8] - 126 ≈ 8 × 10 [10]

FLOPs, plus the CNN’s own mini-batch (∼3 × 10 [9] FLOPs). Over 2,822 steps that is ≈2 × 10 [14] FLOPs. Adam
on the weights alone needs ≈2 × 10 [13] FLOPs to reach 66%.

**B** **Dataset Details**

Figure 13 and Table 6 give the yearly statistics of the Hugging Face Hub that complement Figure 5, and
Figure 14 and Table 7 the sizes of the models in the curated collection (Section 4.1).

![](../images/source-p25-1.png)

2022 2023 2024 2025 2026*

**Figure 13.** **Models created on the Hugging Face Hub per year.** [∗] 2026 covers January to November 11; the dashed
outline projects it to the end of the year at the same rate.

**Architectures.** Of the 50,000 models, 41,479 declare an architecture class in their metadata; these span 2,345
unique classes, 1,333 of which occur only once.

**Domains used in Section 6.1.** The domain labels of Figure 9 and Table 3 come from each model’s Hugging
Face metadata (e.g., model’s architecture class), which is slightly different from the four curation sub-collections:
text, vision, audio, multimodal, tabular, and models without a type.

25

40%

30%

20%

10%

0%

**(a) Model sizes: the Hub vs. Theta's training set**

![](../images/source-p26-1.png)

Text
20,000

Vision
15,000

VLM
5,000

Other
10,000

All
50,000

**(b) Sizes per sub-collection**

10K 1M 100M 10B
parameters per model (log scale)

![](../images/source-p26-2.png)

parameters per model

**Figure 14.** **Model sizes.** (a) Share of models in each size bin for the Hub (the 934k models with safetensors weights and a
parameter count in their metadata) and for Theta’s 50,000 curated models. (b) Parameters per model in each sub-collection
(log scale). Box: 25th–75th percentile; whiskers: 10th–90th; tick: median; dots: minimum and maximum.

**Table 6.** **The Hugging Face Hub by year of model creation** (snapshot of November 11, 2026). Weight tokens (256
weights each) and median size count the models whose safetensors weights declare a parameter count. In parentheses:
projection of 2026 to the end of the year at the same rate.

Year Models created With safetensors parameter count Median parameters Weight tokens

2022 100,343 4,021 125M 0.008T
2023 317,826 29,814 184M 0.41T
2024 739,531 211,357 568M 3.3T
2025 1,099,095 337,087 878M 7.5T
2026 (to Nov 11) 973,289 (1.13M) 351,339 1.54B 17.2T (19.9T)

Total 3,230,084 933,618 879M

**C** **Pretraining and Compute Details**

**C.1** **Compute and throughput**

Compute in Table 2 is estimated analytically as training FLOPs per token times the number of pretraining
tokens _𝐷_, with two terms per token: 6 _𝑁_ for the dense layers (6 FLOPs per parameter, where _𝑁_ = 12 _𝑑_ [2] _𝐿_
counts the transformer blocks), plus 12 _𝑛𝑑𝐿_ for the attention (the query–key scores and the weighted sum of
values, 4 _𝑛𝑑_ per layer in the forward pass, times 3 for training). Here _𝑛_ = 2 _,_ 048 is the window length in tokens,
_𝑑_ the hidden size, and _𝐿_ the number of layers (encoder plus decoder).

Throughput per GPU is the training FLOPs per step (2.1M tokens times the FLOPs per token above), divided by
the average wall-clock time per step and by the 8 GPUs. The wall-clock time includes data loading, validation,
and checkpointing, and the FLOP count covers only the transformer blocks, so this is a lower bound on what
the GPUs compute.

**C.2** **Token size**

**Memory** **estimates.** The memory curves of Figure 4 are analytic estimates with a sequence length of
_𝐿_ seq = weights/ _𝑘_ (row padding ignored). Memory-efficient attention kernels never store the _𝐿_ seq × _𝐿_ seq
attention matrix (Dao et al., 2022), so memory grows linearly in the sequence length. For training we count
activations of ≈ 34 · _𝐿_ seq · _𝑑_ bytes per layer (Korthikanti et al., 2023) plus 16 bytes per parameter for weights,
gradients, and optimizer state; for inference, bf16 weights plus the peak activations of one layer (≈ 12 · _𝐿_ seq · _𝑑_
bytes). The reference lines mark the memory of a single H100 (80 GB) and B300 (288 GB).

26

**Table 7.** **Parameters per model in the curated collection**, by sub-collection.

Sub-collection Models Mean Min 10th 25th Median 75th 90th Max

Text 20,000 701M 4.4k 66.6M 124M 346M 1.10B 1.79B 13.2B
Vision 15,000 1.21B 21.8k 25.8M 79.0M 85.8M 2.57B 3.35B 16.9B
VLM 5,000 837M 19.9k 202M 202M 334M 1.17B 2.21B 14.9B
Other 10,000 640M 3.6k 36.3M 94.6M 315M 880M 1.56B 72.1B

All 50,000 855M 3.6k 41.6M 85.9M 282M 1.25B 2.70B 72.1B

**Measured runs.** The training-time panel is measured on Theta-1B with three token sizes at the same 2×
compression and the same number of weights per window, and with one run at 4× compression (Table 8).
Smaller tokens mean more tokens per step and longer attention.

**Table 8.** **Token-size runs of Theta-1B** on one 8× H100 node. All runs see 524k weights per window and 1,024 windows
per step. The time of the _𝑘_ = 128 run is extrapolated to 80k steps from 131 h at 47,450 steps.

Token size _𝑘_ Latent size Compression Window (tokens) Tokens per step Time for 80k steps

128 64 2× 4,096 4.2M 221 h (9 d 5 h)
256 128 2× 2,048 2.1M 107 h (4 d 11 h)
512 256 2× 1,024 1.0M 51 h (2 d 3 h)
256 64 4× 2,048 2.1M 102 h (4 d 6 h)

**D** **Experimental Details and Additional Results**

**D.1** **Embedding models**

 - **One vector per model:** the mean of its 128-dimensional latents. The baseline without Theta is the mean
of the model’s raw 256-weight tokens.

 - **Map (Figure 9):** t-SNE with cosine distance on the 128-dimensional vectors of Theta-1B. No labels are
used.

 - **Colors:** the domain; the seven most common model families (all others, including models without a family,
as “other”); or the parameter count on a log scale.

 - **Nearest neighbor (Table 3):** every model is a query; its nearest other model (exact search on the 128- or
256-dimensional vectors) is a hit if it has the same label. Labels are the domain (six values; chance about
40%) and the model family, i.e., the Hugging Face config `model_type` (about 1,800 values; chance below
1%).

**D.2** **Reconstruction and refinement**

 - **Networks:** a ResNet-18 on CIFAR-10 and a ResNet-18 on CIFAR-100 from the model zoos of Schürholt
et al. (2022b), and a ViT-S on CIFAR-10 from our own model zoo, none of which Theta has seen; public
ImageNet ResNet-18, ResNet-50, and ViT-S (torchvision and timm weights); and a small GPT-2-style
model (6 layers, width 128, 7.75M parameters) on LM1B from our own language model zoo, which Theta
has not seen either.
