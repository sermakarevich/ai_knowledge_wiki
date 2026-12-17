> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References (continued) and Appendices A–D: Cost of Reading and Writing Weights, Dataset, Compute, and Experimental Details

**In one sentence:** This chunk closes the bibliography (Zhao et al. through Zhou et al.) and documents, with order-of-magnitude FLOP estimates and exact dataset/compute tables, that encoding weights with Theta is orders of magnitude cheaper than reading or writing weights as text with an LLM, alongside the Hugging Face Hub statistics and curated 50,000-model collection behind Theta's training.

## Key points
- The bibliography tail runs from Zhao, Jianxiao Yang, et al., *Wan: Open and advanced large-scale video generative models* (arXiv:2503.20314, 2025) through Zhou et al., *Permutation equivariant neural functionals* (NeurIPS, 2023), before Appendix A begins.
- Reading weights as text is token-expensive: the released weight-space-programming logs record 355,201 input tokens for single-turn repair of a 171,664-weight car policy (~2.1 tokens per weight), and at 2 tokens per weight, reading all 0.8B weights of a model would take ≈1.7B tokens, i.e. ≈3 × 10²¹ FLOPs under the chunk's assumption of ~10¹² active LLM parameters (2 × 10¹² FLOPs per token).
- Fine-tuning that same 0.8B model on 1B tokens costs ≈5 × 10¹⁸ FLOPs, roughly 1,000× less than reading its weights as text, while encoding the whole model with Theta-3B's encoder (3.1M tokens of 256 weights) costs ≈10¹⁶ FLOPs — under a minute on one H100.
- Writing a small CNN with an LLM (Figure 11 of the paper) took 23 model calls and ~38.5k output tokens (~31.6k into the weights), plus 9 forward-pass runs on a laptop CPU and no gradient steps; run standalone it would read roughly 0.5–1M input tokens, for ≈10¹⁷–2 × 10¹⁸ FLOPs.
- Latent optimization of the same CNN via Adam on Theta's latents costs ≈8 × 10¹⁰ FLOPs per step (forward+backward of Theta-200M's decoder over 126 tokens, plus ~3 × 10⁹ FLOPs for the CNN minibatch), ≈2 × 10¹⁴ FLOPs over 2,822 steps, versus ≈2 × 10¹³ FLOPs for Adam on the weights alone to reach 66%.
- The Hugging Face Hub snapshot of November 11, 2026 lists 3,230,084 models created in total, of which 933,618 declare safetensors weights with a parameter count; yearly creation rose from 100,343 (2022) to 1,099,095 (2025), with median model size rising from 125M to 1.54B parameters (2026, to Nov 11).
- Theta's curated collection contains 50,000 models (Text 20,000; Vision 15,000; VLM 5,000; Other 10,000), with overall mean 855M and median 282M parameters; of the 50,000, 41,479 declare an architecture class spanning 2,345 unique classes, 1,333 of which occur only once.
- Compute is estimated analytically per token as 6*N* (dense layers) + 12*ndL* (attention), with *n* = 2,048 window tokens; and on one 8× H100 node, Theta-1B runs for 80k steps take 221 h at token size *k* = 128, 107 h at *k* = 256, and 51 h at *k* = 512 (all at 2× compression), with *k* = 256 at 4× compression taking 102 h.

---
## References (continued, Zhao–Zhou)

The chunk opens mid-bibliography:

