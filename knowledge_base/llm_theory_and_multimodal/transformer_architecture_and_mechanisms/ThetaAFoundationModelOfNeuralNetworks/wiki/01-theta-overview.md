> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Theta: A Foundation Model of Neural Networks
**In one sentence:** Theta is a family of transformer autoencoders (200M, 1B, and 3B parameters) pretrained without labels on 170B weight tokens from 50,000 open-weight models curated from more than 3.2 million Hugging Face models, which compresses arbitrary networks 2× into a smooth, differentiable latent space that already supports embedding, reconstruction/refinement, and latent optimization.
## Key points
- Theta is pretrained with a single unsupervised reconstruction objective — no labels — on 170B weight tokens from 50,000 models curated from a pool of more than 3.2 million models on Hugging Face, in three sizes: Theta-200M, Theta-1B, and Theta-3B.
- Theta compresses the weights of an arbitrary network 2× into a smooth, differentiable latent space and decodes latents back into functional weights; a network can be moved through this latent space with gradients, in seconds, on one GPU.
- Embedding works out of the box: the nearest neighbor of a model in Theta's latent space is from the same domain 94% of the time, over the training collection (Section 6.1).
- Reconstruction and refinement work out of the box: networks are compressed 2×, decoded, and refined with 10 gradient steps on their latents using no training data, and top-1 accuracy averaged over six vision networks improves with the size of Theta (Sections 6.2 and 6.3).
- Latent optimization works out of the box: a small CIFAR-10 CNN trained by running Adam on Theta-200M's latents reaches 66% test accuracy in 2.8× fewer steps than Adam on the weights, while weights written directly by an LLM agent plateau near 30% (Section 6.4).
- Larger Theta models are better on most tasks, and at equal compute a larger model helps more than more training tokens.
- The motivation is that LLM-based weight space programming does not scale: at about two tokens per weight, repairing the 172k-weight car policy took 355k input tokens in a single turn, and one editing session on a 0.8B-parameter language model accumulated 1.5M tokens.
- Theta scales the weight-space autoencoder line of SANE (Schürholt et al., 2024) and Falk et al. (2025b) to 50,000 models and up to 3B parameters, adding a variational latent space and text conditioning, with neuron-wise tokenization, a variational bottleneck with 2× compression, and LAPE (language-augmented positional embedding).
---
## Abstract: a foundation model that learns from neural networks themselves
Authors: Boris Knyazev, Urban Lutz, Damian Falk, David Jin, Aron Asefaw, Léo Meynent, Moritz Grävinghoff, Tobias Ettling, Konstantinos Tzevelekakis, Rico Städeli, and Damian Borth (Weight Space Labs; †equal contribution; correspondence: `theta@weightspacelabs.ai`).

> "Today's neural networks learn from text, images, or code. We introduce Theta, a foundation model that learns from neural networks themselves by encoding and decoding their weights directly."

Theta is a family of transformer autoencoders (200M, 1B, and 3B parameters), each pretrained without labels on 170B weight tokens from 50,000 open-weight models curated from more than 3.2 million models on Hugging Face. Resources named in the chunk: project page `https://weightspacelabs.ai/theta/`, code at `https://github.com/weightspacelabs/theta`, and a Hugging Face collection at `https://huggingface.co/collections/weightspacelabs/theta`.

### Figure 1: capabilities after reconstruction-only pretraining

![Figure 1, panel images from the source part 1](images/source-p1-1.png)
![Figure 1, panel images from the source part 2](images/source-p1-2.png)

**Figure 1.** "Theta's initial capabilities, after pretraining with a reconstruction objective only."

| Capability | Mechanism described in the chunk | Result stated in the chunk |
|---|---|---|
| (a) Embed | Nearest neighbor of a model in Theta-1B's latent space, over the training collection (text, vision, audio, multimodal) | Same-domain nearest neighbor **94%** of the time (Section 6.1) |
| (b) Reconstruct and refine | Average of 6 vision networks compressed 2×, decoded, and refined with 10 gradient steps on their latents, using no training data | Top-1 accuracy improves with the size of Theta — Theta-200M < Theta-1B < Theta-3B (Sections 6.2 and 6.3) |
| (c) Train | A small CIFAR-10 CNN trained by running Adam on Theta-200M's latents, vs. Adam on the weights and vs. LLM weight space programming | **66%** test accuracy in **2.8× fewer steps** than Adam on the weights; LLM-written weights plateau near **30%** (Section 6.4) |

## 1 Introduction: why weights as a data modality
The paper opens with the observation that AI models have always needed long and expensive pretraining, post-training, or fine-tuning for best performance, and asks: "What if we could simply edit or generate the weights of a neural network model?" The idea that one network can produce or modify the weights of another goes back to the fast weight programmers (Schmidhuber, 1991, 1992) and converged into the research area of *Weight Space Learning*.

### Weight space programming does not scale
Takehi et al. (2026a) revisited editing, evaluating, and reasoning about weights with frontier LLMs ("Weight Space Programming"): recent LLMs can identify which game a reinforcement learning policy was trained on from its raw weights, repair a broken car-driving policy by editing its weights, and synthesize small game-playing policies from scratch. But an LLM agent reads weights as text at about two tokens per weight:

