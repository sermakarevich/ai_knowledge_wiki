# **Towards Training Your Language Flow Model from Scratch**

## **Towards Training Your Language Flow Model from Scratch**

**Adnen Abdessaied** [1] **Ravichandra Addanki** [1] **Axel Sauer** [1] **Dustin Podell** [1] **Robin Rombach** [1]

**Abstract**

We give a scalable recipe for training language
flow models from scratch, geared toward the discrete nature of language and guided by an analysis of the noise level at which a token becomes
decodable from its noisy embedding. With this
recipe, we train FLUNG 8B with variational flow
matching on roughly 1T text tokens and on opensource data only. In a controlled comparison at
1B scale, with identical data, tokenizer and training budget, the flow model keeps its quality under
parallel decoding far better than discrete diffusion.
Our 8B model is competitive with open-source
discrete diffusion baselines in mathematical reasoning, code generation and instruction following,
while preserving its quality under aggressive parallel decoding. Furthermore, it can be distilled
to reach speed-ups of up to 13 _×_ compared to the
full model. The aim of this work is to take language flow beyond the proof-of-concept stage and
demonstrate that it is a viable option for generalpurpose language modeling. Model weights are

**1. Introduction**

Diffusion and flow-based models (Ho et al., 2020; Lipman
et al., 2023) have emerged as the de facto standard for contemporary visual generative modeling, achieving state-ofthe-art quality across a broad range of perceptual domains.
Their canonical mean-squared error (MSE) training objective, however, implicitly imposes a Gaussian observation
model on the data. While this assumption is well matched
to data that live on continuous manifolds, such as images
(Rombach et al., 2022; Esser et al., 2024; Labs, 2025), audio
(Kong et al., 2021; Liu et al., 2023a; Evans et al., 2024),
or video (Blattmann et al., 2023b;a; Yang et al., 2025b;
Kong et al., 2024), it is fundamentally misspecified when
the underlying distribution is discrete or otherwise departs

1Black Forest Labs. Correspondence to: Adnen Abdessaied
_<_ adnen@blackforestlabs.ai _>_ .

_Preprint._ _December 4, 2026._

from Gaussianity. This mismatch is most apparent when
moving from continuous signals to inherently discrete data
where samples are drawn from a categorical distribution.
To address precisely this mismatch, variational flow matching (VFM) (Eijkelboom et al., 2024) replaced the Gaussian
observation model with a categorical one, recasting the
regression target as a distribution over discrete outcomes.
Subsequent studies (Chen et al., 2026; Potaptchik et al.,
2026) extended this framework to language modeling. Unlike autoregressive and masked discrete diffusion models,
which commit irrevocably to emitted tokens, a VFM model
can continue revising _every_ token in the sequence up until
the final sampling step. Thus, it inherits the distillation machinery of continuous flows (Roos et al., 2026; Potaptchik
et al., 2026; Lee et al., 2026; Davis et al., 2026), enabling
significant sampling speed-ups.

Despite its theoretical promise, scaling VFM to natural
language remains far from straightforward. Existing approaches have largely served as proofs of concept rather
than general-purpose language models, in part because the
training ingredients, optimization dynamics, and sampling
behavior of this new model class are still poorly understood. Current works typically optimize for unconditional
generative perplexity and evaluate on narrow downstream
tasks such as translation or summarization. Thus, it remains unclear whether language flow models can provide
the broad capabilities we expect from a modern language
model, i.e., answering prompts, following instructions, reasoning through math problems and writing code.

The main goal of this work is to investigate whether and how
language flow models can achieve such capabilities. Concretely, we show how to train flow models from the ground
up on natural language, and we deliberately restrict ourselves to an open setting. Specifically, we train exclusively
on open-source data and rely on _no_ external pre-trained
models [1], such as pre-trained embedding weights, language
encoders (Devlin et al., 2019; Raffel et al., 2020) or causal
models (Grattafiori et al., 2024; Yang et al., 2025a) for initialization.

