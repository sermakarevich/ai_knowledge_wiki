# **Qwen-Image-2.1: A General, Fast, and Strong** **Open Image Generation Foundation Model**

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