| Example in the chunk | Token cost |
|---|---|
| Repairing the 172k-weight car policy | 355k input tokens in a single turn |
| One editing session on a 0.8B-parameter language model | 1.5M tokens accumulated |
| Reading every weight of even a small language model | Hundreds of millions to billions of tokens of a frontier model — far more than ordinary fine-tuning costs (Section A; Grävinghoff et al., 2026) |

Tooling such as Python can reduce the token budget, but in its current state weight space programming does not scale. Rather than a general LLM with off-the-shelf tools, a model designed to treat *weights as a data modality* could change how neural networks are trained, adapted, or even used at inference — yet no such model existed at scale.

### Theta as a latent space for neural networks
Stable Diffusion (Rombach et al., 2022) and FLUX (Black Forest Labs, 2024) do not generate or edit pixels directly: they work in the latent space of an autoencoder, where a small move changes the image in a meaningful way. Theta offers such a latent space for neural networks: it compresses arbitrary models into a compact latent space in which networks can be read and optimized, and potentially edited and generated, and a network can be moved through it with gradients, in seconds, on one GPU. Like GPT-1 (Radford et al., 2018), Theta is only *pretrained* with a single unsupervised objective; the authors expect post-training and fine-tuning for specific tasks to build on it.

Theta's most direct predecessors are the weight-space autoencoder SANE (Schürholt et al., 2024) and its successor (Falk et al., 2025b), trained on heterogeneous models collected from public hubs (Hugging Face) instead of lab-made model zoos. Theta takes the idea to large-scale pretraining on 50,000 models from most domains and up to 3B parameters, and adds a variational latent space and text conditioning.

### Contributions
- **Model.** Theta, a family of transformer autoencoders of neural network weights with a simple neuron-wise tokenization, a variational bottleneck with 2× compression, and LAPE, a language-augmented positional embedding (Section 3).
- **Data.** 50,000 models (about 170B weight tokens) curated from more than 3.2M Hugging Face repositories with a quality score built from metadata signals, plus safety and license screens (Section 4).
- **Scale.** Theta-200M, Theta-1B, and Theta-3B pretrained on the full collection, with a study of how model size and training tokens affect downstream behavior (Sections 5 and 6).
- **Capabilities without task-specific training (Figure 1).** The latent space organizes models by domain and model family (Section 6.1); Theta reconstructs unseen networks, and a few gradient steps on the latents recover much of the remaining accuracy (Sections 6.2 and 6.3); optimizing through Theta's frozen decoder trains a network in fewer steps than Adam on the weights, comparing favorably with NiNo (Knyazev et al., 2025), a model trained specifically to accelerate optimization (Section 6.4).
- **Release.** The three models, code examples, and the model zoos used for evaluation (`https://github.com/weightspacelabs/theta`).

## 2 Related Work
### Weight space learning
Weight space learning studies what can be learned from neural network weights and how. Milestones named in the chunk: predicting a network's accuracy from its weights (Unterthiner et al., 2020; Schürholt et al., 2021); generating weights with hypernetworks and generative models; symmetry-aware architectures for weights; datasets of model zoos; scaling weight-space architectures to larger and more diverse models; learning from models in the wild (Falk et al., 2025b; Hanna et al., 2026); aligning weights with the data they were trained on (Asefaw et al., 2026); and, recently, diffusion over humanoid robot policies (Cheng et al., 2026). Several methods encode weights into a latent space, deterministic or variational, and generate new weights from it. Theta follows the autoencoding line of SANE (Schürholt et al., 2024) and Falk et al. (2025b) and scales it by more than an order of magnitude in the number, size, and diversity of training models, as well as in autoencoder size.

### Networks that program, generate, and compress other networks
The idea that one neural network can produce or change the weights of another is more than three decades old. In fast weight programmers (Schmidhuber, 1991, 1992, 1993a), a slow network learns by gradient descent to program rapid changes of a second network's fast weights; Transformers with linearized self-attention are formally equivalent to them (Schlag et al., 2021; Schmidhuber, 2021). Self-referential weight matrices read and rewrite their own weights, and a related body of work searches for networks in a *compressed* description of their weights, such as short programs or a few frequency-domain coefficients. Hypernetworks generate weights with one forward pass (Ha et al., 2017). Theta follows this direction: its decoder outputs the weights of other networks, and latent optimization (Section 6.4) is a search in a compressed weight space — neither hand-designed nor meta-learned for one task family, but learned without labels from 50,000 heterogeneous public models.

### LLMs that read and write weights
Weight space programming (Takehi et al., 2026a) uses a general-purpose LLM agent to read weights written out as text and edit them by reasoning. This requires no weight-specific model, but each edit is a discrete guess, and the cost grows with about two LLM tokens per weight (Section A). Theta is complementary: a specialized, differentiable tool that an agent, or an agent-based optimizer (Bai et al., 2026), can call. The chunk states Theta is compared to weight space programming on a small CNN in Section 6.4.
**Covers:** Title, abstract, Figure 1, Introduction (Section 1), and the beginning of Related Work (Section 2: weight space learning; networks that program/generate/compress other networks; LLMs that read and write weights).