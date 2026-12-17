> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Latent-space and learned optimization

**In one sentence:** Theta is pretrained self-supervised to reconstruct 256-weight tokens through a 2×-compressed Gaussian latent with positional/LAPE and text conditioning, and latent optimization then fits a trained network in that latent space through Theta's frozen decoder without Theta having been trained to adapt or to optimize.

## Key points

- Theta's latent refinement (Section 6.3) brings fitting a latent code — or even a whole generator — to one given example by gradient descent to neural network weights: the example is a trained network and the generator is Theta's frozen decoder.
- Unlike learned optimizers such as VeLO and Celo, which are meta-learned to minimize task loss over many training runs, and nowcasting models such as NiNo, which predict future weights from optimization trajectories, Theta uses its latent space as is: "Unlike these methods, Theta was never trained to adapt or to optimize: latent optimization uses its latent space as is."
- Theta follows the scaling recipe behind pretrained language and vision foundation models — scale data and model together, enabled by the Transformer, memory-efficient attention, and improved optimizers — but with unsupervised/self-supervised reconstruction of model weights instead of next-token prediction, so no labels need to be collected.
- Weights are tokenized row by row, neuron by neuron, into tokens of k = 256 weights (zero-padded when a row does not fill its last token), each recording its `[row, column]` position plus LAPE; a ResNet-50 (25.6M weights) becomes roughly 100k tokens and Llama-3.2-1B roughly 4.8M.
- k = 256 is the chosen trade-off: below 256 the cost of processing a whole network grows rapidly, while above 256 the savings flatten out as each token gets harder to model — the same trade-off as the 16 × 16-pixel patch of the original ViT.
- Theta does not build in permutation equivariance; because in internet-scale pretraining each model is generally seen only once across an enormous number of architectures (2,345 unique architecture classes among 41,479 models declaring one, 1,333 occurring only once), it learns weight-space symmetries implicitly.
- The backbone is a transformer autoencoder on SANE: symmetric pre-norm encoder/decoder stacks attend over windows of n = 2,048 tokens (2048 × 256 = 524k weights), each 256-dimensional token is compressed to a 128-dimensional Gaussian latent (2× compression), and a 512-dimensional text embedding conditions every decoder block through AdaLN but is dropped for 10% of training samples so the decoder also works unconditionally.
- The dataset starts from Hugging Face's more than 3.2 million models (snapshot of November 11, 2026): 934k safetensors models with a parameter count in their metadata are scored for quality, screened for safety and license, and the top 50,000 are kept, balanced over four domains.

---
## Latent-space and learned optimization

Fitting a latent code, or even a whole generator (Ulyanov et al., 2018), to one given example by gradient descent is a standard tool for generative models of images and shapes (Bojanowski et al., 2018; Abdal et al., 2019; Park et al., 2019). Theta's latent refinement (Section 6.3) brings this idea to neural network weights: the example is a trained network, and the generator is Theta's frozen decoder.

Latent spaces have also been optimized for a downstream objective: to adapt a classifier in the meta-learned space of LEO (Rusu et al., 2019), to design molecules (Gómez-Bombarelli et al., 2018), and to fit signals as functa (Dupont et al., 2022). Learned optimizers such as VeLO (Metz et al., 2022) and Celo (Moudgil et al., 2025) are meta-learned to minimize the task loss over many training runs, and nowcasting models such as NiNo (Knyazev et al., 2025), Theta's baseline, are trained to predict future weights from optimization trajectories.

## Scaling unsupervised pretraining

Theta's approach follows the success of pretrained language models (Radford et al., 2018, 2019; Brown et al., 2020), which came from scaling the training data and the model (Kaplan et al., 2020; Hoffmann et al., 2022) together with research advances that made the scaling work: the Transformer (Vaswani et al., 2017), memory-efficient attention (Dao et al., 2022), and improved optimizers (Jordan et al., 2024). The same recipe has carried over to other modalities, notably vision, where masked autoencoding and self-distillation scale to foundation models without labels (He et al., 2022; Siméoni et al., 2025).

