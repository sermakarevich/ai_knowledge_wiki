# Towards Training Your Language Flow Model from Scratch
Source: https://arxiv.org/pdf/2612.06003
Kind: pdf
Fetched: 2026-12-10T16:36:27.285993+00:00
Tool: pdfparse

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



representation space using a learned embedding table _e_ :
_V_ _→_ R _[d][e]_ and stack their embeddings per position into the
clean state,



_x_ 0 = _e_ ( _w_ ) =




- _e_ ( _w_ [1] ) _, . . ., e_ ( _w_ _[L]_ )



(1)

_[l]_ 0 [=] _[ e]_ [(] _[w][l]_ [)] _[ ∈]_ [R] _[d][e]_ _[.]_




- _∈_ R _[L][×][d][e]_ _,_



_x_ _[l]_



Similarly to flow matching for continuous manifolds, we
seek to learn a denoising model _fθ_ that can invert the noising
process and transport noise _ε_ _∼_ _p_ 1 = _N_ (0 _, I_ ) to a data
point _x_ 0 _∼_ _p_ 0 = _p_ data.


**Noising** **process.** We use the linear (rectified-flow) path
(Liu et al., 2023b; Lipman et al., 2023) that interpolates
between the clean state _x_ 0 and Gaussian noise _ε_ given by


_xt_ = (1 _−_ _t_ ) _x_ 0 + _t ε,_ _ε ∼N_ (0 _, I_ ) _,_ _t ∈_ [0 _,_ 1] _._ (2)


Thus, the noising process can be written in a closed form as
the likelihood



_q_ ( _xt_ _| w_ ) = _N_ - _xt_ ; (1 _−_ _t_ ) _e_ ( _w_ ) _,_ _t_ [2] _I_ - _._ (3)



**Denoising** **process.** To generate, we need to invert the
corruption. By Bayes’ rule, the denoising posterior is


_p_ ( _w_ _| xt_ ) _∝_ _p_ data( _w_ ) _q_ ( _xt_ _| w_ ) _._ (4)


Variational flow matching (Eijkelboom et al., 2024) recasts
flow matching (Lipman et al., 2023) as variational inference
by fitting a variational approximation _pθ_ ( _w_ _|_ _xt, t_ ) to the
denoising posterior of Equation 4. For discrete text, the
natural family is _categorical_ per position. Thus, we use a
bidirectional denoiser _fθ_ that reads the noised state _xt_ and
the time _t_ and emits per-position logits defining



_θ_ [= Cat]




- _**ϕ**_ _[l]_



_θ_



(5)



_pθ_ ( _w_ _| xt, t_ ) =



_L_



_l_ =1



_p_ _[l]_




_[l]_ _θ_ [(] _[w][l]_ _[|][ x][t][, t]_ [)] _[,]_ _p_ _[l]_




- _,_



_**ϕ**_ _[l]_




- _fθ_ ( _xt, t_ ) _[l]_ [�]



_∈_ ∆ _[|V|−]_ [1] _._



_θ_ [= softmax]



The family is trained with the cross-entropy loss to predict
the clean tokens from the noised state, i.e.,







_,_ (6)



_L_ CE( _θ_ ) = _−_ E _t, w, ε_




- _L_



_l_ =1



log _p_ _[l]_




_[l]_ _θ_ [(] _[w][l]_ _[|][ x][t][, t]_ [)]



where _t_ is drawn from a noise schedule _π_ and _ε ∼N_ (0 _, I_ ).


**The mean velocity.** The bridge from the learned posterior
back to a generative process is its _mean_ . The categorical
readout induces an expected clean state given by




    
_x_ ˆ0 = E _pθ_ [ _e_ ( _w_ ) _| xt_ ] _,_ _x_ ˆ _[l]_ 0 [=]

_v∈V_



_p_ _[l]_ _θ_ [(] _[v]_ _[|][ x][t][, t]_ [)] _[ e]_ [(] _[v]_ [)] _[.]_ (7)



3

(c) argmax flips per step (%)



**Towards Training Your Language Flow Model from Scratch**


(b) recovery and CE at t = 0.9



(a) input scale x0



2/de



10


5



![](../images/source-p4-1.png)

0 5 10 15 20
step (k)





![](../images/source-p4-2.png)

20


0

1.00 0.75 0.50 0.25 0.00
t (sampling runs 1 0)



1.0


0.5


0.0





0



![](../images/source-p4-3.png)

0 2 4 6 8 10
step (k)



5


0



_Figure 2._ **The failure case.** **(a)** Squared embedding norms grow 8 _×_ ; normalization keeps them fixed. **(b)** Recovery at _t_ = 0 _._ 9 rises to

0 _._ 71 as the CE collapses. **(c)** Argmax flips only for _t >_ 0 _._ 85.



Eliminating _ε_ from Equation 2 and differentiating gives the
marginal velocity that transports noise to data


_vθ_ ( _xt, t_ ) = _[x][t][ −]_ _[x]_ [ˆ][0][(] _[x][t][, t]_ [)] _._ (8)

_t_


To generate, we draw _x_ 1 _∼N_ (0 _, I_ ) and integrate the
probability-flow ODE d _xt/_ d _t_ = _vθ_ ( _xt, t_ ) backward from
_t_ = 1 to _t_ = 0. At the last step, we decode each position by
_w_ _[l]_ = arg max _v p_ _[l]_ _θ_ [(] _[v]_ _[|][ x][t][, t]_ [)][.]


**Architecture.** Our denoiser _fθ_ is a standard diffusion transformer (DiT (Peebles & Xie, 2023)) that receives the noise
level _t_ through adaptive layer normalization in every block.


**4. Method**


**Experimental setup.** All experiments in this section use a
DiT with 360M parameters trained on about 10 _._ 5B tokens of
FineWeb-Edu (Penedo et al., 2024), with 12 layers of width
_d_ model = _de_ = 768 and the Qwen3 tokenizer (Yang et al.,
2025a) whose vocabulary has _|V|_ = 151 _,_ 936 tokens. We
adopt self-conditioning from prior work (Chen et al., 2023;
2026) with probability _p_ = 0 _._ 5 during training. For evaluation, we use MAUVE (Pillutla et al., 2021) on 2 _,_ 000 unconditional samples, against 2 _,_ 000 held-out FineWeb-Edu
examples. Where MAUVE cannot separate two variants,
we fall back to generative perplexity (gen-PPL). As in prior
work, both metrics use GPT-2 Large (Radford et al., 2019)
as the judge. We refer to Appendix C and Appendix D for
more details about our setup.


**4.1. Failure Case Analysis**


We start from a training setup inherited directly from image diffusion (Esser et al., 2024) where we draw the flow
time _t_ from the logit-normal distribution _t_ = _σ_ ( _z_ ) with
_z_ _∼N_ (0 _,_ 1). Furthermore, we place no constraint on the
learned embedding table as is common practice in standard
language-model training.


**The embedding norms explode.** As shown in Figure 2a,
the squared norm of the embedding rows grows 8 _×_ when
left unconstrained. Since the likelihood (Equation 3) and the
posterior (Equation 4) are both defined relative to the em


with rows initialized uniformly on the unit sphere. This is
the intuitive choice of CDCD (Dieleman et al., 2022) and
LangFlow (Chen et al., 2026). The normalization enforces
_∥x_ _[l]_ 0 _[∥]_ [=] _[√][d][e]_ [throughout] [training,] [so] [the] [model] [can] [no]

longer buy signal-to-noise ratio by growing its embeddings
as illustrated in Figure 2a.


**4.3. Scaling the Embeddings**

LangFlow (Chen et al., 2026) fixes the scale to _[√]_ _de_ and
RePlaid (Yang et al., 2026b) uses unit-norm rows with a
learned noise schedule. In contrast, spherical approaches
such as Spherical Flows (Chemseddine et al., 2026) and
S-FLM (Deschenaux & Gulcehre, 2026) use non-Gaussian
noise on the unit sphere. Instead, we question the scale _[√]_ _de_
under Gaussian noise. Specifically, we replace it by a free



bedding geometry, inflating row norms raises the model’s effective signal-to-noise ratio at _every_ step _t_ and, thus, makes
the noisy input trivially decodable.


**The** **cross-entropy** **collapses.** As a result, token recovery, i.e., the fraction of noised positions whose readout
arg max _v p_ _[l]_ _θ_ [(] _[v]_ _[|]_ _[x][t][, t]_ [)] [equals] [the] [clean] [token,] [reaches]

_≈_ 0 _._ 71 at _t_ = 0 _._ 9, i.e., on inputs that are almost pure noise
(Figure 2b). The cross-entropy at the same noise level falls
from 7 _._ 6 to 0 _._ 6, which leads to the categorical task providing
little gradient over most of the noise range.


**Sampling locks in early.** At generation, the high signal-tonoise ratio shows up as premature commitment. As shown in
Figure 2c, the fraction of positions whose arg max changes
between consecutive Euler steps spikes in a narrow band
near _t_ = 1 and is essentially zero for _t <_ 0 _._ 85.


**4.2. Normalizing the Embeddings**


To prevent the failure case, we keep the embeddings learned
but normalize them so that they cannot grow uncontrollably. The embedding remains a learned table of width
_de_ = _d_ model but rescaled to the typical norm of a standard
Gaussian sample in _de_ dimensions, giving



_e_ ˜( _v_ )
_∥e_ ˜( _v_ ) _∥_ 2



_,_ _e_ ˜( _v_ ) _∈_ R _[d][e]_ learned _,_ (9)



_e_ ( _v_ ) =




~~�~~ _de_



4

**Towards Training Your Language Flow Model from Scratch**



1.0


0.8


0.6


0.4


0.2


0.0



0.7


0.6


0.5


0.4


0.3



( c) self-flo w, c = 1.2

MAUVE gen-PPL



(b) learned schedule
MAUVE


0.58



(b) nearest-vertex recovery



20


10


0


10





(a) embedding scale c


embedding scale c



![](../images/source-p5-1.png)

fixed
c = 1.2





fixed



learned



![](../images/source-p5-2.png)

baseline + dual

timestep



+ self
flow



|(a) decodability boundary<br>c = 1.2 (ours)<br>c = d (prior work)|Col2|Col3|
|---|---|---|
||t<br>0.19<br>t<br>0.85<br>3.20||


t



![](../images/source-p5-3.png)

0.00 0.25 0.50 0.75 1.00
t



_Figure 3._ **Decodability boundary.** **(a)** Shaded area is

trivially decodable. **(b)** Nearest-vertex token recovery for
learned and random unit embeddings.



![](../images/source-p5-4.png)

_Figure 4._ All values are over three sampling seeds. **(a)** MAUVE _↑_ against

the embedding scale _c_ . **(b)** MAUVE _↑_ for the fixed and the learned noise
schedule. **(c)** MAUVE _↑_ and gen-PPL _↓_ for self-flow with _c_ = 1 _._ 2.



