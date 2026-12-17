# **Latent-space and learned optimization.** Fitting a

**Latent-space and learned optimization.** Fitting a latent code, or even a whole generator (Ulyanov et al.,
2018), to one given example by gradient descent is a standard tool for generative models of images and shapes
(Bojanowski et al., 2018; Abdal et al., 2019; Park et al., 2019). Our latent refinement (Section 6.3) brings this
idea to neural network weights: the example is a trained network, and the generator is Theta’s frozen decoder.
Latent spaces have also been optimized for a downstream objective: to adapt a classifier in the meta-learned
space of LEO (Rusu et al., 2019), to design molecules (Gómez-Bombarelli et al., 2018), and to fit signals as
functa (Dupont et al., 2022). Learned optimizers such as VeLO (Metz et al., 2022) and Celo (Moudgil et al.,
2025) are meta-learned to minimize the task loss over many training runs, and nowcasting models such as NiNo
(Knyazev et al., 2025), our baseline, are trained to predict future weights from optimization trajectories. Unlike
these methods, Theta was never trained to adapt or to optimize: latent optimization uses its latent space as is.

**Scaling unsupervised pretraining.** Our approach follows the success of pretrained language models (Radford
et al., 2018, 2019; Brown et al., 2020), which came from scaling the training data and the model (Kaplan et al.,
2020; Hoffmann et al., 2022) together with research advances that made the scaling work: the Transformer
(Vaswani et al., 2017), memory-efficient attention (Dao et al., 2022), and improved optimizers (Jordan et al.,
2024). The same recipe has carried over to other modalities, notably vision, where masked autoencoding and
self-distillation scale to foundation models without labels (He et al., 2022; Siméoni et al., 2025).

3

![](../images/source-p4-1.png)

**Figure 2.** **Theta’s architecture and the two signals that condition it.** The encoder compresses every 256-weight token into
a 128-dimensional Gaussian latent and the decoder expands it back (2× compression). **(1)** A text description of the model
modulates every decoder block through AdaLN; during pretraining it is dropped for 10% of the samples, so the decoder
also works without a prompt. **(2)** The position code of every token, its sinusoidal `[row,` `column]` index concatenated with
LAPE (a text embedding of the tensor’s name and shape, which also identifies the layer), goes into both stacks (Section 3.3).

**3** **Theta:** **Large-Scale Pretraining on Model Weights**

Scaling pretraining is only feasible with unsupervised or self-supervised learning, where no labels need
to be collected. Language models achieve that with next-token prediction. Theta is instead pretrained to
_reconstruct_ _model_ _weights_ from a compressed latent embedding (Figure 2), similar to how masked and
variational autoencoders learn from images (Kingma and Welling, 2014; He et al., 2022).

**3.1** **A token is worth 256 weights**

Language models split text into tokens from a vocabulary of frequent character groups, and vision transformers
split images into patches (Dosovitskiy et al., 2021). We tokenize weights by slicing every weight matrix into
tokens of _𝑘_ = 256 weights, _row by row, that is, neuron by neuron_, so that the incoming weights of each neuron
stay together (Figure 3). A wide matrix gets several tokens per row, and a row that does not fill its last token is
zero-padded. One-dimensional parameters, such as LayerNorm weights, are treated like a single row split
into 256-weight tokens. Each token also records its position, `[row,` `column]`, within its tensor; the layer
information is encoded separately with LAPE, our language-augmented positional embedding (Section 3.3).
Every model thus becomes a _𝐶_ × 256 matrix, where _𝐶_ is the sequence length. A ResNet-50 (25.6M weights)
becomes roughly 100k tokens, and Llama-3.2-1B roughly 4.8M.