In summary, we make the following contributions:

1. We explain why a recipe carried over from image flow

1We only use a standard pre-trained Qwen3 BPE tokenizer.

1

**Towards Training Your Language Flow Model from Scratch**

Sigma 8B

90

75

1 2 4 8

60

45

1 2 4 8

LLaMA3 8B
LLaDA 8B

LLaDA 1.5 8B
iLLaDA 8B-thinking

Dream 7B
d1-LLaDA 8B

STP 8B
OLMo 3 7B (AR reference)

80

60

40

![](../images/source-p2-1.png)

1 2 4 8

1 2 4 8

7.5

5.0

2.5

75

50

25

60

50

40

![](../images/source-p2-2.png)

1 2 4 8

1 2 4 8

80

60

40

75

50

![](../images/source-p2-3.png)

1 2 4 8

1 2 4 8

![](../images/source-p2-4.png)

![](../images/source-p2-5.png)

![](../images/source-p2-6.png)

![](../images/source-p2-7.png)

![](../images/source-p2-8.png)

tokens per forward pass (slow → fast)

_Figure 1._ FLUNG is competitive with open-source discrete diffusion models of its size while generating more tokens per network forward

pass. However, it still trails strong autoregressive models such as OLMo 3 7B on most benchmarks. ES denotes early stopping.

models fails for language, and give a scalable alternative geared toward the discrete nature of language. In
particular, we characterize the decodability boundary
_t_ _[⋆]_ as a function of the embedding radius _c_ and show
that pairing a small fixed radius (well below _[√]_ _de_ ) with
a _t_ _[⋆]_ -aligned noise schedule substantially improves sample quality in our setup.

2. We distill our model into a sampler that needs 13 _×_
fewer forward passes than the full model while still
remaining competitive on all downstream benchmarks.

3. We post-train the distilled model with offline RL (DPO)
followed by online RL and use the flow map’s crossentropy energy as a proxy for its log-likelihood.

4. With this recipe, we train _FLUNG_, an 8B model [2], from
scratch on 1T open-source tokens. It matches opensource discrete diffusion models across math, code,
and instruction following while retaining quality under
aggressive parallel decoding.

5. In a controlled comparison at 1B scale with identical data and training budget, we show that FLUNG
keeps its quality under parallel decoding far better than
masked and uniform-noise discrete diffusion.

**2. Related Work**

**Continuous diffusion for language.** The idea of diffusing
text in a continuous space goes back to Diffusion-LM (Li
et al., 2022), CDCD (Dieleman et al., 2022) and Plaid (Gulrajani & Hashimoto, 2023). Subsequent works revisited the
diffusion space ranging from contextual embeddings (Hu
et al., 2026) over smoothed embeddings (Shabalin et al.,

2Excluding the embedding and LM-head layers.

2026) to bits of the token ID (Batzolis et al., 2026) or beliefs
on the simplex (Deschenaux et al., 2026). Other works addressed the training recipe instead. LangFlow (Chen et al.,
2026) proposed a learnable Gumbel noise schedule and
trained with self-conditioning (Chen et al., 2023), whereas
RePlaid (Yang et al., 2026b) showed that continuous diffusion scales competitively with discrete diffusion. One of the
major attractions of continuous diffusion is that it can be
distilled into flow maps (Roos et al., 2026; Potaptchik et al.,
2026), which learn to jump directly between timesteps and
thus promise larger sampling speed-ups.