constant _c >_ 0 in Equation 9 such that _∥x_ _[l]_ 0 _[∥]_ [=] _[ c]_ [, and derive]

a decodability boundary _t_ _[⋆]_ as a function of _c_ .


**The decodability boundary.** Our proposition is based on
the observation that if we decode a noisy position to its
nearest vertex, we can recover the clean token as long as
the signal (1 _−_ _t_ ) _c_ outweighs the scaled noise _t ε_ along the
strongest of the _|V| −_ 1 competing directions. Proposition 1
locates the noise level _t_ _[⋆]_ at which the two balance. Below
_t_ _[⋆]_ the noisy input alone determines the token, and above it
the language prior must supply it.


**Proposition** **1** (Decodability boundary) **.** _We_ _consider_ _a_
_position_ _whose_ _clean_ _token_ _is_ _v_ _[⋆]_ _∈V._ _By_ _using_ _uv_ =
_e_ ˜( _v_ ) _/∥e_ ˜( _v_ ) _∥_ 2 _for_ _the_ _unit_ _embedding_ _rows,_ _we_ _can_ _write_
_the clean state as x_ 0 = _c uv⋆_ _and the noisy state at level t_
_as xt_ = (1 _−_ _t_ ) _c uv⋆_ + _t ε,_ _with ε_ _∼N_ (0 _, Ide_ ) _._ _Further,_
_we suppose that (1) the rows_ _uv_ _behave like independent_
_random_ _directions_ _in_ R _[d][e]_ _,_ _(2)_ 2 ln _|V|_ _<_ _de,_ _and_ _(3)_ _we_
_decode to the nearest vertex,_ ˆ _v_ = arg max _v⟨xt, uv⟩._ _Then,_
_to leading order in |V|, decoding recovers the clean token_
_(v_ ˆ = _v_ _[⋆]_ _)_ _at_ _every_ _noise_ _level_ _below_ _t_ _[⋆]_ _and_ _fails_ _at_ _every_

_level above it, where_



**Moving the training mass.** The capacity-hungry regime,
where the readout must fuse partial evidence with the language prior, is the band at and above _t_ _[⋆]_ . We therefore draw
_t_ from a logit-normal body centered there, mixed with two
thin uniform tails



_t ∼_ _α_ b _σ_




- _N_ ( _µ, s_ [2] )� + _α_ hi _U_ [ _t_ hi _,_ 1] + _α_ lo _U_ [0 _, t_ lo] _,_ (11)



where _α_ b = 1 _−_ _α_ hi _−_ _α_ lo is the weight of the body. In
Appendix A, we detail how we shift the body with _t_ _[⋆]_ when
_c_ changes and give the exact schedule hyperparameters we
used. In our preliminary experiments, we observed that
the tails gave a small improvement, so we decided to keep
them for our final schedule. With _c_ = 1 _._ 2 and this schedule,
token recovery at _t_ = 0 _._ 9 stays at _≈_ 0 _._ 04 throughout training
instead of rising to 0 _._ 71 as in Figure 2b, i.e., the noisy input
no longer gives the token away.


**Comparison** **with** **a** **learned** **noise** **schedule.** LangFlow
(Chen et al., 2026) learns the schedule by drawing levels
from a Gumbel distribution over the log noise-to-signal
ratio and fitting its parameters online to the per-token crossentropy so that the density follows the information gained
at each level. We implemented this approach in our model
and compared it with our fixed schedule at _c_ = _[√]_ _de_ . As
illustrated in Figure 4b, the learned schedule scores below
the fixed one at the same radius, and both fall well short of
_c_ = 1 _._ 2, the best scale in our ablation study of Figure 4a. To
keep the ablation cost manageable, we did not run a full grid
search over ( _c, µ_ ) independently of _t_ _[⋆]_ . Instead, we matched
the body’s log-SNR across scales and sampled on each run’s
training-time quantiles.


**Self-flow.** We also adopt Self-Flow (Chefer et al., 2026) with
its default hyperparameters: each position takes a second
noise level with probability 0 _._ 25 (the _dual_ _timestep_ ), and
a cosine loss with weight 0 _._ 8 aligns the student’s features
after 30% of the blocks with those of an EMA teacher after
70% of the blocks, with the teacher only seeing the input at
the cleaner level. As shown in Figure 4c, the dual timestep
lowers gen-PPL without improving MAUVE. Adding the
teacher loss improved MAUVE while lowering gen-PPL
further, so we decided to keep it for pre-training.




- _−_ 1 _/_ 2
_._



1
_t_ _[⋆]_ = _r_ _[⋆]_ =
1 + _r_ _[⋆]_ _/c_ _[,]_




   �2 ln _|V|_ 1 _−_ [2 ln] _[ |V|]_
_de_



(10)
_Equivalently, decoding succeeds exactly when the log-SNR_
_λt_ = 2 ln�(1 _−_ _t_ ) _c/t_ - _exceeds_ _λ_ _[⋆]_ = 2 ln _r_ _[⋆]_ _,_ _a_ _threshold_



_λt_ = 2 ln�(1 _−_ _t_ ) _c/t_ - _exceeds_ _λ_ _[⋆]_ = 2 ln _r_ _[⋆]_ _,_ _a_ _threshold_

_that does not depend on c._



�(1 _−_ _t_ ) _c/t_



We refer to Appendix B for the proof. Note that _de_ barely
moves _t_ _[⋆]_ . Therefore, the same scale applies to a wide range
of embedding dimensions. As shown in Figure 3a, for our
setup, the intuitive choice _c_ = _[√]_ _de_ places the boundary at
_t_ _[⋆]_ _≈_ 0 _._ 85, whereas _c_ = 1 _._ 2 places it at _t_ _[⋆]_ _≈_ 0 _._ 19. Figure 3b
verifies the prediction by decoding noisy embeddings to
their nearest vertex. For both scales, recovery collapses
within a narrow band around _t_ _[⋆]_, both for random unit rows
and the learned ones (Appendix B). Thus, similarly to the
unconstrained case, _c_ = _[√]_ _de_ only leaves a narrow band of
informative training signal concentrated in [ _t_ _[⋆]_ _,_ 1].



5

**Towards Training Your Language Flow Model from Scratch**


FLUNG (ours) MDM UDM AR



Average



HumanEval



GSM8K


16 32 64 128



30


20


10


0



IFEval


16 32 64 128



60


40


20


0



MATH


16 32 64 128



MBPP


16 32 64 128



30


15


0



HumanEval+


16 32 64 128



30


20


10


0



MBPP+


16 32 64 128



45


30


15


0



30


15


0



![](../images/source-p6-1.png)

![](../images/source-p6-2.png)

16 32 64 128 16
max steps / block (fast → slow)



30


15


0



16 32 64 128



30


15


0



![](../images/source-p6-3.png)

![](../images/source-p6-4.png)

![](../images/source-p6-5.png)

![](../images/source-p6-6.png)

![](../images/source-p6-7.png)

![](../images/source-p6-8.png)

_Figure 5._ **Parallel decoding with matched training** shows that FLUNG is more robust to parallel decoding than discrete diffusion

models and tends to better hold its generative quality at lower step budgets.



_Table 1._ **Pre-trained** models on generative benchmarks. Super
scripts give the number of shots.


**4.4. Semi-AR Training with a Variable First Block**


To use FLUNG as a language model, with prompts, answers
of arbitrary length and a natural stopping behavior, we adopt
semi-autoregressive generation as in block diffusion (Arriola
et al., 2025) where sequences are generated in blocks of _C_
tokens. As in block diffusion, we train on a clean and a
noisy copy of each document with block-causal attention,
draw one noise level per block and supervise only the noisy
copy. We add one twist to align training with sampling.
Specifically, the first block holds _r_ _∼U{_ 1 _, . . ., C}_ tokens,
so that a prompt of any length ends on a block boundary
seen in training.


**4.5. Matched Comparison at 1B Scale**


To fairly compare flow matching with discrete diffusion, we
considered four different models at 1B scale. Specifically,
we trained an autoregressive Llama-3-style model (AR), a
masked diffusion model (MDM) with LLaDA’s objective,
the same model with uniform-noise corruption (UDM), and
the VFM trained with our recipe of Section 4. All four
share a transformer with 24 blocks of width 1 _,_ 536 and 24
heads and are pre-trained on 100B tokens, mid-trained on
20B tokens and fine-tuned on the same data. The diffusion models use block size 32 during pre- and mid-training
and 128 during SFT. We sample the discrete variants with
confidence-threshold decoding (Wu et al., 2026) at _τ_ = 0 _._ 9
and VFM according to Table 6.


As shown in Figure 5, the autoregressive model is clearly
ahead of every diffusion model on all seven tasks. With one
token per step, the VFM and MDM are on par on average
(23 _._ 3 and 24 _._ 1). However, the picture changes under aggres


sive parallel decoding, the main motivation for diffusion
language models. As the step budget shrinks, FLUNG loses
far less quality than MDM while remaining well ahead of
UDM. Specifically, at four tokens per step it leads on five of
the seven tasks, and at eight tokens per step on all seven.


**5. Scaling Up**


**5.1. Pre-Training and Mid-Training**


We scale FLUNG to 8B parameters and train with blocks of
_C_ = 32 tokens for 500k steps on about 0 _._ 82T tokens, with
sequences of up to 2048 tokens. We then increase the sequence length to 5120 tokens and continue training for 200B
tokens on a mid-training mix built mostly from the Dolmino
collection (Allen Institute for AI, 2025) with a small replay
of the pre-training data. We refer to Appendix C for the data
mixtures and all training settings.


**Evaluation.** We primarily evaluate FLUNG on generative
tasks and sample it according to Table 6. As shown in Table 1, FLUNG outperforms LLaDA on GSM8K and MATH
and matches Dream on MATH, although Dream is initialized from Qwen2.5 pre-trained on 18T tokens (Ye et al.,
2025). On code, FLUNG leads LLaDA on HumanEval but
trails it on MBPP. Additional evaluations on multiple-choice
tasks can be found in Appendix D.


**5.2. Supervised Fine-Tuning**


We fine-tune FLUNG starting from the mid-trained checkpoint on chat-formatted data covering code, math, general
instruction following and science on 4 _._ 7B tokens. From
here on, we use a bigger block size of _C_ = 128 tokens.
Similarly to pre-training, we follow the semi-AR paradigm
and only duplicate the completion while keeping a variable
first block. We refer to Appendix C for more details about
our data mix and hyperparameter choices.


**5.3. Distillation**


**Guidance distillation.** The SFT teacher needs 256 forward
passes per 128-token block since it uses self-conditioning
guidance during sampling. Therefore, we teach a student



6



![](../images/source-p6-9.png)

**Towards Training Your Language Flow Model from Scratch**



SFT teacher, 128 steps guidance-distilled, 128 steps flow map, 64 steps flow map, 32 steps flow map, 16 steps