- Zhao, Jianxiao Yang, et al. *Wan: Open and advanced large-scale video generative models.* arXiv preprint arXiv:2503.20314, 2025.
- Dmitry Ulyanov, Andrea Vedaldi, and Victor Lempitsky. Deep image prior. CVPR, 2018. arXiv:1711.10925.
- Thomas Unterthiner, Daniel Keysers, Sylvain Gelly, Olivier Bousquet, and Ilya Tolstikhin. Predicting neural network accuracy from weights. arXiv:2002.11448, 2020.
- Laurens van der Maaten and Geoffrey Hinton. Visualizing data using t-SNE. *Journal of Machine Learning Research*, 9:2579–2605, 2008.
- Ashish Vaswani, et al. Attention is all you need. NeurIPS, 2017. arXiv:1706.03762.
- Kai Wang, Dongwen Tang, Boya Zeng, et al. Neural network diffusion. arXiv:2402.13144, 2024.
- Kai Wang, Dongwen Tang, Wangbo Zhao, Konstantin Schürholt, Zhangyang Wang, and Yang You. Scaling up parameter generation: A recurrent diffusion approach. NeurIPS, 2025. arXiv:2501.11587.
- Zhangyang Wang, Peihao Wang, and Kai Wang. Position: Weight space should be a first-class generative AI modality. ICML, 2026. arXiv:2605.18632.
- Yonathan Wolanowsky, Guy Bar-Shalom, Fabrizio Frasca, and Haggai Maron. Graph metanetworks for transformer based language models. arXiv:2610.18471, 2026.
- An Yang, Anfeng Li, Baosong Yang, et al. Qwen3 technical report. arXiv:2505.09388, 2025.
- Chris Zhang, Mengye Ren, and Raquel Urtasun. Graph HyperNetworks for neural architecture search. ICLR, 2019. arXiv:1810.05749.
- Allan Zhou, Kaien Yang, Kaylee Burns, Adriano Cardace, Yiding Jiang, Samuel Sokota, J. Zico Kolter, and Chelsea Finn. Permutation equivariant neural functionals. NeurIPS, 2023. arXiv:2302.14040.

## A. Cost of Reading and Writing Weights with an LLM

This appendix gives "the rough estimates behind the comparisons with weight space programming (Takehi et al., 2026a) in Sections 1 and 6.4." They are, in the chunk's words, "order-of-magnitude estimates: the size of the LLMs involved is not public, and we *assume* about 10¹² active parameters, i.e., 2 × 10¹² FLOPs per processed token."

**Reading weights as text.** The released weight space programming logs (Takehi et al., 2026b) record 355,201 input tokens for the single-turn repair of the 171,664-weight car policy, about 2.1 tokens per weight. In the Qwen3.5-0.8B editing experiment, one conversation (the 50-forward-pass budget, one of four) accumulated 1.51M input tokens, 97% of them cached. At 2 tokens per weight, reading all 0.8B weights would take ≈1.7B tokens, or ≈3 × 10²¹ FLOPs under the assumption above. Fine-tuning the same model on 1B tokens costs ≈5 × 10¹⁸ FLOPs, roughly 1,000× less. Encoding the whole model with Theta-3B's encoder (3.1M tokens of 256 weights) costs ≈10¹⁶ FLOPs, under a minute on one H100.

**Writing a small CNN.** For the CNN of Figure 11, measured from the agent's session log: 23 model calls and about 38.5k output tokens (reasoning, code, and messages), of which about 31.6k went into writing the weights, plus 9 forward-pass runs on a laptop CPU and no gradient steps. Run on its own, the task would read roughly 0.5–1M input tokens; with 2 × 10¹² FLOPs per token over 0.05–1M processed tokens, this gives ≈10¹⁷–2 × 10¹⁸ FLOPs. For comparison, GPT-6 Astra used 20–29k output tokens per MinAtar policy it wrote from scratch (Takehi et al., 2026b).

**Latent optimization of the same CNN.** Per step, Adam on Theta's latents needs a forward and a backward pass of Theta-200M's decoder (~10⁸ parameters) over the CNN's 126 tokens, ≈8 × 10¹⁰ FLOPs, plus the CNN's own mini-batch (~3 × 10⁹ FLOPs). Over 2,822 steps that is ≈2 × 10¹⁴ FLOPs. Adam on the weights alone needs ≈2 × 10¹³ FLOPs to reach 66%.