## 3 Theta: Large-Scale Pretraining on Model Weights

Scaling pretraining is only feasible with unsupervised or self-supervised learning, where no labels need to be collected. Language models achieve that with next-token prediction. Theta is instead pretrained to *reconstruct model weights* from a compressed latent embedding (Figure 2), similar to how masked and variational autoencoders learn from images (Kingma and Welling, 2014; He et al., 2022).

![Figure 2. Theta's architecture and the two signals that condition it.](images/source-p4-1.png)

Per Figure 2, the encoder compresses every 256-weight token into a 128-dimensional Gaussian latent and the decoder expands it back (2× compression). Two signals condition the model: (1) a text description of the model modulates every decoder block through AdaLN, and during pretraining it is dropped for 10% of the samples so the decoder also works without a prompt; (2) the position code of every token — its sinusoidal `[row, column]` index concatenated with LAPE, a text embedding of the tensor's name and shape that also identifies the layer — goes into both stacks (Section 3.3).

### 3.1 A token is worth 256 weights

Language models split text into tokens from a vocabulary of frequent character groups, and vision transformers split images into patches (Dosovitskiy et al., 2021). Theta tokenizes weights by slicing every weight matrix into tokens of k = 256 weights, *row by row, that is, neuron by neuron*, so that the incoming weights of each neuron stay together (Figure 3). A wide matrix gets several tokens per row, and a row that does not fill its last token is zero-padded. One-dimensional parameters, such as LayerNorm weights, are treated like a single row split into 256-weight tokens. Each token also records its position, `[row, column]`, within its tensor; the layer information is encoded separately with LAPE (Section 3.3). Every model thus becomes a C × 256 matrix, where C is the sequence length.

| Model | Weights / tokens |
|---|---|
| ResNet-50 | 25.6M weights → roughly 100k tokens |
| Llama-3.2-1B | roughly 4.8M tokens |
| ViT-S/16 MLP layer shown in Figure 3 | 384 incoming weights per neuron → 2 tokens per neuron, the second half padding; the (1536, 384) matrix becomes 3,072 tokens |

![Figure 3. Weight tokenization: each neuron (row) is cut into 256-dimensional weight tokens, each carrying its [row, column] position and LAPE.](images/source-p5-1.png)

**Why 256?** A larger token shortens the sequence, which makes large models tractable, but it also packs more information into each token and makes learning more difficult. Figure 4 shows the computational side of this trade-off: the memory needed to process a whole network as one sequence for the three backbones, and the measured time to train Theta-1B with different token sizes. Below 256, the cost grows rapidly; above 256, the savings flatten out while each token gets harder to model. Coincidentally, 256 is exactly the 16 × 16-pixel patch of the original ViT (Dosovitskiy et al., 2021), which faced the same trade-off between patch size and sequence length.

![Figure 4. Larger tokens make whole networks tractable: GPU memory to process an entire network as one sequence versus token size k, and measured Theta-1B training time.](images/source-p5-2.png)

Figure 4's settings, exactly as reported: left and middle panels give GPU memory needed to process an entire network as one sequence as a function of token size k (batch size 1, bf16, memory-efficient attention; analytic estimates, Section C.2), with dashed lines at one H100 (80 GB) and one B300 (288 GB). The right panel is the measured time to train Theta-1B for 80k steps on one 8×H100 node, with the same 524k weights per window at every token size — k = 128 with window 4,096, k = 256 (default) with window 2,048, k = 512 with window 1,024 — plus a final bar with 4× instead of 2× compression (64-d latents). In practice Theta trains on windows of 2,048 tokens, so the memory curves describe whole-network processing at inference time and the cost of extending the window.

### 3.2 Permutation and other symmetries

Theta's tokenization preserves the structure of neurons. But the neurons of a hidden layer can be permuted without changing the network function, just as nodes can be permuted in a graph (Hecht-Nielsen, 1990; Navon et al., 2023). Many other weight-space symmetries exist, such as rescaling across ReLUs (Kalogeropoulos et al., 2024).

These symmetries matter most when learning from a population of models that share one architecture, because the permutations then become key factors that differentiate the models (Ainsworth et al., 2023; Huh et al., 2024). This motivated a family of permutation-equivariant weight-space architectures, including neural-graph approaches (Navon et al., 2023; Zhou et al., 2023; Kofinas et al., 2024; Lim et al., 2024). Theta's setting is different: in internet-scale pretraining, Theta generally sees each model only once, and the number of distinct architectures is enormous — the collection contains 2,345 unique architecture classes among the 41,479 models that declare one in their metadata, and 1,333 of these classes occur only once. "We therefore let Theta learn the symmetries implicitly." Computer vision and other fields point the same way: the benefit of built-in invariance or equivariance, such as rotation-equivariant convolutions (Cohen and Welling, 2016), shrinks as data and compute grow (Brehmer et al., 2025; Abramson et al., 2024; Sutton, 2019).

### 3.3 Backbone

Theta is a transformer autoencoder built on SANE (Schürholt et al., 2024), scaled up and simplified to standard components (Figure 2).

| Component | Setting |
|---|---|
| Encoder / decoder | Symmetric pair of pre-norm transformer stacks (Vaswani et al., 2017) attending over windows of n = 2,048 weight tokens, i.e. 2,048 × 256 = 524k weights per window; a network longer than one window is processed window by window |
| Bottleneck | Each 256-dimensional weight token compressed to a 128-dimensional latent — 2× compression of the raw weights; default variational version (cVAE): the encoder predicts a Gaussian posterior and latents are sampled during training (Kingma and Welling, 2014) |
| Positions and LAPE | `[row, column]` index encoded with projected sinusoids; both stacks also see LAPE — the tensor's name and shape, e.g. "name: blocks.0.mlp.fc1.weight, shape: (1536, 384)", embedded by a text encoder and concatenated to the position code; LAPE serves as both layer embedding (the layer index is usually part of the module name) and shape information across thousands of naming conventions |
| Text conditioning | 512-dimensional embedding of the model's description conditions every decoder block through adaptive LayerNorm (AdaLN) (Peebles and Xie, 2023); dropped for 10% of training samples so the same decoder also works unconditionally, as in classifier-free guidance (Ho and Salimans, 2022); the focus is unconditional decoding, but text conditioning helps guide pretraining |
| Objective | Reconstruction of batch-standardized weights plus β-weighted KL term (Eq. 1 below) |

**Objective.** Let **w** ∈ Rⁿˣ²⁵⁶ be the tokens of one window, c the conditioning signals, q_φ(**z** | **w**, c) the encoder posterior over latents **z** ∈ Rⁿˣ¹²⁸, and dec_ψ the decoder. Theta minimizes

> L(φ, ψ) = E_{**z** ∼ q_φ(**z**|**w**,c)} [ ‖ **w̃** − dec_ψ(**z**, c) ‖² ] + β KL( q_φ(**z** | **w**, c) ‖ N(**0**, **I**) ) &nbsp;&nbsp;(1)

where **w̃** are the weights standardized by the statistics of their batch, similar to Falk et al. (2025b), which keeps the loss on a comparable scale across batches, and β weights the KL term. The effect of the KL term is studied in Section 6.5.

## 4 Dataset: Quantity vs. Quality (opening)

Hugging Face hosts more than 3.2 million models (the snapshot is from November 11, 2026), described as a remarkable resource with excellent models in every domain. As candidates Theta takes the 934k models that store their weights in safetensors with the parameter count in their metadata, the format that is fastest and most reliable to read at this scale. Every candidate is scored with a quality metric (Section 4.2) and screened for safety and license (Section 4.3), and the top 50,000 are kept, balanced over four domains (Table 1).

**Covers:** Related-work paragraphs on latent-space and learned optimization and on scaling unsupervised pretraining; Figure 2; Section 3 "Theta: Large-Scale Pretraining on Model Weights" (§3.1 token = 256 weights with Figures 3–4, §3.2 permutation and other symmetries, §3.3 backbone including Eq. 1); opening paragraph of Section 4 "Dataset: Quantity vs. Quality".