**Why 256?** A larger token shortens the sequence, which makes large models tractable, but it also packs more
information into each token and makes learning more difficult. Figure 4 shows the computational side of this
trade-off: the memory needed to process a whole network as one sequence for our three backbones, and the
measured time to train Theta-1B with different token sizes. Below 256, the cost grows rapidly; above 256, the
savings flatten out while each token gets harder to model. Coincidentally, 256 is exactly the 16 × 16-pixel
patch of the original ViT (Dosovitskiy et al., 2021), which faced the same trade-off between patch size and
sequence length.

**3.2** **Permutation and other symmetries**

Our tokenization preserves the structure of neurons. But the neurons of a hidden layer can be permuted without
changing the network function, just as nodes can be permuted in a graph (Hecht-Nielsen, 1990; Navon et al.,
2023). Many other weight-space symmetries exist, such as rescaling across ReLUs (Kalogeropoulos et al., 2024).

These symmetries matter most when learning from a population of models that share one architecture, because

4

![](../images/source-p5-1.png)
```
  1

  2

  3

```

⋮

```
 1536

```

← 384 incoming weights per neuron →

token 1 (256) token 2 (128) zero padding (128)

`[1,1] [1,2] [2,1] …` = [row, col] + LAPE

biases and norm scales: packed, a few tokens each

**Figure 3.** **Weight tokenization.** Each neuron (row of a weight matrix) is cut into 256-dimensional weight tokens. The
ViT-S/16 MLP layer shown has 384 incoming weights per neuron, so each neuron becomes two tokens, the second one half
padding; the (1536 _,_ 384) matrix becomes 3,072 tokens. Each token carries its `[row,` `column]` position and the LAPE
embedding of its tensor.

0

2,500

2,000

1,500

1,000

500

1,500

1,250

1,000

750

500

250

**(b) Inference memory, Llama-3.2-1B**

**(c) Training time, Theta-1B**

0 2 4 6 8 10
days on one 8×H100 node

_k_ = 128
window 4,096

_k_ = 256 (default)

window 2,048

_k_ = 512
window 1,024

_k_ = 256, 4× compr.

64-d latents

0

**(a) Training memory, ResNet-50**

B300

H100

B300

H100

|at k = 256:<br>Theta-3B: 343 GB|Col2|Col3|Col4|
|---|---|---|---|
|**Theta-1B: 182 GB**<br>**Theta-200M: 59 GB**|**Theta-1B: 182 GB**<br>**Theta-200M: 59 GB**|**Theta-1B: 182 GB**<br>**Theta-200M: 59 GB**|**Theta-1B: 182 GB**<br>**Theta-200M: 59 GB**|
|||||
|||||
|||||
|||||
|||||

|at k = 256:<br>Theta-3B: 185 GB|Col2|Col3|
|---|---|---|
|<br>**Theta-1B: 91 GB**<br>|<br>**Theta-1B: 91 GB**<br>|<br>**Theta-1B: 91 GB**<br>|
|~~**Theta-200M: 60 GB**~~|~~**Theta-200M: 60 GB**~~|~~**Theta-200M: 60 GB**~~|
||||
||||
||||
||||

32 64 128 256 512 1024
token size _k_ (weights per token)

32 64 128 256 512 1024
token size _k_ (weights per token)

![](../images/source-p5-2.png)

**Figure 4.** **Larger tokens make whole networks tractable.** Left and middle: GPU memory needed to process an entire
network as one sequence as a function of the token size _𝑘_ (batch size 1, bf16, memory-efficient attention; analytic estimates,
Section C.2). Dashed lines: the memory of one H100 (80 GB) and one B300 (288 GB). Right: measured time to train
Theta-1B for 80k steps on one 8× H100 node, with the same 524k weights per window at every token size; the last bar is
a run with 4× instead of 2× compression. In practice Theta trains on windows of 2,048 tokens, so the memory curves
describe whole-network processing at inference time and the cost of extending the window.