GSM8K [4] MATH [0] HumanEval [0] MBPP [4]



GSM8K [4]



MATH [0]



HumanEval [0]



82.3



81.8



1



2



4



55.1


1





2



1



47.6


2



8



4





4



8





0.5



43.3


0.5



8



54.8


0.5



~tok/fwd 0.5 1 2 4 8



0.5



1



2



4



_Figure 6._ Distillation of the SFT model. Bars are means over three sampling seeds and tok/fwd denotes the number of generated tokens

per forward pass. Superscripts give the number of shots.



to reproduce its teacher’s self-conditioned prediction in a
single forward pass in order to halve the cost per step. By
default, the teacher uses 128 denoising steps per block with
guidance scale _ω_ = 1 _._ 5. As seen in Figure 6, the guidancedistilled model matches its teacher within seed noise on all
four math and code benchmarks.


**Flow-map** **distillation.** Subsequently, we follow flowmap distillation (Roos et al., 2026; Potaptchik et al., 2026)
and train a second student initialized from the guidancedistilled model to jump directly between distant nodes of
the teacher’s 128-step trajectory. Specifically, we cache
the teacher’s sampling trajectory and train the student with
a KL divergence to the teacher’s prediction. For grid
nodes _ti_ _>_ _tj_ of the cached trajectory ( _xtk_ ) _k_, the student
_fθ_ ( _·_ ; _ti_ _→_ _tj_ ) is additionally conditioned on the target time
and jumps from _xti_ to _tj_ . Therefore, we minimize



anchor on the chosen answer, resulting in the following loss:



_L_ DPO = _−_ log _σ_




- _β_ [ _δθ_ ( _yw_ ) _−_ _δθ_ ( _yl_ )]� + _λ Eθ_ ( _yw_ ) _,_ (13)



where _δθ_ ( _y_ ) = _E_ ref ( _y_ ) _−_ _Eθ_ ( _y_ ) is the energy margin over
the reference, _β_ scales the preference margin, and the second
term with weight _λ_ anchors the cross-entropy of the chosen
answer. We found the anchor loss necessary in order to
stabilize DPO and avoid the likelihood displacement failure
(Razin et al., 2025). As shown in Figure 7, offline RL raises
the mean of seven code and math benchmarks from 41.4
to 50.8 while improving the instruction following and chat
capabilities of our model. We refer to Appendix E for more
details about our loss derivation and overall setup.


**Stage** **2** **(GRPO).** Although DPO improves performance
substantially, it suffers from the known limitations of offline
RL. As the policy drifts away from the reference during
training, the collected pairs no longer reflect the answers the
policy generates. Reaching the best performance with DPO
alone would require expensive rounds of resampling the
pairs and rerunning DPO. Instead, we add a second, online
stage that samples new rollouts from the policy after each
gradient step. In our experiments, this online stage improves
performance substantially beyond the offline stage as shown
in Figure 7.


Specifically, at each step, we sample a group of rollouts
per prompt and score each with a reward from unit tests,
reference answers, constraint checkers, or an LLM judge.
Since a flow model has no tractable log-likelihood, we
use the negative energy of Equation 27 as its proxy, i.e.,
log _πθ_ ( _y_ ) _≈−Eθ_ ( _y_ ). This results in the following loss:




- [�]
_,_ (12)



�� _plθ,i→j_



_L_ FM = E _i<j_



��


_l_




- _p_ ¯ _[l]_



KL



_j−_ 1



where _p_ _[l]_




_[l]_ _θ,i→j_ [=] _[p][l]_



where _p_ _[l]_ _θ,i→j_ [=] _[p][l]_ _θ_ [(] _[·]_ _[|]_ _[x][t]_ _i_ [;] _[ t][i]_ _[→]_ _[t][j]_ [)][ is the student’s jump]

and _p_ ¯ _j_ _[l]_ _−_ 1 [=] _[p][l]_ _θ_ ¯ [(] _[·]_ _[|]_ _[x]_ _tj−_ 1 _[, t]_ _j−_ 1 [)][ the teacher’s prediction at]

its last step into _tj_ . As seen in Figure 6, the distilled model
keeps most of the full model’s quality at 64 steps and trades
more quality for speed with fewer steps.



_j_ _[l]_ _−_ 1 [=] _[p][l]_



**5.4. Reinforcement Learning**


We split the RL post-training of our distilled model into
two stages. The first trains with DPO on preference pairs
and secures the easy gains. The second applies GRPO-style
online policy optimization across a mix of environments
and further improves performance on the difficult cases.


**Stage 1 (DPO).** For each prompt, we mine a chosen answer
_yw_ and a rejected answer _yl_ from the model’s own samples,
scored by unit tests, a reference answer or an LLM judge.
Then, we train offline similarly to Diffusion-DPO (Wallace et al., 2024), which replaces the log-likelihood ratio
between policy and reference with a difference of their training losses. Contrary to Diffusion-DPO, our model is trained
with the cross-entropy of Equation 6 rather than a denoising
regression. Specifically, we replace the squared error of
Diffusion-DPO by the energy of Equation 27, and add an



where _Ai_ is the advantage of the _i_ -th rollout, _N_ is the number of rollouts, and the second term with weight _η_ and
_k_ ( _d_ ) = _e_ _[d]_ _−_ _d −_ 1 penalizes the energy drift from the reference. In fact, this can be thought of as the one-step estimate
of d1 (Zhao et al., 2025) adapted to a flow model. In our
preliminary experiments, this was more stable and easier
to tune than Flow-GRPO (Liu et al., 2025), which uses the
per-step likelihood of an equivalent SDE sampler. We refer
the reader to Appendix E.3 for the derivation of our loss,
environment details, and filtering pipeline.



_L_ GRPO = [1]

_N_






_i_




- [�]
_,_ (14)




_Ai Eθ_ ( _yi_ ) + _η k_




 - - [�]

_−_ _δθ_ ( _yi_ ) _,_ (14)



7

**Towards Training Your Language Flow Model from Scratch**


Distilled (before RL) After offline RL (DPO) After online RL (final)



Fictitious entity
fabricated (%) ↓

100 100



SimpleQA
wrong (%) ↓

97.0 97.4



Code / math
mean (%) ↑



IFEval
(%) ↑



MT-Bench
(1-10) ↑

5.7



Chat judge
(1-10) ↑

6.5



False premise
corrected (%) ↑

99.2



_Figure 7._ **Effect of the RL stages** on the performance of FLUNG 8B. The code/math mean averages seven benchmarks over four sampling

seeds. All scores come from our internal few-shot evaluation at 32 steps per block and can differ from Table 2.


_Table 2._ **Post-trained** models on zero-shot open-ended generative benchmarks. Early stopping (ES) stops denoising a block once its

readout argmax has not changed for _n_ = 4 consecutive steps. FLUNG scores are means over three sampling seeds. _[†]_ MATH-500.

denotes our own evaluation; MT-Bench uses GPT-4.1.


OLMo 3 7B (Team Olmo et al., 2025) 6.1T SFT+RL 1 92.6 87.3 83.5 80.5 68.6 60.2 85.6 8.14


LLaDA 8B (Nie et al., 2025) 2.3T SFT 1 79.1 31.9 40.9 36.0 41.0 50.5 62.2 5.81
LLaDA 1.5 8B (Zhu et al., 2026) 2.3T SFT+RL 1 79.9 42.6 41.5 37.8 40.8 49.5 66.2 6.01
iLLaDA 8B-thinking (Nie et al., 2026) 12T SFT 1 89.0 56.7 65.9 54.3 58.0 41.0 55.3 **6.69**
Dream 7B (Ye et al., 2025) 18.6T SFT 1 81.0 39.2 58.5 53.0 57.2 60.3 62.5 5.84
d1-LLaDA 8B (Zhao et al., 2025) 2.3T SFT+RL 2 82.1 40.2 _[†]_ 37.8   - 44.7   -   -   STP 8B (Liu et al., 2026b) 2.3T SFT+RL 2 81.0 36.2 _[†]_   -   -   -   -   -   
ReFusion 7B (Li et al., 2026) 18T SFT   - 80.2 46.4 68.9   - **61.6**   -   -   

Sigma 8B (8 / 4 steps) (Yang et al., 2026a) _≫_ 2 _._ 3T SFT 2/3.6 **89.2** /68.1 **68.8** /32.3 **75.0** /63.4 **72.4** /61.0 58.9/49.9 **63.3** /56.3 45.2/33.1 4.69/2.30
FLUNG 8B (64 steps) / +ES 1T SFT+RL 2 /4.8 88.9 /87.9 51.0 / **50.5** 71.7 / **70.7** 67.1 / **65.7** 57.7 / **56.5** 62.7 /60.8 **76.3** / **76.0** 5.78 /5.68

FLUNG 8B (32 steps) / +ES 1T SFT+RL 4 /6.5 89.1 / **88.5** 50.3 /49.7 70.5 /70.3 65.9 / **65.7** 56.8 /56.1 62.5 / **61.9** 76.1 /75.6 5.64 / **5.71**



**5.5. Results**


As seen in Figure 7, online RL further improves on every
metric. It raises the code and math mean from 50.8 to 56.8
and IFEval from 68.6 to 77.1 while improving both chat
scores. The largest gain is in factuality, where the model
learns calibrated abstention rather than guessing. This cuts
wrong SimpleQA answers from 97% to 34% and fabrications about fictitious entities from 100% to 10%, while
correcting nearly all false premises. On PopQA, the same
abstention training cuts wrong answers from 85.1% to 18.1%
while preserving most correct answers.


As seen in Table 2, among open-source discrete diffusion
models, FLUNG 8B matches or exceeds prior baselines
across math, code, and instruction following. In particular, compared to iLLaDA 8B (Nie et al., 2026), our model
trails on MATH but matches or leads on GSM8K and coding
benchmarks. On the open-ended chat benchmark MT-Bench
under the same judge, FLUNG 8B performs on par with
LLaDA and Dream and lags behind LLaDA 1.5 and iLLaDA 8B. Notably, most baselines generate one token per
forward pass, whereas FLUNG 8B generates about two at
64 steps per block and about four at 32 steps while preserving most of the quality. Stopping a block early once its
readout has stabilized raises this to 4 _._ 8 and 6 _._ 5 tokens per
forward pass. Compared to the concurrent Sigma 8B (Yang



et al., 2026a), our model tolerates more aggressive parallel
decoding. Sigma’s performance degrades sharply from two
to 3 _._ 6 tokens per forward pass. At two tokens per forward
pass, Sigma outperforms FLUNG 8B on math and code,
largely because it is warm-started from a strong autoregressive model and keeps an auxiliary autoregressive loss. In
contrast, FLUNG 8B is pre-trained without autoregressive
initialization or an auxiliary autoregressive loss. Finally,
compared to autoregressive baselines trained on much larger
budgets such as OLMo 3 7B (Team Olmo et al., 2025), our
model still trails behind on most benchmarks by a clear gap.


