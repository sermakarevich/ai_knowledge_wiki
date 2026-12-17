# Theta: A Foundation Model of Neural Networks
Source: https://arxiv.org/pdf/2612.25075
Kind: pdf
Fetched: 2026-12-17T09:15:53.114092+00:00
Tool: pdfparse

## **Theta: A Foundation Model of Neural Networks**

Boris Knyazev [†] Urban Lutz [†] Damian Falk [†] David Jin [†] Aron Asefaw Léo Meynent

Moritz Grävinghoff Tobias Ettling Konstantinos Tzevelekakis Rico Städeli Damian Borth
### Weight Space Labs [∗]


†equal contribution          - correspondence: `[theta@weightspacelabs.ai](mailto:theta@weightspacelabs.ai)`


[https://weightspacelabs.ai/theta/](https://weightspacelabs.ai/theta/)


[https://github.com/weightspacelabs/theta](https://github.com/weightspacelabs/theta)


[https://huggingface.co/collections/weightspacelabs/theta](https://huggingface.co/collections/weightspacelabs/theta)


**Abstract**


Today’s neural networks learn from text, images, or code. We introduce Theta, a foundation model
that learns from neural networks themselves by encoding and decoding their weights directly.
Theta is a family of transformer autoencoders (200M, 1B, and 3B parameters), each pretrained
without labels on 170B weight tokens from 50,000 open-weight models, which we curate from a
pool of more than 3.2 million models on Hugging Face. It compresses the weights of an arbitrary
network 2× into a smooth, differentiable latent space and decodes latents back into functional
weights. Although Theta is only pretrained with a reconstruction objective, it shows several
capabilities out of the box: (i) _Embedding_, (ii) _Reconstruction and refinement_, and (iii) _Latent_
_optimization_ . Larger Theta models are better on most tasks, and at equal compute a larger model
helps more than more training tokens.



**(a) Embed**

training models in Theta-1B's latent space


text vision audio multimodal

**94% same-domain nearest neighbor**



**(b) Reconstruct and refine**

average of 6 vision networks, 2× compression



**(c) Train**

CIFAR-10 CNN, Theta-200M


|6% targe|t|Col3|Col4|
|---|---|---|---|
||**Theta's**<br>|** latents**<br>||
||~~**2.8× fe**~~|~~** er steps**~~|**Adam on**<br>**the weights**|
||**weigh**<br>**progr**|**t space**<br>**amming**||



0 2.5k 5k 7.5k 10k
training steps





80


60


40


20





![](../images/source-p1-1.png)













0
Theta-200M Theta-1B Theta-3B



70%


50%


30%


10%



![](../images/source-p1-2.png)

**Figure 1.** **Theta’s initial capabilities**, after pretraining with a reconstruction objective only. **(a) Embed:** the nearest
neighbor of a model in Theta’s latent space is from the same domain 94% of the time, over the training collection
(Section 6.1). **(b) Reconstruct and refine:** networks are compressed 2×, decoded, and refined with 10 gradient steps on
their latents, using no training data; the top-1 accuracy, averaged over six vision networks, improves with the size of Theta
(Sections 6.2 and 6.3). **(c) Train:** a small CIFAR-10 CNN trained by running Adam on Theta’s latents reaches 66% test
accuracy in 2.8× fewer steps than Adam on the weights, while weights written directly by an LLM agent (weight space
programming; Takehi et al., 2026a) plateau near 30% (Section 6.4).


∗BK is also affiliated with the Université de Montréal and Mila. DF, AA, LM, MG, TE, KT, RS, DB are also affiliated with the
University of St.Gallen.


1

**1** **Introduction**


AI models have always needed long and expensive pretraining, post-training, or fine-tuning to achieve best
performance (OpenAI, 2023; Grattafiori et al., 2024; Guo et al., 2025; Esser et al., 2024; Siméoni et al., 2025;
Team Wan et al., 2025; Black et al., 2025; Abramson et al., 2024; Price et al., 2025). What if we could simply
edit or generate the weights of a neural network model?


The idea that one network can produce or modify the weights of another goes back to the fast weight programmers
(Schmidhuber, 1991, 1992). Over time, these ideas and, more broadly, the question of what can be learned from
neural network weights and how, converged into a research area called _Weight Space Learning_ (Schürholt et al.,
2025a; Ioannou et al., 2026; Hopkins et al., 2026) and (Han et al., 2026; Wang et al., 2026; Ettling et al., 2026).


In parallel, frontier large language models (LLMs) have improved their capabilities to a much wider range
of tasks (Anthropic, 2026; OpenAI, 2026). Takehi et al. (2026a) revisited the idea of editing, evaluating,
and reasoning about neural network weights by directly leveraging these capabilities, calling it _Weight Space_
_Programming_ . For example, recent LLMs can identify which game a reinforcement learning policy was
trained on from its raw weights, repair a broken car-driving policy by editing its weights, and synthesize small
game-playing policies from scratch. However, an LLM agent reads weights as text, at about two tokens per
weight: repairing the 172k-weight car policy took 355k input tokens in a single turn, and one editing session
on a 0.8B-parameter language model accumulated 1.5M tokens (Takehi et al., 2026b). Reading every weight
of even a small language model would take hundreds of millions to billions of tokens of a frontier model, far
more than ordinary fine-tuning costs (Section A; Grävinghoff et al., 2026). Tooling such as Python can reduce
the token budget, but in its current state weight space programming does not scale. Rather than using a general
LLM with off-the-shelf tools, a model designed to treat _weights as a data modality_ could change how neural
networks are trained, adapted, or even used at inference. Yet no such model existed at scale.


We introduce **Theta**, a foundation model of neural networks. Theta is a family of transformer autoencoders
with 200M, 1B, and 3B parameters, each pretrained on 50,000 open-weight models, curated from more than
3.2 million models on Hugging Face. It compresses arbitrary models into a compact latent space in which
networks can be read and optimized, and potentially edited and generated. Stable Diffusion (Rombach et al.,
2022) and FLUX (Black Forest Labs, 2024) do not generate or edit pixels directly: they work in the latent
space of an autoencoder, where a small move changes the image in a meaningful way. Theta offers such a
latent space for neural networks, and a network can be moved through it with gradients, in seconds, on one
GPU. Like the first pretrained language models, such as GPT-1 (Radford et al., 2018), Theta is only _pretrained_,
with a single unsupervised objective; we expect post-training and fine-tuning for specific tasks to build on it.


Theta’s most direct predecessors are a weight-space autoencoder, SANE (Schürholt et al., 2024), and its
successor (Falk et al., 2025b), trained on heterogeneous models collected from public hubs (Hugging Face)
instead of lab-made model zoos, an important stepping stone for Theta. Theta takes the idea to large-scale
pretraining on 50,000 models from most domains and up to 3B parameters, and adds a variational latent space
and text conditioning. Summarizing, we present the following **contributions** :


 - **Model.** We present Theta, a family of transformer autoencoders of neural network weights with a simple
neuron-wise tokenization, a variational bottleneck with 2× compression, and LAPE, a language-augmented
positional embedding (Section 3).

 - **Data.** We curate 50,000 models (about 170B weight tokens) from more than 3.2M Hugging Face repositories
with a quality score built from metadata signals, as well as safety and license screens (Section 4).

 - **Scale.** We pretrain Theta-200M, Theta-1B, and Theta-3B on the full collection and study how model size
and training tokens affect downstream behavior (Sections 5 and 6).

 - **Capabilities without task-specific training (Figure 1).** Theta’s latent space organizes models by domain
and model family (Section 6.1); Theta reconstructs unseen networks, and a few gradient steps on the latents
recover much of the remaining accuracy (Sections 6.2 and 6.3); and optimizing a network through Theta’s
frozen decoder trains it in fewer steps than Adam on the weights, comparing favorably with NiNo (Knyazev
et al., 2025), a model trained specifically to accelerate optimization (Section 6.4).

 - **Release.** We release the three models, code examples, and the model zoos used for evaluation [1] .


[1https://github.com/weightspacelabs/theta](https://github.com/weightspacelabs/theta)


2

**2** **Related Work**


**Weight space learning.** Weight space learning studies what can be learned from neural network weights
and how (Han et al., 2026; Wang et al., 2026). Milestones include predicting a network’s accuracy from its
weights (Unterthiner et al., 2020; Schürholt et al., 2021), generating weights with hypernetworks and generative
models (Knyazev et al., 2021, 2023; Schürholt et al., 2022a; Peebles et al., 2022; Wang et al., 2024; Khan
et al., 2025; Liang et al., 2025; Soro et al., 2025a,b), symmetry-aware architectures for weights (Navon et al.,
2023; Zhou et al., 2023; Kofinas et al., 2024; Lim et al., 2024; Shamsian et al., 2024; Putterman et al., 2025;
Wolanowsky et al., 2026), datasets of model zoos (Schürholt et al., 2022b, 2025b; Horwitz et al., 2025a),
scaling weight-space architectures to larger and more diverse models (Schürholt et al., 2024; Falk et al., 2025a;
Wang et al., 2025), learning from models in the wild (Falk et al., 2025b; Hanna et al., 2026), aligning weights
with the data they were trained on (Asefaw et al., 2026), and, recently, diffusion over humanoid robot policies
(Cheng et al., 2026). Several methods encode weights into a latent space, deterministic or variational, and
generate new weights from it (Schürholt et al., 2021, 2022a, 2024; Wang et al., 2024; Soro et al., 2025b; Huang
et al., 2025). The field is now working toward shared benchmarks (Ettling et al., 2026) and toward charting the
millions of public models as one connected atlas (Horwitz et al., 2025b). Theta follows the autoencoding line
of SANE (Schürholt et al., 2024) and of Falk et al. (2025b) and scales it by more than an order of magnitude in
the number, size, and diversity of training models, as well as in the autoencoder size.


**Networks** **that** **program,** **generate,** **and** **compress** **other** **networks.** The idea that one neural network
can produce or change the weights of another is more than three decades old. In fast weight programmers
(Schmidhuber, 1991, 1992, 1993a), a slow network learns by gradient descent to program rapid changes of the
fast weights of a second network; Transformers with linearized self-attention are formally equivalent to them
(Schlag et al., 2021; Schmidhuber, 2021), and recurrent variants go further (Irie et al., 2021). Self-referential
weight matrices, which read and rewrite _their_ _own_ weights (Schmidhuber, 1993b; Irie et al., 2022), build
on early work on meta-learning (Schmidhuber, 1987). A related body of work searches for networks in a
_compressed_ description of their weights, such as short programs or a few frequency-domain coefficients
(Schmidhuber, 1997; Koutník et al., 2010, 2013). More recently, hypernetworks generate weights with one
forward pass (Ha et al., 2017; Zhang et al., 2019; Knyazev et al., 2021, 2023; Faccio et al., 2023). Theta
follows this direction: its decoder outputs the weights of other networks, and latent optimization (Section 6.4)
is a search in a compressed weight space, one that is neither hand-designed nor meta-learned for one task
family but learned without labels from 50,000 heterogeneous public models.


**LLMs that read and write weights.** Weight space programming (Takehi et al., 2026a) uses a general-purpose
LLM agent to read weights written out as text and to edit them by reasoning. This requires no weight-specific
model, but each edit is a discrete guess, and the cost grows with about two LLM tokens per weight (Section A).
Theta is complementary: a specialized, differentiable tool that an agent, or an agent-based optimizer (Bai et al.,
2026), can call. We compare Theta to weight space programming on a small CNN in Section 6.4.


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



**The Hub keeps growing, and its models keep getting bigger.**
The number of new models per year is leveling off: 1.10M in
2025, and about 1.13M projected for 2026 (Figure 13 in the
appendix). The weights they contain are growing significantly
faster. In tokens of 256 weights, uploads went from 0.4 trillion
(T) in 2023 to 3.3T in 2024, 7.5T in 2025, and about 20T
projected for 2026: more than doubling every year (Figure 5).
The median model with safetensors weights grew from 125M
parameters in 2022 to 1.5B in 2026, and half of these models
have at least 1B parameters. The Hub is also a rich family
tree: 29% of all models declare a parent model (11.5% finetunes, 10.4% adapters, 6.3% quantized copies, 0.5% merges),
a structure that makes it possible to chart the world’s models
as one connected atlas (Horwitz et al., 2025b).





![](../images/source-p6-1.png)





2022 2023 2024 2025 2026*
125M 184M 568M 878M 1.54B


**Figure** **5.** **Weight** **tokens** **uploaded** **to** **the** **Hug-**
**ging Face Hub per year** (256 weights each), for the
models whose safetensors weights declare a parameter count; below each year, the median model size.
∗2026 covers January to November 11; the dashed
outline projects it to the end of the year.



**Table 1.** **From 3.2 million uploads to 50,000 curated training models.** Models remaining after each step.


Step Criterion Models Share of previous step


On Hugging Face all model repositories 3,230,084 Safetensors weights parameter count in the file metadata 933,618 29%
Under 3B parameters up to the size of Qwen2.5-3B 599,897 64%
Curated training set top-scored, screened, four balanced sub-collections 50,000 8.3%


6

text-generation
image-classification



text-to-image
image-text-to-text
automatic-speech-recognition



text-classification
sentence-similarity
token-classification

fill-mask
feature-extraction
audio-classification



translation
object-detection
reinforcement-learning
image-feature-extraction



![](../images/source-p7-1.png)



text-to-speech
time-series-forecasting





text-to-audio
image-to-text
question-answering







0 2,000 4,000 6,000 8,000 10,000 12,000
models in the training collection


**Figure 6.** **What the training models do.** Models per pipeline task, top 20 of 58 tags, by sub-collection. Another 38 tasks,
from depth estimation to graph machine learning, are not shown, and 4,316 models in “other” have no pipeline tag (mostly
T5, Llama, and OLMo checkpoints whose tag is missing from the model card).


**Composition.** The curated collection totals about 170B weight tokens [2] and spans four sub-collections: text
(20,000 models), vision (15,000), vision-language (VLM; 5,000), and “other” (10,000), which covers speech,
audio, reinforcement learning policies, time series, and more. Every model appears generally once, and every
sub-collection is limited to models of up to about 3B parameters (a few larger models still make it into the
collection because of wrong metadata). The collection covers 55 of the 57 official Hugging Face pipeline tasks.
Text generation and image classification dominate, as they do on the Hub, but the long tail is broad (Figure 6).


**4.1** **Model sizes**


The models range from 3.6 thousand to tens of billions of parameters, with a median of 282M. Compared with
the Hub, our collection leaves out the 7B–70B LLM checkpoints, which are well represented on the Hub but
beyond the sizes we target for the first model, and covers the range up to a few billion parameters more evenly
(Figure 14a). Within the collection, vision is the most bimodally distributed domain (Figure 14b): its median
of 86M parameters sits at the bottom of an interquartile range that reaches 2.6B, because most image classifiers
are small, while the diffusion models (about a third of the vision set) sit in the billions. Figure 14 and the
statistics per sub-collection (Table 7) are in Section B.


**4.2** **Curation and scoring**


Not every uploaded model is equally valuable for learning, so we curate the collection. Each candidate model
gets a quality score that averages four equally weighted categories, built from eleven signals:


 - **Popularity:** all-time downloads, likes, and trending score.

 - **Originality:** how distinctive the model card is (template cards score lower) and whether it links to an arXiv
paper.

 - **Influence:** how many models derive from it, and whether it is a base model.

 - **Documentation:** reported evaluation results and core metadata (library, task, datasets, architecture).


We also leave out duplicate re-uploads, quantized checkpoints, models from libraries we cannot read yet,


2Token count = total weights / 256. Using the mean number of parameters per model in each sub-collection: (20k text × 701M +
15k vision × 1 _._ 21B + 5k VLM × 837M + 10k other × 640M)/256 ≈ 42 _._ 8T/256 ≈ 167B tokens.


7

1.0


0.9


0.8


0.7


0.6


0.5


0.4


0.3



|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|Col16|Col17|Col18|Col19|Col20|Col21|Col22|Col23|Col24|Col25|Col26|Col27|Col28|Col29|Col30|Col31|Col32|Col33|Col34|Col35|Col36|Col37|Col38|Col39|Col40|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
||||<br>|5<br>|h<br>|7<br>|t<br>|<br>|e<br>|c<br>|n<br>|il<br>|<br>|||||||||||||||||||||||||||
|||||e|di|an|s|o|re|p|r|si|e|bi|n|||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||


10K 100K 1M 10M 100M 1B 10B
parameters per model (log scale)



1,000


100


10


1



**Figure 7.** **The quality score barely depends on model size.** Overall quality score against the number of parameters for all
50,000 models. Shade: number of models per cell; line: median score per size bin; band: 25th–75th percentile.


and checkpoints above 200 GB. Among the selected models, the quality score barely depends on model size
(Figure 7).


**Why not mostly small models?** The networks we currently evaluate on are small: CNNs with about 15k
weights, and ResNets and ViT-S with 11–26M. More training models of that size would bring the collection
closer to this target distribution. On the Hub, though, most models and most of the activity are at larger sizes
(Figure 14a), where the community builds and shares its strongest models. To reach 50,000 high-quality
models across all domains, we therefore also include larger ones, up to about 3B parameters. More models
also mean more diversity: more architectures, tasks, and domains for Theta to learn from.


**4.3** **Safety and license screening**


A model pretrained on public weights may inherit the properties of those weights, so in addition to the quality
score we screen the collection on two further axes.


**Safety.** We use an LLM, Qwen3-235B-A22B-Instruct-2507 (Yang et al., 2025), to read the model card
(README) of each candidate and to flag repositories whose stated purpose or content is unsafe, and we
remove the flagged repositories from the pool. The screen is based on what a repository declares about itself,
so it complements, rather than replaces, the provenance signals of the quality score.


**Licenses.** We keep only repositories with commercially friendly licenses and exclude those under noncommercial or otherwise restrictive terms, for example all Creative Commons NonCommercial (CC BY-NC)
variants. Permissive licenses dominate the resulting collection: Apache-2.0 (35.8% of the 50,000 models)
and MIT (13.0%) are the two most common license tags. Restricting the collection in this way costs some
coverage, but it aligns the released Theta models with the intentions of the model providers.


**4.4** **Effect of curation**


Curation also saves storage. The 50,000 curated models make up about 170B tokens of 256 weights, roughly
90 TB in float16 or 175 TB in float32, the two formats most checkpoints are stored in. All ∼600k models under
3B parameters with safetensors weights add up to about 1.3T tokens, 0.7–1.4 PB: roughly 8× more to store
and stream. In our preliminary benchmarks, pretraining on the curated collection gave better or comparable
performance to pretraining on our uncurated collection.


8

**Table 2.** **Architecture, optimization, and cost of the three released models.** Compute is estimated analytically and
throughput is a lower bound (Section C.1). For reference, GPT-2 with 1.5B parameters (Radford et al., 2019) is estimated
to have used 1 _._ 9 × 10 [21] FLOPs for training, assuming about 210B training tokens (Epoch AI, 2026).


Theta-200M Theta-1B Theta-3B


Parameters ( _𝑁_ ) 0.20B 0.91B 3.17B
Hidden size 1,024 1,536 3,072
Layers (encoder + decoder) 8 + 8 16 + 16 14 + 14
Attention heads (dimension 128) 8 12 24
Token size / latent size per token 256 / 128 256 / 128 256 / 128
Window × global batch 2,048 × 1,024 2,048 × 1,024 2,048 × 1,024


Muon learning rate (matrix parameters) 2 × 10 [−][3] 2 × 10 [−][3] 2 × 10 [−][3]

AdamW learning rate (other parameters) 3 × 10 [−][4] 2 × 10 [−][4] 1 × 10 [−][4]

KL weight _𝛽_ 2 × 10 [−][4] 3 × 10 [−][4] 6 × 10 [−][4]

Precision bf16 bf16 fp8


Pretraining tokens ( _𝐷_ ) 170B 170B 170B
Tokens per parameter ( _𝐷_ / _𝑁_ ) 839 184 53
Wall-clock time (8× H100) 31 h 107 h 227 h
GPU-hours 248 856 1,819
Compute (FLOPs) 2 _._ 7 × 10 [20] 1 _._ 1 × 10 [21] 3 _._ 5 × 10 [21]

Throughput per GPU (TFLOP/s) 303 362 542
Final loss 0.328 0.236 0.165


**5** **Scaling and Pretraining**


Along with Theta-3B, we release two smaller models, Theta-200M and Theta-1B [3], each pretrained on the full
collection (Table 2). Section 6 compares all three backbones.


**Pretraining details.** Every run consists of 80,000 steps of 1,024 windows × 2,048 tokens, which is 168B
tokens: about one pass over the full collection (≈170B tokens).


 - **Optimizer:** Muon (Jordan et al., 2024) (learning rate 2×10 [−][3] ) for weight matrices and AdamW (Loshchilov
and Hutter, 2019) for everything else, with weight decay 0.1, cosine decay, and 2,000 warm-up steps.

 - **Batch:** a global batch of 1,024 windows (2.1M tokens), with a window of 2,048 tokens.

 - **Objective:** Equation (1) with _𝛽_ = 2 × 10 [−][4] / 3 × 10 [−][4] / 6 × 10 [−][4] for Theta-200M / 1B / 3B, ramped linearly
over the first 20k steps.

 - **Hardware:** each run uses a single node of 8× H100 (80 GB); the 3B backbone trains in fp8.


**Why we plot the training loss.** Theta trains in the _infinite-data regime_ : 170B tokens is about one pass over
the collection, so almost every window is new when the model sees it. Its training loss therefore behaves like a
held-out loss. It is also logged every 50 steps and is much less noisy than our periodic validation runs. At
the end, the loss decreases with model size, from 0.328 for Theta-200M to 0.236 for Theta-1B and 0.165 for
Theta-3B (Figure 8).


**A longer run for the small model.** To separate the effect of model size ( _𝑁_ ) from that of pretraining tokens
( _𝐷_ ), we also train Theta-200M on a 4× longer schedule (320k steps, about 670B tokens). This run uses
1 _._ 08 × 10 [21] FLOPs, about as much as Theta-1B (1 _._ 11 × 10 [21] ). Its final loss (0.236) is level with that of
Theta-1B, but it has seen the collection about four times, so its training loss no longer stands in for a held-out
loss. We compare it with the released models on downstream tasks in Section 6.3.


[3https://huggingface.co/collections/weightspacelabs/theta](https://huggingface.co/collections/weightspacelabs/theta)


9

1


0.7


0.5


0.3


0.2


0.15


|(a) Pretraining loss vs. steps|Col2|Theta-200M|
|---|---|---|
|||Theta-200M, 4× longer<br>Theta-1B<br>|
|||~~Theta-3B~~|
||||
||||
||||


|(b) Pretraining loss vs. comput|e|Col3|
|---|---|---|
||||
||||
||||
||||
||||



1k 10k 80k 320k
steps (log scale)





10 [19] 10 [20] 10 [21] 10 [22]

compute, FLOPs (log scale)





1


0.7


0.5


0.3


0.2


0.15





**Figure 8.** **Pretraining Theta-200M, 1B, and 3B.** Reconstruction loss (running median) against steps (left) and against
compute (right), on log scales; the final loss of each run is printed at its end. Dashed red: Theta-200M trained four times as
long (320k steps), with about the compute of Theta-1B.


**6** **Experiments**


Evaluation in weight space learning is still fragmented, with almost every paper using its own models, tasks,
and metrics (Ettling et al., 2026). We therefore evaluate Theta on standard, publicly available networks, such as
ImageNet classifiers (Deng et al., 2009), but also on unseen networks from the zoo of Schürholt et al. (2022b)
and our own vision and language model zoos that we release for reproducibility [4] . Unless stated otherwise, we
compare Theta-200M, Theta-1B, and Theta-3B at the end of pretraining (80k steps); all three are cVAEs and
are used without a text description, i.e., unconditionally. Detailed setups are in Section D.


**6.1** **Embedding models**


Theta’s encoder turns any network into latent embeddings, one per weight token. Their mean is a single
128-dimensional vector per model: a compact fingerprint that can be compared, searched, and clustered,
regardless of the architecture. We embed the models of the training collection and project the vectors to 2D
with t-SNE (van der Maaten and Hinton, 2008) (Figure 9). No labels are used for either the embedding or the
projection. Inspired by the Model Atlas (Horwitz et al., 2025b), this provides a latent space visualization of all
models used for training.


**Without labels, the latent space sorts the collection by what the models do.** We use every model as a
query and check whether its nearest other model (exact search with cosine distance on the pooled vectors, not
on the 2D t-SNE map) has the same label (Table 3). In Theta-3B’s latent space, the nearest neighbor shares the
query’s domain 94.3% of the time and its model family 90.9% of the time, against 89.5% and 86.0% for the
mean of the model’s raw weight tokens. Chance is about 40% for the domain and below 1% for the model
family, one of about 1,800. The raw tokens already score high because fine-tunes of the same base model sit
next to each other in any space; Theta’s latent space adds a few points on top without being trained for that,
while also compressing the model further, which suggests that the learned space is useful.


**6.2** **Reconstruction**


Can a model survive a round trip through Theta? We slice a trained neural network into _𝑛_ = 2 _,_ 048-token
windows, encode every window, decode it back with no text description, and evaluate the decoded network as it
is, on the test set of the original network. The latents are a 2× compression of the weights. For networks with
BatchNorm (Ioffe and Szegedy, 2015) we recompute the BatchNorm statistics on a few unlabeled batches of


[4https://huggingface.co/collections/weightspacelabs/eval-model-zoos](https://huggingface.co/collections/weightspacelabs/eval-model-zoos)


10

text 24,653
vision 19,308
audio 4,043



![](../images/source-p11-1.png)

multimodal 245
tabular 13
untyped 1,738



![](../images/source-p11-2.png)

whisper 1,903
vision enc.-dec. 1,594
qwen3 1,588
other / none 32,116



vit 3,947
llama 3,233
bert 2,843
qwen2 2,502



20M 100M 1B 3.1B


parameters per model (log scale)



![](../images/source-p11-3.png)

**Figure 9.** **The training models in Theta’s latent space.** One dot per model: the mean of its Theta-1B latents, projected to
2D with t-SNE (cosine distance). The same map is colored by domain, by model family (the seven most common ones),
and by the number of parameters (log scale); the legends give the number of models per group. The domain comes from
each model’s Hugging Face metadata (e.g., model’s architecture class), which is slightly different from the four curation
sub-collections of Section 4.


**Table 3.** **Nearest-neighbor agreement (%)** over the training collection: how often the nearest other model has the same
domain (six values) or model family (the Hugging Face config `model_type`, about 1,800 values) as the query. One vector
per model: the mean of its raw 256-weight tokens, or the mean of its 128-dimensional Theta latents.


Representation Dimensions Same domain Same model family


Chance        - ≈40 _<_ 1
Raw weight tokens (mean) 256 89.5 86.0
Theta-200M latents (mean) 128 93.7 90.8
Theta-1B latents (mean) 128 94.0 90.7
Theta-3B latents (mean) 128 **94.3** **90.9**


images. Without this step, small weight errors shift the activation statistics and accuracy collapses to chance,
even when the weights themselves are reconstructed closely.


**Networks.** We evaluate Theta on six vision networks with three architectures (He et al., 2016; Dosovitskiy
et al., 2021). Two come from the model zoos of Schürholt et al. (2022b) (ResNet-18 on CIFAR-10 and
CIFAR-100); one we trained and collected ourselves (ViT-S on CIFAR-10). These zoos are not part of Theta’s
training collection, so Theta has never seen these networks; we mark them “unseen”. The other three are public
ImageNet classifiers: a ResNet-18, a ResNet-50, and a ViT-S (torchvision and timm weights), which may well
be in the training collection. Theta should reconstruct seen and unseen networks about equally well: it trains in
the infinite-data regime and sees each model about once (Section 5), so it cannot memorize individual models.
We also evaluate a small GPT-2-style language model (6 layers, width 128, 7.75M parameters) that we trained on
LM1B (Chelba et al., 2014), following the language model setup of NiNo (Knyazev et al., 2025) but with Muon
(Jordan et al., 2024); it is released as our language model zoo, which is also not part of Theta’s training collection.


**A larger Theta reconstructs better.** From the encoder latents alone, the decoded networks reach 37.9% →
47.7% → 55.0% top-1 accuracy on average with Theta-200M, 1B, and 3B, against 77.7% for the originals
(Table 4). Accuracy rises with size on 5 of the 6 networks. The gain is largest on ImageNet ResNet-50: 16.2%
→ 35.8% → 60.4% top-1 (original 76.3%). ImageNet ViT-S is not recovered from the encoder latents by any
size, but refinement, discussed next, changes that.


11

**Table 4.** **Reconstruction and latent refinement.** Top-1 accuracy (%) of the network decoded from the encoder latents
(“enc.”) and after 10 refinement steps on the latents (“+10”); last row: next-token loss, where lower is better (a uniform
guess over the vocabulary scores 10.8). “Unseen” networks come from the model zoos of Schürholt et al. (2022b) and from
our own vision and language model zoos, and are not in Theta’s training collection. Single runs. Best result per row and
setting in bold.


Theta-200M Theta-1B Theta-3B


Network Dataset Original enc. +10 enc. +10 enc. +10


ResNet-18 CIFAR-10 (unseen) 86.3 79.0 80.6 82.0 82.7 **83.0** **84.4**
ResNet-18 CIFAR-100 (unseen) 69.6 59.1 63.2 58.2 **65.9** **60.3** 65.4
ViT-S CIFAR-10 (unseen) 85.1 39.2 60.9 64.1 74.7 **73.3** **81.8**
ResNet-18 ImageNet 69.7 34.0 42.6 45.8 54.1 **52.3** **62.4**
ResNet-50 ImageNet 76.3 16.2 19.9 35.8 52.7 **60.4** **67.4**
ViT-S ImageNet 79.4 0.1 0.1 0.3 0.6 **0.8** **30.6**


Average over the six networks 77.7 37.9 44.6 47.7 55.1 **55.0** **65.3**


GPT-2 (6 layers × 128) LM1B (unseen; ↓) 4.75 7.69 6.28 7.55 6.21 **6.49** **5.75**


**Reconstructing** **all** **50,000** **training** **models.** We also encode and decode every model of the training
collection and measure how close the decoded weights are to the originals ( _𝑅_ [2] per model). With Theta-3B, the
median model is reconstructed with _𝑅_ [2] = 0 _._ 87, and 80% of the models lie between 0.68 and 0.95. Vision
reconstructs best (0.91), followed by text and audio (0.86). The smaller models are somewhat worse (median
_𝑅_ [2] of 0.80 with Theta-1B and 0.70 with Theta-200M), and text gains the most from size. With Theta-3B, 682
models fall below zero, mostly time-series models (TimesFM) and Florence-2 models. We leave a functional
analysis of other domains to future studies.


**6.3** **Latent refinement**


The encoder’s latents are a starting point, not the final result. Theta’s decoder is differentiable, so we can
optimize the latents of a single network until the decoded weights match the original weights more closely.
Given the tokens **w** of a network and its encoder latents **z** 0 = enc( **w** ), we run Adam (Kingma and Ba, 2015) on
the latents through the _frozen_ decoder,



**z** _[★]_ = arg min

**z**



2
�� **w** - dec( **z** )��2 _[,]_ **z** initialized at **z** 0 _,_ (2)



with the squared weight error normalized per window. This _latent refinement_ uses only the original weights:
no data from the original model’s training, and Theta’s parameters stay frozen. The refined latents are still a
2× compression of the network. Ten optimization steps already give a large part of the gain, so 10 steps is our
default; Figure 10 also shows how far 50 and 200 steps go. As before, ResNets get their BatchNorm statistics
re-estimated on unlabeled images.


**Ten** **steps** **recover** **much** **of** **the** **accuracy,** **and** **a** **larger** **Theta** **model** **recovers** **more.** With Theta-3B,
ImageNet ResNet-50 goes from 60.4% to 67.4% top-1 after 10 steps (original 76.3%). Averaged over the six
networks, 10 steps reach 44.6% → 55.1% → 65.3% top-1 for Theta-200M, 1B, and 3B (originals 77.7%).
ImageNet ViT-S shows the biggest effect of size: it stays out of reach for Theta-200M (0.1%) and Theta-1B
(0.6%), while Theta-3B brings it to 30.6% in 10 steps. A larger Theta also needs fewer steps (Figure 10).


**Theta generalizes to other domains, too.** The same refinement works on the small GPT-2-style language
model from our own language model zoo, which Theta has also never seen (last row of Table 4). Ten refinement
steps bring its next-token loss from 6.5–7.7 with the encoder latents to 5.8–6.3, toward the original 4.75; a
uniform guess over the vocabulary scores 10.8. Here too the larger Theta is better, most clearly Theta-3B.


**Model size (** _𝑁_ **) or pretraining tokens (** _𝐷_ **)?** The dashed red curves in Figure 10 are the Theta-200M trained
four times as long (Section 5), which used about as much compute as Theta-1B. This longer run is better than
the 80k-step Theta-200M at every step count (52.3% against 44.6% after 10 steps), but stays below Theta-1B


12

**(b) Small GPT-2 on LM1B (lower is better)**



80


70


60


50


40


30


20





9


8


7


6


5


|(a) Six vision|n networks, ave|originals 77.7% erage top-1 (higher is bette|er)|
|---|---|---|---|
|||~~originals 77.7%~~||
|||||
|||||
|||||
|||||
||refnement ste<br>Theta-3B|ps:<br>0<br>10<br>50<br>200<br>**55.0 65.3 68.5 69.8**||
||Theta-1B<br>Theta-200M,<br>|<br>47.7 55.1 59.9 62.8<br> 4× longer 40.2 52.3 58.3 60.8<br>||
||~~Theta-200M~~|~~37.9 44.6 51.2 56.~~||


|Col1|refni ement ste<br>Theta-3B<br>Theta-1B|ps: 0 10 50 200<br>6.49 5.75 5.25 5.19<br>7.55 6.21 5.65 5.60|Col4|
|---|---|---|---|
||Theta-200M,<br>Theta-200M|<br> 4× longer 8.52 6.58 6.11 5.73<br>7.69 6.28 5.94 5.68||
|||||
|||||
|||||
|||~~original 4.75~~||



0
(encoder)



10 50 200


refinement steps (square-root scale)



0
(encoder)



10 50 200


refinement steps (square-root scale)



**Figure 10.** **More refinement steps, closer to the original.** Left: top-1 accuracy averaged over the six vision networks of
Table 4 against the number of refinement steps (0 = encoder latents; square-root scale). Right: next-token loss of the small
GPT-2 (unseen), where lower is better. Dashed red curves: Theta-200M trained four times as long (320k steps), with about
the compute of Theta-1B. Dashed horizontal lines: the original networks.


(55.1%) at about the same compute, and on the small GPT-2 it is slightly worse than the 80k-step Theta-200M
(loss 6.58 against 6.28 after 10 steps). At equal compute, the budget is better spent on a larger Theta than on
more tokens, in line with the scaling laws of language models (Kaplan et al., 2020; Hoffmann et al., 2022). All
our runs see many more tokens per parameter ( _𝐷_ / _𝑁_ of 53 for Theta-3B, 184 for Theta-1B, 839 for Theta-200M,
and 3,355 for the longer run) than the roughly 20 that Hoffmann et al. (2022) found compute-optimal for
language models. This further suggests that Theta should be scaled up more in model size than in token count.


**6.4** **Latent optimization**


Refinement optimizes latents to match known weights. We can also optimize them for a task: train a network by
running Adam on Theta’s latents of that network instead of on its weights, with the task’s own loss _ℓ_ . Starting
from a standard random initialization **w** 0 with latents **z** 0 = enc( **w** 0), the weights are parametrized as


**w** ( **z** ) = **w** 0 + dec( **z** ) − dec( **z** 0) _,_ min _ℓ_ [(︁] **w** ( **z** ) [)︁] _,_ (3)

**z**


so training starts exactly at the usual initialization **w** 0. Theta stays frozen, and it was never trained to optimize
models.


**S** √ **hell constraint.** Theta’s prior is a unit Gaussian in 128 dimensions, so the expected norm of a latent token is

128 ≈ 11 _._ 3, and the encoded tokens of both randomly initialized and trained networks lie close to this shell.
Plain latent optimization drifts away from it: on the CNN below, the token norm roughly doubles within 5,000
steps. Inspired by WeightCLIP (Asefaw et al., 2026), which constrains refined latents to a hyperspherical shell,
we add a _shell constraint_ : every latent token is held at the prior norm for the first 1,500 steps, after which the
latents are free and only the decoder’s input is rescaled to that norm. We report results both without it (“plain”)
and with it.


**Tasks and baselines.** We use three small tasks (details in Section D.3): the CIFAR-10 CNN of NiNo (Knyazev
et al., 2025) (C10-16; 14,666 weights; target 66% test accuracy), a tiny ViT on CIFAR-10 (108,554 weights),
and a small MLP on the Higgs tabular task (Baldi et al., 2014) (6,146 weights). The metric is the first training
step at which the test accuracy reaches the target, as a median over 10 random initializations, and the speedup
is the ratio of the reference Adam’s steps to the method’s steps. We compare with: (i) _Adam on the weights_,
at the learning rate published for the task where one exists (0.003 on the CNN, NiNo’s setup) and at a rate
and schedule tuned on separate seeds; (ii) _NiNo_ (Knyazev et al., 2025), a learned model that periodically
nowcasts the weights from their recent trajectory and that was trained for this kind of task; we run its published


13

**(b) First-layer filters at the end of the run**



70%


50%


30%


10%



**(a) Test accuracy during training, one seed**

|rget 66%|Col2|Col3|Col4|Col5|Col6|Col7|
|---|---|---|---|---|---|---|
|||~~**Theta:**~~|~~**,674 steps**~~||||
||||<br>**Adam: 7**|**,582 steps**|||
||||**LLM: 31.**|** 8% at best**|||



0 2k 4k 6k 8k 10k
training steps



![](../images/source-p14-1.png)

![](../images/source-p14-2.png)

![](../images/source-p14-3.png)

16 filters, 3×3 pixels, RGB; mid-gray = 0



**Adam on**


70.8%



**Adam on**


67.1%



**Weight space**


29.1% test acc.



**Figure 11.** **Training in Theta’s latent space, compared with Adam on the weights and with weights written by an**
**LLM.** The same small CNN on CIFAR-10, from the same random initialization (one seed). Left: test accuracy during
training for Adam on the weights, for Adam on Theta’s latents decoded by the frozen Theta-200M (with the shell constraint),
and for weight space programming (Takehi et al., 2026a), where an LLM agent writes every weight itself (six recorded
versions, drawn one per 2,000 steps). Right: the 16 filters of the first convolutional layer at the end of the run (3 × 3 pixels,
RGB; mid-gray is zero), with the test accuracy at that point (best so far for the two trained networks; the LLM’s last version
scores 29.1%, its best one 31.8%). Over 10 seeds, the latent run reaches 66% test accuracy in 2.8× fewer steps than Adam
(median 2,822 against 7,934).


**Table 5.** **Latent optimization:** **steps to reach the target test accuracy** (median of 10 seeds; lower is better) and, in parentheses, the speedup over the reference Adam of each task, marked with _[★]_ : Adam at the published rate on the CNN (NiNo’s
setup) and tuned Adam on the other two tasks. The last column is the geometric mean of the three speedups. NiNo runs
outside its published scope on the ViT (Section D.3). We compare steps, not time (Section 7). Best result per column in bold.


Method CIFAR-10 CNN Tiny ViT Higgs MLP Geo. mean


_Optimization in weight space_
Adam, published rate (0.003) 7,934 _[★]_ (1.00×) - - Adam, tuned 5,804 (1.37×) 3,060 _[★]_ (1.00×) 1,730 _[★]_ (1.00×) 1.11×
NiNo (Knyazev et al., 2025) on tuned Adam 3,542 (2.24×) 3,200 (0.96×) 1,450 (1.19×) 1.37×


_Latent optimization, plain_
Random decoder 5,656 (1.40×) 3,230 (0.95×) 2,070 (0.84×) 1.04×
Theta-200M 3,534 (2.25×) 2,860 (1.07×) 1,780 (0.97×) 1.33×
Theta-1B 5,037 (1.58×) 3,150 (0.97×) 1,430 (1.21×) 1.23×
Theta-3B 3,766 (2.11×) **2,540** ( **1.20** ×) 1,400 (1.24×) 1.46×


_Latent optimization with the shell constraint_
Theta-200M **2,822** ( **2.81** ×) 2,650 (1.15×) 1,420 (1.22×) **1.58** ×
Theta-1B 4,614 (1.72×) 2,970 (1.03×) 1,320 (1.31×) 1.32×
Theta-3B 3,534 (2.25×) 2,690 (1.14×) **1,280** ( **1.35** ×) 1.51×


checkpoint with its own code on top of tuned Adam; (iii) a _random decoder_, where Theta’s decoder is replaced
by one fixed random 128 × 256 matrix **R** shared by every token, **w** = **w** 0 + **zR**, with everything else as for
plain latent optimization.


**Theta trains the CNN in fewer steps than Adam and NiNo.** On the small CIFAR-10 CNN, plain latent
optimization with Theta-200M reaches 66% test accuracy in 3,534 steps, 2.2× fewer than Adam at the published
rate (7,934), and the shell constraint brings it to 2,822 steps, **2.8** × **fewer** (Figure 11 and Table 5). Theta-3B
is close behind (2.1× plain, 2.2× with the shell). The gain is not an artifact of an untuned baseline: Adam
at its tuned rate of 0.006 still needs 5,804 steps, so Theta-200M with the shell constraint is 2.1× faster than
tuned Adam, and a cosine decay does not help Adam on this task (Section D.3). NiNo, which was trained on
optimization trajectories for this kind of task, reaches the target in 3,542 steps on top of tuned Adam (3,854 at


14

the published rate). Plain latent optimization with Theta-200M is thus level with NiNo (3,534 steps), and with
the shell constraint it is faster than NiNo on 9 of the 10 seeds (by a median of 932 steps per seed).


**The largest Theta is the fastest on the other two tasks.** The gains do not yet grow uniformly with Theta’s
size, but on the tiny ViT and on the Higgs MLP, plain latent optimization with Theta-3B needs 1.2× fewer steps
than tuned Adam. NiNo gives no gain on the ViT (0.96×), where it runs outside the scope it was published
for, and 1.19× on the Higgs MLP. The shell constraint helps on the Higgs MLP for every Theta (up to 1.35×
with Theta-3B) and helps the two smaller models on the ViT. Averaged over the three tasks (geometric mean),
Theta-3B is the best plain variant (1.46×), and the shell constraint improves all three models (1.58×, 1.32×,
and 1.51× for Theta-200M, 1B, and 3B), against 1.37× for NiNo.


**The pretrained decoder is what helps.** Latent optimization with Theta’s decoder replaced by a fixed random
linear map, with everything else the same, is level with tuned Adam on the CNN (5,656 steps) and slower than
it on the ViT (3,230) and Higgs (2,070). The speedup therefore comes from what the decoder has learned
about neural network weights, not from the reparametrization alone.


**Comparison with weights written by an LLM.** For contrast, we let an LLM agent (Claude Opus 5.5) write
every weight of the same CNN itself, in the style of weight space programming (Takehi et al., 2026a), with no
optimizer and no gradients. The agent took 23 model calls and about 38,500 generated tokens, and plateaued
at 31.8% test accuracy, far from the 66% target (Figure 11). Assuming a frontier model with about 10 [12] active
parameters, those calls cost on the order of 10 [17] –10 [18] FLOPs. Adam on Theta’s latents reaches 66% in under
10 [15] FLOPs including the frozen decoder: hundreds of times less compute, and a better network (Section A).


**6.5** **A smoother latent space with the KL term**


Theta is pretrained as a variational autoencoder, as is D2NWG (Soro et al., 2025b): besides reconstructing
the weights, a KL term pulls its latent embeddings toward a Gaussian prior. Does that make the latent space
better behaved? We perturb the embeddings **z** of a trained ImageNet ResNet-18 and observe how quickly the
decoded network breaks, for Theta-3B pretrained with and without the KL term (everything else equal). We
mix the embeddings with Gaussian noise,


**z** _𝑎_ = (1 − _𝑎_ ) **z** + _𝑎𝜎_ _𝝐,_ _𝝐_ ∼N ( **0** _,_ **I** ) _,_ (4)


where _𝜎_ is the root mean square of each model’s own latents (0.95 with the KL term, 1.68 without), so that
every noise level _𝑎_ means the same noise-to-signal ratio for both.



We decode the first window of the network, its first 41 tensors
(from `conv1` to `layer2.1.conv1` ), keep the rest as it is,
and measure ImageNet top-1 accuracy. At _𝑎_ = 0 _._ 4 both
decoded networks are at chance (Figure 12). As the noise falls,
the network decoded by the variational Theta-3B recovers
much earlier: at _𝑎_ = 0 _._ 3 it is at 9.3% against 2.2% without
the KL term, at _𝑎_ = 0 _._ 2 at 46.8% against 29.2%, and at
_𝑎_ = 0 _._ 1 at 62.8% against 57.5%. Without noise the two are
close (66.2% against 64.2%; original 69.7%). The KL term
costs little in reconstruction here, and it widens the region
around a network’s embedding that still decodes to a working
network. That smoothness is what latent refinement and latent
optimization rely on, since both move a network through the
latent space.


|original net|work 69.7%|Col3|Col4|Col5|
|---|---|---|---|---|
||||||
|<br>|**with the**<br>||||
||~~**L term**~~|**without**<br>|** the**<br>||
|||<br>**KL term**|<br>||



**Figure 12.** **The KL term makes the latent space**
**more robust.** ImageNet top-1 accuracy of a ResNet18 whose first window is decoded by Theta-3B from
latents mixed with Gaussian noise (Equation (4)).



80%


60%


40%


20%


0%



0.4 0.3 0.2 0.1 0.0
noise level _a_



**The** **KL** **term** **helps** **latent** **optimization** **too.** On the latents mixed with Gaussian noise (Equation (
CIFAR-10 CNN of Table 5, with plain latent optimization and
the learning rate tuned for each model, Theta-3B reaches the
target in 3,766 steps, against 4,456 without the KL term (2.1× against 1.8× fewer steps than Adam).



15

**6.6** **Summary:** **the effect of scale**


Theta-3B achieves the best performance on most tasks. Reconstruction and refinement improve monotonically
with the size of Theta (Figure 1b; 55.0% and 65.3% average top-1 with Theta-3B), nearest-neighbor agreement
on the domain improves slightly (Table 3), and plain latent optimization is fastest with Theta-3B on average
(geometric mean of 1.33×, 1.23×, and 1.46× for Theta-200M, 1B, and 3B; Table 5), although Theta-200M
remains the best model on the small CNN.


**7** **Limitations**


Theta is a first model of its kind, and the results above should be read with the following limitations in mind.


**Reconstruction is lossy.** A decoded network is not yet a drop-in replacement for the original. Averaged
over six vision networks, Theta-3B recovers 55.0% top-1 accuracy from the encoder latents and 65.3% after
10 refinement steps, against 77.7% for the originals, and a gap remains after 200 steps (Figure 10). Some
networks are much harder than others: ImageNet ViT-S is not recovered from the encoder latents by any model
size and reaches only 30.6% after 10 refinement steps with Theta-3B. Networks with BatchNorm need their
statistics recomputed on a few unlabeled batches, and 682 of the 50,000 training models are reconstructed with
a negative _𝑅_ [2] . The compression is also modest (2×).


**Small evaluation networks.** We evaluate functionally on small networks: CNNs with about 15k weights,
ResNets and a ViT-S with 11–26M weights, and a 7.75M-parameter language model, while most of the training
collection is larger (median 282M parameters). For the large models that dominate the collection we report
weight-space agreement ( _𝑅_ [2] ) only, not task performance. Whether refinement and latent optimization carry
over to networks with billions of parameters is an open question; processing such a network as a single sequence
is also beyond current memory budgets (Figure 4), so Theta works on windows of 2,048 tokens and has no
context across windows.


**Latent optimization is measured in steps, not time.** A latent step is slower than an Adam step, because it
runs a forward and a backward pass through Theta’s decoder: in our current implementation it takes 5–35×
the wall-clock time of an Adam step on one H100, depending on the task and the size of Theta, so the step
reductions in Table 5 are not wall-clock speedups today. Neither our implementation nor Theta itself is
optimized for efficiency yet, and standard techniques such as quantization could reduce this cost significantly.
NiNo is applied only once every 1,000 steps, but it also incurs an overhead, which grows with the size of the
optimized model (Knyazev et al., 2025).


**Latent** **optimization** **gains** **are** **uneven.** The gains do not grow uniformly with the size of Theta, some
Theta–task pairs are slower than tuned Adam (Theta-200M on the Higgs MLP and Theta-1B on the tiny ViT,
both 0.97× without the shell constraint), and the method is sensitive to the learning rate on the latents. The
shell constraint and its 1,500-step schedule were chosen on the CIFAR-10 CNN, and keeping the latents on the
shell for a whole run can hurt on other tasks (Section D.3). All three tasks are small, the results are medians
over 10 seeds, and a repeated run of the same CNN configuration can shift the median by about 200 steps
because of non-deterministic GPU kernels.


**Baselines** **and** **statistical** **power.** The reconstruction and refinement results are single runs. The NiNo
baseline uses its one published checkpoint, with its default hyperparameters on the CNN, and it runs outside its
published scope on the tiny ViT. We do not compare with other weight-space models on shared benchmarks,
because such benchmarks are only now being established (Ettling et al., 2026). The comparison with weights
written by an LLM is a single session of a single agent, and its compute is an order-of-magnitude estimate that
rests on an assumed model size.


**Seen and unseen networks.** Three of the six vision networks are public ImageNet checkpoints that may be
part of the training collection. We argue that this matters little, since Theta sees each model about once, and
the three vision networks and the language model from zoos outside the training collection are guaranteed to
be unseen, but we do not report a direct measurement of the effect of training-set membership.


16

**Capabilities we did not evaluate.** Theta is pretrained with text conditioning and a variational latent space,
but in this paper we only use it unconditionally and never sample from the prior. All results come from the
pretrained models as they are: we do not post-train or fine-tune Theta for any task. Generating networks from
a prompt, editing, merging, and distillation are therefore untested. Theta also learns weight-space symmetries
only implicitly; we do not report how equivalent networks (e.g., permuted copies) are embedded.


**Data.** The quality score relies on Hub metadata (downloads, likes, model cards, lineage), which favors popular
and well-documented models and can be noisy; a few models above the intended size limit enter the collection
because of wrong metadata. The safety and license screens depend on what a repository declares about itself
and, for safety, on the judgment of an LLM, so they reduce but cannot eliminate unsafe or mislabeled models.
The collection is limited to safetensors checkpoints from one hub at one point in time and to models of up to
about 3B parameters, and the benefit of curation over an uncurated collection is so far supported by preliminary
benchmarks only.


**Compute estimates.** All FLOP counts are analytic estimates (Section C.1), and the comparison of model size
against pretraining tokens rests on a single longer run of Theta-200M.


**8** **Conclusion**


Language models went from GPT-1 (Radford et al., 2018), a pretrained model that hinted at what transfer
could do, to GPT-4 (OpenAI, 2023) in a few years, by scaling pretraining and then learning to post-train it.
Theta is a first step of that kind for weight space: a family of models, each pretrained on 50,000 networks
without labels, whose latent space already supports embedding networks, refining them, and training new ones
in fewer steps, none of which it was trained for.


We see large potential in further scaling and post-training Theta for specific prompts: generating a model for a
given dataset, optimizing and nowcasting training runs, distilling a large model into a small or specialized
one on the fly, and other downstream tasks. Our scaling results suggest that the next gains will come from
larger models rather than from more tokens, and the limitations in Section 7 outline what has to improve on the
way: reconstruction fidelity, the cost of a latent step, and evaluation on larger networks. The models and code
examples are publicly available, and we look forward to what the community builds with them.


**Acknowledgments**


We are very thankful to our compute partners Lyceum, DCAI, and Nebius, to NVIDIA for the support in the
Inception Program, to Google for the support in the Startups Cloud Program, and to Hugging Face for hosting
the models this work learns from. We thank our team members David Bucher, Martin Eigenmann, and Iman
Zeraatcar for their work behind the scenes and helpful feedback. We are also very thankful to SPRIND [5] for
funding Weight Space Labs through their Next Frontier AI Challenge.


**References**


Rameen Abdal, Yipeng Qin, and Peter Wonka. Image2StyleGAN: How to embed images into the StyleGAN

latent space? In _IEEE/CVF_ _International_ _Conference_ _on_ _Computer_ _Vision_ _(ICCV)_, 2019. URL [https:](https://arxiv.org/abs/1904.03189)
[//arxiv.org/abs/1904.03189.](https://arxiv.org/abs/1904.03189) 3


Josh Abramson, Jonas Adler, Jack Dunger, Richard Evans, Tim Green, Alexander Pritzel, et al. Accurate

structure prediction of biomolecular interactions with AlphaFold 3. _Nature_, 630:493–500, 2024. URL
[https://doi.org/10.1038/s41586-024-07487-w.](https://doi.org/10.1038/s41586-024-07487-w) 2, 5


Samuel K. Ainsworth, Jonathan Hayase, and Siddhartha Srinivasa. Git re-basin: Merging models modulo

permutation symmetries. In _International Conference on Learning Representations (ICLR)_, 2023. URL
[https://arxiv.org/abs/2209.04836.](https://arxiv.org/abs/2209.04836) 5


Anthropic. System card: Claude Fable 5.2 & Claude Mythos 5.2. System card, 2026. URL [https:](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf)
[//assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf.](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf) 2


[5https://www.sprind.org/](https://www.sprind.org/)


17

Aron Asefaw, Konstantinos Tzevelekakis, Damian Falk, Léo Meynent, and Damian Borth. WeightCLIP:

Aligning datasets and models for weight space learning. In _International Conference on Machine Learning_
_(ICML)_, 2026. [URL https://proceedings.mlr.press/v306/asefaw26a.html.](https://proceedings.mlr.press/v306/asefaw26a.html) 3, 13, 29


Xingjian Bai, Jia-Hao Liang, Jayden Teoh, and Vincent Sitzmann. Reactive optimizers. _arXiv_ _preprint_

_arXiv:2610.33826_, 2026. [URL https://arxiv.org/abs/2610.33826.](https://arxiv.org/abs/2610.33826) 3


Pierre Baldi, Peter Sadowski, and Daniel Whiteson. Searching for exotic particles in high-energy physics with

deep learning. _Nature Communications_, 5:4308, 2014. 13, 28


Kevin Black, Noah Brown, Danny Driess, Adnan Esmail, Michael Equi, Chelsea Finn, Niccolo Fusai, Lachy

Groom, Karol Hausman, Brian Ichter, et al. _𝜋_ 0: A vision-language-action flow model for general robot
control. In _Robotics:_ _Science and Systems (RSS)_, 2025. [URL https://arxiv.org/abs/2410.24164.](https://arxiv.org/abs/2410.24164) 2


Black Forest Labs. FLUX. GitHub repository, 2024. [URL https://github.com/black-forest-labs/flux.](https://github.com/black-forest-labs/flux) 2


Piotr Bojanowski, Armand Joulin, David Lopez-Paz, and Arthur Szlam. Optimizing the latent space of

generative networks. In _International_ _Conference_ _on_ _Machine_ _Learning_ _(ICML)_, 2018. URL [https:](https://arxiv.org/abs/1707.05776)
[//arxiv.org/abs/1707.05776.](https://arxiv.org/abs/1707.05776) 3


Johann Brehmer, Sönke Behrends, Pim de Haan, and Taco Cohen. Does equivariance matter at scale?

_Transactions on Machine Learning Research (TMLR)_, 2025. [URL https://arxiv.org/abs/2410.23179.](https://arxiv.org/abs/2410.23179) 5


Tom B. Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared Kaplan, Prafulla Dhariwal, Arvind

Neelakantan, Pranav Shyam, Girish Sastry, Amanda Askell, et al. Language models are few-shot learners. In
_Advances in Neural Information Processing Systems (NeurIPS)_ [, 2020. URL https://arxiv.org/abs/2005.14165.](https://arxiv.org/abs/2005.14165)

3


Ciprian Chelba, Tomas Mikolov, Mike Schuster, Qi Ge, Thorsten Brants, Phillipp Koehn, and Tony Robinson.

One billion word benchmark for measuring progress in statistical language modeling. In _Interspeech_, 2014.
[URL https://arxiv.org/abs/1312.3005.](https://arxiv.org/abs/1312.3005) 11


H. Cheng, B. Zhang, S. Shankar Sastry, and Koushil Sreenath. Modeling and understanding neural weights of humanoid policies with diffusion. _arXiv_ _preprint_ _arXiv:2610.20606_, 2026. URL
[https://humanoid-weight-diffusion.github.io/.](https://humanoid-weight-diffusion.github.io/) 3


Taco S. Cohen and Max Welling. Group equivariant convolutional networks. In _International Conference on_

_Machine Learning (ICML)_, 2016. [URL https://arxiv.org/abs/1602.07576.](https://arxiv.org/abs/1602.07576) 5


Tri Dao, Daniel Y. Fu, Stefano Ermon, Atri Rudra, and Christopher Ré. FlashAttention: Fast and memory
efficient exact attention with IO-awareness. In _Advances in Neural Information Processing Systems (NeurIPS)_,
2022. [URL https://arxiv.org/abs/2205.14135.](https://arxiv.org/abs/2205.14135) 3, 26


Jia Deng, Wei Dong, Richard Socher, Li-Jia Li, Kai Li, and Li Fei-Fei. ImageNet: A large-scale hierarchical

image database. In _IEEE Conference on Computer Vision and Pattern Recognition (CVPR)_, 2009. 10


Alexey Dosovitskiy, Lucas Beyer, Alexander Kolesnikov, Dirk Weissenborn, Xiaohua Zhai, Thomas Unterthiner,

Mostafa Dehghani, Matthias Minderer, Georg Heigold, Sylvain Gelly, Jakob Uszkoreit, and Neil Houlsby.
An image is worth 16x16 words: Transformers for image recognition at scale. In _International Conference_
_on Learning Representations (ICLR)_, 2021. [URL https://arxiv.org/abs/2010.11929.](https://arxiv.org/abs/2010.11929) 4, 11


Emilien Dupont, Hyunjik Kim, S. M. Ali Eslami, Danilo Rezende, and Dan Rosenbaum. From data to functa:

Your data point is a function and you can treat it like one. In _International Conference on Machine Learning_
_(ICML)_, 2022. [URL https://arxiv.org/abs/2201.12204.](https://arxiv.org/abs/2201.12204) 3


Epoch AI. Data on notable AI models. epoch.ai, accessed December 2026, 2026. [URL https://epoch.ai/data/](https://epoch.ai/data/notable-ai-models)

[notable-ai-models.](https://epoch.ai/data/notable-ai-models) 9


Patrick Esser, Sumith Kulal, Andreas Blattmann, Rahim Entezari, Jonas Müller, Harry Saini, Yam Levi,

Dominik Lorenz, Axel Sauer, Frederic Boesel, et al. Scaling rectified flow transformers for high-resolution
image synthesis. In _International Conference on Machine Learning (ICML)_, 2024. [URL https://arxiv.org/](https://arxiv.org/abs/2403.03206)
[abs/2403.03206.](https://arxiv.org/abs/2403.03206) 2


Tobias Ettling, Damian Falk, Aron Asefaw, Léo Meynent, Konstantinos Tzevelekakis, Z. Wang, K. Wang,

Boris Knyazev, Haggai Maron, and Damian Borth. Weight space learning needs to unify benchmarking!


18

A taxonomy of evaluation practices. In _Advances in Neural Information Processing Systems (NeurIPS),_
_Position Paper Track_, 2026. [URL https://openreview.net/pdf?id=r2QmG8OjJ9.](https://openreview.net/pdf?id=r2QmG8OjJ9) 2, 3, 10, 16


Francesco Faccio, Vincent Herrmann, Aditya Ramesh, Louis Kirsch, and Jürgen Schmidhuber. Goal
conditioned generators of deep policies. In _AAAI_ _Conference_ _on_ _Artificial_ _Intelligence_, 2023. URL
[https://arxiv.org/abs/2207.01570.](https://arxiv.org/abs/2207.01570) 3


Damian Falk, Konstantin Schürholt, and Damian Borth. The impact of model zoo size and composition on

weight space learning. In _ICLR 2025 Workshop on Weight Space Learning:_ _Neural Network Weights as a_
_New Data Modality_, 2025a. [URL https://arxiv.org/abs/2504.10141.](https://arxiv.org/abs/2504.10141) 3


Damian Falk, Konstantin Schürholt, Konstantinos Tzevelekakis, Léo Meynent, and Damian Borth. Learning

model representations using publicly available model hubs. _arXiv preprint arXiv:2510.02096_, 2025b. URL
[https://arxiv.org/abs/2510.02096.](https://arxiv.org/abs/2510.02096) 2, 3, 6


Rafael Gómez-Bombarelli, Jennifer N. Wei, David Duvenaud, José Miguel Hernández-Lobato, Benjamín

Sánchez-Lengeling, Dennis Sheberla, Jorge Aguilera-Iparraguirre, Timothy D. Hirzel, Ryan P. Adams, and
Alán Aspuru-Guzik. Automatic chemical design using a data-driven continuous representation of molecules.
_ACS Central Science_, 4(2):268–276, 2018. [URL https://arxiv.org/abs/1610.02415.](https://arxiv.org/abs/1610.02415) 3


Aaron Grattafiori, Abhimanyu Dubey, Abhinav Jauhri, Abhinav Pandey, Abhishek Kadian, Ahmad Al-Dahle,

Aiesha Letman, Akhil Mathur, Alan Schelten, Alex Vaughan, et al. The Llama 3 herd of models. _arXiv_
_preprint arXiv:2407.21783_, 2024. [URL https://arxiv.org/abs/2407.21783.](https://arxiv.org/abs/2407.21783) 2


Moritz Grävinghoff, Aron Asefaw, Tobias Ettling, Konstantinos Tzevelekakis, Léo Meynent, Damian Falk,

Rico Städeli, Boris Knyazev, and Damian Borth. Weight space reasoning: Reading and writing weights of
computer vision models. _arXiv preprint arXiv:2612.13259_, 2026. [URL https://arxiv.org/abs/2612.13259.](https://arxiv.org/abs/2612.13259) 2


Daya Guo, Dejian Yang, Haowei Zhang, Junxiao Song, Peiyi Wang, Qihao Zhu, Runxin Xu, Ruoyu Zhang,

Shirong Ma, et al. DeepSeek-R1: Incentivizing reasoning capability in LLMs via reinforcement learning.
_Nature_, 645:633–638, 2025. [URL https://arxiv.org/abs/2501.12948.](https://arxiv.org/abs/2501.12948) 2


David Ha, Andrew Dai, and Quoc V. Le. HyperNetworks. In _International_ _Conference_ _on_ _Learning_

_Representations (ICLR)_, 2017. [URL https://arxiv.org/abs/1609.09106.](https://arxiv.org/abs/1609.09106) 3


X. Han, Z. Wang, B. Zhao, B. Zhang, J. Li, D. Borth, R. Yu, H. Maron, Y. Ye, L. Yin, and F. Neri. A survey of

weight space learning: Understanding, representation, and generation. _arXiv preprint arXiv:2603.10090_,
2026. [URL https://arxiv.org/abs/2603.10090.](https://arxiv.org/abs/2603.10090) 2, 3


Joëlle Hanna, Damian Falk, Stella X. Yu, and Damian Borth. GeoSANE: Learning geospatial representations

from models, not data. In _IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)_,
2026. [URL https://arxiv.org/abs/2603.23408.](https://arxiv.org/abs/2603.23408) 3


Kaiming He, Xiangyu Zhang, Shaoqing Ren, and Jian Sun. Deep residual learning for image recognition. In

_IEEE Conference on Computer Vision and Pattern Recognition (CVPR)_, 2016. [URL https://arxiv.org/abs/](https://arxiv.org/abs/1512.03385)
[1512.03385.](https://arxiv.org/abs/1512.03385) 11


Kaiming He, Xinlei Chen, Saining Xie, Yanghao Li, Piotr Dollár, and Ross Girshick. Masked autoencoders are

scalable vision learners. In _IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)_,
2022. [URL https://arxiv.org/abs/2111.06377.](https://arxiv.org/abs/2111.06377) 3, 4


Robert Hecht-Nielsen. On the algebraic structure of feedforward network weight spaces. In _Advanced Neural_

_Computers_, pages 129–135. Elsevier, 1990. 4


Jonathan Ho and Tim Salimans. Classifier-free diffusion guidance. _arXiv preprint arXiv:2207.12598_, 2022.

[URL https://arxiv.org/abs/2207.12598.](https://arxiv.org/abs/2207.12598) 6


Jordan Hoffmann, Sebastian Borgeaud, Arthur Mensch, Elena Buchatskaya, Trevor Cai, Eliza Rutherford,

Diego de Las Casas, Lisa Anne Hendricks, Johannes Welbl, Aidan Clark, et al. Training compute-optimal
large language models. In _Advances in Neural Information Processing Systems (NeurIPS)_, 2022. URL
[https://arxiv.org/abs/2203.15556.](https://arxiv.org/abs/2203.15556) 3, 13


A. Hopkins, Giorgos Bouritsas, K. Pal, Bo Zhao, Amil Dravid, and Fabrizio Frasca. Workshop on neural

network artifacts as a new data modality. NeurIPS 2026 Workshop, 2026. [URL https://artifactsasdata.org/.](https://artifactsasdata.org/) 2


19

Eliahu Horwitz, Bar Cavia, Jonathan Kahana, and Yedid Hoshen. Learning on model weights using tree

experts. In _IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)_, 2025a. URL
[https://arxiv.org/abs/2410.13569.](https://arxiv.org/abs/2410.13569) 3


Eliahu Horwitz, Nitzan Kurer, Jonathan Kahana, Liel Amar, and Yedid Hoshen. We should chart an atlas of

all the world’s models. In _Advances in Neural Information Processing Systems (NeurIPS), Position Paper_
_Track_, 2025b. [URL https://arxiv.org/abs/2503.10633.](https://arxiv.org/abs/2503.10633) 3, 6, 10


Suizhi Huang, Xingyi Yang, Hongtao Lu, and Xinchao Wang. Few-shot implicit function generation via

equivariance. In _IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)_, 2025. URL
[https://arxiv.org/abs/2501.01601.](https://arxiv.org/abs/2501.01601) 3


Minyoung Huh, Brian Cheung, Tongzhou Wang, and Phillip Isola. The platonic representation hypothesis. In

_International Conference on Machine Learning (ICML)_, 2024. [URL https://arxiv.org/abs/2405.07987.](https://arxiv.org/abs/2405.07987) 5


Yani Ioannou, Boris Knyazev, Ekaterina Lobacheva, A. Mohammed, Antonio Orvieto, and Alexander Theus.

Workshop on weight-space symmetries: from foundations to practical applications. ICML 2026 Workshop,
2026. [URL https://www.weightsymmetry.com/.](https://www.weightsymmetry.com/) 2


Sergey Ioffe and Christian Szegedy. Batch normalization: Accelerating deep network training by reducing

internal covariate shift. In _International_ _Conference_ _on_ _Machine_ _Learning_ _(ICML)_, 2015. URL [https:](https://arxiv.org/abs/1502.03167)
[//arxiv.org/abs/1502.03167.](https://arxiv.org/abs/1502.03167) 10


Kazuki Irie, Imanol Schlag, Róbert Csordás, and Jürgen Schmidhuber. Going beyond linear transformers with

recurrent fast weight programmers. In _Advances in Neural Information Processing Systems (NeurIPS)_, 2021.
[URL https://arxiv.org/abs/2106.06295.](https://arxiv.org/abs/2106.06295) 3


Kazuki Irie, Imanol Schlag, Róbert Csordás, and Jürgen Schmidhuber. A modern self-referential weight

matrix that learns to modify itself. In _International Conference on Machine Learning (ICML)_, 2022. URL
[https://arxiv.org/abs/2202.05780.](https://arxiv.org/abs/2202.05780) 3


Keller Jordan, Yuchen Jin, Vlado Boza, Jiacheng You, Franz Cesista, Laker Newhouse, and Jeremy Bernstein.

Muon: An optimizer for hidden layers in neural networks. Blog post, 2024. [URL https://kellerjordan.github.](https://kellerjordan.github.io/posts/muon/)
[io/posts/muon/.](https://kellerjordan.github.io/posts/muon/) 3, 9, 11


Ioannis Kalogeropoulos, Giorgos Bouritsas, and Yannis Panagakis. Scale equivariant graph metanetworks.

_Advances in neural information processing systems_, 37:106800–106840, 2024. 4


Jared Kaplan, Sam McCandlish, Tom Henighan, Tom B. Brown, Benjamin Chess, Rewon Child, Scott Gray,

Alec Radford, Jeffrey Wu, and Dario Amodei. Scaling laws for neural language models. _arXiv preprint_
_arXiv:2001.08361_, 2020. [URL https://arxiv.org/abs/2001.08361.](https://arxiv.org/abs/2001.08361) 3, 13


Rana Muhammad Shahroz Khan, Dongwen Tang, Pingzhi Li, Kai Wang, and Tianlong Chen. ORAL: Prompting

your large-scale LoRAs via conditional recurrent diffusion. In _Findings of the Association for Computational_
_Linguistics:_ _EMNLP_, pages 1357–1370, 2025. [URL https://arxiv.org/abs/2503.24354.](https://arxiv.org/abs/2503.24354) 3


Diederik P. Kingma and Jimmy Ba. Adam: A method for stochastic optimization. In _International Conference_

_on Learning Representations (ICLR)_, 2015. [URL https://arxiv.org/abs/1412.6980.](https://arxiv.org/abs/1412.6980) 12


Diederik P. Kingma and Max Welling. Auto-encoding variational Bayes. In _International Conference on_

_Learning Representations (ICLR)_, 2014. [URL https://arxiv.org/abs/1312.6114.](https://arxiv.org/abs/1312.6114) 4, 6


Boris Knyazev, Michal Drozdzal, Graham W. Taylor, and Adriana Romero-Soriano. Parameter prediction for

unseen deep architectures. In _Advances in Neural Information Processing Systems (NeurIPS)_, 2021. URL
[https://arxiv.org/abs/2110.13100.](https://arxiv.org/abs/2110.13100) 3


Boris Knyazev, Doha Hwang, and Simon Lacoste-Julien. Can we scale transformers to predict parameters

of diverse ImageNet models? In _International_ _Conference_ _on_ _Machine_ _Learning_ _(ICML)_, 2023. URL
[https://arxiv.org/abs/2303.04143.](https://arxiv.org/abs/2303.04143) 3


Boris Knyazev, Abhinav Moudgil, Guillaume Lajoie, Eugene Belilovsky, and Simon Lacoste-Julien. Accelerat
ing training with neuron interaction and nowcasting networks. In _International Conference on Learning_
_Representations (ICLR)_, 2025. [URL https://arxiv.org/abs/2409.04434.](https://arxiv.org/abs/2409.04434) 2, 3, 11, 13, 14, 16, 27, 28


Miltiadis Kofinas, Boris Knyazev, Yan Zhang, Yunlu Chen, Gertjan J. Burghouts, Efstratios Gavves, Cees


20

G. M. Snoek, and David W. Zhang. Graph neural networks for learning equivariant representations
of neural networks. In _International_ _Conference_ _on_ _Learning_ _Representations_ _(ICLR)_, 2024. URL
[https://arxiv.org/abs/2403.12143.](https://arxiv.org/abs/2403.12143) 3, 5


Vijay Korthikanti, Jared Casper, Sangkug Lym, Lawrence McAfee, Michael Andersch, Mohammad Shoeybi,

and Bryan Catanzaro. Reducing activation recomputation in large transformer models. In _Conference on_
_Machine Learning and Systems (MLSys)_, 2023. [URL https://arxiv.org/abs/2205.05198.](https://arxiv.org/abs/2205.05198) 26


Jan Koutník, Faustino Gomez, and Jürgen Schmidhuber. Evolving neural networks in compressed weight

space. In _Genetic and Evolutionary Computation Conference (GECCO)_, 2010. 3


Jan Koutník, Giuseppe Cuccu, Jürgen Schmidhuber, and Faustino Gomez. Evolving large-scale neural networks

for vision-based reinforcement learning. In _Genetic and Evolutionary Computation Conference (GECCO)_,
2013. 3


Zhiyuan Liang, Dongwen Tang, Yuhao Zhou, Xuanlei Zhao, Mingjia Shi, Wangbo Zhao, Zekai Li, Peihao

Wang, Konstantin Schürholt, Damian Borth, Michael M. Bronstein, Yang You, Zhangyang Wang, and Kai
Wang. Drag-and-drop LLMs: Zero-shot prompt-to-weights. In _Advances in Neural Information Processing_
_Systems (NeurIPS)_, 2025. [URL https://arxiv.org/abs/2506.16406.](https://arxiv.org/abs/2506.16406) 3


Derek Lim, Haggai Maron, Marc T. Law, Jonathan Lorraine, and James Lucas. Graph metanetworks for

processing diverse neural architectures. In _International Conference on Learning Representations (ICLR)_,
2024. [URL https://arxiv.org/abs/2312.04501.](https://arxiv.org/abs/2312.04501) 3, 5


Ilya Loshchilov and Frank Hutter. Decoupled weight decay regularization. In _International Conference on_

_Learning Representations (ICLR)_, 2019. [URL https://arxiv.org/abs/1711.05101.](https://arxiv.org/abs/1711.05101) 9


Luke Metz, James Harrison, C. Daniel Freeman, Amil Merchant, Lucas Beyer, James Bradbury, Naman Agarwal,

Ben Poole, Igor Mordatch, Adam Roberts, and Jascha Sohl-Dickstein. VeLO: Training versatile learned
optimizers by scaling up. _arXiv preprint arXiv:2211.09760_, 2022. [URL https://arxiv.org/abs/2211.09760.](https://arxiv.org/abs/2211.09760) 3


Abhinav Moudgil, Boris Knyazev, Guillaume Lajoie, and Eugene Belilovsky. Celo: Training versatile

learned optimizers on a compute diet. _Transactions on Machine Learning Research (TMLR)_, 2025. URL
[https://arxiv.org/abs/2501.12670.](https://arxiv.org/abs/2501.12670) 3


Aviv Navon, Aviv Shamsian, Idan Achituve, Ethan Fetaya, Gal Chechik, and Haggai Maron. Equivariant

architectures for learning in deep weight spaces. In _International Conference on Machine Learning (ICML)_,
2023. [URL https://arxiv.org/abs/2301.12780.](https://arxiv.org/abs/2301.12780) 3, 4, 5


OpenAI. GPT-4 technical report. _arXiv preprint arXiv:2303.08774_ [, 2023. URL https://arxiv.org/abs/2303.08774.](https://arxiv.org/abs/2303.08774)

2, 17


OpenAI. GPT-6 Astra system card. System card, 2026. [URL https://deploymentsafety.openai.com/gpt-6-astra/](https://deploymentsafety.openai.com/gpt-6-astra/gpt-6-astra.pdf)

[gpt-6-astra.pdf.](https://deploymentsafety.openai.com/gpt-6-astra/gpt-6-astra.pdf) 2


Jeong Joon Park, Peter Florence, Julian Straub, Richard Newcombe, and Steven Lovegrove. DeepSDF: Learning

continuous signed distance functions for shape representation. In _IEEE/CVF_ _Conference_ _on_ _Computer_
_Vision and Pattern Recognition (CVPR)_, 2019. [URL https://arxiv.org/abs/1901.05103.](https://arxiv.org/abs/1901.05103) 3


William Peebles and Saining Xie. Scalable diffusion models with transformers. In _IEEE/CVF International_

_Conference on Computer Vision (ICCV)_, 2023. [URL https://arxiv.org/abs/2212.09748.](https://arxiv.org/abs/2212.09748) 6


William Peebles, Ilija Radosavovic, Tim Brooks, Alexei A. Efros, and Jitendra Malik. Learning to learn

with generative models of neural network checkpoints. _arXiv_ _preprint_ _arXiv:2209.12892_, 2022. URL
[https://arxiv.org/abs/2209.12892.](https://arxiv.org/abs/2209.12892) 3


Ilan Price, Alvaro Sanchez-Gonzalez, Ferran Alet, Tom R. Andersson, Andrew El-Kadi, Dominic Masters, Timo

Ewalds, Jacklynn Stott, Shakir Mohamed, Peter Battaglia, Remi Lam, and Matthew Willson. Probabilistic
weather forecasting with machine learning. _Nature_, 637:84–90, 2025. [URL https://arxiv.org/abs/2312.15796.](https://arxiv.org/abs/2312.15796)
2


Theo Putterman, Derek Lim, Yoav Gelberg, Stefanie Jegelka, and Haggai Maron. GL equivariant metanetworks

for learning on low rank weight spaces. In _Learning_ _on_ _Graphs_ _Conference_ _(LoG)_, 2025. URL [https:](https://openreview.net/forum?id=fHRRYBZAmS)
[//openreview.net/forum?id=fHRRYBZAmS.](https://openreview.net/forum?id=fHRRYBZAmS) 3


21

Alec Radford, Karthik Narasimhan, Tim Salimans, and Ilya Sutskever. Improving language understanding

by generative pre-training. Technical report, OpenAI, 2018. [URL https://cdn.openai.com/research-covers/](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf)
[language-unsupervised/language_understanding_paper.pdf.](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf) 2, 3, 17


Alec Radford, Jeffrey Wu, Rewon Child, David Luan, Dario Amodei, and Ilya Sutskever. Language models

are unsupervised multitask learners. Technical report, OpenAI, 2019. URL [https://cdn.openai.com/](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf)
[better-language-models/language_models_are_unsupervised_multitask_learners.pdf.](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) 3, 9


Robin Rombach, Andreas Blattmann, Dominik Lorenz, Patrick Esser, and Björn Ommer. High-resolution

image synthesis with latent diffusion models. In _IEEE/CVF Conference on Computer Vision and Pattern_
_Recognition (CVPR)_, 2022. [URL https://arxiv.org/abs/2112.10752.](https://arxiv.org/abs/2112.10752) 2


Andrei A. Rusu, Dushyant Rao, Jakub Sygnowski, Oriol Vinyals, Razvan Pascanu, Simon Osindero, and Raia

Hadsell. Meta-learning with latent embedding optimization. In _International_ _Conference_ _on_ _Learning_
_Representations (ICLR)_, 2019. [URL https://arxiv.org/abs/1807.05960.](https://arxiv.org/abs/1807.05960) 3


Imanol Schlag, Kazuki Irie, and Jürgen Schmidhuber. Linear transformers are secretly fast weight programmers.

In _International Conference on Machine Learning (ICML)_, 2021. [URL https://arxiv.org/abs/2102.11174.](https://arxiv.org/abs/2102.11174) 3


Jürgen Schmidhuber. Evolutionary principles in self-referential learning, or on learning how to learn: the

meta-meta-... hook. Diploma thesis, Technische Universität München, 1987. 3


Jürgen Schmidhuber. Learning to control fast-weight memories: An alternative to recurrent nets. Technical

Report FKI-147-91, Institut für Informatik, Technische Universität München, 1991. 2, 3


Jürgen Schmidhuber. Learning to control fast-weight memories: An alternative to dynamic recurrent networks.

_Neural Computation_, 4(1):131–139, 1992. 2, 3


Jürgen Schmidhuber. Reducing the ratio between learning complexity and number of time varying variables in

fully recurrent nets. In _International Conference on Artificial Neural Networks (ICANN)_, pages 460–463.
Springer, 1993a. 3


Jürgen Schmidhuber. A self-referential weight matrix. In _International_ _Conference_ _on_ _Artificial_ _Neural_

_Networks (ICANN)_, pages 446–451. Springer, 1993b. 3


Jürgen Schmidhuber. Discovering neural nets with low Kolmogorov complexity and high generalization

capability. _Neural Networks_, 10(5):857–873, 1997. 3


Jürgen Schmidhuber. Neural nets learn to program neural nets with fast weights (1991). AI
Blog, 26 March 2021 (updated November 2025), 2021. URL [https://people.idsia.ch/~juergen/](https://people.idsia.ch/~juergen/fast-weight-programmer-1991-transformer.html)
[fast-weight-programmer-1991-transformer.html.](https://people.idsia.ch/~juergen/fast-weight-programmer-1991-transformer.html) 3


Konstantin Schürholt, Dimche Kostadinov, and Damian Borth. Self-supervised representation learning on

neural network weights for model characteristic prediction. In _Advances in Neural Information Processing_
_Systems (NeurIPS)_, 2021. [URL https://arxiv.org/abs/2110.15288.](https://arxiv.org/abs/2110.15288) 3


Konstantin Schürholt, Boris Knyazev, Xavier Giró-i Nieto, and Damian Borth. Hyper-representations as

generative models: Sampling unseen neural network weights. In _Advances in Neural Information Processing_
_Systems (NeurIPS)_, 2022a. [URL https://arxiv.org/abs/2209.14733.](https://arxiv.org/abs/2209.14733) 3


Konstantin Schürholt, Diyar Taskiran, Boris Knyazev, Xavier Giró-i Nieto, and Damian Borth. Model zoos: A

dataset of diverse populations of neural network models. In _Advances in Neural Information Processing_
_Systems (NeurIPS), Datasets and Benchmarks Track_, 2022b. [URL https://arxiv.org/abs/2209.14764.](https://arxiv.org/abs/2209.14764) 3, 10,
11, 12, 27


Konstantin Schürholt, Michael W. Mahoney, and Damian Borth. Towards scalable and versatile weight space

learning. In _International Conference on Machine Learning (ICML)_, 2024. [URL https://arxiv.org/abs/2406.](https://arxiv.org/abs/2406.09997)
[09997.](https://arxiv.org/abs/2406.09997) 2, 3, 5


Konstantin Schürholt, Giorgos Bouritsas, Eliahu Horwitz, Derek Lim, Yoav Gelberg, Bo Zhao, Allan Zhou,

Damian Borth, and Stefanie Jegelka. Workshop on weight space learning: Neural network weights as a new
data modality. ICLR 2025 Workshop, 2025a. [URL https://weight-space-learning.github.io/.](https://weight-space-learning.github.io/) 2


Konstantin Schürholt, Léo Meynent, Yefan Zhou, Haiquan Lu, Yaoqing Yang, and Damian Borth. A model


22

zoo on phase transitions in neural networks. _Journal of Data-centric Machine Learning Research (DMLR)_,
2025b. [URL https://arxiv.org/abs/2504.18072.](https://arxiv.org/abs/2504.18072) 3


Aviv Shamsian, Aviv Navon, David W. Zhang, Yan Zhang, Ethan Fetaya, Gal Chechik, and Haggai Maron.

Improved generalization of weight space networks via augmentations. In _International_ _Conference_ _on_
_Machine Learning (ICML)_, 2024. [URL https://arxiv.org/abs/2402.04081.](https://arxiv.org/abs/2402.04081) 3


Oriane Siméoni, Huy V. Vo, Maximilian Seitzer, Federico Baldassarre, Maxime Oquab, Cijo Jose, Vasil

Khalidov, Marc Szafraniec, Seungeun Yi, Michaël Ramamonjisoa, et al. DINOv3. _arXiv_ _preprint_
_arXiv:2508.10104_, 2025. [URL https://arxiv.org/abs/2508.10104.](https://arxiv.org/abs/2508.10104) 2, 3


Bedionita Soro, Bruno Andreis, Song Chong, and Sung Ju Hwang. Instruction-guided autoregressive neural

network parameter generation. In _ICLR 2025 Workshop on Weight Space Learning:_ _Neural Network Weights_
_as a New Data Modality_, 2025a. [URL https://arxiv.org/abs/2504.02012.](https://arxiv.org/abs/2504.02012) 3


Bedionita Soro, Bruno Andreis, Hayeon Lee, Wonyong Jeong, Song Chong, Frank Hutter, and Sung Ju

Hwang. Diffusion-based neural network weights generation. In _International_ _Conference_ _on_ _Learning_
_Representations (ICLR)_, 2025b. [URL https://arxiv.org/abs/2402.18153.](https://arxiv.org/abs/2402.18153) 3, 15


Richard S. Sutton. The bitter lesson. Essay, 2019. [URL http://www.incompleteideas.net/IncIdeas/BitterLesson.](http://www.incompleteideas.net/IncIdeas/BitterLesson.html)

[html.](http://www.incompleteideas.net/IncIdeas/BitterLesson.html) 5


Rikiya Takehi, J. Teoh, A. Zhang, and Omar Khattab. Sparks of weight-space programming: LLMs can

natively read & write neural network weights. Blog post, 2026a. URL [https://rikiyat.github.io/blog/](https://rikiyat.github.io/blog/weight-space-programming/)
[weight-space-programming/.](https://rikiyat.github.io/blog/weight-space-programming/) 1, 2, 3, 14, 15, 25


Rikiya Takehi, J. Teoh, A. Zhang, and Omar Khattab. Weight-space programming: experiment logs
(lm_understand-logs). GitHub repository, 2026b. [URL https://github.com/RikiyaT/lm_understand-logs.](https://github.com/RikiyaT/lm_understand-logs) 2,
25


Team Wan, Ang Wang, Baole Ai, Bin Wen, Chaojie Mao, Chen-Wei Xie, Di Chen, Feiwu Yu, Haiming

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


|Adam, published rate 7,934 (ref.) – –<br>Adam, tuned 5,804 (1.37×) 3,060 (ref.) 1,730 (ref.)<br>NiNo 3,542 (2.24×) 3,200 (0.96×) 1,450 (1.19×)<br>Random decoder 5,656 (1.40×) 3,230 (0.95×) 2,070 (0.84×)<br>Theta-200M 3,534 (2.25×) 2,860 (1.07×) 1,780 (0.97×)<br>Theta-1B 5,037 (1.58×) 3,150 (0.97×) 1,430 (1.21×)<br>Theta-3B 3,766 (2.11×) 2,540 (1.20×) 1,400 (1.24×)<br>Theta-200M + shell 2,822 (2.81×) 2,650 (1.15×) 1,420 (1.22×)<br>Theta-1B + shell 4,614 (1.72×) 2,970 (1.03×) 1,320 (1.31×)<br>Theta-3B + shell 3,534 (2.25×) 2,690 (1.14×) 1,280 (1.35×)<br>0 4k 8k 0 1.5k 3k 0 1k 2k<br>steps to the target accuracy steps to the target accuracy steps to the target accuracy|–|1,7<br>1,450|30 (ref.)<br>(1.19×)<br>2,070 (0.84×)<br>780 (0.97×)<br>(1.21×)<br>(1.24×)<br>(1.22×)<br>1.31×)<br>.35×)|
|---|---|---|---|
|0<br>4k<br>8k<br>steps to the target accuracy<br>Adam, published rate<br>Adam, tuned<br>NiNo<br>Random decoder<br>Theta-200M<br>Theta-1B<br>Theta-3B<br>Theta-200M + shell<br>Theta-1B + shell<br>Theta-3B + shell<br>7,934 (ref.)<br>5,804 (1.37×)<br>3,542 (2.24×)<br>5,656 (1.40×)<br>3,534 (2.25×)<br>5,037 (1.58×)<br>3,766 (2.11×)<br>**2,822 (2.81×)**<br>4,614 (1.72×)<br>3,534 (2.25×)<br>0<br>1.5k<br>3k<br>steps to the target accuracy<br>–<br>3,060 (ref.)<br>3,200 (0.96×)<br>3,230 (0.95×)<br>2,860 (1.07×)<br>3,150 (0.97×)<br>**2,540 (1.20×)**<br>2,650 (1.15×)<br>2,970 (1.03×)<br>2,690 (1.14×)<br>0<br>1k<br>2k<br>steps to the target accuracy<br>–<br>1,730 (ref.)<br>1,450 (1.19×)<br>2,070 (0.84×)<br>1,780 (0.97×)<br>1,430 (1.21×)<br>1,400 (1.24×)<br>1,420 (1.22×)<br>1,320 (1.31×)<br>**1,280 (1.35×)**||||
|0<br>4k<br>8k<br>steps to the target accuracy<br>Adam, published rate<br>Adam, tuned<br>NiNo<br>Random decoder<br>Theta-200M<br>Theta-1B<br>Theta-3B<br>Theta-200M + shell<br>Theta-1B + shell<br>Theta-3B + shell<br>7,934 (ref.)<br>5,804 (1.37×)<br>3,542 (2.24×)<br>5,656 (1.40×)<br>3,534 (2.25×)<br>5,037 (1.58×)<br>3,766 (2.11×)<br>**2,822 (2.81×)**<br>4,614 (1.72×)<br>3,534 (2.25×)<br>0<br>1.5k<br>3k<br>steps to the target accuracy<br>–<br>3,060 (ref.)<br>3,200 (0.96×)<br>3,230 (0.95×)<br>2,860 (1.07×)<br>3,150 (0.97×)<br>**2,540 (1.20×)**<br>2,650 (1.15×)<br>2,970 (1.03×)<br>2,690 (1.14×)<br>0<br>1k<br>2k<br>steps to the target accuracy<br>–<br>1,730 (ref.)<br>1,450 (1.19×)<br>2,070 (0.84×)<br>1,780 (0.97×)<br>1,430 (1.21×)<br>1,400 (1.24×)<br>1,420 (1.22×)<br>1,320 (1.31×)<br>**1,280 (1.35×)**||1,<br>1,430<br>1,400<br>1,420<br>1,320 (<br>**1,280 (1**|1,<br>1,430<br>1,400<br>1,420<br>1,320 (<br>**1,280 (1**|
|0<br>4k<br>8k<br>steps to the target accuracy<br>Adam, published rate<br>Adam, tuned<br>NiNo<br>Random decoder<br>Theta-200M<br>Theta-1B<br>Theta-3B<br>Theta-200M + shell<br>Theta-1B + shell<br>Theta-3B + shell<br>7,934 (ref.)<br>5,804 (1.37×)<br>3,542 (2.24×)<br>5,656 (1.40×)<br>3,534 (2.25×)<br>5,037 (1.58×)<br>3,766 (2.11×)<br>**2,822 (2.81×)**<br>4,614 (1.72×)<br>3,534 (2.25×)<br>0<br>1.5k<br>3k<br>steps to the target accuracy<br>–<br>3,060 (ref.)<br>3,200 (0.96×)<br>3,230 (0.95×)<br>2,860 (1.07×)<br>3,150 (0.97×)<br>**2,540 (1.20×)**<br>2,650 (1.15×)<br>2,970 (1.03×)<br>2,690 (1.14×)<br>0<br>1k<br>2k<br>steps to the target accuracy<br>–<br>1,730 (ref.)<br>1,450 (1.19×)<br>2,070 (0.84×)<br>1,780 (0.97×)<br>1,430 (1.21×)<br>1,400 (1.24×)<br>1,420 (1.22×)<br>1,320 (1.31×)<br>**1,280 (1.35×)**||||
|0<br>4k<br>8k<br>steps to the target accuracy<br>Adam, published rate<br>Adam, tuned<br>NiNo<br>Random decoder<br>Theta-200M<br>Theta-1B<br>Theta-3B<br>Theta-200M + shell<br>Theta-1B + shell<br>Theta-3B + shell<br>7,934 (ref.)<br>5,804 (1.37×)<br>3,542 (2.24×)<br>5,656 (1.40×)<br>3,534 (2.25×)<br>5,037 (1.58×)<br>3,766 (2.11×)<br>**2,822 (2.81×)**<br>4,614 (1.72×)<br>3,534 (2.25×)<br>0<br>1.5k<br>3k<br>steps to the target accuracy<br>–<br>3,060 (ref.)<br>3,200 (0.96×)<br>3,230 (0.95×)<br>2,860 (1.07×)<br>3,150 (0.97×)<br>**2,540 (1.20×)**<br>2,650 (1.15×)<br>2,970 (1.03×)<br>2,690 (1.14×)<br>0<br>1k<br>2k<br>steps to the target accuracy<br>–<br>1,730 (ref.)<br>1,450 (1.19×)<br>2,070 (0.84×)<br>1,780 (0.97×)<br>1,430 (1.21×)<br>1,400 (1.24×)<br>1,420 (1.22×)<br>1,320 (1.31×)<br>**1,280 (1.35×)**||||
|0<br>4k<br>8k<br>steps to the target accuracy<br>Adam, published rate<br>Adam, tuned<br>NiNo<br>Random decoder<br>Theta-200M<br>Theta-1B<br>Theta-3B<br>Theta-200M + shell<br>Theta-1B + shell<br>Theta-3B + shell<br>7,934 (ref.)<br>5,804 (1.37×)<br>3,542 (2.24×)<br>5,656 (1.40×)<br>3,534 (2.25×)<br>5,037 (1.58×)<br>3,766 (2.11×)<br>**2,822 (2.81×)**<br>4,614 (1.72×)<br>3,534 (2.25×)<br>0<br>1.5k<br>3k<br>steps to the target accuracy<br>–<br>3,060 (ref.)<br>3,200 (0.96×)<br>3,230 (0.95×)<br>2,860 (1.07×)<br>3,150 (0.97×)<br>**2,540 (1.20×)**<br>2,650 (1.15×)<br>2,970 (1.03×)<br>2,690 (1.14×)<br>0<br>1k<br>2k<br>steps to the target accuracy<br>–<br>1,730 (ref.)<br>1,450 (1.19×)<br>2,070 (0.84×)<br>1,780 (0.97×)<br>1,430 (1.21×)<br>1,400 (1.24×)<br>1,420 (1.22×)<br>1,320 (1.31×)<br>**1,280 (1.35×)**||||
|0<br>4k<br>8k<br>steps to the target accuracy<br>Adam, published rate<br>Adam, tuned<br>NiNo<br>Random decoder<br>Theta-200M<br>Theta-1B<br>Theta-3B<br>Theta-200M + shell<br>Theta-1B + shell<br>Theta-3B + shell<br>7,934 (ref.)<br>5,804 (1.37×)<br>3,542 (2.24×)<br>5,656 (1.40×)<br>3,534 (2.25×)<br>5,037 (1.58×)<br>3,766 (2.11×)<br>**2,822 (2.81×)**<br>4,614 (1.72×)<br>3,534 (2.25×)<br>0<br>1.5k<br>3k<br>steps to the target accuracy<br>–<br>3,060 (ref.)<br>3,200 (0.96×)<br>3,230 (0.95×)<br>2,860 (1.07×)<br>3,150 (0.97×)<br>**2,540 (1.20×)**<br>2,650 (1.15×)<br>2,970 (1.03×)<br>2,690 (1.14×)<br>0<br>1k<br>2k<br>steps to the target accuracy<br>–<br>1,730 (ref.)<br>1,450 (1.19×)<br>2,070 (0.84×)<br>1,780 (0.97×)<br>1,430 (1.21×)<br>1,400 (1.24×)<br>1,420 (1.22×)<br>1,320 (1.31×)<br>**1,280 (1.35×)**||||
|0<br>4k<br>8k<br>steps to the target accuracy<br>Adam, published rate<br>Adam, tuned<br>NiNo<br>Random decoder<br>Theta-200M<br>Theta-1B<br>Theta-3B<br>Theta-200M + shell<br>Theta-1B + shell<br>Theta-3B + shell<br>7,934 (ref.)<br>5,804 (1.37×)<br>3,542 (2.24×)<br>5,656 (1.40×)<br>3,534 (2.25×)<br>5,037 (1.58×)<br>3,766 (2.11×)<br>**2,822 (2.81×)**<br>4,614 (1.72×)<br>3,534 (2.25×)<br>0<br>1.5k<br>3k<br>steps to the target accuracy<br>–<br>3,060 (ref.)<br>3,200 (0.96×)<br>3,230 (0.95×)<br>2,860 (1.07×)<br>3,150 (0.97×)<br>**2,540 (1.20×)**<br>2,650 (1.15×)<br>2,970 (1.03×)<br>2,690 (1.14×)<br>0<br>1k<br>2k<br>steps to the target accuracy<br>–<br>1,730 (ref.)<br>1,450 (1.19×)<br>2,070 (0.84×)<br>1,780 (0.97×)<br>1,430 (1.21×)<br>1,400 (1.24×)<br>1,420 (1.22×)<br>1,320 (1.31×)<br>**1,280 (1.35×)**||||



**Figure** **15.** **Latent** **optimization** **on** **the** **three** **tasks:** steps to the target test accuracy (median of 10 seeds) and, in
parentheses, the speedup over the reference Adam of each task (“ref.”). Hatched bars: with the shell constraint. Same
numbers as Table 5.


30