| Approach (Appendix A estimates) | Cost | Reference point |
|---|---|---|
| Reading 0.8B weights as text (~2 tokens/weight, 2 × 10¹² FLOPs/token) | ≈1.7B tokens; ≈3 × 10²¹ FLOPs | ~1,000× fine-tuning |
| Fine-tuning 0.8B model on 1B tokens | ≈5 × 10¹⁸ FLOPs | — |
| Encoding whole model with Theta-3B encoder (3.1M tokens of 256 weights) | ≈10¹⁶ FLOPs; under a minute on one H100 | — |
| LLM writing small CNN (23 calls, ~38.5k output tokens) | ≈10¹⁷–2 × 10¹⁸ FLOPs | 9 CPU forward passes, no gradients |
| Adam on Theta latents, same CNN (2,822 steps) | ≈2 × 10¹⁴ FLOPs | ≈8 × 10¹⁰ FLOPs/step + ~3 × 10⁹ CNN minibatch |
| Adam on weights alone, same CNN | ≈2 × 10¹³ FLOPs | to reach 66% |

## B. Dataset Details

Figure 13 and Table 6 give yearly statistics of the Hugging Face Hub complementing Figure 5; Figure 14 and Table 7 give sizes of the models in the curated collection (Section 4.1).

![Figure 13. Models created on the Hugging Face Hub per year. 2026 covers January to November 11; the dashed outline projects it to the end of the year at the same rate.](images/source-p25-1.png)

**Architectures.** Of the 50,000 curated models, 41,479 declare an architecture class in their metadata; these span 2,345 unique classes, 1,333 of which occur only once.

**Domains used in Section 6.1.** The domain labels of Figure 9 and Table 3 come from each model's Hugging Face metadata (e.g., architecture class), which is slightly different from the four curation sub-collections: text, vision, audio, multimodal, tabular, and models without a type.