**6. Conclusion**


In this work, we propose a reproducible training recipe
for language flow models, guided by an analysis of the
decodability boundary, proper architectural design, and adequate noise schedules targeting the discrete nature of language. Furthermore, we share successful distillation and
post-training recipes to unlock the full potential of language
flow models. With this recipe, we train FLUNG, an 8Bparameter language flow model, from scratch on 1T opensource tokens. It matches open-source discrete diffusion
baselines while remaining robust under parallel decoding.
We hope this work will lead to more adoption of flow models
and inspire further research in this direction.



8

**7. Limitations**



**Towards Training Your Language Flow Model from Scratch**


Batzolis, G., Girolami, M., and Ambrogioni, L. CoBit: Lan


First, semi-autoregressive training packs every document
twice, as a clean copy that serves as context and a noisy
copy that is supervised. This doubles the number of tokens
processed per supervised token and thus roughly doubles
the training compute relative to autoregressive training on
the same data.


Second, the variable first block aligns the block grid of
training with that at inference, but sampling still denoises
blocks of a fixed size. Letting the model choose the block
size from the context could make generation more flexible
and efficient. We leave this to future work.


Third, our 8B model is trained from scratch on only 1T tokens, which is substantially less than modern autoregressive
models and AR-initialized diffusion models. Scaling the pretraining budget further to determine how closely language
flow models can match frontier open-source autoregressive
models at comparable compute remains an important direction for future work.


Finally, our embedding-scale ablation in Section 4.3 does
not isolate an intrinsic effect of the radius _c_ from all time
and SNR parameterization choices. While we shift the logitnormal body to match its log-SNR across scales and sample
on each run’s training-time quantiles, the two uniform tails
( _t_ lo _, t_ hi) remain fixed in _t_ . That said, the tailless learned
schedule at _c_ = _[√]_ _de_ also trails our small-radius variants.
Determining whether an independent ( _c, µ_ ) schedule search
recovers the same quality at _c_ = _[√]_ _de_ is left for future work.


**References**


Ahmad, W. U., Ficek, A., Samadi, M., Huang, J., Noroozi,

V., Majumdar, S., and Ginsburg, B. OpenCodeInstruct:
A large-scale instruction tuning dataset for code LLMs.
_arXiv preprint arXiv:2504.04030_, 2025a.


Ahmad, W. U., Narenthiran, S., Majumdar, S., Ficek, A.,

Jain, S., Huang, J., Noroozi, V., and Ginsburg, B. OpenCodeReasoning: Advancing data distillation for competitive coding. In _COLM_, 2025b.


