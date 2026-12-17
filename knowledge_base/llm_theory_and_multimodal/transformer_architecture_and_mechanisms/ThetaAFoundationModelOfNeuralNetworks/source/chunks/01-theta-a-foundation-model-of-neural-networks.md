# **Theta: A Foundation Model of Neural Networks**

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
