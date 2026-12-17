# Qwen-Image-2.1: A General, Fast, and Strong Open Image Generation Foundation Model
PDF: https://arxiv.org/pdf/2612.18943
Source: https://arxiv.org/pdf/2612.18943
Kind: pdf
Fetched: 2026-12-17T09:15:25.046857+00:00
Tool: pdfparse

## **Qwen-Image-2.1: A General, Fast, and Strong** **Open Image Generation Foundation Model**

Qwen-Image Team


[https://qwen.ai](https://qwen.ai)
[https://huggingface.co/Qwen/Qwen-Image-2.1](https://huggingface.co/Qwen/Qwen-Image-2.1)
[https://modelscope.cn/models/Qwen/Qwen-Image-2.1](https://modelscope.cn/models/Qwen/Qwen-Image-2.1)
[https://github.com/QwenLM/Qwen-Image-2.1](https://github.com/QwenLM/Qwen-Image-2.1)


**Abstract**


Existing open image generation models excel in specific verticals such as text rendering, portraits, and aesthetics. Although proprietary models demonstrate preliminary
general-purpose generation capability, their pipelines are opaque, often agentic, and
computationally heavy. This leaves the open-source community in need of a general, fast,
and strong foundation model. To this end, we present **Qwen-Image-2.1**, a foundation
model that unifies text-to-image generation, single- and multi-image editing, and transparent image generation in a single framework. To support general image generation,
we use latent-aligned RGB and RGBA VAEs, allowing a model trained in the RGB latent
space to adopt the RGBA decoder without retraining. Building on this alignment, we
propose Decoupled RGB–RGBA Post-Training: raster-centric reinforcement learning
and transparency-aware continual training proceed separately, and on-policy distillation
unifies their capabilities, preserving RGB quality gains without RGBA-specific rewards.
For fast inference, we design a hybrid-granularity causal attention: textual tokens follow
a token-level causal mask to preserve semantic coherence, while image tokens use a
chunk-level causal mask, which allows the input images and editing instructions to be
pre-computed once as a static KV cache and reused across all denoising steps, thereby
reducing inference latency. For 1024 _×_ 1024 generation with eight same-resolution reference images, this yields a 6.70 _×_ end-to-end speedup over the full-attention baseline. The
resulting model delivers strong performance, ranking first among open-source models
on both text-to-image and single-image editing in LMArena.



**Art**

|alistic &<br>nematic<br>10|Text Re<br>130<br>1250<br>1200<br>1150<br>1100<br>1050<br>00|
|---|---|
|**, Anime**<br>** Fantasy**<br>|**3D Imag**<br>**& Model**<br>|



**Qwen-Image-2.1**


HunyuanImage 3.0


HiDream-O1-Image



**Text-to-Image**


**Portraits**



**Single Image Editing**


**Portraits**

|alistic &<br>nematic<br>11|Text Re<br>1400<br>1350<br>1300<br>1250<br>1200<br>1150<br>00|
|---|---|
|**, Anime**<br>** Fantasy**<br>|**3D Imag**<br>**& Model**<br>|



**Product, Branding**
**& Commercial Design**



**Art**


**Qwen-Image-2.1**





**Overall**





**Overall**







**Product, Branding**
**& Commercial Design**



Ideogram 4.0 Quality


FLUX.2 dev


Krea 2 Turbo



Cosmos3-Super-Text2Image-Agentic


Qwen-Image-2512


Z-Image-Turbo



Qwen-Image-Edit-2511



Qwen-Image-Edit


FLUX.2 dev



HunyuanImage 3.0 Instruct


FLUX.2 Klein 9B



Figure 1: **LMArena performance of Qwen-Image-2.1.** Elo scores (higher is better, accessed on November 2, 2026) for
text-to-image generation (left) and single-image editing (right). Qwen-Image-2.1 leads open-source models overall
and across all seven categories.


1

![](../images/source-p2-1.png)

Figure 2: **Showcase of Qwen-Image-2.1.** Examples span photorealistic portraits and scenes, stylized illustrations,
product imagery, and text-rich graphic layouts. The bottom two rows show transparent image generation, with
checkerboard backgrounds indicating transparency.


2

![](../images/source-p3-1.png)

Figure 3: **Showcase of Qwen-Image-2.1.** Examples illustrate single- and multi-image editing, including referencebased composition and localized modifications. The bottom rows demonstrate transparent image editing and image
matting; checkerboard backgrounds indicate transparency.


3

**1** **Introduction**


Image generation has witnessed remarkable progress in recent years [19; 39; 76; 9; 68]. Modern flowbased models can synthesize photorealistic images, render complex text, and follow intricate editing
instructions, enabling a wide range of creative and productive applications.


Open-source image generation models have achieved impressive results in specific verticals: QwenImage [76] excels at text rendering, Qwen-Image-Edit [65] at image editing, Krea 2 [38] at portrait
photography, Z-Image [7] at aesthetics, and LayerDiffuse [94] at transparent image generation. However,
these models are often specialists: while stunning in specific domains, their general-purpose generation
capabilities remain limited, making it difficult for them to accommodate the broad spectrum of real-world
image generation needs.


In contrast, closed-source models [56; 58; 14; 15; 68] have demonstrated preliminary general-purpose
generation capabilities. However, it remains unclear whether these services rely on tool invocation or the
orchestration of multiple models, which makes it difficult for the community to analyze the underlying
sources of their performance and to conduct further development and research. Moreover, such systems
are typically very heavy—for example, GPT Image 2 [58] takes 123 seconds to generate a single image,
limiting their use in latency-sensitive creative scenarios such as interactive design.


These observations point to a clear gap: _the_ _community_ _urgently_ _needs_ _a_ _general,_ _fast,_ _and_ _strong_ _open_
_image generation foundation model._ To address this gap, we present **Qwen-Image-2.1**, a foundation model
built around these three goals: (1) **General** . We aim to build a single model that unifies text-to-image
generation, single- and multi-image editing, and transparent image generation (see Figures 2 and 3).
A key obstacle is that transparent data are scarce and no reward models exist for RGBA images. We
address this with a pair of latent-aligned RGB and RGBA VAEs, such that a model trained in the RGB
latent space can operate with the RGBA VAE without retraining. This enables Decoupled RGB–RGBA
Post-Training: starting from a shared RGB base model, one branch improves raster-centric generation
quality through reinforcement learning with existing rewards, while the other learns transparency-aware
tasks. On-policy distillation then combines their capabilities into a single unified model. (2) **Fast** . We
aim to develop a lightweight and efficient model, reducing both inference latency and cost. From the
architecture perspective, we design a hybrid-granularity causal attention that treats text and images
differently. Textual tokens follow a conventional token-level causal mask to preserve coherent semantic
understanding, while image tokens use a chunk-level causal mask. Combined with KV cache reuse, the
input images and instructions serve as a static context that is pre-computed once at the first denoising
step and cached thereafter, thereby improving inference efficiency. (3) **Strong** . Qwen-Image-2.1 ranks first
among open-source models on both text-to-image generation and single-image editing on LMArena in
overall Elo and all seven categories (as shown in Figure 1) and narrows the gap to closed-source systems.


We summarize our contributions as follows:


  - We release **Qwen-Image-2.1**, an open image generation model that unifies text-to-image generation, single-/multi-image editing, and transparent image generation, providing the community
with a general, fast, and strong foundation for further research and development.

  - We introduce a hybrid-granularity causal attention mechanism, with token-level causal masking
for text and chunk-level causal masking for images, enabling KV cache reuse of the static context
across denoising steps, thereby improving inference efficiency.

  - We propose Decoupled RGB–RGBA Post-Training: raster-centric reinforcement learning and
transparency-aware continual training optimize separate models initialized from a shared RGB
base. On-policy distillation then unifies their capabilities in a single model, preserving the RGB
RL gains without requiring RGBA-specific rewards.

  - Extensive experiments show that Qwen-Image-2.1 achieves state-of-the-art results among opensource models on different tasks.


**2** **Related Work**


**2.1** **Raster-Centric Image Synthesis**


Modern image generation models learn to transport Gaussian noise to the image distribution through
diffusion and flow-based frameworks [27; 69; 48; 52]. Latent Diffusion models [67; 60] move the generation
process from pixel space to a compressed latent space of an autoencoder [35], thereby reducing memory
and computation costs. Diffusion Transformer backbones [73; 59] further enable scalability to billions of
parameters [13; 46; 19; 76; 9].


4

Image editing has also been advanced by higher-quality editing datasets [93; 91] and dedicated editing
models [3; 74; 51]. Among them, Qwen-Image-Edit [76] incorporates both high-level semantic features
from vision-language models and low-level reconstructive features from autoencoders to improve both
visual fidelity and semantic alignment. Similarly, FLUX.1 Kontext [41] appends the VAE features of the
reference image to the target tokens along the sequence dimension. Since such in-context conditioning
needs no task-specific modules, a growing number of models unify both generation and editing with a
single unified framework [81; 77; 79; 41; 76; 20; 88].


Among these works, open-source models such as FLUX [39; 40], Qwen-Image [76], HiDream-I1 [8],
Z-Image [7], and Krea 2 [38] push quality in specific aspects, while closed-source systems such as GPT
Image [56; 58], Nano Banana [14; 15], and Seedream [22; 68] lead in general capability, although their
technical details are not publicly available. In contrast, we target general-purpose capabilities in an open
and fast model.


**2.2** **Transparency-Aware Image Synthesis**


Transparency is an essential property in reusable visual assets: with an alpha channel, an element can be
placed on any background, stacked with other layers, and edited on its own. Most RGBA generators are
adapted from RGB generators, either by finetuning [94; 75; 90] or post-processing [62]. Image matting,
which estimates the alpha channel from a given image, has also been extensively studied [43; 84; 33; 80; 85].
Meanwhile, multilayer image generation [95; 30; 21; 61; 29; 28; 49] and decomposition [12; 87] have been
explored to support more flexible editing and compositionality. For instance, Qwen-Image-Layered [87]
introduces an end-to-end framework that can decompose an image into a variable number of layers. More
recently, Qwen-Image-Layered 1.5 [88] unified image generation and editing with native transparency
awareness, supporting both raster-centric and transparency-aware tasks. Compared to this work, QwenImage-2.1 not only improves inference efficiency, but also explores how to integrate reinforcement
learning gains into such unified models.


**2.3** **Efficient Inference with KV Cache**


KV caching is a standard technique in autoregressive Transformer decoding [73]. In autoregressive video
generation, block-causal attention [89; 31; 50; 83] has been adopted to enable KV caching of previous
frames, thereby enabling fast streaming generation. However, in image generation and editing, the input
text and images are usually concatenated with the noisy latent and processed with full attention at all
denoising steps [41; 76]. Our hybrid-granularity causal attention and timestep-invariant conditioning
make the condition static across timesteps so that it is computed once and reused, thereby increasing
inference efficiency.


**3** **Architecture**


As shown on the left of Figure 4, Qwen-Image-2.1 consists of three components: (1) a pair of latent-aligned
RGB and RGBA VAEs, where the RGB VAE is used for raster pretraining and reinforcement learning, and
the RGBA VAE is used for transparency-aware continual training and retained in the final model; (2) a
Qwen3-VL-8B [2] that encodes the input images together with the user prompt; and (3) a 7B single-stream
causal multimodal diffusion transformer (Causal-MMDiT) that denoises the noisy target latent.


**3.1** **Latent-Aligned RGB and RGBA VAEs**


We aim to build a single model that unifies both raster-centric and transparency-aware image generation.
However, transparent data are scarce and no reward model accepts RGBA inputs, so most capabilities
have to be acquired in the raster pretraining and reinforcement learning. To introduce transparency
afterwards without relearning these capabilities, we use a pair of RGB and RGBA VAEs with aligned
latent spaces. We first train an RGB VAE with a visual foundation model (VFM) alignment loss [86], which
regularizes the latent space towards pretrained semantic features. We then extend its input and output
layers to four channels and continue training on both opaque and transparent images with the alphaaware VFM alignment loss [88], which composites RGBA images over white and black backgrounds
before extracting VFM features. Since they are anchored to the same semantic feature space, we observe
that the latent spaces of the two VAEs remain closely aligned. Empirically, a diffusion model trained in
the RGB VAE can operate with the RGBA VAE without retraining: for opaque content, the RGBA decoder
preserves the visual appearance with an almost all-one alpha channel (Figure 5). It allows us to conduct
raster pretraining and reinforcement learning with the RGB VAE, and to switch to the RGBA VAE only
when introducing transparency-aware tasks.


5

**K**



![](../images/source-p6-1.png)



![](../images/source-p6-2.png)



**Q**









![](../images/source-p6-3.png)



**System**

**Prefix**


**Input**
**Images**


**User**
**Prompt**


**Target**

**Image**

















**System Prefix** **Input Images** **User Prompt**



**Input Images**



**Target Image**



**Hybrid-Granularity Causal Attention Mask**



Figure 4: **Architecture of Qwen-Image-2.1.** **Left** : The user prompt and the input images are encoded by Qwen3-VL8B, and the input images are additionally encoded by an RGBA VAE. Text features, input-image latents, and the
noisy latent form one interleaved sequence. **Right** : Hybrid-granularity causal attention mask where text tokens use
a token-level causal mask, while every image forms a chunk that is bidirectional inside and causal across chunks.
During inference, the conditional prefix is cached and reused across denoising steps.


Figure 5: **Replacing the RGB VAE with the RGBA VAE.** Each pair compares outputs generated by the same diffusion
model trained on the RGB VAE, while changing the VAE decoder. The replacement of the RGB VAE with the RGBA
VAE preserves the visual appearance of opaque content.


**3.2** **Multimodal Condition Encoding**


All tasks are handled by the same model and differ in the number of input images _K_ _≥_ 0: text-to-image
generation corresponds to _K_ = 0, single-image editing to _K_ = 1, and multi-image editing to _K_ _>_ 1.


The user prompt and the input images are fed into Qwen3-VL-8B, where the input images are composited
over a white background to get three-channel inputs. We take the final hidden states as the condition
features. Because the language model is causal, the text tokens that follow an image have attended to its
visual features, so the user prompt features are already grounded in the input images. We then replace
the visual hidden states from Qwen3-VL with the VAE latent tokens to provide reconstructive features.
The resulting condition sequence reads


_C_ = [ **u** ; **z** 1 _· · ·_ **z** _K_ ; **c** ] (1)


where **u** denotes the system prefix, **z** _k_ the latent tokens of the _k_ -th input image, and **c** the user prompt.


**3.3** **Causal-MMDiT**


The Causal-MMDiT is a single-stream transformer with 7B parameters, where text and image tokens are
concatenated into one sequence and processed with shared weights in every block. We train it with flow
matching [48; 52]: given the clean target latent **x** 0 and Gaussian noise _**ϵ**_, the noisy latent **x** _t_ and velocity
**v** _t_ at timestep _t_ _∈_ [0, 1] are defined as:


**x** _t_ = (1 _−_ _t_ ) **x** 0 + _t_ _**ϵ**_, **v** _t_ = _**ϵ**_ _−_ **x** 0. (2)


The model **v** _θ_ is trained to predict the velocity:



![](../images/source-p6-4.png)

![](../images/source-p6-5.png)

![](../images/source-p6-6.png)

_L_ = **E** _t_, _C_, **x** 0, _**ϵ**_ **v** _θ_ ( _C_, **x** _t_, _t_ ) _−_ **v** _t_



![](../images/source-p6-7.png)

2
(3)



![](../images/source-p6-8.png)

![](../images/source-p6-9.png)

**Hybrid-granularity causal attention.** Text and image have fundamentally different structures: text is
sequential and its meaning depends on word order, whereas an image is a 2D signal whose tokens are


6

best modeled jointly. We therefore apply causal attention at two granularities (as shown on the right of
Figure 4). Let _b_ ( _i_ ) be the index of the image chunk that token _i_ belongs to, with _b_ ( _i_ ) = _−_ 1 for text tokens.
Query _i_ may attend to key _j_ if and only if


_j ≤_ _i_ _∨_ _b_ ( _i_ ) = _b_ ( _j_ ) _≥_ 0 (4)


For text tokens, they can only see themselves and the preceding tokens, which matches the causal
pretraining of the text encoder and keeps semantic understanding coherent. Because the instruction
follows the input images, instruction tokens can attend to all input images.


Each input image and the target image forms a chunk whose tokens attend to each other bidirectionally,
while attention across chunks remains causal. Multiple input images are separate chunks: a later image
attends to earlier ones but not vice versa. The target image chunk is placed last and therefore attends to
the whole sequence, whereas no context token attends to the target latent.



200


100


0



|Col1|Col2|Qwen<br>Qwen<br>Qwen|-Image-2<br>-Image-2<br>-Image-2|.0<br>.1, no KV<br>.1, KV ca|cache<br>che|Col7|Col8|Col9|Col10|Col11|
|---|---|---|---|---|---|---|---|---|---|---|
||||||||||||
||||||||||||
||||||||||||


0 1 2 3 4 5 6 7 8
Reference images ( _K_ )



Figure 6: **Inference latency comparison.** Qwen-Image-2.0 uses full attention, while Qwen-Image-2.1 utilizes hybridgranularity causal attention. Both the output and the reference images have a resolution of 1024 _×_ 1024. We report
end-to-end latency with 40 sampling steps on an NVIDIA H800 GPU.


**Timestep-invariant** **condition** **prefix** **and** **KV** **cache.** The hybrid-granularity causal attention mask
prevents the condition prefix _C_ from attending to the noisy target. However, timestep-dependent
modulation can still change its hidden states across different denoising steps, making it impossible to
reuse the prefix KV cache. To make the prefix representations timestep-invariant, we modulate all prefix
tokens, including text and input images, with the embedding of a fixed timestep _t_ = 0, while target tokens
use the embedding of the current timestep _t_ . As a result, the keys and values of the prefix tokens in every
layer are identical at all denoising steps. During sampling, the first step processes the full sequence and



stores the keys and values of the condition prefix _{_ **K** [(] _[l]_ [)]




[(] _C_ _[l]_ [)][,] **[ V]** _C_ [(] _[l]_ [)]



_C_ _[}]_ _l_ _[L]_



stores the keys and values of the condition prefix _{_ **K** _C_ [,] **[ V]** _C_ _[}]_ _l_ =1 [.] [Each subsequent step only processes]

the target tokens, whose queries attend to the concatenation of the cached prefix and the target itself,
thereby improving inference efficiency.


Let _Nc_ and _Nx_ be the numbers of condition and target tokens. Without caching, every denoising step
processes _Nc_ + _Nx_ tokens and attention costs _O_ (︁( _Nc_ + _Nx_ )2)︁. With caching, the token-wise layers (QKV



(︁( _Nc_ + _Nx_ )2)︁



processes _Nc_ + _Nx_ tokens and attention costs _O_ ( _Nc_ + _Nx_ ) . With caching, the token-wise layers (QKV

projections and FFN) process only _Nx_ tokens and attention costs _O_ (︁ _Nx_ ( _Nc_ + _Nx_ ))︁ in every step after the



(︁



_Nx_ ( _Nc_ + _Nx_ )



)︁



projections and FFN) process only _Nx_ tokens and attention costs _O_ _Nx_ ( _Nc_ + _Nx_ ) in every step after the

first. Figure 6 compares inference latency as the number of reference images increases. For a 1024 _×_ 1024
output conditioned on eight reference images of the same resolution, cached causal attention reduces
end-to-end latency from 250.3 s with full attention and 198.9 s with uncached causal attention to 37.4 s,
yielding speedups of 6.70 _×_ and 5.33 _×_, respectively.



**4** **Training Pipeline**


**4.1** **RGB Pretraining**


We first build a shared RGB base model by adapting Qwen-Image-2.0 [96] from full attention to hybridgranularity causal attention, using the RGB VAE and the flow-matching objective in §§ 3.3. The resulting
base model provides shared visual generation and instruction-following capabilities for subsequent RGB
and RGBA post-training.


7

![](../images/source-p8-1.png)















Figure 7: **Qwen-Image-2.1 training pipeline.** A shared RGB pretrained model initializes two branches: raster-centric
reinforcement learning and transparency-aware continual training. On-policy distillation combines their capabilities
into the final model.


**4.2** **Decoupled RGB–RGBA Post-Training**


Transparent data are scarce, and no reward models exist for RGBA images. As shown in Figure 7, we
accommodate this dilemma through separate RGB and RGBA post-training initialized from the shared
RGB base. The RGB branch optimizes specialized experts through reinforcement learning, while the
RGBA branch undergoes transparency-aware continual training. On-policy distillation subsequently
consolidates the resulting models.


**Raster-centric reinforcement learning.** During this stage, we utilize DiffusionNFT [98] to optimize the
shared RGB base model, using the RGB VAE and existing image reward models. This design choice
keeps reward-based quality optimization independent of transparency-aware continual training and
allows it to proceed without RGBA-specific rewards. Specifically, we train three text-to-image experts,
focusing on overall aesthetics and realism (T2I-General), facial attractiveness and fine-grained portrait
details (T2I-Portrait), and realistic and accurate text rendering (T2I-Text). We also train a model for image
editing (Edit-General) to optimize instruction-following and visual-consistency capabilities.


**Transparency-aware continual training.** During this stage, we initialize the RGBA branch from the RGB
base model, replace the RGB VAE with its latent-aligned RGBA counterpart, and continue training on
transparency-aware datasets. As discussed in §§ 3.1, this replacement preserves the visual appearance
of opaque outputs, allowing this branch to build on the capabilities learned during RGB pretraining.
Since the RGBA latent representation jointly encodes appearance and transparency, the resulting model
natively supports different transparency-aware tasks, including zero-shot transparent image editing.


**On-policy distillation.** Finally, we consolidate the raster-centric reinforcement learning improvements
and transparency-aware capabilities through on-policy distillation [82]. We initialize the student from
the RGBA branch and use the RGB experts as distillation teachers, replacing their VAEs with the latentaligned RGBA VAE. To preserve transparency-aware capabilities, we additionally use the RGBA model
as an anchor teacher. During distillation, the student generates samples by solving the reverse ODE. The
model is then trained to match the corresponding expert’s velocity prediction at each point along the
ODE trajectory. The final model retains the RGBA VAE for both input encoding and output decoding,
supporting opaque and transparent content within a unified generation and editing framework. This
procedure transfers the quality gains from raster-centric reinforcement learning to the final model without
requiring any RGBA-specific reward models.


**5** **Experiments**


**5.1** **Training Data**


**Raster-centric** **datasets.** To achieve robust general-purpose generation capability, we directly utilize
the dataset from Qwen-Image-2.0 [96], covering diverse domains and tasks, including conventional
text-to-image generation, single-image editing, and multi-image editing.


**Transparency-aware datasets.** We leverage transparent image generation and referring image matting
datasets collected by Qwen-Image-Layered 1.5 [88]. Notably, there are no existing training datasets for
transparent image editing.


8

**5.2** **Implementation Details**


**RGB pretraining.** We train the RGB base in two stages using the Adam optimizer [34]. We first train
at resolutions of 512 and 1024 for 45K steps, with a batch size of 4K and a learning rate of 4 _×_ 10 _[−]_ [5] . We
then continue training for another 9.7K steps at mixed resolutions of 512, 1024, and 2048, reducing the
batch size to 1.5K and the learning rate to 2 _×_ 10 _[−]_ [5] . Throughout RGB pretraining, image generation and
editing data are mixed at a ratio of 6:4.


**Raster-centric reinforcement learning.** We optimize each expert for 10 steps using the Adam optimizer
with a learning rate of 1 _×_ 10 _[−]_ [5] . At each optimization step, we sample 80 prompts and generate 48
rollouts per prompt, each with 40 denoising steps.


**Transparency-aware continual training.** We train the RGBA branch for 7.8K steps at mixed resolutions
of 512, 1024, and 2048, with a batch size of 1,200 and a learning rate of 2 _×_ 10 _[−]_ [5] . During this stage,
raster-centric and transparency-aware datasets are mixed at a ratio of 19:1.


**On-policy** **distillation.** We optimize the student model for 90 steps with a learning rate of 1 _×_ 10 _[−]_ [5] .
At each optimization step, we sample 160 prompts from the teacher-specific training sets, using a
sampling ratio of 11:3:3:2:1 for Edit-General, T2I-General, T2I-Text, T2I-Portrait, and TransparencyAnchor, respectively. The student generates a single rollout per prompt using 40 denoising steps.


**5.3** **Quantitative and Qualitative Results**


**5.3.1** **Text-to-Image Generation**


Table 1: Overall text-to-image generation performance on Qwen-Image-Bench [45].


_Real-world_ _Creative_
**Model** _Quality_ _Aesthetics_ _Alignment_ **Overall**
_Fidelity_ _Generation_


**Closed-source Models**
Kling Image 2.1 [37] 49.11 50.15 49.18 44.74 44.67 48.26
Imagen 4.0 [24] 50.16 52.68 51.64 44.84 47.94 50.29
Imagen 4.0 Ultra [24] 50.90 54.25 54.02 45.59 51.14 51.99
GPT Image 1 [56] 52.34 55.09 56.28 48.14 55.78 54.07
FLUX.2 Pro [40] 52.30 56.94 57.01 47.29 56.18 54.57
FLUX.2 Max [40] 53.64 56.85 57.35 49.35 56.50 55.33
Seedream 4.0 [68] 54.01 58.81 56.64 51.05 58.15 56.21
Seedream 4.5 [4] 54.41 58.72 57.31 51.69 60.64 56.78
Seedream 5.0 Lite [5] 52.55 58.40 58.90 51.92 65.29 57.22
Nano Banana Pro [15] 55.67 60.26 61.25 54.07 66.23 59.45
GPT Image 1.5 [57] 55.14 60.88 61.72 53.95 66.35 59.65
Nano Banana 2 [26] 54.77 61.08 62.40 54.28 67.05 59.82
GPT Image 2 [58] **58.65** **67.53** **65.85** **57.38** **75.23** **64.69**


**Open-source Models**
GLM Image [92] 49.26 50.64 47.90 44.69 45.23 48.19
Qwen-Image [76] 48.44 52.25 50.72 43.16 47.30 49.23
HunyuanImage 3.0 [9] 50.35 53.57 52.00 44.31 49.12 50.81
Qwen-Image-2512 [63] 51.76 54.74 52.72 47.00 50.19 52.06
Boogu-Image-0.1 [11] 50.58 55.20 55.99 47.35 56.74 53.57
MOSS-Image-SFT [55] 54.36 59.44 59.24 52.56 64.88 58.07
Qwen-Image-2.1 **57.28** **62.48** **60.72** **54.47** **66.36** **60.28**


Table 1 presents text-to-image performance on Qwen-Image-Bench [45], where Qwen-Image-2.1 leads all
evaluated open-source models in both the overall score and each of the five dimensions. It achieves an
overall score of 60.28, surpassing MOSS-Image-SFT’s 58.07 by 2.21 points. Improvements over MOSSImage-SFT extend across all five dimensions, including gains of 3.04 points in aesthetics and 1.91 points in
real-world fidelity, indicating that the advantage is not driven by a single aspect of generation. With only
7B parameters, Qwen-Image-2.1 also outperforms several evaluated closed-source systems, including
GPT Image 1.5 and Nano Banana 2, in overall score, demonstrating competitive performance against
leading proprietary models.


9

The image shows an open illustrated cookbook or recipe journal spread about sushi, rendered in a warm handmade watercolor style on cream, parchment-like paper with visible grain, soft beige aging, subtle stains, and faint ruled notebook lines. A narrow vertical fold divides the two pages at the center, with gentle shadows suggesting a physical open book. At the very top-left edge, a strip of torn blue washistyle tape with white wavy sea motifs overlaps the page border. Nearby, a small coral-orange fish sticker with dark outline, black dot eyes, fins, tail, and scales floats decoratively above the headline, surrounded by small blue outline bubbles and splash droplets. The left page is headed by the large handwritten title "Sushi Roll" in bold coral-red script, centered near the top and emphasized by a long wavy blue
underline. A small orange starfish illustration with darker spots and black outline sits near the upper-right end of the title area, with additional blue bubbles scattered around the margins. Below the title, the ingredients are arranged like labeled illustrations in a loose grid. In the upper-left ingredient group, a wooden bowl filled with glossy white grains of sushi rice is drawn from a slightly elevated angle, with
individual rice kernels shaded in pale cream and gray; its dark ink handwritten caption reads "Sushi Rice" and "2 cups". To its right, several overlapping rectangular dark green-black nori seaweed sheets with wrinkled matte texture are stacked diagonally; the label beneath reads "Nori Sheets" and "4 sheets". In the middle-left, a bright orange salmon fillet with white marbling lines lies horizontally on a pale
shadow wash; the caption reads "Fresh Salmon" and "200g". In the middle-right, a whole cucumber with speckled dark-to-light green skin, small bumps, and a short stem stands upright; the label underneath reads "Cucumber" and "1 whole". In the lower-left-middle, a halved avocado with green flesh, darker peel, and a brown pit is shown front-facing; its caption reads "Avocado" and "1 whole". In the lowerright-middle, a shallow beige ceramic bowl holds tan sesame seeds in a granular mound; the text below reads "Sesame Seeds" and "2 tbsp". Along the bottom-left of the ingredients section, a small glass bottle of soy sauce with dark reddish-brown liquid, transparent reflections, and a cork stopper is tilted slightly; its caption reads "Soy Sauce" and "50 ml". Along the bottom-center/right, a metallic squeeze tube
of wasabi is angled diagonally with beige-green paste emerging from the nozzle; the label reads "Wasabi" and "1 tube". Blue bubble outlines, small star doodles, and tiny blue brush marks decorate the blank spaces around these ingredients without forming any extra readable text. On the right page, the top-right corner has a torn strip of blue patterned washi tape with white wavy lines, placed partly over the page
edge. Beneath it, the step-by-step recipe is laid out as a vertical flowchart made of rounded rectangular panels connected by small curved blue arrows pointing downward. Each panel has a thin hand-drawn colored outline, either muted blue or coral-pink, rounded corners, and a small numbered circular badge in blue outline at the left of the text area. The first panel near the top contains a small wooden bowl of
rice being mixed with a pale wooden rice paddle; its blue circled number reads "1", the heading reads "Step 1" and "Cook Seasoned Rice", and the instruction text reads "Mix rice vinegar," followed by "sugar, and salt" and "into warm rice". A dotted curved arrow leads downward to the second panel, which includes a pair of human hands with light peach skin tones placing a dark nori sheet onto a bamboo
rolling mat; the hands are shown in close-up with slender fingers, neatly manicured pale nails, and a calm working posture. The second step ’ s blue circled number reads "2", the heading reads "Step 2" and "Lay Nori on Mat", and the instruction reads "Place shiny side down" and "on the bamboo mat". The third panel shows close-up hands spreading sticky white rice evenly across a dark nori surface on a bamboo
mat, with the rice forming a rounded layer and leaving space near the far edge; its number reads "3", the heading reads "Step3" and "Step 3 Spread Rice Evenly", and the instruction reads "Leave a 1-inch border" and "at the top edge". The fourth panel shows strips of filling arranged in parallel inside an open roll: orange salmon, green cucumber, and pale avocado sit on rice atop dark nori on the bamboo mat;
the hands are partially visible at the sides adjusting the fillings. Its number reads "4", the heading reads "Step 4" and "Place Fillings", and the instruction reads "Add salmon, cucumber," then "and avocado strips" and "in the center". The fifth panel depicts the rolled sushi being tightly formed with a bamboo mat wrapped around it while hands press gently from the sides; its number reads "5", the heading reads
"Step 5" and "Roll Tightly", and the instruction reads "Lift the mat and roll" and "forward, pressing gently". The sixth panel shows a chef ’ s knife slicing cooked sushi rolls on a cutting board, with one completed outside-in roll showing orange salmon, cucumber, avocado, white rice, and dark seaweed layers; the adult hand holding the knife has light skin and trimmed nails, while the blade is long, silver-gray, and
angled diagonally across the panel. Its number reads "6", the heading reads "Step 6" and "Cut with Wet Knife", and the instruction reads "Wipe blade with a" and "wet cloth between cuts". The seventh panel at the lower-right displays the finished plate of sushi rolls: several cut rolls topped with roe, sesame seeds, salmon, and garnishes sit on a pale dish, with folded pickled ginger slices and shredded green
garnish nearby. Its number reads "7", the heading reads "Step 7" and "Plate Beautifully", and the instruction reads "Arrange on a dish" and "with pickled ginger". A small coral-orange fish sticker appears near the lower-left side of the right page, echoing the fish sticker on the left page. Near the bottom-right of the right page, a large red square seal-style stamp with rough ink texture contains the Japanese
characters " 手作り ", reinforcing the handmade theme. Throughout both pages, the typography combines casual handwritten dark gray captions with coral-red calligraphic titles and headings, while the borders, arrows, bubbles, tape, starfish, and fish stickers use a coordinated palette of deep ocean blue, cream, wood brown, green, orange, and coral. The overall composition is a friendly instructional cooking
diagram designed like a scrapbook page, balancing detailed food illustrations with decorative seaside-themed stationery elements.


这是一张北宋时期承天寺庭院夜游场景的真实照片，展现了苏轼与友人张怀民在月下漫步的旷达意境，画面呈现出电影级的高质感古装实景摄影风格。构图采用宽幅横向视角，镜头高度约在人物胸部位置，以平视略俯的角度展现庭院的空旷与月光的清透。夜空深邃纯净，没有一丝云彩，一轮皎洁的明月高悬于画面右上方，洒下如积水般澄澈空明的清冷月光，将整个庭院照得
宛如白昼。庭院地面铺设着大面积平整的青石板，历经岁月打磨的石板表面在强烈的月光照射下，泛着微凉的泛白光泽与细腻的石材纹理。庭院中种植着茂密的翠竹与苍劲的柏树，月光穿过细密的竹叶与柏树虬结枝干的缝隙，在青石板上投射出清晰、交错纵横的深色阴影。这些阴影浓淡相宜，边缘锐利，宛如水中随波摇曳的藻荇，完美再现了“水中藻、荇交横，盖竹柏影也”
的视觉奇观。画面中景偏左的位置，两位身着北宋文人服饰的男子正结伴在庭院中缓步徐行。左侧为苏轼，他年约五十上下，体态微丰，面容豁达开朗，留着标志性的浓密短须，眼角带有岁月沉淀的细微皱纹。他头戴黑色软脚幞头，身穿一件月白色的交领宽袖襕衫，腰间系着素色丝绦。衣料在月光下呈现出细腻的丝绸纹理与自然的垂坠褶皱，受光面泛着柔和的光泽。他双手
自然垂于身侧，微微仰起头，目光望向夜空中的明月，神态悠然自得，透着一种超然物外的从容与旷达。右侧稍后方是张怀民，他比苏轼略显年轻清瘦，面容温和儒雅，下颌线条清晰。他头戴黑色方巾，身穿一件深青色的圆领长袍，腰间佩戴一枚简单的羊脂玉佩。他双手拢在宽大的袖中，步伐从容，正侧过头与苏轼轻声交谈，两人的互动自然且充满文人雅趣，视线并未看向
镜头，而是沉浸在夜游的意境中。背景是承天寺的古建轮廓，隐约可见重檐歇山顶的殿堂与绵延的回廊。木构建筑的柱子、斗拱和格扇门窗在月光下呈现出深沉的暗红色与暗褐色，瓦当和滴水边缘被月光勾勒出一圈银白色的轮廓线。回廊的檐角挂着一两盏散发着微弱暖黄光晕的纸灯笼，与清冷的月光形成微妙的冷暖对比，增添了夜游的真实感与生活气息。庭院边缘错落有致
地摆放着几块多孔的太湖石，石孔中生长着少许青苔，旁边还种植着几丛宽叶芭蕉，丰富了画面的层次与质感。近景处，几片飘落的竹叶静静地躺在青石板上，边缘被月光勾勒出清晰的轮廓，地面的微小凹凸和灰尘颗粒在侧光下清晰可见，强化了照片的真实物理质感。整体光影设计以高对比度的夜景摄影风格为主，主光源为右上方的高色温冷白月光，在人物面部和衣服受光
面形成柔和但清晰的照明。人物皮肤保留了真实的微纹理、毛孔以及细微的肤色不均，绝无塑料感或过度磨皮的AI痕迹，胡须的根根分明与布料的经纬细节均清晰可辨。暗部细节丰富，竹柏的阴影深邃而不死黑。镜头采用85mm 中等焦距，光圈适中，景深控制得当，确保人物与地面的竹柏阴影清晰锐利，而背景的寺庙建筑则带有轻微的自然光学虚化，突出了“积水空明”的
静谧氛围。画面色调以清冷的蓝白月光为主调，辅以建筑与灯笼的微弱暖色，色彩过渡自然，没有过度饱和或HDR 滤镜感，完美捕捉了古典文学中那份空灵、澄澈的诗意之美，同时保持了极高的摄影真实度。


A vertically oriented educational chemistry study poster fills the frame, designed like a hand-drawn classroom notes page with a clean white background, thick dark navy-blue outer border, and thin inner navy rectangular border lines. The overall aesthetic is colorful, high-contrast, and hand-lettered in a signature Topper style using marker and watercolor effects. At the top left, a small header in black
handwriting reads "Topper ’ s Notes", accented by short decorative navy strokes radiating from it. Centered across the top is the main lesson heading in large stylized black-and-yellow bold lettering: "Science – Chapter 1:" followed below by the much larger title "Chemical Reactions and Equations". The title has energetic yellow highlighter strokes underneath and small sparkle doodles nearby. At the top right,
inside a small outlined page-number box, the label reads "Page X". Below the header, a wide rounded rectangle framed in dark navy contains a pink brush-stroke highlight banner with the subheading "IMPORTANT CHEMICAL EQUATION:" in black. Inside the same equation panel, the reaction is written very large as "Fe + CuSO₄ → FeSO₄ + Cu". The symbol "Fe" is highlighted in bright orange with an
underline, "CuSO₄" is vivid blue and underlined, "FeSO₄" is bright green and underlined, and "Cu" is metallic bronze and underlined. Beneath the left side of the equation is a lavender rounded label connected by a leader line to the iron component; it says "Reactants" and below it "(before the reaction)", with "Reactants" colored purple and underlined. Beneath the right side is a matching pale-green rounded
label connected by a leader line to the products; it says "Products" and below it "(after the reaction)", with "Products" colored green and underlined. Along the lower part of this equation box are stylized ball-and-stick molecule models and atomic orbital drawings: a silver-gray sphere labeled "Fe" sits left of center, another cluster shows gray, red, and white spheres representing sulfate groups around blue and
green atoms, and a copper-colored sphere appears near the right. Small atom-and-orbit icons sit along the bottom edge of the panel in blue, green, and brown outline styles. The middle portion is enclosed by a large dashed green rounded rectangle titled "REACTIVITY CONCEPT" in green uppercase letters with decorative rays. On the left side of this section, a stepped vertical reactivity-series ladder is drawn
with alternating colored horizontal blocks. From top to bottom it lists "K", "Na", "Ca", "Mg", "Al", "Zn", "Fe" with a green oval callout reading "(More reactive)", then continues downward with "Cu", "Ag", "Hg", "Pt", "Au" with an orange oval callout reading "(Less reactive)". Each step is marked by a dark upward-pointing triangular arrow, showing decreasing reactivity downward. In the central-right area,
full body text as follows: "Iron (Fe) is higher in the reactivity series than Copper (Cu). This makes Iron more reactive." Below this definition is a visual arrow sequence of overlapping circles: orange "Fe" overlaps blue "Cu", followed by a red arrow pointing toward the phrase "→ More displacement ↓ less reactivity". Under it, a prominent statement in dark handwriting reads "More reactive element displaces
less reactive element", emphasized with a bright pink marker underline. On the right, a shield-like badge with a navy outline and light interior contains the bold contrasting font label "DISPLACEMENT REACTION". Below the badge, full body text as follows: "A more reactive element displaces a less reactive element from its compound." The badge includes an internal miniature illustration of circular
electron shells and colored particles, reinforcing the chemistry theme. Directly below the reactivity concept box, a smaller rounded rectangular table titled "PROPERTY COMPARISON" compares Iron and Copper. The table has three columns: "IRON (Fe)", "COPPER (Cu)", and a central property column. Row one reads "Reactivity series position" with Iron shown as "Higher (more reactive)" and Copper
shown as "Lower (less reactive)". Row two reads "Displaces hydrogen from acids" with Iron marked "Yes" and Copper marked "No". Row three reads "Displaced by other metals" with Iron shown as "Displaced by Zn, Mg, Al, etc." and Copper shown as "Displaced by Fe, Zn, Mg, etc.". Row four reads "Oxidation tendency" with Iron shown as "Gets oxidized easily" and Copper shown as "Does not get oxidized
easily". Row five reads "Useful property" with Iron described as "Used where strength & corrosion resistance needed" and Copper described as "Used where conductivity & corrosion resistance needed". The table uses thin navy grid lines, orange tinting for the iron column, pale blue tinting for the copper column, black condensed handwriting, and green checkmarks next to positive traits and red crosses next to
limitations. The lower half introduces a large illustrated experiment section with a cream highlight behind the title "BEFORE/AFTER IRON NAIL EXPERIMENT" in bold dark navy uppercase letters. The section is split visually into a left "Before" state and a right "After" state. On the left, a beaker filled with bright blue solution contains a shiny silver iron nail standing diagonally. The beaker label reads
"CuSO₄(aq)" in blue, and the bottom label near the nail reads "Fe(s)". A rounded annotation box beside the beaker says "Initial State: Blue Solution & Silver Nail". Two glass test tubes stand to the right of this beaker: the upper test tube is filled with blue solution and labeled "CuSO₄(aq)", while the lower one contains a pale green liquid. Red and blue directional arrows connect these visual elements to
explanations: one red arrow points toward the nail with the text "Copper gets deposited", and one blue arrow points toward the liquid with the text "Solution turns pale green". On the right side of the experiment section, another beaker shows the after state with the iron nail now coated in brown copper deposits. Its solution is faded to a pale greenish-blue, and the beaker label reads "FeSO₄(aq)" in green. A
nearby rounded annotation box says "Final State: Pale Green Solution & Brown Coated Nail". To the far right are additional test tubes and ion symbols: a test tube containing blue liquid labeled "CuSO₄(aq)" with the note "Blue colour due to Cu²⁺ ions", and a lower test tube containing pale green liquid labeled "FeSO₄(aq)" with the note "Pale green due to Fe²⁺ ions". Beside them are ion diagrams labeled
"Cu²⁺(aq)" and "Fe²⁺(aq)", shown as colored charged particles encircled by simple electron-shell rings; the copper ion uses blue particles and the iron ion uses green particles. Small sparkles, arrows, and dashed guide lines emphasize the transformation from blue copper sulfate solution to pale green iron sulfate solution. Near the bottom, a horizontal summary strip has a blue star icon followed by the heading
"SUMMARY". Full body text as follows: "In this reaction, Iron (Fe) displaces Copper (Cu) from Copper Sulphate (CuSO₄) solution to form Iron(II) Sulphate (FeSO₄) solution and Copper (Cu)." To the lower left, a bordered key-points box titled "KEY POINTS" lists three starred bullet statements: "Iron is above copper in the reactivity series.", "Fe displaces Cu from CuSO₄ solution.", and "Result: Blue solution
turns pale green; copper metal deposits on iron nail." At the very bottom, inside the footer border, spaced text reads "CHEMISTRY • CHANGE IS EVERYWHERE • TOPPER ’ S NOTES", flanked by small leaf-like ornaments and thin horizontal divider lines. The entire page uses dark navy borders and headings, bright highlighter strokes, watercolor shading, realistic glassware illustrations, and playful scientific


Figure 8: **Qualitative comparison of text-to-image generation.** Text prompts are shown above each row. QwenImage-2.1 demonstrates superior realism, aesthetics, and text fidelity (please zoom in for a detailed view).


Figure 8 complements these quantitative results with qualitative comparisons covering text-rich layouts
and a photographic scene. The text-rich examples highlight the ability of Qwen-Image-2.1 to render
complex textual content with high fidelity while maintaining coherent visual organization, whereas the
photographic example illustrates its strengths in realism and aesthetics. Together, these examples demonstrate improvements over the compared open-source models across both text-intensive compositions and
realistic imagery.


**5.3.2** **Image Editing**


**Single-image editing.** Table 2 presents quantitative results for single-image editing on GEdit [51]. QwenImage-2.1 achieves the highest overall and semantic consistency scores among the evaluated open-source
models in both languages, highlighting its strong instruction-following capability. It also outperforms
several closed-source systems, including Seedream 4.0 and Nano Banana Pro, in overall scores across
both languages. The advantage is particularly clear in semantic consistency: Qwen-Image-2.1 scores 9.123
in English and 9.274 in Chinese, compared with 8.806 and 8.861 for JoyAI-Image-Edit. The corresponding
overall scores improve from 8.290 to 8.366 and from 8.208 to 8.524.


10



![](../images/source-p10-1.png)

![](../images/source-p10-2.png)

![](../images/source-p10-3.png)

![](../images/source-p10-4.png)

![](../images/source-p10-5.png)

![](../images/source-p10-6.png)

![](../images/source-p10-7.png)

![](../images/source-p10-8.png)

![](../images/source-p10-9.png)

![](../images/source-p10-10.png)

![](../images/source-p10-11.png)

![](../images/source-p10-12.png)

![](../images/source-p10-13.png)

![](../images/source-p10-14.png)

![](../images/source-p10-15.png)

Table 2: Overall single-image editing performance on GEdit [51]. SC: Semantic Consistency; PQ: Perceptual Quality;
O: Overall.


**English** _↑_ **Chinese** _↑_
**Model**

**SC** **PQ** **O** **SC** **PQ** **O**


**Multi-image editing.** Table 3 presents quantitative results for multi-image editing on MDMR-Bench [97].
Qwen-Image-2.1 outperforms all evaluated open-source models across all five dimensions, achieving an
overall score of 86.8. It also surpasses several closed-source systems and ranks second overall among
all evaluated models. Notably, Qwen-Image-2.1 achieves the highest following and minimality scores
across open- and closed-source models, demonstrating its strong instruction adherence while minimizing
unintended changes.


Table 3: Overall multi-image editing performance on MDMR-Bench [97].


**Model** **Following** **Consistency** **Composition** **Minimality** **Quality** **Overall**


**Closed-source Models**
GPT Image 1.5 [57] 90.3 72.1 85.9 56.8 85.6 77.5
Seedream 4.0 [68] 85.3 73.4 80.7 69.7 82.8 77.8
Seedream 5.0 [5] 86.2 74.0 81.1 71.5 84.3 78.8
Nano Banana 2 [26] 88.0 82.0 81.2 72.1 84.1 81.2
Nano Banana Pro [15] **91.2** 84.6 83.9 80.4 87.0 85.1
GPT Image 2 [58] 90.1 **87.4** **90.8** **84.5** **93.2** **88.8**


**Open-source Models**
OmniGen2 [77] 30.1 22.2 34.6 21.1 42.1 28.6
DreamOmni2 [78] 43.9 31.0 49.8 33.1 63.0 41.9
BAGEL [16] 37.3 40.7 34.7 58.1 39.8 41.9
Qwen-Image-Edit [76] 47.7 46.4 51.5 49.1 61.3 49.9
FLUX.2 [40] 46.5 50.0 51.1 51.5 63.8 51.3
Qwen-Image-2.1 **92.8** **86.5** **83.4** **86.5** **84.8** **86.8**


11



![](../images/source-p11-1.png)

![](../images/source-p11-2.png)

保持画面中两位人物的动作、服饰与表情不变，仅在标记区域进行替换：将画面上方与右侧的天空、海面与沙滩背景（绿色描边位置）替换为白雪皑皑的阿勒泰冬季雪景，地面为延伸至地平线的广阔厚雪原，远处为连绵的覆雪山峦，天空呈冬季阴天的灰白色，雪景边缘沿人物与墙体轮廓无缝贴合；将左下角的木质栈道地面（蓝色描边位
置）替换为积雪未铲清的乡间石头小路，路面由不规则青灰色石板与碎石铺成，石板缝隙与路侧残留白色积雪，路面在人物脚下按原有透视自然延续；将斜贯画面中部的混凝土矮墙及其顶部黑色金属栏杆（红色描边位置）替换为路边用碎石堆起的低矮石墙，墙身由大小不一的灰色碎石与石块干垒而成，表面粗糙无砂浆、顶部起伏，沿原
墙体走向延伸，墙顶高度承接人物的坐靠姿态，人物倚靠处与石墙顶部自然接触；将画面整体色调调整为偏冷，符合雪地风格；图中的手绘描边标注线不得渲染到输出图像中。


在<image1>上，对模特进行换装：将脚上的黑色三条纹皮革运动鞋替换为<image3>中的银色玛丽珍平底鞋，移除身上的黑色皮革单肩包及其肩带，改为手持<image4>中的棕色波点半月形手提包，头上戴上<image5>中的白色绒毛角帽，并在原白色上衣之外敞开穿着<image2>中的粉色菱格绗缝羽绒服。<image2>的羽绒服为短款廓形：衣身
满幅菱形菱格绗缝鼓包，立领高耸、领口一枚同色圆形按扣，前门襟一排四枚同色圆形按扣，落肩 oversized 灯笼袖、袖口微收，衣摆止于腰线；穿着时前襟完全不扣按扣、两片前衣片向身体两侧自然翻开，完整露出内搭白色泡泡袖上衣的蕾丝领边、胸前系带与蕾丝下摆，立领环绕颈部，袖筒覆盖模特抬至胸前的双臂并在肩肘处因手臂
弯曲产生自然堆积褶皱。<image3>的玛丽珍鞋为银色镜面金属光泽皮革：圆头、脚背一条同色细横带，鞋头前端与鞋面前侧各饰一枚银色蝴蝶结并带细小垂坠装饰，棕色低平跟与鞋底；将商品图的侧视角度调整为与<image1>双脚朝向一致的正视穿着角度，分别穿在双脚上，鞋口上方露出<image1>原有的白色中筒袜袜口，鞋底接触灰色石
板地面并产生与场景漫射自然光方向一致的接触阴影。<image4>的手提包为棕色粗花呢面料半月形包身：包面散布黑色圆点与黑色小蝴蝶结刺绣 motif，正面中央一块棕色皮革圆角方形翻盖贴袋，包口与边缘棕色皮革滚边，棕色皮革肩带经银色金属圆环与钩扣连接包身两侧；模特左手（画面右侧）在胸前握持该棕色皮革肩带，包身自然
垂于左侧腰臀旁，右手照原样捏住发辫。<image5>的绒毛帽为白色长毛绒面料：帽檐翻折向下环绕额头，帽身两侧各一只黑色毛绒圆耳，帽顶两只黑色弯曲角状装饰；戴帽后移除原架在头顶的墨镜，两条黑色长辫从帽檐两侧自然垂落胸前。所有转移单品的颜色、饱和度与光泽适配<image1>户外柔和漫射日光环境，面料、金属皮革与绒毛
表面的高光和阴影方向与场景光源一致，边缘过渡自然无抠图痕迹。上述菱格绗缝覆盖范围、门襟四枚按扣的数量与位置、每只鞋两枚蝴蝶结的位置、包身波点与蝴蝶结 motif 的分布、皮革翻盖贴袋、帽子双耳与双角的数量和位置必须全部如实呈现，禁止简化、合并、省略或左右镜像。模特的面部五官、微笑表情、肤色、颈部细链吊坠
项链、左手腕手表、白色蕾丝边泡泡袖上衣、蓝色水洗阔腿七分牛仔裤、白色中筒袜、双手抬至胸前的站姿，以及<image1>的灰白色涂鸦铁门（门上黑色哥特体涂鸦文字 "callose" 与泡泡体文字 "BONES" 及猪头图案照原样呈现）、淡黄色墙面、白色石柱、红砖墙、灰色石板地面与左下角金属排水盖均取自<image1>原图、照原样呈现。


生成一间现代暖调主卧场景：米白色哑光墙面，浅橡木色宽板木地板，白色平顶天花板，左侧墙面开一扇带白色纱帘的窗户，柔和日光从左侧窗户斜射入室，照亮地板与床头背景墙。将<image1>中的双人床居中摆放在正对镜头的背景墙前：白色皮质拉扣床头板带金属铆钉包边、床头板贴墙，深棕色木质雪橇式床框与弧形床尾板、车木床
脚朝向镜头，床上寝具照<image1>原样铺陈：铁锈红被套与床单、床尾斜搭的米底棕绿植物印花被、床头依次排开的铁锈红素色靠枕、红棕格纹靠枕、米色花卉靠枕、白底黑圆点靠枕与小花纹腰枕；床宽约为背景墙宽度的一半，床头板顶端高度约为右侧衣柜高度的三分之二。将<image2>中的黑色床头柜摆在床的右侧，柜背贴背景墙，柜
体左侧与床框右缘相隔一个手掌宽度，柜面朝向镜头，柜顶面与床床垫上表面齐平，柜身宽度约为床头板宽度的四分之一；柜顶照<image2>原样摆放米白褶皱布艺灯罩配深木色锥形底座的台灯与盛放松果的深色浅口碗，开放格内两层横放书籍的书脊白色文字"LIGHTING DESIGN & PROCESS"清晰可辨、禁止重绘变形，抽屉面的天然藤编
网眼与圆形黄铜拉手照<image2>原样呈现。将<image3>中的玻璃门衣柜靠右侧墙面摆放，柜体背板贴右墙，从距背景墙一个床头柜宽度处向画面前方延伸，茶色玻璃门正面朝向画面左侧的窗户与床的方向，柜体宽度约为床的总长度，柜顶高度约为天花板高度的五分之四；衣柜内部每层格间的暖色灯带、挂杆上的白色与米色衣物、层板上
叠放的白色织物、收纳盒与右侧内抽屉均照<image3>原样呈现，茶色玻璃门表面反射对面的白色拉扣床头板、铁锈红床品与左窗日光。三件家具均与墙面平行或垂直摆放，不出现朝向镜头的斜角，彼此保持充足间距、互不穿插重叠，床尾与衣柜正面之间留出一条床宽的通行走道。所有家具的床脚、柜腿与柜体底座稳稳落在浅橡木色木地
板上并呈现受压重量感，接触阴影统一朝向画面右后方、与左窗日光方向一致，台灯与衣柜内灯带发出暖色点缀光，整体色温与曝光统一匹配柔和自然日光环境，边缘过渡自然无抠图痕迹。床、床头柜、玻璃衣柜的外形、比例、材质与配色均取自各自来源图原样；<image1>右边缘露出的局部床头柜与台灯不进入画面，三张来源图的白色
背景一律排除。


Input Images GPT Image 2 Nano Banana 2 Seedream 5.0 Pro Qwen-Image-2.1


Figure 9: **Qualitative comparison of image editing.** The input images are shown in the leftmost column, with editing
prompts displayed above each row. Qwen-Image-2.1 demonstrates superior visual consistency while reducing
unintended changes (see the girl’s facial expression in the second row).


Figure 9 presents a qualitative comparison of image editing. As demonstrated, Qwen-Image-2.1 achieves
superior visual consistency while reducing unintended changes. Specifically, in the first row, Qwen-Image2.1 is the only model that preserves both the low wall on the left and the upright railing. In the second
row, Nano Banana 2 and Seedream 5.0 Pro alter the girl’s facial expression, whereas Qwen-Image-2.1
retains these details more faithfully.


**5.3.3** **Transparent Image Generation**


Table 4 reports quantitative results for transparent image generation on GenEval [23]. Qwen-Image2.1 achieves the highest score across all evaluation dimensions, underscoring its robust instructionfollowing capability. Furthermore, Figure 10 provides a qualitative comparison, highlighting our model’s
advantages in text rendering and prompt adherence. As shown in the first row, LayerDiffuse and
AlphaVAE struggle to correctly render the requested text, while OmniAlpha fails to faithfully follow
the prompt (see the third tag). In contrast, Qwen-Image-2.1 successfully generates accurate text while
complying with the prompt.


Table 4: Quantitative evaluation of transparent image generation on GenEval [23].

|Model|Single Two Attribute<br>Counting Colors Position<br>Object Objects Binding|Overall↑|
|---|---|---|
|LayerDiffuse [94]<br>AlphaVAE [75]<br>OmniAlpha [90]<br>Qwen-Image-Layered 1.5 [88]|0.95<br>0.71<br>0.40<br>0.84<br>0.16<br>0.27<br>0.95<br>0.66<br>0.70<br>0.75<br>0.18<br>0.38<br>0.88<br>0.92<br>0.79<br>0.81<br>0.52<br>0.70<br>**0.98**<br>0.87<br>0.77<br>0.83<br>0.74<br>0.56|0.55<br>0.60<br>0.77<br>0.79|
|**Qwen-Image-2.1**|**0.98**<br>**0.94**<br>**0.88**<br>**0.91**<br>**0.87**<br>**0.76**|**0.89**|



12



![](../images/source-p12-1.png)

![](../images/source-p12-2.png)

![](../images/source-p12-3.png)

![](../images/source-p12-4.png)

![](../images/source-p12-5.png)

![](../images/source-p12-6.png)

![](../images/source-p12-7.png)

![](../images/source-p12-8.png)

![](../images/source-p12-9.png)

![](../images/source-p12-10.png)

![](../images/source-p12-11.png)

![](../images/source-p12-12.png)

![](../images/source-p12-13.png)

![](../images/source-p12-14.png)

![](../images/source-p12-15.png)

This is an RGBA image with a transparent background, featuring five vertically arranged e-commerce promotional tags rendered in vibrant colors and a lively, eye-catching style. Listed from top to bottom: 1. **Top Tag**: Positioned at the very top of the image, this tag features a hexagonal neon-style frame outlined with blue, yellow, and pink lines. In the upper-left corner
sits a pink star-shaped badge containing the English word “new.” The central main text reads “新品推荐” (“New Arrivals Recommended”) in 3D-style typography filled with a yellow-to-orange gradient and outlined in dark blue. To the right, there’s a cyan thumbs-up icon. The overall aesthetic is modern and trendy. 2. **Second Tag**: Located directly beneath the
top tag, this one has a cloud-shaped outline with wavy pink-and-blue dual-colored edges. Decorative elements such as diamonds, crowns, and stars are scattered inside. The central text “爆款推荐” (“Bestsellers Recommended”) appears in pink hand-drawn artistic lettering with white highlights and drop shadows. Radiating soundwave lines on both sides create a
dynamic, festive atmosphere. 3. **Third Tag**: Slightly above the vertical center, this tag uses a slanted rectangular frame with a pink-to-purple gradient border. A small yellow label in the upper-left corner displays the English word “hot.” The main text “爆款推荐” (“Bestsellers Recommended”) is rendered in bold red letters with black drop shadows. A flame icon
appears in the lower-right corner, set against an orange flame graphic background that emphasizes its “hot-selling” nature. 4. **Fourth Tag**: Positioned slightly below the vertical center, this tag features a rounded-corner rectangle outlined with double-layered light-blue and pale-yellow lines. Decorative motifs—including green vines, pink hearts, and envelope icons—
adorn the corners. The central text “必买好物” (“Must-Buy Items”) appears in thick, bold 3D-style letters with a red-to-white gradient fill. Small bulb-shaped dots encircle the text, evoking a retro neon aesthetic. 5. **Bottom Tag**: Located at the very bottom of the image, this horizontal banner-style tag has a glowing pink-and-purple border with diamond-shaped
patterns at both ends. The central text “新品推荐” (“New Arrivals Recommended”) is rendered in orange-to-brown gradient embossed lettering. Above it sits a semi-circular “NEW” badge, while parallel light bands below enhance the premium product-launch visual effect. All text is in Chinese; aside from the words “new” and “hot,” there are no other foreignlanguage elements, abbreviations, or translations. The image contains no human figures, facial features, or action poses—it consists purely of flat graphic design elements suitable for e-commerce webpages, advertising banners, or product category labels. The unified style blends flat design, neon lighting effects, and cartoonish decorations, featuring highly saturated colors,
strong contrast, and powerful visual impact. The composition is centered and symmetrical, with clear layering and no perspective distortion, classifying it as digital illustration. The image contains no watermarks, QR codes, barcodes, mosaic blurs, or fuzzy areas. It is not a composite image and includes no human faces.


This is an RGBA image with transparency, featuring a festive Halloween-themed collection of illustrated pumpkins and bats. The image includes six orange pumpkins, each with unique carved facial expressions, some of which are adorned with witch hats. The top-left pumpkin wears a dark blue witch hat and has a cheerful smile. The top-center pumpkin displays a wide,
toothy grin and has a green stem. The top-right pumpkin features a mischievous expression with slanted eyes and a jagged mouth. The bottom-left pumpkin, also wearing a dark blue witch hat, shows a simple, happy face. The bottom-center pumpkin, without a hat, has a broad, friendly smile. The bottom-right pumpkin, wearing a purple witch hat with a silver buckle, has a
contented expression. The illustration style is vibrant and cartoonish, emphasizing bright colors and playful designs. The image includes an alpha channel, and the background is transparent.


This is an RGBA watercolor-style illustration with transparency, depicting a cozy forest cabin café surrounded by lush greenery and warm lighting. No human figures appear in the image. The roof of the cabin is adorned with a garland of orange, pink, and white flowers intertwined with green leaves. Beneath the eaves, strings of small, round light bulbs emit a soft yellow glow,
evenly spaced along the edge of the roofline. The front of the cabin features two large glass windows, through which gentle interior light shines. In front of the windows sits a round wooden table, upon which rest two white mugs and several small potted plants. To the left stands an A-frame blackboard sign with the word “CAFE” handwritten in white chalk. Below the text
is a simple illustration of a coffee cup with rising steam. This signage is located in the bottom-left corner of the image, rendered in a clear, medium-sized, handwritten white font. On the right side of the cabin hangs a smaller blackboard menu displaying faint, blurred white chalk markings that are not legible enough to discern specific details. Surrounding the cabin is an
abundant variety of potted plants, including tall broad-leaf green plants, cacti, succulents, and hanging flower baskets. The planters are made from diverse materials, such as terracotta, woven textures, and metallic finishes. In the background rise several tall pine trees with deep green canopies; some foliage shows autumnal hints of brown and yellow. Strings of fairy lights also
hang among the trees. The overall composition is centered and symmetrical, viewed from a straight-on, eye-level perspective. Dominant colors include warm browns, dark greens, and orange-yellows, creating a serene and inviting atmosphere. The image has no background—the main elements stand alone on a transparent canvas. The image includes an alpha channel, resulting
in a transparent background.


LayerDiffuse AlphaVAE OmniAlpha Qwen-Image-2.1


Figure 10: **Qualitative comparison of transparent image generation.** Text prompts are provided above each row.
Qwen-Image-2.1 excels at text rendering and prompt adherence.


**5.3.4** **Transparent Image Editing**


Table 5 presents quantitative results for transparent image editing on TransEdit-Bench [88]. Qwen-Image2.1 achieves the highest overall scores in both languages, demonstrating its strong general-purpose
generative capabilities. Figure 11 further provides a qualitative comparison: AlphaVAE+SDEdit fails to
follow the editing instructions (second column), while Editing+Matting misidentifies the foreground and
introduces noticeable matting artifacts (third column). In contrast, Qwen-Image-2.1 faithfully follows the
editing instructions while maintaining transparency consistency.


Table 5: Quantitative evaluation of transparent image editing on TransEdit-Bench [88]. SC: Semantic Consistency.
PQ: Perceptual Quality. TC: Transparency Consistency. O: Overall.


**TransEdit-Bench-EN** _↑_ **TransEdit-Bench-CN** _↑_
**Method**

**SC** **PQ** **TC** **O** **SC** **PQ** **TC** **O**


AlphaVAE [75]+SDEdit [54] 1.64 7.49 5.43 1.94 1.46 7.38 5.21 1.92
Editing [76]+Matting [99] 8.94 7.68 8.93 8.30 8.92 7.69 8.85 8.25
Qwen-Image-Layered 1.5 [88] **9.23** 7.72 9.45 8.65 **9.08** 7.72 9.39 8.54


**Qwen-Image-2.1** **9.23** **7.80** **9.60** **8.78** 9.06 **7.80** **9.48** **8.63**


13



![](../images/source-p13-1.png)

![](../images/source-p13-2.png)

![](../images/source-p13-3.png)

![](../images/source-p13-4.png)

![](../images/source-p13-5.png)

![](../images/source-p13-6.png)

![](../images/source-p13-7.png)

![](../images/source-p13-8.png)

![](../images/source-p13-9.png)

![](../images/source-p13-10.png)

![](../images/source-p13-11.png)

![](../images/source-p13-12.png)

Change all the red elements in the image (including the scattered stars, the berries on top, and the patterns on the bells) to gold.


Change the purple magnolia flowers to white.


Turn the man's long hair to pink.


Input Image AlphaVAE+SDEdit Editing+Matting Qwen-Image-2.1


Figure 11: **Qualitative** **comparison** **of transparent** **image** **editing.** The leftmost column is the input image; text
prompts are shown above each row. Qwen-Image-2.1 not only faithfully follows the instructions but also maintains
transparency consistency.


**5.3.5** **Referring Image Matting**


Table 6 reports quantitative results for referring image matting on RefMatte-RW100 [44], where QwenImage-2.1 achieves state-of-the-art performance in MSE and MAD. Figure 12 further presents a qualitative
comparison, underscoring our model’s strong semantic controllability.


Table 6: Quantitative evaluation of referring image matting on RefMatte-RW100 [44].


**Model** **SAD** _↓_ **MSE** _↓_ **MAD** _↓_


MDETR [32] 131.580 0.068 0.075
CLIPSeg [53] 211.860 0.118 0.122
SAM [36] 122.760 0.068 0.069
MAM [42] 120.100 0.066 0.068
CLIPMat [44] 85.830 0.047 0.050
OmniAlpha [90] **14.768** 0.022 0.026
Qwen-Image-Layered 1.5 [88] 37.942 0.019 0.022


**Qwen-Image-2.1** 36.840 **0.016** **0.021**


14



![](../images/source-p14-1.png)

![](../images/source-p14-2.png)

![](../images/source-p14-3.png)

![](../images/source-p14-4.png)

![](../images/source-p14-5.png)

![](../images/source-p14-6.png)

![](../images/source-p14-7.png)

![](../images/source-p14-8.png)

![](../images/source-p14-9.png)

![](../images/source-p14-10.png)

![](../images/source-p14-11.png)

![](../images/source-p14-12.png)

Cut out the cartoon character in the picture, the canvas in front of it, and the floating images.


Cut out the two people leaning on the railing


Input Image RMBG 2.0 OmniAlpha Qwen-Image-2.1


Figure 12: **Qualitative comparison of referring image matting.** Input images are shown in the leftmost column,
with referring prompts displayed above each row.


**5.4** **Ablation Study**


**Latent-aligned** **RGB** **and** **RGBA** **VAE** **replacement.** Table 7 reports RGB reconstruction results on
ImageNet [17] using different RGB/RGBA encoder–decoder combinations. Although the replacement of
the encoder or decoder introduces a slight degradation, the model retains competitive reconstruction
performance, outperforming several baselines. These results provide empirical evidence of compatibility
between the RGB and RGBA latent spaces, supporting our decoupled RGB–RGBA post-training design.


Table 7: RGB reconstruction quality on ImageNet [17] under different VAE configurations. Baselines use their original
encoder–decoder pairs; “–” indicates replacement is not applicable.


**Model** **Enc** **Dec** **PSNR** _↑_ **SSIM** _↑_ **LPIPS** _↓_


SD-3.5 [19]         -         - 31.22 0.8839 0.0459
FLUX.1-dev [39]        -        - 32.84 0.9155 0.0445
HunyuanImage 3.0 [9]        -        - 31.08 0.8655 0.0812
Cosmos-CI8x8 [1]        -        - 32.23 0.9010 0.1086



![](../images/source-p15-1.png)

![](../images/source-p15-2.png)

![](../images/source-p15-3.png)

![](../images/source-p15-4.png)

**Qwen-Image-2.1**



![](../images/source-p15-5.png)

![](../images/source-p15-6.png)

![](../images/source-p15-7.png)

![](../images/source-p15-8.png)

RGB RGB 33.30 0.9220 0.0363
RGB RGBA 31.68 0.9099 0.0444
RGBA RGBA 33.08 0.9170 0.0302
RGBA RGB 31.51 0.9059 0.0447



**Hybrid-granularity** **causal** **attention** **and** **KV** **cache** **reuse.** Table 8 evaluates the impact of hybridgranularity causal attention and KV cache reuse. Compared with full attention, hybrid-granularity causal
attention not only maintains competitive performance but also enables KV cache reuse. Furthermore, KV
cache reuse preserves the benchmark scores while significantly reducing inference latency, particularly
for image editing.


Table 8: Ablation study on attention masks and KV cache reuse.



**Qwen-Image-Bench EN** **GEdit EN**
**Method** **KV cache**



**Overall** _↑_ **Latency**



**Overall** _↑_ **Latency**



**(s)** _↓_



**(s)** _↓_



Full attention  - 57.84 43.92 **8.370** 107.99
Hybrid-granularity causal attention _×_ **60.28** 42.97 8.366 94.14
Hybrid-granularity causal attention ✓ **60.28** **40.28** 8.366 **56.12**


**Decoupled RGB–RGBA Post-Training.** Table 9 validates the effectiveness of decoupled RGB–RGBA
post-training. Compared with OPD using the RGB base as a teacher (OPD w/o RGB RL), the full model
achieves higher scores on all four benchmarks, indicating that gains from raster-centric reinforcement


15

learning also benefit transparency-aware tasks. Furthermore, removing the RGBA anchor substantially
degrades performance on transparency-aware tasks, highlighting its importance in preserving these
capabilities during on-policy distillation.


Table 9: Ablation of decoupled RGB–RGBA post-training. We report overall scores on raster-centric and transparencyaware benchmarks.


**Raster-centric** **Transparency-aware**
**Model**

**Qwen-Image-Bench** **GEdit** **GenEval** **TransEdit-Bench**


RGB base 57.69 7.835  -  RGBA branch 55.93 7.870 0.84 8.40


OPD w/o RGB RL 56.46 7.815 0.81 8.43
OPD w/o RGBA anchor 60.57 8.359 0.76 5.36


**Full model** 60.28 8.366 0.89 8.78


**6** **Conclusion**


We present Qwen-Image-2.1, a general, fast, and strong open image generation foundation model. To
unify text-to-image generation, single- and multi-image editing, and transparent image generation, we
introduce a pair of latent-aligned RGB and RGBA VAEs. This design enables Decoupled RGB–RGBA
Post-Training, where raster-centric reinforcement learning and transparency-aware continual training
are conducted separately and subsequently merged into a unified model via on-policy distillation.
Furthermore, we propose hybrid-granularity causal attention, which enables prefix KV cache reuse
to accelerate inference. Extensive experiments demonstrate that Qwen-Image-2.1 achieves superior
performance on different tasks, establishing a practical foundation for future research and development.


**7** **Authors**


Shengming Yin, Zhening Liu, Ningyuan Tang, Zekai Zhang, Yanran Zhang, Chenyang Zhu, Kun Yan,
Xiao Xu, Jiahao Li,Kaiyuan Gao, Yuxiang Chen, Jie Zhang, Xiaoyue Chen, Zikai Zhou, Lihan Jiang,
Donghao Zhou, Shuo Cao, Zihao Liu, Binxuan Zhao, Jiahao Wang, Qihang Ai, Rui Song, Yitong Wang,
Zhendong Wang, Yan Shu, Zhouyang Li, Niantong Li, Weixu Qiao, Guangzheng Hu, Hu Wei, Yanan
Wang, Bing Zhao, Yunfei Mao, Siyu Wang, Hongqing Chen, Chang Si, Zhixiang Ruan, Xing Wang,
Langshi Chen, Man Yuan, Deqing Li, Yujia Wu, Keyue Jiang, Xingrui Wang, Kuan Zhou, Yu Wu, Hao
Meng, Xiaofei Sun, Na Ni, Zenan Liu, Tingkun Wen, Xiaoxiao Xu, Lin Qu, Dayiheng Liu, An Yang, Fei
Zong, Hongzhu Shi, Hai Xu, Wei Wang, Yichang Zhang, Jiamang Wang, Lionel M. Ni, Heung-Yeung
Shum, Bo Zheng, Chenfei Wu [*]


*Corresponding author.


16

**References**


[1] Niket Agarwal, Arslan Ali, Maciej Bala, Yogesh Balaji, Erik Barker, Tiffany Cai, Prithvijit Chattopadhyay,

Yongxin Chen, Yin Cui, Yifan Ding, Daniel Dworakowski, Jiaojiao Fan, Michele Fenzi, Francesco Ferroni, Sanja
Fidler, Dieter Fox, Songwei Ge, Yunhao Ge, Jinwei Gu, Siddharth Gururani, Ethan He, Jiahui Huang, Jacob
Huffman, Pooya Jannaty, Jingyi Jin, Seung Wook Kim, Gergely Klár, Grace Lam, Shiyi Lan, Laura Leal-Taixe,
Anqi Li, Zhaoshuo Li, Chen-Hsuan Lin, Tsung-Yi Lin, Huan Ling, Ming-Yu Liu, Xian Liu, Alice Luo, Qianli
Ma, Hanzi Mao, Kaichun Mo, Arsalan Mousavian, Seungjun Nah, Sriharsha Niverty, David Page, Despoina
Paschalidou, Zeeshan Patel, Lindsey Pavao, Morteza Ramezanali, Fitsum Reda, Xiaowei Ren, Vasanth Rao Naik
Sabavat, Ed Schmerling, Stella Shi, Bartosz Stefaniak, Shitao Tang, Lyne Tchapmi, Przemek Tredak, Wei-Cheng
Tseng, Jibin Varghese, Hao Wang, Haoxiang Wang, Heng Wang, Ting-Chun Wang, Fangyin Wei, Xinyue Wei,
Jay Zhangjie Wu, Jiashu Xu, Wei Yang, Lin Yen-Chen, Xiaohui Zeng, Yu Zeng, Jing Zhang, Qinsheng Zhang,
Yuxuan Zhang, Qingqing Zhao, and Artur Zolkowski. Cosmos world foundation model platform for physical
ai. _arXiv preprint arXiv:2501.03575_, 2025.


[2] Shuai Bai, Yuxuan Cai, Ruizhe Chen, Keqin Chen, Xionghui Chen, Zesen Cheng, Lianghao Deng, Wei Ding,

Chang Gao, Chunjiang Ge, Wenbin Ge, Zhifang Guo, Qidong Huang, Jie Huang, Fei Huang, Binyuan Hui,
Shutong Jiang, Zhaohai Li, Mingsheng Li, Mei Li, Kaixin Li, Zicheng Lin, Junyang Lin, Xuejing Liu, Jiawei Liu,
Chenglong Liu, Yang Liu, Dayiheng Liu, Shixuan Liu, Dunjie Lu, Ruilin Luo, Chenxu Lv, Rui Men, Lingchen
Meng, Xuancheng Ren, Xingzhang Ren, Sibo Song, Yuchong Sun, Jun Tang, Jianhong Tu, Jianqiang Wan, Peng
Wang, Pengfei Wang, Qiuyue Wang, Yuxuan Wang, Tianbao Xie, Yiheng Xu, Haiyang Xu, Jin Xu, Zhibo Yang,
Mingkun Yang, Jianxin Yang, An Yang, Bowen Yu, Fei Zhang, Hang Zhang, Xi Zhang, Bo Zheng, Humen Zhong,
Jingren Zhou, Fan Zhou, Jing Zhou, Yuanzhi Zhu, and Ke Zhu. Qwen3-vl technical report. _arXiv_ _preprint_
_arXiv:2511.21631_, 2025.


[3] Tim Brooks, Aleksander Holynski, and Alexei A Efros. Instructpix2pix: Learning to follow image editing

instructions. In _2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)_, pp. 18392–18402.
IEEE, 2023.


[4] ByteDance Seed. "seedream 4.5", 2026. [URL https://seed.bytedance.com/en/seedream4_5.](https://seed.bytedance.com/en/seedream4_5) Accessed: 2026-05
14.


[5] ByteDance Seed. "seedream 5.0 lite", 2026. [URL https://seed.bytedance.com/en/seedream5_0_lite.](https://seed.bytedance.com/en/seedream5_0_lite)


[6] ByteDance Seed. "seedream 5.0 pro", 2026. [URL https://seed.bytedance.com/en/seedream5_0_pro.](https://seed.bytedance.com/en/seedream5_0_pro)


[7] Huanqia Cai, Sihan Cao, Ruoyi Du, Peng Gao, Aiming Hao, Steven Hoi, Zhaohui Hou, Shijie Huang, Dengyang

Jiang, Yuming Jiang, et al. Z-image: An efficient image generation foundation model with single-stream
diffusion transformer. _arXiv preprint arXiv:2511.22699_, 2025.


[8] Qi Cai, Jingwen Chen, Yang Chen, Yehao Li, Fuchen Long, Yingwei Pan, Zhaofan Qiu, Yiheng Zhang, Fengbin

Gao, Peihan Xu, et al. Hidream-i1: A high-efficient image generative foundation model with sparse diffusion
transformer. _arXiv preprint arXiv:2505.22705_, 2025.


[9] Siyu Cao, Hangting Chen, Peng Chen, Yiji Cheng, Yutao Cui, Xinchi Deng, Ying Dong, Kipper Gong, Tianpeng

Gu, Xiusen Gu, et al. Hunyuanimage 3.0 technical report. _arXiv e-prints_, 2025.


[10] Chuyan Chen, Haoxing Chen, Kun Chen, Zhenglin Cheng, Long Cui, Ruishan Fang, Zhangxuan Gu, Zhicheng

Huang, Zhenzhong Lan, Yuanting Lei, et al. Llada-image: Building strong image generators with fully open
training recipes. _arXiv preprint arXiv:2609.03796_, 2026.


[11] Guoxuan Chen, Chufeng Xiao, Haoran Yang, Siyue Xie, Binxiao Huang, Ming Zhang, Cheuk Him Chau, Xinyu

Fu, Yingzhao Lian, Tom SY Li, et al. Boogu-image-0.1: Boosting open agentic multimodal generation via
understanding under a minimal budget. _arXiv e-prints_, 2026.


[12] Jingye Chen, Zhaowen Wang, Nanxuan Zhao, Li Zhang, Difan Liu, Jimei Yang, and Qifeng Chen. Rethinking

layered graphic design generation with a top-down approach. In _Proceedings_ _of_ _the_ _IEEE/CVF_ _International_
_Conference on Computer Vision_, pp. 16861–16870, 2025.


[13] Junsong Chen, Jincheng Yu, Chongjian Ge, Lewei Yao, Enze Xie, Zhongdao Wang, James Kwok, Ping Luo,

Huchuan Lu, and Zhenguo Li. PixArt- _α_ : Fast training of diffusion transformer for photorealistic text-to-image
synthesis. In _International conference on learning representations_, volume 2024, pp. 57611–57640, 2024.


[14] Google DeepMind. Gemini 2.5 flash image, 2025. URL [https://storage.googleapis.com/deepmind-media/](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Flash-Model-Card.pdf)

[Model-Cards/Gemini-2-5-Flash-Model-Card.pdf.](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Flash-Model-Card.pdf)


[15] Google DeepMind. Gemini 3 pro image, 2025. URL [https://storage.googleapis.com/deepmind-media/](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Pro-Image-Model-Card.pdf)
[Model-Cards/Gemini-3-Pro-Image-Model-Card.pdf.](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Pro-Image-Model-Card.pdf)


[16] Chaorui Deng, Deyao Zhu, Kunchang Li, Chenhui Gou, Feng Li, Zeyu Wang, Shu Zhong, Weihao Yu, Xiaonan

Nie, Ziang Song, Guang Shi, and Haoqi Fan. Emerging properties in unified multimodal pretraining. _arXiv_
_preprint arXiv:2505.14683_, 2025.


17

[17] Jia Deng, Wei Dong, Richard Socher, Li-Jia Li, Kai Li, and Li Fei-Fei. Imagenet: A large-scale hierarchical image

database. In _2009 IEEE conference on computer vision and pattern recognition_, pp. 248–255. IEEE, 2009.


[18] Haiwen Diao, Penghao Wu, Hanming Deng, Jiahao Wang, Shihao Bai, Silei Wu, Weichen Fan, Wenjie Ye,

Wenwen Tong, Xiangyu Fan, et al. Sensenova-u1: Unifying multimodal understanding and generation with
neo-unify architecture. _arXiv preprint arXiv:2605.12500_, 2026.


[19] Patrick Esser, Sumith Kulal, Andreas Blattmann, Rahim Entezari, Jonas Müller, Harry Saini, Yam Levi, Dominik

Lorenz, Axel Sauer, Frederic Boesel, et al. Scaling rectified flow transformers for high-resolution image synthesis.
In _Forty-first international conference on machine learning_, 2024.


[20] Kailai Feng, Yuxiang Wei, Bo Chen, Yang Pan, Songwei Liu, Chenqian Yan, Yuan Gao, and Wangmeng Zuo.

Dreamlite: A lightweight on-device unified model for image generation and editing. In _European Conference on_
_Computer Vision_, pp. 214–232. Springer, 2026.


[21] Alessandro Fontanella, Petru-Daniel Tudosiu, Yongxin Yang, Shifeng Zhang, and Sarah Parisot. Generating

compositional scenes via text-to-image rgba instance generation. _Advances_ _in_ _Neural_ _Information_ _Processing_
_Systems_, 37:43864–43893, 2024.


[22] Yu Gao, Lixue Gong, Qiushan Guo, Xiaoxia Hou, Zhichao Lai, Fanshi Li, Liang Li, Xiaochen Lian, Chao Liao,

Liyang Liu, et al. Seedream 3.0 technical report. _arXiv preprint arXiv:2504.11346_, 2025.


[23] Dhruba Ghosh, Hanna Hajishirzi, and Ludwig Schmidt. Geneval: An object-focused framework for evaluating

text-to-image alignment. _Advances in Neural Information Processing Systems_, 36:52132–52152, 2023.


[24] Google. Imagen 4, 2025. [URL https://deepmind.google/models/imagen/.](https://deepmind.google/models/imagen/)


[25] Google DeepMind. Experiment with gemini 2.0 flash native image generation, 2025. [URL https://developers.](https://developers.googleblog.com/experiment-with-gemini-20-flash-native-image-generation/)

[googleblog.com/experiment-with-gemini-20-flash-native-image-generation/.](https://developers.googleblog.com/experiment-with-gemini-20-flash-native-image-generation/)


[26] Google DeepMind. Nano banana 2, 2026. URL [https://blog.google/innovation-and-ai/technology/ai/](https://blog.google/innovation-and-ai/technology/ai/nano-banana-2/)

[nano-banana-2/.](https://blog.google/innovation-and-ai/technology/ai/nano-banana-2/)


[27] Jonathan Ho, Ajay Jain, and Pieter Abbeel. Denoising diffusion probabilistic models. _Advances_ _in_ _neural_

_information processing systems_, 33:6840–6851, 2020.


[28] Dingbang Huang, Wenbo Li, Yifei Zhao, Xinyu Pan, Yanhong Zeng, and Bo Dai. Psdiffusion: Harmonized

multi-layer image generation via layout and appearance alignment. In _Proceedings_ _of_ _the_ _IEEE/CVF_ _Winter_
_Conference on Applications of Computer Vision_, pp. 3233–3242, 2026.


[29] Junjia Huang, Pengxiang Yan, Jinhang Cai, Jiyang Liu, Zhao Wang, Yitong Wang, Xinglong Wu, and Guanbin

Li. Dreamlayer: Simultaneous multi-layer generation via diffusion model. In _Proceedings_ _of_ _the_ _IEEE/CVF_
_International Conference on Computer Vision_, pp. 3357–3366, 2025.


[30] Runhui Huang, Kaixin Cai, Jianhua Han, Xiaodan Liang, Renjing Pei, Guansong Lu, Songcen Xu, Wei Zhang, and

Hang Xu. Layerdiff: Exploring text-guided multi-layered composable image synthesis via layer-collaborative
diffusion model. In _European Conference on Computer Vision_, pp. 144–160. Springer, 2024.


[31] Xun Huang, Zhengqi Li, Guande He, Mingyuan Zhou, and Eli Shechtman. Self forcing: Bridging the train-test

gap in autoregressive video diffusion. _Advances in Neural Information Processing Systems_, 38:167283–167308, 2026.


[32] Aishwarya Kamath, Mannat Singh, Yann LeCun, Gabriel Synnaeve, Ishan Misra, and Nicolas Carion. Mdetr
modulated detection for end-to-end multi-modal understanding. In _Proceedings of the IEEE/CVF international_
_conference on computer vision_, pp. 1780–1790, 2021.


[33] Beomyoung Kim, Chanyong Shin, Joonhyun Jeong, Hyungsik Jung, Se-Yun Lee, Sewhan Chun, Dong-Hyun

Hwang, and Joonsang Yu. Zim: Zero-shot image matting for anything. In _Proceedings of the IEEE/CVF International_
_Conference on Computer Vision_, pp. 23828–23838, 2025.


[34] Diederik P. Kingma and Jimmy Ba. Adam: A method for stochastic optimization. _arXiv preprint arXiv:1412.6980_,

1412(6), 2014.


[35] Diederik P Kingma and Max Welling. Auto-encoding variational bayes. _arXiv preprint arXiv:1312.6114_, 2013.


[36] Alexander Kirillov, Eric Mintun, Nikhila Ravi, Hanzi Mao, Chloe Rolland, Laura Gustafson, Tete Xiao, Spencer

Whitehead, Alexander C. Berg, Wan-Yen Lo, Piotr Dollár, and Ross Girshick. Segment anything. In _Proceedings_
_of the IEEE/CVF international conference on computer vision_, pp. 4015–4026, 2023.


[37] Kling AI. "kling image 2.1", 2026. [URL https://app.klingai.com/global/image-stylize/.](https://app.klingai.com/global/image-stylize/) Accessed: 2026-05
14. Online image editing service for style transfer and artistic rendering.


[38] Krea AI. Krea 2. [https://www.krea.ai/krea-2, 2026.](https://www.krea.ai/krea-2)


[39] Black Forest Labs. Flux. [https://github.com/black-forest-labs/flux, 2024.](https://github.com/black-forest-labs/flux)


18

[40] Black Forest Labs. Flux.2: Frontier visual intelligence, 2025. [URL https://bfl.ai/blog/flux-2.](https://bfl.ai/blog/flux-2)


[41] Black Forest Labs, Stephen Batifol, Andreas Blattmann, Frederic Boesel, Saksham Consul, Cyril Diagne, Tim

Dockhorn, Jack English, Zion English, Patrick Esser, et al. Flux. 1 kontext: Flow matching for in-context image
generation and editing in latent space. _arXiv preprint arXiv:2506.15742_, 2025.


[42] Jiachen Li, Jitesh Jain, and Humphrey Shi. Matting anything. In _Proceedings_ _of_ _the_ _IEEE/CVF_ _Conference_ _on_

_Computer Vision and Pattern Recognition_, pp. 1775–1785, 2024.


[43] Jizhizi Li, Jing Zhang, and Dacheng Tao. Deep automatic natural image matting. _arXiv preprint arXiv:2107.07235_,

2021.


[44] Jizhizi Li, Jing Zhang, and Dacheng Tao. Referring image matting. In _Proceedings of the IEEE/CVF conference on_

_computer vision and pattern recognition_, pp. 22448–22457, 2023.


[45] Niantong Li, Guangzheng Hu, Weixu Qiao, Ying Ba, Qichen Hong, Shijun Shen, Jinlin Wang, Fan Zhou, Jianye

Kang, Xin Shang, et al. Qwen-image-bench: From generation to creation in text-to-image evaluation. In
_Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing_, pp. 22760–22787, 2026.


[46] Zhimin Li, Jianwei Zhang, Qin Lin, Jiangfeng Xiong, Yanxin Long, Xinchi Deng, Yingfang Zhang, Xingchao

Liu, Minbin Huang, Zedong Xiao, et al. Hunyuan-dit: A powerful multi-resolution diffusion transformer with
fine-grained chinese understanding. _arXiv preprint arXiv:2405.08748_, 2024.


[47] Bin Lin, Zongjian Li, Xinhua Cheng, Yuwei Niu, Yang Ye, Xianyi He, Shenghai Yuan, Wangbo Yu, Shaodong

Wang, Yunyang Ge, et al. Uniworld-v1: High-resolution semantic encoders for unified visual understanding
and generation. _arXiv preprint arXiv:2506.03147_, 2025.


[48] Yaron Lipman, Ricky TQ Chen, Heli Ben-Hamu, Maximilian Nickel, and Matt Le. Flow matching for generative

modeling. _arXiv preprint arXiv:2210.02747_, 2022.


[49] Cheng Liu, Yiren Song, Haofan Wang, and Mike Zheng Shou. Omnipsd: Layered psd generation with diffusion

transformer. _arXiv preprint arXiv:2512.09247_, 2025.


[50] Kunhao Liu, Wenbo Hu, Jiale Xu, Ying Shan, and Shijian Lu. Rolling forcing: Autoregressive long video

diffusion in real time. In _International Conference on Learning Representations_, volume 2026, pp. 91177–91196, 2026.


[51] Shiyu Liu, Yucheng Han, Peng Xing, Fukun Yin, Rui Wang, Wei Cheng, Jiaqi Liao, Yingming Wang, Honghao Fu,

Chunrui Han, et al. Step1x-edit: A practical framework for general image editing. _arXiv preprint arXiv:2504.17761_,
2025.


[52] Xingchao Liu, Chengyue Gong, and Qiang Liu. Flow straight and fast: Learning to generate and transfer data

with rectified flow. In _International Conference on Learning Representations_, 2023.


[53] Timo Lüddecke and Alexander Ecker. Image segmentation using text and image prompts. In _Proceedings of the_

_IEEE/CVF conference on computer vision and pattern recognition_, pp. 7086–7096, 2022.


[54] Chenlin Meng, Yutong He, Yang Song, Jiaming Song, Jiajun Wu, Jun-Yan Zhu, and Stefano Ermon. SDEdit:

Guided image synthesis and editing with stochastic differential equations. In _International Conference on Learning_
_Representations_, 2022.


[55] MOSI. Moss-image technical report. _arXiv preprint arXiv:2610.23374_, 2026.


[56] OpenAI. GPT Image 1, 2025. [URL https://openai.com/index/introducing-4o-image-generation/.](https://openai.com/index/introducing-4o-image-generation/)


[57] OpenAI. GPT Image 1.5, 2025. [URL https://openai.com/index/new-chatgpt-images-is-here/.](https://openai.com/index/new-chatgpt-images-is-here/)


[58] OpenAI. GPT Image 2, 2026. [URL https://openai.com/index/introducing-chatgpt-images-2-0/.](https://openai.com/index/introducing-chatgpt-images-2-0/)


[59] William Peebles and Saining Xie. Scalable diffusion models with transformers. In _2023 IEEE/CVF International_

_Conference on Computer Vision (ICCV)_, pp. 4172–4182. IEEE, 2023.


[60] Dustin Podell, Zion English, Kyle Lacey, Andreas Blattmann, Tim Dockhorn, Jonas Müller, Joe Penna, and

Robin Rombach. Sdxl: Improving latent diffusion models for high-resolution image synthesis. In _International_
_Conference on Learning Representations_, volume 2024, pp. 1862–1874, 2024.


[61] Yifan Pu, Yiming Zhao, Zhicong Tang, Ruihong Yin, Haoxing Ye, Yuhui Yuan, Dong Chen, Jianmin Bao, Sirui

Zhang, Yanbin Wang, Lin Liang, Lijuan Wang, Ji Li, Xiu Li, Zhouhui Lian, Gao Huang, and Baining Guo. Art:
Anonymous region transformer for variable multi-layer transparent image generation. In _Proceedings of the_
_Computer Vision and Pattern Recognition Conference_, pp. 7952–7962, 2025.


[62] Fabio Quattrini, Vittorio Pippi, Silvia Cascianelli, and Rita Cucchiara. Alfie: Democratising rgba image

generation with no $$$. In _European Conference on Computer Vision_, pp. 38–55. Springer, 2024.


[63] Qwen Team. Qwen-image-2512. [https://qwen.ai/blog?id=qwen-image-2512, 2025.](https://qwen.ai/blog?id=qwen-image-2512)


19

[64] Qwen Team. Qwen-image-edit-2509. [https://qwen.ai/blog?id=qwen-image-edit-2509, 2025.](https://qwen.ai/blog?id=qwen-image-edit-2509)


[65] Qwen Team. Qwen-image-edit-2511. [https://qwen.ai/blog?id=qwen-image-edit-2511, 2025.](https://qwen.ai/blog?id=qwen-image-edit-2511)


[66] Qwen Team. Qwen-image-3.0. [https://qwen.ai/blog?id=qwen-image-3.0, 2026.](https://qwen.ai/blog?id=qwen-image-3.0)


[67] Robin Rombach. High-resolution image synthesis with latent diffusion models. _arXiv preprint arXiv:2112.10752_,

2022.


[68] Team Seedream, Yunpeng Chen, Yu Gao, Lixue Gong, Meng Guo, Qiushan Guo, Zhiyao Guo, Xiaoxia Hou,

Weilin Huang, Yixuan Huang, et al. Seedream 4.0: Toward next-generation multimodal image generation. _arXiv_
_preprint arXiv:2509.20427_, 2025.


[69] Jiaming Song, Chenlin Meng, and Stefano Ermon. Denoising diffusion implicit models. _arXiv_ _preprint_
_arXiv:2010.02502_, 2020.


[70] Lin Song, Wenbo Li, Guoqing Ma, Wei Tang, Bo Wang, Yuan Zhang, Yijun Yang, Yicheng Xiao, Jianhui Liu,

Yanbing Zhang, et al. Joyai-image: Awaking spatial intelligence in unified multimodal understanding and
generation. _arXiv preprint arXiv:2605.04128_, 2026.


[71] Meituan LongCat Team, Hanghang Ma, Haoxian Tan, Jiale Huang, Junqiang Wu, Jun-Yan He, Lishuai Gao,

Songlin Xiao, Xiaoming Wei, Xiaoqi Ma, et al. Longcat-image technical report. _arXiv preprint arXiv:2512.07584_,
2025.


[72] Super Intelligence Team, Changhao Qiao, Chao Hui, Chen Li, Cunzheng Wang, Dejia Song, Jiale Zhang, Jing Li,

Qiang Xiang, Runqi Wang, et al. Firered-image-edit-1.0 technical report. _arXiv preprint arXiv:2602.13344_, 2026.


[73] Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N Gomez, Łukasz Kaiser,

and Illia Polosukhin. Attention is all you need. _Advances in neural information processing systems_, 30, 2017.


[74] Peng Wang, Yichun Shi, Xiaochen Lian, Zhonghua Zhai, Xin Xia, Xuefeng Xiao, Weilin Huang, and Jianchao

Yang. Seededit 3.0: Fast and high-quality generative image editing. _arXiv preprint arXiv:2506.05083_, 2025.


[75] Zile Wang, Hao Yu, Jiabo Zhan, and Chun Yuan. Alphavae: Unified end-to-end rgba image reconstruction and

generation with alpha-aware representation learning. _arXiv preprint arXiv:2507.09308_, 2025.


[76] Chenfei Wu, Jiahao Li, Jingren Zhou, Junyang Lin, Kaiyuan Gao, Kun Yan, Sheng-ming Yin, Shuai Bai, Xiao Xu,

Yilei Chen, et al. Qwen-image technical report. _arXiv preprint arXiv:2508.02324_, 2025.


[77] Chenyuan Wu, Pengfei Zheng, Ruiran Yan, Shitao Xiao, Xin Luo, Yueze Wang, Wanli Li, Xiyan Jiang, Yexin Liu,

Junjie Zhou, Ze Liu, Ziyi Xia, Chaofan Li, Haoge Deng, Jiahao Wang, Kun Luo, Bo Zhang, Defu Lian, Xinlong
Wang, Zhongyuan Wang, Tiejun Huang, and Zheng Liu. Omnigen2: Exploration to advanced multimodal
generation. _arXiv preprint arXiv:2506.18871_, 2025.


[78] Bin Xia, Bohao Peng, Yuechen Zhang, Junjia Huang, Jiyang Liu, Jingyao Li, Haoru Tan, Sitong Wu, Chengyao

Wang, Yitong Wang, et al. Dreamomni2: Multimodal instruction-based editing and generation. _arXiv preprint_
_arXiv:2510.06679_, 2025.


[79] Bin Xia, Yuechen Zhang, Jingyao Li, Chengyao Wang, Yitong Wang, Xinglong Wu, Bei Yu, and Jiaya Jia.

Dreamomni: Unified image generation and editing. In _2025 IEEE/CVF Conference on Computer Vision and Pattern_
_Recognition (CVPR)_, pp. 28533–28543. IEEE, 2025.


[80] Ruihao Xia, Yu Liang, Peng-Tao Jiang, Hao Zhang, Qianru Sun, Yang Tang, Bo Li, and Pan Zhou. Towards

natural image matting in the wild via real-scenario prior. _arXiv preprint arXiv:2410.06593_, 2024.


[81] Shitao Xiao, Yueze Wang, Junjie Zhou, Huaying Yuan, Xingrun Xing, Ruiran Yan, Chaofan Li, Shuting Wang,

Tiejun Huang, and Zheng Liu. Omnigen: Unified image generation. In _2025 IEEE/CVF Conference on Computer_
_Vision and Pattern Recognition (CVPR)_, pp. 13294–13304. IEEE, 2025.


[82] Yixian Xu, Kaiyuan Gao, Yuxiang Chen, Yilei Chen, Zecheng Tang, Zihao Liu, Zikai Zhou, Deqing Li, Hao

Meng, Kuan Cao, et al. Qwen-image-2.0-rl technical report. _arXiv preprint arXiv:2606.27608_, 2026.


[83] Shuai Yang, Wei Huang, Ruihang Chu, Yicheng Xiao, Yuyang Zhao, Xianbang Wang, Muyang Li, Enze

Xie, Yingcong Chen, Yao Lu, et al. Longlive: Real-time interactive long video generation. _arXiv_ _preprint_
_arXiv:2509.22622_, 2025.


[84] Jingfeng Yao, Xinggang Wang, Shusheng Yang, and Baoyuan Wang. Vitmatte: Boosting image matting with

pre-trained plain vision transformers. _Information Fusion_, 103:102091, 2024.


[85] Jingfeng Yao, Xinggang Wang, Lang Ye, and Wenyu Liu. Matte anything: Interactive natural image matting

with segment anything model. _Image and Vision Computing_, 147:105067, 2024.


[86] Jingfeng Yao, Bin Yang, and Xinggang Wang. Reconstruction vs. generation: Taming optimization dilemma in

latent diffusion models. In _Proceedings of the Computer Vision and Pattern Recognition Conference_, pp. 15703–15712,
2025.


20

[87] Shengming Yin, Zekai Zhang, Zecheng Tang, Kaiyuan Gao, Xiao Xu, Kun Yan, Jiahao Li, Yilei Chen, Yuxiang

Chen, Heung-Yeung Shum, Lionel M. Ni, Jingren Zhou, Junyang Lin, and Chenfei Wu. Qwen-image-layered:
Towards inherent editability via layer decomposition. _arXiv preprint arXiv:2512.15603_, 2025.


[88] Shengming Yin, Zekai Zhang, Yixian Xu, Kaiyuan Gao, Zhendong Wang, Lihan Jiang, Ningyuan Tang, Tianhe

Wu, Xiaoyue Chen, Yanran Zhang, et al. Qwen-image-layered 1.5: Unified image generation and editing with
native transparency awareness. In _Proceedings of the 2026 Conference on Empirical Methods in Natural Language_
_Processing_, pp. 54711–54723, 2026.


[89] Tianwei Yin, Qiang Zhang, Richard Zhang, William T Freeman, Fredo Durand, Eli Shechtman, and Xun Huang.

From slow bidirectional to fast autoregressive video diffusion models. In _2025 IEEE/CVF Conference on Computer_
_Vision and Pattern Recognition (CVPR)_, pp. 22963–22974. IEEE, 2025.


[90] Hao Yu, Jiabo Zhan, Zile Wang, Jinglin Wang, Huaisong Zhang, Hongyu Li, Xinrui Chen, Yongxian Wei, and

Chun Yuan. Omnialpha: A sequence-to-sequence framework for unified multi-task rgba generation. _arXiv_
_preprint arXiv:2511.20211_, 2025.


[91] Qifan Yu, Wei Chow, Zhongqi Yue, Kaihang Pan, Yang Wu, Xiaoyang Wan, Juncheng Li, Siliang Tang, Hanwang

Zhang, and Yueting Zhuang. Anyedit: Mastering unified high-quality image editing for any idea. In _2025_
_IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)_, pp. 26125–26135. IEEE, 2025.


[92] Z.ai. "glm-image", 2026. [URL https://github.com/zai-org/GLM-Image.](https://github.com/zai-org/GLM-Image) Accessed: 2026-05-14.


[93] Kai Zhang, Lingbo Mo, Wenhu Chen, Huan Sun, and Yu Su. Magicbrush: A manually annotated dataset for

instruction-guided image editing. _Advances in neural information processing systems_, 36:31428–31449, 2023.


[94] Lvmin Zhang and Maneesh Agrawala. Transparent image layer diffusion using latent transparency. _arXiv_

_preprint arXiv:2402.17113_, 2024.


[95] Xinyang Zhang, Wentian Zhao, Xin Lu, and Jeff Chien. Text2layer: Layered image generation using latent

diffusion model. _arXiv preprint arXiv:2307.09781_, 2023.


[96] Bing Zhao, Chenfei Wu, Deqing Li, Hao Meng, Jiahao Li, Jie Zhang, Jingren Zhou, Junyang Lin, Kaiyuan Gao,

Kuan Cao, et al. Qwen-image-2.0 technical report. _arXiv preprint arXiv:2605.10730_, 2026.


[97] Bowen Zheng, Jintao Lin, Changheng Yi, Haoran Yang, Binxiao Huang, Chenyang Lei, Rui Liu, and Xihui

Liu. Mdmr-bench: A multi-dimensional benchmark for multi-reference image generation. _arXiv_ _preprint_
_arXiv:2610.32459_, 2026.


[98] Kaiwen Zheng, Huayu Chen, Haotian Ye, Haoxiang Wang, Qinsheng Zhang, Kai Jiang, Hang Su, Stefano Ermon,

Jun Zhu, and Ming-Yu Liu. Diffusionnft: Online diffusion reinforcement with forward process. In _International_
_Conference on Learning Representations_, volume 2026, pp. 134129–134150, 2026.


[99] Peng Zheng, Dehong Gao, Deng-Ping Fan, Li Liu, Jorma Laaksonen, Wanli Ouyang, and Nicu Sebe. Bilateral

reference for high-resolution dichotomous image segmentation. _CAAI Artificial Intelligence Research_, 2024.


21