Allen Institute for AI. Dolma 3 Dolmino mix (100b).
[https://huggingface.co/datasets/](https://huggingface.co/datasets/allenai/dolma3_dolmino_mix-100B-1125)
[allenai/dolma3_dolmino_mix-100B-1125,](https://huggingface.co/datasets/allenai/dolma3_dolmino_mix-100B-1125)
2025.


Arriola, M., Gokaslan, A., Chiu, J. T., Yang, Z., Qi, Z., Han,

J., Sahoo, S. S., and Kuleshov, V. Block diffusion: Interpolating between autoregressive and diffusion language
models. In _ICLR_, 2025.


Austin, J., Johnson, D. D., Ho, J., Tarlow, D., and van den

Berg, R. Structured denoising diffusion models in discrete
state-spaces. In _NeurIPS_, 2021.



guage modeling with bitstream diffusion. _arXiv preprint_
_arXiv:2605.07013_, 2026.


Ben Allal, L., Lozhkov, A., Bakouch, E., Mart´ın Blazquez,´

G., Penedo, G., Tunstall, L., Marafioti, A., Piqueres Lajar´ ´ın, A., Kydl´ıcek, H., Srivastav, V., Lochner,ˇ
J., Fahlgren, C., Nguyen, X.-S., Burtenshaw, B., Fourrier,
C., Zhao, H., Larcher, H., Morlon, M., Zakka, C., Raffel,
C., Von Werra, L., and Wolf, T. SmolLM2: When smol
goes big  - data-centric training of a fully open small
language model. In _COLM_, 2025.


Blattmann, A., Dockhorn, T., Kulal, S., et al. Stable video

diffusion: Scaling latent video diffusion models to large
datasets. _arXiv preprint arXiv:2311.15127_, 2023a.


Blattmann, A., Rombach, R., Ling, H., Dockhorn, T., Kim,

S. W., Fidler, S., and Kreis, K. Align your latents: Highresolution video synthesis with latent diffusion models.
In _CVPR_, 2023b.


Chefer, H., Esser, P., Lorenz, D., Podell, D., Raja, V., Tong,

V., Torralba, A., and Rombach, R. Self-Supervised Flow
Matching for Scalable Multi-Modal Synthesis. In _ICML_,
2026.


Chemseddine, J., Kornhardt, G., and Steidl, G. Spherical

flows for sampling categorical data. In _NeurIPS_, 2026.


Chen, T., Zhang, R., and Hinton, G. Analog bits: Gen
erating discrete data using diffusion models with selfconditioning. In _ICLR_, 2023.


Chen, Y., Liang, C., Sui, H., Guo, R., Cheng, C., You, J., and

Liu, G. LangFlow: Continuous diffusion rivals discrete
in language modeling. In _NeurIPS_, 2026.


Davis, O., Filippova, A., Ablin, P., Turrisi, V., Shidani, A.,

Cuturi, M., and Bethune,´ L. Scaling categorical flow
maps. _arXiv preprint arXiv:2605.07820_, 2026.


Deschenaux, J. and Gulcehre, C. Language modeling with

hyperspherical flows. _TMLR_, 2026.


Deschenaux, J., Galashov, A., Campbell, A., Wenliang,

L. K., Thornton, J., Doucet, A., and De Bortoli, V. Simplex diffusion models. _arXiv preprint arXiv:2609.35553_,
2026.


Devlin, J., Chang, M.-W., Lee, K., and Toutanova, K. Bert:

Pre-training of deep bidirectional transformers for language understanding. In _NAACL_, 2019.


Dieleman, S., Sartran, L., Roshannai, A., Savinov, N.,

Ganin, Y., Richemond, P. H., Doucet, A., Strudel, R.,
Dyer, C., Durkan, C., et al. Continuous diffusion for
categorical data. _arXiv preprint arXiv:2211.15089_, 2022.



9

**Towards Training Your Language Flow Model from Scratch**



Eijkelboom, F., Bartosh, G., Naesseth, C. A., Welling, M.,

and van de Meent, J.-W. Variational flow matching for
graph generation. In _NeurIPS_, 2024.


Esser, P., Kulal, S., Blattmann, A., Entezari, R., Muller, J.,¨

Saini, H., Levi, Y., Lorenz, D., Sauer, A., Boesel, F., et al.
Scaling rectified flow transformers for high-resolution
image synthesis. In _ICML_, 2024.


Evans, Z., Carr, C., Taylor, J., Hawley, S. H., and Pons, J.

Fast timing-conditioned latent audio diffusion. In _ICML_,
2024.


Grattafiori, A., Dubey, A., Jauhri, A., et al. The llama 3

herd of models. _arXiv preprint arXiv:2407.21783_, 2024.


Gulrajani, I. and Hashimoto, T. B. Likelihood-based diffu
sion language models. In _NeurIPS_, 2023.


Ho, J., Jain, A., and Abbeel, P. Denoising diffusion proba
bilistic models. In _NeurIPS_, 2020.


Hu, K., Qiu, L., Lu, Y., Zhao, H., Li, T., Kim, Y., Andreas, J.,

and He, K. ELF: Embedded language flows. In _NeurIPS_,
2026.


Hugging Face. FinePDFs-Edu. [https:](https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu)
[//huggingface.co/datasets/](https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu)

[HuggingFaceFW/finepdfs-edu, 2025.](https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu)


Kong, W., Tian, Q., Zhang, Z., Min, R., Dai, Z., Zhou, J.,

Xiong, J., Li, X., Wu, B., Zhang, J., et al. HunyuanVideo:
A systematic framework for large video generative models. _arXiv preprint arXiv:2412.03603_, 2024.


Kong, Z., Ping, W., Huang, J., Zhao, K., and Catanzaro, B.

DiffWave: A versatile diffusion model for audio synthesis.
In _ICLR_, 2021.


Labs, B. F. FLUX.2: Frontier Visual Intelligence. [https:](https://bfl.ai/blog/flux-2)

[//bfl.ai/blog/flux-2, 2025.](https://bfl.ai/blog/flux-2)


Lambert, N., Morrison, J., Pyatkin, V., et al. Tulu 3: Pushing¨

frontiers in open language model post-training. In _COLM_,
2025.


Lee, C., Yoo, J., Agarwal, M., Shah, S., Huang, J., Raghu
nathan, A., Hong, S., Boffi, N. M., and Kim, J. Flow
map language models: One-step language modeling via
continuous denoising. In _NeurIPS_, 2026.


Li, J.-N., Guan, J., Wu, W., and Li, C. Refusion: A diffu
sion large language model with parallel autoregressive
decoding. In _ICLR_, 2026.


Li, X. L., Thickstun, J., Gulrajani, I., Liang, P., and

Hashimoto, T. B. Diffusion-LM improves controllable
text generation. In _NeurIPS_, 2022.



Lipman, Y., Chen, R. T. Q., Ben-Hamu, H., Nickel, M., and

Le, M. Flow matching for generative modeling. In _ICLR_,
2023.


Liu, C. Y., Zeng, L., Xiao, Y., et al. Skywork-Reward-V2:

Scaling preference data curation via human-AI synergy.
In _ICLR_, 2026a.


Liu, H., Chen, Z., Yuan, Y., Mei, X., Liu, X., Mandic, D.,

Wang, W., and Plumbley, M. D. AudioLDM: Text-toaudio generation with latent diffusion models. In _ICML_,
2023a.


Liu, J., Liu, G., Liang, J., Li, Y., Liu, J., Wang, X., Wan, P.,

Zhang, D., and Ouyang, W. Flow-GRPO: Training flow
matching models via online RL. In _NeurIPS_, 2025.


Liu, J., Wang, X., Zhong, Y., Lian, D., and Yang, Y. Efficient

and stable reinforcement learning for diffusion language
models. _arXiv preprint arXiv:2602.08905_, 2026b.


Liu, X., Gong, C., and Liu, Q. Flow straight and fast:
Learning to generate and transfer data with rectified flow.
In _ICLR_, 2023b.


Lou, A., Meng, C., and Ermon, S. Discrete diffusion mod
eling by estimating the ratios of the data distribution. In
_ICML_, 2024.


Nie, S., Zhu, F., You, Z., Zhang, X., Ou, J., Hu, J., Zhou, J.,

Lin, Y., Wen, J.-R., and Li, C. Large language diffusion
models. In _NeurIPS_, 2025.


Nie, S., Min, Q., Xu, S., Huang, Z., Song, Y., Shan,

Y., Lin, Y., Zhao, W. X., Li, C., and Wen, J.-R. Im
proved large language diffusion models. _arXiv preprint_
_arXiv:2606.25331_, 2026.


NVIDIA. NVIDIA Nemotron Nano 2: An accurate and

efficient hybrid Mamba-Transformer reasoning model.
_arXiv preprint arXiv:2508.14444_, 2025a.


NVIDIA. Nemotron post-training datasets. [https://](https://huggingface.co/nvidia)

[huggingface.co/nvidia, 2025b.](https://huggingface.co/nvidia)


NVIDIA. Nemotron pre-training dataset v2.1.
[https://huggingface.co/datasets/](https://huggingface.co/datasets/nvidia/Nemotron-CC-v2.1)
[nvidia/Nemotron-CC-v2.1, 2025c.](https://huggingface.co/datasets/nvidia/Nemotron-CC-v2.1)


Peebles, W. and Xie, S. Scalable diffusion models with

transformers. In _ICCV_, 2023.


Penedo, G., Kydl´ıcek,ˇ H., Ben Allal, L., Lozhkov, A.,

Mitchell, M., Raffel, C., Von Werra, L., and Wolf, T.
The FineWeb datasets: Decanting the web for the finest
text data at scale. In _NeurIPS Datasets and Benchmarks_
_Track_, 2024.



10

**Towards Training Your Language Flow Model from Scratch**



Pillutla, K., Swayamdipta, S., Zellers, R., Thickstun, J.,

Welleck, S., Choi, Y., and Harchaoui, Z. MAUVE: Measuring the gap between neural text and human text using
divergence frontiers. In _NeurIPS_, 2021.


Potaptchik, P., Yim, J., Saravanan, A., Holderrieth, P.,

Vanden-Eijnden, E., and Albergo, M. S. Discrete flow
maps. _arXiv preprint arXiv:2604.09784_, 2026.


Qwen Team. Qwen3.5. [https://huggingface.co/](https://huggingface.co/Qwen/Qwen3.5-122B-A10B-FP8)

[Qwen/Qwen3.5-122B-A10B-FP8, 2026.](https://huggingface.co/Qwen/Qwen3.5-122B-A10B-FP8)


Radford, A., Wu, J., Child, R., Luan, D., Amodei, D., and

Sutskever, I. Language models are unsupervised multitask
learners. _OpenAI blog_, 2019.


Rafailov, R., Sharma, A., Mitchell, E., Manning, C. D.,

Ermon, S., and Finn, C. Direct preference optimization:
Your language model is secretly a reward model. In
_NeurIPS_, 2023.


Raffel, C., Shazeer, N., Roberts, A., Lee, K., Narang, S.,

Matena, M., Zhou, Y., Li, W., and Liu, P. J. Exploring
the limits of transfer learning with a unified text-to-text
transformer. _JMLR_, 21, 2020.


Razin, N., Malladi, S., Bhaskar, A., Chen, D., Arora, S.,

and Hanin, B. Unintentional unalignment: Likelihood
displacement in direct preference optimization. In _ICLR_,
2025.


Rombach, R., Blattmann, A., Lorenz, D., Esser, P., and

Ommer, B. High-resolution image synthesis with latent
diffusion models. In _CVPR_, 2022.


Roos, D., Davis, O., Eijkelboom, F., Bronstein, M., Welling,

M., Ceylan, I. I., Ambrogioni, L., and van de Meent, J.-W.
Categorical flow maps. In _ICML_, 2026.


Sahoo, S. S., Arriola, M., Schiff, Y., Gokaslan, A., Marro
quin, E., Chiu, J. T., Rush, A., and Kuleshov, V. Simple and effective masked diffusion language models. In
_NeurIPS_, 2024.


Sahoo, S. S., Deschenaux, J., Gokaslan, A., Wang, G., Chiu,

J., and Kuleshov, V. The diffusion duality. In _ICML_,
2025.


Schiff, Y., Sahoo, S. S., Phung, H., Wang, G., Boshar, S.,

Dalla-torre, H., de Almeida, B. P., Rush, A., Pierrot,
T., and Kuleshov, V. Simple guidance mechanisms for
discrete diffusion models. In _ICLR_, 2025.


Schulman, J. Approximating KL divergence. [http://](http://joschu.net/blog/kl-approx.html)

[joschu.net/blog/kl-approx.html, 2020.](http://joschu.net/blog/kl-approx.html)


Shabalin, A., Meshchaninov, V., and Vetrov, D. Smoothie:

Smoothing diffusion on token embeddings for text generation. In _ICML_, 2026.



Shao, Z., Wang, P., Zhu, Q., et al. DeepSeekMath: Pushing

the limits of mathematical reasoning in open language
models. _arXiv preprint arXiv:2402.03300_, 2024.


Tae, J., Ivison, H., Kumar, S., and Cohan, A. TESS 2: A

large-scale generalist diffusion language model. In _Pro-_
_ceedings of the 63rd Annual Meeting of the Association_
_for Computational Linguistics (Volume 1:_ _Long Papers)_,
pp. 21171–21188, 2025.


Tang, X., Dolga, R., Yoon, S., and Bogunovic, I. wd1:

Weighted policy optimization for reasoning in diffusion
language models. In _ICLR_, 2026.


Team Olmo, Ettinger, A., Bertsch, A., Kuehl, B., Graham,

D., et al. Olmo 3. _arXiv_ _preprint_ _arXiv:2512.13961_,
2025.


Toshniwal, S., Du, W., Moshkov, I., Kisacanin, B.,

Ayrapetyan, A., and Gitman, I. OpenMathInstruct-2:
Accelerating AI for math with massive open-source instruction data. In _ICLR_, 2025.


Wallace, B., Dang, M., Rafailov, R., Zhou, L., Lou, A., Pu
rushwalkam, S., Ermon, S., Xiong, C., Joty, S., and Naik,
N. Diffusion model alignment using direct preference
optimization. In _CVPR_, 2024.


Walsh, E. P., Soldaini, L., Groeneveld, D., et al. 2 OLMo 2

furious. In _COLM_, 2025.


Wang, C., Rashidinejad, P., Su, D., et al. SPG: Sandwiched

policy gradient for masked diffusion language models. In
_ICLR_, 2026.


Williams, R. J. Simple statistical gradient-following algo
rithms for connectionist reinforcement learning. _Machine_
_Learning_, 8:229–256, 1992.


Wu, C., Zhang, H., Xue, S., Liu, Z., Diao, S., Zhu, L.,

Luo, P., Han, S., and Xie, E. Fast-dLLM: Training-free
acceleration of diffusion LLM by enabling KV cache and
parallel decoding. In _ICLR_, 2026.


Yang, A., Li, A., Yang, B., et al. Qwen3 technical report.

_arXiv preprint arXiv:2505.09388_, 2025a.


Yang, Z., Teng, J., Zheng, W., Ding, M., Huang, S., Xu,

J., Yang, Y., Hong, W., Zhang, X., Feng, G., et al.
CogVideoX: Text-to-video diffusion models with an expert transformer. In _ICLR_, 2025b.


Yang, Z., Guo, W., Lemercier, J.-M., et al. Large language continuous diffusion models. _arXiv_ _preprint_
_arXiv:2610.02665_, 2026a.


Yang, Z., Guo, W., Zhang, S., Sahoo, S. S., Chen, Y., Vahdat,

A., Mardani, M., and Thickstun, J. Continuous diffusion
scales competitively with discrete diffusion for language.
In _NeurIPS_, 2026b.



11

**Towards Training Your Language Flow Model from Scratch**


Ye, J., Xie, Z., Zheng, L., Gao, J., Wu, Z., Jiang, X., Li,

Z., and Kong, L. Dream 7b: Diffusion large language
models. _arXiv preprint arXiv:2508.15487_, 2025.


Zhao, S., Gupta, D., Zheng, Q., and Grover, A. d1: Scaling

reasoning in diffusion large language models via reinforcement learning. In _NeurIPS_, 2025.


Zhu, F., Wang, R., Nie, S., Zhang, X., Wu, C., Zhou, J., Lin,

Y., Wen, J.-R., and Li, C. LLaDA 1.5: Variance-reduced

preference optimization for large language diffusion models. In _ACL_, 2026.


12

**Towards Training Your Language Flow Model from Scratch**



ours, c = 1.2



image diffusion, logit-normal(0, 1)



17.5


15.0


12.5


10.0


7.5


5.0


2.5









0.0

|t|(c = 1.2) 0.19 t (c = d) 0.85<br>10<br>5<br>1 c = 1.2 2|Col3|Col4|Col5|d|
|---|---|---|---|---|---|
|||||||


0.0 0.2 0.4 0.6 0.8 1.0
flow time t


_Figure 8._ **Training noise-level densities.** Comparison between the image-diffusion logit-normal(0 _,_ 1), our schedule of Equation 11 across

the ablation scales _c ∈{_ 1 _,_ 1 _._ 2 _,_ 1 _._ 4 _,_ 1 _._ 6 _,_ 1 _._ 8 _,_ 2 _,_ 5 _,_ 10 _,_ ~~_[√]_~~ _de}_, and the learned LangFlow-style schedule at _c_ = ~~_[√]_~~ _de_ .


**A. Noise Schedule**


Figure 8 compares the initial image-diffusion schedule with that of Equation 11 across our ablation scales and with the
learned LangFlow-style schedule (Chen et al., 2026).


**Hyperparameters.** We use _s_ = 0 _._ 40, _α_ hi = _α_ lo = 0 _._ 05, _t_ hi = 0 _._ 55 and _t_ lo = 0 _._ 2 throughout.


**Placing the body relative to** _t_ _[⋆]_ **.** We tie the mean _µ_ of the logit-normal body to the decodability boundary, so that the
training mass follows _t_ _[⋆]_ when the scale _c_ changes. By Equation 10,


_t_ _[⋆]_
logit( _t_ _[⋆]_ ) = ln [ln] _[c]_ (15)

1 _−_ _t_ _[⋆]_ [=] _r_ _[⋆]_ _[.]_

As a result, changing the scale from the standard _[√]_ _de_ to _c_ shifts the boundary by exactly ln( _c/_ _[√]_ _de_ ) in logit space,
independently of _r_ _[⋆]_ . Therefore, we shift the body by the same amount,



_c_
_µ_ ( _c_ ) = _µ_ ref + ln ~~_√_~~
_de_



_,_ (16)



where _µ_ ref is the mean at the reference scale _c_ = _[√]_ _de_ . Since _t_ _[⋆]_ barely depends on _de_ at a fixed _c_, we use the same _µ_ at all
model sizes.


**B. Decodability Boundary**


Consider a single position whose clean token is _v_ _[⋆]_ . Therefore, we can write _x_ 0 = _c uv⋆_ with _uv_ = _e_ ˜( _v_ ) _/∥e_ ˜( _v_ ) _∥_, and
_xt_ = (1 _−_ _t_ ) _c uv⋆_ + _t ε_ with _ε ∼N_ (0 _, Ide_ ).


**Assumptions.** (i) The unit rows _uv_ behave like independent random directions in R _[d][e]_, so that for _v_ = _v_ _[⋆]_ the overlap
_ρv_ = _⟨uv, uv_ _[⋆]_ _⟩_ is approximately _N_ (0 _,_ 1 _/de_ ). (ii) The vocabulary is large, _|V| ≫_ 1, and the competitor scores are treated as
independent. (iii) Decoding is by the nearest vertex, which, since all rows have norm _c_, is the token with the largest inner
product _sv_ = _⟨xt, uv⟩_ .


13

**Towards Training Your Language Flow Model from Scratch**


_Table 3._ **Training settings per stage.** Positions per sequence count both the clean and the noisy copy under semi-AR packing.


**Small-scale (Sec. 4)** **Pre-training** **Mid-training** **SFT**
Model 12 _×_ 768, _∼_ 360M 34 _×_ 3584, 56 heads, 8B excl. embedding and head
Block size _C_  - (full sequence) 32, variable frst block 32, variable frst block 128
Positions per sequence 2048 4096 10 _,_ 240 16 _,_ 384
Training budget 10 _._ 5B tokens 0 _._ 82T tokens 200B tokens 4 _._ 7B supervised tokens
Learning rate 3 _×_ 10 _[−]_ [4], warmup–stable–decay 3 _×_ 10 _[−]_ [4], warmup–stable–decay 1 _._ 5 _×_ 10 _[−]_ [4] _→_ 0, linear 2 _×_ 10 _[−]_ [5], warmup–stable–decay
EMA decay 0 _._ 999 0 _._ 9999 0 _._ 9999 0 _._ 999
Self-conditioning _p_ 0 _._ 5 0 _._ 5 0 _._ 5 0 _._ 5
Self-fow ablated on off off


**Scores.** The true token scores _sv⋆_ = (1 _−_ _t_ ) _c_ + _t gv⋆_ with _gv⋆_ = _⟨ε, uv⋆_ _⟩∼N_ (0 _,_ 1). A competitor scores


_sv_ = (1 _−_ _t_ ) _c ρv_ + _t gv,_ _gv_ = _⟨ε, uv⟩∼N_ (0 _,_ 1) _,_ (17)



which under (i) is approximately _N_



�0 _,_ _t_ [2] + (1 _−_ _t_ ) [2] _c_ [2] _/de_ �.



_√_



**Extreme** **value.** The maximum of _n_ independent _N_ (0 _, s_ [2] ) variables concentrates at _s_



**Extreme** **value.** The maximum of _n_ independent _N_ (0 _, s_ ) variables concentrates at _s_ 2 ln _n_ for large _n_ . With _n_ =

_|V| −_ 1 _≈|V|_, the strongest competitor scores



max _[≈]_
_v_ = _v_ _[⋆]_ _[s][v]_



�2 ln _|V|_ - _t_ [2] + (1 _−_ _t_ ) [2] _c_ [2] _/de._ (18)



**Boundary.** Nearest-vertex decoding succeeds when the signal of the true token exceeds the strongest competitor. The true

                 
token’s own noise _t gv⋆_ is of order _t_, whereas the competitor maximum grows as _t_ 2 ln _|V|_ . Therefore, we neglect it at




                 
token’s own noise _t gv⋆_ is of order _t_, whereas the competitor maximum grows as _t_ 2 ln _|V|_ . Therefore, we neglect it at

our vocabulary size. Setting (1 _−_ _t_ ) _c_ = �2 ln _|V|_ - _t_ [2] + (1 _−_ _t_ ) [2] _c_ [2] _/de_ and writing _r_ = (1 _−_ _t_ ) _c/t_ for the signal-to-noise



our vocabulary size. Setting (1 _−_ _t_ ) _c_ = �2 ln _|V|_ - _t_ [2] + (1 _−_ _t_ ) [2] _c_ [2] _/de_ and writing _r_ = (1 _−_ _t_ ) _c/t_ for the signal-to-noise

ratio gives




   
~~�~~ 2 ln _|V|_ 1 _−_ [2 ln] _[ |V|]_
_de_




- _−_ 1 _/_ 2
_._ (19)



_r_ [2] = 2 ln _|V|_


Solving (1 _−_ _t_ ) _c/t_ = _r_ _[⋆]_ for _t_ yields




1 + _[r]_ [2]

_de_




= _⇒_ _r_ _[⋆]_ =




1 _−_ [2 ln] _[ |V|]_
_de_




- _−_ 1 _/_ 2
_,_ (20)



1 1
_t_ _[⋆]_ = _B_ =
1 + _r_ _[⋆]_ _/c_ [=] 1 + _B_ _[,]_



�2 ln _|V|_

_c_



which is Equation 10. For _t < t_ _[⋆]_ the true token wins the readout from the evidence alone. However, for _t > t_ _[⋆]_ a random
competitor typically outscores it, and the language prior must supply the answer. Equivalently, the boundary is a critical
log-SNR _λ_ _[⋆]_ = 2 ln _r_ _[⋆]_, independent of _c_, which is the horizontal line in Figure 3a.


We validate the boundary empirically in Figure 3b, without the denoiser. Specifically, we sample 8 _,_ 192 tokens from held-out
FineWeb-Edu text, noise each embedding _x_ 0 = _c uv_ _[⋆]_ independently to _xt_ at different levels of _t_, and decode it by the
nearest vertex. For encoding the tokens, we used both the learned embedding tables of the _c_ = 1 _._ 2 and _c_ = _[√]_ _de_ runs and,
as a control, random unit rows as at initialization. For both scales and both tables, recovery collapses within a narrow band
around the predicted _t_ _[⋆]_ .


**C. Training**


All stages use AdamW with _β_ = (0 _._ 9 _,_ 0 _._ 95), weight decay 0 _._ 1 and gradient clipping at 1 _._ 0. Table 3 lists the settings that
differ between stages.


**Data.** We exclusively rely on open-source data for all training stages of our models. Specifically, the small-scale models of
Section 4 train on FineWeb-Edu (Penedo et al., 2024). The 8B model uses a mixture of datasets as depicted in Table 4 and
Table 5. It is worth noting that we decontaminated the math and code training data against the test sets of GSM8K, MATH,
HumanEval, and MBPP with 13-gram overlap. Specifically, math rows are dropped when their problem contains at least
50% of the 13-grams of a test problem, whereas code rows are dropped when they share any 13-gram with a benchmark
prompt or solution.


14

**Towards Training Your Language Flow Model from Scratch**


_Table 4._ **Pre-training data mixture** of FLUNG 8B.


**Pre-training (** _≈_ 0 _._ 82 **T tokens)**
Web Nemotron-CC v2, high quality (NVIDIA, 2025a) 36%
Nemotron-CC v2, high-quality synthetic 10%
Nemotron-CC v2, diverse QA 8%
Nemotron-CC v2.1, high quality (NVIDIA, 2025c) 6%
FinePDFs-Edu, English (Hugging Face, 2025) 3%
Code Nemotron-Pretraining-Code v1, synthetic (NVIDIA, 2025a) 15%
Nemotron-Pretraining-Code v2, synthetic (NVIDIA, 2025c) 6%
Nemotron-CC-Code v1 (NVIDIA, 2025c) 3%
Stack-Edu (Ben Allal et al., 2025), from Dolmino 1%
Math Nemotron-CC-Math v1, 4+ (NVIDIA, 2025a) 9%
FineMath-4+ (Ben Allal et al., 2025) 2%
OpenMathInstruct-2 (Toshniwal et al., 2025) 1%


_Table 5._ **Mid-training and SFT data mixtures** of FLUNG 8B. Dolmino sources are from the Dolma 3 Dolmino mix (Allen Institute for
AI, 2025).



**Mid-training (** 200 **B tokens)**
Code Dolmino Stack-Edu, Python 2 _._ 5%
Dolmino Stack-Edu 5 _._ 5%
Dolmino CraneCode 9 _._ 0%
Nemotron-Pretraining-Code v1 (replay) (NVIDIA, 2025a) 11 _._ 4%
Math Dolmino Math 11 _._ 5%
Dolmino CraneMath 5 _._ 0%
Dolmino MegaMatt 2 _._ 2%
Dolmino TinyMATH, MIND / PoT 1 _._ 8%
Nemotron-CC-Math v1, 4+ (replay) (NVIDIA, 2025a) 3 _._ 0%
FineMath-4+ (Ben Allal et al., 2025) 3 _._ 0%
OpenMathInstruct-2 (Toshniwal et al., 2025) 5 _._ 0%
Nemotron-Math v2 (NVIDIA, 2025b) 2 _._ 5%
Web Dolmino CC, high quality 3 _._ 0%
Dolmino STEM-heavy crawl 3 _._ 0%
Nemotron-CC v2 / v2.1, high q. (replay) (NVIDIA, 2025a;c) 12 _._ 6%
QA Nemotron-CC v2.1, diverse QA (NVIDIA, 2025c) 9 _._ 0%
Dolmino Nemotron synthetic QA 2 _._ 5%
Dolmino Wiki-to-RCQA 1 _._ 5%
Instr. Dolmino FLAN 4 _._ 5%
Dolmino T¨ulu 3 SFT 1 _._ 5%


**D. Sampling and Evaluation**



**SFT**
Code OpenCodeInstruct (Ahmad et al., 2025a) 35%
OpenCodeReasoning (Ahmad et al., 2025b) 2%
Math Nemotron-Math v2 (NVIDIA, 2025b) 21%
OpenMathInstruct-2 (Toshniwal et al., 2025) 11%
Chat Nemotron Instruction-Following-Chat v1 (NVIDIA, 2025b) 24%
T¨ulu 3 SFT mixture (Lambert et al., 2025) 4%
SmolTalk creative writing (Ben Allal et al., 2025) 1 _._ 5%
Nemotron safety (NVIDIA, 2025b) 0 _._ 2%
Science Nemotron-Science v1 (NVIDIA, 2025b) 1%



**Sampler.** Unless stated otherwise, the generative evaluations use 128 steps per block on a linear time grid and the SDE
sampler from below with _γ_ = 5, temperature 0 _._ 3, top- _p_ 0 _._ 9 and self-conditioning guidance _ω_ = 1 _._ 5. However, distilled
models are sampled with _ω_ = 1. For the small-scale ablations of Section 4, we instead use a 64-step Euler ODE whose
timesteps are sampled from the training noise distribution so that the inference steps shift with the schedule across scales _c_,
and follow the fitted Gumbel quantiles for the learned schedule.


We also introduce the idea of early stopping (ES) to further reduce the number of denoising steps. In a nutshell, a block
stops denoising once the argmax of its readout over all _C_ positions does not change for _n_ = 4 consecutive steps. The block
then commits that argmax and the next block starts. We summarize the sampling configuration of every model in Table 6.


_Table 6._ **Summary of the sampling configuration** for every model in the paper. ES stands for early stopping.


**FLUNG** **Sampler** **Time grid** **Steps / block** **Block** _C_ **SC-CFG** _ω_ _T_ **/ top-** _p_ **Block ends**
Small-scale (Section 4) ODE training quantiles 64 full sequence 1 1 _._ 0 / 0 _._ 9 full grid
1B (Section 4.5) SDE linear 128, 64, 32, 16 128 1 0 _._ 3 / 0 _._ 9 full grid
8B base (Section 5) SDE linear 128 32 1 _._ 5 0 _._ 3 / 0 _._ 9 full grid
8B SFT teacher (Section 5.2) SDE linear 128 128 1 _._ 5 0 _._ 3 / 0 _._ 9 full grid
8B distilled (Section 5.3) SDE linear 64 or 32 128 1 (distilled) 0 _._ 3 / 0 _._ 9 full grid or ES


15

**Towards Training Your Language Flow Model from Scratch**



_Table_ _7._ **Matched** **1B** **models** on multiple-choice

benchmarks.


Tokens 120B



_Table_ _8._ **Pre-trained** (base) models at the _∼_ 8B scale on multiple-choice

benchmarks.



![](../images/source-p16-1.png)

![](../images/source-p16-2.png)

**SDE sampler.** Each step from grid level _t_ to _t_ _[′]_ _< t_ first moves the state back to a noisier level _ts_ following



_a_ = clip�1 _−_ _γ_ ( _t −_ _t_ _[′]_ ) _,_ 0 _,_ 1� _,_ _ts_ = 1 _−_ _a_ (1 _−_ _t_ ) _,_ _xts_ = _a xt_ +




~~�~~ _t_ [2] _s −_ _a_ [2] _t_ [2] _z,_ _z_ _∼N_ (0 _, I_ ) _,_ (21)



which preserves the marginal of the linear path: _xts_ _| x_ 0 _∼N_ �(1 _−_ _ts_ ) _x_ 0 _,_ _t_ [2] _s_ _[I]_ - whenever _xt_ _| x_ 0 _∼N_ �(1 _−_ _t_ ) _x_ 0 _,_ _t_ [2] _I_ �.

The denoiser then predicts _x_ ˆ0 from ( _xts_ _, ts_ ), and the state arrives at _t_ _[′]_ with fresh noise,



�(1 _−_ _t_ ) _x_ 0 _,_ _t_ [2] _I_



which preserves the marginal of the linear path: _xts_ _| x_ 0 _∼N_



�(1 _−_ _ts_ ) _x_ 0 _,_ _t_ [2] _s_



_s_ _[I]_




- whenever _xt_ _| x_ 0 _∼N_



_xt′_ = (1 _−_ _t_ _[′]_ ) ˆ _x_ 0 + _t_ _[′]_ _ε_ _[′]_ _,_ _ε_ _[′]_ _∼N_ (0 _, I_ ) _,_ (22)


except at the last step, which decodes _x_ ˆ0.


**Multiple-choice benchmarks.** Since a continuous flow model has no tractable token log-likelihood, we leverage our
semi-autoregressive training setup to score multiple-choice options with a chain-rule estimate. For a context _w<P_ and an
option _wP_ : _P_ + _N_, the conditional of each option token _wj_ is read from a forward pass that sees the clean copy of _w<j_ on
the training block grid and a _C_ -token block starting at position _j_ held at pure noise ( _t_ = 1). Then, log _p_ ( _wj_ _| w<j_ ) is the
log-softmax of the readout at the first position of that block, and the option score is [�] _j_ _[P]_ = [ +] _P_ _[N]_ _[−]_ [1] log _p_ ( _wj_ _| w<j_ ).


As can be seen in Table 7, at 1B scale the autoregressive model leads on every task except TruthfulQA, and our model trails
masked diffusion on all of them. We attribute most of this gap to the likelihood estimate rather than to the model. Since each
conditional is read at the first position of a block held at _t_ = 1, the model is asked to predict the next token from the clean
context alone. Whereas an autoregressive model is trained on exactly this query at every position, our model sees it only at
the first position of the block when the latter is close to pure noise. This, however, rarely happens with our noise schedule
of Equation 11, which puts about 1% of the blocks above _t_ = 0 _._ 9. Masked diffusion is less affected, for two reasons. Its
uniform masking rate puts 10% of the blocks above _t_ = 0 _._ 9, and a masked position is the same mask token at every rate.


On the other hand, as shown in Table 8, our 8B model is more competitive with discrete diffusion models despite being
trained on a significantly smaller amount of data.


**E. Post-Training**


**E.1. Deriving the Offline RL Loss**


We obtain Equation 13 from DPO by replacing the intractable log-likelihood of an answer with the log-probability of a
single readout of the model (Equation 25). Throughout, the prompt and preceding clean answer blocks are held fixed and
omitted from the notation, and reference quantities replace _θ_ with ref.


**The DPO loss.** Given preference pairs ( _yw, yl_ ) _∼D_ and _ℓβ_ ( _z_ ) = _−_ log _σ_ ( _βz_ ), DPO (Rafailov et al., 2023) minimizes



(23)
_π_ ref ( _yl_ ) _[.]_




- _ℓβ_ ( _mθ_ )




_[π][θ]_ [(] _[y][w]_ [)] _[π][θ]_ [(] _[y][l]_ [)]

_π_ ref ( _yw_ ) _[−]_ [log] _π_ ref ( _yl_



_L_ DPO( _θ_ ) = E( _yw,yl_ ) _∼D_




- _,_ _mθ_ = log _[π][θ]_ [(] _[y][w]_ [)]



16

**Towards Training Your Language Flow Model from Scratch**


_Table 9._ **DPO data.** Decontaminated preference pairs of the DPO training stage.


**Environment** **Signal** **DPO pairs**


_Code and math_ 453k
Function completion unit tests in a sandbox 44 _._ 5k
Function synthesis unit tests in a sandbox 239k
Grade-school math reference answer 48 _._ 6k
Competition math reference answer 121k


_Chat_ 748k
General chat LLM judge 495k
Safety LLM judge 27 _._ 0k
Factual QA gold answer, abstention-aware 189k
Fictitious entity / false premise refusal / correction 27 _._ 6k / 9 _._ 3k



**One-step log-likelihood proxy.** Following d1 (Zhao et al., 2025) and Diffusion-DPO (Wallace et al., 2024), we replace the
intractable log-likelihood of an answer by a single-pass training loss at a sampled noise level. For a _C_ -token block _y_ _∈V_ _[C]_

with frozen embeddings _e_ ( _y_ ) _∈_ R _[C][×][d][e]_ and categorical readout _pθ,t_ ( _z_ _| x_ ) = [�] _l_ _[C]_ =1 _[p]_ _θ,t_ _[l]_ [(] _[z][l]_ _[|][ x]_ [)][ at noise level] _[ t][ ∈]_ [(0] _[,]_ [ 1]][, the]

per-block cross-entropy energy at a forward-noised state (Equation 6) is



with frozen embeddings _e_ ( _y_ ) _∈_ R _[C][×][d][e]_ and categorical readout _pθ,t_ ( _z_ _| x_ ) = [�] _l_ _[C]_



_l_ =1 _[p][l]_



_E_ ˆ _θ_ ( _y_ ; _t, ε_ ) = _−_ log _pθ,t_




- _y_ _|_ (1 _−_ _t_ ) _e_ ( _y_ ) + _t ε_




- _,_ _ε ∼N_ (0 _, I_ ) _._ (24)



We draw one ( _t, ε_ ) per prompt and reuse it for every energy that enters the same loss term, i.e., for the policy and the
reference model, and for both answers of a DPO pair or all rollouts of a GRPO group, so that the noise of the single draw
cancels in their differences. At this draw, we approximate a block’s log-likelihood by



log _πθ_ ( _y_ ) _≈−E_ [ˆ] _θ_ ( _y_ ; _t, ε_ ) =



_C_



_l_ =1



log _p_ _[l]_ _θ,t_




- _y_ _[l]_ _|_ (1 _−_ _t_ ) _e_ ( _y_ ) + _t ε_ - _,_ (25)



and sum over blocks, conditioning each on its clean preceding blocks and the prompt. In fact, we draw _t_ _≥_ _t_ min to stay
above the decodability boundary below which the noisy state alone determines each token and the energy carries no signal.
Substituting Equation 25 into Equation 23 yields the one-draw margin



_M_ ˆ ( _t, ε_ ) =




- _E_ ˆref _−_ _E_ ˆ _θ_ �( _yw_ ; _t, ε_ ) _−_




- _E_ ˆref _−_ _E_ ˆ _θ_ �( _yl_ ; _t, ε_ ) _,_ (26)




- _M_ ˆ ( _t, ε_ )��, giving the preference term of Equation 13.



and objective E( _yw,yl_ ) _∼D_ E _t,ε_




- _ℓβ_



**E.2. Preference Optimization**


**Preference pairs.** For each prompt, we sample multiple completions from a distilled model using 32 steps per block
and construct at most one pair ( _yw, yl_ ) out of these completions. Specifically, code completions run against unit tests in a
sandbox. We choose _yw_ as the sample that passes all tests, and _yl_ as the failing sample with the highest test-pass fraction.
On the other hand, math completions are checked against the reference answer, requiring _yl_ to reach a parsed but incorrect
final answer. Finally, chat completions are rated by Qwen3.5-122B-A10B (Qwen Team, 2026). We select _yw_ as a model
sample rated _≥_ 7 _/_ 10 (falling back to the reference answer or a judge-verified rewrite), and _yl_ as a sample rated _≤_ 4 _/_ 10, a
judge-verified corrupted edit, or a rule-flagged degeneration. Before training, we decontaminate all candidate pairs against
our downstream and internal evaluation suites using exact and _n_ -gram overlap, MinHash, code-assertion matching, and
dense semantic retrieval.


**Implementation details.** We split a completion _y_ into its blocks _{yi}_ _[B]_ _i_ =1 [and compute the energy as]



_C_



_l_ =1



_Eθ_ ( _y_ ) = _−_ [1]

_BC_



_B_



_b_ =1



log _p_ _[l]_ _θ,skb_




- _yb_ _[l]_ _[|][ x][b]_




- _,_ _xb_ = (1 _−_ _skb_ ) _e_ ( _yb_ ) + _skb εb,_ (27)



evaluated in a single parallel pass across all blocks. We denote by _skb_ = 1 _−_ _akb_ (1 _−_ _tkb_ ) the backtracked node from
_tkb_ _≥_ _t_ min as in the SDE sampler of Equation 21. Taking expectations in Equation 13 over ( _yw, yl_ ) _∼D_ and per-block
draws ( _kb, εb_ ) gives the training objective.


17

**Towards Training Your Language Flow Model from Scratch**


**Algorithm 1** One step of GRPO with the one-step log-likelihood proxy for a language fow model.



**Require:** policy _θ_, frozen reference, environments _e_ with prompt pools _De_, quotas _ne_, rewards _Re_, KL weights _ηe_ and



energy noise floors _t_ [min]



_e_
1: Draw _ne_ prompts from each _De_ _▷_ [�]



1: Draw _ne_ prompts from each _De_ _▷_ [�] _e_ _[n][e]_ [= 512]

2: **for** each prompt _x_ of environment _e_ **do**
3: Sample _y_ 1 _, . . ., yG_ with the policy of the previous step _▷G_ = 8, 32-step SDE sampler
4: _ri_ _←_ _Re_ ( _x, yi_ ), with degenerate answers set to the lowest reward

5: _σ_ _←_ - _G_ _[−]_ [1][ �] _j_ [(] _[r][j]_ _[−]_ _[r]_ [¯][)][2][�][1] _[/]_ [2][;] _[ A][i]_ _[←]_ [(] _[r][i][ −]_ _[r]_ [¯][)] _[/σ]_ [ if] _[ σ]_ _[>]_ [ 10] _[−]_ [6][, else] _[ A][i]_ _[←]_ [0]

6: **end for**
7: Per block _b_, draw grid index _kb_ ( _tkb_ _≥_ _t_ [min] _e_ ) and noise _εb_, shared within each prompt group
8: _Ei_ _←_ _Eθ_ ( _yi_ ) and _Ei_ [ref] _←_ _E_ ref ( _yi_ ) _▷_ Equation 27
9: Take one AdamW step on Equation 14 plus the factual anchor



5: _σ_ _←_




- _G_ _[−]_ [1][ �]



**Training.** We train two DPO models, each initialized from and regularized toward its own frozen flow-map student, and
average their weights uniformly: a general model trained across all categories of Table 9 with a batch size of 1 _,_ 024 and
_λ_ = 0 _._ 3, and a chat-focused model trained on conversational pairs with a smaller batch size of 128 and weaker anchor
_λ_ = 0 _._ 15 to preserve open-ended generation quality. Both use AdamW with learning rate 10 _[−]_ [6], _β_ = 1, and _t_ min = 0 _._ 4 on a
64-step linear grid, and update all parameters except the token embeddings.


**E.3. Reinforcement Learning**


**Objective.** We optimize Equation 14 using REINFORCE (Williams, 1992) with _−Eθ_ in place of log _πθ_ as in Equation 25.
With this proxy, the clipped policy objective of GRPO (Shao et al., 2024) reads




_−_ [1]

_N_



_N_

- min


_i_ =1




- _ρiAi,_ clip( _ρi,_ 1 _−_ _c,_ 1 + _c_ ) _Ai_




- _,_ _ρi_ = exp




- _Eθ_ old( _yi_ ) _−_ _Eθ_ ( _yi_ )� _._



Since we use _θ_ old to generate the rollouts and take a single optimizer step per batch of rollouts, we have _θ_ = _θ_ old and
therefore _ρi_ = 1. As a result, the clipping becomes inactive, and the gradient [1] - _i_ _[A][i][∇][θ][E][θ]_ [(] _[y][i]_ [)][ equals that of the first]







therefore _ρi_ = 1. As a result, the clipping becomes inactive, and the gradient _N_ - _i_ _[A][i][∇][θ][E][θ]_ [(] _[y][i]_ [)][ equals that of the first]

term of Equation 14. The penalty _k_ ( _di_ ) = _e_ _[d][i]_ _−_ _di −_ 1 in the second term of Equation 14 is computed on the energy drift
_di_ = _Eθ_ ( _yi_ ) _−_ _E_ ref ( _yi_ ) and constitutes the _k_ 3 estimator of the KL divergence (Schulman, 2020) with log _π_ _≈−E_ . In
practice, we set its weight _η_ per environment as defined in Table 10. Correct or premise-correcting factual rollouts with
positive advantage additionally receive a cross-entropy anchor _λaEθ_ ( _yi_ ) with _λa_ = 0 _._ 2 (the factual anchor in Algorithm 1).
As in DPO, the energy of Equation 27 uses the 64-step grid with an environment-specific floor _tkb_ _≥_ _t_ [min] _e_ . We share ( _kb, εb_ )



_N_



As in DPO, the energy of Equation 27 uses the 64-step grid with an environment-specific floor _tkb_ _≥_ _te_ . We share ( _kb, εb_ )

across the _G_ = 8 rollouts of a prompt and between _θ_ and ref. Finally, we summarize one step of GRPO in Algorithm 1.



**Training.** We initialize the policy and the frozen reference both from the DPO model and keep the token embeddings
frozen. At each step, we draw a fixed number of prompts per environment for a total of 512 per step. Table 10 lists
the rewards and settings of each environment. All RL prompt pools undergo the same decontamination as DPO, and
unanswerable prompts are paired with answerable counterparts to prevent blanket refusal. We train for 1 _,_ 000 steps with
AdamW using a learning rate of 2 _×_ 10 _[−]_ [6] and sample the rollouts according to Table 6 with 32 steps per block. The reported
model is the checkpoint from the last step without checkpoint selection.


**F. Qualitative Examples**


We show conversations with the final post-trained FLUNG 8B sampled with 64 steps per block and early stopping.


18

**Towards Training Your Language Flow Model from Scratch**


_Table 10._ **RL environments and settings.** The judge is Qwen3.5-122B-A10B (Qwen Team, 2026).


**Environment** **Reward** **RL prompts** **Max tok.** **KL** _η_ _e_ _t_ [min] _e_

Function completion fraction of passing unit tests 64k 512 0.1 0.7
Function synthesis fraction of passing unit tests 64k 256 0.1 0.7
Grade-school math 1 if the answer is correct, else 0 64k 512 0.1 0.7
Competition math 1 if the boxed answer is correct, else 0 129k 1,024 0.1 0.7
General chat judge + reward model (Liu et al., 2026a) + length 72k 1,024 0.15 0.4
reg.

Factual QA _±_ 1 for correct / wrong, 0 for abstaining 13.5k 1,024 1.0 0.4
Fictitious entity +1 abstain, _−_ 1 fabricate 6.7k 1,024 0.5 0.4
False premise +1 correct the premise, 0 abstain, _−_ 1 accept 2.5k 1,024 0.5 0.4
Instruction following 0 _._ 7 _×_ satisfied constraints + 0 _._ 3 _×_ judge score 19.6k 1,024 0.5 0.4



Prove that



~~_√_~~

2 is not a rational number.



To prove that



~~_√_~~

2 is not a rational number, we can use a proof by contradiction.



Assume 2 is a rational number, which means it can be expressed as a fraction _a/b_, where _a_ and _b_ are integers with no common

~~_√_~~

factors other than 1 (i.e., the fraction is in lowest terms). Then, 2 = _a/b_ . Squaring both sides gives 2 = _a_ [2] _/b_ [2], and multiplying



Assume



~~_√_~~



~~_√_~~



factors other than 1 (i.e., the fraction is in lowest terms). Then, 2 = _a/b_ . Squaring both sides gives 2 = _a_ [2] _/b_ [2], and multiplying

both sides by _b_ [2] gives



2 _b_ [2] = _a_ [2] _._



This implies that _a_ [2] is even, which means _a_ is even (since the square of an odd number is odd). Let _a_ = 2 _k_ for some integer _k_ .
Substituting _a_ = 2 _k_ into the equation 2 _b_ [2] = _a_ [2] gives 2 _b_ [2] = (2 _k_ ) [2] = 4 _k_ [2], and dividing both sides by 2 gives


_b_ [2] = 2 _k_ [2] _._


This implies that _b_ [2] is even, which means _b_ is even. Let _b_ = 2 _m_ for some integer _m_ .

Now, we have shown that both _a_ and _b_ are even, which means they have a common factor of 2. This contradicts our assumption
that the fraction _a/b_ is in lowest terms.



2 is not a rational number.



Therefore, our assumption that



~~_√_~~



~~_√_~~
2 is a rational number must be false, and



_Figure 9._ **A short proof** of the irrationality of



~~_√_~~

2.



Who is the current king of the City of Freiburg, Germany?


The current king of the City of Freiburg, Germany, does not exist, as Freiburg is not a city with a royal status.


_Figure 10._ **A false-premise question.** FLUNG rejects the premise instead of inventing an answer.


19

**Towards Training Your Language Flow Model from Scratch**



What are the roots of a generic second degree polynomial?



Humm, can you make sure the code does not fail for
all coefficients?



A generic second degree polynomial is of the form _ax_ [2] +
_bx_ + _c_ = 0, where _a_, _b_, and _c_ are constants, and _a_ = 0. The
roots of this polynomial can be found using the quadratic
formula: ~~_√_~~



_x_ = _[−][b][ ±]_



~~_√_~~



_b_ [2] _−_ 4 _ac_
2 _a_



The term under the square root, _b_ [2] _−_ 4 _ac_, is called the
discriminant. It determines the nature of the roots:


  - If _b_ [2] _−_ 4 _ac >_ 0, the polynomial has two distinct real
roots.


  - If _b_ [2] _−_ 4 _ac_ = 0, the polynomial has one real root, also
known as a repeated root.


  - If _b_ [2] _−_ 4 _ac_ _<_ 0, the polynomial has two complex
conjugate roots.


Write a python program that computes these.



![](../images/source-p20-1.png)





![](../images/source-p20-2.png)





_Figure 11._ **A multi-turn conversation** about the roots of a second-degree polynomial.


20

**Towards Training Your Language Flow Model from Scratch**



A train leaves at 9:40 and arrives at 13:15. How long is the trip
in minutes?


To find the duration of the train trip in minutes, we need to calculate the difference between the arrival time and the departure
time.

Departure time: 9:40 Arrival time: 13:15

First, let’s convert both times to minutes past midnight:
9:40 = (9 _×_ 60) + 40 = 540 + 40 = 580 minutes
13:15 = (13 _×_ 60) + 15 = 780 + 15 = 795 minutes

Now, subtract the departure time from the arrival time:
795 _−_ 580 = 215 minutes

So, the train trip is 215 minutes long.


Write me a four-verse poem about the black forest.


In the hush of the night,
The black forest breathes deep.
Leaves cling like ancient fingers,
Whispers echo through the air.



![](../images/source-p21-1.png)

Shadows dance across the floor,
Carrying secrets of the past.
No path leads, only silence calls,
To a place where the soul is still.



Write a Python function that checks whether a string is a palindrome, ignoring case and punctuation.



_Figure 12._ **Short conversations** on math, code and creative writing.


21