![Figure 14. Model sizes. (a) Share of models in each size bin for the Hub and for Theta's 50,000 curated models. (b) Parameters per model in each sub-collection (log scale): box 25th–75th percentile, whiskers 10th–90th, tick median, dots minimum and maximum.](images/source-p26-1.png)

![Figure 14 (continued). Parameters per model in each sub-collection on a log scale.](images/source-p26-2.png)

**Table 6. The Hugging Face Hub by year of model creation** (snapshot of November 11, 2026). Weight tokens (256 weights each) and median size count the models whose safetensors weights declare a parameter count. In parentheses: projection of 2026 to the end of the year at the same rate.

| Year | Models created | With safetensors parameter count | Median parameters | Weight tokens |
|---|---|---|---|---|
| 2022 | 100,343 | 4,021 | 125M | 0.008T |
| 2023 | 317,826 | 29,814 | 184M | 0.41T |
| 2024 | 739,531 | 211,357 | 568M | 3.3T |
| 2025 | 1,099,095 | 337,087 | 878M | 7.5T |
| 2026 (to Nov 11) | 973,289 (1.13M projected) | 351,339 | 1.54B | 17.2T (19.9T projected) |
| Total | 3,230,084 | 933,618 | 879M | — |

## C. Pretraining and Compute Details

### C.1 Compute and throughput

Compute in Table 2 is estimated analytically as training FLOPs per token times the number of pretraining tokens *D*, with two terms per token: 6*N* for the dense layers (6 FLOPs per parameter, where *N* = 12*d*²*L* counts the transformer blocks), plus 12*ndL* for the attention (query–key scores and weighted sum of values, 4*nd* per layer in the forward pass, times 3 for training). Here *n* = 2,048 is the window length in tokens, *d* the hidden size, and *L* the number of layers (encoder plus decoder).

Throughput per GPU is the training FLOPs per step (2.1M tokens times the FLOPs per token above), divided by the average wall-clock time per step and by the 8 GPUs. Wall-clock time includes data loading, validation, and checkpointing, and the FLOP count covers only the transformer blocks, so this is a lower bound on what the GPUs compute.

### C.2 Token size

**Memory estimates.** The memory curves of Figure 4 are analytic estimates with sequence length *L*seq = weights/*k* (row padding ignored). Memory-efficient attention kernels never store the *L*seq × *L*seq attention matrix, so memory grows linearly in sequence length. For training, activations of ≈34 · *L*seq · *d* bytes per layer plus 16 bytes per parameter for weights, gradients, and optimizer state are counted; for inference, bf16 weights plus peak activations of one layer (≈12 · *L*seq · *d* bytes). The reference lines mark a single H100 (80 GB) and B300 (288 GB).

**Table 7. Parameters per model in the curated collection**, by sub-collection.

| Sub-collection | Models | Mean | Min | 10th | 25th | Median | 75th | 90th | Max |
|---|---|---|---|---|---|---|---|---|---|
| Text | 20,000 | 701M | 4.4k | 66.6M | 124M | 346M | 1.10B | 1.79B | 13.2B |
| Vision | 15,000 | 1.21B | 21.8k | 25.8M | 79.0M | 85.8M | 2.57B | 3.35B | 16.9B |
| VLM | 5,000 | 837M | 19.9k | 202M | 202M | 334M | 1.17B | 2.21B | 14.9B |
| Other | 10,000 | 640M | 3.6k | 36.3M | 94.6M | 315M | 880M | 1.56B | 72.1B |
| All | 50,000 | 855M | 3.6k | 41.6M | 85.9M | 282M | 1.25B | 2.70B | 72.1B |

**Measured runs.** The training-time panel is measured on Theta-1B with three token sizes at the same 2× compression and the same number of weights per window, and with one run at 4× compression (Table 8). Smaller tokens mean more tokens per step and longer attention.

**Table 8. Token-size runs of Theta-1B** on one 8× H100 node. All runs see 524k weights per window and 1,024 windows per step. The time of the *k* = 128 run is extrapolated to 80k steps from 131 h at 47,450 steps.

| Token size *k* | Latent size | Compression | Window (tokens) | Tokens per step | Time for 80k steps |
|---|---|---|---|---|---|
| 128 | 64 | 2× | 4,096 | 4.2M | 221 h (9 d 5 h) |
| 256 | 128 | 2× | 2,048 | 2.1M | 107 h (4 d 11 h) |
| 512 | 256 | 2× | 1,024 | 1.0M | 51 h (2 d 3 h) |
| 256 | 64 | 4× | 2,048 | 2.1M | 102 h (4 d 6 h) |

## D. Experimental Details and Additional Results

### D.1 Embedding models

- **One vector per model:** the mean of its 128-dimensional latents. The baseline without Theta is the mean of the model's raw 256-weight tokens.
- **Map (Figure 9):** t-SNE with cosine distance on the 128-dimensional vectors of Theta-1B. No labels are used.
- **Colors:** the domain; the seven most common model families (all others, including models without a family, as "other"); or the parameter count on a log scale.
- **Nearest neighbor (Table 3):** every model is a query; its nearest other model (exact search on the 128- or 256-dimensional vectors) is a hit if it has the same label. Labels are the domain (six values; chance about 40%) and the model family, i.e. the Hugging Face config `model_type` (about 1,800 values; chance below 1%).

### D.2 Reconstruction and refinement

- **Networks:** a ResNet-18 on CIFAR-10 and a ResNet-18 on CIFAR-100 from the model zoos of Schürholt et al. (2022b), and a ViT-S on CIFAR-10 from the authors' own model zoo, none of which Theta has seen; public ImageNet ResNet-18, ResNet-50, and ViT-S (torchvision and timm weights); and a small GPT-2-style model (6 layers, width 128, 7.75M parameters) on LM1B from the authors' own language model zoo, which Theta has not seen either.

The chunk ends mid-Section D.2.

**Covers:** Bibliography entries Zhao et al. (Wan) through Zhou et al.; Appendix A (Cost of Reading and Writing Weights with an LLM), Appendix B (Dataset Details, Figures 13–14, Tables 6–7), Appendix C (Pretraining and Compute Details, Tables 7–8), and Appendix D.1–D.2 (Experimental Details and Additional Results, up to the reconstruction/refinement network list).