Very recently and concurrently with our work, Sigma (Yang
et al., 2026a) scaled continuous diffusion over learned token
embeddings to 8B parameters. However, they warm-started
from a pre-trained autoregressive model and trained with
an auxiliary autoregressive loss. Moreover, their diffusion
loss was a mean-squared error that is prone to collapsing the
token embeddings (Chen et al., 2026). Indeed, they observed
a collapse to a few effective dimensions and countered it
with a uniformity regularizer, adding complexity to training.
In contrast, FLUNG has a simpler objective and is trained
from scratch with a cross-entropy loss at every noise level,
which is the natural choice for categorical data. Apart from
this effort, prior models trained from scratch remained small
(Davis et al., 2026), and larger ones such as TESS 2 (Tae
et al., 2025) were adapted from autoregressive models.

**Normalized embeddings.** It is common practice in continuous language models to normalize the token embeddings.
For instance, LangFlow (Chen et al., 2026) and RePlaid
(Yang et al., 2026b) length-normalized the embeddings, and
Spherical Flows (Chemseddine et al., 2026) and S-FLM
(Deschenaux & Gulcehre, 2026) ran the whole process on
the unit sphere. We show that normalization alone is not
enough and find that under Gaussian noise, the radius of the

2

**Towards Training Your Language Flow Model from Scratch**

embeddings sets how hard denoising is and is thus a critical
hyperparameter for model performance.

**Reinforcement learning for diffusion models.** A known
challenge for reinforcement learning with diffusion models
is that they do not have a tractable log-likelihood that preference optimization (Rafailov et al., 2023) and policy-gradient
methods such as GRPO (Shao et al., 2024) rely on. As a
workaround, masked diffusion methods use tractable likelihood proxies or variational estimates. Specifically, d1 (Zhao
et al., 2025) estimates per-token log-probabilities from one
forward pass with a randomly masked prompt. Moreover,
LLaDA 1.5 (Zhu et al., 2026) reduces the variance of the
ELBO for DPO by optimally allocating the Monte Carlo
budget. Finally, wd1 (Tang et al., 2026) avoids likelihood
ratios by only computing the estimate for the current policy, and SPG (Wang et al., 2026) combines a lower and an
upper bound depending on the sign of the advantage. On
the other hand, for continuous modalities, Diffusion-DPO
(Wallace et al., 2024) uses the denoising loss as a likelihood proxy, whereas Flow-GRPO (Liu et al., 2025) turns
the sampler into an SDE whose steps are Gaussian actions
with a tractable likelihood. Computing a masking ELBO
for a language flow model is somewhat out of distribution,
and using its categorical readout in one pass proved more
stable than per-step SDE likelihoods. We therefore follow
d1 (Zhao et al., 2025) and estimate the log-likelihood of
an answer from a single readout of the model and use this
estimate for both offline and online RL.

**Discrete** **diffusion** **and** **autoregressive** **models.** Autoregressive models (Grattafiori et al., 2024; Yang et al., 2025a;
Walsh et al., 2025) remain the reference for general-purpose
language modeling with the major limitation of generating
one token at a time. Discrete diffusion relaxes this constraint
by learning to generate multiple tokens in parallel. During
training, it corrupts the tokens themselves (either by masking them with a dedicated mask token (Austin et al., 2021;
Lou et al., 2024; Sahoo et al., 2024) or by replacing them
with a random token from the vocabulary (Schiff et al., 2025;
Sahoo et al., 2025)). LLaDA (Nie et al., 2025) and Dream
(Ye et al., 2025) scaled masked diffusion to 7B–8B parameters, and block diffusion (Arriola et al., 2025) bridged the
two paradigms by denoising blocks in a semi-autoregressive
manner. Fast-dLLM (Wu et al., 2026) made parallel decoding practical by committing every sufficiently confident
position at each step. Our language flow model keeps the
block structure but uses a continuous noise spectrum instead
and is less sensitive to more aggressive parallel decoding
than the discrete case.

**3. Background:** **VFM for Language Modeling**

**Setup.** We embed tokens _w_ = ( _w_ [1] _, . . ., w_ _[L]_ ) _∈V_ _[L]_, where
_V_ = _{_ 1 _, . . ., |V|}_ denotes the vocabulary, into a continuous