the permutations then become key factors that differentiate the models (Ainsworth et al., 2023; Huh et al.,
2024). This motivated a family of permutation-equivariant weight-space architectures, including neural-graph
approaches (Navon et al., 2023; Zhou et al., 2023; Kofinas et al., 2024; Lim et al., 2024). Our setting is
different. In internet-scale pretraining, Theta generally sees each model only once, and the number of distinct
architectures is enormous: our collection contains 2,345 unique architecture classes among the 41,479 models
that declare one in their metadata, and 1,333 of these classes occur only once. We therefore let Theta learn the
symmetries implicitly. Computer vision and other fields point the same way: the benefit of built-in invariance
or equivariance, such as rotation-equivariant convolutions (Cohen and Welling, 2016), shrinks as data and
compute grow (Brehmer et al., 2025; Abramson et al., 2024; Sutton, 2019).

**3.3** **Backbone**

Theta is a transformer autoencoder built on SANE (Schürholt et al., 2024), scaled up and simplified to standard
components (Figure 2).

**Encoder and decoder.** A symmetric pair of pre-norm transformer stacks (Vaswani et al., 2017) attends over
windows of _𝑛_ = 2 _,_ 048 weight tokens, i.e., 2 _,_ 048 × 256 = 524k weights per window. A network that is longer

5

than one window is processed window by window.

**Bottleneck.** Each 256-dimensional weight token is compressed to a 128-dimensional latent, a 2× compression
of the raw weights. In our default variational version (cVAE), the encoder predicts a Gaussian posterior and
the latents are sampled during training (Kingma and Welling, 2014).

**Positions and LAPE.** The `[row,` `column]` index of each token is encoded with projected sinusoids. Both
the encoder and the decoder also see LAPE, our language-augmented positional embedding: the tensor’s name
and shape, for example “ `name:` `blocks.0.mlp.fc1.weight,` `shape:` `(1536,` `384)` ”, are embedded
by a text encoder and concatenated to the position code. LAPE serves as both the layer embedding, since the
layer index is usually part of the module name, and the shape information; it tells Theta which kind of layer
each token comes from, across thousands of naming conventions.

**Text** **conditioning.** A 512-dimensional embedding of the model’s description conditions every decoder
block through adaptive LayerNorm (AdaLN) (Peebles and Xie, 2023). The description is dropped for 10%
of the training samples, so the same decoder also works unconditionally, as in classifier-free guidance (Ho and
Salimans, 2022). We focus on unconditional decoding; text conditioning nevertheless helps to guide pretraining.

**Objective.** Let **w** ∈ R _[𝑛]_ [×][256] be the tokens of one window, _𝑐_ the conditioning signals, _𝑞_ _𝜙_ ( **z** | **w** _, 𝑐_ ) the encoder
posterior over latents **z** ∈ R _[𝑛]_ [×][128], and dec _𝜓_ the decoder. Theta minimizes

L( _𝜙, 𝜓_ ) = E **z** ∼ _𝑞𝜙_ ( **z** | **w** _,𝑐_ )

2
�� **w** ˜ - dec _𝜓_ ( **z** _, 𝑐_ )��2 [+] _[𝛽]_ [KL][(︁] _[𝑞]_ _[𝜙]_ [(] **[z]** [|] **[w]** _[, 𝑐]_ [) ∥N (] **[0]** _[,]_ **[ I]** [)][)︁] _[,]_ (1)

where **w** ˜ are the weights standardized by the statistics of their batch, similar to Falk et al. (2025b), which keeps
the loss on a comparable scale across batches, and _𝛽_ weights the KL term. We study the effect of the KL term
in Section 6.5.

**4** **Dataset:** **Quantity vs. Quality**

Hugging Face hosts more than 3.2 million models (our snapshot is from November 11, 2026). It is a remarkable
resource, with excellent models in every domain. As candidates we take the 934k models that store their
weights in safetensors with the parameter count in their metadata, the format that is fastest and most reliable to
read at this scale. We score every candidate with a quality metric (Section 4.2), screen the candidates for safety
and license (Section 4.3), and keep the top 50,000, balanced over four domains (Table 1).
